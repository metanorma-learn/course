#!/usr/bin/env node
// Build the instructor knowledge-check answer key from manifest.json.
// Usage: node scripts/build-answer-key.mjs
import { readFileSync, writeFileSync } from 'node:fs'
import { join, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const m = JSON.parse(readFileSync(join(root, 'manifest.json'), 'utf8'))

let out = '= MOTC — knowledge check answer key\n\n' +
  'Answer key for the module knowledge checks (for the instructor only).\n' +
  'Generated from `manifest.json` (re-run `node scripts/build-manifest.mjs` and\n' +
  '`node scripts/build-answer-key.mjs`).\n\n'

for (const t of m.tracks) {
  out += `== ${t.title}\n\n`
  for (const mod of t.modules) {
    if (!mod.knowledge_check.length) continue
    out += `=== Module ${mod.number} — ${mod.title}\n\n`
    mod.knowledge_check.forEach((k, i) => {
      out += `${i + 1}. *${k.answer}* — ${k.explanation}\n`
    })
    out += '\n'
  }
}

writeFileSync(join(root, 'instructor-kit', 'knowledge-check-answers.adoc'), out)
let n = 0
for (const t of m.tracks) for (const mod of t.modules) n += mod.knowledge_check.length
console.log(`answer key: ${n} knowledge-check answers -> instructor-kit/knowledge-check-answers.adoc`)
