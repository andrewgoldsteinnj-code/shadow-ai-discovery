"""The Sigma rules fire on their sample logs, stay quiet on clean ones, and the
sanctioned-services filters do what the playbook says they do."""
import csv
import json
import uuid
from pathlib import Path

import pytest
import yaml

from detections.sigma_eval import UnsupportedSigma, evaluate, load_filters, load_rules, matches

ROOT = Path(__file__).resolve().parent.parent
DET = ROOT / "detections"
RULE_FILES = sorted((DET / "rules").glob("*.yml"))
FILTER_FILES = sorted((DET / "filters").glob("*.yml"))
SAMPLES = DET / "samples"

CHAT = "shadow_ai_chat_service"
UPLOAD = "shadow_ai_large_upload"
BURST = "shadow_ai_upload_burst"
API = "shadow_ai_model_api"
MODEL = "shadow_ai_model_download"
DNS = "shadow_ai_service_dns"
LOCAL = "shadow_ai_local_llm_runtime"

# Which rule files each sample raises with the sanctioned filters applied.
EXPECTED = {
    "proxy-benign": set(),
    "proxy-shadow-chat": {CHAT},
    "proxy-paste-upload": {CHAT, UPLOAD, BURST},
    "proxy-single-upload": {CHAT, UPLOAD},
    "proxy-api-script": {API},
    "proxy-model-download": {MODEL},
    "dns-benign": set(),
    "dns-shadow": {DNS},
    "process-benign": set(),
    "process-local-llm": {LOCAL},
}
# Without the filters, Copilot (sanctioned in the sample org) is just another AI service.
EXPECTED_UNFILTERED = dict(EXPECTED, **{"proxy-benign": {CHAT, UPLOAD}, "dns-benign": {DNS}})


def events(name):
    return [json.loads(line) for line in (SAMPLES / f"{name}.jsonl").read_text().splitlines() if line]


def rules():
    return {p.stem: load_rules([p])[0] for p in RULE_FILES}


def filters():
    return load_filters(FILTER_FILES)


def raised(evts, flts) -> set[str]:
    by_file = rules()
    counts = evaluate(list(by_file.values()), evts, flts)
    return {stem for stem, r in by_file.items() if counts[r["title"]]}


def services(kind=None):
    rows = list(csv.DictReader(open(DET / "ai_services.csv", encoding="utf-8")))
    return [r["host"] for r in rows if kind is None or r["kind"] in kind]


# --- the rules themselves ---------------------------------------------------

def test_rules_are_well_formed_and_ids_unique():
    seen = set()
    for path in RULE_FILES:
        docs = [d for d in yaml.safe_load_all(path.read_text(encoding="utf-8")) if d]
        assert len(docs) == 1, path.name
        rule = docs[0]
        assert uuid.UUID(rule["id"]).version == 4, path.name
        assert rule["id"] not in seen
        seen.add(rule["id"])
        assert rule["status"] == "experimental"
        assert rule["author"] == "Claude Code, reviewed by Andrew Goldstein"
        assert rule["level"] in {"informational", "low", "medium", "high", "critical"}
        assert rule["falsepositives"], path.name


def test_correlation_counts_the_upload_rule():
    burst = rules()[BURST]
    assert burst["correlation"]["rules"] == [rules()[UPLOAD]["name"]]


@pytest.mark.parametrize("sample", sorted(EXPECTED))
def test_sample_raises_exactly_the_expected_rules(sample):
    assert raised(events(sample), filters()) == EXPECTED[sample]


@pytest.mark.parametrize("sample", sorted(EXPECTED))
def test_sample_without_filters(sample):
    assert raised(events(sample), []) == EXPECTED_UNFILTERED[sample]


def test_every_sample_file_is_in_the_table_and_every_rule_fires_somewhere():
    assert {p.stem for p in SAMPLES.glob("*.jsonl")} == set(EXPECTED)
    assert set().union(*EXPECTED.values()) == {p.stem for p in RULE_FILES}


def test_upload_threshold_is_inclusive_and_needs_post():
    rule = rules()[UPLOAD]
    base = {"cs-host": "claude.ai", "cs-method": "POST", "cs-bytes": 200000}
    assert matches(rule, base)
    assert not matches(rule, dict(base, **{"cs-bytes": 199999}))
    assert not matches(rule, dict(base, **{"cs-method": "GET"}))
    assert not matches(rule, dict(base, **{"cs-bytes": None}))


def test_burst_needs_three_uploads_inside_one_hour():
    upload = events("proxy-paste-upload")[1]
    spread = [dict(upload, time=f"2026-11-17T{h:02d}:00:00") for h in (9, 10, 11)]
    assert evaluate([rules()[UPLOAD], rules()[BURST]], spread)[rules()[BURST]["title"]] == 0
    close = [dict(upload, time=f"2026-11-17T09:{m:02d}:00") for m in (0, 20, 59)]
    assert evaluate([rules()[UPLOAD], rules()[BURST]], close)[rules()[BURST]["title"]] == 1


def test_lookalike_hosts_and_binaries_do_not_match():
    r = rules()
    assert not matches(r[CHAT], {"cs-host": "notchatgpt.com"})
    assert not matches(r[CHAT], {"cs-host": "chatgpt.com.evil.example"})
    assert not matches(r[LOCAL], {"Image": "C:\\Users\\a\\Downloads\\ollama-notes.exe"})
    assert matches(r[LOCAL], {"Image": "C:\\Program Files\\LM Studio\\LM Studio.exe"})


def test_matcher_refuses_what_it_cannot_run():
    with pytest.raises(UnsupportedSigma):
        matches({"detection": {"s": {"cs-bytes|gte": "big"}, "condition": "s"}}, {"cs-bytes": 5})


# --- host lists stay in step -----------------------------------------------

def _list(rule, field):
    for name, item in rule["detection"].items():
        if name != "condition" and field in item:
            return item[field]
    raise AssertionError(f"{rule['title']} has no {field}")


def test_rule_host_lists_match_the_catalog():
    r = rules()
    assert _list(r[CHAT], "cs-host") == services({"chat"})
    assert _list(r[API], "cs-host") == services({"api"})
    assert _list(r[UPLOAD], "cs-host") == services({"chat", "api"})
    assert _list(r[DNS], "query") == services({"chat", "api"})


def test_filters_match_the_approved_register():
    register = list(csv.DictReader(open(ROOT / "policy" / "approved-ai-tools-register.csv", encoding="utf-8")))
    approved = sorted({h for row in register if row["status"] == "approved" for h in row["hosts"].split()})
    proxy, dns = (load_filters([DET / "filters" / f"mf_sanctioned_ai_services_{k}.yml"])[0] for k in ("proxy", "dns"))
    assert sorted(proxy["filter"]["selection"]["cs-host"]) == approved
    assert sorted(dns["filter"]["selection"]["query"]) == approved
    assert set(approved) <= set(services())


def test_filters_point_at_real_rules():
    ids = {r["id"] for r in rules().values()}
    for flt in filters():
        assert set(flt["filter"]["rules"]) <= ids, flt["title"]
        assert flt["filter"]["condition"] == "not selection", flt["title"]
