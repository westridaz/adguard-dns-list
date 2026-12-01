"""Generate compiler configuration from maintained lists."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import ipaddress
import urllib.request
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
            if s.strip() and not s.lstrip().startswith(('#', '!', '//'))]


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


# Fetch public allowlists once, then compile the exact validated local bytes.
MAX_ALLOWLIST_BYTES = 16 * 1024 * 1024


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError('External allowlist redirects are not supported')


def fetch_allowlist(url):
    public_url(url)
    parsed = urlsplit(url)
    if parsed.query or parsed.port not in (None, 443):
        raise ValueError('External allowlist URLs must not contain queries or custom ports')
    opener = urllib.request.build_opener(NoRedirect())
    request = urllib.request.Request(url, headers={'User-Agent': 'Westridaz-DNS-List'})
    try:
        with opener.open(request, timeout=30) as response:
            data = response.read(MAX_ALLOWLIST_BYTES + 1)
        if len(data) > MAX_ALLOWLIST_BYTES:
            raise ValueError('External allowlist exceeds size limit')
        text = data.decode('utf-8-sig')
    except Exception as exc:
        raise ValueError(f'External allowlist download failed: {parsed.hostname} ({type(exc).__name__})') from None
    rules = []
    for number, line in enumerate(text.splitlines(), 1):
        entry = line.strip()
        if not entry or entry.startswith(('!', '#', '//')) or entry in ('[Adblock Plus 2.0]', '[Adblock Plus 3.0]'):
            continue
        if DOMAIN.fullmatch(entry):
            entry = '@@||' + entry + '^'
        # Normalize whitespace immediately before the DNS separator only.
        # Do not remove arbitrary spaces or change modifiers or URL paths.
        normalized = re.sub(r'^(@@\|{0,2}(?:https?://)?[A-Za-z0-9.-]+)[ \t]+(?=\^)', r'\1', entry)
        if normalized != entry:
            print(f'Normalized exception whitespace: {url}, line {number}: {normalized}')
            entry = normalized
        # Normalize a lone root slash on a hostname-only exception.
        # DNS cannot distinguish the root URL from other URLs on that host.
        # Never strip non-root paths, queries, or fragments.
        root_slash = re.fullmatch(r'(@@\|(?:https?://)?)([A-Za-z0-9.-]+)[ \t]*/[ \t]*\^(\$important)?', entry)
        if root_slash and DOMAIN.fullmatch(root_slash.group(2)):
            entry = root_slash.group(1) + root_slash.group(2) + '^' + (root_slash.group(3) or '')
            print(f'Normalized root-slash exception: {url}, line {number}: {entry}')
        # Convert only scheme-anchored, host-only exceptions; never strip paths.
        match = re.fullmatch(r'@@\|https?://([A-Za-z0-9.-]+)\^(\$important)?', entry)
        if match and DOMAIN.fullmatch(match.group(1)):
            entry = '@@|' + match.group(1) + '^' + (match.group(2) or '')
            print(f'Converted host-only URL exception: {url}, line {number}: {entry}')
        # Accept DNS exception patterns, including exact-domain anchors,
        # wildcards and modifiers. Reject blocking rules and HTML/error pages.
        if not re.fullmatch(r'@@\|{0,2}[A-Za-z0-9_*.-]+\^?\|?(?:\$[^\s]+)?', entry) or '.' not in entry.split('$', 1)[0]:
            raise ValueError(f'Invalid external DNS exception at {url}, line {number}: {entry!r}')
        rules.append(entry)
    if not rules:
        raise ValueError(f'Empty external allowlist: {parsed.hostname}')
    print(f'Validated external allowlist: {url} ({len(rules)} rules)')
    return '\n'.join(rules) + '\n'


def remote_entry(entry):
    for prefix in ('hosts', 'adblock'):
        if entry.startswith(prefix + ':'):
            return prefix, entry[len(prefix) + 1:].strip()
    return None, entry


def generate():
    settings = json.loads(META.read_text(encoding='utf-8'))
    old = settings['sources']
    active = {}
    legacy_paths = {path: loc for loc, (path, _) in INTERNAL.items()}
    pending = {}
    remote_allowlists = {}
    seen = {}

    def register(key, category, kind, path):
        previous = seen.get(key)
        if previous is not None:
            previous_category, previous_kind, previous_path = previous
            if (category, kind) != (previous_category, previous_kind):
                raise ValueError(
                    f'Conflicting external source: {key} | '
                    f'{previous_path} ({previous_category}/{previous_kind}) vs '
                    f'{path} ({category}/{kind})'
                )
            print(f'Skipping duplicate source: {key} | {previous_path} and {path}')
            return False
        seen[key] = (category, kind, path)
        return True

    for category, external, path in discover():
        entries = lines(path)
        local_entries = []
        for entry in entries:
            kind, url = remote_entry(entry)
            if entry in PRIVATE and category == 'blocklist':
                if not register(entry, category, 'private', path):
                    continue
                active[entry] = {**old.get(entry, {'name': entry}), 'source': PRIVATE[entry], 'type': 'hosts'}
            elif url.startswith(('https://', 'http://')) or kind is not None or external:
                public_url(url)
                if category == 'allowlist':
                    if kind == 'hosts':
                        raise ValueError('External allowlists must contain domains or AdGuard exceptions')
                    if not register(url, category, 'adblock', path):
                        continue
                    loc = '.compiler-inputs/external-allowlist/' + hashlib.sha256(url.encode()).hexdigest() + '.txt'
                    remote_allowlists[loc] = url
                    # Name carries public provenance without adding unsupported compiler fields.
                    active[url] = {'name': 'External allowlist: ' + url, 'source': loc, 'type': 'adblock'}
                else:
                    kind = kind or old.get(url, {}).get('type') or ('hosts' if path.endswith('.hosts.list') else 'adblock')
                    if kind not in ('hosts', 'adblock'):
                        raise ValueError(f'Unsupported external source type in {path}')
                    if not register(url, category, kind, path):
                        continue
                    active[url] = {**old.get(url, {'name': urlsplit(url).hostname + urlsplit(url).path}), 'source': url, 'type': kind}
            else:
                local_entries.append(entry)
        entries = local_entries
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
    # Fetch independently, but retain deterministic configuration and input order.
    with ThreadPoolExecutor(max_workers=8) as pool:
        for loc, text in zip(remote_allowlists, pool.map(fetch_allowlist, remote_allowlists.values())):
            pending[loc] = text
    for loc, text in pending.items():
        write(ROOT / loc, text)
    write(CONFIG, json.dumps(config, indent=4, ensure_ascii=False) + '\n')
    print(f'Generated configuration with {len(ordered)} sources')


if __name__ == '__main__':
    generate()
