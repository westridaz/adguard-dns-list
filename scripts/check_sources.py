"""Check configured sources concurrently, without changing validation criteria."""
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parent.parent


def check(source):
    name = source.get('name', 'Unknown')
    location = source['source']
    try:
        if location.startswith(('https://', 'http://')):
            request = urllib.request.Request(location, headers={'User-Agent': 'Westridaz-DNS-List'})
            with urllib.request.urlopen(request, timeout=30) as response:
                if not response.read(1):
                    raise ValueError('Empty remote source')
                return True, f'OK: {name} ({response.status})'
        path = root / location
        if not path.is_file():
            raise FileNotFoundError(location)
        if path.stat().st_size == 0:
            raise ValueError('Empty local source')
        return True, f'OK: {name} (local file)'
    except Exception as error:
        return False, f'::error::{name}: {error}'


def main():
    config = json.loads((root / 'configuration.json').read_text(encoding='utf-8'))
    sources = config.get('sources', [])
    if not sources:
        sys.exit('No blocklist sources configured.')
    failed = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        for ok, message in pool.map(check, sources):
            print(message, flush=True)
            failed += not ok
    if failed:
        sys.exit(f'Failed sources: {failed}')
    print(f'All {len(sources)} sources are accessible.')


if __name__ == '__main__':
    main()
