"""Export compiled exception rules without changing the combined subscription."""
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
stats = json.loads((root / 'statistics.json').read_text(encoding='utf-8'))
with (root / 'blocklist.txt').open(encoding='utf-8') as source:
    rules = [line.strip() for line in source if line.lstrip().startswith('@@')]
if len(rules) != stats['allowlist_rules'] or len(set(rules)) != len(rules):
    raise SystemExit('Allowlist export does not match verified statistics')
(root / 'allowlist.txt').write_text(
    '! Title: Westridaz AdGuard DNS Allowlist\n'
    '! Compiled exceptions; already included in blocklist.txt\n'
    f'! Total allowlist rules: {len(rules)}\n' + ''.join(rule + '\n' for rule in rules),
    encoding='utf-8')
