import json
import os
import re
import sys

from collections import Counter
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from html import escape
from urllib.parse import quote

# Repository paths
root = Path(__file__).resolve().parent.parent
config_path = root / "configuration.json"
blocklist_path = root / "blocklist.txt"
stats_path = root / "statistics.json"
readme_path = root / "README.md"

# Load configuration and compiled blocklist
config = json.loads(config_path.read_text(encoding="utf-8"))
lines = blocklist_path.read_text(encoding="utf-8").splitlines()

# Extract rules
rules = [
    line.strip()
    for line in lines
    if line.strip() and not line.lstrip().startswith(("!", "#"))
]
if not rules:
    sys.exit("::error::Compiled blocklist is empty.")

# Check for exact duplicate rules
counts = Counter(rules)
unique_rules = len(counts)
duplicate_rules = len(rules) - unique_rules
print(f"Total rules: {len(rules):,}")
print(f"Unique rules: {unique_rules:,}")
print(f"Duplicate rules: {duplicate_rules:,}")
if duplicate_rules:
    print("::error::Duplicate rules detected.")
    for rule, count in counts.most_common(50):
        if count > 1:
            print(f"{count}x {rule}")
    sys.exit(1)

# Count unique standard blocked domains
domain_pattern = re.compile(r"^\|\|([a-zA-Z0-9._-]+)\^$")
domains = set()
for rule in rules:
    match = domain_pattern.fullmatch(rule)
    if match:
        domains.add(match.group(1).lower())

# Count blocking and allowlist rules
allowlist_rules = sum(rule.startswith("@@") for rule in rules)
blocking_rules = len(rules) - allowlist_rules
if not blocking_rules:
    sys.exit("::error::No blocking rules found.")
source_count = len(config["sources"])

# Repository information
repository = os.environ.get("GITHUB_REPOSITORY", "westridaz/adguard-dns-list")
server = os.environ.get("GITHUB_SERVER_URL", "https://github.com")
homepage = f"{server}/{repository}"
now = datetime.now(timezone.utc)
updated = now.strftime("%Y-%m-%d %H:%M:%S UTC")
local_updated = now.astimezone(ZoneInfo("Europe/Amsterdam")).strftime("%Y-%m-%d %H:%M:%S %Z")

# Detect compiler version
compiler = "Unknown"
for line in lines:
    match = re.search(r"Compiled by @adguard/hostlist-compiler (.+)", line)
    if match:
        compiler = match.group(1)
        break

# Identify existing header
header_end = next(
    (i for i, line in enumerate(lines)
     if line.strip() and not line.lstrip().startswith(("!", "#"))),
    len(lines)
)

# Remove previously generated metadata
metadata_prefixes = (
    "! Last modified:", "! Last modified on:", "! Homepage:", "! Expires:", "! Total blocked domains:",
    "! Total blocking rules:", "! Total allowlist rules:",
    "! Total rules:", "! Unique rules:", "! Duplicate rules:", "! Sources:"
)
header = [line for line in lines[:header_end]
          if not line.startswith(metadata_prefixes)]
body = lines[header_end:]

# Generate custom metadata
metadata = [
    f"! Homepage: {homepage}",
    "! Expires: 1 day",
    f"! Total blocked domains: {len(domains):,}",
    f"! Total blocking rules: {blocking_rules:,}",
    f"! Total allowlist rules: {allowlist_rules:,}",
    f"! Total rules: {len(rules):,}",
    f"! Unique rules: {unique_rules:,}",
    f"! Duplicate rules: {duplicate_rules:,}",
    f"! Sources: {source_count}",
    f"! Last modified: {local_updated}"
]
insert_at = next(
    (i + 1 for i, line in enumerate(header)
     if line.startswith("! Description:")), 0
)
header[insert_at:insert_at] = metadata
blocklist_path.write_text("\n".join(header + body) + "\n", encoding="utf-8")

# Calculate file size
size_bytes = blocklist_path.stat().st_size
size_mib = size_bytes / (1024 * 1024)
if size_bytes < 1024:
    readable_size = f"{size_bytes:,} B"
