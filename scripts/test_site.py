import json
import pathlib
import unittest
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = pathlib.Path(__file__).resolve().parents[1] / "docs"

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise AssertionError("Duplicate ID: " + attrs["id"])
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

class SiteTests(unittest.TestCase):
    def test_local_links_and_fragments(self):
        for path in ROOT.rglob("*.html"):
            page = Page(path)
            for link in page.links:
                parsed = urlsplit(link)
                if parsed.scheme or parsed.netloc:
                    continue
                target = path.parent / unquote(parsed.path) if parsed.path else path
                target = target.resolve()
                if target.is_dir():
                    target = target / "index.html"
                self.assertTrue(target.is_file(), f"{path.name}: missing {link}")
                if parsed.fragment and target.suffix == ".html":
                    self.assertIn(parsed.fragment, Page(target).ids, f"{path.name}: missing {link}")
    def test_annual_snapshot(self):
        d = json.loads((ROOT / "data/annual-2026.json").read_text(encoding="utf-8"))
        rows = d["annual_records"]
        c = d["counts"]
        self.assertEqual(len(rows), c["annual"])
        self.assertEqual(len({r["id"] for r in rows}), len(rows))
        self.assertTrue(all(r["date"].startswith("2026") for r in rows))
        self.assertEqual(c["catalog"], c["annual"] + len(d["historical_ids"]))
        self.assertEqual(c["teams"], len(d["team_ids"]))
        self.assertEqual(c["resources"], len(d["resource_urls"]))
        self.assertEqual(c["citations"], sum(r["citation_snapshot"] for r in rows))
        self.assertEqual(c["missing_citations"], c["annual"] - c["citations"])
        for t in d["topic_counts"]:
            self.assertEqual(t["count"], sum(t["id"] in r["tags"] for r in rows))
        self.assertEqual(sum(d["selection_routes"].values()), len(rows))
        page = Page(ROOT / "reviews/2026-annual.html")
        for ref in d["reference_ids"]:
            self.assertIn("ref-" + ref, page.ids)
        import re
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        annual = (ROOT / "reviews/2026-annual.html").read_text(encoding="utf-8")
        featured = re.search(r'<section id="reviews" class="featured">(.*?)</section>', home, re.S).group(1)
        title = re.search(r'<h1>(.*?)</h1>', annual).group(1)
        abstract = re.search(r'<p class="review-abstract">(.*?)</p>', annual).group(1)
        self.assertIn(f'<h3><a href="reviews/2026-annual.html">{title}</a></h3>', featured)
        self.assertIn('<p class="summary">' + abstract + '</p>', featured)
        self.assertIn('datetime="2026-12-17"', featured)
        self.assertIn('href="reviews/2026-annual.html">阅读全文', featured)
        reviews = [link for link in Page(ROOT / "reports.html").links if link.startswith("reviews/")]
        self.assertEqual(reviews[0], "reviews/2026-annual.html")
    def test_january_review(self):
        screening = json.loads((ROOT.parent / "research/monthly/2026-01/screening.json").read_text(encoding="utf-8"))
        catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
        by_id = {p["id"]: p for p in catalog["papers"]}
        admitted = [r for r in screening["records"] if r["decision"] in ("L1", "L2")]
        self.assertEqual(len({r["catalog_id"] for r in admitted}), len(admitted))
        page = Page(ROOT / "reviews/2026-01-monthly.html")
        self.assertTrue({"summary","landscape","papers","methods","resources","emerging","trends","gaps","bibliography","coverage"} <= page.ids)
        for r in admitted:
            self.assertIn("ref-" + r["catalog_id"], page.ids)
            paper = by_id[r["catalog_id"]]
            self.assertTrue(r["first_public_date"].startswith("2026-01"))
            self.assertEqual(paper["first_public_date"], r["first_public_date"])
            self.assertEqual(paper["arxiv"], r["arxiv"] or "")
            self.assertEqual(set(paper["tags"]), set(r["topics"]))
        self.assertEqual({i[4:] for i in page.ids if i.startswith("ref-")}, {r["catalog_id"] for r in admitted})
        for name in ("index.html", "reports.html"):
            self.assertIn("reviews/2026-01-monthly.html", Page(ROOT / name).links)
        self.assertTrue((ROOT.parent / "research/reports/2026-01-monthly.md").is_file())
        self.assertTrue((ROOT.parent / "research/monthly/2026-01/opportunities.md").is_file())


    def test_february_review(self):
        screening = json.loads((ROOT.parent / "research/monthly/2026-02/screening.json").read_text(encoding="utf-8"))
        january = json.loads((ROOT.parent / "research/monthly/2026-01/screening.json").read_text(encoding="utf-8"))
        catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
        by_id = {p["id"]: p for p in catalog["papers"]}
        admitted = [r for r in screening["records"] if r["decision"] in ("L1", "L2")]
        from collections import Counter
        self.assertEqual(Counter(r["decision"] for r in screening["records"]),
                         {"L1": 21, "L2": 1, "L3": 4, "excluded": 4, "pending": 1})
        self.assertEqual(len({r["catalog_id"] for r in admitted}), len(admitted))
        self.assertTrue({r["catalog_id"] for r in admitted}.isdisjoint(
            {r["catalog_id"] for r in january["records"] if r["decision"] in ("L1", "L2")}))
        page = Page(ROOT / "reviews/2026-02-monthly.html")
        self.assertTrue({"summary","landscape","papers","methods","resources","emerging","trends","gaps","bibliography","coverage"} <= page.ids)
        self.assertEqual({i[4:] for i in page.ids if i.startswith("ref-")}, {r["catalog_id"] for r in admitted})
        for r in admitted:
            p = by_id[r["catalog_id"]]
            self.assertTrue(r["first_public_date"].startswith("2026-02"))
            self.assertEqual(p["first_public_date"], r["first_public_date"])
            self.assertEqual(p["first_public_source"], r["date_source"])
            self.assertEqual(p["arxiv"], r["arxiv"] or "")
            self.assertEqual(set(p["tags"]), set(r["topics"]))
            self.assertEqual(r["decision"] == "L1", any(e["level"] == "full-text" for e in r["evidence"]))
        for name in ("index.html", "reports.html"):
            self.assertIn("reviews/2026-02-monthly.html", Page(ROOT / name).links)
        md = ROOT.parent / "research/reports/2026-02-monthly.md"
        self.assertTrue(md.is_file())
        self.assertTrue((ROOT.parent / "research/monthly/2026-02/opportunities.md").is_file())
        import re
        abstract = re.search(r'<p class="review-abstract">(.*?)</p>', (ROOT / "reviews/2026-02-monthly.html").read_text(encoding="utf-8")).group(1)
        self.assertIn(abstract, md.read_text(encoding="utf-8"))
        self.assertIn("reviews/2026-02-monthly.html", Page(ROOT / "reports.html").links)

    def test_march_review_and_quarter_structure(self):
        from collections import Counter
        import re
        import unicodedata
        def norm(t):
            return ''.join(c.lower() for c in unicodedata.normalize('NFKC', t) if c.isalnum())
        def load_month(m):
            return json.loads((ROOT.parent / f"research/monthly/2026-{m}/screening.json").read_text(encoding="utf-8"))
        months = [load_month(m) for m in ("01", "02", "03")]
        admitted = [[r for r in month["records"] if r["decision"] in ("L1", "L2")] for month in months]
        march = admitted[2]
        self.assertEqual([len(a) for a in admitted], [19, 22, 35])
        self.assertEqual(Counter(r["decision"] for r in months[2]["records"]),
                         {"L1": 28, "L2": 7, "L3": 14, "excluded": 9, "pending": 1})
        self.assertEqual(months[2]["state"], "M03-D-limited-coverage-screening-frozen")
        self.assertEqual(len(months[2]["seed_audit"]["records"]), 148)
        seen = set()
        for rows in admitted:
            for r in rows:
                keys = {(k, str(r[k]).lower()) for k in ("catalog_id", "arxiv", "doi") if r.get(k)}
                keys.add(("title", norm(r["title"])))
                self.assertTrue(seen.isdisjoint(keys), r["title"])
                seen.update(keys)
        catalog = json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))
        by_id = {p["id"]: p for p in catalog["papers"]}
        review = ROOT / "reviews/2026-03-monthly.html"
        page = Page(review)
        self.assertTrue({"summary","landscape","papers","methods","resources","emerging","trends","gaps","bibliography","coverage"} <= page.ids)
        self.assertEqual({i[4:] for i in page.ids if i.startswith("ref-")}, {r["catalog_id"] for r in march})
        for r in march:
            p = by_id[r["catalog_id"]]
            self.assertTrue(r["first_public_date"].startswith("2026-03"))
            self.assertEqual(p["first_public_date"], r["first_public_date"])
            self.assertEqual(p["first_public_source"], r["date_source"])
            self.assertEqual(p["arxiv"], r["arxiv"] or "")
            self.assertEqual(set(p["tags"]), set(r["topics"]))
            if r["decision"] == "L1":
                self.assertTrue(any(e["level"] == "full-text" for e in r["evidence"]))
        for name in ("index.html", "reports.html"):
            self.assertIn("reviews/2026-03-monthly.html", Page(ROOT / name).links)
        md = (ROOT.parent / "research/reports/2026-03-monthly.md").read_text(encoding="utf-8")
        html = review.read_text(encoding="utf-8")
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        abstract = re.search(r'<p class="review-abstract">(.*?)</p>', html).group(1)
        title = re.search(r'<h1>(.*?)</h1>', html).group(1)
        self.assertIn(abstract, md)
        self.assertIn(title, md)
        self.assertIn(title, (ROOT / "reports.html").read_text(encoding="utf-8"))
        self.assertTrue((ROOT.parent / "research/monthly/2026-03/opportunities.md").is_file())
        for topic in catalog["topics"]:
            ns = [sum(topic["id"] in r["topics"] for r in rows) for rows in admitted]
            totals = [19, 22, 35, 76]
            ns.append(sum(ns))
            vals = [f"{n}（{n / d * 100:.1f}%）" for n, d in zip(ns, totals)]
            expected = "| " + " | ".join([topic["zh"], *vals]) + " |"
            self.assertIn(expected, md)
            expected_html = ''.join(f"<td>{v}</td>" for v in vals)
            self.assertIn(expected_html, html)


    def test_no_site_repository_links(self):
        for path in [*ROOT.rglob("*.html"), *ROOT.rglob("*.js")]:
            self.assertNotIn("github.com/bitifirefly/agentic-evaluation-research",
                             path.read_text(encoding="utf-8"), path.name)

    def test_independent_sections(self):
        home = Page(ROOT / "index.html")
        self.assertTrue({"reviews","updated","stats","error"} <= home.ids)
        expected = {
            "papers": {"query","topic","status","paper-list","count","pagination","prev-page","next-page","page-info"},
            "labs": {"query","topic","lab-list","count"},
            "topics": {"topic-list","count"},
            "resources": {"query","topic","resource-list","count"},
            "reports": {"reports"},
            "candidates": {"query","scan","candidate-list","count","pagination","prev-page","next-page","page-info"},
            "sources": {"source-list","count"},
        }
        for name, ids in expected.items():
            self.assertIn(name, home.ids)  # legacy fragment remains a useful homepage link
            self.assertIn(name + ".html", home.links)
            p = Page(ROOT / (name + ".html"))
            self.assertTrue(ids <= p.ids, name)
            for nav in expected:
                self.assertIn(nav + ".html", p.links)
        for list_id in ["paper-list","lab-list","topic-list","resource-list","candidate-list","source-list","query","status"]:
            self.assertNotIn(list_id, home.ids)
        report_links = set(Page(ROOT / "reports.html").links)
        self.assertIn("reviews/2026-annual.html", report_links)
        self.assertNotIn("reviews/2026-12-17.html", report_links)
        self.assertFalse(any(link.endswith("/2026-12-baseline.md") for link in report_links))
        self.assertTrue((ROOT / "reviews/2026-12-17.html").is_file())  # keep legacy URL
        self.assertTrue(json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))["papers"])


if __name__ == "__main__":
    unittest.main()
