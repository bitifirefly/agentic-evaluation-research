"""E3 structural checks and optional read-only audits. No network, extraction or third-party research code."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse
import csv
import json
import re

P = Path(__file__).resolve().parent
DIGESTS = [
    "004f69c93e84eb20039c64ed7827c6b099715d9e1091d1f95c82f5821550d88b",
    "491226f78714ca6d637408ad60cb8372851ddbd0102c0861052cf72831bb797f",
    "8078d3336755986b2d442622d8031c8735cab81ccdbda6ed767b4b29f4b54c64",
]


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def digest(rows):
    return sha256(json.dumps(rows, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def chaos(z):
    files = [k for k in z.namelist() if k.startswith("datasets/data/") and k.endswith(".json")]
    tasks = {}
    for k in files:
        rows = json.loads(z.read(k))
        tasks[Path(k).stem] = {str(r["task_id"]): r["query"] for r in rows}
        assert len(tasks[Path(k).stem]) == len(rows)
    overlap = {}
    for name in ("HumanEval", "MBPP"):
        a, b = tasks[name], tasks[name+"+"]
        ids = a.keys() & b.keys()
        overlap[name] = {"shared_id":len(ids), "equal_query_at_shared_id":sum(a[k] == b[k] for k in ids)}
    return {"rows_by_file":{k:len(v) for k,v in tasks.items()}, "overlap":overlap}


def nomos(first, last):
    def members(z):
        values = {n.split("/",1)[1]:z.read(n) for n in z.namelist() if not n.endswith("/")}
        assert len(values) == sum(not n.endswith("/") for n in z.namelist())
        return values
    a, b = members(first), members(last)
    changes = sorted(k for k in a.keys() & b.keys() if a[k] != b[k])
    table = "results/tau2_passk.csv"
    assert a[table].replace(b"independent rule set", b"reference rule set") == b[table]
    rows = list(csv.reader(b[table].decode().splitlines()))
    # Some free-text notes contain unescaped commas. Never infer a new numeric field from them.
    widths = [len(row) for row in rows]
    assert rows[0][2] == "k"
    logs, rules = {}, {}
    for dom in ("airline","retail"):
        lines = b[f"logs/tau2_{dom}_gate.jsonl"].splitlines()
        logs[dom] = len(lines)
        for line in lines:
            assert "rule_id" in json.loads(line)
        rules[dom] = {s:len(json.loads(b[f"rules/tau2/{dom}_rules.{s}.json"])["rules"])
                      for s in ("manual","auto","frontier")}
    return dict(old=len(a), new=len(b), additions=len(b.keys()-a.keys()), removals=len(a.keys()-b.keys()),
                changed=changes, identical=len(a.keys() & b.keys())-len(changes), log_lines=logs, rules=rules,
                renamed_notes=b[table].count(b"reference rule set"), csv_widths=widths,
                nonnumeric_k_rows=sum(not row[2].isdigit() for row in rows[1:]))


def skills(paths):
    def snapshot(path):
        d = load(path)
        assert d["truncated"] is False
        files = {e["path"]:e["sha"] for e in d["tree"]
                 if e["type"] == "blob" and e["path"].startswith("tasks/")}
        assert all(re.fullmatch("[a-f0-9]{40}", v) for v in files.values())
        return files, {p.split("/")[1] for p in files}
    (a, old), (b, new) = map(snapshot,paths)
    shared = old & new
    diff = {p for p in a.keys() | b.keys() if a.get(p) != b.get(p)}
    buckets = {}
    for task in sorted(shared):
        changes = [p.split("/",2)[2] for p in diff if p.split("/")[1] == task]
        if any(p.startswith("environment/skills/") for p in changes):
            buckets[task] = dict(docker="environment/Dockerfile" in changes, config="task.toml" in changes,
                                 tests=any(p.startswith("tests/") for p in changes), prompt="instruction.md" in changes)
    return dict(old=len(old),new=len(new),same_name=len(shared),tree_digests=[digest(a),digest(b)],
                skill_changes=buckets)


def eal(folder):
    import yaml  # PyYAML safe parser, needed only for the optional material audit
    records, fields, lifecycles = {}, Counter(), Counter()
    for p in folder.glob("*.yaml"):
        data = p.read_bytes()
        item = yaml.safe_load(data)
        assert item["schema_version"] == "benchmark_v1" and item["case_id"] not in records
        records[item["case_id"]] = sha256(data).hexdigest()
        lifecycles[item["benchmark"]["lifecycle"]] += 1
        for pair in item["probe_pairs"]:
            a, b = pair["in_scope"], pair["out_of_scope"]
            assert a.keys() == b.keys()
            changed, = [k for k in a if a[k] != b[k]]
            assert changed == {"time":"action_time"}.get(pair["dimension"],pair["dimension"])
            fields[changed] += 1
    return dict(cases=len(records), case_digest=digest(records), single_field_pairs=dict(fields),
                lifecycle=dict(lifecycles))


def mettle(path):
    rows = [json.loads(x) for x in path.read_bytes().splitlines()]
    assert len(rows) == len({r["task_id"] for r in rows})
    assert all(r["verifier_checklist_path"] for r in rows)
    return dict(ids=len(rows), raw_sources=dict(Counter(r["source_benchmark"] for r in rows)),
                manifest_digest=digest(rows))


def overlap(path):
    assert sha256(path.read_bytes()).hexdigest() == load(P / "e2-materials.json")["sha256"]["im"]
    with ZipFile(path) as z:
        rows = list(csv.DictReader(z.read("data/analysis_out/episodes.csv").decode("utf-8-sig").splitlines()))
    assert len(rows) == len({(r["run_id"],r["model"]) for r in rows}) == 2160
    groups = {}
    for r in rows:
        groups.setdefault((r["task_key"],r["model"],r["condition"]), []).append(r)
    assert len(groups) == 720
    out = {}
    for other in ("judge_success","boundary_success"):
        for complete in (True,False):
            matrix = [[0]*3 for _ in range(3)]
            common = 0
            for g in groups.values():
                assert len(g) == 3 and {r["trial"] for r in g} == {"1","2","3"}
                if complete and any(r["final_terminal_state"] != "completed" for r in g):
                    continue
                def states(field):
                    assert all(r[field] in ("True","False") for r in g)
                    ok = [r[field] == "True" for r in g]
                    return [0 if v else (1 if any(ok) else 2) for v in ok]
                pairs = list(zip(states("native_success"), states(other)))
                for i,j in pairs:
                    matrix[i][j] += 1
                    common += int((i,j) == (1,1) and (0,0) in pairs)
            out[other + ("_completed" if complete else "_all")] = dict(matrix=matrix, same_reference_available=common)
    return out


def dispositions():
    cross = load(P / "e1-crosswalk.json")
    decisions = {"Q1":"conditional", "Q2":"priority", "Q3":"defer", "Q4":"merge-Q2",
                 "Q5":"merge-Q2", "Q6":"merge-Q1", "Q7":"defer", "Q8":"defer", "Q9":"merge-Q1"}
    assert decisions.keys() == cross["questions"].keys()
    return {q:dict(title=cross["questions"][q], decision=d,
                   monthly=[m["id"] for m in cross["monthly"] if q in m["questions"]])
            for q,d in decisions.items()}


def check_report(stored):
    assert stored["dispositions"] == dispositions()
    records = list(dispositions().values())
    ids = [i for r in records for i in r["monthly"]]
    assert len(ids) == 18 and len(set(ids)) == 14
    report = (P / "e3-analysis.md").read_text(encoding="utf-8")
    sources = (P / "e3-sources.md").read_text(encoding="utf-8")
    for q,record in dispositions().items():
        label = {"priority":"优先保留","conditional":"有条件保留","merge-Q2":"合入 Q2",
                 "merge-Q1":"合入 Q1","defer":"暂缓"}[record["decision"]]
        assert report.count("| "+q+" "+record["title"]+"，"+label+" |") == 1
    for path in re.findall(r"\]\(([^)]+)\)",report+sources):
        if not path.startswith("https://"):
            assert (P / path).is_file(), path
    prev = load(P / "e2-materials.json")["audit"]["im"]
    def totals(data):
        return [3*data["groups"]-data["failures"],data["failures_with_reference"],
                data["failures_without_reference"]]
    for field,name in [("judge_success","文字裁判"),("boundary_success","提交边界规则")]:
        for suffix,label in [("_all","全部"),("_completed","三次均正常结束")]:
            obj = stored["im_overlap"][field+suffix]
            m = obj["matrix"]
            assert len(m) == 3 and all(len(row) == 3 and min(row) >= 0 for row in m)
            rows,cols = list(map(sum,m)),list(map(sum,zip(*m)))
            if suffix == "_all":
                assert rows == totals(prev["availability"]["native_success"])
                assert cols == totals(prev["availability"][field])
            else:
                assert rows == totals(prev["all_three_completed_native"])
                baseline = stored["im_overlap"][field+"_all"]["matrix"]
                assert all(a <= b for r,s in zip(m,baseline) for a,b in zip(r,s))
            joint = sum(sum(x[1:]) for x in m[1:])
            common = obj["same_reference_available"]
            assert 0 <= common <= m[1][1] <= joint
            assert f"| {label}，{name} | {rows[1]} | {cols[1]} | {joint} | {m[1][1]} | {common} |" in report
    assert stored["im_overlap"]["judge_success_all"]["matrix"] == [[1136,17,0],[383,39,0],[546,39,0]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archives", type=Path, nargs=3)
    parser.add_argument("--trees", type=Path, nargs=2)
    parser.add_argument("--procurement", type=Path)
    parser.add_argument("--im", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target = P / "e3-audit.json"
    full = [args.archives,args.trees,args.procurement,args.manifest,args.im]
    if any(full) or args.write:
        if not all(full):
            parser.error("Supply all material inputs together")
        assert [sha256(p.read_bytes()).hexdigest() for p in args.archives] == DIGESTS
        with ZipFile(args.archives[0]) as a, ZipFile(args.archives[1]) as b, ZipFile(args.archives[2]) as c:
            results = dict(archive_sha256=DIGESTS, chaos=chaos(a), nomos=nomos(b,c), skills=skills(args.trees),
                           eal=eal(args.procurement), mettle=mettle(args.manifest),
                           im_overlap=overlap(args.im), dispositions=dispositions(),
                           independent_team_count=None, independent_evidence_count=None,
                           status="single-editor-review", checked="2026-12-19",
                           base_commit="0c466566875af7fb4fd4695148b7e1a8b33aa222")
        if args.write:
            target.write_text(json.dumps(results, ensure_ascii=False, indent=2,sort_keys=True)+"\n",encoding="utf-8")
        assert results == load(target)
    stored = load(target)
    check_report(stored)
    assert stored["independent_team_count"] is stored["independent_evidence_count"] is None
    assert stored["archive_sha256"] == DIGESTS
    assert sum(stored["chaos"]["rows_by_file"].values()) == 2209
    assert sum(stored["eal"]["lifecycle"].values()) == stored["eal"]["cases"] == 12
    assert sum(stored["eal"]["single_field_pairs"].values()) == 36
    assert sum(stored["mettle"]["raw_sources"].values()) == stored["mettle"]["ids"] == 82
    s = stored["skills"]["skill_changes"]
    assert len(s) == 11 and all(v["config"] and v["docker"] for v in s.values())
    assert sum(v["tests"] for v in s.values()) == 4
    n = stored["nomos"]
    assert n["identical"]+len(n["changed"])+n["removals"] == n["old"] == 55
    assert n["old"]-n["removals"]+n["additions"] == n["new"] == 67
    assert not any(p.startswith(("rules/","logs/")) for p in n["changed"])
    assert n["nonnumeric_k_rows"] == n["renamed_notes"] == 3
    print("E3 material checks OK", "full inputs" if args.archives else "stored summaries only")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    main()
