"""One-time cleanup after successful source-list migration. Run from repository root."""
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OLD = 'sources/'
NEW = '.compiler-inputs/'
LOCAL = {
    'sources/hosts.txt': 'blocklist/internal/blocklist.internal.hosts.list',
    'sources/custom-blocklist.txt': 'blocklist/internal/blocklist.internal.domains.list',
    'sources/custom-allowlist.txt': 'allowlist/internal/allowlist.internal.domains.list',
}


def run(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True)


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def write(path, value):
    (ROOT / path).write_text(value, encoding='utf-8')


def remap(path):
    return NEW + path[len(OLD):] if path.startswith(OLD) else path


def main():
    tracked = run('git', 'ls-files', '--', 'sources/').splitlines()
    if not tracked or set(tracked) - set(LOCAL):
        raise SystemExit('Unexpected legacy files or cleanup already completed; no commit made.')
    if not (ROOT / 'source-settings.json').is_file():
        raise SystemExit('Complete the list migration first.')
    generator = read('scripts/generate_config.py')
    if 'def bootstrap():' not in generator or 'def generate():' not in generator:
        raise SystemExit('Unexpected generator version; no commit made.')
    # Generate old inputs from the actual maintained lists, without fetching feeds.
    run(sys.executable, 'scripts/generate_config.py')
    before = json.loads(read('configuration.json'))
    inputs = {s['source']: (ROOT / s['source']).read_bytes()
              for s in before['sources'] if s['source'] in LOCAL}
    # Remove obsolete bootstrap mode. Keep existing generation logic and options.
    generator = generator[:generator.index('def bootstrap():')] + generator[generator.index('def generate():'):]
    generator = generator[:generator.index("if __name__ == '__main__':")] + "if __name__ == '__main__':\n    generate()\n"
    generator = generator.replace('import argparse\n', '').replace('sources/', NEW)
    generator = generator.replace('Generate compiler configuration from maintained lists; bootstrap from legacy files.', 'Generate compiler configuration from maintained lists.')
    generator = generator.replace('Keep legacy paths as generated compatibility inputs; not manually maintained.', 'Write temporary compiler inputs; maintained lists remain unchanged.')
    write('scripts/generate_config.py', generator)
    for path in ('scripts/download_private_sources.py', 'scripts/statistics.py', 'site/script.js'):
        data = read(path)
        if OLD not in data:
            raise SystemExit(f'Unexpected file version: {path}; no commit made.')
        updated = data.replace(OLD, NEW)
        # Website may be deployed before or after the public configuration changes.
        if path == 'site/script.js':
            updated = updated.replace("const path = String(source.source || '').replace(/^\\.\\//, '');", "const path = String(source.source || '').replace(/^\\.\\//, '').replace(/^sources\\//, '.compiler-inputs/');")
        write(path, updated)
    settings = json.loads(read('source-settings.json'))
    for source in settings['sources'].values():
        source['source'] = remap(source['source'])
    write('source-settings.json', json.dumps(settings, indent=4, ensure_ascii=False) + '\n')
    for path in ('.github/workflows/compile.yml', '.github/workflows/check-sources.yml'):
        write(path, read(path).replace("      - 'sources/**'\n", ''))
    ignore = read('.gitignore').replace('/sources/private/\n', '')
    write('.gitignore', ignore.rstrip() + '\n\n# Temporary compiler inputs (including authenticated downloads)\n/.compiler-inputs/\n')
    # Update current README, keeping its actual stats and markers intact.
    readme = read('README.md')
    for old, maintained in LOCAL.items():
        readme = readme.replace('](' + old + ')', '](' + maintained + ')')
    readme = readme.replace('The legacy `sources/` paths are retained as generated compiler compatibility\ninputs; edit the new lists instead. Changes trigger automatic compilation.',
                            'Compiler inputs are generated temporarily in `.compiler-inputs/` and are not committed. Changes to the maintained lists trigger automatic compilation.')
    readme = readme.replace('    ├── sources/                 # Legacy compiler compatibility inputs\n', '')
    write('README.md', readme)
    run(sys.executable, 'scripts/generate_config.py')
    after = json.loads(read('configuration.json'))
    for source in before['sources']:
        source['source'] = remap(source['source'])
    if before != after:
        raise SystemExit('Source settings or order changed unexpectedly; no commit made.')
    for path, content in inputs.items():
        if (ROOT / remap(path)).read_bytes() != content:
            raise SystemExit('Internal generated rules changed; no commit made.')
    for path in (ROOT / 'scripts').glob('*.py'):
        compile(path.read_text(encoding='utf-8'), str(path), 'exec')
    run('git', 'check-ignore', '.compiler-inputs/private/threatfox.txt')
    run('git', 'rm', '-f', '--', *tracked)
    run('git', 'rm', '--ignore-unmatch', '--', '.github/workflows/migrate-lists.yml')
    print(f'Cleanup verified: {len(after["sources"])} source definitions and {len(inputs)} internal inputs preserved.')


if __name__ == '__main__':
    main()
