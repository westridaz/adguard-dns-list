'use strict';
// Runner-local optimization only. npm ci restores upstream on every attempt.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const vm = require('node:vm');
const { createRequire } = require('node:module');
function install() {
    const src = path.dirname(require.resolve('@adguard/hostlist-compiler'));
    const pkg = JSON.parse(fs.readFileSync(path.join(src, '..', 'package.json'), 'utf8'));
    if (pkg.version !== '3.0.0') throw new Error('Unsupported compiler version');
    const compressPath = path.join(src, 'transformations', 'compress.js');
    const bytes = fs.readFileSync(compressPath);
    const blob = crypto.createHash('sha1').update(`blob ${bytes.length}\0`).update(bytes).digest('hex');
    if (blob !== 'e3139a5b72c292106a78b0cec74d24db5bee68f4') throw new Error('Upstream compression source differs from reviewed version');
    const upstream = bytes.toString('utf8');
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
    // Write only after all guards and tests pass. Atomic rename preserves the original on failure.
    const temp = compressPath + '.optimized-' + process.pid;
    try {
        fs.writeFileSync(temp, optimized, {flag: 'wx', mode: fs.statSync(compressPath).mode & 0o777});
        fs.renameSync(temp, compressPath);
    } finally {
        if (fs.existsSync(temp)) fs.unlinkSync(temp);
    }
}
try {
    install();
    console.log('Compression mode: optimized (6 equivalence fixtures passed)');
} catch (error) {
    console.log('::warning::Compression optimization unavailable; using original compiler. ' + error.message);
    process.exitCode = 1;
}
