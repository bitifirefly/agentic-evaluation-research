"use strict";
const $=id=>document.getElementById(id);
function node(tag,text,cls){const n=document.createElement(tag);if(text!=null)n.textContent=text;if(cls)n.className=cls;return n;}
function link(title,url){const n=node("a",title);try{const u=new URL(url);if(u.protocol==="https:"){n.href=u.href;n.rel="noopener noreferrer";}}catch{}return n;}
function localLink(title,path){const n=node("a",title);n.href=path;return n;}
function tags(ids,map){const n=node("div",null,"tags");for(const id of ids||[])n.append(node("span",map.get(id)?.zh||id,"tag"));return n;}
function entry(title,url,note,meta,ids,map){const n=node("article",null,"entry");if(meta)n.append(node("div",meta,"meta"));const h=node("h3");h.append(link(title,url));n.append(h);if(note)n.append(node("p",note));if(ids?.length)n.append(tags(ids,map));return n;}
function fill(id,items,empty){const target=$(id);if(target)target.replaceChildren(...(items.length?items:[node("p",empty,"empty")]));}
function option(v,t){const n=node("option",t);n.value=v;return n;}
async function load(path){const r=await fetch(path,{cache:"no-cache"});if(!r.ok)throw new Error(path+" HTTP "+r.status);return r.json();}
const match=(obj,q)=>JSON.stringify(obj).toLowerCase().includes(q);
const count=n=>{if($("count"))$("count").textContent=n+" 项";};
const PAGE_SIZE=20;
function pager(listId,renderEntry,getItems,empty){
 let page=1;
 function render(reset=false){
  if(reset)page=1;
  const items=getItems(),pages=Math.max(1,Math.ceil(items.length/PAGE_SIZE));
  page=Math.min(Math.max(1,page),pages);count(items.length);
  fill(listId,items.slice((page-1)*PAGE_SIZE,page*PAGE_SIZE).map(renderEntry),empty);
  $("pagination").hidden=pages<=1;
  $("page-info").textContent="第 "+page+" / "+pages+" 页";
  $("prev-page").disabled=page===1;$("next-page").disabled=page===pages;
 }
 for(const [id,delta] of [["prev-page",-1],["next-page",1]])$(id).addEventListener("click",()=>{page+=delta;render();$(listId).scrollIntoView({block:"start"});});
 return render;
}
async function main(){
 const page=document.body.dataset.page;
 const d=await load("data/catalog.json"),topics=new Map(d.topics.map(t=>[t.id,t])),labs=new Map(d.labs.map(l=>[l.id,l]));
 if(page==="home"){
  $("updated").textContent="研究目录更新："+d.updated+" · 自动候选与正式条目独立管理";
  const items=[["papers",d.papers.length,"研究成果"],["labs",d.labs.length,"研究团队"],["topics",d.topics.length,"研究分类"],["resources",d.resources.length,"工具与资源"]];
  $("stats").replaceChildren(...items.map(([id,n,label])=>{const a=localLink("",id+".html");a.className="stat";a.append(node("strong",String(n)),node("span",label));return a;}));return;
 }
 const params=new URLSearchParams(location.search);
 if($("query"))$("query").value=params.get("q")||"";
 if($("topic")){for(const t of d.topics)$("topic").append(option(t.id,t.zh));if(topics.has(params.get("topic")))$("topic").value=params.get("topic");}
 if($("status")){const statuses=[...new Set(d.papers.map(p=>p.status))].sort();for(const s of statuses)$("status").append(option(s,s));if(statuses.includes(params.get("status")))$("status").value=params.get("status");}
 const q=()=>$("query")?.value.trim().toLowerCase()||"",topic=()=>$("topic")?.value||"",status=()=>$("status")?.value||"";
 let render=()=>{};
 if(page==="papers"){
  const list=()=>d.papers.filter(p=>(match(p,q())||p.labs.some(id=>match(labs.get(id)||{},q())))&&(!topic()||p.tags.includes(topic()))&&(!status()||p.status===status())).sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));
  render=pager("paper-list",p=>{const n=entry(p.title,p.url,p.note,p.date+" · "+p.status+" · 核查 "+p.checked,p.tags,topics);const c=p.selection?.citations;if(c&&Number.isInteger(c.count)&&c.source){const m=node("div",null,"meta");m.append(link("引用 "+c.count+"（"+c.database+"；查询 "+c.checked+"）",c.source));n.append(m);}return n;},list,"没有匹配的论文。");
 }else if(page==="labs"||page==="resources"){
  const isLab=page==="labs";
  render=()=>{const rows=d[page].filter(x=>match(x,q())&&(!topic()||x.tags.includes(topic())));count(rows.length);fill(isLab?"lab-list":"resource-list",rows.map(x=>entry(x.name,x.url,x.note,isLab?x.priority:"",x.tags,topics)),isLab?"没有匹配的团队。":"没有匹配的资源。");};
 }else if(page==="topics"){
  render=()=>{count(d.topics.length);fill("topic-list",d.topics.map(t=>{const n=node("article",null,"entry"),h=node("h3"),num=d.papers.filter(p=>p.tags.includes(t.id)).length;h.append(localLink(t.zh,"papers.html?topic="+encodeURIComponent(t.id)));n.append(node("div",t.en,"meta"),h,node("p",t.description),node("p",num+" 项关联研究 · 查看论文","meta"));return n;}),"暂无主题。");};
 }else if(page==="sources"){
  render=()=>{count(d.sources.length);fill("source-list",d.sources.map(s=>entry(s.name,s.url,s.note,s.mode==="auto"?"自动":"待人工/研究 Agent 核查",[],topics)),"暂无来源。");};
 }else if(page==="candidates"){
  const c=await load("data/candidates.json"),curated=new Set(d.papers.map(p=>p.arxiv).filter(Boolean)),rejected=new Set(c.rejected_ids);
  const candidates=c.items.filter(p=>!curated.has(p.arxiv)&&!rejected.has(p.arxiv));
  $("scan").textContent=c.last_successful_scan?"最近成功扫描（UTC）："+c.last_successful_scan:"尚未运行成功的自动扫描。";
  render=pager("candidate-list",x=>entry(x.title,x.url,x.authors.join(", "),x.published.slice(0,10)+" · arXiv · 待筛选",[],topics),()=>candidates.filter(x=>match(x,q())).sort((a,b)=>b.updated.localeCompare(a.updated)),"暂无匹配候选。");
 }
 for(const id of ["query","topic","status"])$(id)?.addEventListener("input",()=>render(true));
 render(true);
}
main().catch(e=>{if($("error"))$("error").textContent="研究数据加载失败："+e.message;});
