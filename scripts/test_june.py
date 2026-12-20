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
