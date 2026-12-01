# Westridaz AdGuard DNS List

[![Website](https://img.shields.io/badge/website-online-39ff9a?style=for-the-badge&logo=githubpages&logoColor=00150d)](https://westridaz.github.io/adguard-dns-list/)
[![Blocking rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.blocking_rules_formatted&label=Blocking%20rules&color=blue&style=for-the-badge)](https://github.com/westridaz/adguard-dns-list/blob/main/blocklist.txt)
[![Exception rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.allowlist_rules_formatted&label=Exception%20rules&color=brightgreen&style=for-the-badge)](https://github.com/westridaz/adguard-dns-list/blob/main/allowlist.txt)

[![Compile DNS Blocklist](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml)
[![Check Sources](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml/badge.svg)](https://github.com/westridaz/adguard-dns-list/actions/workflows/check-sources.yml)
[![Automated Checks](https://github.com/westridaz/adguard-dns-list/actions/workflows/automated-checks.yml/badge.svg?branch=main)](https://github.com/westridaz/adguard-dns-list/actions/workflows/automated-checks.yml)

![Blocked domains](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.blocked_domains_formatted&label=blocked%20domains&color=blue)
![Total rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.total_rules_formatted&label=total%20rules&color=blue)
![Duplicate rules](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.duplicate_rules_formatted&label=duplicate%20rules&color=brightgreen)
![Sources](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fwestridaz%2Fadguard-dns-list%2Fmain%2Fstatistics.json&query=%24.sources_formatted&label=sources&color=blue)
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

[View / Download Blocklist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt) · [Compiled allowlist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/allowlist.txt)

The combined blocklist already includes all compiled exceptions. The separate
allowlist is provided for inspection or optional use; it is not required.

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
<tr><td>Blocked domains</td><td align="right">1,487,854</td></tr>
<tr><td>Blocking rules</td><td align="right">1,489,425</td></tr>
<tr><td>Exception rules</td><td align="right">3,249</td></tr>
<tr><td>Total rules</td><td align="right">1,492,674</td></tr>
<tr><td>Unique rules</td><td align="right">1,492,674</td></tr>
<tr><td>Duplicate rules</td><td align="right">0</td></tr>
<tr><td>Sources</td><td align="right">80</td></tr>
<tr><td>File size</td><td align="right">31.35 MiB</td></tr>
<tr><td>Compiler</td><td align="right">v3.0.0</td></tr>
<tr><td>Last updated</td><td align="right">2026-12-01 02:48:50 UTC</td></tr>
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
<tr><td>Previous blocking rules</td><td align="right">1,489,373</td></tr>
<tr><td>Current blocking rules</td><td align="right">1,489,425</td></tr>
<tr><td>Added rules</td><td align="right">+54</td></tr>
<tr><td>Removed rules</td><td align="right">-2</td></tr>
<tr><td>Net change</td><td align="right">+52</td></tr>
<tr><td>Rule-count drop</td><td align="right">0.00%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">20%</td></tr>
<tr><td>Safety status</td><td align="right">Passed</td></tr>
<tr><td>Historical records</td><td align="right">37</td></tr>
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
**Total sources: 80** · **Private: 2** · **Public: 3** · **External: 75**

### 🔒 Private Sources

| Source | Type | Location |
|---|---|---|
| **🔒 Private — ThreatFox Malware Domains** | hosts | [Official website](https://threatfox.abuse.ch/) |
| **🔒 Private — URLhaus Malware Domains** | hosts | [Official website](https://urlhaus.abuse.ch/) |

### 🌐 Public Sources

| Source | Type | Location |
|---|---|---|
| Westridaz Test Hosts | hosts | [View source](blocklist/internal/blocklist.internal.hosts.list) |
| Westridaz Custom Blocklist | adblock | [View source](blocklist/internal/blocklist.internal.domains.list) |
| Westridaz Custom Allowlist | adblock | [View source](allowlist/internal/allowlist.internal.domains.list) |

<details>
<summary><strong>View all 75 external blocklist sources</strong></summary>

| Source | Type | Location |
|---|---|---|
| AdAway Hosts | hosts | [View source](https://raw.githubusercontent.com/AdAway/adaway.github.io/master/hosts.txt) |
| ABP Anti-Circumvention Filters | adblock | [View source](https://easylist-downloads.adblockplus.org/abp-filters-anti-cv.txt) |
| Ad filter list by Disconnect | adblock | [View source](https://s3.amazonaws.com/lists.disconnect.me/simple_ad.txt) |
| Adblock Warning Removal List | adblock | [View source](https://easylist-downloads.adblockplus.org/antiadblockfilters.txt) |
| AdGuard CNAME disguised trackers list | adblock | [View source](https://raw.githubusercontent.com/AdguardTeam/cname-trackers/master/data/combined_disguised_trackers.txt) |
| AdGuard DNS filter | adblock | [View source](https://adguardteam.github.io/AdGuardSDNSFilter/Filters/filter.txt) |
| AdGuard MobileFilter | adblock | [View source](https://raw.githubusercontent.com/AdguardTeam/AdguardFilters/master/MobileFilter/sections/specific_app.txt) |
| anudeepND - Adservers | hosts | [View source](https://raw.githubusercontent.com/anudeepND/blacklist/master/adservers.txt) |
| anudeepND - Facebook | hosts | [View source](https://raw.githubusercontent.com/anudeepND/blacklist/master/facebook.txt) |
| BarbBlock | hosts | [View source](https://paulgb.github.io/BarbBlock/blacklists/hosts-file.txt) |
| bigdargon - hostsVN | hosts | [View source](https://raw.githubusercontent.com/bigdargon/hostsVN/master/hosts) |
| CHN: anti-AD | adblock | [View source](https://anti-ad.net/easylist.txt) |
| Dandelion Sprout&#x27;s Anti-Malware List (for AdGuard Home, and for AdGuard for Android/Windows&#x27; DNS filtering) | adblock | [View source](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/Alternate%20versions%20Anti-Malware%20List/AntiMalwareAdGuardHome.txt) |
| Easylist Cookie List | adblock | [View source](https://secure.fanboy.co.nz/fanboy-cookiemonster.txt) |
| EasyPrivacy | adblock | [View source](https://easylist.to/easylist/easyprivacy.txt) |
| ethanr - DNS-Blacklists | adblock | [View source](https://bitbucket.org/ethanr/dns-blacklists/raw/8575c9f96e5b4a1308f2f12394abd86d0927a4a0/bad_lists/Mandiant_APT1_Report_Appendix_D.txt) |
| FadeMind - Additional Risks | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Risk/hosts) |
| FadeMind - Hosts Extra (Spam Hosts) | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Spam/hosts) |
| FadeMind - hosts.extras/add.2o7Net | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.2o7Net/hosts) |
| FadeMind - UncheckyAds | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/UncheckyAds/hosts) |
| Firebog - AdGuardDNS | adblock | [View source](https://v.firebog.net/hosts/AdguardDNS.txt) |
| Firebog - Admiral | adblock | [View source](https://v.firebog.net/hosts/Admiral.txt) |
| Firebog - Easylist | adblock | [View source](https://v.firebog.net/hosts/Easylist.txt) |
| Firebog - Easyprivacy | adblock | [View source](https://v.firebog.net/hosts/Easyprivacy.txt) |
| Firebog - Neohostsbasic | adblock | [View source](https://v.firebog.net/hosts/neohostsbasic.txt) |
| Firebog - Personal Blocklist by WaLLy3K | adblock | [View source](https://v.firebog.net/hosts/static/w3kbl.txt) |
| Firebog - Prigent Crypto | adblock | [View source](https://v.firebog.net/hosts/Prigent-Crypto.txt) |
| Firebog - Prigent Malware | adblock | [View source](https://v.firebog.net/hosts/Prigent-Malware.txt) |
| Firebog - Prigent-Ads | adblock | [View source](https://v.firebog.net/hosts/Prigent-Ads.txt) |
| FR: French filters RedFlagDomains | adblock | [View source](https://dl.red.flag.domains/red.flag.domains.txt) |
| Game Console Adblock List | adblock | [View source](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/GameConsoleAdblockList.txt) |
| HaGeZi&#x27;s DoH/VPN/TOR/Proxy Bypass DNS Blocklist | adblock | [View source](https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/doh-vpn-proxy-bypass.txt) |
| HaGeZi&#x27;s Fake DNS Blocklist | adblock | [View source](https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/fake.txt) |
| HaGeZi&#x27;s Multi DNS Blocklist | adblock | [View source](https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/multi.txt) |
| HaGeZi&#x27;s Threat Intelligence Feeds DNS Blocklist | adblock | [View source](https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/tif.txt) |
| IDN: ABPindo | adblock | [View source](https://raw.githubusercontent.com/ABPindo/indonesianadblockrules/master/subscriptions/abpindo.txt) |
| IRN: Unwanted Iranian domains | adblock | [View source](https://raw.githubusercontent.com/DRSDavidSoft/additional-hosts/master/domains/blacklist/unwanted-iranian.txt) |
| jdlingyu - ad-wars | hosts | [View source](https://raw.githubusercontent.com/jdlingyu/ad-wars/master/hosts) |
| KOR: YousList | hosts | [View source](https://raw.githubusercontent.com/yous/YousList/master/hosts.txt) |
| Lightswitch05 - Ads and Tracking | hosts | [View source](https://www.github.developerdan.com/hosts/lists/ads-and-tracking-extended.txt) |
| Lightswitch05 - AMP Hosts | hosts | [View source](https://www.github.developerdan.com/hosts/lists/amp-hosts-extended.txt) |
| Lightswitch05 - Dating Services | hosts | [View source](https://www.github.developerdan.com/hosts/lists/dating-services-extended.txt) |
| Lightswitch05 - Facebook | hosts | [View source](https://www.github.developerdan.com/hosts/lists/facebook-extended.txt) |
| Lightswitch05 - Tracking Aggressive | hosts | [View source](https://www.github.developerdan.com/hosts/lists/tracking-aggressive-extended.txt) |
| Malvertising list by Disconnect | adblock | [View source](https://s3.amazonaws.com/lists.disconnect.me/simple_malvertising.txt) |
| Matomo - Referrer Spam Blacklist | adblock | [View source](https://raw.githubusercontent.com/matomo-org/referrer-spam-blacklist/master/spammers.txt) |
| Matomo.org - referrer spammers | adblock | [View source](https://raw.githubusercontent.com/matomo-org/referrer-spam-list/master/spammers.txt) |
| MKD: Macedonian Pi-hole Blocklist | adblock | [View source](https://raw.githubusercontent.com/cchevy/macedonian-pi-hole-blocklist/master/hosts.txt) |
| NLD: Easylist | adblock | [View source](https://easylist-downloads.adblockplus.org/easylistdutch.txt) |
| NoCoin Filter List | hosts | [View source](https://raw.githubusercontent.com/hoshsadiq/adblock-nocoin-list/master/hosts.txt) |
| NOR: Dandelion Sprouts nordiske filtre | adblock | [View source](https://raw.githubusercontent.com/DandelionSprout/adfilt/master/NorwegianExperimentalList%20alternate%20versions/NordicFiltersAdGuardHome.txt) |
| NoTrack Malware Blocklist | adblock | [View source](https://gitlab.com/quidsup/notrack-blocklists/raw/master/notrack-malware.txt) |
| OISD Big List | adblock | [View source](https://big.oisd.nl) |
| Online Malicious URL Blocklist (AdGuard Home) | adblock | [View source](https://malware-filter.gitlab.io/malware-filter/urlhaus-filter-agh.txt) |
| Perflyst and Dandelion Sprout&#x27;s Smart-TV Blocklist | adblock | [View source](https://raw.githubusercontent.com/Perflyst/PiHoleBlocklist/master/SmartTV-AGH.txt) |
| Peter Lowe&#x27;s List | adblock | [View source](https://pgl.yoyo.org/adservers/serverlist.php?hostformat=adblockplus&showintro=1&mimetype=plaintext) |
| Phishing URL Blocklist (AdGuard Home) | adblock | [View source](https://malware-filter.gitlab.io/malware-filter/phishing-filter-agh.txt) |
| POL: Polish filters for Pi hole | hosts | [View source](https://raw.githubusercontent.com/MajkiIT/polish-ads-filter/master/polish-pihole-filters/hostfile.txt) |
| PolishFiltersTeam - KADhosts | hosts | [View source](https://raw.githubusercontent.com/PolishFiltersTeam/KADhosts/master/KADhosts.txt) |
| RooneyMcNibNug - PiHole Stuff (SNAFU) | adblock | [View source](https://raw.githubusercontent.com/RooneyMcNibNug/pihole-stuff/master/SNAFU.txt) |
| Scam Blocklist by DurableNapkin | adblock | [View source](https://raw.githubusercontent.com/durablenapkin/scamblocklist/master/adguard.txt) |
| Spam404 - Adblock List | adblock | [View source](https://raw.githubusercontent.com/Spam404/lists/master/adblock-list.txt) |
| Spam404 - Main Blacklist | adblock | [View source](https://raw.githubusercontent.com/Spam404/lists/master/main-blacklist.txt) |
| StevenBlack - Hosts | hosts | [View source](https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts) |
| SWE: Frellwit&#x27;s Swedish Hosts File | hosts | [View source](https://raw.githubusercontent.com/lassekongo83/Frellwits-filter-lists/master/Frellwits-Swedish-Hosts-File.txt) |
| The Big List of Hacked Malware Web Sites | hosts | [View source](https://raw.githubusercontent.com/mitchellkrogza/The-Big-List-of-Hacked-Malware-Web-Sites/master/hosts) |
| uBlock filters - Default | adblock | [View source](https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/filters.txt) |
| uBlock filters – Badware risks | adblock | [View source](https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/badware.txt) |
| uBlock filters – Privacy | adblock | [View source](https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/privacy.txt) |
| uBlock filters – Resource abuse | adblock | [View source](https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/resource-abuse.txt) |
| uBlock filters – Unbreak | adblock | [View source](https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/unbreak.txt) |
| VeleSila - yhosts | hosts | [View source](https://raw.githubusercontent.com/VeleSila/yhosts/master/hosts) |
| VNM: ABPVN List | hosts | [View source](https://abpvn.com/android/abpvn.txt) |
| WindowsSpyBlocker - Hosts spy rules | hosts | [View source](https://raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/master/data/hosts/spy.txt) |
| Winhelp MVPS Hosts | hosts | [View source](https://winhelp2002.mvps.org/hosts.txt) |

</details>

<!-- SOURCES_END -->

Source lists are maintained in [blocklist/](blocklist/) and [allowlist/](allowlist/).
[configuration.json](configuration.json) is generated automatically; existing
source-specific settings are retained in [source-settings.json](source-settings.json).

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

## Custom Rules and Source Maintenance

| File | Purpose |
|---|---|
| [Internal hosts](blocklist/internal/blocklist.internal.hosts.list) | Hosts entries or bare domains |
| [Internal blocklist](blocklist/internal/blocklist.internal.domains.list) | Domains or existing AdGuard blocking rules |
| [Internal allowlist](allowlist/internal/allowlist.internal.domains.list) | Domains or existing AdGuard exceptions |
| [External hosts](blocklist/external/blocklist.external.hosts.list) | Public hosts URLs |
| [External AdGuard lists](blocklist/external/blocklist.external.adblock.list) | Public AdGuard-format URLs |
| [Private feeds](blocklist/external/blocklist.external.private.list) | Secret identifiers only |

Add one domain or URL per line. Blank lines and comments are ignored.
Do not put authenticated URLs in the public files. Existing source options are
preserved in `source-settings.json`. The external allowlist files are reserved
for a future conversion feature and must remain empty for now.

Compiler inputs are generated temporarily in `.compiler-inputs/` and are not committed. Changes to the maintained lists trigger automatic compilation.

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
    ├── .github/workflows/
    ├── blocklist/
    │   ├── internal/
    │   └── external/
    ├── allowlist/
    │   ├── internal/
    │   └── external/
    ├── scripts/
    ├── site/
    ├── assets/
    ├── source-settings.json
    ├── configuration.json       # Generated
    ├── blocklist.txt            # Combined blocking and exception rules
    ├── allowlist.txt            # Compiled exceptions
    ├── statistics.json
    ├── history.json
    ├── README.md
    └── LICENSE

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
