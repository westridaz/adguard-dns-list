'use strict';

// Read-only experiment for Hostlist Compiler 3.0.0. No subscription is written.
// Cache lives only in this process; never upload private input or cache data.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const vm = require('node:vm');
const { createRequire } = require('node:module');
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
    // Patch only the array-removal operation in the installed, pinned compiler.
    // Keep the upstream rule parser, lookup semantics, logging and iteration order.
    const compressPath = path.join(src, 'transformations', 'compress.js');
    const upstream = fs.readFileSync(compressPath, 'utf8');
    function replaceOnce(text, from, to) {
        if (text.split(from).length !== 2) throw new Error('Unsupported upstream Compress implementation');
        return text.replace(from, to);
    }
    let optimized = replaceOnce(upstream, 'filtered.splice(i, 1);', 'filtered[i] = null;');
    optimized = replaceOnce(optimized, '    consola.info(`The list was compressed', `    // Compact survivors once, preserving their original order.
    let write = 0;
    for (let read = 0; read < filtered.length; read += 1) {
        if (filtered[read] !== null) filtered[write++] = filtered[read];
    }
    filtered.length = write;
    consola.info(\`The list was compressed`);
    const moduleObject = { exports: {} };
    vm.compileFunction(optimized, ['require', 'module', 'exports'], {filename: compressPath})(
        createRequire(compressPath), moduleObject, moduleObject.exports);
    const fastCompress = moduleObject.exports;
    const originalCompress = require(compressPath);
    if (typeof fastCompress !== 'function' || typeof originalCompress !== 'function') throw new Error('Unexpected compression export');
    function same(a, b) { return a.length === b.length && a.every((line, i) => line === b[i]); }
    // Edge cases and deterministic mixed inputs, including exceptions and modifiers.
    const fixtures = [[], ['||a.example.org^','||example.org^','||a.example.org^', '@@||a.example.org^', '||a.example.org^$important'],
        ['0.0.0.0 a.example.org b.example.org','example.org','||Example.ORG^','||org^','! comment','', '/regex/'],
        ['||child.example.net^','@@||example.net^','||child.example.net^$important','||other.net^'],
        ['||a.constructor^','||constructor^','||a.toString^','||a.example.org^','||example.org^']];
    let seed = 123456;
    const random = n => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed % n; };
    const mixed = [];
    for (let i = 0; i < 10000; i++) {
        const parent = `d${random(150)}.example.net`;
        const host = `s${random(50)}.${parent}`;
        mixed.push([`||${host}^`, `||${parent}^`, `@@||${host}^`, `0.0.0.0 ${host}`, `${host}`, `||${host}^$important`][random(6)]);
    }
    fixtures.push(mixed);
    for (const fixture of fixtures) {
        if (!same(originalCompress(fixture.slice()), fastCompress(fixture.slice()))) throw new Error('Synthetic compression equivalence failed');
    }
    let mode = 'baseline';
    let globalDepth = 0;
    let globalMs = 0;
    let globalCalls = 0;
    let baselineCompressed;
    let compressionEqual = false;
    const records = [];
    for (const pair of pipeline) {
        const [name, apply] = pair;
        pair[1] = function (rules, ...args) {
            if (!globalDepth) return apply.call(this, rules, ...args);
            const before = rules.length;
            const start = clock();
            const result = mode === 'optimized' && name === 'Compress' ? fastCompress(rules, ...args) : apply.call(this, rules, ...args);
            const ms = clock() - start;
            if (!Array.isArray(result)) throw new Error('Unexpected transformation result');
            if (name === 'Compress') {
                if (mode === 'baseline') baselineCompressed = result.slice();
                else { compressionEqual = !!baselineCompressed && same(baselineCompressed, result); baselineCompressed = undefined; }
            }
            records.push({mode, name, before, after: result.length, ms});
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
    const trial = await run('optimized');
    const equal = compare(baseline.lines, trial.lines);
    const original = records.filter(r => r.mode === 'baseline' && r.name === 'Compress');
    const fast = records.filter(r => r.mode === 'optimized' && r.name === 'Compress');
    if (original.length !== 1 || fast.length !== 1) throw new Error('Expected exactly one global Compress invocation per pass');
    const summary = [
        '## Optimized compression benchmark (read-only)', '',
        `**Synthetic compression tests:** PASS (${fixtures.length} fixtures)`, '',
        `**Compression-stage equivalence:** ${compressionEqual ? 'PASS' : 'FAIL'} — exact ordered rules`, '',
        `**Final output equivalence:** ${equal ? 'PASS' : 'FAIL'} — exact ordered output except generated timestamp`, '',
        '| Measurement | Original | Optimized |', '|---|---:|---:|',
        `| Global Compress | ${duration(original[0].ms)} | ${duration(fast[0].ms)} |`,
        `| Global pipeline | ${duration(baseline.globalMs)} | ${duration(trial.globalMs)} |`,
        `| Compiler (same snapshots) | ${duration(baseline.ms)} | ${duration(trial.ms)} |`,
        `| Compiler plus snapshot time | ${duration(baseline.ms + downloadMs)} | ${duration(trial.ms + downloadMs)} |`,
        `| Final output lines | ${baseline.lines.length} | ${trial.lines.length} |`, '',
        `Compression speedup: **${(original[0].ms / Math.max(fast[0].ms, 0.001)).toFixed(2)}×**`, '',
        `Fresh snapshots: ${duration(downloadMs)}`, '',
        'No subscriptions or source snapshots are published. A passing comparison establishes equivalence on these inputs only.',
    ];
    const report = summary.join('\n') + '\n';
    console.log(report);
    if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, report);
    if (!equal || !compressionEqual) throw new Error('Optimized compression output differs');
}
main().catch(error => {
    // Avoid logging raw downloaded rules or potentially authenticated URLs.
    console.error('Benchmark failed. No subscriptions were modified.');
    const sanitize = require(path.join(src, 'utils.js')).stripErrorCredentials;
    if (typeof sanitize === 'function') console.error(sanitize(error));
    else console.error('Review the preceding compiler diagnostics.');
    process.exitCode = 1;
});
