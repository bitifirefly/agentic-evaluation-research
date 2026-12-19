"""Validate the F3 indexes against frozen records and prior decisions, without external access."""
from pathlib import Path
import json
import re
from collections import Counter

P = Path(__file__).resolve().parent


def read(name):
    return json.loads((P / (name + ".json")).read_bytes())


def main():
    index = read("paper-relations")
    works, links = index["works"], index["relations"]
    threads = read("research-threads")["threads"]
    sample = read("snapshot")["papers"]
    assert len(sample) == len(works) == 76
    assert set(works) == {r["catalog_id"] for r in sample}
    for r in sample:
        w = works[r["catalog_id"]]
        assert (w["month"], w["level"]) == (r["month"], r["decision"])
    claims = {}
    original = {}
    for n in range(1, 5):
        tag = f"c{n}"
        for c in read(tag+"-claims")["claims"]:
            k = c["catalog_id"]
            assert works[k]["source"] == tag+"-claims.json"
            assert works[k]["claim"] == c["claim_id"] and works[k]["title"] == c["title"]
            claims[c["claim_id"]] = k
        for r in read(tag+"-relations")["relations"]:
            key = r["relation_id"]
            assert key not in original
            original[key] = r
            assert links[key]["source"] == tag+"-relations.json"
    assert len(claims) == 76 and len(original) == 259 and links.keys() == original.keys()
    for k,r in original.items():
        assert links[k]["pair"] == [claims[r[f]] for f in ("from_claim","to_claim")]
        assert links[k]["original_type"] == r["relation_type"]
        assert links[k]["review"] == r["review_state"]
    audit = {r["relation_id"]:r for r in read("d1-edge-audit")["edge_reviews"]}
    updates = {r["id"]:r for r in read("d3-evidence")["existing_edge_updates"]}
    assert len(audit) == 20 and len(updates) == 3
    assert set(audit) == {k for k,r in links.items() if "thread" in r}
    views = read("d3-results")["D3_source_update"]
    for k,r in audit.items():
        item = links[k]
        assert set(item["pair"]) == set(r["pair"]) and len(set(r["month"])) == 2
        assert item["thread"] == r["thread_id"] and item["citation"] == r["citation_state"]
        assert item["D1"] == r["verdict"]
        assert item["D3"] == (updates[k]["updated"] if k in updates else r["verdict"])
        assert ("problem" in item["views"]) == item["D3"].startswith("retained-")
    for view,v in views.items():
        assert threads.keys() == v["detail"].keys()
        for t,d in v["detail"].items():
            expected = set(d["edges"])
            assert expected == set(threads[t]["views"][view])
            assert expected == {k for k in audit if links[k]["thread"] == t and view in links[k]["views"]}
    for t,r in threads.items():
        pts = {p for k in r["views"]["problem"] for p in links[k]["pair"]}
        assert r["by_month"] == {m:sorted(p for p in pts if works[p]["month"] == m)
                                 for m in {works[p]["month"] for p in pts}}
        assert r["first_supported_month"] == min(r["by_month"], default=None)
        assert set(r["held"]) == {k for k in audit if links[k]["thread"] == t and not links[k]["views"]}
        assert r["state"] == ("observed-signal" if pts else "insufficient")
    endpoints = {p for k in audit if "problem" in links[k]["views"] for p in links[k]["pair"]}
    assert len(endpoints) == 24
    report = P.parents[1] / "reports/2026-Q1-trends.md"
    body = report.read_text(encoding="utf-8")
    for path in re.findall(r'\]\(([^)]+)\)',body):
        assert path.startswith("https://") or (report.parent / path).is_file(), path
    for k,v in threads.items():
        assert k[-2:]+" "+v["title"] in body
    print("F3 OK: 76 works, 259 relations, 24 retained endpoints, 11 threads, 5 views",
          Counter(r["original_type"] for r in links.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