elif size_bytes < 1024 * 1024:
    readable_size = f"{size_bytes / 1024:.2f} KiB"
else:
    readable_size = f"{size_mib:.2f} MiB"

# Generate statistics
statistics = {
    "name": config["name"],
    "homepage": homepage,
    "blocked_domains": len(domains),
    "blocking_rules": blocking_rules,
    "allowlist_rules": allowlist_rules,
    "total_rules": len(rules),
    "unique_rules": unique_rules,
    "duplicate_rules": duplicate_rules,
    "sources": source_count,
    "file_size_bytes": size_bytes,
    "file_size_mib": round(size_mib, 2),
    "file_size_human": readable_size,
    "compiler": compiler,
    "last_updated": updated
}
# Display-only strings for Shields badges; numeric fields remain unchanged.
for key in ("blocked_domains", "blocking_rules", "allowlist_rules", "total_rules",
            "duplicate_rules", "sources"):
    statistics[f"{key}_formatted"] = f"{statistics[key]:,}"
stats_path.write_text(json.dumps(statistics, indent=4) + "\n", encoding="utf-8")

# Generate HTML README statistics table
start = "<!-- STATS_START -->"
end = "<!-- STATS_END -->"
section = f"""\
{start}
<table>
<thead>
<tr><th>Statistic</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Blocked domains</td><td align="right">{len(domains):,}</td></tr>
<tr><td>Blocking rules</td><td align="right">{blocking_rules:,}</td></tr>
<tr><td>Exception rules</td><td align="right">{allowlist_rules:,}</td></tr>
<tr><td>Total rules</td><td align="right">{len(rules):,}</td></tr>
<tr><td>Unique rules</td><td align="right">{unique_rules:,}</td></tr>
<tr><td>Duplicate rules</td><td align="right">{duplicate_rules:,}</td></tr>
<tr><td>Sources</td><td align="right">{source_count}</td></tr>
<tr><td>File size</td><td align="right">{readable_size}</td></tr>
<tr><td>Compiler</td><td align="right">{escape(compiler)}</td></tr>
<tr><td>Last updated</td><td align="right">{local_updated}</td></tr>
<tr><td>Update frequency</td><td align="right">Daily</td></tr>
</tbody>
</table>
{end}"""

# Load README
readme = (readme_path.read_text(encoding="utf-8")
          if readme_path.exists() else f"# {config['name']}\n")

# Update only existing statistics badges, preserving links and styling.
badge_metrics = {
    "blocked_domains": "blocked domains", "blocking_rules": "Blocking rules",
    "allowlist_rules": "Exception rules", "total_rules": "total rules",
    "duplicate_rules": "duplicate rules", "sources": "sources",
}
def update_badge(match):
    url = match.group(2)
    for key, label in badge_metrics.items():
        pattern = r"([?&]query=)(?:%24|\$)\." + key + r"(?:_formatted)?(?=&|$)"
        if re.search(pattern, url):
            url = re.sub(pattern, lambda m: m.group(1) + "%24." + key + "_formatted", url)
            url = re.sub(r"([?&]label=)[^&]*", lambda m: m.group(1) + quote(label, safe=""), url)
            return f"![{label.capitalize() if key not in ('blocking_rules', 'allowlist_rules') else label}]({url})"
    return match.group(0)

readme = re.sub(r"!\[([^\]\n]*)\]\((https://img\.shields\.io/badge/dynamic/json\?[^)\n]+)\)", update_badge, readme)

# Update statistics section
if start in readme and end in readme:
    readme = re.sub(re.escape(start) + r".*?" + re.escape(end),
                    lambda _: section, readme, count=1, flags=re.DOTALL)
else:
    readme += "\n\n## Statistics\n\n" + section + "\n"

