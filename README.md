# Westridaz AdGuard DNS List

[![Compile DNS Blocklist](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml)
[![Check Sources](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml)
[![Automated Checks](https://github.com/westridaz/adguard-dns-list/actions/workflows/automated-checks.yml/badge.svg?branch=main)](https://github.com/westridaz/adguard-dns-list/actions/workflows/automated-checks.yml)

![Blocked Domains](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.blocked_domains&label=blocked%20domains&color=blue)
![Allowlist Rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.allowlist_rules&label=allowlist&color=brightgreen)
![Total Rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.total_rules&label=total%20rules&color=blue)
![Duplicates](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.duplicate_rules&label=duplicates&color=brightgreen)
![Sources](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.sources&label=sources&color=blue)
![File Size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.file_size_human&label=file%20size&color=blue)

![Compiler](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.compiler&label=compiler&color=8957e5)
[![Dependabot](https://img.shields.io/badge/Dependabot-enabled-025e8c?logo=dependabot)](https://github.com/westridaz/adguard-dns-list/blob/main/.github/dependabot.yml)
[![Security Audit](https://img.shields.io/badge/security%20audit-enabled-brightgreen)](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml)
![Safety](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.safety_status&label=last%20published%20safety&color=blue)
![Updates](https://img.shields.io/badge/updates-daily-blue)

![License](https://img.shields.io/github/license/westridaz/adguard-dns-list)
![AdGuard Home](https://img.shields.io/badge/AdGuard%20Home-compatible-68bc71)
[![Last Commit](https://img.shields.io/github/last-commit/westridaz/adguard-dns-list/main)](https://github.com/westridaz/adguard-dns-list/commits/main/)

[![Stars](https://img.shields.io/github/stars/westridaz/adguard-dns-list?style=flat&color=blue)](https://github.com/westridaz/adguard-dns-list/stargazers)
[![Forks](https://img.shields.io/github/forks/westridaz/adguard-dns-list?style=flat&color=blue)](https://github.com/westridaz/adguard-dns-list/forks)

A curated DNS blocklist project for privacy, security
and advertisement blocking.

Automatically compiled and maintained using the official
[AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler).

## Subscription URL

Add the following URL to AdGuard Home:

    https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt

[View / Download Blocklist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt)

## Statistics and Compilation Changes

<table>
<tr>
<td valign="top" width="50%">

<h3>Statistics</h3>

<!-- STATS_START -->
<table>
<thead>
<tr><th>Statistic</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Unique blocked domains</td><td align="right">6,015</td></tr>
<tr><td>Total blocking rules</td><td align="right">6,020</td></tr>
<tr><td>Allowlist rules</td><td align="right">2</td></tr>
<tr><td>Total rules</td><td align="right">6,022</td></tr>
<tr><td>Unique rules</td><td align="right">6,022</td></tr>
<tr><td>Duplicate rules</td><td align="right">0</td></tr>
<tr><td>Source lists</td><td align="right">5</td></tr>
<tr><td>File size</td><td align="right">132.69 KiB</td></tr>
<tr><td>Compiler</td><td align="right">v3.0.0</td></tr>
<tr><td>Last updated</td><td align="right">2026-11-30 21:22:57 UTC</td></tr>
<tr><td>Update frequency</td><td align="right">Daily</td></tr>
</tbody>
</table>
<!-- STATS_END -->

</td>
<td valign="top" width="50%">

<h3>Compilation Changes</h3>

<!-- CHANGES_START -->
<table>
<thead>
<tr><th>Compilation changes</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Previous blocking rules</td><td align="right">6,020</td></tr>
<tr><td>Current blocking rules</td><td align="right">6,020</td></tr>
<tr><td>Added rules</td><td align="right">+0</td></tr>
<tr><td>Removed rules</td><td align="right">-0</td></tr>
<tr><td>Net change</td><td align="right">+0</td></tr>
<tr><td>Rule-count drop</td><td align="right">0.00%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">20%</td></tr>
<tr><td>Safety status</td><td align="right">Passed</td></tr>
<tr><td>Historical records</td><td align="right">19</td></tr>
</tbody>
</table>
<!-- CHANGES_END -->

<p><a href="history.json">View historical statistics</a></p>

</td>
</tr>
</table>

Statistics are automatically updated after every successful
compilation.

The domain count represents unique explicit standard
domain blocking rules. It does not include every possible
subdomain covered by those rules.

## Blocklist Growth & History

![Unique blocked domains over time](assets/blocklist-growth.svg)

![Added and removed rules per compilation](assets/compilation-changes.svg)

Graphs are regenerated after each successful compilation using up to
365 records from [history.json](history.json). The horizontal axis
represents successful compilations, not evenly spaced calendar days.
Added and removed rules include exceptions as well as blocking rules.

## Blocklist Sources

<!-- SOURCES_START -->
| Source | Type | Location |
|---|---|---|
| Westridaz Test Hosts | hosts | [View source](sources/hosts.txt) |
| Westridaz Custom Blocklist | adblock | [View source](sources/custom-blocklist.txt) |
| Westridaz Custom Allowlist | adblock | [View source](sources/custom-allowlist.txt) |
| AdAway Hosts | hosts | [View source](https://raw.githubusercontent.com/AdAway/adaway.github.io/master/hosts.txt) |
| ABP Anti-Circumvention Filters | adblock | [View source](https://easylist-downloads.adblockplus.org/abp-filters-anti-cv.txt) |
<!-- SOURCES_END -->

All blocklist sources and compiler transformations are
configured in [configuration.json](configuration.json).

## Features

- Advertisement blocking
- Tracker and telemetry blocking
- Support for local and external blocklists
- Personal custom blocklist
- Personal custom allowlist
- Automatic daily compilation
- Automated pre-commit quality checks
- Automatic detection of potentially duplicate GitHub issues
- Dependabot dependency update pull requests
- Reproducible npm installations using `npm ci`
- Automatic npm security audits
- Manual compilation
- Automatic source availability checks
- DNS rule validation
- Automatic duplicate removal
- Independent duplicate verification
- Redundant subdomain compression
- Automatic blocklist statistics
- Automatic README updates
- Dynamic statistics badges
- Compilation change tracking
- Rule-count drop protection
- Manual safety override
- Historical compilation statistics
- Automatically generated blocklist growth and rule-change graphs
- Machine-readable JSON statistics
- Preservation of the previous blocklist if validation fails

## Installation

### AdGuard Home

1. Open the AdGuard Home dashboard.
2. Navigate to **Filters > DNS blocklists**.
3. Click **Add blocklist**.
4. Select **Add a custom list**.
5. Enter `Westridaz AdGuard DNS List` as the name.
6. Paste the subscription URL.
7. Save and update your filters.

## Custom Rules

Personal blocking and exception rules are maintained
in the following files:

| File | Purpose |
|---|---|
| [hosts.txt](sources/hosts.txt) | Local hosts list |
| [custom-blocklist.txt](sources/custom-blocklist.txt) | Custom blocking rules |
| [custom-allowlist.txt](sources/custom-allowlist.txt) | Custom exception rules |

### Blocking Rules

Standard AdGuard DNS blocking syntax:

    ||ads.example.com^
    ||tracking.example.com^

### Allowlist Rules

Standard AdGuard DNS exception syntax:

    @@||allowed.example.com^

Changes to these files automatically trigger
a new compilation.

## Automatic Updates

The blocklist is automatically compiled and published
using GitHub Actions.

| Task | Schedule (UTC) |
|---|---|
| Source availability checks | Daily at 02:00 |
| Dependency update checks | Monthly via Dependabot |
| Automated quality checks | On eligible pushes and pull requests to `main` |
| npm security audit | Before compilation |
| Duplicate issue detection | When an issue is opened or edited |
| Blocklist compilation | Daily at 03:15 |
| DNS rule validation | During compilation |
| Duplicate removal | During compilation |
| Duplicate verification | After compilation |
| Statistics generation | After compilation |
| Compilation change tracking | After compilation |
| Safety verification | Before publication |
| Historical statistics | After safety verification |
| README update | Before publication |
| Publication | After successful validation |

Manual compilation is available through
[GitHub Actions](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml).

## Quality Control

Every compilation includes:

- Configuration validation
- Locked npm dependency installation
- npm security audit (moderate or higher vulnerabilities stop publication)
- Source availability verification
- Whitespace normalization
- Empty line removal
- Comment removal
- DNS rule validation
- Duplicate removal
- Subdomain compression
- Independent duplicate checking
- Empty blocklist protection
- Rule-count drop protection
- README verification

The previously published blocklist remains available
if compilation or validation fails.

### Automated Repository Checks

The [Automated Checks workflow](.github/workflows/automated-checks.yml)
uses [pre-commit](https://pre-commit.com/) with the hooks defined in
[.pre-commit-config.yaml](.pre-commit-config.yaml).

Checks cover JSON and YAML syntax, Python syntax, debugging statements,
merge conflicts, filename conflicts, symlinks, private keys,
trailing whitespace, final newlines and line endings.
Generated blocklist and statistics files are excluded from these hooks.

Checks report failures without automatically committing formatting fixes.
They only block pull request merges if configured as required status checks.

## Dependency Management and Security

[Dependabot](.github/dependabot.yml) checks GitHub Actions and npm
dependencies monthly and proposes updates through pull requests.
Updates should be reviewed before merging.

- [package.json](package.json) defines the compiler dependency and npm scripts.
- [package-lock.json](package-lock.json) locks the resolved dependency versions.
- `npm ci` installs the locked dependencies reproducibly.
- `npm audit --audit-level=moderate` checks dependencies before compilation.
- Dependency overrides in `package.json` address incompatible transitive
  dependency requirements and should be reviewed when upgrading the compiler.

A failed security audit stops the compilation workflow before publication.
The previously published blocklist remains available.

## Compilation Safety

The compilation workflow compares the newly generated
blocklist with the previously published version.

Publication is automatically stopped if the total number
of unique blocking rules decreases by more than the
configured safety threshold.

| Setting | Value |
|---|---|
| Maximum allowed rule-count drop | 20% |
| Empty blocklist protection | Enabled |
| Duplicate protection | Enabled |
| Manual override | Available |
| Historical records retained | 365 compilations |

The safety check helps protect against unexpected
reductions caused by unavailable or incomplete sources.

It does not guarantee detection of every upstream
content problem.

### Manual Safety Override

If a large rule-count reduction is intentional:

1. Open **GitHub Actions**.
2. Select **Compile DNS Blocklist**.
3. Click **Run workflow**.
4. Select the `main` branch.
5. Enable **Allow intentional large rule-count reductions**.
6. Run the workflow.

The override applies only to that particular run.
Other validation checks remain active.

## Historical Statistics

Historical statistics are recorded after successful
compilations.

The latest 365 compilation records are retained.

Each historical record includes:

- Compilation timestamp
- Unique blocked domains
- Total blocking rules
- Allowlist rules
- Total rules
- Duplicate rules
- Number of sources
- Blocklist file size
- Added rules
- Removed rules
- Net change
- Safety status

[View historical statistics](history.json)

## Machine-Readable Statistics

The latest compilation statistics are available
in JSON format.

| File | Description |
|---|---|
| [statistics.json](statistics.json) | Latest published compilation statistics |
| [history.json](history.json) | Historical compilation statistics |

Raw statistics URL:

    https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/statistics.json

Raw history URL:

    https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/history.json

## Repository Structure

    adguard-dns-list/
    ├── .github/
    │   ├── dependabot.yml
    │   └── workflows/
    │       ├── compile.yml
    │       ├── check-sources.yml
    │       ├── automated-checks.yml
    │       └── potential-duplicates.yml
    ├── assets/
    │   ├── blocklist-growth.svg
    │   └── compilation-changes.svg
    ├── scripts/
    │   ├── statistics.py
    │   ├── check_sources.py
    │   ├── safety.py
    │   └── graphs.py
    ├── sources/
    │   ├── hosts.txt
    │   ├── custom-blocklist.txt
    │   └── custom-allowlist.txt
    ├── .gitignore
    ├── .pre-commit-config.yaml
    ├── package.json
    ├── package-lock.json
    ├── configuration.json
    ├── blocklist.txt
    ├── statistics.json
    ├── history.json
    ├── README.md
    └── LICENSE

The compiled blocklist, statistics and historical
records are generated automatically.

## Reporting Issues

Please report false positives, broken sources and
other problems through GitHub Issues.

[Report an issue](https://github.com/westridaz/adguard-dns-list/issues/new)

### Potential Duplicate Issues

The [Potential Duplicates workflow](.github/workflows/potential-duplicates.yml)
uses [wow-actions/potential-duplicates](https://github.com/wow-actions/potential-duplicates)
to identify potentially related GitHub issues when a report is opened or edited.

| Setting | Value |
|---|---|
| Similarity threshold | 60% |
| Issues compared | Open and closed |
| Label | `potential-duplicate` |
| Reaction | Eyes |
| Automatic comment | Links to potentially related issues |
| Automatic issue closure | No |

Please review any suggested issues before submitting additional reports.
A similarity match is a suggestion, not proof that two issues are identical.

This workflow does not modify the DNS blocklist and is independent of
compiled rule deduplication.

## Credits

Special thanks to:

- [AdGuard Team](https://github.com/AdguardTeam)
- [AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler)
- [AdAway](https://github.com/AdAway/adaway.github.io)
- [wow-actions/potential-duplicates](https://github.com/wow-actions/potential-duplicates)
- All upstream blocklist maintainers and contributors

## Disclaimer

This blocklist is provided without warranty.
Some domains may be blocked unintentionally.

Always maintain appropriate allowlist exceptions
for services required in your environment.

Use at your own discretion.

## License

This project is licensed under the GNU General Public
License v3.0.

See [LICENSE](LICENSE) for details.

External blocklist sources remain subject to their
respective licenses and attribution requirements.
