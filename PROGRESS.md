# Progress

## 2026-12-06: v0.1
- Seven Sigma rules (proxy, DNS, Windows process) and two sanctioned-services filters, with 10 synthetic sample logs for a fictional 14-person firm.
- Test matcher adapted from agent-identity-lab, plus numeric modifiers and global filters.
- Converted queries for Splunk, Elastic ES|QL and Microsoft Sentinel (ASIM).
- AI acceptable use policy template, intake form, approved tools register, 30-day playbook, framework mapping.

## 2026-12-08: demo
- Added `demo/`: a video of about 1 minute 50 seconds with a synthetic voice and closed captions (a second copy has them burned in), and a click-through page. It shows a personal ChatGPT account raising the chat rule, an approved tool going quiet with the sanctioned filter, a large paste raising three rules including the burst, and the approved tools register. 44 tests passed during the capture (DECISIONS D9).
- No change to rules, filters, policy or tests.

## 2026-12-16: browser rule tester
- Added `web/` (DECISIONS D10): the seven rules run on sample or edited log lines in a page, with the filters switchable. `tests/test_web_parity.py` checks the JavaScript against the Python matcher on 5,000+ edited events and time windows.

## 2026-12-29: local check script and shared CI scans
- Added `scripts/check.sh` (the rendered copy from appsec-pipeline) and `.appsec-check.env`, so tests, the secret scan, the dependency scan and Semgrep run locally with the same pins as CI (DECISIONS D11).
- CI now calls the shared appsec workflow, pinned to a commit, instead of its own gitleaks job. Two new hygiene tests check it.
- No change to rules, filters, policy or the page.
