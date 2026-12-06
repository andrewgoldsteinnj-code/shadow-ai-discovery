# Running the kit: the first 30 days

For one person, part time, in an office of 5 to 100 people. The example is Northfield Bookkeeping (fictional, 14 staff, Microsoft 365, a DNS filtering service, no web proxy at first).

## Week 0: decide and tell people

1. Adapt and approve the [AI acceptable use policy](../policy/ai-acceptable-use-policy.md). Section 8 tells staff that AI use is monitored. Send it before turning anything on.
2. Say that anyone already using an AI tool can report it on the [intake form](../policy/ai-tool-intake-form.md) in the next two weeks with no consequences. Self-reporting finds things the logs cannot, such as phone apps.
3. List tools you already pay for that include AI (for Northfield, Copilot in Microsoft 365). Put them in the register and the sanctioned filters.

## Week 1 and 2: hunt, do not alert

Turn on whichever logs you have:

| Log | Where a small office gets it | Rules it feeds |
|---|---|---|
| DNS queries | DNS filtering service, firewall, Pi-hole | `shadow_ai_service_dns` |
| Web proxy or secure web gateway | Cloud web filter, firewall with web logging | `shadow_ai_chat_service`, `shadow_ai_large_upload`, `shadow_ai_upload_burst`, `shadow_ai_model_api`, `shadow_ai_model_download` |
| Process starts on Windows | Sysmon event 1, or the EDR you already run | `shadow_ai_local_llm_runtime` |

Run the rules as saved searches once a day. Write down each service, device and user that shows up. Do not contact anyone yet unless the upload burst rule fires.

## Week 3: intake and decide

For every service found, ask the user to fill in Part A of the intake form. Decide with Part B. Update the register and filters.

## Week 4 onward: alert

Turn the medium and high rules into alerts. Keep the low rules as a weekly hunt. Each new service found goes through intake.

## Triage, rule by rule

| Rule | Level | First question | Usual outcome |
|---|---|---|---|
| `shadow_ai_chat_service` | low | Is this tool in the register? | Intake form |
| `shadow_ai_service_dns` | low | Which device, and who uses it? | Intake form |
| `shadow_ai_large_upload` | medium | What was uploaded, and what data class was it? | Talk to the user; if Restricted data went in, follow the incident steps below |
| `shadow_ai_upload_burst` | high | Same as above, today | Same as above |
| `shadow_ai_model_api` | medium | Which process made the call, and whose API key is it? | Find the key, move it to a managed account or revoke it |
| `shadow_ai_model_download` | medium | Which model, which file format, who asked for it? | Intake form; delete pickle-format files (.bin, .pt, .pth, .ckpt) from unknown sources |
| `shadow_ai_local_llm_runtime` | medium | Is it listening only on 127.0.0.1? | Intake form; if it listens on the network, stop it first |

## If Restricted data went into an unapproved tool

1. Find out what data, how much, which tool and which account.
2. Ask the user to delete the conversation and any uploaded files, and check the tool's data controls (history, training opt-out).
3. Ask whether a client contract, a regulator or a breach notification law applies. That is a question for whoever handles legal matters for the organization.
4. Record it, and the fix, so the next policy review can learn from it.

For a full exercise of an AI incident, see the scenarios in [ai-incident-tabletop](https://github.com/andrewgoldsteinnj-code/ai-incident-tabletop).
