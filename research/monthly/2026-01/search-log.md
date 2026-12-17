# M01-A · 2026-01 初始检索记录

核查日期：2026-12-17。目录基线 blob `5beb3cb47735ae71df1ed18a61540b6a807d440b`。范围：首次公开于2026年1月（UTC）的智能体系统质量工程研究。无数量目标。当前仅初始发现，不是完整系统检索。

## 存量线索（6条）

- agentic-confidence — arXiv 2601.15778；目录日期2026-07。
- structural-testing-industry — arXiv 2601.18827；目录日期2026-01-25。
- lost-in-simulation — arXiv 2601.17087；目录日期2026-07。
- metr-time-horizon-11 — https://metr.org/blog/2026-01-29-time-horizon-1-1/；目录日期2026-01-29。
- cooperbench — arXiv 2601.13295；目录日期2026-01-19。
- agentic-uq — arXiv 2601.15703；目录日期2026-10。

均待首次公开时间及相关性复核。

## 初始补充检索

通用网页搜索，实际查询：

- `LLM agent evaluation testing reliability benchmark January 2026 arxiv agentic systems after:2025-12-31 before:2026-02-01`
- `LLM agents failure diagnosis fault injection safety verification testing January 2026 arxiv after:2025-12-31 before:2026-02-01`

发现以下4条未见于目录的候选；日期为搜索结果所示 arXiv 提交日，尚未核验首次公开日，摘要级初筛，非正式纳入：

| 候选 | 来源 | 提交日线索 | 相关性 |
|---|---|---|---|
| MAESTRO | https://arxiv.org/abs/2601.00481 | 2026-01-01 | 多智能体执行观测与可靠性 |
| ReliabilityBench | https://arxiv.org/abs/2601.06112 | 2026-01-03 | 重复执行、扰动、故障注入 |
| When Agents Fail to Act | https://arxiv.org/abs/2601.16280 | 2026-01-22 | 工具调用故障诊断 |
| Beyond Perfect APIs | https://arxiv.org/abs/2601.00268 | 2026-01-01 | API复杂性及工具调用测试 |

另发现2026-09发表的综述 https://link.springer.com/article/10.1007/s10462-026-11678-4 ，作为后续检索方法参考，不计入1月样本。

## 限制与下一步

搜索引擎未提供完整命中数和分页覆盖；未完成 arXiv API、OpenReview、会议论文集、机构来源系统检索。上述10条是候选线索而非月度总量。待核查原始来源、去重、分级、建立 screening.json 及校验，再发布综述。未改正式目录、网站或年度综述。

## M01-A4 · S00基线后的原始来源核验（2026-12-17）

直接打开上述四个arXiv页面，确认标题、v1提交日和摘要；另打开 https://arxiv.org/abs/2601.06663 确认 SafePro: Evaluating the Safety of Professional-Level AI Agents，v1提交2026-01-10。累计6条存量线索及5条新增候选。提交日不等同公开公告日，首次公开日期仍待核实。

MAESTRO：作者PDF https://vaastavanand.com/assets/pdf/ma2026maestro.pdf 确认北航、KAUST、MPI-SWS等合作；主分类cs.NI，后续检索应覆盖该分类。Beyond Perfect APIs：arXiv作者单位列出Amazon、KAIST、Pittsburgh、UIUC。ReliabilityBench：单作者，机构与正式发表待核验。When Agents Fail to Act：arXiv作者备注ICAIBD接收，未独立确认。SafePro：专业任务安全，待核验多步骤执行范围。

全文审查优先级P1：MAESTRO、Beyond Perfect APIs、ReliabilityBench；P2：When Agents Fail to Act、SafePro。全部仍为候选，不计入正式目录或趋势分母。

本轮开放查询：`January 2026 arxiv LLM agent evaluation testing reliability benchmark Stanford Princeton Microsoft METR SafePro`；`site:arxiv.org/abs/2601 agent benchmark evaluation failure testing January 2026 agentic APEX agents`。未发现额外可确认的1月候选；搜索结果含非1月论文，不计入。未完成固定机构逐站检查、API分页或会议系统检索，不得声称覆盖完整。

## M01-A5 · 重点机构关键词补充检索

2026-12-17 查询：`January 2026 arxiv agent evaluation testing reliability benchmark Princeton Stanford CMU Microsoft OpenAI Anthropic Google METR after:2025-12-31 before:2026-02-01`。这是通用搜索，不是八家机构逐站完整检查。

新增候选 AEMA: Verifiable Evaluation Framework for Trustworthy and Controlled Agentic LLM Systems，https://arxiv.org/abs/2601.11903，提交日2026-01-17。摘要描述多步骤评测、过程审计、人类监督及企业模拟工作流。机构、首次公开日期、正式发表、实验质量待核查。另返回已有MAESTRO和When Agents Fail to Act。累计12条候选线索（6存量、6新增），非正式统计。未执行全文审查或测试。

## M01-A6 · 软件工程与测试专项网页检索

2026-12-17 查询：`arxiv January 2026 LLM agent testing software engineering test adequacy fault diagnosis agent evaluation site:arxiv.org/abs/2601`。新增线索 Agentic Rubrics as Contextual Verifiers for SWE Agents，https://arxiv.org/abs/2601.04171，二级索引 https://www.alphaxiv.org/en/abs/2601.04171 显示1月7日提交；上下文验证准则，L2候选，需原始来源及范围核验。若仅为提升代码生成性能则排除。重复发现结构化测试论文、AEMA、MAESTRO、ReliabilityBench。ReliabilityBench 二级索引 https://mlsanity.com/paper/2601.06112 显示51次引用，2026-12-17观察，非直接引文数据库核验。AgentSuite 正式论文集 https://proceedings.mlr.press/v306/suh26a.html 为7月，首次公开日期待核验，不新增1月计数。未完成会议逐站检查或全文审查，未运行测试。

