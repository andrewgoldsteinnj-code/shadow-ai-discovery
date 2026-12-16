// Usage: node web/parity-check.js golden.json
// golden.json is written by tests/test_web_parity.py from the real Python matcher.
// Prints one line per mismatch and exits 1 if there is any.
"use strict";
const fs = require("fs");
const path = require("path");
require(path.join(__dirname, "data.js"));
const S = require(path.join(__dirname, "sigma.js"));

const D = globalThis.SHADOW_DATA;
const golden = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const bad = [];
let checks = 0;

for (const c of golden.cases) {
  const filters = c.filters ? D.filters : [];
  const counts = S.evaluate(D.rules, c.events, filters);
  checks++;
  if (JSON.stringify(counts) !== JSON.stringify(c.counts)) bad.push(`${c.label}: counts js ${JSON.stringify(counts)} py ${JSON.stringify(c.counts)}`);
  for (const rule of D.rules) {
    if (rule.correlation) continue;
    const got = c.events.map((e) => S.matches(rule, e, filters));
    checks++;
    if (JSON.stringify(got) !== JSON.stringify(c.per_event[rule.file])) bad.push(`${c.label}: ${rule.file} per-event differs`);
  }
}
for (const c of golden.windows) {
  const burst = D.rules.find((r) => r.file === "shadow_ai_upload_burst");
  const byName = {};
  for (const r of D.rules) if (r.name && r.detection) byName[r.name] = r;
  const got = S.correlate(burst, byName, c.events, []);
  checks++;
  if (JSON.stringify(got) !== JSON.stringify(c.alerts)) bad.push(`${c.label}: alerts js ${JSON.stringify(got)} py ${JSON.stringify(c.alerts)}`);
}
if (bad.length) {
  console.log(bad.slice(0, 20).join("\n"));
  console.log(`${bad.length} of ${checks} checks differ`);
  process.exit(1);
}
console.log(`${checks} checks match`);
