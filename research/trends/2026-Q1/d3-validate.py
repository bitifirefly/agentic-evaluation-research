"""Rebuild the D3 screening universe and sensitivity analysis. No external code.
Use --write to refresh d3-results.json. Run without flags to verify it.
"""
import argparse
from collections import Counter
from pathlib import Path
from statistics import variance
import json

P = Path(__file__).resolve().parent


def read(name):
    return json.loads((P / (name + ".json")).read_text(encoding="utf-8"))


def key(r):
    return tuple(sorted(r["pair"]))


def by_thread(edges, all_threads):
    output = {}
    for tid in sorted(all_threads):
        selected = [e for e in edges if e["thread_id"] == tid]
        months = {tuple(sorted(e["month"])) for e in selected}
        output[tid] = {
            "edges": sorted(e["relation_id"] for e in selected),
            "jan_feb": ("2026-01", "2026-02") in months,
            "feb_mar": ("2026-02", "2026-03") in months,
        }
    return {
        "edges": len(edges),
        "threads": sum(bool(v["edges"]) for v in output.values()),
        "both_adjacent": [k for k, v in output.items() if v["jan_feb"] and v["feb_mar"]],
        "detail": output,
    }


def views(edges, all_threads):
    retained = [e for e in edges if e["verdict"].startswith("retained-")]
    empirical = [e for e in retained if e["verdict"] == "retained-empirical"]
    return {name: by_thread(group, all_threads) for name, group in {
        "problem": retained,
        "L1": [e for e in retained if e["level"] == ["L1", "L1"]],
        "empirical": empirical,
        "empirical_L1": [e for e in empirical if e["level"] == ["L1", "L1"]],
        "empirical_without_SAgE": [e for e in empirical if "reliability" not in e["pair"]],
    }.items()}


def counterexamples():
    examples = []
    for wins in range(6):
        data = [1] * wins + [0] * (5 - wins)
        mean = wins / 5
        paper = 1 - variance(data) / (mean * (1 - mean) + 1e-8)
        examples.append({
            "wins_out_of_five": wins,
            "v1_table2_unclipped": round(paper, 7),
            "february_clipped": max(0, min(1, paper)),
            "june_quadratic": round((2 * mean - 1) ** 2, 7),
            "all_five_success_indicator": int(all(data)),
        })
    assert [x["february_clipped"] for x in examples] == [1, 0, 0, 0, 0, 1]
    assert [x["june_quadratic"] for x in examples] == [1, .36, .04, .04, .36, 1]
    return examples


