import unittest
from collect import parse_feed, merge

class CollectorTests(unittest.TestCase):
    def test_parse(self):
        raw=b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><id>http://arxiv.org/abs/2612.12345v2</id><title>A  paper</title><published>2026-12-01T00:00:00Z</published><updated>2026-12-03T00:00:00Z</updated><author><name>A. Author</name></author></entry></feed>'
        result=parse_feed(raw)
        self.assertEqual(result[0]["arxiv"],"2612.12345")
        self.assertEqual(result[0]["title"],"A paper")
        self.assertEqual(result[0]["url"],"https://arxiv.org/abs/2612.12345")
    def test_merge(self):
        old=dict(version=1,last_successful_scan=None,rejected_ids=["b"],items=[dict(arxiv="a",updated="2026-12-01",discovered="first")])
        new=[dict(arxiv="a",updated="2026-12-02"),dict(arxiv="b",updated="2026-12-02"),dict(arxiv="c",updated="2026-12-02"),dict(arxiv="d",updated="2026-12-02")]
        result=merge(old,new,"now",{"c"})
        self.assertEqual({x["arxiv"] for x in result["items"]},{"a","d"})
        self.assertEqual(next(x for x in result["items"] if x["arxiv"]=="a")["discovered"],"first")
        self.assertEqual(result["last_successful_scan"],"now")
    def test_invalid_feed(self):
        with self.assertRaises(ValueError): parse_feed(b"<html/>")

if __name__=="__main__": unittest.main()
