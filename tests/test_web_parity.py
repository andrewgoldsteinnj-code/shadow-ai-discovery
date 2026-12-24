"""The in-browser rule tester (web/) matches the Python matcher.

web/sigma.js is a port of detections/sigma_eval.py, so it can drift. These tests run the
Python matcher and the JavaScript on the same events: every sample with and without the
filters, thousands of edited events (changed case, lookalike hosts, byte counts either side
of the threshold, missing and null fields), and time windows for the burst rule. They fail on
any difference. Needs node (v18 or later).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from detections.sigma_eval import correlate, evaluate, load_filters, load_rules, matches

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
DET = ROOT / "detections"
NODE = shutil.which("node")
needs_node = pytest.mark.skipif(NODE is None, reason="node is not installed")

RULE_FILES = sorted((DET / "rules").glob("*.yml"))
RULES = {p.stem: load_rules([p])[0] for p in RULE_FILES}
FILTERS = load_filters(sorted((DET / "filters").glob("*.yml")))
SAMPLES = {p.stem: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
           for p in sorted((DET / "samples").glob("*.jsonl"))}


def variants(value):
    """Edited versions of one field value."""
    out = [None, "", " ", "x" + str(value), str(value) + ".evil.test", str(value) + " "]
    if isinstance(value, str):
        out += [value.upper(), value.lower(), value.title(), value.replace("\\", "/"), value[1:], value[:-1]]
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        out += [value - 1, value + 1, 0, 199999, 200000, 200001, str(value), "abc", -5, 1e6, True, str(value) + ".0"]
    return out


def mutated_events():
    events = []
    for evts in SAMPLES.values():
        for e in evts:
            events.append(e)
            for field, value in e.items():
                if field == "time":
                    continue
                for v in variants(value):
                    events.append(dict(e, **{field: v}))
                events.append({k: x for k, x in e.items() if k != field})
    return events


def _case(label, events, use_filters):
    filters = FILTERS if use_filters else []
    return {
        "label": label,
        "events": events,
        "filters": use_filters,
        "counts": evaluate(list(RULES.values()), events, filters),
        "per_event": {stem: [matches(r, e, filters) for e in events]
                      for stem, r in RULES.items() if "correlation" not in r},
    }


def golden_cases():
    cases = []
    for name, evts in SAMPLES.items():
        for use in (True, False):
            cases.append(_case(f"{name} filters={use}", evts, use))
    muts = mutated_events()
    for use in (True, False):
        for i in range(0, len(muts), 400):
            cases.append(_case(f"edited events {i} filters={use}", muts[i:i + 400], use))
    return cases


def window_cases():
    upload = next(e for e in SAMPLES["proxy-paste-upload"] if e["cs-bytes"] >= 200000)
    burst = RULES["shadow_ai_upload_burst"]
    base = {RULES["shadow_ai_large_upload"]["name"]: RULES["shadow_ai_large_upload"]}
    cases = []
    patterns = [[0, 20, 59], [0, 30, 61], [0, 60, 120], [0, 0, 0], [0, 59, 119], [0, 30], [0, 10, 20, 30, 200],
                [0, 15, 30, 45, 60, 75], [0, 61, 62, 63], [0, 60, 60, 60]]
    for pattern in patterns:
        for ips in (None, "alternate"):
            events = []
            for i, minute in enumerate(pattern):
                e = dict(upload, time=f"2026-11-17T{9 + minute // 60:02d}:{minute % 60:02d}:00")
                if ips == "alternate":
                    e["src_ip"] = f"10.20.0.{30 + i % 2}"
                events.append(e)
            for tz in ("", "Z"):
                evts = [dict(e, time=e["time"] + tz) for e in events]
                cases.append({"label": f"{pattern} {ips} tz={tz!r}", "events": evts,
                              "alerts": correlate(burst, base, evts, [])})
    return cases


@needs_node
def test_javascript_matcher_matches_python(tmp_path):
    golden = tmp_path / "golden.json"
    golden.write_text(json.dumps({"cases": golden_cases(), "windows": window_cases()}))
    result = subprocess.run([NODE, str(WEB / "parity-check.js"), str(golden)], capture_output=True, text=True, timeout=300)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "checks match" in result.stdout


def test_the_edits_reach_both_outcomes():
    cases = golden_cases()
    assert sum(len(c["events"]) for c in cases) > 5000
    fired = {t for c in cases for t, n in c["counts"].items() if n}
    quiet = {t for c in cases for t, n in c["counts"].items() if not n}
    titles = {r["title"] for r in RULES.values()}
    assert fired == titles, "every rule must fire somewhere"
    assert quiet == titles, "every rule must stay quiet somewhere"
    alerts = [c["alerts"] for c in window_cases()]
    assert any(alerts) and not all(alerts)


def test_web_data_is_up_to_date():
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "make_web_data.py"), "--check"], capture_output=True, text=True)
    assert result.returncode == 0, "web/data.js is out of date: run python scripts/make_web_data.py"


def test_the_page_stays_offline_and_safe():
    html = (WEB / "index.html").read_text(encoding="utf-8")
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html).group(1)
    assert "default-src 'none'" in csp and "connect-src 'none'" in csp
    assert "script-src 'self'" in csp and "'unsafe-inline'" not in csp and "'unsafe-eval'" not in csp
    for path in WEB.glob("*"):
        if path.suffix not in {".html", ".js", ".css"} or path.name == "parity-check.js":
            continue
        text = path.read_text(encoding="utf-8")
        if path.name != "data.js":  # data.js holds rule text and sample logs, shown as text and never loaded
            loads = re.sub(r"<a [^>]*>", "", text)
            assert not re.search(r"https?://", loads), f"{path.name} names an outside address"
            for banned in ("innerHTML", "outerHTML", "insertAdjacentHTML", "document.write", "eval(", "new Function",
                           "fetch(", "XMLHttpRequest", "localStorage", "sessionStorage", "WebSocket"):
                assert banned not in text, f"{path.name} uses {banned}"
