"""Frozen H1 retrospective. Run from any directory, --write to publish."""
from pathlib import Path
import hashlib, json, sys, re, itertools, collections

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
Q1 = HERE.parent/'2026-Q1'
months = [f'2026-{i:02}' for i in range(1,7)]
def read(path):
    return json.loads(path.read_text())
def dump(data):
    return json.dumps(data,ensure_ascii=False,indent=2)+'\n'
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
catalog = read(ROOT/'docs/data/catalog.json')
topics = {t['id']:t['zh'] for t in catalog['topics']}
known = {p['id'] for p in catalog['papers']}
papers, refs, files, decisions = {}, {}, {}, {}
aliases = set()
for month in months:
    folder = ROOT/'research/monthly'/month
    for path in [folder/f for f in ('screening.json','search-log.md','analysis.md','opportunities.md')]+[ROOT/f'research/reports/{month}-monthly.md']:
        files[str(path.relative_to(ROOT))]=digest(path)
    rows = read(folder/'screening.json')['records']
    decisions[month]=collections.Counter(r['decision'] for r in rows)
    for i,r in enumerate(rows):
        if r['decision'] not in ('L1','L2'):
            continue
        key=r['catalog_id']
        assert key in known and key not in papers and r['first_public_date'].startswith(month)
        for field in ('doi','arxiv'):
            if r.get(field):
                token=re.sub(r'v\d+$','',r[field].lower().strip().split('/')[-1]) if field=='arxiv' else r[field].lower().strip().removeprefix('https://doi.org/')
                assert (field,token) not in aliases, key
                aliases.add((field,token))
        assert set(r['topics'])<=topics.keys() and r['url'].startswith('https://')
        ev=next((e for e in r['evidence'] if e['level']=='full-text'),{})
        refs[key]=dict(index=i,month=month,level=r["decision"],locator=ev.get('note') or r.get('review_locator') or '原始来源摘要',source=ev.get('source') or r['url'],reason=r['reason'])
        papers[key]=dict(month=month,level=r['decision'],url=r['url'],title=r['title'],tags=r['topics'])
assert [sum(p['month']==m for p in papers.values()) for m in months]==[19,22,35,20,61,63]
assert {i for i,p in papers.items() if p['month']<months[3]}=={p['catalog_id'] for p in read(Q1/'snapshot.json')['papers']}

# Reproducible triage. Scores never decide whether a pair is retained.
families=['评测|判据|检查器|评分|裁判|评审','执行|任务|操作|轨迹','技能|工具|记忆|Skill','协作|多智能体|框架|委托','拦截|策略|授权|监控','诊断|归因|定位|修复','测试|覆盖|场景']
targets=['重复|一致性|稳定性','根因|归因|责任步骤','恢复|重试|回滚','约束|违规|许可','评分|判据|误判','覆盖|义务','副作用|终态|外部状态']
def hits(patterns,k):
    return {i for i,s in enumerate(patterns) if re.search(s,refs[k]['reason']+' '+papers[k]['title'],re.I)}
features={k:(set(p['tags']),hits(families,k),hits(targets,k)) for k,p in papers.items()}
buckets=collections.defaultdict(list)
seed='T01-Q2-20261220-v1'
for a,b in itertools.combinations(papers,2):
    m,n=papers[a]['month'],papers[b]['month']
    if n<months[3]:continue
    x,y,z=features[a];u,v,w=features[b]
    reason=('same-month' if m==n else 'tag-match' if x==u or (x&u and y&v) else 'family' if y&v else 'endpoint' if z&w else 'rest')
    buckets[(m,n,reason,bool(x&u))].append((a,b))
def sample(pairs):
    return min(pairs,key=lambda p:hashlib.sha256((seed+'|'.join(p)).encode()).hexdigest())
controls=[sample(v) for k,v in sorted(buckets.items()) if k[2]=='rest']
if '--sample' in sys.argv:
    for a,b in controls:print(a,b,refs[a]['reason'][:19],refs[b]['reason'][:19])
    sys.exit()
threads=read(Q1/'research-threads.json')['threads']
baseline=read(Q1/'paper-relations.json')['relations']
views=list(next(iter(threads.values()))['views'])
edges={rid:baseline[rid]['pair'] for t in threads.values() for rid in t['views']['problem']}
notes={}
for n,title,problem,progress,limit,test in [
 ('12','验收判据','判为成功的证据是否充分？','四月引入主动状态核查，五月比较判据和证据边界，六月检查绕过与证据路径。','参考标签、检查器和业务目标均可能有误。','固定轨迹，配对测量误放、误拒和证据不足。'),
 ('13','覆盖义务','测试执行了哪些应检行为？','五月按角色、授权和委托计数，六月按技能条件检查行为。','两种义务集合没有共同分母。','固定预算，在留出缺陷上验证覆盖提高是否增加检出。'),
 ('14','连续任务寿命','依赖前序结果的任务链能走多远？','五月观察连续交付，六月测首次失效前完成的轮数。','允许重试会改变寿命，未到达不等于失败。','报告首次失败、重试代价及截止时仍存活的任务。')]:
    threads['RT-Q2-'+n]=dict(title=title,problem=problem,progress=progress,limit=limit,next_question=test,views={v:[] for v in views},held=[])
