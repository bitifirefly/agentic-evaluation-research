import json
import re
import unittest
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class MayRelease(unittest.TestCase):
    def setUp(self):
        folder = "research/monthly/2026-05/"
        self.rows = json.loads(read(folder + "screening.json"))["records"]
        self.selected = [r for r in self.rows if r["decision"] in ("L1", "L2")]
        self.data = json.loads(read(folder + "handoff.json"))
        self.page = unescape(read("docs/reviews/2026-05-monthly.html"))
        self.md = read("research/reports/2026-05-monthly.md")

    def test_handoff(self):
        self.assertEqual(self.data["decisions"], Counter(r["decision"] for r in self.rows))
        self.assertEqual(self.data["denominator"], len(self.selected))
        counts = Counter(t for r in self.selected for t in r["topics"])
        self.assertEqual(self.data["topic_counts"], counts)
        for t in json.loads(read("docs/data/catalog.json"))["topics"]:
            n = counts[t["id"]]
            pct = f"{n * 100 / len(self.selected):.1f}%"
            self.assertIn(f'|{t["zh"]}|{n}|{pct}|', self.md)
            self.assertIn(f'<td>{t["zh"]}</td><td>{n}</td><td>{pct}</td>', self.page)
        for group, decision in [("withdrawn", "excluded"), ("outside_month", "excluded"),
                                ("unassigned", "pending")]:
            for value in self.data[group]:
                self.assertTrue(any(r["decision"] == decision and
                                    value in (r["arxiv"], r["catalog_id"]) for r in self.rows))

    def test_evidence_and_links(self):
        records = self.data["records"]
        self.assertEqual(len(records), len(self.selected))
        self.assertEqual(self.page.count('<li id="ref-'), len(records))
        for i, (link, r) in enumerate(zip(records, self.selected), 1):
            self.assertEqual(link["number"], i)
            self.assertEqual(link["review_anchor"], f"ref-{i}")
            self.assertEqual(link["grade"], r["decision"])
            self.assertEqual(link["topics"], r["topics"])
            for k in ("catalog_id", "arxiv"):
                self.assertEqual(link[k], r[k])
            self.assertIn(link["source"], [e["source"] for e in r["evidence"]])
            block = self.page.split(f'<li id="ref-{i}">')[1].split('</li>')[0]
            self.assertIn(f'{i}. [{r["title"]}]({link["source"]})', self.md)
            self.assertIn(f'<a href="{link["source"]}">{r["title"]}</a>', block)
            for value in [r["reason"], r["first_author"], link["locator"], r["decision"]]:
                self.assertIn(value, block)
                self.assertIn(value, self.md)

    def test_structure(self):
        headings = re.findall(r"^## (.+)$", self.md, re.M)
        self.assertEqual(len(headings), 9)
        self.assertEqual(headings, re.findall("<h2>(.*?)</h2>", self.page))
        title = self.md.splitlines()[0][2:]
        self.assertIn(f"<h1>{title}</h1>", self.page)
        self.assertIn(re.search(r'<p class="review-abstract">(.*?)</p>', self.page)[1], self.md)
        for file in ("index", "reports"):
            html = read("docs/" + file + ".html")
            self.assertLess(html.index("reviews/2026-annual.html"), html.index("reviews/2026-05-monthly.html"))
            if file == "reports":
                self.assertLess(html.index("reviews/2026-06-monthly.html"), html.index("reviews/2026-05-monthly.html"))
                self.assertIn(title, html)
                self.assertLess(html.index("reviews/2026-05-monthly.html"), html.index("reviews/2026-04-monthly.html"))