## M01-A7 · 原始来源与会议线索复核

2026-12-17 实际查询：`January 2026 agent evaluation testing benchmark OpenReview ICLR agent reliability arxiv January 2026`；`AgentSuite Suh component based benchmark auditing pipeline arxiv first preprint`。

- Agentic Rubrics https://arxiv.org/abs/2601.04171 原始摘要及v1提交2026-01-07已核验；研究主要验证代码补丁，是否符合Testing of Agents范围待全文判断，不自动纳入。
- AEMA https://arxiv.org/abs/2601.11903 原始摘要及v1提交2026-01-17已核验；作者备注AAAI 2026 W51 workshop，非主会证据，独立会议核验待完成。
- AgentSuite https://proceedings.mlr.press/v306/suh26a.html 确认ICML正式论文集7月；作者项目 https://github.com/Agent-Suite/AgentSuite 指向 https://openreview.net/forum?id=2Exmr1eIKZ ，访问遭浏览器验证阻断，首次公开日期未知，不归入1月。
- ResearchGym 2602.15112、Towards a Science of AI Agent Reliability 2602.16666 的arXiv提交为2月，留作后续月份线索，不计入1月。

本轮无新增1月候选，仍为13条线索（6存量、7新增）。未完成完整会议检索、首次公开日期核验或全文筛选。此前候选记录不等同正式纳入。未运行测试；下一步优先逐条核验并建立筛选表，而非重复泛化搜索。

## M01-B · 质量初筛（2026-12-17）

已建立 [screening.json](screening.json)，覆盖13条原始线索。10篇拟纳入（4存量、6新增），其中8篇优先精读，2篇直接相关；另外1篇外围、1项基准更新事件、1篇时间冲突待核。全部拟纳入仍为 pending，不是正式月度样本。原始摘要、正式会议页与重点全文章节的具体出处见筛选记录。结构化测试作者新版报告2025 IEEE BigData正式论文，IEEE/Crossref访问失败；AEMA v1 HTML日期存在矛盾，暂不确定首次公开时间。METR更新单列，不计新增论文。现有6项单元测试及validate.py均通过；目录未变（119条）。下一步先对10篇落实首次公开月份、对8篇重点全文核查与拟纳入目录映射，补检正式会议及机构来源；切勿以提交日期代替公告日期或以局部命中作为完整月度计数。待证据及校验完备后发布限定覆盖月报。

## M01-C1 · 日期与正式收录（2026-12-17）

按arXiv官方可用性规则，2601编号证实1月首次公告，月精度，不把提交日当公开日。10篇目前最早可证实1月公开、直接相关且原始来源核验的研究正式纳入L2；其中6篇为新增目录记录、4篇为存量归月。保留更早跨平台公开记录的追溯可能。正式目录119→125，年度V1.0不变。基准更新、外围、2025出版冲突分别单列。具体证据与限制见 screening.json 与 analysis.md。新增6篇的正式版、Workshop、预印本分类已记录。现有6项测试、validate.py及本批跨文件校验通过。下一步：重点全文核查与AAAI Workshop等补检；月报未发布。

## M01-C2 · Workshop与重点版本补检（2026-12-17）

实际查核AAAI Trustworthy Agentic AI Workshop官方目录局部（125–219、201–289、333–416行）、PDF 17/19/22，精确标题搜索Beyond Success Rate、Certifying LLM Agent Risks、TrustBench、Internal Representations、Stochasticity、Evaluating Control Protocols、Gaming the Judge、Replayable Financial Agents；另查IEEE BigData 2025官方录取表与原始出版线索。搜索日期过滤并非公开日期证明；Workshop仅部分覆盖，OpenReview较早公开时间未全面核查。新增6篇，目录125→131，一月纳入16篇（L1 1、L2 15），两篇先于2026年首次公开的Workshop发表事件单独记录。DFAH全文重点核查为10月v4，初版与后续证据分开。未独立复现。详细见 screening.json、analysis.md。

提交前6项单元测试、validate.py通过（131 papers,55 groups,0 candidates）；一次性跨文件校验通过（21记录、16唯一纳入、日期/ID/主题匹配、L1证据来源存在）。未加入CI。


## M01-C3 · 最后一批限定补检（2026-12-17）

查核9个剩余优先标题（详见screening.json）、官方Workshop PDF 25/47/73、arXiv 2601.00516、2601.09292、2602.10133、2412.14470、2512.21354、2511.20067、2512.02445。以精确标题另查IntentGuard、AgentTrace、Trajectory Guard在2026年前的记录，未获得可独立确认的更早公开日期；OpenReview验证阻断，搜索过滤非穷尽。新增3篇正式目录（19篇1月L1/L2）、1篇L3、5项排除。累计30条筛选记录、134条正式目录。定向会议查询及失败见screening.json，其中PMLR AgentSuite等结果不直接作1月归属；NeurIPS robots阻断，ICSE/ISSTA/FSE/ASE/ICST与ICLR未完成逐库扫描。未来需继续补完MCP可靠性理论等其他标题、机构、会议扫描及OpenReview历史日期，但第一版月报冻结上述有限样本；不把未查当零。年度V1.0不变。
