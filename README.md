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

## Subscription URLs

### Blocklist

In AdGuard Home, open **Filters > DNS blocklists**, add a custom list and paste:

```
https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt
```

### Allowlist (optional)

In AdGuard Home, open **Filters > DNS allowlists**, add a custom list and paste:

```
https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/allowlist.txt
```

[Download blocklist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/blocklist.txt) · [Download allowlist](https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/allowlist.txt)

The blocklist already includes all exception rules, so the separate allowlist is optional.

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
<tr><td>Blocked domains</td><td align="right">2,221,774</td></tr>
<tr><td>Blocking rules</td><td align="right">2,221,883</td></tr>
<tr><td>Exception rules</td><td align="right">3,477</td></tr>
<tr><td>Total rules</td><td align="right">2,225,360</td></tr>
<tr><td>Unique rules</td><td align="right">2,225,360</td></tr>
<tr><td>Duplicate rules</td><td align="right">0</td></tr>
<tr><td>Sources</td><td align="right">139</td></tr>
<tr><td>File size</td><td align="right">49.47 MiB</td></tr>
<tr><td>Compiler</td><td align="right">v3.0.0</td></tr>
<tr><td>Last updated</td><td align="right">2026-12-03 01:24:55 CET</td></tr>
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
<tr><td>Previous blocking rules</td><td align="right">2,221,201</td></tr>
<tr><td>Current blocking rules</td><td align="right">2,221,883</td></tr>
<tr><td>Added rules</td><td align="right">+2,338</td></tr>
<tr><td>Removed rules</td><td align="right">-1,656</td></tr>
<tr><td>Net change</td><td align="right">+682</td></tr>
<tr><td>Rule-count drop</td><td align="right">0.00%</td></tr>
<tr><td>Maximum allowed drop</td><td align="right">20%</td></tr>
<tr><td>Safety status</td><td align="right">Passed</td></tr>
<tr><td>Historical records</td><td align="right">67</td></tr>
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
**Total sources: 139** · **Private: 2** · **Public: 67** · **External blocklists: 51** · **External allowlists: 19**

### 🔒 Private Sources

