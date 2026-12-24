# Shadow AI Discovery Kit (v0.1)

Find out which AI tools people in a small organization are already using, bring them into a simple approval process, and catch sensitive uploads to tools nobody approved. For offices of about 5 to 100 people with no full-time security staff.

Built with Claude Code, reviewed by Andrew Goldstein.

## How it fits together

1. **Detect.** Seven Sigma rules look at DNS, web proxy and Windows process logs for AI chat services, model APIs, model downloads and local model runtimes.
2. **Intake.** Each tool found goes through a one-page intake form. The reviewer approves it, limits it, or says no.
3. **Record.** The decision goes in the approved tools register.
4. **Tune.** Approved tools go in a Sigma global filter, so the rules stop flagging them. A test fails if the register and filters disagree.
5. **Alert.** After two weeks of hunting, the upload rules become alerts.

The worked example is Northfield Bookkeeping, a fictional 14-person firm that already pays for Microsoft Copilot and finds staff using ChatGPT on personal accounts.

## What's in the repo

| Path | What it is |
|---|---|
| [detections/rules/](detections/rules/) | 7 Sigma rules: chat services, DNS, large uploads, an upload burst correlation, model APIs, model downloads, local LLM runtimes |
| [detections/filters/](detections/filters/) | Sanctioned-services filters for the sample organization |
| [detections/ai_services.csv](detections/ai_services.csv) | The 27 AI service hosts the rules know about |
| [detections/converted/](detections/converted/) | The rules as Splunk SPL, Elastic ES\|QL and Microsoft Sentinel KQL (ASIM) |
| [detections/README.md](detections/README.md) | Rule table, how the rules are tested, sigma-cli versions |
| [policy/ai-acceptable-use-policy.md](policy/ai-acceptable-use-policy.md) | A plain-language AI acceptable use policy template |
| [policy/ai-tool-intake-form.md](policy/ai-tool-intake-form.md) | Intake form with a triage table for the reviewer |
| [policy/approved-ai-tools-register.csv](policy/approved-ai-tools-register.csv) | The sample organization's register |
| [docs/playbook.md](docs/playbook.md) | The first 30 days, and triage for each rule |
| [web/](web/) | A page that runs the seven rules on sample or edited log lines in your browser, with no SIEM and no network |
| [demo/](demo/) | A recorded walkthrough: captioned video with a synthetic voice, and a click-through page |
| [docs/framework-mapping.md](docs/framework-mapping.md) | NIST AI RMF, SP 800-53, CSF 2.0 and OWASP mapping, with what was checked |

## Try the rules in your browser

`python3 -m http.server -d web 8080`, then open http://127.0.0.1:8080/. Pick a sample log or paste lines, switch the sanctioned-services filters on and off, and see which rules fire. Nothing is sent anywhere. See [web/README.md](web/README.md).

## Run the tests

```
pip install -r requirements-dev.txt
pytest -q
```

The tests run every rule on every sample log, with and without the filters, and check the exact set of rules each sample raises.

## Related projects

- [ai-vendor-risk](https://github.com/andrewgoldsteinnj-code/ai-vendor-risk): the full vendor review the intake form sends high-risk tools to.
- [ai-incident-tabletop](https://github.com/andrewgoldsteinnj-code/ai-incident-tabletop): exercises for when an AI tool is involved in an incident.
- [agent-identity-lab](https://github.com/andrewgoldsteinnj-code/agent-identity-lab): the Sigma testing approach this kit reuses.

## Known limits

- **Synthetic logs only.** The samples were written by hand. The rules have not been run against real proxy, DNS or Sysmon data or in a live SIEM.
- **Host lists go stale.** AI services change hostnames and new ones appear every month. `detections/ai_services.csv` was built on 2026-12-06 and needs a monthly look. Exact host matching misses subdomains.
- **Encrypted traffic.** Without TLS inspection, many proxies see only the hostname, not the path or upload size. Then only the chat, API and DNS rules work.
- **Model download and runtime patterns** come from public documentation, not from captures of the real traffic or installed copies.
- **AI inside approved apps is invisible here.** AI features in email, office suites and other SaaS run on hosts those apps already use.
- **Personal devices and phones** on mobile data are not covered. The policy and self-reporting have to carry that.
- **Thresholds are untuned** (DECISIONS D8). Splunk and Elastic correlations use fixed one-hour buckets, while the test matcher uses a sliding window, so a burst that crosses an hour boundary can be missed in the SIEM.
- **The browser page is a copy of the test matcher.** `web/sigma.js` is a JavaScript port of `detections/sigma_eval.py`, kept honest by a parity test that needs node. It handles only the part of Sigma these rules use and is not a SIEM.
- **Not legal advice.** The policy is a template. Check it against the laws and contracts that apply.
- Framework mappings were checked on 2026-12-06 to the level stated in docs/framework-mapping.md.

## License

MIT. See [LICENSE](LICENSE).
