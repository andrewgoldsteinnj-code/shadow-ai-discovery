# AI acceptable use policy

**Organization:** [Organization name]
**Owner:** [Name, role]
**Approved by:** [Name, role] on [date]
**Next review:** [date, no more than 12 months out]

This is a template for an organization of about 5 to 100 people with no full-time security staff. Replace the bracketed parts. The worked example in this repo is Northfield Bookkeeping, a fictional 14-person firm.

## 1. Why we have this policy

AI tools can save real time. They can also send client data to a company we have no contract with, keep it, and in some cases train on it. This policy tells you which AI tools you can use, what you can put into them, and how to ask for a new one. The goal is to say yes safely, not to say no.

## 2. What it covers

- Any tool that generates text, images, audio, video or code from a prompt, used for [Organization name] work. That includes chat assistants, AI features inside other apps (email, documents, meetings, design), browser extensions, phone apps and models you run on your own computer.
- AI agents: tools that can act for you, such as sending email, moving files or changing records. These always need approval (section 6).
- Work devices, and personal devices when used for work.

## 3. Approved tools

The list of approved tools is [policy/approved-ai-tools-register.csv](approved-ai-tools-register.csv), or [where your copy lives]. A tool is approved only for the account type and the data listed there. For example, Copilot may be approved with your work account but not with a personal one.

If a tool is not on the list, it is not approved yet. Ask for it with the intake form (section 7). Using an unapproved tool while you wait is not allowed.

## 4. What data can go into which tool

| Data class | Examples | Where it can go |
|---|---|---|
| Public | Our website text, published rates, public tax guidance | Any approved tool |
| Internal | Internal procedures, meeting notes without client details, drafts of our own marketing | Any approved tool |
| Confidential | Client names, engagement letters, client emails, staff records | Only tools approved for Confidential data, signed in with a work account |
| Restricted | Tax IDs and Social Security numbers, bank and card numbers, passwords and keys, health information, anything under a client NDA | Never, unless a tool has been approved for Restricted data after a full vendor review |

If you are not sure of the class, treat it as the higher one, or ask [owner].

Removing names is not always enough. A spreadsheet of balances with the client name deleted can still identify the client.

## 5. Rules for everyone

1. Use only approved tools, with the account type the register lists.
2. Do not use a personal AI account for work.
3. Do not install AI browser extensions, desktop apps or local models without approval. Extensions can read every page you open.
4. Check what the AI gives you before you use it. You are responsible for the work, including numbers, citations and code.
5. Do not let an AI tool make a decision about a client or an employee on its own.
6. Tell [owner] the same day if you put data into a tool that you should not have. We would much rather know early. Reporting a mistake promptly will not, by itself, lead to discipline.
7. Say when a client-facing document was mostly written by AI, if the client or a regulator asks or if [Organization name] requires it.

## 6. Tools that need extra review

These always go through the intake form, and usually through a vendor review using a questionnaire such as [ai-vendor-risk](https://github.com/andrewgoldsteinnj-code/ai-vendor-risk):

- Any tool that would handle Restricted data.
- Any AI agent or feature that can act: send messages, change files, approve payments, or connect to email, cloud storage or accounting systems.
- Any tool with access to all of a mailbox, drive or calendar.
- Local models and model files downloaded from public hubs.

## 7. How to ask for a new tool

Fill in the [AI tool intake form](ai-tool-intake-form.md) and send it to [owner]. You will get an answer within [10 working days]. Possible answers are: approved, approved with limits, denied, or needs a vendor review first. Approved tools are added to the register.

## 8. Monitoring

We monitor how AI services are used on [Organization name] devices and networks, so we can find tools we do not know about and protect client data. We may log:

- which AI websites and APIs a device connects to, and how much data it sends;
- AI programs that start on work computers.

We do not read the content of your conversations with AI tools as part of this monitoring. When monitoring shows an unapproved tool, the first step is a conversation and an intake form, not discipline.

## 9. When rules are broken

Most problems are fixed by a conversation and an intake form. Repeated or deliberate misuse, especially with Restricted data, is handled under [the disciplinary policy or handbook section].

## 10. Exceptions

[Owner] can approve a time-limited exception in writing. Each exception has an end date and is recorded in the register.

## 11. Review

[Owner] reviews this policy and the register at least once a year, and whenever we adopt a major new AI tool or a law that applies to us changes.

---

Template from [shadow-ai-discovery](https://github.com/andrewgoldsteinnj-code/shadow-ai-discovery). Not legal advice. Have someone qualified check it against the laws and contracts that apply to you.
