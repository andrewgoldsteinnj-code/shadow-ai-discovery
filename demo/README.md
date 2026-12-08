# Recorded demo

A static walkthrough of the Shadow AI Discovery Kit: a captioned video and a click-through replay. Plain HTML, CSS and JavaScript. No server, no network calls, no storage, no third-party scripts (the page's own security policy enforces that).

Everything on screen is the real output of the Sigma matcher in `detections/sigma_eval.py` run over the hand-written sample logs for the fictional firm, on 2026-12-08. The terminal in the video is an HTML page that replays `build/session.json`, which `build/capture.py` wrote from that run. The rule hits, the register rows and the test count were not typed by hand. `record.mjs` stops if the file no longer matches what the narration claims.

| File | What it is |
|---|---|
| index.html, replay.css, replay.js | The page |
| steps.js | The step text, generated from build/steps.json |
| shots/ | One screenshot per step |
| walkthrough.mp4, walkthrough.vtt, poster.png | The video with a synthetic voice and a closed caption track, the same captions as a file, and the still |
| walkthrough-open-captions.mp4 | The same video with the captions burned in |
| build/ | The scripts that capture the run, make the narration and record the video again; session.json is the captured run |

## View it
Caption tracks only load over http: `python3 -m http.server -d demo 8080`, then open http://127.0.0.1:8080/.

## Make it again
```
python demo/build/capture.py     # rules over the sample logs -> build/session.json (runs pytest)
python -I demo/build/narrate.py  # optional voice; read its header first
node demo/build/record.mjs       # needs node, ffmpeg and the playwright node package with Chromium
```
`build/narrate.py` makes one WAV per step with Kokoro-82M (Apache-2.0) on the CPU. It checks the model and voice files against the SHA-256 values in the Kokoro vetting report, loads safetensors only, and stops on a mismatch. The voice is Kokoro af_heart, synthetic, and the page says so. Without `build/audio/` the video is silent and timed from the word count.

## Known limits
- The logs are synthetic and the rules have not run on real traffic or in a live SIEM.
- The video shows rule hits and the register. It does not show the intake form being filled in.
- The test count on the evidence card is from the run that made the video.
