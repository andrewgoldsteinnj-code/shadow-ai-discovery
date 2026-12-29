# Shadow AI Discovery Kit: rules for Claude Code

Read DECISIONS.md before starting work. Log finished work in PROGRESS.md.

## Rules
- Build fresh. No rules, policies, logs or client details from any company or college. The sample organization and its people are fictional.
- No secrets ever. Never commit keys, tokens or .env files.
- Plain writing: no em dashes, no filler. `tests/test_content.py` checks the em dash rule.
- The sample organization's own domains and emails use the reserved `.example` top-level domain. Real hostnames appear only for public AI services (detections/ai_services.csv) and well-known public sites in benign samples.
- A new AI service host goes in `detections/ai_services.csv` first; the tests make the rules match it.
- An approved tool goes in `policy/approved-ai-tools-register.csv` and both filters in `detections/filters/`; the tests make all three agree.
- Framework IDs are checked against the source before they go in. If only checked at title level, say so.
- After changing rules, filters or pipelines, run `scripts/convert_sigma.sh` and commit `detections/converted/`.
- The README says it was built with Claude Code and reviewed by Andrew Goldstein, and lists known limits.
- Andrew reviews and merges every change. Ask before adding any dependency or anything that costs money.
- Small and done beats big. New ideas go in NEXT.md.

## Workflow
- Work on a feature branch and open a draft PR. Never push to main.
- Tests must pass before finishing (a Stop hook runs `pytest -q`).
- Dev tools: `pip install -r requirements-dev.txt`.
- Before every push or PR, run `scripts/check.sh` (tests, secret scan, dependency scan, Semgrep, the same checks CI runs) and paste its summary block into the PR description. GitHub Actions may be unavailable, so don't rely on it. `scripts/check.sh --install-hook` runs it on every push.
