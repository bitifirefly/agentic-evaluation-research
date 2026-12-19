"""D1 overlay structural validation; not an independent scholarly review."""
from collections import Counter
from pathlib import Path
import json
import unicodedata

P = Path(__file__).resolve().parent
def read(name):
    return json.loads((P / name).read_text(encoding="utf-8"))

a = read("d1-edge-audit.json")
c5 = read("c5-audit.json")
ss = read("snapshot.json")
C = {x["catalog_id"]: x for i in range(1,5) for x in read(f"c{i}-claims.json")["claims"]}
R = {x["relation_id"]: x for i in range(1,5) for x in read(f"c{i}-relations.json")["relations"]}
T = {x["thread_id"]: x for x in c5["thread_assessments"]}
reviews = a["edge_reviews"]
M = {x["catalog_id"]: x for x in a["member_source_records"]}
D = {x["relation_id"]: x for x in reviews}
assert len(ss["papers"]) == len(C) == 76 and len(R) == 259
assert a["frozen_sample"] == {"total":76, "by_month":[19,22,35], "L1":50, "L2":26}
assert len(D) == len(reviews) == 20
assert set(D) == {x for t in T.values() for x in t["existing_direct_cross_edges"]}
assert len(M) == len(a["member_source_records"]) == 29
assert set(M) == {i[2:] for t in T.values() for i in t["member_evidence_ids"]} | {i for q in a["cross_layer_followups"] for i in q["pair"]}
def norm(n):
    return " ".join(unicodedata.normalize("NFKC", n).lower().split())
for i,m in M.items():
    assert m["month"] == C[i]["month"] and m["level"] == C[i]["level"]
    assert m["source_name_count"] == len(m["authors"])
    if m["expected_count"] is not None:
        assert m["complete"] == (len(m["authors"]) == m["expected_count"])
    assert m["author_identity_verified"] is False
    assert m["url"].startswith("https://")
for e in reviews:
    r = R[e["relation_id"]]
    ids = [r["from_claim"][2:],r["to_claim"][2:]]
    assert e["pair"]==ids and r["relation_type"]==e["prior_relation_type"]=="same-problem"
    assert e["relation_id"] in T[e["thread_id"]]["existing_direct_cross_edges"]
    assert e["month"]==[C[i]["month"] for i in ids] and len(set(e["month"]))==2
    assert e["level"]==[C[i]["level"] for i in ids]
    assert [s["catalog_id"] for s in e["source_checks"]]==ids
    for s in e["source_checks"]:
        assert s["locator"] and s["metadata_url"]==M[s["catalog_id"]]["url"]
        assert s["source_url"] in (s["metadata_url"],s["metadata_url"].replace("/abs/","/html/"))
    u,v=(M[i] for i in ids)
    assert e["name_comparison"]["both_complete"]==(u["complete"] and v["complete"])
    assert set(e["name_comparison"]["exact_display_name_overlap"])==set(map(norm,u["authors"]))&set(map(norm,v["authors"]))
    assert all(e[k] for k in ("finding","competing_explanation_or_falsifier","data_method_dependency","citation_state"))
    assert e["independent_team_count"] is e["independent_evidence_count"] is None
    assert not e["experimental_replication"] and not e["formal_trend_validated"]
assert set(a["definitions"])==set(x["verdict"] for x in reviews)
counts = a["counts"]
assert dict(Counter(x["verdict"] for x in reviews))==counts["verdicts"]
assert counts["verdicts"]=={"retained-empirical":13,"retained-design-only":2,"retained-abstract":3,"held-specific-history":1,"held-version":1}
assert counts["edges"]==len(reviews)
assert counts["complete_name_comparisons"]==sum(e["name_comparison"]["both_complete"] for e in reviews)==18
assert counts["exact_name_overlap_complete_pairs"]==sum(bool(e["name_comparison"]["exact_display_name_overlap"]) and e["name_comparison"]["both_complete"] for e in reviews)==0
assert counts["source_records"]==len(M) and counts["complete_author_lists"]==sum(m["complete"] for m in M.values())==28
ts=a["thread_readiness"]
assert len(ts)==len(T)==11 and {t["thread_id"] for t in ts}==set(T)
for t in ts:
    ret=[e for e in reviews if e["thread_id"]==t["thread_id"] and e["verdict"].startswith("retained-")]
    for subset, ek, mk in [(ret,"retained_edges","retained_months"),([e for e in ret if all(v=="L1" for v in e["level"])],"retained_L1_edges","retained_L1_months"),([e for e in ret if e["verdict"]=="retained-empirical"],"retained_targeted_empirical_edges","retained_targeted_empirical_months")]:
        assert set(t[ek])=={e["relation_id"] for e in subset}
        assert t[mk]==sorted({m for e in subset for m in e["month"]})
    assert t["independent_evidence_count"] is None and t["trend_state"]=="not-validated"
assert counts["retained_threads"]==sum(bool(t["retained_edges"]) for t in ts)==10
assert counts["L1_retained_threads"]==sum(bool(t["retained_L1_edges"]) for t in ts)==6
assert counts["targeted_empirical_threads"]==sum(bool(t["retained_targeted_empirical_edges"]) for t in ts)==9
assert counts["all_months_problem_threads"]==[t["thread_id"] for t in ts if len(t["retained_months"])==3]==["RT-C2-04"]
assert counts["all_months_empirical_threads"]==[t["thread_id"] for t in ts if len(t["retained_targeted_empirical_months"])==3]==[]
assert counts["independent_reviews_completed"]==counts["additional_canonical_relations"]==0
old_pairs={frozenset([r["from_claim"][2:],r["to_claim"][2:]]) for r in R.values()}
for q in a["cross_layer_followups"]:
    assert set(q["pair"])<=set(C) and C[q["pair"][0]]["month"]!=C[q["pair"][1]]["month"]
    assert frozenset(q["pair"]) not in old_pairs and q["prior_relation_ids"]==[]
    assert q["canonical_relation_added"] is False and q["independent_count"] is None
assert len(a["cross_layer_followups"])==3
print("D1: 76 frozen, 259 prior relations, 20 reviewed edges, 18 retained / 2 held, 10 problem / 6 L1 / 9 targeted empirical threads; no formal trends.")
