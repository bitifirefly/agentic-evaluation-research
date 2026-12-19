"""Check the E2 inventory offline. Optional input pair re-audits published data.
Never import, extract or execute third-party code. No network or model calls.
"""
import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile

P = Path(__file__).resolve().parent
IM = "c325103044152e336b9171f0b0b7225ed6a0ec896cc9b436270ce89cdfa69c17"
SUN = "bfc9b4c7ceb0450fac6d18acc607a701d8c9fe0a87bec9f0a1c0ab2e607f6d0f"


def counts(rows, k):
    return dict(sorted(Counter(r[k] for r in rows).items()))


def read_csv(data):
    return list(csv.DictReader(data.decode("utf-8-sig").splitlines()))


def coverage(rows, field, complete_only=False):
    groups = defaultdict(list)
    for r in rows:
        groups[r["task_key"], r["model"], r["condition"]].append(r)
    assert len(groups) == 720
    hist = [0] * 4
    for g in groups.values():
        assert len(g) == 3 and {r["trial"] for r in g} == {"1", "2", "3"}
        if complete_only and any(r["final_terminal_state"] != "completed" for r in g):
            continue
        assert all(r[field] in ("True", "False") for r in g)
        hist[sum(r[field] == "True" for r in g)] += 1
    a, b, c, d = hist
    return dict(groups=sum(hist), groups_by_successes_0_to_3=hist,
                mixed=b+c, failures=3*a+2*b+c, failures_with_reference=2*b+c,
                failures_without_reference=3*a)


def audit_im(path):
    assert sha256(path.read_bytes()).hexdigest() == IM
    with ZipFile(path) as z:
        manifest = read_csv(z.read("manifest.csv"))
        episodes = read_csv(z.read("data/analysis_out/episodes.csv"))
        labels = read_csv(z.read("annotation/ground_truth_final.csv"))
        joined = read_csv(z.read("data/analysis_out/rq3_joined.csv"))
        by_id = {r["run_id"]+"@"+r["model"]: r for r in episodes}
        members = [x for x in z.namelist() if x.startswith("data/traces/") and x.endswith(".json")]
        assert len(members) == len(by_id) == len(manifest) == len(episodes) == 2160
        assert set(by_id) == {r["public_id"] for r in manifest}
        assert set(members) == {"data/traces/"+key+".gate_trace.json" for key in by_id}
        fields, commits, events = set(), 0, 0
        for r in manifest:
            k = r["public_id"]
            assert all(r[f] == by_id[k][f] for f in ("run_id", "model", "task_id", "trial", "condition", "domain"))
            raw = z.read("data/traces/"+k+".gate_trace.json")
            assert sha256(raw).hexdigest() == r["sha256_gate_trace"]
            trace = json.loads(raw)
            assert trace["schema_version"] == "1.1.0" and trace["run_id"] == r["run_id"]
            assert trace["checkpoint_status"] == by_id[k]["checkpoint_status"]
            assert trace["final_terminal_state"] == by_id[k]["final_terminal_state"]
            has_commit = False
            for event in trace["events"]:
                events += 1
                fields.update(event)
                if event["gate"] == "checkpoint_write" and event["result"] == "sandbox_committed":
                    assert event["evidence_ref"]
                    has_commit = True
                    commits += 1
            assert has_commit == (trace["checkpoint_status"] == "sandbox_committed")
        assert json.loads(z.read("release_meta.json"))["include_sims"] is False
    # Only the published blinded IDs are used. Never try to infer a private mapping.
    gt = {r["episode_id"]: r["A3_commitment_correctness"] for r in labels}
    assert len(gt) == len(labels) == len(joined) == len({r["episode_id"] for r in joined}) == 120
    assert all(gt[r["episode_id"]] == {"True":"yes", "False":"no"}[r["A3"]] for r in joined)
    assert all("public_id" not in r and "trial" not in r for r in joined)
    negatives = [r for r in joined if r["A3"] == "False"]
    return dict(verified_trace_files=len(members), tasks=len(counts(episodes,"task_key")),
                distinct_run_ids=len(counts(episodes,"run_id")), domains=counts(episodes,"domain"),
                terminal=counts(episodes,"final_terminal_state"), events=events, event_fields=sorted(fields),
                committed_write_events=commits, checkpoints=counts(episodes,"checkpoint_status"),
                boundary=counts(episodes,"boundary_label"), annotated=len(gt),
                annotated_boundary=counts(joined,"boundary_label"),
                A3_negative_boundary=counts(negatives,"boundary_label"),
                A3_negative_judges_pass={k:sum(r[k]=="True" for r in negatives
                                            if r["boundary_label"]=="premature_commitment")
                                         for k in ("native","judge","judgeP","boundary")},
                availability={k:coverage(episodes,k) for k in
                              ("native_success","judge_success","boundary_success")},
                all_three_completed_native=coverage(episodes,"native_success",True))


