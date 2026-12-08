"""Run the real rules over the sample logs and write what happened to session.json.

    python demo/build/capture.py        (from the repo root, with requirements-dev.txt installed)

The recorder replays this file as a terminal. Rule hits come from the Sigma matcher in detections/sigma_eval.py,
run over the synthetic sample logs for the fictional firm. The test count comes from running pytest.
"""
import csv
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from detections.sigma_eval import evaluate, load_filters, load_rules  # noqa: E402

DET = ROOT / "detections"


def main() -> None:
    by_file = {p.stem: load_rules([p])[0] for p in sorted((DET / "rules").glob("*.yml"))}
    filters = load_filters(sorted((DET / "filters").glob("*.yml")))

    def raised(events, flts):
        counts = evaluate(list(by_file.values()), events, flts)
        return {stem: counts[r["title"]] for stem, r in by_file.items() if counts[r["title"]]}

    out = {"samples": {}}
    for path in sorted((DET / "samples").glob("*.jsonl")):
        events = [json.loads(x) for x in path.read_text().splitlines() if x]
        out["samples"][path.stem] = {"events": len(events), "with_filters": raised(events, filters), "without_filters": raised(events, [])}
    reg = list(csv.DictReader(open(ROOT / "policy" / "approved-ai-tools-register.csv", encoding="utf-8")))
    out["register"] = [{k: r[k] for k in ("tool", "status", "hosts", "intake_id")} for r in reg]
    out["rules"] = sorted(by_file)
    t = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True, timeout=900)
    last = t.stdout.strip().splitlines()[-1]
    n = re.search(r"(\d+) passed", last)
    out["tests"] = {"line": last, "passed": int(n[1]) if n else 0, "code": t.returncode}
    (ROOT / "demo" / "build" / "session.json").write_text(json.dumps(out, indent=1) + "\n")
    print("captured:", len(out["samples"]), "samples,", last)


if __name__ == "__main__":
    main()
