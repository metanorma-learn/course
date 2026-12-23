#!/usr/bin/env node
// Build the CIE delivery manifest from the delivery's AsciiDoc sources.
//
// The delivery manifest is the machine-readable catalogue of one delivery
// (deliveries/cie/): programme -> module -> units / knowledge checks / labs.
// It is deliberately separate from manifest.json, which is the MOTC-only
// catalogue and stays MOTC-only (see scripts/build-manifest.mjs).
//
// Usage:
//   node scripts/build-delivery-manifest.mjs                    # write manifest
//   node scripts/build-delivery-manifest.mjs --out <file>       # write elsewhere
//   node scripts/build-delivery-manifest.mjs --check            # verify only
//
// Parsing follows scripts/build-manifest.mjs (same AsciiDoc conventions:
// `=== Unit <id> — <title>` + `*Lesson — N min*`, a `== Knowledge check`
// section of numbered items with `* A.` options and `*Answer: X.*`, and
// `== Lab N — <title>` headings). The delivery modules differ only in their
// title prefix (`= CIE Programme N — Module M — <title>`) and in carrying a
// per-programme outline.adoc with a structure table that must agree.
import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const deliveryDir = 'deliveries/cie';
const programmes = [1, 2];
const modulesPerProgramme = 6;
const kcItemsPerModule = 5;

const argv = process.argv.slice(2);
const outArg = argv.indexOf('--out');
const outFile = outArg > 0 ? argv[outArg + 1] : join(root, deliveryDir, 'manifest.json');
const checkOnly = argv.includes('--check');

const read = (rel) => readFileSync(join(root, rel), 'utf8');

// ── AsciiDoc parsing (same approach as scripts/build-manifest.mjs) ─────────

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
      // The label text is free ("Lesson", "Video lesson"); only the
      // "*… — N min*" shape matters (same as build-manifest.mjs).
      const v = /^\*[^*\n]+?\s+—\s+(\d+)\s+min\*$/.exec(line.trim());
      if (v) cur.minutes = Number(v[1]);
    }
  }
  return units;
}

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
    if (o) { cur.options.push(o[2].trim()); continue; }
    const a = /^\*Answer:\s+([A-D])\.\*\s*(.*)$/.exec(line);
    if (a) { cur.answer = a[1]; cur.explanation = a[2].trim(); cur._ans = true; continue; }
    if (cur._ans && line.trim() && !line.startsWith('+')) cur.explanation += ' ' + line.trim();
  }
  return items.map(({ _ans, ...rest }) => rest);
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

// The delivery modules carry their outline contract in header attributes:
// `:duration:`, `:units:`, `:lab:`, `:knowledge-check:`.
function parseAttrs(text) {
  const attrs = {};
  for (const am of text.matchAll(/^:([a-z-]+):\s*(.+)$/gm)) attrs[am[1]] = am[2].trim();
  return attrs;
}

// programme-N/outline.adoc: title, the "Programme at a glance" Length row and
// the "Programme structure" table.
function parseOutline(text, progNo) {
  const titleLine = text.split('\n')[0].replace(/^=\s*/, '').trim();
  const length = /^\|Length\s*\|(.*)$/m.exec(text);
  const structure = section(text, 'Programme structure');
  const modules = [];
  let total = null;
  for (const line of structure.split('\n')) {
    const tm = /^\|\*Total\*\s*\|\s*\*([^*]+)\*\s*\|\s*\*(\d+)\*\s*\|\s*\*(\d+)\*\s*\|\s*\*(\d+)\*\s*$/.exec(line.trim());
    if (tm) {
      total = { duration: tm[1].trim(), units: Number(tm[2]), labs: Number(tm[3]), knowledge_checks: Number(tm[4]) };
      continue;
    }
    const m = /^\|\s*(\d+)\.\s*(.*?)\s*\|\s*([\d~\s.a-zh]+?)\s*\|\s*(\d+)\s*\|\s*(Lab\s*\d+)\s*\|\s*KC\s*(\d+)\s*$/.exec(line.trim());
    if (m) {
      modules.push({
        number: Number(m[1]),
        title: m[2].trim(),
        duration: m[3].trim(),
        units: Number(m[4]),
        lab: m[5].replace(/\s+/g, ' ').trim(),
        knowledge_check: Number(m[6]),
      });
    }
  }
  return { title: titleLine, length: length ? length[1].trim() : null, modules, total };
}

// ── Build ──────────────────────────────────────────────────────────────────

