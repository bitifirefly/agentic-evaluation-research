"""D2 deterministic descriptive stress tests, not tests of truth or independence.
Run: python research/trends/2026-Q1/d2-sensitivity.py --write
Without --write, check tracked sensitivity and judgment links. No third-party dependency.
"""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
MONTHS = ["2026-01", "2026-02", "2026-03"]
def read(name):
    return json.loads((P/name).read_text(encoding="utf-8"))

def consecutive(edges):
    # A direct same-problem edge across each adjacent pair, not mere
    # presence of a vertex or transitive closure between Jan and Mar.
    s = {tuple(sorted(e["month"])) for e in edges}
    return [list(x) for x in zip(MONTHS, MONTHS[1:]) if x in s]

def profile(edges):
    return {
        "edge_ids": sorted(e["relation_id"] for e in edges),
        "endpoint_papers": sorted({p for e in edges for p in e["pair"]}),
        "support_months": sorted({m for e in edges for m in e["month"]}),
        "direct_adjacent_month_pairs": consecutive(edges),
    }

def compute():
    a,d,s = [read(n) for n in ("c5-audit.json","d1-edge-audit.json","snapshot.json")]
    E = d["edge_reviews"]
    T = {t["thread_id"]:t for t in a["thread_assessments"]}
    assert len(E)==20 and len(T)==11 and len(s["papers"])==76
    assert len({e["relation_id"] for e in E})==len(E)
    c5 = {x for t in T.values() for x in t["strict_problem_edges"]}
    # Deletion views do not imply excluded papers are invalid. They
    # test support fragility when a known dependency/citation is removed.
    shared_reuse = {"agentrx", "chief-failure-attribution"}
    framework_reuse = shared_reuse | {"mp-bench"}
    citation_edges = {"R-C2-003", "R-C3-003"}
    retained = lambda e:e["verdict"].startswith("retained-")
    empirical = lambda e:e["verdict"]=="retained-empirical"
    l1 = lambda e:e["level"]==["L1","L1"]
    variants={
        "original-unfiltered": lambda e:True,
        "c5-historical-problem":lambda e:e["relation_id"] in c5,
        "d1-problem":retained,
        "d1-L1":lambda e:retained(e) and l1(e),
        "d1-dual-primary-empirical":empirical,
        "d1-dual-primary-empirical-L1":lambda e:empirical(e) and l1(e),
        "d1-exclude-WhoWhen-reuse-papers":lambda e:retained(e) and not shared_reuse.intersection(e["pair"]),
        "d1-exclude-WhoWhen-and-related-framework-papers":lambda e:retained(e) and not framework_reuse.intersection(e["pair"]),
        "d1-exclude-two-explicit-citation-edges":lambda e:retained(e) and e["relation_id"] not in citation_edges,
        # Strict formal evidence independent of author reporting cannot
        # be counted on these records. Do not turn missing into a zero count.
    }
    out={}
    for name,accept in variants.items():
        details = {tid:profile([e for e in E if e["thread_id"]==tid and accept(e)]) for tid in T}
        out[name]={
            "threads_with_direct_edges":sum(bool(t["edge_ids"]) for t in details.values()),
            "edges":sum(len(t["edge_ids"]) for t in details.values()),
            "threads_with_adjacent_pair":[tid for tid,t in details.items() if t["direct_adjacent_month_pairs"]],
            "threads_with_all_three_months":[tid for tid,t in details.items() if t["support_months"]==MONTHS],
            "threads_with_two_direct_adjacent_pairs":[tid for tid,t in details.items() if len(t["direct_adjacent_month_pairs"])==2],
            "threads":details,
        }
    # Remove each paper in a thread separately. This is a support
    # robustness test, not jackknife inferential statistics.
    lop={}
    for view,accept in [("d1-problem",retained),("d1-dual-primary-empirical",empirical),("d1-dual-primary-empirical-L1",lambda e:empirical(e) and l1(e))]:
        result={}
        for tid in T:
            es=[e for e in E if e["thread_id"]==tid and accept(e)]
            base=profile(es)
            cases=[]
            for p in base["endpoint_papers"]:
                remain=profile([e for e in es if p not in e["pair"]])
                cases.append({"removed":p,**remain})
            result[tid]={
                "eligible":bool(es),
                "survives_every_single_paper_removal":(all(x["edge_ids"] for x in cases) if es else None),
                "preserves_all_three_months_after_every_removal":(all(x["support_months"]==MONTHS for x in cases) if base["support_months"]==MONTHS else None),
                "critical_papers":[x["removed"] for x in cases if not x["edge_ids"]],
                "cases":cases,
            }
        lop[view]={
            "robust_threads":[tid for tid,t in result.items() if t["survives_every_single_paper_removal"] is True],
            "three_month_robust_threads":[tid for tid,t in result.items() if t["preserves_all_three_months_after_every_removal"] is True],
            "threads":result,
        }
    coverage=[]
    for month in MONTHS:
        q=json.loads((ROOT/"research"/"monthly"/month/"screening.json").read_text(encoding="utf-8"))
        c=Counter(x["decision"] for x in q["records"])
        frozen=[x for x in s["papers"] if x["month"]==month]
        assert c["L1"]==sum(x["decision"]=="L1" for x in frozen)
        assert c["L2"]==sum(x["decision"]=="L2" for x in frozen)
        coverage.append({"month":month,"screening_records":len(q["records"]),"recorded_search_entries":len(q["searches"]),"L1":c["L1"],"L2":c["L2"],"L3":c["L3"],"pending":c["pending"],"excluded":c["excluded"],"complete_retrieval":None,"growth_comparable":False})
    return {
      "scope":"Frozen D1 direct-edge overlay. No new edges, no transitive edges, no statistical population inference.",
      "months":MONTHS,
      "views":out,
      "single_paper_deletion":lop,
      "hypothetical_dependencies":{"common_dataset_papers":sorted(shared_reuse),"common_dataset_or_framework_papers":sorted(framework_reuse),"direct_citation_edges":sorted(citation_edges),"note":"Whole-paper removal is deliberately pessimistic because individual trace overlaps not resolved; direct citation removal is a fragility control rather than an independence rule."},
      "coverage":coverage,
      "independently_verified_evidence_count":None,
      "independently_verified_team_count":None,
      "count_of_formally_validated_trends":0,
    }

