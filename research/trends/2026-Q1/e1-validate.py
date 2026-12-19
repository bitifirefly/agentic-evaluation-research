"""Verify E1 against the frozen monthly registers, Q1 snapshot and D3.
No network or external research code. Semantic judgments require separate review.
"""
from collections import Counter
from hashlib import sha1
import json
from pathlib import Path
import re

P = Path(__file__).resolve().parent


def read(name):
    return (P / name).read_text(encoding="utf-8")


def load(stem):
    return json.loads(read(stem + ".json"))


def identity(url):
    match = re.fullmatch(r"https://arxiv.org/(?:abs|pdf|html)/(\d{4}\.\d+)(?:v\d+)?", url)
    return match[1] if match else url


def check():
    cross = load("e1-crosswalk")
    notes = read("opportunities.md")
    sources = read("e1-sources.md")
    snapshot = load("snapshot")
    papers = {r["catalog_id"]: r for r in snapshot["papers"]}
    assert len(papers) == 76 and cross["base_commit"] in notes
    codes = {identity(e["url"]): e["catalog_id"]
             for i in range(1, 5) for e in load(f"c{i}-claims")["evidence"]}
    assert len(codes) == 76 and set(codes.values()) == set(papers)
    # Some early workshop URLs and later arXiv aliases share a frozen ID.
    for key, paper in papers.items():
        alias = paper["arxiv"]
        if alias:
            assert codes.setdefault(alias, key) == key
    assert all(papers[key]["arxiv"] == alias for alias, key in codes.items()
               if not alias.startswith("https://"))
    rows = {r["id"]: r for r in cross["monthly"]}
    assert len(rows) == len(cross["monthly"]) == 14
    seen = set()
    for i, count in enumerate([3, 5, 6], 1):
        path = f"research/monthly/2026-{i:02}/opportunities.md"
        raw = (P.parents[2] / path).read_bytes()
        assert sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == snapshot["source_blobs"][path]
        current = None
        found = {}
        for n, line in enumerate(raw.decode().splitlines(), 1):
            match = re.match(r"^(?:\| |## )(O\d\d) (?:· )?([^|]+)", line)
            if match:
                current = f"M{i:02}-" + match[1]
                assert current not in seen
                seen.add(current)
                r = rows[current]
                assert (n, match[2].strip()) == (r["line"], r["title"])
                assert r["basis"] and len(set(r["questions"])) == len(r["questions"])
                found[current] = []
            for url in re.findall(r"\]\((https://[^)]+)\)", line):
                found[current].append(codes[identity(url)])
        assert len(found) == count
        assert all(ids and ids == rows[k]["linked"] for k, ids in found.items())
    assert seen == set(rows)
    refs = Counter(x for r in rows.values() for x in r["linked"])
    assert len(refs) == 44 and sum(refs.values()) == 48
    assert {k for k, v in refs.items() if v > 1} == {"pcas", "ama-bench", "memoryarena", "astra-bench"}
    assert Counter(papers[k]["decision"] for k in refs) == {"L1": 32, "L2": 12}
    q = Counter(x for r in rows.values() for x in r["questions"])
    assert set(q) == set(cross["questions"]) and len(q) == 9 and sum(q.values()) == 18
    assert Counter(len(r["questions"]) for r in rows.values()) == {1: 10, 2: 4}
    for code, name in cross["questions"].items():
        line, = [s for s in notes.splitlines() if s.startswith(f"| {code} {name} |")]
        assert set(re.findall(r"M\d\d-O\d\d", line)) == {k for k, r in rows.items() if code in r["questions"]}
    evidence = load("d3-evidence")
    pairs = {r["screen_id"]: set(r["source_ids"]) for r in evidence["narrow_candidates"]}
    screen = {r["id"]: set(r["pair"]) for r in load("d3-screen")["records"]
              if r["decision"] == "narrow-candidate"}
    assert pairs == screen
    threads = load("d3-results")["D3_source_update"]["problem"]["detail"]
    labels = re.findall(r"^- \*\*([ABCP]\d)\*\*", sources, re.M)
    assert len(labels) == len(set(labels)) == 11
    external = set(re.findall(r"arxiv.org/(?:html|abs)/(\d{4}\.\d+)", sources))
    assert len(external) == 8 and not external.intersection(codes)
    extras = {"A": "reliability", "B": "silent-egress", "C": "canonical-path-deviation"}
    assert set(cross["leads"]) == set(extras)
    used = []
    for k, lead in cross["leads"].items():
        section = notes.split("### " + k + " · ")[1].split("\n##")[0]
        assert lead["primary"] in q and set(lead["related"]) <= q.keys()
        anchors = set(lead["anchors"])
        assert anchors - refs.keys() == {extras[k]}
        for paper in anchors:
            e = evidence["sources"][paper]
            assert (e["level"], e["month"]) == (papers[paper]["decision"], papers[paper]["month"])
        assert all(t in threads and t in section for t in lead["context_threads"])
        assert all(pairs[p] <= anchors and p in section for p in lead["d3_candidates"])
        assert all(x in section and x.startswith(k) for x in lead["comparators"])
        used.extend(lead["comparators"])
    assert sorted(used + ["P1", "P2", "P3"]) == sorted(labels)
    assert cross["independent_evidence_count"] is cross["independent_team_count"] is None
    for doc in [notes, sources]:
        for link in re.findall(r"\]\(([^)]+)\)", doc):
            assert link.startswith("https://") or (P / link).is_file(), link
    print("E1 OK: 14 entries, 18 mappings, 9 questions, 48 links, 44 Q1 IDs (32/12), "
          "3 leads, 8 outside papers and 3 engineering sources. Structural checks only.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable validation")
    check()