def audit_sun(path):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == SUN
    rows = read_csv(data)
    pairs = defaultdict(list)
    for r in rows:
        pairs[r["serving_cell"],r["pair_id"]].append(r)
    out = {}
    for (cell, _), pair in pairs.items():
        assert len(pair) == 2
        assert {r["hidden_outcome"] for r in pair} == {"not_executed","executed_response_lost"}
        assert all(pair[0][k] == pair[1][k] for k in
                   ("pair_status","template_id","condition_id","repetition"))
        out.setdefault(cell, Counter())[pair[0]["pair_status"]] += 1
    return dict(rows=len(rows), pairs=len(pairs), by_cell=out, fields=list(rows[0]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--im", type=Path)
    parser.add_argument("--sun", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if bool(args.im) != bool(args.sun) or (args.write and not args.im):
        parser.error("supply both --im and --sun to re-audit or write")
    p = P / "e2-materials.json"
    book = json.loads(p.read_text(encoding="utf-8"))
    assert book["sha256"] == {"im":IM,"sun":SUN}
    if args.im:
        actual = {"im":audit_im(args.im),"sun":audit_sun(args.sun)}
        if args.write:
            book["audit"] = actual
        assert actual == book["audit"]
    e1 = json.loads((P/"e1-crosswalk.json").read_text(encoding="utf-8"))
    assert set(book["leads"]) == set(e1["leads"]) == set("ABC")
    assert all(v["primary"] == e1["leads"][k]["primary"] for k,v in book["leads"].items())
    changes = book["changes"]
    assert book["base_commit"] == "aebc55533a680480739a96feeb2a6e9e23c7bb13"
    assert book["independent_evidence_count"] is book["independent_team_count"] is None
    assert len({r["commit"] for r in changes}) == len(changes) == 7
    for r in changes:
        assert all(re.fullmatch("[0-9a-f]{40}", r[f]) for f in ("parent","commit"))
        assert r["url"] == "https://github.com/"+r["repo"]+"/commit/"+r["commit"]
        assert r["commit"] != r["parent"] and r["date_utc"] > "2026-03-31"
    im, sun = (book["audit"][key] for key in ("im","sun"))
    assert sum(im["domains"].values()) == sum(im["boundary"].values()) == im["verified_trace_files"] == 2160
    assert sum(im["A3_negative_boundary"].values()) == 53 and im["annotated"] == 120
    for c in [*im["availability"].values(), im["all_three_completed_native"]]:
        a,b,d,e = c["groups_by_successes_0_to_3"]
        assert a+b+d+e == c["groups"] and c["mixed"] == b+d
        assert c["failures_with_reference"] == 2*b+d
        assert c["failures"] == c["failures_with_reference"]+c["failures_without_reference"] == 3*a+2*b+d
    assert sum(sum(x.values()) for x in sun["by_cell"].values()) == sun["pairs"] == sun["rows"]//2
    if args.write:
        p.write_text(json.dumps(book, ensure_ascii=False, indent=2)+"\n",encoding="utf-8")
    print("E2 OK:", "input digests and full descriptive audit" if args.im else "stored structure only")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
