"""Reproduce T01-B2 latent semantic analysis; optional research-only dependency sklearn==1.8.0.
Run from repository root: python research/trends/2026-Q1/lsa-pilot.py > /tmp/lsa-results.json
Use pinned B1 inputs; this script does not contact network or modify catalog."""
import json
from pathlib import Path
from itertools import combinations
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize

root = Path(__file__).resolve().parents[3]
folder = root / "research/trends/2026-Q1"
snap = json.loads((folder / "snapshot.json").read_text())
cat = {r["id"]:r for r in json.loads((root/"docs/data/catalog.json").read_text())["papers"]}
rows = [cat[r["catalog_id"]] for r in snap["papers"]]
pilot = json.loads((folder/"pilot-features.json").read_text())["papers"]
pos = {r["id"]:i for i,r in enumerate(rows)}
pairs = sorted(tuple(sorted((a["id"],b["id"]))) for a,b in combinations(pilot,2) if a["month"]!=b["month"])
out = {"sklearn_version":sklearn.__version__,"n":len(rows),"runs":[]}
for mode in ("title_only","title_note"):
    texts = [r["title"] if mode=="title_only" else r["title"]+" "+r["note"] for r in rows]
    x = TfidfVectorizer(analyzer="char", ngram_range=(2,4),min_df=2,sublinear_tf=True,norm="l2").fit_transform(texts)
    for k in (8,16,32):
        t = TruncatedSVD(n_components=k,n_iter=7,random_state=42)
        v = normalize(t.fit_transform(x))
        ranking = sorted([{"pair":list(pair),"score":float(v[pos[pair[0]]] @ v[pos[pair[1]]])} for pair in pairs],key=lambda r:(-r["score"],r["pair"]))
        out["runs"].append({"text":mode,"dimension":k,"variance_explained":float(t.explained_variance_ratio_.sum()),"ranking":ranking})
print(json.dumps(out,ensure_ascii=False,indent=2))
