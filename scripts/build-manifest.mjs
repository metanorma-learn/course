#!/usr/bin/env node
// Build the MOTC manifest from the AsciiDoc module sources.
// The manifest is the single machine-readable catalogue of the course:
// tracks -> modules (outcomes) -> units (capability IDs) / knowledge checks / labs.
// Capability IDs come from capability-map.yml; unit objectives are not authored
// in the module sources and are therefore not emitted (see docs/architecture.adoc).
// Usage: node scripts/build-manifest.mjs [--out manifest.json]
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const outArg = process.argv.indexOf('--out');
const outFile = outArg > 0 ? process.argv[outArg + 1] : join(root, 'manifest.json');

// Tracks are emitted in this order: add a new motc/<track>/ directory here
// first (it is otherwise ignored) and set its display title.
const TRACK_TITLES = {
  author: 'Author track',
  editorial: 'Editorial track',
  publisher: 'Publisher track',
  'model-driven': 'Model-driven track',
  developer: 'Developer track',
};
const TRACK_ORDER = Object.keys(TRACK_TITLES);

const num = (s) => Number(String(s).trim().split(/\s+/)[0]);

function section(text, heading) {
  const re = new RegExp(`^== ${heading}[^\\n]*\\n`, 'm');
  const m = re.exec(text);
  if (!m) return '';
  const out = [];
  let inListing = false;
  for (const line of text.slice(m.index + m[0].length).split('\n')) {
    if (/^----\s*$/.test(line)) { inListing = !inListing; out.push(line); continue; }
    if (!inListing && /^== /.test(line)) break;
    out.push(line);
  }
  return out.join('\n');
}

function h2Sections(text) {
  const parts = text.split(/^(?===\s)/m);
  const out = [];
  for (const part of parts) {
    const m = /^===\s+(.*)$/m.exec(part.split('\n')[0]);
    if (m) out.push({ heading: m[1].trim(), body: part });
  }
  return out;
}

// Parse the knowledge check section: numbered items ". *Question*" with
// options "* A. text" ... and an "*Answer: B.* explanation" line.
function parseKnowledgeCheck(text) {
  const sec = section(text, 'Knowledge check');
  const items = [];
  let cur = null;
  for (const raw of sec.split('\n')) {
    const line = raw.trimEnd();
    const q = /^\.\s+(.*)$/.exec(line);
    if (q) {
      cur = { question: q[1].replace(/^\*|\*$/g, '').trim(), options: [], answer: null, explanation: '' };
      items.push(cur);
      continue;
    }
    if (!cur) continue;
    const o = /^\*\s+([A-D])\.\s+(.*)$/.exec(line);
    if (o) { cur.options.push(o[2].trim()); cur._letters = cur._letters || []; cur._letters.push(o[1]); continue; }
    const a = /^\*Answer:\s+([A-D])\.\*\s*(.*)$/.exec(line);
    if (a) { cur.answer = a[1]; cur.explanation = a[2].trim(); cur._ans = true; continue; }
    if (cur._ans && line.trim() && !line.startsWith('+')) {
      cur.explanation += ' ' + line.trim();
    }
  }
  return items.map(({ _letters, _ans, ...rest }) => rest);
}

function parseUnits(text) {
  const sec = section(text, 'Units');
  const units = [];
  let cur = null;
  let inListing = false;
  for (const line of sec.split('\n')) {
    if (/^----\s*$/.test(line)) { inListing = !inListing; continue; }
    if (inListing) continue;
    const m = /^=== Unit\s+([\d.]+)\s+—\s+(.*)$/.exec(line);
    if (m) { cur = { id: m[1], title: m[2].trim(), minutes: null }; units.push(cur); continue; }
    if (/^=== /.test(line) || /^== /.test(line)) { cur = null; continue; }
    if (cur && cur.minutes === null) {
      // The unit duration line carries a label and a length, e.g. `*Lesson — 10 min*`.
      // Read the length whatever the label is: units are text lessons today, and the
      // label changes again when unit videos are produced (issue #56).
      const v = /^\*[^*\n]+?\s+—\s+(\d+)\s+min\*$/.exec(line.trim());
      if (v) cur.minutes = Number(v[1]);
    }
  }
  return units;
}

function parseLabs(text) {
  const labs = [];
  const re = /^== (Lab[^\n]*)$/gm;
  let m;
  while ((m = re.exec(text))) {
    const heading = m[1].trim();
    const idm = /^Lab\s+([\w-]+)/.exec(heading);
    labs.push({ id: idm ? idm[1] : null, title: heading });
  }
  return labs;
}

// Parse the `== Module outcomes` bullets: the objectives a module states.
// A bullet may continue on an indented line.
function parseOutcomes(text) {
  const out = [];
  for (const line of section(text, 'Module outcomes').split('\n')) {
    const m = /^\* (.*)$/.exec(line);
    if (m) { out.push(m[1].trim()); continue; }
    if (out.length && line.trim() && /^\s+\S/.test(line)) {
      out[out.length - 1] += ' ' + line.trim();
    }
  }
  return out;
}

