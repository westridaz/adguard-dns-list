"""Download authenticated hosts feeds without logging credentials."""
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


FEEDS = {
    'THREATFOX': ('threatfox.txt', {'threatfox-api.abuse.ch', 'threatfox.abuse.ch'}),
    'URLHAUS_ABUSE': ('urlhaus.txt', {'urlhaus-api.abuse.ch', 'urlhaus.abuse.ch'}),
}
DOMAIN = re.compile(
    r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+'
    r'[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?', re.I
)
LIMIT = 50 * 1024 * 1024
DIRECTORY = Path('.compiler-inputs/private')


def download(name, hosts):
    url = os.environ.get(name, '')
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or parsed.hostname not in hosts
            or parsed.username or parsed.password
            or parsed.port not in (None, 443)):
        raise ValueError('Invalid endpoint')
    request = Request(url, headers={'User-Agent': 'Westridaz-DNS-List'})
    with build_opener(NoRedirect()).open(request, timeout=60) as response:
        raw = response.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError('Size limit exceeded')
    domains = set()
    for line in raw.decode('utf-8-sig').splitlines():
        fields = line.split('#', 1)[0].split()
        if len(fields) >= 2 and fields[0] in ('0.0.0.0', '127.0.0.1', '::', '::1'):
            for field in fields[1:]:
                domain = field.rstrip('.').lower()
                if DOMAIN.fullmatch(domain):
                    domains.add(domain)
    if not domains:
        raise ValueError('No valid hosts entries')
    return domains


def main():
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    for filename, _ in FEEDS.values():
        (DIRECTORY / filename).unlink(missing_ok=True)
    selected = [line.strip() for line in Path("blocklist/external/blocklist.external.private.list").read_text(encoding="utf-8").splitlines() if line.strip() and not line.lstrip().startswith(("#", "!"))]
    if len(set(selected)) != len(selected) or any(name not in FEEDS for name in selected):
        print("::error::Invalid private source selection.")
        return 1
    results = {}
    for name in selected:
        filename, hosts = FEEDS[name]
        try:
            results[filename] = download(name, hosts)
            print(f'{name}: OK ({len(results[filename])} unique hosts)')
        except Exception:
            print(f'::error::{name}: Download or hosts validation failed.')
            return 1
    for filename, domains in results.items():
        (DIRECTORY / filename).write_text(
            ''.join(f'0.0.0.0 {domain}\n' for domain in sorted(domains)),
            encoding='utf-8'
        )
    return 0


if __name__ == '__main__':
    sys.exit(main())