updates={
'01':'四月从异常反查，五月给出可疑区间或读取内部信号，六月既有日志定位也有干预重放。共享 Who&When 的结果不重复计作独立验证。',
'02':'四月分解技能选择，五月配对追踪使用行为。六月改变组织方式，不能视为再次验证有无技能的差异。',
'03':'四月组件泄漏与六月恶意技能检测没有同一授权终点，暂不连线。',
'04':'四月的分支复用不算独立重复。五月关注顺序一致性与多次全通过，六月摘要层证据单列。剔除 SAgE 后仍能从三月连接五月。',
'05':'四月区分错误放行与错误阻止，六月同时测风险识别和任务级效果。',
'06':'四月跨日状态变动与五月观察时效可以对照。六月记忆恢复本身不足以证明后续动作正确。',
'07':'五月测信息送达，六月沟通博弈只在问题层对照，消息送达不代表正确使用。',
'08':'四月受控扰动、五月工具反馈变化及六月异常持续性提供不同压力条件。',
'09':'一季度原关系仍暂缓。四月规则策略与六月工具故障实验提供新证据，五月重试只作问题层对照。',
'10':'五月区间预测的对象是质量代理分数，不能直接替代任务正确概率。',
'11':'六月以沙箱状态核实损害。跨协议任务配对不能当作同一次运行的漏报率。'}
for k,t in threads.items():
    t['original']={x:t[x] for x in ('progress','limit','next_question')}
    t['update']=updates.get(k[-2:],'')
    if k.endswith('09'):
        t.update(limit='四月规则策略与六月模型的故障分布、预算及恢复分母不同。',next_question='在已提交但未收到回执的情况下，核对重试是否导致重复写入。')
for i,(n,a,b,mode,note) in enumerate(read(HERE/'relations.json'),1):
    t=next(t for k,t in threads.items() if k.endswith('-'+n))
    assert papers[a]['month']<papers[b]['month'] and papers[b]['month']>=months[3]
    assert [a,b] not in edges.values()
    rid=f'R-Q2-{i:03}'
    edges[rid]=[a,b]
    notes[rid]=note
    l1=all(papers[x]['level']=='L1' for x in (a,b))
    emp=mode=='empirical'
    if emp:assert all(refs[x]['locator'] for x in (a,b))
    for v,ok in dict(problem=True,L1=l1,empirical=emp,empirical_L1=emp and l1,empirical_without_SAgE=emp and 'reliability' not in (a,b)).items():
        if ok:t['views'][v].append(rid)
for k,t in threads.items():
    for prop in ('first_supported_month','by_month','state','held'):t.pop(prop,None)
def stats(ms,v):
    spans=[]
    for k,t in threads.items():
        r=[tuple(papers[x]['month'] for x in edges[i]) for i in t['views'][v]]
        spans.append((k,[tuple(sorted(pair)) for pair in r if set(pair)<=set(ms)]))
    return [sum(len(p) for k,p in spans),sum(bool(p) for k,p in spans),[k for k,p in spans if set(zip(ms,ms[1:]))<=set(p)]]
summary={w:{v:stats(ms,v) for v in views} for w,ms in [('Q1',months[:3]),('Q2',months[3:]),('H1',months)]}
assert summary['Q1']['empirical']==[16,9,['RT-C2-04']]
assert sum(map(len,buckets.values()))==len(papers)*(len(papers)-1)//2-2850
assert len(edges)==51 and summary['Q2']['empirical'][:2]==[18,9]
assert summary['Q2']['empirical'][2]==['RT-C1-01','RT-C3-08','RT-Q2-12']
assert not summary['H1']['empirical'][2]
for end in range(3,7):
    ids=[k for k,p in papers.items() if p['month']<=months[end-1]]
    full=set(itertools.combinations(ids,2))
    if end==3:
        rolling=full.copy()
    else:
        rolling.update(pair for key,pairs in buckets.items() if key[1]==months[end-1] for pair in pairs)
    assert rolling==full
print(summary)
print('cross',sum(papers[a]['month']<months[3]<=papers[b]['month'] for a,b in edges.values()))
print('endpoints',len(set(itertools.chain(*edges.values()))))
audit=dict(batch_id='T01-Q2-H1',schema_version='1',protocol_version='0.3',checked='2026-12-20',reviewer='AI-assisted retrospective, no independent adjudication',prior_batch='T01-F3',scope='frozen 2026-01 to 06, targeted relational review',limitations='no exhaustive edge search or replication; independence unknown',base='0377524e4891b0cc7b37012cb7526cba2feac68b',files=files,decisions=decisions,
           new_relations={rid:dict(pair=edges[rid],note=note,thread=next(k for k,t in threads.items() if rid in t['views']['problem']),views=[v for v in views if any(rid in t['views'][v] for t in threads.values())]) for rid,note in notes.items()},
           seed=seed,sample=controls,buckets={'/'.join(map(str,k)):len(v) for k,v in buckets.items()},
           summary=summary,records=refs)
for k in set(itertools.chain(*edges.values())):
    papers[k].update(locator=refs[k]['locator'],source=refs[k]['source'])
if '--write' in sys.argv:
    groups=[[m] for m in months[3:]]+[months[:3],months[3:],months]
    lines=['','|主题|4 月 20|5 月 61|6 月 63|Q1 76|Q2 144|H1 220|','|---|---:|---:|---:|---:|---:|---:|']
    for tag,name in topics.items():
        row=[]
        for ms in groups:
            rows=[p for p in papers.values() if p['month'] in ms]
            n=sum(tag in p['tags'] for p in rows)
            row.append(f'{n} ({n/len(rows):.1%})')
        lines.append('| '+name+' | '+' | '.join(row)+' |')
    report=HERE/'quarter-analysis.md'
    start,end=report.read_text().split('<!--counts-->')[::2]
    report.write_text(start+'<!--counts-->\n'+'\n'.join(lines)+'\n<!--counts-->'+end)
    (HERE/'audit.json').write_text(dump(audit))
    page=(HERE/'view.html').read_text()
    data=dict(months=months,papers=papers,threads=threads,edges=edges,topics=topics,notes=notes)
    assert page.count('/*DATA*/')==1
    (ROOT/'docs/trends.html').write_text(page.replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')))
