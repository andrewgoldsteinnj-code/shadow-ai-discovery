# Decisions

## D1: its own repo (Dec 6, chosen by Andrew)
The portfolio-ideas README says each picked idea gets its own repo. Same secure template as ai-vendor-risk (SHA-pinned Actions, read-only token, CODEOWNERS, Dependabot, gitleaks, pytest Stop hook). main was seeded with one empty commit so the first PR has a base. No license file yet: the license for the portfolio repos is being decided in one place and will be added to all of them together.

## D2: hunt first, then intake, then alert (Dec 6)
Most shadow AI is staff trying to do their jobs. So the chat and DNS rules are `low` and meant as an inventory hunt, the policy promises no discipline for self-reporting or first findings, and the playbook has two weeks of hunting before any alert. Only uploads (medium) and repeated uploads (high) are treated as possible data exposure.

## D3: sanctioned tools are a Sigma global filter, not edits to each rule (Dec 6)
The rules list every known AI service. An organization's approved services go in two filter files (Sigma filters specification 2.1.0), one for the proxy rules and one for the DNS rule because the field differs (`cs-host` and `query`). Intake approves a tool, the register records it, the filters stop flagging it, and a test makes those three agree. The rules can then be updated without losing local tuning.

## D4: cs-bytes means bytes from the client (Dec 6)
The Sigma taxonomy appendix's proxy section describes `cs-bytes` as bytes sent from the server and `sc-bytes` as bytes sent from the client. That is the reverse of the W3C extended log format it cites, and of the same appendix's webserver section ("cs-bytes: the number of bytes received by the server"). The kit follows W3C: `cs-bytes` is the upload size. If your proxy maps it the other way, change the field in `shadow_ai_large_upload`.

## D5: filters say `condition: not selection` (Dec 6)
The filter specification's example writes `condition: selection` for an exclusion. pySigma 2.4.0 (sigma/filters.py) turns a filter into `(rule condition) and (filter condition)`, so `selection` would keep only the sanctioned traffic. Checked by converting: with `selection` the Splunk query required `cs-host="copilot.microsoft.com"`. The filters use `not selection`, and the test matcher follows pySigma.

## D6: Sentinel output uses ASIM unifying parsers (Dec 6)
The kusto backend's `sentinel_asim` pipeline maps proxy rules to `imWebSession`, but its field list for that table has no byte count, so the upload rule failed to convert. ASIM's Web Session schema is a superset of Network Session, which defines `SrcBytes` (bytes from source to destination). `detections/pipelines/sentinel_asim_additions.yml` points proxy rules at `_Im_WebSession` and DNS at `_Im_Dns`, the unifying parsers Microsoft Learn recommends, and maps the fields itself. Process rules keep the backend's own mapping.

## D7: no ATT&CK or ATLAS tags (Dec 6)
Unsanctioned AI use is usually not an adversary technique. Tagging uploads as exfiltration would overstate what the rules find. Mappings are to NIST AI RMF, SP 800-53, CSF 2.0 and OWASP LLM02:2025 (docs/framework-mapping.md).

## D8: thresholds are judgment calls (Dec 6)
200,000 bytes for one upload, three uploads in one hour for the burst. Neither has been tuned on real traffic. Both are one line to change.

## D9: a recorded demo, built like the other portfolio demos (Dec 8)
`demo/` holds a captioned video with a synthetic voice and a click-through page. The terminal in the video replays `demo/build/session.json`, written by `demo/build/capture.py` from the Sigma matcher run over the hand-written sample logs, with `pytest` for the test count. `record.mjs` stops if the file no longer matches the narration. The voice is Kokoro af_heart; `narrate.py` refuses any model or voice file whose SHA-256 differs from the vetting report. Labels kept: the logs are synthetic, the rules have not run on real traffic or in a live SIEM, and the voice is synthetic. The demo page has its own security policy (no network, no storage, no third-party scripts).

## D10: a browser rule tester, as a JavaScript copy of the test matcher (Dec 16)
The recorded demo shows the rules working but a visitor can't try one. The rules are Sigma YAML and the only engine in the repo is the Python test matcher, so running them in a page means either Pyodide (a roughly 12 MB third-party runtime plus a page policy that allows WebAssembly), a hosted Space (a server to keep running), or a port. Chose a port of `sigma_eval.py` to plain JavaScript, with the rules, filters and samples written to `web/data.js` by `scripts/make_web_data.py` so the page needs no YAML parser and no fetch. Drift is the cost, so `tests/test_web_parity.py` runs both matchers on every sample with and without the filters, on thousands of edited events (case changes, lookalike hosts, byte counts around 200,000, missing and null fields) and on time windows for the burst rule, and fails on any difference. The page's policy blocks every network call. The `re` modifier is not ported (no rule uses it) and the page refuses it. Float strings such as "5.0" may print differently from Python in rare field comparisons.

## D11: CI runs the shared appsec pipeline, and a local check script (Dec 29)
CI had the tests and one gitleaks job. D1 said this repo uses the same template as ai-vendor-risk, which since then moved its scans into the shared workflow in appsec-pipeline (its D5). This repo now does the same: the `appsec` job calls that workflow, pinned to a full commit, so OSV-Scanner and Semgrep run as well as gitleaks. Semgrep packs are python and security-audit, plus javascript for `web/`. `scripts/check.sh` is the rendered copy from appsec-pipeline and runs the same stages on a developer machine; its settings are in `.appsec-check.env`. A test checks that CI uses the pinned shared workflow with no scan turned off.