const manifest = {
  name: 'CIE training programmes',
  version: '0.1',
  source: 'metanorma-learn/course (deliveries/cie/)',
  flavour: 'metanorma-cie',
  records: 'docs/records.adoc',
  cohort_record_schema: `${deliveryDir}/cohort-record.schema.json`,
  fixtures: [
    {
      id: 'register',
      path: `${deliveryDir}/fixtures/cie-register.yml`,
      description: 'Synthetic CIE Publication Register export (Programme 1)',
    },
    {
      id: 'lead-database-extract',
      path: `${deliveryDir}/fixtures/cie-lead-database-extract.csv`,
      description: 'Synthetic Excel lead-database extract reconciled in Programme 1 Module 3 (Lab 3)',
    },
    {
      id: 'note',
      path: `${deliveryDir}/fixtures/cie-note/sources/cie-tn-900-2025.adoc`,
      description: 'The CIE Technical Note the Programme 2 labs author',
    },
    {
      id: 'note-broken',
      path: `${deliveryDir}/fixtures/cie-note-broken/sources/cie-tn-900-2025.adoc`,
      description: 'The sabotaged note of Programme 2 Module 5 (Lab 5)',
    },
  ],
  programmes: [],
};

for (const progNo of programmes) {
  const dir = join(root, deliveryDir, `programme-${progNo}`);
  const outlineRel = `${deliveryDir}/programme-${progNo}/outline.adoc`;
  const outline = parseOutline(read(outlineRel), progNo);

  const files = readdirSync(dir)
    .filter((f) => /^module-\d+\.adoc$/.test(f))
    .sort((a, b) => Number(a.match(/\d+/)[0]) - Number(b.match(/\d+/)[0]));

  const modules = files.map((file) => {
    const text = readFileSync(join(dir, file), 'utf8');
    const titleLine = text.split('\n')[0];
    const tm = /^= CIE Programme (\d+) — Module (\d+) — (.*)$/.exec(titleLine);
    const moduleNo = tm ? Number(tm[2]) : Number(file.match(/\d+/)[0]);
    const attrs = parseAttrs(text);
    const knowledgeCheck = parseKnowledgeCheck(text);
    return {
      id: `cie/programme-${progNo}/${moduleNo}`,
      number: moduleNo,
      title: tm ? tm[3].trim() : titleLine.replace(/^=\s*/, ''),
      duration_min: num(attrs.duration || '0'),
      units: parseUnits(text),
      knowledge_check: knowledgeCheck,
      knowledge_check_count: knowledgeCheck.length,
      labs: parseLabs(text),
      ...(attrs.lab ? { declared_lab: attrs.lab } : {}),
      ...(attrs.units ? { declared_units: Number(attrs.units) } : {}),
      ...(attrs['knowledge-check'] ? { declared_knowledge_check: attrs['knowledge-check'] } : {}),
      source: `${deliveryDir}/programme-${progNo}/${file}`,
    };
  });

  manifest.programmes.push({
    id: `cie/programme-${progNo}`,
    number: progNo,
    title: outline.title,
    length: outline.length,
    source: outlineRel,
    modules,
    totals: {
      modules: modules.length,
      units: modules.reduce((a, m) => a + m.units.length, 0),
      knowledge_check_items: modules.reduce((a, m) => a + m.knowledge_check_count, 0),
      labs: modules.reduce((a, m) => a + m.labs.length, 0),
      duration_min: modules.reduce((a, m) => a + m.duration_min, 0),
    },
    outline: {
      modules: outline.modules,
      total: outline.total,
    },
  });
}

// ── Checks ─────────────────────────────────────────────────────────────────

const problems = [];
const problem = (msg) => problems.push(msg);

for (const fx of manifest.fixtures) {
  if (!existsSync(join(root, fx.path))) problem(`fixture missing: ${fx.path}`);
}
if (!existsSync(join(root, manifest.cohort_record_schema))) {
  problem(`cohort record schema missing: ${manifest.cohort_record_schema}`);
}