# Generate automatic source tables
sources_start = "<!-- SOURCES_START -->"
sources_end = "<!-- SOURCES_END -->"
private_websites = {
    ".compiler-inputs/private/threatfox.txt": "https://threatfox.abuse.ch/",
    ".compiler-inputs/private/urlhaus.txt": "https://urlhaus.abuse.ch/"
}
private_sources = []
public_sources = []
external_sources = []
external_allowlists = []
for source in config["sources"]:
    location = source["source"]
    if location.startswith(".compiler-inputs/private/"):
        private_sources.append(source)
    elif location.startswith(".compiler-inputs/external-allowlist/"):
        external_allowlists.append(source)
    elif location.startswith(".compiler-inputs/"):
        public_sources.append(source)
    else:
        external_sources.append(source)


def table_text(value):
    return escape(str(value)).replace("|", "&#124;").replace("\n", " ")


def source_row(source, private=False):
    name = table_text(source.get("name", "Unknown"))
    source_type = table_text(source.get("type", "adblock"))
    location = source["source"]
    if private:
        website = private_websites.get(location)
        link = f"[Official website]({website})" if website else "Authenticated source"
        name = f"**🔒 Private — {name}**"
    elif location.startswith(".compiler-inputs/external-allowlist/"):
        url = source["name"].removeprefix("External allowlist: ")
        name = table_text(url.rsplit("/", 1)[-1])
        source_type = "adblock (allowlist)"
        link = f"[View source]({quote(url, safe=':/?&=%@+#~!$*,;[]')})"
    else:
        location = {
            ".compiler-inputs/hosts.txt": "blocklist/internal/blocklist.internal.hosts.list",
            ".compiler-inputs/custom-blocklist.txt": "blocklist/internal/blocklist.internal.domains.list",
            ".compiler-inputs/custom-allowlist.txt": "allowlist/internal/allowlist.internal.domains.list",
        }.get(location, location)
        if location.startswith(('.compiler-inputs/blocklist/', '.compiler-inputs/allowlist/')) and location.endswith(('.list.txt', '.txt.txt')):
            location = location.removeprefix('.compiler-inputs/').removesuffix('.txt')
        link = f"[View source]({quote(location, safe=':/?&=%@+#~!$*,;[]')})"
    return f"| {name} | {source_type} | {link} |"


table_header = ["| Source | Type | Location |", "|---|---|---|"]
source_rows = [
    sources_start,
    f"**Total sources: {source_count:,}** · "
    f"**Private: {len(private_sources):,}** · "
    f"**Public: {len(public_sources):,}** · "
    f"**External blocklists: {len(external_sources):,}** · "
    f"**External allowlists: {len(external_allowlists):,}**",
    ""
]
if private_sources:
    source_rows.extend(["### 🔒 Private Sources", ""] + table_header)
    source_rows.extend(source_row(source, private=True) for source in private_sources)
    source_rows.append("")
if public_sources:
    source_rows.extend([
        "<details>",
        f"<summary><strong>View all {len(public_sources):,} public internal sources</strong></summary>",
        ""
    ] + table_header)
    source_rows.extend(source_row(source) for source in public_sources)
    source_rows.extend(["", "</details>", ""])
if external_sources:
    source_rows.extend([
        "<details>",
        f"<summary><strong>View all {len(external_sources):,} external blocklist sources</strong></summary>",
        ""
    ] + table_header)
    source_rows.extend(source_row(source) for source in external_sources)
    source_rows.extend(["", "</details>", ""])
if external_allowlists:
    source_rows.extend(["<details>", f"<summary><strong>View all {len(external_allowlists):,} external allowlist sources</strong></summary>", ""] + table_header)
    source_rows.extend(source_row(source) for source in external_allowlists)
    source_rows.extend(["", "</details>", ""])
source_rows.append(sources_end)
source_section = "\n".join(source_rows)

# Update source table
if sources_start in readme and sources_end in readme:
    readme = re.sub(
        re.escape(sources_start) + r".*?" + re.escape(sources_end),
        lambda _: source_section, readme, count=1, flags=re.DOTALL
    )
else:
    readme += "\n\n## Sources\n\n" + source_section + "\n"

# Save README
readme_path.write_text(readme, encoding="utf-8")

# Print statistics to GitHub Actions
print(json.dumps(statistics, indent=4))
print("Blocklist validation completed successfully.")
