# Agentic Evaluation Research · 智能体评测研究观察站

An open research observatory for testing, evaluation, reliability and continuous assurance of agentic systems.

[研究网站](https://aer.edustack.org/) · [研究范围](research/SCOPE.md) · [跟踪方法](research/PROTOCOL.md) · [数据规范](research/DATA.md)

[三个月综述](https://aer.edustack.org/reviews/2026-12-17.html) · [Markdown 原文](research/reports/2026-12-17-quarterly.md)

[2026 年度综述 V1.0（截至12月17日）](https://aer.edustack.org/reviews/2026-annual.html) · [Markdown 原文](research/reports/2026-annual.md) · [统计快照](docs/data/annual-2026.json)

[2026年1月月度综述 V1.0（限定覆盖）](https://aer.edustack.org/reviews/2026-01-monthly.html) · [Markdown 原文](research/reports/2026-01-monthly.md) · [筛选记录](research/monthly/2026-01/screening.json)

[2026年2月月度综述 V1.0（限定覆盖）](https://aer.edustack.org/reviews/2026-02-monthly.html) · [Markdown 原文](research/reports/2026-02-monthly.md) · [筛选记录](research/monthly/2026-02/screening.json) · [科研机会](research/monthly/2026-02/opportunities.md)

[2026年3月月度综述 V1.0（限定覆盖，含第一季度初步纵向分析）](https://aer.edustack.org/reviews/2026-03-monthly.html) · [Markdown 原文](research/reports/2026-03-monthly.md) · [筛选记录](research/monthly/2026-03/screening.json) · [科研机会](research/monthly/2026-03/opportunities.md)

[2026年4月月度综述 V1.0（限定覆盖）](https://aer.edustack.org/reviews/2026-04-monthly.html) · [原文](research/reports/2026-04-monthly.md) · [筛选](research/monthly/2026-04/screening.json) · [机会](research/monthly/2026-04/opportunities.md) · [趋势交接](research/trends/2026-04/handoff.md)

[2026年5月月度综述 V1.0（限定覆盖）](https://aer.edustack.org/reviews/2026-05-monthly.html) · [原文](research/reports/2026-05-monthly.md) · [筛选](research/monthly/2026-05/screening.json) · [分析](research/monthly/2026-05/analysis.md) · [机会](research/monthly/2026-05/opportunities.md) · [当月数据交接](research/monthly/2026-05/handoff.json)

[2026年6月月度综述 V1.0（限定覆盖）](https://aer.edustack.org/reviews/2026-06-monthly.html) · [原文](research/reports/2026-06-monthly.md) · [筛选](research/monthly/2026-06/screening.json) · [分析](research/monthly/2026-06/analysis.md) · [机会](research/monthly/2026-06/opportunities.md)

M04-R3 · 2026-12-20。四月20篇（16 L1、4 L2），前四月96篇。冻结时目录188篇、55团队。后续部署核验见 Issue #1。

## 研究目标
以 **Testing of Agents** 为核心，研究智能体软件系统自身的质量，而非泛化收集使用 Agent 测试传统软件的论文。覆盖模型与 Harness 交互、业务行为、测试预言、可靠性、安全、诊断、回归及持续保障。以研究证据为基础，不做未经核查的排行榜或宣传。

## 研究与发布机制

固定公开月度和年度综述。季度复核与半年研判用于内部研究，深度专题随技术发展按需发表。科研趋势以 2026 年 1 月为起点，按月持续更新，跨年保留同一研究线索。

[机制定稿 V1.0](research/PROTOCOL.md#研究与发布机制-v10) · [月度协议](research/MONTHLY-PROTOCOL.md) · [纵向研究协议](research/trends/PROTOCOL.md)

## 网站导航
[研究综述](https://aer.edustack.org/reports.html) · [研究成果](https://aer.edustack.org/papers.html) · [研究团队](https://aer.edustack.org/labs.html) · [研究分类](https://aer.edustack.org/topics.html) · [工具与资源](https://aer.edustack.org/resources.html) · [待筛选成果](https://aer.edustack.org/candidates.html) · [检索来源](https://aer.edustack.org/sources.html)

首页仅展示重点综述、目录统计及栏目入口；年度综述优先展示并置于综述归档首位，其他综述按原有顺序归档。网站不提供本站 GitHub 仓库入口；外部学术来源和第三方工具链接不受影响。论文和候选每页20项；主题页可直接进入按主题筛选的论文目录。各栏目共享原有JSON数据，历史综述地址保持不变。

## 目录
- `docs/`：静态网站及公开数据；无需 Node 或外部 CDN。`docs/reviews/` 为独立研究综述页面。
- `docs/data/catalog.json`：正式收录的研究、团队、分类、工具与来源。
- `docs/data/candidates.json`：自动发现的待筛选 arXiv 候选（不是已审核研究）。
- `research/`：范围、跟踪协议、数据规范、报告与专题。
- `scripts/`：候选采集、数据验证、测试。
- `.github/workflows/`：自动验证、定期跟踪与 Pages 发布。

## 运行
Python 3.11+，仅标准库。
```sh
python -m unittest discover -s scripts -p 'test_*.py'
python scripts/validate.py
python -m http.server 8000 --directory docs
# 可选：联网收集最近 21 天的 arXiv 候选
python scripts/collect.py
```

## GitHub Pages
首次由仓库管理员进入 Settings → Pages → Build and deployment → Source，选择 **GitHub Actions**。之后运行 Actions → Research & Pages → Run workflow，或提交 main 触发。工作流每周一 03:17 UTC 自动采集，验证后持久化候选并部署网站。手动运行也会采集；push 仅验证并发布。若采集失败，保留已有数据，不发布空结果；检查 Actions 日志。若 Pages 未启用或仓库策略阻止 bot push，需要管理员处理。自动检索仅覆盖 arXiv；实验室官网与会议正式成果需按协议独立核查。

## 贡献
参见 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [AGENTS.md](AGENTS.md)。初始研究条目只核查公开摘要或官方页面，未做全文审稿或独立实验复现。第三方论文、代码和数据遵循各自许可证；仓库只保存必要书目信息、自撰解读和链接。
