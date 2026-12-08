// Records the walkthrough video and the replay screenshots. The terminal is a plain HTML page in headless Chromium that
// replays build/session.json, which capture.py wrote from a real run of the rules over the sample logs. Nothing on screen is typed by hand.
// Needs: node, ffmpeg, the `playwright` node package with Chromium, and (optional) the narration from narrate.py.
// Run from the repo root:  python demo/build/capture.py && node demo/build/record.mjs
import { mkdirSync, rmSync, readFileSync } from "node:fs";
import { createRequire } from "node:module";
import path from "node:path";
import { setup, cardPage, finish, wait } from "./lib.mjs";
const { chromium } = createRequire(import.meta.url)("playwright");

const ROOT = process.cwd(), DEMO = path.join(ROOT, "demo"), SHOTS = path.join(DEMO, "shots"), TMP = "/tmp/shadow-ai-demo-record";
const { spec, STEP, AUDIO, audioMs, starts, ends, timing } = setup(DEMO);
const S = JSON.parse(readFileSync(path.join(DEMO, "build", "session.json"), "utf8"));
const LABEL = "Shadow AI discovery kit demo";
rmSync(TMP, { recursive: true, force: true }); mkdirSync(TMP, { recursive: true }); mkdirSync(SHOTS, { recursive: true });

// The claims on the cards and in the narration must match what was captured.
const expect = (ok, msg) => { if (!ok) throw new Error("session.json does not match the narration: " + msg); };
const sum = (o) => Object.values(o).reduce((a, b) => a + b, 0);
const chat = S.samples["proxy-shadow-chat"], clean = S.samples["proxy-benign"], paste = S.samples["proxy-paste-upload"];
expect(S.rules.length === 7, "seven rules");
expect(chat.events === 3 && sum(chat.with_filters) === 3 && chat.with_filters.shadow_ai_chat_service === 3, "three chat hits on the shadow chat log");
expect(sum(clean.with_filters) === 0 && sum(clean.without_filters) === 3, "clean log: none with the filter, three without");
expect(paste.events === 4 && Object.keys(paste.with_filters).length === 3 && paste.with_filters.shadow_ai_upload_burst === 1, "paste log: four requests, three rules, one burst");
expect(S.register.length === 3 && ["approved", "under_review", "denied"].every((s) => S.register.some((r) => r.status === s)), "register has one tool in each status");
expect(S.tests.code === 0 && S.tests.passed > 0, "tests passed");
const fill = (x) => x.replace("{N}", S.tests.passed);
for (const st of spec.steps) { if (st.caption) st.caption = fill(st.caption); if (st.bullets) st.bullets = st.bullets.map(fill); }

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1, recordVideo: { dir: TMP, size: { width: 1280, height: 720 } } });
const page = await ctx.newPage();
timing.start();

const TERM_HTML = `<!doctype html><meta charset=utf-8><style>
 body{margin:0;background:#0b1220;font:20px/1.42 "DejaVu Sans Mono",monospace;color:#d7dee9}
 #bar{background:#14213d;color:#f4b942;font:700 22px system-ui,sans-serif;padding:16px 30px;letter-spacing:.02em}
 #t{padding:20px 30px;height:640px;overflow:hidden;box-sizing:border-box}
 .l{white-space:pre-wrap;overflow-wrap:anywhere;min-height:1.42em} .p{color:#7ee787} .dim{color:#7d8ba1}
 .allow{color:#7ee787;font-weight:700} .deny{color:#ff7b72;font-weight:700}
 .hl{color:#f4b942} .cur{display:inline-block;width:.6em;background:#d7dee9;height:1.1em;vertical-align:text-bottom}
</style><div id=bar></div><div id=t></div>`;
const ensureTerminal = async () => { if (!(await page.$("#t"))) await page.setContent(TERM_HTML); };
const T = {
  title: (txt) => page.evaluate((x) => { document.getElementById("bar").textContent = x; }, txt),
  clear: () => page.evaluate(() => { document.getElementById("t").textContent = ""; }),
  async line(parts, ms = 140) {
    await page.evaluate((ps) => { const d = document.createElement("div"); d.className = "l";
      for (const [c, x] of ps) { const s = document.createElement("span"); if (c) s.className = c; s.textContent = x; d.appendChild(s); }
      const t = document.getElementById("t"); t.appendChild(d); while (t.scrollHeight > t.clientHeight + 2 && t.firstChild) t.removeChild(t.firstChild); }, parts);
    await wait(ms);
  },
  async type(text, per = 22) {
    await page.evaluate(() => { const d = document.createElement("div"); d.className = "l"; d.id = "cmd";
      d.innerHTML = '<span class="p">$ </span><span id="ct"></span><span class="cur"></span>'; document.getElementById("t").appendChild(d); });
    for (let i = 0; i < text.length; i += 2) { const chunk = text.slice(i, i + 2); await page.evaluate((c) => { document.getElementById("ct").textContent += c; }, chunk); await wait(per); }
    await page.evaluate(() => { document.querySelector("#cmd .cur")?.remove(); document.getElementById("cmd").removeAttribute("id"); document.getElementById("ct").removeAttribute("id"); });
    await wait(260);
  },
};
const shot = (id) => page.screenshot({ path: path.join(SHOTS, `${id}.png`) });
const hits = (o) => Object.entries(o).map(([r, n]) => [["deny", String(n).padStart(2) + "  "], ["", r]]);

