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
if (!Array.isArray(config.sources) || !config.sources.length) throw new Error('No sources configured');
const downloadModule = require(path.join(src, 'download.js'));
const originalDownload = downloadModule.download;
const snapshot = new Map();
const downloadTimes = new Map();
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

    downloadModule.download = async location => {
        if (!snapshot.has(location)) throw new Error('Unexpected unsnapshotted download');
        return snapshot.get(location).lines.slice();
    };
    const transformModule = require(path.join(src, 'transformations', 'transform.js'));
    const originalTransform = transformModule.transform;
    const pipeline = transformModule.TRANSFORMATIONS_IN_ORDER;
    if (!Array.isArray(pipeline) || !pipeline.every(pair => Array.isArray(pair) && typeof pair[1] === 'function')) {
        throw new Error('Unexpected transformation interface');
    }
    const candidate = process.env.BENCHMARK_SKIP_GLOBAL || '';
    if (candidate && !['RemoveComments', 'Deduplicate', 'TrimLines', 'RemoveEmptyLines'].includes(candidate)) {
        throw new Error('Unsupported experimental candidate');
    }
    let mode = 'baseline';
    let globalDepth = 0;
    let globalMs = 0;
    let globalCalls = 0;
    let skipped = 0;
    const records = [];
    for (const pair of pipeline) {
        const [name, apply] = pair;
        pair[1] = function (rules, ...args) {
            if (!globalDepth || mode === 'baseline') return apply.call(this, rules, ...args);
            const before = rules.length;
            const start = clock();
            const skip = mode === 'candidate' && name === candidate;
            const result = skip ? rules : apply.call(this, rules, ...args);
            if (!Array.isArray(result)) throw new Error('Unexpected transformation result');
            if (skip) skipped++;
            records.push({mode, name, before, after: result.length, ms: clock() - start, skip});
            return result;
        };
    }
    transformModule.transform = async (rules, settings, transformations) => {
        if (!Array.isArray(settings.sources)) return originalTransform(rules, settings, transformations);
        globalDepth++;
        globalCalls++;
        const start = clock();
        try { return await originalTransform(rules, settings, transformations); }
        finally { globalMs += clock() - start; globalDepth--; }
    };
    const compile = require(entry);
    async function run(which) {
        mode = which;
        globalMs = 0;
        globalCalls = 0;
        const start = clock();
        const lines = await compile(JSON.parse(JSON.stringify(config)));
        if (!Array.isArray(lines) || globalCalls !== 1) throw new Error('Unexpected global pipeline invocation count');
        return {lines, ms: clock() - start, globalMs};
    }
    function canonical(lines) {
        const firstTimestamp = lines.findIndex(line => /^! Last modified: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$/.test(line));
        if (firstTimestamp < 0 || firstTimestamp > 15) throw new Error('Unexpected compiler header');
        const copy = lines.slice();
        copy[firstTimestamp] = '! Last modified: <benchmark timestamp>';
        return copy;
    }
    function compare(a, b) {
        const left = canonical(a), right = canonical(b);
        return left.length === right.length && left.every((line, i) => line === right[i]);
    }
    const baseline = await run('baseline');
    const profiled = await run('profile');
    const equal = compare(baseline.lines, profiled.lines);
    const measured = records.filter(r => r.mode === 'profile');
    if (!measured.length) throw new Error('No global transformations intercepted');
    const summary = [
        '## Global transformation benchmark (read-only)', '',
        `**Output equivalence:** ${equal ? 'PASS — exact ordered output except generated timestamp' : 'FAIL — output differs'}`, '',
        '| Measurement | Duration |', '|---|---:|',
        `| Fresh snapshots | ${duration(downloadMs)} |`,
        `| Baseline compiler | ${duration(baseline.ms)} |`,
        `| Profiled compiler | ${duration(profiled.ms)} |`,
        `| Profiled global pipeline | ${duration(profiled.globalMs)} |`,
        `| Global exclusions, inclusions and instrumentation overhead | ${duration(Math.max(0, profiled.globalMs - measured.reduce((sum,r) => sum+r.ms,0)))} |`, '',
        `Output lines: ${baseline.lines.length} / ${profiled.lines.length}`, '',
        '### Global transformations (execution order)', '',
        '| Transformation | Input lines | Output lines | Duration | Share of global time |', '|---|---:|---:|---:|---:|',
    ];
    for (const r of measured) summary.push(`| ${r.name} | ${r.before} | ${r.after} | ${duration(r.ms)} | ${(100*r.ms/profiled.globalMs).toFixed(2)}% |`);
    function report() {
        const text = summary.join('\n') + '\n';
        console.log(text);
        if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, text);
    }
    if (!equal) { report(); throw new Error('Instrumented output differs'); }
    if (candidate && measured.some(r => r.name === candidate)) {
        const trial = await run('candidate');
        if (skipped !== 1) throw new Error('Experimental transformation was not skipped exactly once');
        const matches = compare(baseline.lines, trial.lines);
        summary.push('', '### Optional redundancy experiment', '',
            `Global transformation omitted: **${candidate}**`, '',
            `Exact output equivalence: **${matches ? 'PASS' : 'FAIL'}**`, '',
            `Candidate compiler time: ${duration(trial.ms)}`, '',
            `Candidate output lines: ${trial.lines.length}`, '',
            'A match only establishes equivalence on this snapshot, not on future source content. No production settings were changed.');
    } else if (candidate) summary.push('', `Candidate ${candidate} was not enabled in the global pipeline; no experiment performed.`);
    summary.push('', 'All sources were snapshotted once. No rules, snapshots, or subscriptions are published.');
    report();
}
main().catch(error => {
    // Avoid logging raw downloaded rules or potentially authenticated URLs.
    console.error('Benchmark failed. No subscriptions were modified.');
    const sanitize = require(path.join(src, 'utils.js')).stripErrorCredentials;
    if (typeof sanitize === 'function') console.error(sanitize(error));
    else console.error('Review the preceding compiler diagnostics.');
    process.exitCode = 1;
});
