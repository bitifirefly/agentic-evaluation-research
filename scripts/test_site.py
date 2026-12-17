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
    def test_catalog_controls_and_review(self):
        page = Page(ROOT / "index.html")
        self.assertTrue({"reviews","updated","stats","query","topic","status","error","count","paper-list","lab-list","topic-list","resource-list","scan","candidate-list","source-list"} <= page.ids)
        self.assertTrue(any(link.startswith("reviews/") and link.endswith(".html") for link in page.links))
        self.assertTrue(json.loads((ROOT / "data/catalog.json").read_text(encoding="utf-8"))["papers"])

if __name__ == "__main__":
    unittest.main()
