"""Generate compiler configuration from maintained lists; bootstrap from legacy files."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configuration.json'
META = ROOT / 'source-settings.json'
INTERNAL = {
    'sources/hosts.txt': ('blocklist/internal/blocklist.internal.hosts.list', 'hosts'),
    'sources/custom-blocklist.txt': ('blocklist/internal/blocklist.internal.domains.list', 'adblock'),
    'sources/custom-allowlist.txt': ('allowlist/internal/allowlist.internal.domains.list', 'adblock'),
}
PRIVATE = {'THREATFOX': 'sources/private/threatfox.txt', 'URLHAUS_ABUSE': 'sources/private/urlhaus.txt'}
EXTERNAL = {kind: f'blocklist/external/blocklist.external.{kind}.list' for kind in ('hosts', 'adblock')}
PRIVATE_LIST = 'blocklist/external/blocklist.external.private.list'
ALLOW_EXTERNAL = {kind: f'allowlist/external/allowlist.external.{kind}.list' for kind in ('hosts', 'adblock')}
DOMAIN = re.compile(r'(?=.{1,253}$)(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def lines(path):
    return [s.strip() for s in (ROOT / path).read_text(encoding='utf-8-sig').splitlines()
            if s.strip() and not s.lstrip().startswith(('#', '!'))]


def public_url(url):
    p = urlsplit(url)
    if p.scheme != 'https' or not p.hostname or p.username or p.password or p.fragment:
        raise ValueError('External sources must be public HTTPS URLs without credentials')
    if p.hostname.endswith('abuse.ch') and ('/auth/' in p.path or 'api' in p.hostname):
        raise ValueError('Authenticated abuse.ch feeds belong in the private list')
    return url


def bootstrap():
    if META.exists():
        raise ValueError('Migration already initialized; refusing to overwrite lists')
    config = json.loads(CONFIG.read_text(encoding='utf-8'))
    buckets = {p: [] for p in [*EXTERNAL.values(), PRIVATE_LIST, *ALLOW_EXTERNAL.values()]}
    settings = {'config': {k: v for k, v in config.items() if k != 'sources'}, 'sources': {}}
    pending = {}
    for source in config['sources']:
        loc = source['source']
        key = loc
        if loc in INTERNAL:
            path, kind = INTERNAL[loc]
            key = path
            # Preserve complex existing rules as-is; simplify only exact domain rules.
            entries = lines(loc)
            if kind == 'adblock':
                prefix = '@@||' if path.startswith('allowlist/') else '||'
                entries = [s[len(prefix):-1] if s.startswith(prefix) and s.endswith('^')
                           and DOMAIN.fullmatch(s[len(prefix):-1]) else s for s in entries]
            pending[path] = entries
        elif loc in PRIVATE.values():
            key = next(k for k, v in PRIVATE.items() if v == loc)
            buckets[PRIVATE_LIST].append(key)
        else:
            public_url(loc)
            buckets[EXTERNAL[source['type']]].append(loc)
        if key in settings['sources']:
            raise ValueError('Duplicate source in legacy configuration')
        settings['sources'][key] = source
    if set(INTERNAL.values()) and len(pending) != len(INTERNAL):
        raise ValueError('Expected three existing internal sources; migration stopped')
    for path, entries in {**pending, **buckets}.items():
        if (ROOT / path).exists():
            raise ValueError('Destination already exists; refusing to overwrite')
        if any('\n' in entry for entry in entries):
            raise ValueError('Invalid entry')
    for path, entries in {**pending, **buckets}.items():
        write(ROOT / path, ''.join(s + '\n' for s in entries) or '# Add one public source URL per line.\n')
    write(META, json.dumps(settings, indent=4, ensure_ascii=False) + '\n')
    print(f'Migrated {len(settings["sources"])} existing source definitions')


def generate():
    settings = json.loads(META.read_text(encoding='utf-8'))
    old = settings['sources']
    active = {}
    for legacy, (path, kind) in INTERNAL.items():
        entries = lines(path)
        rules = []
        for entry in entries:
            if DOMAIN.fullmatch(entry):
                if kind == 'hosts':
                    entry = '0.0.0.0 ' + entry
                else:
                    entry = ('@@||' if path.startswith('allowlist/') else '||') + entry + '^'
            rules.append(entry)
        if not rules:
            continue
        # Keep legacy paths as generated compatibility inputs; not manually maintained.
        write(ROOT / legacy, '\n'.join(rules) + '\n')
        active[path] = {**old[path], 'source': legacy}
    for kind, path in EXTERNAL.items():
        for url in lines(path):
            public_url(url)
            if url in active:
                raise ValueError('Duplicate external source URL')
            active[url] = {**old.get(url, {'name': urlsplit(url).hostname + urlsplit(url).path}), 'source': url, 'type': kind}
    for name in lines(PRIVATE_LIST):
        if name not in PRIVATE or name in active:
            raise ValueError('Unknown or duplicate private source identifier')
        active[name] = {**old.get(name, {'name': name}), 'source': PRIVATE[name], 'type': 'hosts'}
    for path in ALLOW_EXTERNAL.values():
        if lines(path):
            raise ValueError('External allowlist conversion is not enabled yet; use internal exception domains')
    ordered = [active.pop(key) for key in old if key in active]
    ordered.extend(active.values())
    config = {**settings['config'], 'sources': ordered}
    # Retain conventional key order for readability.
    transforms = config.pop('transformations', [])
    config['transformations'] = transforms
    write(CONFIG, json.dumps(config, indent=4, ensure_ascii=False) + '\n')
    print(f'Generated configuration with {len(ordered)} sources')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--bootstrap', action='store_true')
    args = parser.parse_args()
    if args.bootstrap:
        bootstrap()
    generate()
