
import json
import os
import re
import sys
import subprocess

from pathlib import Path
from datetime import datetime, timezone

# Repository paths
root = Path(__file__).resolve().parent.parent

blocklist_path = root / "blocklist.txt"
stats_path = root / "statistics.json"
history_path = root / "history.json"
readme_path = root / "README.md"

# Safety settings
max_drop_percent = float(
    os.environ.get("MAX_DROP_PERCENT", "20")
)

allow_large_drop = (
    os.environ.get("ALLOW_LARGE_DROP", "false").lower()
    == "true"
)

if not 0 <= max_drop_percent <= 100:
    sys.exit("Invalid safety threshold.")

# Extract rules from a blocklist
def extract_rules(content):
    return {
        line.strip()
        for line in content.splitlines()
        if line.strip()
        and not line.lstrip().startswith(("!", "#"))
    }

# Load newly compiled rules
new_rules = extract_rules(
    blocklist_path.read_text(encoding="utf-8")
)

if not new_rules:
    sys.exit("::error::New blocklist is empty.")

# Retrieve the previously published blocklist
result = subprocess.run(
    ["git", "show", "HEAD:blocklist.txt"],
    cwd=root,
    capture_output=True,
    text=True,
    encoding="utf-8"
)

if result.returncode == 0:
    old_rules = extract_rules(result.stdout)
else:
    # Distinguish the first build from a Git read error
    exists = subprocess.run(
        ["git", "cat-file", "-e", "HEAD:blocklist.txt"],
        cwd=root,
        capture_output=True
    )

    if exists.returncode == 0:
        sys.exit("::error::Unable to read previous blocklist.")

    old_rules = set()

# Count blocking rules separately from exceptions
old_blocking = {
    rule for rule in old_rules
    if not rule.startswith("@@")
}

new_blocking = {
    rule for rule in new_rules
    if not rule.startswith("@@")
}

old_count = len(old_blocking)
new_count = len(new_blocking)

if new_count == 0:
    sys.exit("::error::No blocking rules found.")

# Calculate changes
added_rules = len(new_rules - old_rules)
removed_rules = len(old_rules - new_rules)

net_change = len(new_rules) - len(old_rules)

drop_percent = 0.0

if old_count > 0:
    drop_percent = max(
        0.0,
        (old_count - new_count) / old_count * 100
    )

# Print safety results
print(f"Previous blocking rules: {old_count:,}")
print(f"Current blocking rules: {new_count:,}")
print(f"Added rules: {added_rules:,}")
print(f"Removed rules: {removed_rules:,}")
print(f"Net change: {net_change:+,}")
print(f"Rule-count drop: {drop_percent:.2f}%")
print(f"Maximum allowed drop: {max_drop_percent}%")

# Prevent unexpected large reductions
if drop_percent > max_drop_percent:
    if not allow_large_drop:
        print(
            "::error::Blocking rule count decreased "
            "beyond the configured safety threshold."
        )

        print(
            "Publication stopped. "
            "Previous blocklist remains available."
        )

        sys.exit(1)

    print(
        "::warning::Large rule-count drop "
        "accepted through manual override."
    )

    safety_status = "Overridden"
else:
    safety_status = "Passed"

# Load generated statistics
statistics = json.loads(
    stats_path.read_text(encoding="utf-8")
)

timestamp = datetime.now(timezone.utc).isoformat()

# Add change and safety statistics
statistics.update({
    "previous_blocking_rules": old_count,
    "added_rules": added_rules,
    "removed_rules": removed_rules,
    "net_change": net_change,
    "rule_count_drop_percent": round(drop_percent, 2),
    "max_drop_percent": max_drop_percent,
    "safety_status": safety_status
})

stats_path.write_text(
    json.dumps(statistics, indent=4) + "\n",
    encoding="utf-8"
)

# Load historical statistics
if history_path.exists():
    history = json.loads(
        history_path.read_text(encoding="utf-8")
    )

    if not isinstance(history, list):
        sys.exit("::error::Invalid history.json format.")
else:
    history = []

# Add current compilation to history
history.append({
    "timestamp": timestamp,
    "blocked_domains": statistics["blocked_domains"],
    "blocking_rules": statistics["blocking_rules"],
    "allowlist_rules": statistics["allowlist_rules"],
    "total_rules": statistics["total_rules"],
    "duplicate_rules": statistics["duplicate_rules"],
    "sources": statistics["sources"],
    "file_size_bytes": statistics["file_size_bytes"],
    "added_rules": added_rules,
    "removed_rules": removed_rules,
    "net_change": net_change,
    "safety_status": safety_status
})

# Retain the latest 365 successful compilations
history = history[-365:]

history_path.write_text(
    json.dumps(history, indent=4) + "\n",
    encoding="utf-8"
)

# Generate HTML README change statistics
start = "<!-- CHANGES_START -->"
end = "<!-- CHANGES_END -->"

section = f"""\
{start}
<table>
<thead>
<tr><th>Compilation changes</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Previous blocking rules</td><td align="right">{old_count:,}</td></tr>
<tr><td>Current blocking rules</td><td align="right">{new_count:,}</td></tr>
<tr><td>Added rules</td><td align="right">+{added_rules:,}</td></tr>
<tr><td>Removed rules</td><td align="right">-{removed_rules:,}</td></tr>
<tr><td>Net change</td><td align="right">{net_change:+,}</td></tr>
<tr><td>Rule-count drop</td><td align="right">{drop_percent:.2f}%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">{max_drop_percent:g}%</td></tr>
<tr><td>Safety status</td><td align="right">{safety_status}</td></tr>
<tr><td>Historical records</td><td align="right">{len(history):,}</td></tr>
</tbody>
</table>
{end}"""

# Load README
readme = readme_path.read_text(encoding="utf-8")

# Update compilation changes section
if start in readme and end in readme:
    readme = re.sub(
        re.escape(start) + r".*?" + re.escape(end),
        lambda _: section,
        readme,
        count=1,
        flags=re.DOTALL
    )
else:
    readme += (
        "\n\n## Compilation Changes\n\n"
        + section
        + "\n\n"
        + "[View historical statistics](history.json)\n"
    )

# Save README
readme_path.write_text(
    readme,
    encoding="utf-8"
)

# Final result
print(f"Safety status: {safety_status}")
print("Compilation changes recorded successfully.")