timing.begin("intro"); await cardPage(page, STEP.intro, LABEL); await page.screenshot({ path: path.join(DEMO, "poster.png") }); await timing.end("intro", 4000);

timing.begin("found"); await ensureTerminal(); await T.title(STEP.found.title); await T.clear();
await T.line([["dim", "# 7 Sigma rules + sanctioned filters over detections/samples/proxy-shadow-chat.jsonl"]], 400);
await T.line([["dim", `${chat.events} log lines read`]], 300);
for (const p of hits(chat.with_filters)) await T.line(p, 800);
await T.line([["hl", "chatgpt.com is under review in the register, so the filter does not hide it"]], 300);
await shot("found"); await timing.end("found", 6000);

timing.begin("approved"); await ensureTerminal(); await T.title(STEP.approved.title); await T.clear();
await T.line([["dim", "# same rules over detections/samples/proxy-benign.jsonl (Microsoft Copilot, work accounts)"]], 400);
await T.line([["dim", `${clean.events} log lines read`]], 300);
await T.line([["dim", "without the sanctioned filter:"]], 300);
for (const p of hits(clean.without_filters)) await T.line(p, 700);
await T.line([["dim", "with the sanctioned filter:"]], 300);
await T.line([["allow", " 0  no alerts"]], 700);
await shot("approved"); await timing.end("approved", 6000);

timing.begin("upload"); await ensureTerminal(); await T.title(STEP.upload.title); await T.clear();
await T.line([["dim", "# same rules over detections/samples/proxy-paste-upload.jsonl"]], 400);
await T.line([["dim", `${paste.events} log lines read`]], 300);
for (const p of hits(paste.with_filters)) await T.line(p, 800);
await T.line([["hl", "the burst rule counts the large uploads inside one hour"]], 300);
await shot("upload"); await timing.end("upload", 6000);

timing.begin("register"); await ensureTerminal(); await T.title(STEP.register.title); await T.clear();
await T.type("cat policy/approved-ai-tools-register.csv   # columns shortened");
await T.line([["dim", "tool".padEnd(20) + "status".padEnd(15) + "hosts".padEnd(30) + "intake"]], 250);
for (const r of S.register) await T.line([["", r.tool.padEnd(20)], [r.status === "approved" ? "allow" : r.status === "denied" ? "deny" : "hl", r.status.padEnd(15)], ["", r.hosts.padEnd(30) + r.intake_id]], 800);
await T.line([["dim", "tests/test_detections.py fails if this table and the filters disagree"]], 300);
await shot("register"); await timing.end("register", 6000);

timing.begin("evidence"); await cardPage(page, STEP.evidence, LABEL); await timing.end("evidence", 5000);
timing.begin("limits"); await cardPage(page, STEP.limits, LABEL); await timing.end("limits", 3500);
const total = timing.now() + 600; await wait(600);

await ctx.close(); await browser.close();
const used = finish({ TMP, DEMO, spec, AUDIO, audioMs, starts, ends, total });
console.log(`done: ${(total / 1000).toFixed(1)}s, narration files used: ${used}`);
