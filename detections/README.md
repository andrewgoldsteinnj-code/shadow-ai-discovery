# Detections

Seven Sigma rules, two global filters and the samples that test them. Built with Claude Code and reviewed by Andrew Goldstein. Rule status is `experimental`: tested on synthetic logs, not in a live SIEM.

## The rules

| Rule | Log | Level | Fires when |
|---|---|---|---|
| `shadow_ai_chat_service` | proxy | low | a browser reaches a known AI chat service |
| `shadow_ai_service_dns` | dns | low | a device looks up a known AI chat service or model API |
| `shadow_ai_large_upload` | proxy | medium | one POST of 200,000 bytes or more goes to an AI chat service or model API |
| `shadow_ai_upload_burst` | proxy (correlation) | high | the same client makes 3 or more large uploads in one hour |
| `shadow_ai_model_api` | proxy | medium | a host calls a model provider's API directly |
| `shadow_ai_model_download` | proxy | medium | model weight files are downloaded from Hugging Face or pulled from the Ollama registry |
| `shadow_ai_local_llm_runtime` | Windows process creation | medium | Ollama, LM Studio, llama.cpp server or KoboldCpp starts |

Field names follow the Sigma taxonomy appendix: `cs-host`, `cs-method`, `cs-bytes`, `c-uri`, `src_ip` for proxy (with `cs-bytes` read as in W3C, DECISIONS D4), `query` for DNS as in SigmaHQ's DNS rules, and Sysmon field names for process creation.

## The filters

`filters/mf_sanctioned_ai_services_proxy.yml` and `filters/mf_sanctioned_ai_services_dns.yml` list the services the sample organization approved. They follow the Sigma filters specification 2.1.0 and are applied with `sigma convert --filter`. They use `condition: not selection` (DECISIONS D5).

## Samples

`samples/` holds 10 JSON Lines files for Northfield Bookkeeping (fictional). Addresses are private (10.20.0.0/24) or from documentation ranges (203.0.113.0/24).

| Sample | With filters | Without filters |
|---|---|---|
| proxy-benign | nothing | chat, upload (Copilot is approved, so only the filter keeps it quiet) |
| proxy-shadow-chat | chat | same |
| proxy-single-upload | chat, upload | same |
| proxy-paste-upload | chat, upload, burst | same |
| proxy-api-script | model API | same |
| proxy-model-download | model download | same |
| dns-benign | nothing | DNS |
| dns-shadow | DNS | same |
| process-benign | nothing (includes a lookalike `ollama-notes.exe`) | same |
| process-local-llm | local runtime | same |

## How the rules are checked

1. **In pytest.** `tests/test_detections.py` runs every rule on every sample with `sigma_eval.py`, a small matcher for the part of Sigma these rules use, adapted from agent-identity-lab with numeric modifiers and global filters added. It refuses Sigma it does not implement rather than guessing. Raising the upload threshold to 600,000 failed 7 tests; writing a filter as `condition: selection` failed 6. Other tests check the upload threshold edge, the one-hour window, lookalike hosts and binaries, and that the rule host lists match `ai_services.csv`.
2. **With sigma-cli.** `scripts/convert_sigma.sh` runs `sigma check` on rules and filters, then converts them with the sample filters applied. Output is in `converted/`.

| Target | Packages |
|---|---|
| Splunk, Elastic ES\|QL | sigma-cli 4.1.2, pySigma 2.4.0, pysigma-backend-splunk 3.1.0, pySigma-backend-elasticsearch 2.2.0 |
| Sentinel (KQL, ASIM) | sigma-cli 3.1.0, pySigma 1.5.1, pySigma-backend-kusto 1.0.1, plus `pipelines/sentinel_asim_additions.yml` (DECISIONS D6) |

Splunk and Elastic output use the generic field names with no pipeline. Add your index and map fields to your proxy's names. The ATT&CK tag validator was turned off (`-x attacktag`) because the rules carry no ATT&CK tags (DECISIONS D7).
