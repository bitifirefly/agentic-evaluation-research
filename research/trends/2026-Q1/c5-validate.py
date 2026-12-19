"""Reproduce C5 audit arithmetic and packet selection against immutable C1-C4 records.
This script validates structure and reproducibility, not scholarly validity.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json

P = Path(__file__).resolve().parent
read = lambda name: json.loads((P / name).read_text(encoding="utf-8"))
s = read("snapshot.json")
cs = [read(f"c{i}-claims.json") for i in range(1, 5)]
rs = [read(f"c{i}-relations.json") for i in range(1, 5)]
a, n, b = (read(k) for k in ("c5-audit.json", "c5-candidate-families.json", "c5-review-packet.json"))
claims = [x for d in cs for x in d["claims"]]
evidence = [x for d in cs for x in d["evidence"]]
rel = [x for d in rs for x in d["relations"]]
ps = [x for d in rs for x in d["pairs"]]
C = {x["catalog_id"]:x for x in claims}
E = {x["evidence_id"]:x for x in evidence}
R = {x["relation_id"]:x for x in rel}
key = lambda x: tuple(sorted(x["pair"]))
pairs = {key(x):x for x in ps}
assert len(C) == len(claims) == len(E) == len(evidence) == 76
assert {(x["catalog_id"],x["month"],x["level"]) for x in claims} == {(x["catalog_id"],x["month"],x["decision"]) for x in s["papers"]}
assert set(pairs) == set(combinations(sorted(C),2)) and len(ps)==len(pairs)==2850
assert len(rel)==len(R)==259
for p in ps:
    u,v = (C[i] for i in p["pair"])
    assert p["cross_month"] == (u["month"] != v["month"])
    assert p["typed_match"] == (u["object"]==v["object"] and bool(set(u["quality_attribute"]) & set(v["quality_attribute"])))
    x,y=set(u["topics"]),set(v["topics"])
    assert abs(len(x&y)/len(x|y)-p["topic_jaccard"])<1e-9
    if p["relation_id"]:
        r=R[p["relation_id"]]
        assert set(p["pair"]) == {r["from_claim"][2:],r["to_claim"][2:]}
        for k in ("support_evidence_ids","boundary_evidence_ids","counterevidence_ids"):
            assert set(r.get(k,[]))<=set(E)
assert {x["relation_id"] for x in ps if x["relation_id"]}==set(R)
c=a["counts"]
cross=[p for p in ps if p["cross_month"]]
assert len(cross)==c["cross_pairs"]==1853
assert sum(bool(p["relation_id"]) for p in cross)==c["cross_reviewed"]==183
assert sum(not p["relation_id"] for p in cross)==c["cross_unreviewed"]==1670
assert sum(p["typed_match"] for p in ps)==c["strict_pairs"]==49
assert sum(p["typed_match"] and not p["relation_id"] for p in ps)==c["strict_unreviewed"]==0
assert sum(p["topic_jaccard"]==1 for p in ps)==c["exact_topic_pairs"]==42
assert sum(p["topic_jaccard"]==1 and not p["relation_id"] for p in ps)==c["exact_topic_unreviewed"]==1
def invert(d):
    z={v:k for k,vs in d.items() for v in vs}
    assert len(z)==sum(map(len,d.values()))
    return z
om,qm=invert(n["objects"]),invert(n["qualities"])
assert set(om)=={x["object"] for x in claims} and set(qm)=={v for x in claims for v in x["quality_attribute"]}
N={x["catalog_id"]:x for x in n["records"]}
assert set(N)==set(C)
for i,x in C.items():
    assert N[i]["object_original"]==x["object"] and N[i]["object_family"]==om[x["object"]]
    assert N[i]["quality_original"]==x["quality_attribute"]
    assert set(N[i]["quality_families"])=={qm[v] for v in x["quality_attribute"]}
def family(p):
    u,v=(N[i] for i in p["pair"])
    return bool(set(u["quality_families"]) & set(v["quality_families"]))
assert sum(not p["relation_id"] and family(p) for p in cross)==115==n["unreviewed_cross_month_pairs_with_any_shared_quality_family"]
threads={x["thread_id"]:x for d in rs for x in d["threads"]}
updates=[u for d in rs for u in d.get("thread_updates",[])]
src={x["evidence_id"]:x for x in a["source_rechecks"]}
assert len(src)==len(a["source_rechecks"])==26
assert set(src)<=set(E)
assert set(threads)=={x["thread_id"] for x in a["thread_assessments"]}
assert set(src)=={i for x in a["thread_assessments"] for i in x["member_evidence_ids"]}
for t in a["thread_assessments"]:
    thread=threads[t["thread_id"]]
    u=[x for x in updates if x["thread_id"]==t["thread_id"]]
    expected=set(i for ids in thread["evidence_by_month"].values() for i in ids)|{i for x in u for i in x["new_evidence_ids"]}
    assert expected==set(t["member_evidence_ids"])
    es=set(thread["relation_ids"])|{i for x in u for i in x["new_relation_ids"]}
    direct={i for i in es if R[i]["relation_type"]=="same-problem" and C[R[i]["from_claim"][2:]]["month"]!=C[R[i]["to_claim"][2:]]["month"]}
    assert direct==set(t["existing_direct_cross_edges"])
    strict={i for i in direct if all(src["E-"+R[i][j][2:]]["strict_problem_eligible"] for j in ("from_claim","to_claim"))}
    assert strict==set(t["strict_problem_edges"])
    assert {i for i in strict if all(C[R[i][j][2:]]["level"]=="L1" for j in ("from_claim","to_claim"))}==set(t["strict_L1_edges"])
assert sum(bool(x["strict_problem_edges"]) for x in a["thread_assessments"])==c["strict_problem_threads"]==10
assert sum(bool(x["strict_L1_edges"]) for x in a["thread_assessments"])==c["strict_problem_L1_threads"]==6
assert sum(len(x["strict_problem_edges"]) for x in a["thread_assessments"])==c["strict_problem_cross_edges"]==19
g=a["gap_screen"]["records"]
assert len(g)==len({key(x) for x in g})==22
for x in g:
    p=pairs[key(x)]
    assert p["relation_id"] is None and x["new_relation_id"] is None
assert dict(Counter(x["outcome"] for x in g))==c["screening_outcomes"]
def hash32(s):
    h=2166136261
    for x in s.encode("ascii"):
        h=((h^x)*16777619)&0xffffffff
    return h
def order(pool,seed,tag=None):
    prefix=seed+"|" +(tag+"|" if tag else "")
    return sorted(pool,key=lambda p:(hash32(prefix+"|".join(key(p))),key(p)))
target={key(x) for x in g if x["selection"]=="purpose-selected"}
for s in a["gap_screen"]["strata"]:
    m1,m2,group=s["stratum"].split("|")
    pool=[p for p in cross if not p["relation_id"] and key(p) not in target and sorted(C[i]["month"] for i in p["pair"])==[m1,m2] and (p["topic_jaccard"]==0)==(group=="zero")]
    assert len(pool)==s["pool_size"]
    sample=order(pool,a["gap_screen"]["seed"])[:2]
    assert {key(p) for p in sample}=={key(x) for x in g if x.get("stratum")==s["stratum"]}
seed=a["review_design"]["seed"]
selected=[]
for z in a["review_design"]["strata"]:
    tag=z["stratum"]
    if tag.startswith("unreviewed"):
        pool=[p for p in cross if not p["relation_id"] and family(p)==(tag=="unreviewed-family")]
    else:
        pool=[p for p in cross if p["relation_id"] and R[p["relation_id"]]["relation_type"]==tag]
    assert len(pool)==z["pool"]
    selected.extend(order(pool,seed,tag)[:z["selected"]])
expected=order(selected,seed,"shuffle")
assert len(expected)==len(b["pairs"])==60 and len({key(x) for x in expected})==60
for p,x in zip(expected,b["pairs"]):
    assert key(p)==tuple(sorted(i["catalog_id"] for i in x["papers"])) and x["review"] is None
    assert set(x)=={"review_id","papers","review"} # No prior label or score in packet
    for v in x["papers"]:
        assert set(v)=={"catalog_id","title","source_url"}
print("C5 structure and deterministic selection validated: 76 papers, 2850 pairs, 11 threads, 22 gap screens, 60 review items")
