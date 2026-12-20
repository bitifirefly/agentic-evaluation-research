import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class MayScreeningTests(unittest.TestCase):
    def test_may_integrity(self):
        def month(n):
            path = ROOT / f"research/monthly/2026-{n:02}/screening.json"
            return json.loads(path.read_text(encoding="utf-8"))

        data = month(5)
        rows = data["records"]
        old = {r["catalog_id"] for m in range(1, 5)
               for r in month(m)["records"] if r["decision"] in ("L1", "L2")}
        catalog = json.loads((ROOT / "docs/data/catalog.json").read_text(encoding="utf-8"))
        ids = {p["id"] for p in catalog["papers"]}
        topics = {t["id"] for t in catalog["topics"]}
        audit = data["seed_audit"]
        seeds = {r["catalog_id"] for r in audit["records"]}
        self.assertEqual(len(seeds), len(audit["records"]))
        self.assertEqual(len(seeds), audit["catalog_total"])
        self.assertTrue(seeds <= ids)
        for field in ("arxiv", "catalog_id", "doi", "url"):
            vals = [r[field].lower() for r in rows if r[field]]
            self.assertEqual(len(vals), len(set(vals)), field)
        for r in rows:
            self.assertTrue(r["reason"] and r["evidence"])
            self.assertTrue(set(r["topics"]) <= topics)
            if r["catalog_id"]:
                self.assertIn(r["catalog_id"], ids)
            if r["decision"] in ("L1", "L2"):
                self.assertIn(r["catalog_id"], ids - old)
                self.assertTrue(r["first_public_date"].startswith("2026-05"))
        if data["state"] == "M05-R1":
            from collections import Counter
            self.assertEqual(Counter(r["triage"] for r in rows),
                             dict(direct=43, boundary=24, excluded=8, unassigned=3))
            self.assertEqual(len(data["searches"]), 93)
            for r in rows:
                self.assertEqual(r["decision"], "excluded" if r["triage"] == "excluded" else "pending")
                if r["triage"] == "unassigned":
                    self.assertIsNone(r["first_public_date"])
                if r["triage"] in ("direct", "boundary"):
                    self.assertNotIn(r["catalog_id"], old)
            by_id = {r["arxiv"]: r for r in rows}
            for key in ("2604.28049", "2604.28093", "2605.30434"):
                self.assertEqual(by_id[key]["events"][1]["type"], "scheduled-announcement-inferred")
