import json
import re
import unittest
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class AprilReview(unittest.TestCase):
    def test_frozen_sample(self):
        samples = []
        for month in range(1, 5):
            data = json.loads(read(f"research/monthly/2026-0{month}/screening.json"))
            rows = data["records"]
            samples.append([r for r in rows if r["decision"] in ("L1", "L2")])
        self.assertEqual([len(m) for m in samples], [19, 22, 35, 20])
        self.assertEqual(Counter(r["decision"] for r in rows),
                         dict(L1=16, L2=4, L3=8, excluded=16, pending=3))
        for field in ("catalog_id", "doi", "arxiv", "title"):
            values = [r[field].strip().casefold() for m in samples for r in m if r.get(field)]
            if field == "arxiv":
                values = [re.sub(r"v\d+$", "", v) for v in values]
            if field == "title":
                values = [re.sub(r"\W+", "", v) for v in values]
            self.assertEqual(len(values), len(set(values)), field)
        catalog = json.loads(read("docs/data/catalog.json"))
        ids = {r["id"] for r in catalog["papers"]}
        page = unescape(read("docs/reviews/2026-04-monthly.html"))
        report = read("research/reports/2026-04-monthly.md")
        self.assertEqual(page.count('<li id="ref-'), 20)
        for i, r in enumerate(samples[-1], 1):
            self.assertIn(r["catalog_id"], ids)
            self.assertTrue(r["first_public_date"].startswith("2026-04"))
            self.assertIn(f'{i}. [{r["title"]}]', report)
            self.assertIn(r["title"], page.split(f'id="ref-{i}"')[1].split("</li>")[0])
        counts = Counter(t for r in samples[-1] for t in r["topics"])
        for topic in catalog["topics"]:
            n = counts[topic["id"]]
            self.assertIn(f'| {topic["zh"]} | {n} | {5*n}% |', report)
            self.assertIn(f'<td>{topic["zh"]}</td><td>{n}</td><td>{5*n}%</td>', page)
        for name in ("reports", "trends"):
            self.assertIn("reviews/2026-04-monthly.html", read(f"docs/{name}.html"))
