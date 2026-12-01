'use strict';

// Read-only experiment for Hostlist Compiler 3.0.0. No subscription is written.
// Cache lives only in this process; never upload private input or cache data.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { performance } = require('node:perf_hooks');

const digest = value => crypto.createHash('sha256').update(value).digest('hex');
const clock = () => performance.now();
const duration = ms => `${(ms / 1000).toFixed(2)} s`;
const config = JSON.parse(fs.readFileSync('configuration.json', 'utf8'));
const entry = require.resolve('@adguard/hostlist-compiler');
const src = path.dirname(entry);
const pkg = JSON.parse(fs.readFileSync(path.join(src, '..', 'package.json'), 'utf8'));
if (pkg.version !== '3.0.0') {
    throw new Error('Benchmark requires Hostlist Compiler 3.0.0; review internal interfaces before changing the version guard.');
}
const fingerprint = digest(JSON.stringify([pkg.version, process.version,
    digest(fs.readFileSync('package-lock.json'))]));
if (!Array.isArray(config.sources) || !config.sources.length) {
    throw new Error('No sources configured');
}

const downloadModule = require(path.join(src, 'download.js'));
const originalDownload = downloadModule.download;
const snapshot = new Map();
const cache = new Map();
const downloadTimes = new Map();
const sourceTimes = [];
let mode = 'baseline';
let globalMs = 0;
let hits = 0;
let misses = 0;
let bypasses = 0;

function dependencies(settings) {
    const result = [];
    for (const key of ['inclusions_sources', 'exclusions_sources']) {
        if (settings[key] === undefined || settings[key] === null) continue;
        if (!Array.isArray(settings[key]) || settings[key].some(v => typeof v !== 'string')) {
            throw new Error(`Unsupported ${key} configuration`);
        }
        result.push(...settings[key]);
    }
    return result;
}

function eligible(source) {
    // Do not cache local files, generated external allowlist inputs, private feeds,
    // credential-bearing URLs, or sources with separately downloaded dependencies.
    if (dependencies(source).length) return false;
    try {
        const url = new URL(source.source);
        return url.protocol === 'https:' && !url.username && !url.password && !url.search && !url.hash;
    } catch { return false; }
}

function keyFor(source) {
    return digest(JSON.stringify([fingerprint, source, snapshot.get(source.source).hash]));
}

