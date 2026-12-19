"""Build the F4 offline review from the Q1 frozen inputs. Python 3.11+."""
import json
from pathlib import Path
from sys import argv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
Q = HERE.parent / '2026-Q1'


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def build():
    snapshot = read(Q / 'snapshot.json')['papers']
    index = read(Q / 'paper-relations.json')
    threads = read(Q / 'research-threads.json')['threads']
    topics = {x['id']: x['zh'] for x in read(ROOT / 'docs/data/catalog.json')['topics']}
    months = sorted({p['month'] for p in snapshot})
    papers = {}
    for m in months:
        records = read(ROOT / 'research/monthly' / m / 'screening.json')['records']
        for p in records:
            if p['decision'] not in ('L1', 'L2'):
                continue
            key = p['catalog_id']
            assert key not in papers and p['url'].startswith('https://')
            assert set(p['topics']) <= topics.keys()
            papers[key] = dict(month=m, level=p['decision'], title=p['title'],
                               url=p['url'], tags=p['topics'])
    assert len(papers) == len(snapshot) == 76
    for row in snapshot:
        p = papers[row['catalog_id']]
        assert (p['month'], p['level']) == (row['month'], row['decision'])
    edges = {}
    expected = dict(problem=(19,10,1), empirical=(16,9,1), L1=(8,6,0),
                    empirical_L1=(7,6,0), empirical_without_SAgE=(13,9,0))
    for view, target in expected.items():
        seen, active, continuous = set(), 0, 0
        for key, t in threads.items():
            spans = set()
            for rid in t['views'][view]:
                r = index['relations'][rid]
                assert rid not in seen and r['thread'] == key and view in r['views']
                seen.add(rid)
                a,b = edges[rid] = r['pair']
                spans.add(tuple(sorted([papers[a]['month'], papers[b]['month']])))
            active += bool(spans)
            continuous += set(zip(months, months[1:])) <= spans
        assert (len(seen), active, continuous) == target
    assert len({i for pair in edges.values() for i in pair}) == 24
    return dict(months=months,papers=papers,topics=topics,threads=threads,edges=edges)


if __name__ == '__main__':
    data = json.dumps(build(), ensure_ascii=False).replace('<', r'\u003c')
    html = (HERE / 'view.html').read_text(encoding='utf8')
    assert html.count('/*DATA*/') == 1
    if '--public' in argv[2:]:
        home = (ROOT / 'docs/index.html').read_text(encoding='utf8')
        nav = home[home.index('<nav class="primary-nav"'):].split('</nav>', 1)[0] + '</nav>'
        nav = nav.replace(' aria-current="page"', '').replace(
            'href="trends.html"', 'href="trends.html" aria-current="page"')
        assert 'aria-current="page"' in nav
        html = html.replace('研究观察站　/　T01–F4　审阅版', '研究观察站　/　科研趋势')
        html = html.replace('<b>AE<span>R</span></b>', '<a href="./"><b>AE<span>R</span></b></a>')
        html = html.replace('</header>', '<div class="bar">' + nav + '</div></header>')
    Path(argv[1]).write_text(html.replace('/*DATA*/', data), encoding='utf8')
