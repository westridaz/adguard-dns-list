"""Remove redundant remote source declarations, never local DNS rules."""
import json
from pathlib import Path

import generate_config as generator


def cleanup():
    old = json.loads(generator.META.read_text(encoding='utf-8'))['sources']
    seen = {}
    changes = {}
    conflicts = []
    for category, external, path in generator.discover():
        file = generator.ROOT / path
        raw = file.read_bytes()
        bom = raw.startswith(b'\xef\xbb\xbf')
        rows = raw.decode('utf-8-sig').splitlines(keepends=True)
        kept = []
        for number, row in enumerate(rows, 1):
            entry = row.strip()
            if not entry or entry.startswith(('#', '!', '//')):
                kept.append(row)
                continue
            kind, url = generator.remote_entry(entry)
            if entry in generator.PRIVATE and category == 'blocklist':
                key, kind = entry, 'private'
            elif url.startswith(('https://', 'http://')) or kind is not None or external:
                generator.public_url(url)
                key = url
                if category == 'allowlist':
                    if kind == 'hosts':
                        raise ValueError(f'Unsupported external allowlist type: {path}:{number}')
                    kind = 'adblock'
                else:
                    kind = kind or old.get(url, {}).get('type') or ('hosts' if path.endswith('.hosts.list') else 'adblock')
                    if kind not in ('hosts', 'adblock'):
                        raise ValueError(f'Unsupported source type: {path}:{number}')
            else:
                kept.append(row)
                continue
            location = f'{path}:{number}'
            previous = seen.get(key)
            if previous is None:
                seen[key] = (category, kind, location)
                kept.append(row)
            elif previous[:2] != (category, kind):
                conflicts.append(f'{previous[2]} ({previous[0]}/{previous[1]}) vs {location} ({category}/{kind})')
                kept.append(row)
            else:
                print(f'Redundant source at {location}; keeping {previous[2]}')
        result = (b'\xef\xbb\xbf' if bom else b'') + ''.join(kept).encode('utf-8')
        if result != raw:
            changes[file] = result
    if conflicts:
        raise ValueError('Conflicting source declarations; no files changed:\n' + '\n'.join(conflicts))
    for file, result in changes.items():
        file.write_bytes(result)
    print(f'Duplicate cleanup: {len(changes)} file(s) updated.')


if __name__ == '__main__':
    cleanup()
