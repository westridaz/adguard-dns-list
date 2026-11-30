
# Westridaz AdGuard DNS List

[![Compile DNS Blocklist](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml)
[![Check Sources](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml)
![License](https://img.shields.io/github/license/westridaz/adguard-dns-list)
![Updates](https://img.shields.io/badge/updates-daily-blue)
![AdGuard Home](https://img.shields.io/badge/AdGuard%20Home-compatible-68bc71)

![Blocked Domains](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.blocked_domains&label=blocked%20domains&color=blue)
![Duplicates](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.duplicate_rules&label=duplicates&color=brightgreen)
![Sources](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.sources&label=sources&color=blue)
![File Size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.file_size_human&label=file%20size&color=blue)

A curated DNS blocklist project for privacy, security
and advertisement blocking.

Automatically compiled using the official
[AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler).

## Project Status

This project currently uses a small test hosts file.
Additional production blocklists will be introduced
after successful testing.

## Features

- Automatic daily compilation
- Manual compilation
- Automatic source availability checks
- DNS rule validation
- Automatic duplicate removal
- Independent duplicate verification
- Redundant subdomain compression
- Automatic blocklist statistics
- Automatic README updates
- Dynamic statistics badges
- Machine-readable JSON statistics
- Preservation of the previous blocklist when validation fails

## Subscription URL

https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt

[View / Download Blocklist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt)

## Statistics

<!-- STATS_START -->
<table>
<thead>
<tr><th>Statistic</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Unique blocked domains</td><td align="right">4,276</td></tr>
<tr><td>Total blocking rules</td><td align="right">4,276</td></tr>
<tr><td>Allowlist rules</td><td align="right">2</td></tr>
<tr><td>Total rules</td><td align="right">4,278</td></tr>
<tr><td>Unique rules</td><td align="right">4,278</td></tr>
<tr><td>Duplicate rules</td><td align="right">0</td></tr>
<tr><td>Source lists</td><td align="right">4</td></tr>
<tr><td>File size</td><td align="right">97.05 KiB</td></tr>
<tr><td>Compiler</td><td align="right">v3.0.0</td></tr>
<tr><td>Last updated</td><td align="right">2026-11-30 20:29:26 UTC</td></tr>
<tr><td>Update frequency</td><td align="right">Daily</td></tr>
</tbody>
</table>
<!-- STATS_END -->

## Blocklist Sources

<!-- SOURCES_START -->
| Source | Type | Location |
|---|---|---|
| Westridaz Test Hosts | hosts | [View source](sources/hosts.txt) |
| Westridaz Custom Blocklist | adblock | [View source](sources/custom-blocklist.txt) |
| Westridaz Custom Allowlist | adblock | [View source](sources/custom-allowlist.txt) |
| AdAway Hosts | hosts | [View source](https://raw.githubusercontent.com/AdAway/adaway.github.io/master/hosts.txt) |
<!-- SOURCES_END -->

All sources are configured in
[configuration.json](configuration.json).

## Installation

### AdGuard Home

1. Open the AdGuard Home dashboard.
2. Navigate to **Filters > DNS blocklists**.
3. Click **Add blocklist**.
4. Select **Add a custom list**.
5. Enter `Westridaz AdGuard DNS List` as the name.
6. Paste the subscription URL.
7. Save and update your filters.

## Automatic Updates

| Task | Schedule (UTC) |
|---|---|
| Source availability checks | Daily at 02:00 |
| Blocklist compilation | Daily at 03:15 |
| DNS rule validation | During compilation |
| Duplicate removal | During compilation |
| Duplicate verification | After compilation |
| Statistics generation | After compilation |
| README update | After compilation |
| Publication | After successful validation |

Manual compilation is available through GitHub Actions.

## Quality Control

Every compilation includes:

- Configuration validation
- Source availability verification
- Whitespace normalization
- Empty line and comment removal
- DNS rule validation
- Duplicate removal
- Subdomain compression
- Independent duplicate checking
- Empty blocklist protection

The previously published blocklist remains available
if compilation or validation fails.

## Repository Structure

    adguard-dns-list/
    ├── .github/
    │   └── workflows/
    │       ├── compile.yml
    │       └── check-sources.yml
    ├── scripts/
    │   ├── statistics.py
    │   └── check_sources.py
    ├── sources/
    │   └── hosts.txt
    ├── configuration.json
    ├── blocklist.txt
    ├── statistics.json
    ├── README.md
    └── LICENSE

## Machine-Readable Statistics

[View statistics.json](statistics.json)

https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/statistics.json

The domain count represents unique explicit standard
domain blocking rules. It does not include every
possible subdomain covered by those rules.

## Reporting Issues

Please report false positives, broken sources and
other problems through GitHub Issues.

[Report an issue](https://github.com/westridaz/adguard-dns-list/issues/new)

## Credits

- [AdGuard Team](https://github.com/AdguardTeam)
- [AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler)
- All future upstream blocklist maintainers

## Disclaimer

This blocklist is provided without warranty.
Use at your own discretion.

## License

This project is licensed under the GNU General Public
License v3.0.

See [LICENSE](LICENSE) for details.

External blocklist sources remain subject to their
respective licenses and attribution requirements.


## Compilation Changes

<!-- CHANGES_START -->
<table>
<thead>
<tr><th>Compilation changes</th><th>Value</th></tr>
</thead>
<tbody>
<tr><td>Previous blocking rules</td><td align="right">4,276</td></tr>
<tr><td>Current blocking rules</td><td align="right">4,276</td></tr>
<tr><td>Added rules</td><td align="right">+0</td></tr>
<tr><td>Removed rules</td><td align="right">-0</td></tr>
<tr><td>Net change</td><td align="right">+0</td></tr>
<tr><td>Rule-count drop</td><td align="right">0.00%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">20%</td></tr>
<tr><td>Safety status</td><td align="right">Passed</td></tr>
<tr><td>Historical records</td><td align="right">4</td></tr>
</tbody>
</table>
<!-- CHANGES_END -->

[View historical statistics](history.json)
