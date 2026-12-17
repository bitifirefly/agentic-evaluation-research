"""Discover candidates from arXiv. No LLM, no execution of source content."""
import datetime as dt
import json
import pathlib
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
PATH = ROOT / "docs/data/candidates.json"
ATOM = "{http://www.w3.org/2005/Atom}"
QUERY = '(cat:cs.SE OR cat:cs.AI OR cat:cs.LG OR cat:cs.CL OR cat:cs.CR OR cat:cs.MA) AND (ti:agent OR ti:agents OR ti:agentic OR abs:"LLM agent" OR abs:"AI agents") AND (ti:test* OR ti:reliab* OR ti:verif* OR ti:diagnos* OR ti:fuzz* OR ti:eval* OR ti:failure* OR ti:quality OR ti:debug* OR ti:security OR ti:robust*)'
PAGE = 100
MAX_PAGES = 10

def parse_feed(raw):
    root = ET.fromstring(raw)
    if root.tag != ATOM + "feed":
        raise ValueError("Not an Atom feed")
    result = []
    for entry in root.findall(ATOM + "entry"):
        def get(name):
            return " ".join((entry.findtext(ATOM + name) or "").split())
        url = get("id")
        match = re.fullmatch(r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5})(?:v\d+)?", url)
        if not match:
            raise ValueError("Unexpected arXiv entry: " + url)
        aid = match.group(1)
        title, published, updated = get("title"), get("published"), get("updated")
        if not title or not published or not updated:
            raise ValueError("Missing entry metadata")
        dt.datetime.fromisoformat(published.replace("Z", "+00:00"))
        dt.datetime.fromisoformat(updated.replace("Z", "+00:00"))
        authors = [" ".join((a.findtext(ATOM + "name") or "").split()) for a in entry.findall(ATOM + "author")]
        result.append(dict(arxiv=aid,title=title,published=published,updated=updated,authors=authors,url="https://arxiv.org/abs/"+aid))
    return result

def merge(old, entries, now, curated):
    rejected = set(old["rejected_ids"])
    items = {x["arxiv"]:x for x in old["items"] if x["arxiv"] not in rejected|curated}
    for x in entries:
        aid = x["arxiv"]
        if aid in rejected|curated:
            continue
        previous = items.get(aid)
        if previous and previous["updated"] > x["updated"]:
            continue
        items[aid] = dict(x, discovered=previous["discovered"] if previous else now)
    return dict(version=1,last_successful_scan=now,rejected_ids=sorted(rejected),items=sorted(items.values(),key=lambda x:(x["updated"],x["arxiv"]),reverse=True))

def main():
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    cutoff = now - dt.timedelta(days=21)
    entries = []
    for page in range(MAX_PAGES):
        if page:
            time.sleep(4)
        args = urllib.parse.urlencode(dict(search_query=QUERY,start=page*PAGE,max_results=PAGE,sortBy="lastUpdatedDate",sortOrder="descending"))
        req = urllib.request.Request("https://export.arxiv.org/api/query?"+args,headers={"User-Agent":"AgenticEvaluationResearch/1.0 (+https://github.com/bitifirefly/agentic-evaluation-research)"})
        with urllib.request.urlopen(req,timeout=60) as response:
            batch = parse_feed(response.read(8_000_000))
        recent = [x for x in batch if dt.datetime.fromisoformat(x["updated"].replace("Z","+00:00")) >= cutoff]
        entries.extend(recent)
        if len(batch)<PAGE or len(recent)<len(batch):
            break
    else:
        raise RuntimeError("Discovery page limit reached; narrow query or increase page budget. Existing data preserved.")
    old = json.loads(PATH.read_text(encoding="utf-8"))
    catalog = json.loads((PATH.parent/"catalog.json").read_text(encoding="utf-8"))
    result = merge(old,entries,now.isoformat(),{x["arxiv"] for x in catalog["papers"] if x["arxiv"]})
    tmp = PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    tmp.replace(PATH)
    print("Scanned",len(entries),"recent records;",len(result["items"]),"pending candidates")

if __name__=="__main__":
    main()
