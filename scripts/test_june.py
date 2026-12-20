import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class JuneScreening(unittest.TestCase):
    def test_provenance(self):
        data = load("research/monthly/2026-06/screening.json")
        audit = data["seed_audit"]
        self.assertEqual(len(set(data["cs_se_ids"])), 624)
        self.assertEqual(len({r["catalog_id"] for r in audit["records"]}), audit["catalog_total"])
        queries = {q["key"] for q in data["searches"]}
        self.assertEqual(len(queries), len(data["searches"]))
        catalog = load("docs/data/catalog.json")
        topics = {t["id"] for t in catalog["topics"]}
        papers = {p["id"]: p for p in catalog["papers"]}
        for r in data["records"]:
            self.assertTrue(r["title"] and r["reason"] and r["url"].startswith("https://"))
            self.assertTrue(set(r["topics"]) <= topics)
            self.assertTrue(set(r.get("discovery_queries", [])) <= queries)
            if r["catalog_id"]:
                self.assertIn(r["catalog_id"], papers)
            if r["decision"] in ("L1", "L2"):
                self.assertIn(r["catalog_id"], papers)
                self.assertTrue(r["first_public_date"].startswith("2026-06"))
                self.assertTrue(r["evidence"])
            if data["state"] == "M06-R1":
                self.assertIn(r["decision"], ("pending", "excluded"))
                self.assertIsNone(r["first_public_date"])

    def test_duplicate_keys(self):
        seen = set()
        for m in range(1, 7):
            path = f"research/monthly/2026-{m:02}/screening.json"
            if m == 5 and not (ROOT / path).exists():
                continue
            for r in load(path)["records"]:
                if r["decision"] not in ("L1", "L2") and m != 6:
                    continue
                keys = set()
                for field in ("catalog_id", "doi", "arxiv", "title"):
                    value = (r.get(field) or "").strip().casefold()
                    if field == "title":
                        value = re.sub(r"\W+", "", value)
                    elif field == "arxiv":
                        value = re.sub(r"v\d+$", "", value)
                    elif field == "doi":
                        value = value.removeprefix("https://doi.org/")
                    if value:
                        keys.add((field, value))
                if r["decision"] in ("L1", "L2"):
                    self.assertFalse(seen & keys, seen & keys)
                    seen.update(keys)

    def test_june_freeze(self):
        data = load("research/monthly/2026-06/screening.json")
        papers = {p["id"]: p for p in load("docs/data/catalog.json")["papers"]}
        rows = data["records"]
        sample = [r for r in rows if r["decision"] in ("L1", "L2")]
        self.assertEqual([r["catalog_id"] for r in sample], data["freeze"]["ids"])
        self.assertEqual(len(sample), data["freeze"]["total"])
        self.assertEqual(len(rows), sum(data["freeze"]["counts"].values()))
        for decision, count in data["freeze"]["counts"].items():
            self.assertEqual(sum(r["decision"] == decision for r in rows), count)
        for r in sample:
            p = papers[r["catalog_id"]]
            self.assertEqual(r["arxiv"], p["arxiv"])
            self.assertEqual(r["title"], p["title"])
            self.assertTrue(r["authors"] and r["date_source"] and r["review_locator"])
            self.assertTrue(r["events"] and r["artifact"]["tested"] is False)
            self.assertTrue(set(r["topics"]) <= set(p["tags"]))
            levels = {e["level"] for e in r["evidence"]}
            self.assertIn("abstract", levels)
            if r["decision"] == "L1":
                self.assertIn("full-text", levels)
            for e in r["events"] + r["evidence"]:
                self.assertTrue(e["source"].startswith("https://"))
        if data["state"] == "M06-R2":
            self.assertEqual(data["freeze"]["counts"],
                             dict(L1=36, L2=27, L3=31, excluded=22, pending=5))

    def test_june_opportunity_sources(self):
        data = load("research/monthly/2026-06/screening.json")
        sample = {r["url"] for r in data["records"] if r["decision"] in ("L1", "L2")}
        notes = (ROOT / "research/monthly/2026-06/opportunities.md").read_text(encoding="utf-8")
        entries = re.split(r"^## J06-O\d+ ", notes, flags=re.M)[1:]
        self.assertEqual(len(entries), 5)
        for entry in entries:
            refs = set(re.findall(r"https://arxiv.org/abs/\d{4}\.\d+", entry))
            self.assertTrue(len(refs) >= 3 and refs <= sample)