// capability-map.yml is read with a deliberately small YAML subset — block
// maps, "- item" sequences, "[a, b]" flow sequences, quoted scalars, comments —
// because the manifest build has no dependencies. audit.py re-derives the same
// mapping from the real file and compares it with the manifest.
function parseYamlSubset(text) {
  const lines = text.split('\n')
    .map((l) => l.replace(/\s+#.*$/, ''))
    .filter((l) => l.trim() && !l.trim().startsWith('#'));
  let pos = 0;
  const indentOf = (line) => line.length - line.trimStart().length;
  const scalar = (s) => {
    s = s.trim();
    if (/^\[.*\]$/.test(s)) return s.slice(1, -1).split(',').map(scalar).filter((x) => x !== '');
    if (/^(["']).*\1$/.test(s)) return s.slice(1, -1);
    return /^\d+$/.test(s) ? Number(s) : s;
  };
  const node = (minIndent) => {
    if (pos >= lines.length || indentOf(lines[pos]) <= minIndent) return null;
    return /^-\s/.test(lines[pos].trimStart()) ? seq(indentOf(lines[pos])) : map(indentOf(lines[pos]));
  };
  const seq = (indent) => {
    const out = [];
    while (pos < lines.length && indentOf(lines[pos]) === indent && /^-\s/.test(lines[pos].trimStart())) {
      const item = lines[pos].trimStart().slice(1).trim();
      pos += 1;
      out.push(item ? scalar(item) : node(indent));
    }
    return out;
  };
  const map = (indent) => {
    const out = {};
    while (pos < lines.length && indentOf(lines[pos]) === indent) {
      const m = /^([A-Za-z0-9_.-]+):(.*)$/.exec(lines[pos].trimStart());
      if (!m) break;
      pos += 1;
      if (m[2].trim()) { out[m[1]] = scalar(m[2]); continue; }
      // a block sequence may sit at its key's own indent
      out[m[1]] = (pos < lines.length && indentOf(lines[pos]) === indent && /^-\s/.test(lines[pos].trimStart()))
        ? seq(indent) : node(indent);
    }
    return out;
  };
  return node(-1);
}

// unit id -> sorted capability IDs ("<credential>/<domain>") of that unit
function capabilityIndex(capabilityMap) {
  const idx = {};
  for (const [cred, c] of Object.entries(capabilityMap.credentials || {})) {
    for (const [dom, d] of Object.entries(c.domains || {})) {
      for (const u of d.units || []) (idx[u] = idx[u] || []).push(`${cred}/${dom}`);
    }
  }
  for (const u of Object.keys(idx)) idx[u].sort();
  return idx;
}

const capIndex = capabilityIndex(parseYamlSubset(readFileSync(join(root, 'capability-map.yml'), 'utf8')));

const manifest = {
  name: 'Metanorma Official Training Course',
  version: '0.1',
  source: 'metanorma-learn/course (motc/)',
  tracks: [],
};

for (const track of TRACK_ORDER) {
  const dir = join(root, 'motc', track);
  const files = readdirSync(dir).filter((f) => /^module-\d+\.adoc$/.test(f))
    .sort((a, b) => Number(a.match(/\d+/)[0]) - Number(b.match(/\d+/)[0]));
  const modules = [];
  for (const file of files) {
    const text = readFileSync(join(dir, file), 'utf8');
    const titleLine = text.split('\n')[0];
    const tm = /^= MOTC — [^—]+ — Module (\d+) — (.*)$/.exec(titleLine);
    const moduleNo = tm ? Number(tm[1]) : Number(file.match(/\d+/)[0]);
    const attrs = {};
    for (const am of text.matchAll(/^:([a-z-]+):\s*(.+)$/gm)) attrs[am[1]] = am[2].trim();
    const units = parseUnits(text).map((u) => ({
      ...u,
      capabilities: capIndex[`${track}/${u.id}`] || [],
    }));
    const kc = parseKnowledgeCheck(text);
    modules.push({
      id: `${track}/${moduleNo}`,
      number: moduleNo,
      title: tm ? tm[2].trim() : titleLine.replace(/^=\s*/, ''),
      duration_min: num(attrs.duration || '0'),
      units,
      knowledge_check: kc,
      labs: parseLabs(text),
      outcomes: parseOutcomes(text),
      ...(attrs.start === 'true' ? { start: true } : {}),
      source: `motc/${track}/${file}`,
    });
  }
  manifest.tracks.push({ id: track, title: TRACK_TITLES[track] || track, modules });
}

writeFileSync(outFile, JSON.stringify(manifest, null, 2) + '\n');
const nMod = manifest.tracks.reduce((a, t) => a + t.modules.length, 0);
const nUnit = manifest.tracks.reduce((a, t) => a + t.modules.reduce((b, m) => b + m.units.length, 0), 0);
const nKc = manifest.tracks.reduce((a, t) => a + t.modules.reduce((b, m) => b + m.knowledge_check.length, 0), 0);
const nCap = manifest.tracks.reduce((a, t) => a + t.modules.reduce((b, m) => b + m.units.reduce((c, u) => c + u.capabilities.length, 0), 0), 0);
const nOut = manifest.tracks.reduce((a, t) => a + t.modules.reduce((b, m) => b + m.outcomes.length, 0), 0);
console.log(`manifest: ${nMod} modules, ${nUnit} units, ${nKc} knowledge-check items, ` +
  `${nOut} module outcomes, ${nCap} capability mappings -> ${outFile}`);

// sanity: every knowledge check has 4 options and an answer
let bad = 0;
for (const t of manifest.tracks) for (const m of t.modules) for (const k of m.knowledge_check) {
  if (k.options.length !== 4 || !k.answer) bad++;
}
if (bad) console.error(`WARNING: ${bad} knowledge-check items malformed`);

// sanity: every unit of capability-map.yml is in the manifest, and the
// capability map yielded mappings at all (a parse that finds nothing is a bug)
const known = new Set(manifest.tracks.flatMap((t) => t.modules.flatMap((m) => m.units.map((u) => `${t.id}/${u.id}`))));
const unknown = Object.keys(capIndex).filter((u) => !known.has(u));
if (unknown.length) console.error(`WARNING: capability-map.yml names units outside the manifest: ${unknown.join(', ')}`);
if (!nCap) console.error('WARNING: no unit carries a capability ID — capability-map.yml was not read');
