# 数据规范 v1

公开数据：docs/data/catalog.json 和 candidates.json。
catalog 包含 version、updated（目录内容更新日期）、topics、labs、papers、resources、sources。
- topics: id, en, zh, description。
- labs: id, name, url, priority, note, tags。
- papers: id, title, date（YYYY / YYYY-MM / YYYY-MM-DD，按来源精度；预印本使用首发日，正式论文使用出版时间）, status, url, note（原创中文摘要）, tags, labs（关联 ID）, arxiv（不含版本号；未知留空）, checked（核查日）, evidence。
- resources: name, url, note, tags。
- sources: id, name, url, mode(auto/manual), note。
- candidates: version, last_successful_scan（UTC 日期时间或 null）, rejected_ids（不含版本号）, items。每条包含 arxiv, title, published, updated, authors, url, discovered。
- 所有链接使用 HTTPS；候选数据为非可信输入，前端只作为文本渲染。正式条目和候选通过 arxiv ID 去重显示。编辑正式条目时，应同时检查 DOI/标题别名；候选不代表发表或研究质量。

若无新候选，仍记录成功检索时间。若任何 API 请求失败，不替换原文件。自动扫描是关键词启发式发现，不是系统综述检索，不保证召回率。

## 年度扩充可选字段（兼容 v1）
论文条目的 `selection` 对象记录 `route`（research-team 或 citation-impact）、`team`（可确认研究团队/机构）、`source`（收录依据 HTTPS URL）、`citations`（未核查为 null；如已核查则为含数据库、计数、查询日及可选同年同主题分位的对象）。历史条目暂可无此字段，逐批补全。不把 null 当作零。

### 引用快照补充规范
`selection.citations` 非空时保存 `database`、非负整数 `count`、查询日 `checked`、来源 `source`（HTTPS）、访问方式 `access`、限制 `note`。`secondary-index` 表示间接学术索引快照，不能当作实时或直接数据库数据；页面显示来源及查询日。未知保持 null 或省略，不能作为零。未经验证不得计算领域分位。