function label(source, index) {
    // Names are informational only; avoid printing URLs, markup, or raw rules.
    const name = String(source.name || 'Unnamed source')
        .replace(/https?:\/\/\S+/gi, '[URL]')
        .replace(/[\r\n\t|<>`\[\]\\]/g, ' ')
        .slice(0, 100);
    return `${index + 1}. ${name}`;
}

async function main() {
    // Fetch every source (including auxiliary lists) using AdGuard's own downloader.
    // It resolves !#include directives before the content fingerprint is calculated.
    // Both benchmark passes consume exactly this same freshly downloaded snapshot.
    const locations = new Set(dependencies(config));
    for (const source of config.sources) {
        if (typeof source.source !== 'string' || !source.source) throw new Error('Invalid source path');
        locations.add(source.source);
        for (const dependency of dependencies(source)) locations.add(dependency);
    }
    const downloadStart = clock();
    for (const location of locations) {
        const start = clock();
        const lines = await originalDownload(location);
        if (!Array.isArray(lines) || lines.some(line => typeof line !== 'string')) {
            throw new Error('Unexpected compiler downloader response');
        }
        // Match upstream handling of empty source responses. This is a benchmark,
        // not a replacement for the existing publication safety checks.
        snapshot.set(location, { lines: lines.slice(), hash: digest(JSON.stringify(lines)) });
        downloadTimes.set(location, clock() - start);
        console.log(`Snapshot ${snapshot.size}/${locations.size}: ${lines.length} lines, ${duration(clock() - start)}`);
    }
    const downloadMs = clock() - downloadStart;

    // Install instrumentation BEFORE requiring compile-source, transform and index,
    // as these modules capture their dependencies at require time in version 3.0.0.
    downloadModule.download = async location => {
        if (!snapshot.has(location)) throw new Error('Unexpected unsnapshotted download; benchmark stopped');
        return snapshot.get(location).lines.slice();
    };
    const transformModule = require(path.join(src, 'transformations', 'transform.js'));
    const originalTransform = transformModule.transform;
    transformModule.transform = async (rules, settings, transformations) => {
        const start = clock();
        const result = await originalTransform(rules, settings, transformations);
        if (Array.isArray(settings.sources)) globalMs += clock() - start;
        return result;
    };
    const sourcePath = require.resolve(path.join(src, 'compile-source.js'));
    const originalSource = require(sourcePath);
    let sourceIndex = 0;
    require.cache[sourcePath].exports = async source => {
        const index = sourceIndex++;
        const start = clock();
        const canCache = eligible(source);
        const key = canCache ? keyFor(source) : null;
        let result;
        let state = 'processed';
        if (mode === 'cached' && canCache && cache.has(key)) {
            result = cache.get(key).slice();
            hits++;
            state = 'hit';
        } else {
            result = await originalSource(source);
            if (canCache) {
                cache.set(key, result.slice());
                if (mode === 'cached') { misses++; state = 'miss'; }
            } else if (mode === 'cached') { bypasses++; state = 'bypass'; }
        }
        sourceTimes.push({ mode, index, state, ms: clock() - start });
        return result;
    };
    const compile = require(entry);

    async function run(which) {
        mode = which;
        globalMs = 0;
        sourceIndex = 0;
        const start = clock();
        // Do not share potentially mutated config objects across passes.
        const lines = await compile(JSON.parse(JSON.stringify(config)));
        if (sourceIndex !== config.sources.length || !Array.isArray(lines)) {
            throw new Error('Compiler interface changed; benchmark stopped');
        }
        return { lines, ms: clock() - start, globalMs };
    }
    const baseline = await run('baseline');
    const warm = await run('cached');

    // Ignore only the single generated compiler timestamp, not source comments,
    // rule order, modifiers, duplicates, or other metadata.
    function canonical(lines) {
        const firstTimestamp = lines.findIndex(line => /^! Last modified: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/.test(line));
        if (firstTimestamp < 0 || firstTimestamp > 15) throw new Error('Unexpected compiler header');
        const copy = lines.slice();
        copy[firstTimestamp] = '! Last modified: <benchmark timestamp>';
        return copy;
    }
    const a = canonical(baseline.lines);
    const b = canonical(warm.lines);
    const equal = a.length === b.length && a.every((line, i) => line === b[i]);
    const summary = [
        '## Compiler cache benchmark (read-only)', '',
        `**Output equivalence:** ${equal ? 'PASS — exact ordered output, excluding generated timestamp' : 'FAIL — output differs'}`, '',
        '| Measurement | Duration |', '|---|---:|',
        `| Fresh source snapshots (same for both passes) | ${duration(downloadMs)} |`,
        `| Standard processing (no network) | ${duration(baseline.ms)} |`,
        `| Standard global transformations | ${duration(baseline.globalMs)} |`,
        `| Warm-cache processing (no network) | ${duration(warm.ms)} |`,
        `| Warm-cache global transformations | ${duration(warm.globalMs)} |`,
        `| Standard estimate including fresh downloads | ${duration(downloadMs + baseline.ms)} |`,
        `| Warm estimate including fresh downloads | ${duration(downloadMs + warm.ms)} |`, '',
        `Cache hits: **${hits}** · Misses: **${misses}** · Bypassed: **${bypasses}**`, '',
        `Output lines: ${a.length} / ${b.length}`, '',
        '### Slowest individual sources (standard pass)', '',
        '| Source | Snapshot download | Processing | Warm processing | Cache |', '|---|---:|---:|---:|---|',
    ];
    const baseTimes = sourceTimes.filter(t => t.mode === 'baseline');
    const warmTimes = new Map(sourceTimes.filter(t => t.mode === 'cached').map(t => [t.index, t]));
    for (const t of baseTimes.sort((x, y) =>
        (y.ms + downloadTimes.get(config.sources[y.index].source)) -
        (x.ms + downloadTimes.get(config.sources[x.index].source))).slice(0, 15)) {
        const source = config.sources[t.index];
        const w = warmTimes.get(t.index);
        summary.push(`| ${label(source, t.index)} | ${duration(downloadTimes.get(source.source))} | ${duration(t.ms)} | ${duration(w.ms)} | ${w.state} |`);
    }
    summary.push('', 'The warm pass simulates unchanged eligible public sources. No cache survives this run. No files are published. Network times are measured once; daily speed will depend on changed sources and download latency.');
    const report = summary.join('\n') + '\n';
    console.log(report);
    if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, report);
    if (!equal) throw new Error('Cache benchmark failed output-equivalence check');
    if (!hits) throw new Error('No eligible cache hits; benchmark is inconclusive');
}

main().catch(error => {
    // Avoid logging raw downloaded rules or potentially authenticated URLs.
    console.error('Benchmark failed. No subscriptions were modified.');
    const sanitize = require(path.join(src, 'utils.js')).stripErrorCredentials;
    if (typeof sanitize === 'function') console.error(sanitize(error));
    else console.error('Review the preceding compiler diagnostics.');
    process.exitCode = 1;
});
