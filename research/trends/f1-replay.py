"""Read-only F1 replay. Run from a checkout of the recorded base plus the three F1 files."""
from collections import Counter, defaultdict
from hashlib import sha1, sha256
from itertools import combinations, product
from pathlib import Path
import argparse
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
Q = HERE / "2026-Q1"
BASE = "2e36de6c45ffecebd22ac3ce94771ee7178de704"
APRIL = "2fd4def130f91decc9ba9c64b1b3110d81503edf"
LEVELS = {"L1", "L2"}


def read(name):
    return json.loads((Q / (name + ".json")).read_bytes())


def blob(data):
    return sha1(b"blob %d\0" % len(data) + data).hexdigest()


def digest(items):
    return sha256(json.dumps(sorted(items), ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def keys(r):
    # Compare all known keys. Contradictory strong IDs require review.
    values = dict(catalog_id=r.get("catalog_id"),
                  doi=re.sub(r"^(?:https?://(?:dx\.)?doi.org/|doi:\s*)", "",
                             (r.get("doi") or "").strip().lower()),
                  arxiv=re.sub(r"v\d+$", "", (r.get("arxiv") or "").strip().lower()))
    return {(k,v) for k,v in values.items() if v}


def match(r, known):
    index = keys(r)
    if not index:
        return "unresolved", None
    hits = [k for k,x in known.items() if keys(x) & index]
    if not hits:
        return "unseen", None
    if len(hits) != 1:
        return "conflict", None
    other = dict(keys(known[hits[0]]))
    if any(k in other and v != other[k] for k,v in index):
        return "conflict", None
    return "known", hits[0]


def pair(a,b):
    return tuple(sorted((a,b)))


def delta(old, new):
    assert not old & new
    return {pair(a,b) for a,b in product(old,new)} | set(combinations(sorted(new),2))


def advance(known, batch, catalog, approved):
    # Only exact pre-approved inputs enter this replay. No promotion by state string.
    work = dict(known)
    added = set()
    if approved:
        for r in batch["records"]:
            if r["decision"] not in LEVELS:
                continue
            k = r["catalog_id"]
            assert k and k in catalog and (r["first_public_date"] or "")[:7] == batch["month"]
            assert (r["arxiv"] or None) == (catalog[k].get("arxiv") or None)
            status, prior = match(r,work)
            if status == "known":
                assert prior == k and work[k] == r, "Changed record needs version review"
                continue
            assert status == "unseen"
            work[k] = r
            added.add(k)
    return work, added, delta(set(known),added)


def inspect_april(batch, known):
    groups = defaultdict(list)
    repeated = {}
    for r in batch["records"]:
        k = r["catalog_id"] or "arxiv:" + r["arxiv"]
        status, prior = match(r,known)
        month = (r["first_public_date"] or "")[:7]
        if status in {"conflict","unresolved"}:
            bucket = "identity_review"
        elif status == "known":
            bucket = "previously_included"
            old = known[prior]
            assert old["first_public_date"][:7] == month
            repeated[k] = dict(first=month, old_publication=old["publication_date"],
                               incoming_publication=r["publication_date"],
                               incoming_event_types=[e["type"] for e in r["events"]],
                               reconcile=old["publication_date"] != r["publication_date"])
        elif len(month) < 7:
            bucket = "unassigned"
        elif month == batch["month"]:
            assert r["decision"] == "pending"
            bucket = "pending_this_month"
        elif any(e["type"] == "late-discovery-queue" for e in r["events"]):
            bucket = "late_queue"
        else:
            bucket = "other_month"
        groups[bucket].append(k)
    assert {k:len(v) for k,v in groups.items()} == dict(
        pending_this_month=8, previously_included=4, unassigned=1, late_queue=2, other_month=3)
    assert [k for k,v in repeated.items() if v["reconcile"]] == ["agenttrace-causal-graph"]
    return dict(state=batch["state"], groups={k:sorted(v) for k,v in groups.items()},
                historical_comparison=repeated, accepted_delta=0, N_m=None)


def views(edges, members):
    result = {}
    for name in ("problem","L1","empirical","empirical_L1","empirical_without_SAgE"):
        detail = defaultdict(list)
        for rid,e in edges.items():
            if not set(e["pair"]) <= members or not e["verdict"].startswith("retained-"):
                continue
            if "L1" in name and set(e["level"]) != {"L1"}:
                continue
            if "empirical" in name and e["verdict"] != "retained-empirical":
                continue
            if "without_SAgE" in name and "reliability" in e["pair"]:
                continue
            detail[e["thread_id"]].append(rid)
        adjacent = []
        for thread,ids in detail.items():
            spans = {tuple(sorted(edges[r]["month"])) for r in ids}
            if {("2026-01","2026-02"),("2026-02","2026-03")} <= spans:
                adjacent.append(thread)
        result[name] = dict(edges=sum(map(len,detail.values())), threads=len(detail),
                            both_adjacent=sorted(adjacent), ids={k:sorted(v) for k,v in detail.items()})
    return result


def counts(view):
    return {k:v for k,v in view.items() if k != "ids"}


def routing(cross, claims, retained, candidates):
    routes = {k:set() for k in ("shared_topic","same_topics","object_quality","same_topics_or_object_quality")}
    for p in cross:
        a,b = (claims[k] for k in p)
        x,y = set(a["topics"]),set(b["topics"])
        if x & y:
            routes["shared_topic"].add(p)
        if x and x == y:
            routes["same_topics"].add(p)
        if a["object"] == b["object"] and set(a["quality_attribute"]) & set(b["quality_attribute"]):
            routes["object_quality"].add(p)
    routes["same_topics_or_object_quality"] = routes["same_topics"] | routes["object_quality"]
    families = read("c5-candidate-families")["qualities"]
    groups = {k:{g for g,attrs in families.items() if set(attrs) & set(c["quality_attribute"])}
              for k,c in claims.items()}
    broad = {p for p in cross if groups[p[0]] & groups[p[1]]}
    routes["quality_family"] = broad
    routes["family_or_strict_or_same_topics"] = routes["same_topics_or_object_quality"] | broad
    def ids(items, selected):
        return sorted(k for k,p in items.items() if p in selected)
    secondary = {pair(*r["pair"]) for r in read("d3-evidence")["secondary_endpoint_probes"]} & cross
    return dict(cross=len(cross), retained=ids(retained,cross), probes=ids(candidates,cross),
                secondary_outside_union=sorted([list(p) for p in secondary-routes["family_or_strict_or_same_topics"]]),
                routes={name:dict(pairs=len(s), missed_retained=ids(retained,cross-s),
                                  missed_probes=ids(candidates,cross-s)) for name,s in routes.items()})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit",action="store_true",help="Print deterministic JSON instead of comparing")
    args = parser.parse_args()
    snapshot = read("snapshot")
    pins = snapshot["source_blobs"]
    catalog_path = "docs/data/catalog.json"
    catalog_raw = (ROOT/catalog_path).read_bytes()
    assert blob(catalog_raw) == pins[catalog_path], "Use recorded input checkout"
    catalog = {r["id"]:r for r in json.loads(catalog_raw)["papers"]}
    claims, inventory, reviews = {}, {}, {}
    for i in range(1,5):
        for c in read(f"c{i}-claims")["claims"]:
            assert c["catalog_id"] not in claims
            claims[c["catalog_id"]] = c
        for row in read(f"c{i}-relations")["pairs"]:
            p = pair(*row["pair"])
            assert p not in inventory
            inventory[p] = row["typed_match"]
            if row["relation_id"]:
                reviews[row["relation_id"]] = p
    assert len(reviews) == 259
    edges = {r["relation_id"]:r.copy() for r in read("d1-edge-audit")["edge_reviews"]}
    d3 = read("d3-evidence")
    for rid,e in edges.items():
        assert reviews[rid] == pair(*e["pair"])
        assert e["month"] == [claims[k]["month"] for k in e["pair"]]
        assert e["level"] == [claims[k]["level"] for k in e["pair"]]
    before = views(edges,set(claims))
    for change in d3["existing_edge_updates"]:
        e = edges[change["id"]]
        assert e["verdict"] == change["prior"] and set(e["pair"]) == set(change["source_ids"])
        e["verdict"] = change["updated"]
    retained = {k:reviews[k] for k,e in edges.items() if e["verdict"].startswith("retained-")}
    probes = {r["screen_id"]:pair(*r["source_ids"]) for r in d3["narrow_candidates"]}
    known, pairs, runs, inputs = {}, set(), {}, {}
    march_cross = None
    for i in range(1,5):
        month = f"2026-0{i}"
        path = f"research/monthly/{month}/screening.json"
        raw = (ROOT/path).read_bytes()
        inputs[month] = blob(raw)
        assert inputs[month] == (pins[path] if i < 4 else APRIL), "Use recorded input checkout"
        batch = json.loads(raw)
        assert batch["month"] == month
        approved = path in pins and pins[path] == inputs[month]
        old = set(known)
        if not approved:
            april = inspect_april(batch,known)
        known, added, more = advance(known,batch,catalog,approved)
        assert pairs.isdisjoint(more)
        pairs.update(more)
        assert pairs == set(combinations(sorted(known),2))
        again, extra, extra_pairs = advance(known,batch,catalog,approved)
        assert again == known and not extra and not extra_pairs
        if approved:
            cross = {pair(a,b) for a,b in product(old,added)}
            runs[month] = dict(added=len(added), levels=dict(Counter(known[k]["decision"] for k in added)),
                               cumulative=len(known), added_pairs=len(more), old_pairs_reused=len(pairs)-len(more),
                               within=len(more-cross), cross=len(cross), added_pair_sha256=digest(more),
                               problem_view=views(edges,set(known))["problem"], repeat_delta=[0,0])
            if i == 3:
                march_cross = cross
                march = routing(cross,claims,retained,probes)
    expected = {r["catalog_id"]:r for r in snapshot["papers"]}
    assert len(expected) == len(snapshot["papers"]) == 76 and expected.keys() == known.keys() == claims.keys()
    for k,row in expected.items():
        assert row == {f:(known[k]["first_public_date"][:7] if f=="month" else known[k][f]) for f in row}
        assert claims[k]["month"] == row["month"] and claims[k]["level"] == row["decision"]
        assert set(claims[k]["topics"]) == set(known[k]["topics"])
    assert len(set(reviews.values())) == 259 and len(retained)==19 and len(probes)==5
    assert len(pairs) == 2850 and pairs == inventory.keys()
    for p,flag in inventory.items():
        a,b = (claims[k] for k in p)
        assert flag == bool(a["object"] == b["object"] and set(a["quality_attribute"]) & set(b["quality_attribute"]))
    final = views(edges,set(known))
    for key,item in read("d3-results")["D3_source_update"].items():
        assert counts(final[key]) == {k:v for k,v in item.items() if k!="detail"}
        assert final[key]["ids"] == {k:sorted(v["edges"]) for k,v in item["detail"].items() if v["edges"]}
    all_cross = {p for p in pairs if claims[p[0]]["month"] != claims[p[1]]["month"]}
    assert len(all_cross) == 1853

    # Four sentinels outside the proposed queue and prior screens; keep them distinct from negatives.
    seen = (set(reviews.values()) | {pair(*r["pair"]) for r in read("c5-audit")["gap_screen"]["records"]}
            | {pair(*r["pair"]) for r in read("d3-screen")["records"]}
            | {pair(*r["pair"]) for r in d3["secondary_endpoint_probes"]})
    families = {r["catalog_id"]:set(r["quality_families"]) for r in read("c5-candidate-families")["records"]}
    rules = read("c5-candidate-families")["qualities"]
    for k,c in claims.items():
        assert families[k] == {g for g,attrs in rules.items()
                               if set(attrs) & set(c["quality_attribute"])}
    assert {p for p in all_cross - set(reviews.values()) if families[p[0]] & families[p[1]]} == {
        pair(*r["pair"]) for r in read("d3-screen")["records"]}
    pools = defaultdict(list)
    for p in march_cross - seen:
        a,b = (claims[k] for k in p)
        x,y = set(a["topics"]), set(b["topics"])
        if inventory[p] or x == y or families[p[0]] & families[p[1]]:
            continue
        key = min(a["month"],b["month"]) + ("-shared" if x & y else "-zero")
        pools[key].append(p)
    def order(p):
        return sha256(("T01-F1|"+"|".join(p)).encode()).hexdigest(),p
    assert len(pools) == 4
    checks = {k:dict(pool=len(v), pair=list(min(v,key=order))) for k,v in pools.items()}

    march_extra = [r for r in read("d3-screen")["records"] if pair(*r["pair"]) in march_cross]
    march["D3_prior_screen"] = dict(Counter(r["decision"] for r in march_extra))
    # Conservative invalidation by paper; these lists are review requests, not amended findings.
    leads = read("e1-crosswalk")["leads"]
    def affected(k):
        canonical = sorted(r for r,p in reviews.items() if k in p and r in edges)
        contexts = sorted({edges[r]["thread_id"] for r in canonical})
        narrow = sorted(r for r,p in probes.items() if k in p)
        monthly = [m for m in read("e1-crosswalk")["monthly"] if k in m["linked"]]
        return dict(monthly_links=[m["id"] for m in monthly],
                    questions_from_monthly=sorted({q for m in monthly for q in m["questions"]}),
                    review_records=sorted(r for r,p in reviews.items() if k in p),
                    D1_edges=canonical, threads=contexts, D3_candidates=narrow,
                    lead_questions=sorted(v["primary"] for v in leads.values() if k in v["anchors"]
                        or set(v["context_threads"]) & set(contexts) or set(v["d3_candidates"]) & set(narrow)))
    sage = affected("reliability")
    assert sage["D1_edges"] == sorted(e["id"] for e in d3["existing_edge_updates"])
    touched = set(sage["threads"])
    # Replace just the affected groups of edges and compare with a full reduction.
    partial = views({r:e for r,e in edges.items() if e["thread_id"] in touched},set(known))
    for key,view in final.items():
        local = {k:v for k,v in before[key]["ids"].items() if k not in touched}
        local.update(partial[key]["ids"])
        assert local == view["ids"]
        adjacent = (set(before[key]["both_adjacent"]) - touched) | set(partial[key]["both_adjacent"])
        assert sorted(adjacent) == view["both_adjacent"]
    assert match({"arxiv":"2602.16666v3"},known) == ("known","reliability")
    assert match({"arxiv":"2602.16708v4"},known) == ("known","pcas")
    assert match({"doi":"https://doi.org/10.1109/icaibd69640.2026.11637248"},known) == ("known","when-agents-fail-to-act")
    assert match({"arxiv":"2602.16708", "doi":known["agentfixer"]["doi"]},known)[0] == "conflict"
    assert match({"catalog_id":"pcas","arxiv":"2602.16666"},known)[0] == "conflict"
    assert match({"title":"AgentTrace"},known)[0] == "unresolved"
    assert match({"arxiv":"2602.10133"},known)[1] != match({"arxiv":"2603.14688"},known)[1]
    assert len(delta(set(known),{"synthetic-new"})) == 76
    # Synthetic controls do not edit the pinned records.
    original = known["pcas"]
    changed = dict(original, decision="L2")
    try:
        advance(known,dict(month="2026-02",records=[changed]),catalog,True)
    except AssertionError as exc:
        assert str(exc) == "Changed record needs version review"
    else:
        raise AssertionError("A modified record was silently accepted")
    assert known["pcas"] == original and known["pcas"]["decision"] == "L1"
    fake = dict(batch, records=[dict(batch["records"][0],decision="L1")])
    assert advance(known,fake,catalog,False) == (known,set(),set())
    for k in ("reliability","pcas","agenttrace-causal-graph"):
        assert advance(known,{"records":[known[k]],"month":expected[k]["month"]},catalog,True)[1:] == (set(),set())
    output = dict(schema="T01-F1-replay-1", base_commit=BASE, screening_blobs=inputs,
                  snapshot_source=snapshot["source_commit"], mode="retrospective, limited coverage",
                  replay=runs, april_preview=april, all_pairs_sha256=digest(pairs),
                  march_routes=march, outside_queue_checks=checks, quarter_routes=routing(all_cross,claims,retained,probes),
                  D1_to_D3_review=dict(affected=sage, prior_empirical=counts(before["empirical"]),
                                       partial_equals_full=True, final={k:counts(v) for k,v in final.items()}),
                  PCAS_conservative_review=affected("pcas"), formal_growth=None, formal_rolling=None,
                  independent_evidence_count=None, independent_team_count=None, original_experiments=False)
    if args.emit:
        print(json.dumps(output,indent=2,sort_keys=True,ensure_ascii=False))
    else:
        assert output == json.loads((HERE/"f1-results.json").read_bytes())
        print("F1 OK: pinned inputs, 76 identities, 2850 pairs, five D3 views, repeated batches,"
              " alias/conflict checks, 18 April records held outside Q1")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
