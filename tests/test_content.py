import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", ".pytest_cache", "__pycache__"}
TEXT = [p for p in ROOT.rglob("*") if p.is_file() and not SKIP & set(p.parts)
        and p.suffix in {".md", ".yml", ".csv", ".jsonl", ".py", ".sh", ".txt"}]
DOCS = [p for p in TEXT if p.suffix == ".md"]


def test_no_em_dashes():
    bad = [str(p.relative_to(ROOT)) for p in TEXT if "\u2014" in p.read_text(encoding="utf-8")]
    assert not bad, bad


def test_relative_links_resolve():
    broken = []
    for p in DOCS:
        for t in re.findall(r"\]\(([^)#\s]+)\)", p.read_text(encoding="utf-8")):
            if "://" not in t and not (p.parent / t).exists():
                broken.append(f"{p.relative_to(ROOT)} -> {t}")
    assert not broken, broken


def test_readme_names_reviewer_and_limits():
    text = (ROOT / "README.md").read_text()
    assert "Built with Claude Code, reviewed by Andrew Goldstein" in text
    assert "## Known limits" in text


def test_no_personal_brand_or_emails():
    pattern = re.compile("ae" + "gis|" + r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", re.I)
    hits = []
    for p in TEXT:
        for m in pattern.finditer(p.read_text(encoding="utf-8")):
            if not m.group(0).endswith(".example") and m.group(0) != "noreply@anthropic.com":
                hits.append(f"{p.relative_to(ROOT)}: {m.group(0)}")
    assert not hits, hits


def test_sample_org_hosts_use_example_tld():
    for p in (ROOT / "detections" / "samples").glob("*.jsonl"):
        for host in re.findall(r"[a-z0-9.-]*northfield[a-z0-9.-]*", p.read_text()):
            assert host.endswith(".example"), (p.name, host)


def test_register_is_well_formed():
    rows = list(csv.DictReader(open(ROOT / "policy" / "approved-ai-tools-register.csv", encoding="utf-8")))
    assert rows
    for r in rows:
        assert r["status"] in {"approved", "approved_with_limits", "denied", "under_review"}, r["tool"]
        assert re.fullmatch(r"NB-\d{4}-\d{3}", r["intake_id"]), r["tool"]
        if r["status"].startswith("approved"):
            assert r["data_allowed"] in {"Public", "Internal", "Confidential", "Restricted"}, r["tool"]
            assert r["review_by"], r["tool"]


def test_policy_and_form_agree_on_data_classes_and_decisions():
    policy = (ROOT / "policy" / "ai-acceptable-use-policy.md").read_text()
    form = (ROOT / "policy" / "ai-tool-intake-form.md").read_text()
    for cls in ("Public", "Internal", "Confidential", "Restricted"):
        assert f"| {cls} |" in policy and cls in form, cls
    for decision in ("approved with limits", "denied", "vendor review"):
        assert decision in policy.lower() and decision in form.lower(), decision
    assert "## 8. Monitoring" in policy  # staff are told before monitoring starts


def test_playbook_covers_every_rule():
    text = (ROOT / "docs" / "playbook.md").read_text()
    for rule in (ROOT / "detections" / "rules").glob("*.yml"):
        assert f"`{rule.stem}`" in text, rule.stem


def test_converted_queries_cover_every_rule():
    conv = ROOT / "detections" / "converted"
    rules = [p for p in (ROOT / "detections" / "rules").glob("*.yml")]
    for out in ("splunk.txt", "elastic-esql.txt"):
        text = (conv / out).read_text()
        assert all(f"### detections/rules/{r.name}" in text for r in rules), out
    kql = (conv / "sentinel-asim-kql.txt").read_text()
    assert all(f"### detections/rules/{r.name}" in kql for r in rules if "correlation:" not in r.read_text())
    assert "copilot.microsoft.com\"))" in kql or "not(HttpHost" in kql  # filter applied
