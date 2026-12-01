"""Generate compiler configuration from maintained lists."""
import ipaddress
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configuration.json'
META = ROOT / 'source-settings.json'
INTERNAL = {
    '.compiler-inputs/hosts.txt': ('blocklist/internal/blocklist.internal.hosts.list', 'hosts'),
    '.compiler-inputs/custom-blocklist.txt': ('blocklist/internal/blocklist.internal.domains.list', 'adblock'),
    '.compiler-inputs/custom-allowlist.txt': ('allowlist/internal/allowlist.internal.domains.list', 'adblock'),
}
PRIVATE = {'THREATFOX': '.compiler-inputs/private/threatfox.txt', 'URLHAUS_ABUSE': '.compiler-inputs/private/urlhaus.txt'}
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
    if (p.hostname == 'abuse.ch' or p.hostname.endswith('.abuse.ch')) and ('/auth/' in p.path or 'api' in p.hostname):
        raise ValueError('Authenticated abuse.ch feeds belong in the private list')
    return url


def discover():
    """Scan both list roots; an external directory marks remote sources."""
    for category in ('blocklist', 'allowlist'):
        folder = ROOT / category
        if folder.is_symlink() or not folder.is_dir():
            raise ValueError(f'Missing or invalid maintained folder: {category}')
        for file in sorted(folder.rglob('*')):
            if file.is_symlink():
                raise ValueError('Symlinks are not supported in maintained folders')
            if not file.is_file() or file.suffix.lower() not in ('.txt', '.list'):
                continue
            if not file.resolve().is_relative_to(folder.resolve()):
                raise ValueError('List must be inside its maintained folder')
            relative = file.relative_to(folder)
            external = 'external' in relative.parts[:-1]
            yield category, external, file.relative_to(ROOT).as_posix()


def hosts_entry(entry):
    parts = entry.split()
    if len(parts) < 2:
        return False
    try:
        ipaddress.ip_address(parts[0])
    except ValueError:
        return False
    return True


def generate():
    settings = json.loads(META.read_text(encoding='utf-8'))
    old = settings['sources']
    active = {}
    legacy_paths = {path: loc for loc, (path, _) in INTERNAL.items()}
    pending = {}
    for category, external, path in discover():
        entries = lines(path)
        if external:
            if category == 'allowlist':
                if entries:
                    raise ValueError('External allowlist conversion is not enabled yet; use internal exception domains')
                continue
            for entry in entries:
                if entry in PRIVATE:
                    if entry not in PRIVATE or entry in active:
                        raise ValueError('Unknown or duplicate private source identifier')
                    active[entry] = {**old.get(entry, {'name': entry}), 'source': PRIVATE[entry], 'type': 'hosts'}
                else:
                    kind = None
                    for prefix in ('hosts', 'adblock'):
                        if entry.startswith(prefix + ':'):
                            kind, entry = prefix, entry[len(prefix) + 1:].strip()
                            break
                    public_url(entry)
                    kind = kind or old.get(entry, {}).get('type') or ('hosts' if path.endswith('.hosts.list') else 'adblock')
                    if kind not in ('hosts', 'adblock'):
                        raise ValueError(f'Unsupported external source type in {path}')
                    if entry in active:
                        raise ValueError('Duplicate external source URL')
                    active[entry] = {**old.get(entry, {'name': urlsplit(entry).hostname + urlsplit(entry).path}), 'source': entry, 'type': kind}
            continue
        kind = old.get(path, {}).get('type')
        if kind is None:
            kind = 'hosts' if category == 'blocklist' and any(hosts_entry(e) for e in entries) else 'adblock'
        if kind not in ('hosts', 'adblock') or (category == 'allowlist' and kind == 'hosts'):
            raise ValueError(f'Unsupported internal list type: {path}')
        rules = []
        for entry in entries:
            if DOMAIN.fullmatch(entry):
                if kind == 'hosts':
                    entry = '0.0.0.0 ' + entry
                else:
                    entry = ('@@||' if category == 'allowlist' else '||') + entry + '^'
            if path not in legacy_paths and kind == 'hosts' and not hosts_entry(entry):
                raise ValueError(f'Cannot mix hosts and AdGuard rules in {path}')
            if path not in legacy_paths and kind == 'adblock' and hosts_entry(entry):
                raise ValueError(f'Hosts entries are not supported in {path}')
            # Preserve existing rules, but reject blocking rules in new allowlists.
            if category == 'allowlist' and path not in legacy_paths and not entry.startswith('@@'):
                raise ValueError(f'Expected an exception rule or domain in {path}')
            rules.append(entry)
        if not rules:
            continue
        loc = legacy_paths.get(path, '.compiler-inputs/' + path + '.txt')
        source_type = 'hosts' if kind == 'hosts' else 'adblock'
        active[path] = {**old.get(path, {'name': 'Westridaz ' + path}), 'source': loc, 'type': source_type}
        pending[loc] = '\n'.join(rules) + '\n'
    ordered = [active.pop(key) for key in old if key in active]
    ordered.extend(active.values())
    config = {**settings['config'], 'sources': ordered}
    transforms = config.pop('transformations', [])
    config['transformations'] = transforms
    for loc, text in pending.items():
        write(ROOT / loc, text)
    write(CONFIG, json.dumps(config, indent=4, ensure_ascii=False) + '\n')
    print(f'Generated configuration with {len(ordered)} sources')


if __name__ == '__main__':
    generate()
