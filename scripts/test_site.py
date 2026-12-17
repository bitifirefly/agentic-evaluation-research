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
        self.assertIn("reviews/2026-annual.html", Page(ROOT / "index.html").links)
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
        self.assertTrue({"reviews/2026-annual.html","reviews/2026-12-17.html"} <= set(Page(ROOT / "reports.html").links))
        self.assertTrue(json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))["papers"])


if __name__ == "__main__":
    unittest.main()
