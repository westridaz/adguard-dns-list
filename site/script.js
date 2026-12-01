'use strict';
const repo = 'https://github.com/westridaz/adguard-dns-list';
const raw = 'https://raw.githubusercontent.com/westridaz/adguard-dns-list/main/';
const byId = id => document.getElementById(id);
const numberFormat = new Intl.NumberFormat('en-US');
// Format the published UTC timestamp in Amsterdam, including daylight saving time.
function formatAmsterdamTimestamp(value) {
  if (typeof value !== 'string') return null;
  const match = /^(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2}:\d{2}) UTC$/.exec(value);
  const date = new Date(match ? `${match[1]}T${match[2]}Z` : value);
  if (!Number.isFinite(date.getTime()) || (!match && !/(?:Z|[+-]\d{2}:\d{2})$/i.test(value))) return null;
  const parts = new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Europe/Amsterdam', year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23', timeZoneName: 'shortOffset'
  }).formatToParts(date);
  const p = Object.fromEntries(parts.map(({type, value}) => [type, value]));
  const zone = p.timeZoneName === 'GMT+2' ? 'CEST' : p.timeZoneName === 'GMT+1' ? 'CET' : p.timeZoneName;
  return `${p.year}-${p.month}-${p.day} ${p.hour}:${p.minute}:${p.second} ${zone}`;
}
async function getJSON(path) {
  const response = await fetch(raw + path, {cache: 'no-store', credentials: 'omit'});
  if (!response.ok) throw new Error('Public data unavailable');
  return response.json();
}
async function loadStats() {
  try {
    const stats = await getJSON('statistics.json');
    document.querySelectorAll('[data-stat]').forEach(node => {
      const value = stats[node.dataset.stat];
      node.textContent = typeof value === 'number' ? numberFormat.format(value) : typeof value === 'string' ? value : '—';
    });
    const localTimestamp = formatAmsterdamTimestamp(stats.last_updated);
    byId('data-status').textContent = 'Latest published statistics · ' +
      (localTimestamp || stats.last_updated || 'Timestamp unavailable');
    const version = encodeURIComponent(stats.last_updated || Date.now());
    byId('growth').src = raw + 'assets/blocklist-growth.svg?v=' + version;
    byId('changes').src = raw + 'assets/compilation-changes.svg?v=' + version;
  } catch {
    byId('data-status').textContent = 'Live statistics unavailable. See the GitHub repository for published data.';
    byId('growth').src = raw + 'assets/blocklist-growth.svg';
    byId('changes').src = raw + 'assets/compilation-changes.svg';
  }
}
const privateSites = new Map([
  ['.compiler-inputs/private/threatfox.txt', 'https://threatfox.abuse.ch/'],
  ['.compiler-inputs/private/urlhaus.txt', 'https://urlhaus.abuse.ch/']
]);
function renderSources(id, entries) {
  const list = byId(id);
  list.replaceChildren();
  for (const entry of entries) {
    const li = document.createElement('li');
    const info = document.createElement('div');
    info.textContent = entry.name;
    const type = document.createElement('small');
    type.textContent = entry.type;
    info.append(type);
    li.append(info);
    if (entry.href) {
      const link = document.createElement('a');
      link.href = entry.href;
      link.textContent = entry.label;
      li.append(link);
    }
    list.append(li);
  }
  if (!entries.length) {
    const item = document.createElement('li');
    item.textContent = 'No matching sources.';
    list.append(item);
  }
}
async function loadSources() {
  try {
    const config = await getJSON('configuration.json');
    if (!Array.isArray(config.sources)) throw new Error('Invalid public configuration');
    const groups = {private: [], public: [], external: []};
    let externalAllowlists = 0;
    for (const source of config.sources) {
      const path = String(source.source || '').replace(/^\.\//, '').replace(/^sources\//, '.compiler-inputs/');
      const entry = {name: String(source.name || 'Unnamed source'), type: String(source.type || 'adblock')};
      if (path.startsWith('.compiler-inputs/private/')) {
        entry.href = privateSites.get(path);
        entry.label = 'Official website ↗';
        groups.private.push(entry);
      } else if (path.startsWith('.compiler-inputs/external-allowlist/')) {
        externalAllowlists++;
        entry.name = entry.name.replace(/^External allowlist: /, '');
        entry.type = 'adblock (allowlist)';
        groups.external.push(entry);
      } else if (path.startsWith('.compiler-inputs/') && !path.includes('..')) {
        const maintained = {'.compiler-inputs/hosts.txt':'blocklist/internal/blocklist.internal.hosts.list','.compiler-inputs/custom-blocklist.txt':'blocklist/internal/blocklist.internal.domains.list','.compiler-inputs/custom-allowlist.txt':'allowlist/internal/allowlist.internal.domains.list'};
        const discovered = /^\.compiler-inputs\/(blocklist|allowlist)\/.*\.(list|txt)\.txt$/.test(path) ? path.slice('.compiler-inputs/'.length, -4) : path;
        entry.href = repo + '/blob/main/' + (maintained[path] || discovered).split('/').map(encodeURIComponent).join('/');
        entry.label = 'View source ↗';
        groups.public.push(entry);
      } else {
        // Do not expose arbitrary download URLs on the website.
        groups.external.push(entry);
      }
    }
    byId('private-count').textContent = groups.private.length;
    byId('public-count').textContent = groups.public.length;
    byId('external-title').textContent = `View all ${groups.external.length} external sources`;
    byId('source-status').textContent = `Configured sources: ${config.sources.length} · Private: ${groups.private.length} · Public: ${groups.public.length} · External blocklists: ${groups.external.length - externalAllowlists} · External allowlists: ${externalAllowlists}`;
    renderSources('private-sources', groups.private);
    renderSources('public-sources', groups.public);
    renderSources('external-sources', groups.external);
    byId('source-search').addEventListener('input', event => {
      const query = event.target.value.trim().toLowerCase();
      renderSources('external-sources', groups.external.filter(entry => entry.name.toLowerCase().includes(query)));
    });
  } catch {
    byId('source-status').textContent = 'Source information unavailable. See configuration.json on GitHub.';
  }
}
function bindCopy(buttonId, urlId, statusId) {
  const button = byId(buttonId);
  const url = byId(urlId);
  const status = byId(statusId);
  if (!button || !url || !status) return;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(url.textContent.trim());
      status.textContent = 'Subscription URL copied.';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(url);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'URL selected. Press Ctrl+C or Cmd+C to copy.';
    }
  });
}
bindCopy('copy', 'subscription', 'copy-status');
bindCopy('copy-allowlist', 'allowlist-subscription', 'copy-allowlist-status');
loadStats();
loadSources();