def check(output):
    V=output["views"]
    assert [(V[n]["threads_with_direct_edges"],V[n]["edges"]) for n in ("original-unfiltered","c5-historical-problem","d1-problem","d1-L1","d1-dual-primary-empirical","d1-dual-primary-empirical-L1")]==[(11,20),(10,19),(10,18),(6,8),(9,13),(5,6)]
    assert output["single_paper_deletion"]["d1-problem"]["robust_threads"]==["RT-C1-01","RT-C2-04"]
    assert V["d1-problem"]["threads_with_two_direct_adjacent_pairs"]==["RT-C2-04"]
    assert not V["d1-dual-primary-empirical"]["threads_with_two_direct_adjacent_pairs"]
    assert not V["d1-exclude-WhoWhen-reuse-papers"]["threads"]["RT-C1-01"]["edge_ids"]
    a=read("d2-assessments.json")
    rules=read("d2-rules.json")
    all_types={"persistent","emerging","convergence","divergence","fusion","engineering","stalled"}
    assert set(rules["types"])==all_types
    assert rules["status"]=="draft-not-approved"
    sourceids={s["id"] for s in a["outside_context_sources"]}
    assert len(sourceids)==len(a["outside_context_sources"])
    edgeids={e["relation_id"] for e in read("d1-edge-audit.json")["edge_reviews"]}
    paperids={x["catalog_id"] for x in read("snapshot.json")["papers"]}
    rule_keys=set(rules["common_gate"])
    assert rule_keys=={"direct_problem","historical_source","reported_experiment","independent_evidence","coverage","counterexample_check","independent_review"}
    claims=a["thread_assessments"]
    assert {t["thread_id"] for t in claims}==set(V["d1-problem"]["threads"])
    assert len(claims)==11
    for t in claims:
        assert set(t["types"])==all_types
        assert set(t["support_edges"])==set(V["d1-problem"]["threads"][t["thread_id"]]["edge_ids"])
        assert set(t["outside_context_ids"])<=sourceids
        assert t["formal_trend"] is False
        assert all(v["state"] in rules["assessment_states"] and v["reason"] for v in t["types"].values())
        assert set(t["common_gate"])==rule_keys
        assert any(x!="pass" for x in t["common_gate"].values())
        assert set(t["common_gate"].values())<={"pass","unknown","blocked","partial"}
    for item in a["cross_layer_and_single_paper_controls"]:
        assert set(item["paper_ids"])<=paperids
        assert item["formal_trend"] is False
    assert a["independent_review"]["completed"]==0
    assert a["formal_trends_validated"]==0
    assert a["frozen_snapshot_unchanged"] is True
    assert set(a["context_only_prior_art"])<=sourceids
    # Unit cases test a logical gate only, not the correctness of
    # assigning semantic truth values to primary-source evidence.
    def gate(common, specific):
        values = list(common.values()) + list(specific.values())
        assert set(values) <= {"pass","unknown","fail"}
        if "fail" in values:
            return "specific-claim-refuted"
        if "unknown" in values:
            return "insufficient"
        return "eligible-for-owner-review"
    for test in a["rule_unit_cases"]:
        assert test["type"] in all_types and test["expected"] in rules["assessment_states"]
        assert set(test["common"])==rule_keys
        assert set(test["specific"])==set(rules["types"][test["type"]]["required"])
        assert gate(test["common"],test["specific"])==test["expected"]
        assert test["reason"]
    assert len(a["rule_unit_cases"])==23
    assert set(x["type"] for x in a["rule_unit_cases"])==all_types
    for af in a["affiliation_checks"]:
        assert af["paper_id"] in paperids and af["source"].startswith("https://")
        assert af["locator"] and af["identity_independence_confirmed"] is False
    assert len(a["affiliation_checks"])==10
    assert a["independence_analysis"]["independent_team_count"] is None
    assert a["independence_analysis"]["independent_evidence_count"] is None
    print("D2 structural checks passed; no independent semantic adjudication, no formal trends.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--show",action="store_true")
    args=parser.parse_args()
    result=compute()
    if args.write:
        (P/"d2-sensitivity.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if args.show:
        print(json.dumps({name:{k:v for k,v in data.items() if k!="threads"} for name,data in result["views"].items()},ensure_ascii=False,indent=2))
        print({k:v["robust_threads"] for k,v in result["single_paper_deletion"].items()})
    else:
        assert read("d2-sensitivity.json")==result
        check(result)
