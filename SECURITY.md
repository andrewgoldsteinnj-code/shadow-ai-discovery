# Security

This repo holds Sigma rules, synthetic sample logs, policy templates and tests. It doesn't connect to any service. The sample logs were written by hand for a fictional organization; they are not captures of real traffic.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button on the Security tab.

## What CI blocks
The scans run from the shared [appsec-pipeline](https://github.com/andrewgoldsteinnj-code/appsec-pipeline) workflow, pinned to a commit (DECISIONS D11). `scripts/check.sh` runs the same stages on a developer machine.
- A secret in any commit (gitleaks, full history).
- A high or critical finding with a fixed release in `requirements-dev.txt` (OSV-Scanner).
- A Semgrep finding rated ERROR, HIGH or CRITICAL, or a Semgrep scan that fails.
- A failed test (pytest).

## Adding a dependency
Ask Andrew first (CLAUDE.md). sigma-cli is used to convert the rules but is not a dependency of the repo; detections/README.md lists the versions.
