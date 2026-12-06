# AI tool intake form

Use this form to ask for an AI tool, or when the monitoring finds one already in use. Part A is for the person asking. Part B is for the reviewer. It should take about 10 minutes to fill in Part A.

Intake ID: [NB-YYYY-NNN]
Date received: [date]

## Part A: the person asking

**A1. Your name and team:**

**A2. Tool name, vendor and website:**

**A3. What will you use it for?** One or two sentences. What does it save, or make possible?

**A4. Are you already using it?** ( ) No ( ) Yes, since [date]
If yes, thank you for saying so. It does not count against you.

**A5. Which account would you use?**
( ) Free personal account
( ) Paid personal account
( ) A team or business plan paid by [Organization name]
( ) Our existing work sign-in (single sign-on)
( ) Not sure

**A6. What data would go into it?** Tick every class that applies (policy section 4).
[ ] Public  [ ] Internal  [ ] Confidential  [ ] Restricted  [ ] Not sure

**A7. Can it take actions for you?** For example send email, edit files, post messages, or connect to email, cloud storage or the accounting system.
( ) No, it only answers ( ) Yes: [what it can do] ( ) Not sure

**A8. How would you install or reach it?**
[ ] Website  [ ] Browser extension  [ ] Desktop app  [ ] Phone app  [ ] Feature inside an app we already use  [ ] Model running on my computer

**A9. Who else would use it?** ( ) Just me ( ) My team ( ) Everyone

**A10. What does it cost?** [amount, per user, per month] ( ) Free ( ) Not sure

## Part B: the reviewer

**B1. Vendor terms checked** (from the vendor's own pages, for the account type in A5):

| Question | Answer | Where it says so |
|---|---|---|
| Does the vendor train on our inputs? Can we turn that off? | | |
| How long are inputs and outputs kept? | | |
| Can we use our work sign-in (SSO)? | | |
| Where is data stored? | | |
| Is there an admin console or usage log we can see? | | |

**B2. Triage.** The first rule that applies decides the path.

| If | Then |
|---|---|
| A6 includes Restricted | Full vendor review before any decision. Default answer while waiting: denied. |
| A7 is Yes (it can act) | Full vendor review, plus a written list of what it may and may not do. |
| A8 is a browser extension or local model | Check permissions or model source; approved only with limits. |
| A5 is a personal account and A6 includes Confidential | Denied for that account type. Offer a business plan or an approved alternative. |
| Otherwise | Reviewer decides with B1. |

A full vendor review means a questionnaire such as [ai-vendor-risk](https://github.com/andrewgoldsteinnj-code/ai-vendor-risk), with evidence from the vendor.

**B3. Decision:** ( ) Approved ( ) Approved with limits ( ) Denied ( ) Needs vendor review

**B4. Highest data class allowed:** ( ) Public ( ) Internal ( ) Confidential ( ) Restricted

**B5. Conditions:** (account type, teams, settings that must be on or off)

**B6. Review by:** [date, 6 to 12 months out]

**B7. Reviewer and date:**

## After the decision

1. Add a row to [approved-ai-tools-register.csv](approved-ai-tools-register.csv) with the decision, even if it is denied.
2. If approved: add its hosts to both sanctioned filters in `detections/filters/`, so the hunting rules stop flagging it. The tests check the register and filters agree.
3. Tell the person who asked, and their team if others were already using it.
4. If denied and the tool was already in use: agree a date to stop, and what happens to data already in the tool (export, delete, or ask the vendor to delete).