for (const prog of manifest.programmes) {
  const tag = `programme ${prog.number}`;
  if (prog.modules.length !== modulesPerProgramme) {
    problem(`${tag}: ${prog.modules.length} modules (expected ${modulesPerProgramme})`);
  }
  prog.modules.forEach((m, i) => {
    if (m.number !== i + 1) problem(`${tag}: module ${m.source} numbered ${m.number}, expected ${i + 1}`);
  });

  for (const m of prog.modules) {
    const mt = `${tag} module ${m.number}`;

    // unit structure
    if (m.units.length === 0) problem(`${mt}: no units`);
    if (m.declared_units !== undefined && m.declared_units !== m.units.length) {
      problem(`${mt}: :units: ${m.declared_units} != ${m.units.length} unit headings`);
    }
    m.units.forEach((u, i) => {
      if (u.id !== `${m.number}.${i + 1}`) problem(`${mt}: unit id ${u.id} out of sequence`);
      if (!u.title) problem(`${mt} ${u.id}: no title`);
      if (!u.minutes) problem(`${mt} ${u.id}: no video minutes`);
    });
    const unitMinutes = m.units.reduce((a, u) => a + (u.minutes || 0), 0);
    if (unitMinutes > m.duration_min) {
      problem(`${mt}: unit minutes ${unitMinutes} > duration ${m.duration_min}`);
    }

    // knowledge checks
    if (m.knowledge_check_count !== kcItemsPerModule) {
      problem(`${mt}: ${m.knowledge_check_count} knowledge-check items (expected ${kcItemsPerModule})`);
    }
    m.knowledge_check.forEach((k, i) => {
      if (k.options.length !== 4) problem(`${mt} kc${i + 1}: ${k.options.length} options (expected 4)`);
      if (!k.answer || !['A', 'B', 'C', 'D'].includes(k.answer)) {
        problem(`${mt} kc${i + 1}: no valid answer`);
      }
    });

    // labs
    if (m.labs.length !== 1) problem(`${mt}: ${m.labs.length} labs (expected 1)`);
    if (m.declared_lab && m.labs[0] && !m.labs[0].title.startsWith(m.declared_lab)) {
      problem(`${mt}: :lab: ${m.declared_lab} does not match "${m.labs[0].title}"`);
    }
    if (m.declared_knowledge_check && m.declared_knowledge_check.replace(/\s+/g, ' ') !== `KC ${m.number}`) {
      problem(`${mt}: :knowledge-check: ${m.declared_knowledge_check}, expected KC ${m.number}`);
    }

    // the outline row for this module agrees with the module file
    const row = prog.outline.modules.find((r) => r.number === m.number);
    if (!row) {
      problem(`${tag}: outline has no structure row for module ${m.number}`);
    } else {
      if (row.title !== m.title) problem(`${tag}: outline module ${m.number} title differs from ${m.source}`);
      if (row.units !== m.units.length) {
        problem(`${tag}: outline module ${m.number} lists ${row.units} units, module has ${m.units.length}`);
      }
      if (num(row.duration) !== m.duration_min) {
        problem(`${tag}: outline module ${m.number} duration "${row.duration}" != ${m.duration_min} min`);
      }
      if (row.knowledge_check !== m.number) {
        problem(`${tag}: outline module ${m.number} labels KC ${row.knowledge_check}`);
      }
    }
  }

  // outline structure table: one row per module, same count
  if (prog.outline.modules.length !== prog.modules.length) {
    problem(`${tag}: outline lists ${prog.outline.modules.length} modules, directory has ${prog.modules.length}`);
  }

  // the "Length" line and the Total row agree with the computed totals
  const len = prog.length || '';
  const lm = /(\d+)\s*modules\s*·\s*(\d+)\s*units\s*·\s*about\s*(\d+(?:\.\d+)?)\s*hours/.exec(len);
  if (!lm) {
    problem(`${tag}: cannot parse the outline Length row ("${len}")`);
  } else {
    if (Number(lm[1]) !== prog.totals.modules) problem(`${tag}: Length says ${lm[1]} modules, found ${prog.totals.modules}`);
    if (Number(lm[2]) !== prog.totals.units) problem(`${tag}: Length says ${lm[2]} units, found ${prog.totals.units}`);
    const hours = prog.totals.duration_min / 60;
    if (Math.abs(hours - Number(lm[3])) > 1) {
      problem(`${tag}: Length says about ${lm[3]} h, modules sum to ${hours.toFixed(1)} h`);
    }
  }
  const tm = /(\d+)\s*h/.exec(prog.outline.total?.duration || '');
  if (tm && Math.abs(prog.totals.duration_min / 60 - Number(tm[1])) > 1) {
    problem(`${tag}: structure Total row "${prog.outline.total.duration}" disagrees with ${prog.totals.duration_min} min`);
  }
  const tot = prog.outline.total;
  if (tot) {
    if (tot.units !== prog.totals.units) problem(`${tag}: structure Total row says ${tot.units} units, found ${prog.totals.units}`);
    if (tot.labs !== prog.totals.labs) problem(`${tag}: structure Total row says ${tot.labs} labs, found ${prog.totals.labs}`);
    if (tot.knowledge_checks !== prog.totals.modules) problem(`${tag}: structure Total row says ${tot.knowledge_checks} knowledge checks`);
  } else {
    problem(`${tag}: outline has no parseable structure Total row`);
  }
}

// ── Report ─────────────────────────────────────────────────────────────────

const summary = manifest.programmes
  .map((p) => `programme ${p.number}: ${p.totals.modules} modules, ${p.totals.units} units, ` +
    `${p.totals.knowledge_check_items} knowledge-check items, ${p.totals.labs} labs, ` +
    `${p.totals.duration_min} min`)
  .join('\n');

if (problems.length) {
  console.error(`CIE delivery check: ${problems.length} problem(s)`);
  for (const p of problems) console.error(' -', p);
  process.exit(1);
}

console.log(`CIE delivery check OK\n${summary}`);

if (!checkOnly) {
  writeFileSync(outFile, JSON.stringify(manifest, null, 2) + '\n');
  console.log(`-> ${resolve(outFile)}`);
}