| Source | Type | Location |
|---|---|---|
| **🔒 Private — ThreatFox Malware Domains** | hosts | [Official website](https://threatfox.abuse.ch/) |
| **🔒 Private — URLhaus Malware Domains** | hosts | [Official website](https://urlhaus.abuse.ch/) |

<details>
<summary><strong>View all 67 public internal sources</strong></summary>

| Source | Type | Location |
|---|---|---|
| Westridaz Test Hosts | hosts | [View source](blocklist/internal/blocklist.internal.hosts.list) |
| Westridaz Custom Blocklist | adblock | [View source](blocklist/internal/blocklist.internal.domains.list) |
| Westridaz Custom Allowlist | adblock | [View source](allowlist/internal/allowlist.internal.domains.list) |
| Westridaz blocklist/custom/scam.txt | adblock | [View source](blocklist/custom/scam.txt) |
| Westridaz blocklist/custom/services/amazon.txt | adblock | [View source](blocklist/custom/services/amazon.txt) |
| Westridaz blocklist/custom/services/apple.txt | adblock | [View source](blocklist/custom/services/apple.txt) |
| Westridaz blocklist/custom/services/sonos.txt | adblock | [View source](blocklist/custom/services/sonos.txt) |
| Westridaz blocklist/custom/services/urban-vpn.txt | adblock | [View source](blocklist/custom/services/urban-vpn.txt) |
| Westridaz allowlist/custom/cdn/akamai.txt | adblock | [View source](allowlist/custom/cdn/akamai.txt) |
| Westridaz allowlist/custom/cdn/aliexpress.txt | adblock | [View source](allowlist/custom/cdn/aliexpress.txt) |
| Westridaz allowlist/custom/cdn/amazon.txt | adblock | [View source](allowlist/custom/cdn/amazon.txt) |
| Westridaz allowlist/custom/cdn/buffer.txt | adblock | [View source](allowlist/custom/cdn/buffer.txt) |
| Westridaz allowlist/custom/cdn/cloudflare.txt | adblock | [View source](allowlist/custom/cdn/cloudflare.txt) |
| Westridaz allowlist/custom/cdn/embedly.txt | adblock | [View source](allowlist/custom/cdn/embedly.txt) |
| Westridaz allowlist/custom/cdn/fastly.txt | adblock | [View source](allowlist/custom/cdn/fastly.txt) |
| Westridaz allowlist/custom/cdn/https-everywhere.txt | adblock | [View source](allowlist/custom/cdn/https-everywhere.txt) |
| Westridaz allowlist/custom/cdn/jsdelivr.txt | adblock | [View source](allowlist/custom/cdn/jsdelivr.txt) |
| Westridaz allowlist/custom/cdn/optimizely.txt | adblock | [View source](allowlist/custom/cdn/optimizely.txt) |
| Westridaz allowlist/custom/cdn/runescape.txt | adblock | [View source](allowlist/custom/cdn/runescape.txt) |
| Westridaz allowlist/custom/cdn/woopic.txt | adblock | [View source](allowlist/custom/cdn/woopic.txt) |
| Westridaz allowlist/custom/dns/akadns.txt | adblock | [View source](allowlist/custom/dns/akadns.txt) |
| Westridaz allowlist/custom/dns/no-ip.txt | adblock | [View source](allowlist/custom/dns/no-ip.txt) |
| Westridaz allowlist/custom/government/fr.txt | adblock | [View source](allowlist/custom/government/fr.txt) |
| Westridaz allowlist/custom/services/adobe.txt | adblock | [View source](allowlist/custom/services/adobe.txt) |
| Westridaz allowlist/custom/services/amazon.txt | adblock | [View source](allowlist/custom/services/amazon.txt) |
| Westridaz allowlist/custom/services/apple.txt | adblock | [View source](allowlist/custom/services/apple.txt) |
| Westridaz allowlist/custom/services/ccm.txt | adblock | [View source](allowlist/custom/services/ccm.txt) |
| Westridaz allowlist/custom/services/coinbase.txt | adblock | [View source](allowlist/custom/services/coinbase.txt) |
| Westridaz allowlist/custom/services/debian.txt | adblock | [View source](allowlist/custom/services/debian.txt) |
| Westridaz allowlist/custom/services/disney-plus.txt | adblock | [View source](allowlist/custom/services/disney-plus.txt) |
| Westridaz allowlist/custom/services/dropbox.txt | adblock | [View source](allowlist/custom/services/dropbox.txt) |
| Westridaz allowlist/custom/services/facebook.txt | adblock | [View source](allowlist/custom/services/facebook.txt) |
| Westridaz allowlist/custom/services/giphy.txt | adblock | [View source](allowlist/custom/services/giphy.txt) |
| Westridaz allowlist/custom/services/github.txt | adblock | [View source](allowlist/custom/services/github.txt) |
| Westridaz allowlist/custom/services/google.txt | adblock | [View source](allowlist/custom/services/google.txt) |
| Westridaz allowlist/custom/services/gravatar.txt | adblock | [View source](allowlist/custom/services/gravatar.txt) |
| Westridaz allowlist/custom/services/groupeseb.txt | adblock | [View source](allowlist/custom/services/groupeseb.txt) |
| Westridaz allowlist/custom/services/ipify.txt | adblock | [View source](allowlist/custom/services/ipify.txt) |
| Westridaz allowlist/custom/services/jeux-video-com.txt | adblock | [View source](allowlist/custom/services/jeux-video-com.txt) |
| Westridaz allowlist/custom/services/lets-encrypt.txt | adblock | [View source](allowlist/custom/services/lets-encrypt.txt) |
| Westridaz allowlist/custom/services/linkedin.txt | adblock | [View source](allowlist/custom/services/linkedin.txt) |
| Westridaz allowlist/custom/services/microsoft.txt | adblock | [View source](allowlist/custom/services/microsoft.txt) |
| Westridaz allowlist/custom/services/mozilla.txt | adblock | [View source](allowlist/custom/services/mozilla.txt) |
| Westridaz allowlist/custom/services/netflix.txt | adblock | [View source](allowlist/custom/services/netflix.txt) |
| Westridaz allowlist/custom/services/nintendo.txt | adblock | [View source](allowlist/custom/services/nintendo.txt) |
| Westridaz allowlist/custom/services/nvidia.txt | adblock | [View source](allowlist/custom/services/nvidia.txt) |
| Westridaz allowlist/custom/services/pinterest.txt | adblock | [View source](allowlist/custom/services/pinterest.txt) |
| Westridaz allowlist/custom/services/placeholder.txt | adblock | [View source](allowlist/custom/services/placeholder.txt) |
| Westridaz allowlist/custom/services/playstation.txt | adblock | [View source](allowlist/custom/services/playstation.txt) |
| Westridaz allowlist/custom/services/plex.txt | adblock | [View source](allowlist/custom/services/plex.txt) |
| Westridaz allowlist/custom/services/reddit.txt | adblock | [View source](allowlist/custom/services/reddit.txt) |
| Westridaz allowlist/custom/services/rockstargames.txt | adblock | [View source](allowlist/custom/services/rockstargames.txt) |
| Westridaz allowlist/custom/services/salesforce.txt | adblock | [View source](allowlist/custom/services/salesforce.txt) |
| Westridaz allowlist/custom/services/samsung.txt | adblock | [View source](allowlist/custom/services/samsung.txt) |
| Westridaz allowlist/custom/services/snapchat.txt | adblock | [View source](allowlist/custom/services/snapchat.txt) |
| Westridaz allowlist/custom/services/soundcloud.txt | adblock | [View source](allowlist/custom/services/soundcloud.txt) |
| Westridaz allowlist/custom/services/spotify.txt | adblock | [View source](allowlist/custom/services/spotify.txt) |
| Westridaz allowlist/custom/services/streamelements.txt | adblock | [View source](allowlist/custom/services/streamelements.txt) |
| Westridaz allowlist/custom/services/ted.txt | adblock | [View source](allowlist/custom/services/ted.txt) |
| Westridaz allowlist/custom/services/twitter.txt | adblock | [View source](allowlist/custom/services/twitter.txt) |
| Westridaz allowlist/custom/services/ubisoft.txt | adblock | [View source](allowlist/custom/services/ubisoft.txt) |
| Westridaz allowlist/custom/services/whatsapp.txt | adblock | [View source](allowlist/custom/services/whatsapp.txt) |
| Westridaz allowlist/custom/services/wikimedia.txt | adblock | [View source](allowlist/custom/services/wikimedia.txt) |
| Westridaz allowlist/custom/services/wordpress.txt | adblock | [View source](allowlist/custom/services/wordpress.txt) |
| Westridaz allowlist/custom/services/xiaomi.txt | adblock | [View source](allowlist/custom/services/xiaomi.txt) |
| Westridaz allowlist/custom/services/youtube.txt | adblock | [View source](allowlist/custom/services/youtube.txt) |
| Westridaz allowlist/custom/url-shorteners.txt | adblock | [View source](allowlist/custom/url-shorteners.txt) |

</details>

<details>
<summary><strong>View all 51 external blocklist sources</strong></summary>

| Source | Type | Location |
|---|---|---|
| AdAway Hosts | hosts | [View source](https://raw.githubusercontent.com/AdAway/adaway.github.io/master/hosts.txt) |
| AdGuard CNAME disguised trackers list | adblock | [View source](https://raw.githubusercontent.com/AdguardTeam/cname-trackers/master/data/combined_disguised_trackers.txt) |
| anudeepND - Adservers | hosts | [View source](https://raw.githubusercontent.com/anudeepND/blacklist/master/adservers.txt) |
| anudeepND - Facebook | hosts | [View source](https://raw.githubusercontent.com/anudeepND/blacklist/master/facebook.txt) |
| BarbBlock | hosts | [View source](https://paulgb.github.io/BarbBlock/blacklists/hosts-file.txt) |
| bigdargon - hostsVN | hosts | [View source](https://raw.githubusercontent.com/bigdargon/hostsVN/master/hosts) |
| FadeMind - Additional Risks | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Risk/hosts) |
| FadeMind - Hosts Extra (Spam Hosts) | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Spam/hosts) |
| FadeMind - hosts.extras/add.2o7Net | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.2o7Net/hosts) |
| FadeMind - UncheckyAds | hosts | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/UncheckyAds/hosts) |
| jdlingyu - ad-wars | hosts | [View source](https://raw.githubusercontent.com/jdlingyu/ad-wars/master/hosts) |
| KOR: YousList | hosts | [View source](https://raw.githubusercontent.com/yous/YousList/master/hosts.txt) |
| Lightswitch05 - Ads and Tracking | hosts | [View source](https://www.github.developerdan.com/hosts/lists/ads-and-tracking-extended.txt) |
| Lightswitch05 - AMP Hosts | hosts | [View source](https://www.github.developerdan.com/hosts/lists/amp-hosts-extended.txt) |
| Lightswitch05 - Dating Services | hosts | [View source](https://www.github.developerdan.com/hosts/lists/dating-services-extended.txt) |
| Lightswitch05 - Facebook | hosts | [View source](https://www.github.developerdan.com/hosts/lists/facebook-extended.txt) |
| Lightswitch05 - Tracking Aggressive | hosts | [View source](https://www.github.developerdan.com/hosts/lists/tracking-aggressive-extended.txt) |
| NoCoin Filter List | hosts | [View source](https://raw.githubusercontent.com/hoshsadiq/adblock-nocoin-list/master/hosts.txt) |
| OISD Big List | adblock | [View source](https://big.oisd.nl) |
| Perflyst and Dandelion Sprout&#x27;s Smart-TV Blocklist | adblock | [View source](https://raw.githubusercontent.com/Perflyst/PiHoleBlocklist/master/SmartTV-AGH.txt) |
| POL: Polish filters for Pi hole | hosts | [View source](https://raw.githubusercontent.com/MajkiIT/polish-ads-filter/master/polish-pihole-filters/hostfile.txt) |
| PolishFiltersTeam - KADhosts | hosts | [View source](https://raw.githubusercontent.com/PolishFiltersTeam/KADhosts/master/KADhosts.txt) |
| StevenBlack - Hosts | hosts | [View source](https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts) |
| SWE: Frellwit&#x27;s Swedish Hosts File | hosts | [View source](https://raw.githubusercontent.com/lassekongo83/Frellwits-filter-lists/master/Frellwits-Swedish-Hosts-File.txt) |
| The Big List of Hacked Malware Web Sites | hosts | [View source](https://raw.githubusercontent.com/mitchellkrogza/The-Big-List-of-Hacked-Malware-Web-Sites/master/hosts) |
| VeleSila - yhosts | hosts | [View source](https://raw.githubusercontent.com/VeleSila/yhosts/master/hosts) |
| VNM: ABPVN List | hosts | [View source](https://abpvn.com/android/abpvn.txt) |
| WindowsSpyBlocker - Hosts spy rules | hosts | [View source](https://raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/master/data/hosts/spy.txt) |
| Winhelp MVPS Hosts | hosts | [View source](https://winhelp2002.mvps.org/hosts.txt) |
| adguardteam.github.io/AdguardFilters/BaseFilter/sections/adservers.txt | adblock | [View source](https://adguardteam.github.io/AdguardFilters/BaseFilter/sections/adservers.txt) |
| adguardteam.github.io/AdguardFilters/MobileFilter/sections/adservers.txt | adblock | [View source](https://adguardteam.github.io/AdguardFilters/MobileFilter/sections/adservers.txt) |
| raw.githubusercontent.com/easylist/easylist/master/easylist/easylist_adservers.txt | adblock | [View source](https://raw.githubusercontent.com/easylist/easylist/master/easylist/easylist_adservers.txt) |
| adaway.org/hosts.txt | adblock | [View source](https://adaway.org/hosts.txt) |
| pgl.yoyo.org/adservers/serverlist.php | adblock | [View source](https://pgl.yoyo.org/adservers/serverlist.php?hostformat=hosts&showintro=0&mimetype=plaintext) |
| raw.githubusercontent.com/FadeMind/hosts.extras/master/CoinBlockerList/hosts | adblock | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/CoinBlockerList/hosts) |
| raw.githubusercontent.com/FadeMind/hosts.extras/master/GoodbyeAds-YouTube-Adblock-Extension/hosts | adblock | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/GoodbyeAds-YouTube-Adblock-Extension/hosts) |
| raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Dead/hosts | adblock | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/add.Dead/hosts) |
| raw.githubusercontent.com/anudeepND/blacklist/master/CoinMiner.txt | adblock | [View source](https://raw.githubusercontent.com/anudeepND/blacklist/master/CoinMiner.txt) |
| raw.githubusercontent.com/Yhonay/antipopads/master/hosts | adblock | [View source](https://raw.githubusercontent.com/Yhonay/antipopads/master/hosts) |
| raw.githubusercontent.com/FadeMind/hosts.extras/master/antipopads-re/hosts | adblock | [View source](https://raw.githubusercontent.com/FadeMind/hosts.extras/master/antipopads-re/hosts) |
| blocklistproject.github.io/Lists/ads.txt | adblock | [View source](https://blocklistproject.github.io/Lists/ads.txt) |
| blocklistproject.github.io/Lists/piracy.txt | adblock | [View source](https://blocklistproject.github.io/Lists/piracy.txt) |
| blocklistproject.github.io/Lists/ransomware.txt | adblock | [View source](https://blocklistproject.github.io/Lists/ransomware.txt) |
| blocklistproject.github.io/Lists/tracking.txt | adblock | [View source](https://blocklistproject.github.io/Lists/tracking.txt) |
| blocklistproject.github.io/Lists/scam.txt | adblock | [View source](https://blocklistproject.github.io/Lists/scam.txt) |
| blocklistproject.github.io/Lists/phishing.txt | adblock | [View source](https://blocklistproject.github.io/Lists/phishing.txt) |
| blocklistproject.github.io/Lists/abuse.txt | adblock | [View source](https://blocklistproject.github.io/Lists/abuse.txt) |
| blocklistproject.github.io/Lists/fraud.txt | adblock | [View source](https://blocklistproject.github.io/Lists/fraud.txt) |
| blocklistproject.github.io/Lists/porn.txt | adblock | [View source](https://blocklistproject.github.io/Lists/porn.txt) |
| hblock.molinero.dev/hosts_domains.txt | adblock | [View source](https://hblock.molinero.dev/hosts_domains.txt) |
| raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/refs/heads/master/data/hosts/spy.txt | adblock | [View source](https://raw.githubusercontent.com/crazy-max/WindowsSpyBlocker/refs/heads/master/data/hosts/spy.txt) |

</details>

<details>
<summary><strong>View all 19 external allowlist sources</strong></summary>

| Source | Type | Location |
|---|---|---|
| ipfs_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/ipfs_whitelist.txt) |
| linux_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/linux_whitelist.txt) |
| redirectors_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/redirectors_whitelist.txt) |
| remote_access_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/remote_access_whitelist.txt) |
| brave_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Apps/brave_whitelist.txt) |
| discord_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Apps/discord_whitelist.txt) |
| games_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Entertainment/games_whitelist.txt) |
| password_managers_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Managers/password_managers_whitelist.txt) |
| apple_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Organizations/apple_whitelist.txt) |
| microsoft_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Organizations/microsoft_whitelist.txt) |
| mozilla_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Organizations/mozilla_whitelist.txt) |
| nvidia_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Organizations/nvidia_whitelist.txt) |
| payment_providers_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Shopping/payment_providers_whitelist.txt) |
| cloud_storage_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/cloud_storage_whitelist.txt) |
| coding_whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/hl2guide/AdGuard-Home-Whitelist/main/Modules/Tech/coding_whitelist.txt) |
| exceptions.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/AdguardTeam/AdGuardSDNSFilter/refs/heads/master/Filters/exceptions.txt) |
| whitelist.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/GoodnessJSON/PiHole-Whitelist/refs/heads/master/lists/whitelist.txt) |
| optional-list.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/GoodnessJSON/PiHole-Whitelist/master/lists/optional-list.txt) |
| official-domains.txt | adblock (allowlist) | [View source](https://raw.githubusercontent.com/Dogino/Discord-Phishing-URLs/main/official-domains.txt) |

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
