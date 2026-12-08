// Generated from build/steps.json by build/record.mjs. Do not edit by hand.
window.DEMO = {
 "recorded": "2026-12-08",
 "steps": [
  {
   "id": "intro",
   "kind": "card",
   "title": "Shadow AI discovery kit: walkthrough",
   "caption": "Which AI tools is your office already using?",
   "bullets": [
    "Seven Sigma rules watch proxy, DNS and Windows process logs for AI chat services, model APIs, model downloads and local model runtimes.",
    "Each tool found goes through a one-page intake form and into an approved tools register. Approved tools stop alerting.",
    "The logs are synthetic, for a fictional 14-person firm. Built with Claude Code, reviewed by Andrew Goldstein."
   ],
   "narration": "Which AI tools is your office already using? This kit finds out. Seven detection rules watch proxy, DNS and process logs for AI chat services, model APIs, model downloads and local model runtimes. Everything here is synthetic, for a made-up fourteen person firm."
  },
  {
   "id": "found",
   "kind": "shot",
   "title": "1. The proxy log shows a personal ChatGPT account",
   "caption": "Three requests to chatgpt.com raise the chat service rule.",
   "detail": "These are the real results of running the rules over the sample proxy log. The register has ChatGPT as under review, so nothing is filtered out.",
   "narration": "First, a proxy log. Staff are using ChatGPT on personal accounts, and three requests raise the chat service rule. The register lists ChatGPT as under review, so nothing hides it."
  },
  {
   "id": "approved",
   "kind": "shot",
   "title": "2. An approved tool stops alerting",
   "caption": "The same rules on a clean log: 3 alerts without the filter, none with it.",
   "detail": "The firm already pays for Microsoft Copilot. A global filter lists its host, so the rules stay quiet. Without the filter they would flag it.",
   "narration": "Now a clean log. The firm pays for Copilot, and without the filter the rules would flag it three times. With the approved tool filter, they say nothing. That is what keeps the alerts worth reading."
  },
  {
   "id": "upload",
   "kind": "shot",
   "title": "3. A big paste into an unapproved tool",
   "caption": "Four requests raise three rules, including the upload burst.",
   "detail": "Large uploads to an AI service are the part that matters most. A burst of them in an hour is correlated into one alert.",
   "narration": "Next, a large paste into an unapproved tool. Four requests raise three rules, and the burst rule ties the uploads together into one alert. This is the case the kit exists for."
  },
  {
   "id": "register",
   "kind": "shot",
   "title": "4. The register and the filters must agree",
   "caption": "Three tools: one approved, one under review, one denied.",
   "detail": "A test fails if an approved tool is missing from the filters, or a filtered host is not approved.",
   "narration": "Every decision goes in the approved tools register. One tool is approved, one is under review, and one is denied. A test fails if the register and the filters ever disagree."
  },
  {
   "id": "evidence",
   "kind": "card",
   "title": "What this shows",
   "bullets": [
    "44 tests pass in the run that made this video.",
    "Every result on screen came from running the rules over the sample logs.",
    "The logs are written by hand. This shows the rules do what the tests say, not how they behave on real traffic."
   ],
   "narration": "The tests passed in the run that made this video, and every result on screen came from running the rules over the sample logs. The logs are written by hand, so this shows the rules do what the tests say."
  },
  {
   "id": "limits",
   "kind": "card",
   "title": "Known limits",
   "bullets": [
    "Synthetic logs only. Not run in a live SIEM.",
    "The AI host list goes stale and needs a monthly look.",
    "Without TLS inspection, only the chat, API and DNS rules work.",
    "The voice is synthetic."
   ],
   "narration": "The logs are synthetic and the rules have not run in a live system. The host list goes stale, and without TLS inspection only some rules work. The voice is synthetic."
  }
 ]
};
