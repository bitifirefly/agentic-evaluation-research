"use strict";
const $=id=>document.getElementById(id);
function node(tag,text,cls){const n=document.createElement(tag);if(text!=null)n.textContent=text;if(cls)n.className=cls;return n;}
function link(title,url){const n=node("a",title);try{const u=new URL(url);if(u.protocol==="https:"){n.href=u.href;n.rel="noopener noreferrer";}}catch{}return n;}
function tags(ids,map){const n=node("div",null,"tags");for(const id of ids||[])n.append(node("span",map.get(id)?.zh||id,"tag"));return n;}
function entry(title,url,note,meta,ids,map){const n=node("article",null,"entry");if(meta)n.append(node("div",meta,"meta"));const h=node("h3");h.append(link(title,url));n.append(h);if(note)n.append(node("p",note));if(ids?.length)n.append(tags(ids,map));return n;}
function fill(id,items,empty){$(id).replaceChildren(...(items.length?items:[node("p",empty,"empty")]));}
function option(v,t){const n=node("option",t);n.value=v;return n;}
async function load(path){const r=await fetch(path,{cache:"no-cache"});if(!r.ok)throw new Error(path+" HTTP "+r.status);return r.json();}
async function main(){const [d,c]=await Promise.all([load("data/catalog.json"),load("data/candidates.json")]);const topics=new Map(d.topics.map(t=>[t.id,t]));const curated=new Set(d.papers.map(p=>p.arxiv).filter(Boolean));const rejected=new Set(c.rejected_ids);const candidates=c.items.filter(p=>!curated.has(p.arxiv)&&!rejected.has(p.arxiv));$("updated").textContent="研究目录更新："+d.updated+" · 自动候选与正式条目独立管理";for(const [value,label] of [[d.papers.length,"正式研究条目"],[d.labs.length,"跟踪团队"],[d.topics.length,"研究主题"],[candidates.length,"待筛选候选"]]){const n=node("div",null,"stat");n.append(node("strong",String(value)),node("span",label));$("stats").append(n);}
for(const t of d.topics)$("topic").append(option(t.id,t.zh));for(const s of [...new Set(d.papers.map(p=>p.status))].sort())$("status").append(option(s,s));
const match=(obj,q)=>JSON.stringify(obj).toLowerCase().includes(q);
function render(){const q=$("query").value.trim().toLowerCase(),topic=$("topic").value,status=$("status").value;const filtered=d.papers.filter(p=>match(p,q)&&(!topic||p.tags.includes(topic))&&(!status||p.status===status)).sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));$("count").textContent=filtered.length+" 项";fill("paper-list",filtered.map(p=>{const n=entry(p.title,p.url,p.note,p.date+" · "+p.status+" · 核查 "+p.checked,p.tags,topics);const c=p.selection?.citations;if(c&&Number.isInteger(c.count)&&c.source){const m=node("div",null,"meta");m.append(link("引用 "+c.count+"（"+c.database+"；查询 "+c.checked+"）",c.source));n.append(m);}return n;}),"没有匹配的论文。");
fill("lab-list",d.labs.filter(x=>match(x,q)&&(!topic||x.tags.includes(topic))).map(x=>entry(x.name,x.url,x.note,x.priority,x.tags,topics)),"没有匹配的团队。");
fill("resource-list",d.resources.filter(x=>match(x,q)&&(!topic||x.tags.includes(topic))).map(x=>entry(x.name,x.url,x.note,"",x.tags,topics)),"没有匹配的资源。");
const available=candidates.filter(x=>match(x,q)).sort((a,b)=>b.updated.localeCompare(a.updated));fill("candidate-list",available.map(x=>entry(x.title,x.url,x.authors.join(", "),x.published.slice(0,10)+" · arXiv · 待筛选",[],topics)),"暂无匹配候选。主题和发表状态筛选仅用于已分类的正式目录。");}
for(const id of ["query","topic","status"])$(id).addEventListener("input",render);
fill("topic-list",d.topics.map(t=>{const n=node("article",null,"entry");const h=node("h3");const b=node("button",t.zh,"topic-button");b.type="button";b.onclick=()=>{$("topic").value=t.id;render();$("papers").scrollIntoView();};h.append(b);n.append(node("div",t.en,"meta"),h,node("p",t.description));return n;}),"暂无主题。");
$("scan").textContent=c.last_successful_scan?"最近成功扫描（UTC）："+c.last_successful_scan:"尚未运行成功的自动扫描。";
fill("source-list",d.sources.map(s=>entry(s.name,s.url,s.note,s.mode==="auto"?"自动":"待人工/研究 Agent 核查",[],topics)),"暂无来源。");render();}
main().catch(e=>{$("error").textContent="研究数据加载失败："+e.message;});
