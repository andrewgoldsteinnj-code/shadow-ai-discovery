# Security

This repo holds Sigma rules, synthetic sample logs, policy templates and tests. It doesn't connect to any service. The sample logs were written by hand for a fictional organization; they are not captures of real traffic.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button on the Security tab.

## What CI blocks
- A secret in any commit (gitleaks, full history).
- A failed test (pytest).

## Adding a dependency
Ask Andrew first (CLAUDE.md). sigma-cli is used to convert the rules but is not a dependency of the repo; detections/README.md lists the versions.
