"""Export compiled exceptions with consistent, allowlist-specific metadata."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
stats = json.loads((root / 'statistics.json').read_text(encoding='utf-8'))
lines = (root / 'blocklist.txt').read_text(encoding='utf-8').splitlines()
rules = [line.strip() for line in lines if line.lstrip().startswith('@@')]
if len(rules) != stats['allowlist_rules'] or len(set(rules)) != len(rules):
    raise SystemExit('Allowlist export does not match verified statistics')

header = [
    '! Title: Westridaz AdGuard DNS Allowlist',
    '! Description: Compiled exception rules, already included in blocklist.txt',
    f"! Homepage: {stats['homepage']}",
    '! Expires: 1 day',
    f'! Total allowlist rules: {len(rules):,}',
    f'! Total rules: {len(rules):,}',
    f'! Unique rules: {len(set(rules)):,}',
    '! Duplicate rules: 0',
    f"! Last modified: {stats['last_updated']}",
]
# Retain the actual compiler/version comment from the combined list.
compiler_line = next((line for line in lines
                      if line.startswith('! Compiled by @adguard/hostlist-compiler ')), None)
if compiler_line:
    header.append(compiler_line)
(root / 'allowlist.txt').write_text('\n'.join(header + [''] + rules) + '\n', encoding='utf-8')
print(f'Exported {len(rules):,} exception rules with matching metadata.')
