"""Validate schema, links, references, and duplicate identifiers."""
import datetime as dt
import json
import pathlib
import re
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parents[1]/"docs"
def require(condition,message):
    if not condition:
        raise ValueError(message)
def url(value):
    p=urlparse(value)
    require(p.scheme=="https" and bool(p.hostname) and not p.username and not p.password,"Invalid HTTPS URL: "+value)
def unique(values,label):
    require(len(values)==len(set(values)), "Duplicate "+label)
def text(x,keys):
    for k in keys:
        require(isinstance(x.get(k),str) and bool(x[k].strip()),"Missing "+k+": "+str(x))
def date(value):
    require(bool(re.fullmatch(r"\d{4}(?:-\d{2}(?:-\d{2})?)?",value)),"Invalid date "+value)
    dt.date.fromisoformat(value+("-01-01" if len(value)==4 else "-01" if len(value)==7 else ""))
def timestamp(value):
    require(dt.datetime.fromisoformat(value.replace("Z","+00:00")).tzinfo is not None,"Missing timezone")
def validate(d,c):
    require(d["version"]==c["version"]==1,"Unsupported data schema")
    date(d["updated"])
    topics={x["id"] for x in d["topics"]}
    labs={x["id"] for x in d["labs"]}
    for key in ["topics","labs","papers","sources"]:
        unique([x["id"] for x in d[key]],key+" IDs")
    for t in d["topics"]: text(t,["id","en","zh","description"])
    for x in d["labs"]+d["resources"]+d["papers"]:
        url(x["url"])
        require(isinstance(x["tags"],list) and bool(x["tags"]) and set(x["tags"])<=topics,"Unknown or empty topic tags")
    for x in d["labs"]: text(x,["id","name","priority","note"])
    for x in d["resources"]: text(x,["name","note"])
    for x in d["papers"]:
        text(x,["id","title","date","status","url","note","checked","evidence"])
        date(x["date"]); date(x["checked"])
        require(set(x["labs"])<=labs,"Unknown lab")
        require(not x["arxiv"] or re.fullmatch(r"\d{4}\.\d{4,5}",x["arxiv"]),"Invalid arXiv ID")
    unique([x["arxiv"] for x in d["papers"] if x["arxiv"]],"curated arXiv IDs")
    unique([x["url"] for x in d["papers"]],"paper URLs")
    for s in d["sources"]:
        text(s,["id","name","note"]);url(s["url"]);require(s["mode"] in ["auto","manual"],"Invalid source mode")
    unique(c["rejected_ids"],"rejected IDs")
    unique([x["arxiv"] for x in c["items"]],"candidate IDs")
    for x in c["items"]:
        text(x,["arxiv","title","published","updated","url","discovered"])
        require(re.fullmatch(r"\d{4}\.\d{4,5}",x["arxiv"]),"Invalid candidate ID")
        require(x["url"]=="https://arxiv.org/abs/"+x["arxiv"],"Candidate URL mismatch")
        for k in ["published","updated","discovered"]: timestamp(x[k])
        require(isinstance(x["authors"],list) and all(isinstance(a,str) for a in x["authors"]),"Invalid authors")
    if c["last_successful_scan"] is not None: timestamp(c["last_successful_scan"])

def main():
    d=json.loads((ROOT/"data/catalog.json").read_text(encoding="utf-8"))
    c=json.loads((ROOT/"data/candidates.json").read_text(encoding="utf-8"))
    validate(d,c)
    for name in ["index.html","papers.html","labs.html","topics.html","resources.html","reports.html","candidates.html","sources.html","style.css","app.js",".nojekyll"]:
        require((ROOT/name).is_file(),"Missing site asset "+name)
    print("Validated",len(d["papers"]),"papers,",len(d["labs"]),"groups,",len(c["items"]),"candidates")

if __name__=="__main__": main()
