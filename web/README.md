# Browser rule tester

A static page that runs the kit's seven Sigma rules on log lines. Plain HTML, CSS and JavaScript. No server, no build step, no network calls, no storage, no third-party scripts. The page's own Content-Security-Policy enforces that.

| File | What it is |
|---|---|
| index.html, style.css, app.js | The page |
| sigma.js | A JavaScript port of `detections/sigma_eval.py` |
| data.js | The rules, filters and sample logs, written from `detections/` by `python scripts/make_web_data.py` |
| parity-check.js | Run by `tests/test_web_parity.py` with node. Not used by the page |

## View it
`python3 -m http.server -d web 8080` and open http://127.0.0.1:8080/.

## What is tested
`tests/test_web_parity.py` runs the Python matcher and `sigma.js` on every sample with and without the filters, on thousands of edited events, and on burst windows, and fails on any difference. Other tests fail if `data.js` is out of date or if the page loads anything from outside, uses `innerHTML`, `eval`, `fetch` or storage, or relaxes its script policy.

## Known limits
- It is a copy of the Python matcher, not a SIEM, and handles only the Sigma these rules use. Anything else raises an error.
- The samples are hand-written. The rules have not run on real traffic.
- Exact host matching misses subdomains. The "Move AI hosts to a subdomain" button shows it.