def compute():
    claims = [read(f"c{i}-claims") for i in range(1, 5)]
    C = {c["catalog_id"]: c for f in claims for c in f["claims"]}
    E = {e["catalog_id"]: e for f in claims for e in f["evidence"]}
    assert len(C) == len(E) == 76
    N = {x["catalog_id"]: set(x["quality_families"])
         for x in read("c5-candidate-families")["records"]}
    base = [p for i in range(1, 5) for p in read(f"c{i}-relations")["pairs"]]
    cross = [p for p in base if p["cross_month"]]
    missing = {key(p) for p in cross if not p["relation_id"]}
    target = sorted((u, v) for u, v in missing if N[u] & N[v])
    assert len(cross) == 1853 and len(missing) == 1670 and len(target) == 115
    G = {key(x): x for x in read("c5-audit")["gap_screen"]["records"]}
    screen, audit = read("d3-screen"), read("d3-evidence")
    rows = screen["records"]
    assert [key(r) for r in rows] == target
    assert Counter(r["decision"] for r in rows) == screen["counts"]
    for i, r in enumerate(rows, 1):
        u, v = r["pair"]
        assert r["id"] == f"D3-{i:03d}" and r["reason"].strip()
        assert r["shared"] == sorted(N[u] & N[v])
        assert r["prior_C5"] == G.get(key(r), {}).get("outcome")
        assert r["months"] == [C[x]["month"] for x in (u, v)]
        assert r["evidence"] == [E[x]["evidence_id"] for x in (u, v)]
    sources = audit["sources"]
    for k, rec in sources.items():
        assert rec["month"] == C[k]["month"] and rec["level"] == C[k]["level"]
        assert rec["url"].startswith("https://arxiv.org/") and rec["locator"]
        assert rec["url"].split("/")[-1].removesuffix("v1") in E[k]["url"]
    candidates = {x["screen_id"]: x for x in audit["narrow_candidates"]}
    assert set(candidates) == {r["id"] for r in rows if r["decision"] == "narrow-candidate"}
    for r in rows:
        if r["id"] in candidates:
            q = candidates[r["id"]]
            assert q["source_ids"] == r["pair"] and set(q["source_ids"]) <= set(sources)
            assert q["disconfirm"] and q["limits"] and not q["canonical_addition"]
    for x in audit["boundary_controls"]:
        assert set(x["sources"]) <= set(sources)
        assert key(next(r for r in rows if r["id"] == x["screen_id"])) == tuple(sorted(x["sources"]))
    probes = {key(r) for r in audit["secondary_endpoint_probes"]}
    assert len(probes) == 4 and probes <= missing - set(target)
    assert all(set(p) <= set(sources) for p in probes)
    d1 = read("d1-edge-audit")
    old = d1["edge_reviews"]
    threads = {r["thread_id"] for r in d1["thread_readiness"]}
    change = {x["id"]: x for x in audit["existing_edge_updates"]}
    assert set(change) == {"R-C2-002", "R-C2-004", "R-C3-012"}
    current = []
    for e in old:
        update = change.get(e["relation_id"])
        if update:
            assert e["verdict"] == update["prior"] and update["source_ids"] == e["pair"]
            assert set(e["pair"]) <= set(sources) and not update["numeric_pooling"]
            e = dict(e, verdict=update["updated"])
        current.append(e)
    before, after = views(old, threads), views(current, threads)
    prior = read("d2-sensitivity")["views"]
    for k, n in zip(["problem", "L1", "empirical", "empirical_L1"],
                    ["d1-problem", "d1-L1", "d1-dual-primary-empirical", "d1-dual-primary-empirical-L1"]):
        assert before[k]["edges"] == prior[n]["edges"]
        assert before[k]["threads"] == prior[n]["threads_with_direct_edges"]
        assert before[k]["both_adjacent"] == prior[n]["threads_with_two_direct_adjacent_pairs"]
    assert after["empirical"]["both_adjacent"] == ["RT-C2-04"]
    assert after["empirical_L1"]["both_adjacent"] == []
    assert after["empirical_without_SAgE"]["both_adjacent"] == []
    assert audit["formal_trends"] == audit["independent_reviews"] == 0
    assert audit["independent_evidence_count"] is audit["independent_team_count"] is None
    return {
        "scope": "Direct D1 edges only for sensitivity. No D3 proposals added to existing threads.",
        "pairs": len(rows), "papers": len(set().union(*map(set, target))),
        "by_month_pair": dict(Counter("/".join(sorted(r["months"])) for r in rows)),
        "by_family": dict(Counter(x for r in rows for x in r["shared"])),
        "by_decision": screen["counts"], "also_C5_screened": len(set(target) & set(G)),
        "additional_probes": len(probes), "additional_probes_also_C5": len(probes & set(G)),
        "outside_D3_and_prior_C5_record_screen_among_1670": len(missing - set(G) - probes - set(target)),
        "D2": before, "D3_source_update": after,
        "synthetic_only": counterexamples(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    data = compute()
    if parser.parse_args().write:
        (P / "d3-results.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    assert data == read("d3-results")
    print({k: v for k, v in data.items() if not k.startswith("D")})
    for name, v in data["D3_source_update"].items():
        print(name, v["edges"], v["threads"], v["both_adjacent"])
