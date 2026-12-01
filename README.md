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

A DNS filter list for blocking ads, trackers and malicious domains, built with the [AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler).

## Subscription URL

In AdGuard Home, open **Filters > DNS blocklists**, add a custom list and paste:

```text
https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt
```

[Download blocklist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt) · [Download allowlist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/allowlist.txt)

The blocklist already includes the exceptions; the separate allowlist is optional.

## Features

- Ad, tracker and malware blocking with custom local rules and external sources.
- Daily compilation, automatic duplicate removal and rule validation.
- Security audits, safety checks and automatic publication retries.
- Live website statistics, historical graphs and separate allowlist export.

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
<tr><td>Blocked domains</td><td align="right">1,656,861</td></tr>
<tr><td>Blocking rules</td><td align="right">1,658,432</td></tr>
<tr><td>Exception rules</td><td align="right">3,249</td></tr>
<tr><td>Total rules</td><td align="right">1,661,681</td></tr>
<tr><td>Unique rules</td><td align="right">1,661,681</td></tr>
<tr><td>Duplicate rules</td><td align="right">0</td></tr>
<tr><td>Sources</td><td align="right">80</td></tr>
<tr><td>File size</td><td align="right">34.76 MiB</td></tr>
<tr><td>Compiler</td><td align="right">v3.0.0</td></tr>
<tr><td>Last updated</td><td align="right">2026-12-01 10:19:15 CET</td></tr>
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
<tr><td>Previous blocking rules</td><td align="right">1,489,425</td></tr>
<tr><td>Current blocking rules</td><td align="right">1,658,432</td></tr>
<tr><td>Added rules</td><td align="right">+179,341</td></tr>
<tr><td>Removed rules</td><td align="right">-10,334</td></tr>
<tr><td>Net change</td><td align="right">+169,007</td></tr>
<tr><td>Rule-count drop</td><td align="right">0.00%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">20%</td></tr>
<tr><td>Safety status</td><td align="right">Passed</td></tr>
<tr><td>Historical records</td><td align="right">39</td></tr>
</tbody>
</table>
<!-- CHANGES_END -->

<p><a href="history.json">View historical statistics</a></p>

</td>
</tr>
</table>

Blocked domains count unique explicit domain rules, not every covered subdomain. Blocking rules may include multiple rules per domain.

## Blocklist Growth & History

![Unique blocked domains over time](assets/blocklist-growth.svg)

![Added and removed rules per compilation](assets/compilation-changes.svg)

Up to 365 successful compilations are retained. Rule changes include exceptions.

[Latest statistics (JSON)](statistics.json) · [History (JSON)](history.json)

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

## Custom Rules and Source Maintenance

Manage lists in [`blocklist/`](blocklist/) and [`allowlist/`](allowlist/).

- All `.txt` and `.list` files are discovered recursively, including custom folders.
- Directories named `external` contain public HTTPS source URLs or approved private feed identifiers. Other directories contain local rules.
- Use one entry per line; blank lines and comments are ignored.
- Keep authenticated URLs in GitHub Secrets. External allowlists are not yet supported.

[`configuration.json`](configuration.json) and temporary `.compiler-inputs/` files are generated automatically. Advanced source options are stored in [`source-settings.json`](source-settings.json). Changes to maintained lists trigger compilation.

## Automatic Updates

| Task | Schedule |
|---|---|
| Source availability check | Daily at 01:00 |
| Blocklist and allowlist compilation | Daily at 03:15 |
| Statistics, graphs and website data | After successful publication |

All scheduled times use Europe/Amsterdam (CET/CEST). The website fetches published data automatically; redeployment is only needed for website code changes.

Publication stops if validation fails or blocking rules drop by more than 20%, unless the drop is explicitly approved. The previous published lists remain available. Concurrent changes can trigger up to three compilation attempts.

[Run compilation manually](https://github.com/westridaz/adguard-dns-list/actions/workflows/compile.yml)

## Reporting Issues

[Report false positives, broken sources or other issues](https://github.com/westridaz/adguard-dns-list/issues/new).

## Credits and License

Thanks to the [AdGuard Team](https://github.com/AdguardTeam), [AdGuard Hostlist Compiler](https://github.com/AdguardTeam/HostlistCompiler), [AdAway](https://github.com/AdAway/adaway.github.io), [potential-duplicates](https://github.com/wow-actions/potential-duplicates) and all upstream list maintainers.

Licensed under [GNU GPL v3.0](LICENSE). Upstream sources retain their respective licenses and attribution requirements.

Provided without warranty; add exceptions for services you need.
