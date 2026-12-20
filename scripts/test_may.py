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

    def test_frozen_may(self):
        from collections import Counter
        import re
        import unicodedata

        def key(s):
            return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", s).casefold())

        def read(rel):
            return json.loads((ROOT / rel).read_text(encoding="utf-8"))

        data = read("research/monthly/2026-05/screening.json")
        rows = data["records"]
        catalog = {p["id"]: p for p in read("docs/data/catalog.json")["papers"]}
        self.assertEqual(len(data["cs_se_ids"]), 652)
        self.assertEqual(len(set(data["cs_se_ids"])), 652)
        self.assertEqual(len(data["searches"]), len({q["id"] for q in data["searches"]}))
        if data["state"] == "M05-R2-frozen":
            self.assertEqual(Counter(r["decision"] for r in rows),
                             dict(L1=59, L2=2, L3=46, excluded=12, pending=2))
        by_id = {r["arxiv"]: r for r in rows}
        for a in ("2605.04624", "2605.11030"):
            self.assertEqual(by_id[a]["decision"], "excluded")
            self.assertIn("withdrawal-submission", {e["type"] for e in by_id[a]["events"]})
            self.assertNotIn(a, {p["arxiv"] for p in catalog.values()})
        for a in ("2605.30434", "2605.30777"):
            self.assertEqual(by_id[a]["handoff"], "2026-06")
            self.assertNotIn(by_id[a]["decision"], ("L1", "L2"))
        seen = set()
        for n in range(1, 6):
            for r in read(f"research/monthly/2026-{n:02}/screening.json")["records"]:
                if r["decision"] not in ("L1", "L2"):
                    continue
                keys = {(k, r[k].lower()) for k in ("catalog_id", "arxiv", "doi") if r.get(k)}
                keys.update(("title", key(t)) for t in [r["title"], *r.get("title_aliases", [])])
                self.assertFalse(keys & seen, str(keys & seen))
                seen.update(keys)
                if n != 5:
                    continue
                p = catalog[r["catalog_id"]]
                self.assertEqual(p["arxiv"], r["arxiv"])
                self.assertIn(key(p["title"]), {v for k, v in keys if k == "title"})
                self.assertTrue(r["authors"] and r["date_source"] and r["events"])
                self.assertTrue(all(e["source"].startswith("https://") for e in r["evidence"]))
                full = [e for e in r["evidence"] if e["level"] == "full-text" and e.get("note")]
                self.assertEqual(bool(full), r["decision"] == "L1")
        if data["state"] == "M05-R2-frozen":
            accepted = [r for r in rows if r["decision"] in ("L1", "L2")]
            analysis = (ROOT / "research/monthly/2026-05/analysis.md").read_text(encoding="utf-8")
            for t in read("docs/data/catalog.json")["topics"]:
                n = sum(t["id"] in r["topics"] for r in accepted)
                self.assertIn(f'|{t["zh"]}|{n}|{100*n/len(accepted):.1f}%|', analysis)
