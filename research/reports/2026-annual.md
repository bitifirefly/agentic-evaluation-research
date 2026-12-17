# 从评测到持续保障：2026 智能体系统质量工程年度研究综述

*From Evaluation to Continuous Assurance: Agentic Systems Quality Engineering in 2026*

AER REVIEW · 002 | V1.0 | 发布 2026-12-17 | 覆盖 2026-01-01 — 2026-12-17

2026年的智能体质量研究正在由模型能力和任务成功率评测，扩展为对 Harness、工具、记忆、业务行为、多智能体协作与运行时约束的系统性质量保障。本报告基于AER截至12月17日的118项年度研究记录，梳理测试充分性、主动测试预言、故障归因与持续回归的技术进展，并提出面向2027年的可验证科研议程。

- 从结果评分到可验证行为：建立独立测试预言，检查真实环境状态与执行证据。
- 从单次任务到持续系统质量：覆盖 Harness、工具故障、记忆、协作和长期回归。
- 从故障发现到在线保障：连接诊断、受控干预、修复验证与运行时约束。

## 01 / 研究对象、范围与方法

Agentic Systems Quality Engineering（ASQE）是AER采用的工作性研究框架，并非已经形成统一标准的正式学科。研究对象是由基础模型、Harness（编排与执行控制层）、工具、记忆、业务规则、运行环境及用户组成的完整软件系统。Testing of Agents 是核心，Agent Evaluation 是测量基础；仅借助 Agent 测试传统软件的工作原则上不纳入。

年度样本按首次公开、正式出版或实质研究报告在2026年内的目录规则统计，早期预印本在2026年正式发表时计入本年，不重复计数。研究团队与引用影响力是独立的编辑筛选路径，并不意味着每篇研究均已获得普遍认可。

文献源于B01至B07-C2的分批检索，包括主要AI与软件工程会议、期刊、arXiv、研究机构主页和部分学术索引。本报告是基于固定目录的结构化叙述性综述，并非PRISMA系统综述；不将此前摘要级核查表述为本轮全文审阅或独立复现。

## 02 / 年度研究版图与证据结构

目录共119项，其中118项日期归属2026年，1项历史基础文献；跟踪55个团队及合作研究线，收录34项资源。主题使用多标签，因此计数不互斥。团队数量不等于独立实验室数量。

年度条目中，98项明确记录团队路径，7项记录引用影响力路径，13项沿用初始目录尚未补齐selection字段。16项有可追溯的间接引文快照，102项计数未知。引文来自PaperVerge转引OpenAlex，非实时直接查询，不能据此排列全部文献影响力。

评测科学、可靠性、测试预言与诊断在当前样本中占较多标签。测试生成、模糊测试及运行时验证数量较少，可能受检索词、机构选择、命名与发表周期影响，不能直接推出科研空白。28项仅有年份精度，本报告不绘制可能误导的逐月发表趋势。

| 主题 | 记录数 | 占年度样本 |
| --- | --- | --- |
| 评测科学 | 74 | 62.7% |
| 可靠性工程 | 54 | 45.8% |
| 测试预言 | 48 | 40.7% |
| 故障诊断 | 43 | 36.4% |
| 可测试性与覆盖 | 29 | 24.6% |
| 回归与持续质量保障 | 25 | 21.2% |
| 安全与信息安全 | 20 | 16.9% |
| 故障注入与模糊测试 | 17 | 14.4% |
| 运行时验证 | 17 | 14.4% |
| 自动化测试生成 | 11 | 9.3% |

[统计数据](../../docs/data/annual-2026.json) · [固定目录版本](https://github.com/bitifirefly/agentic-evaluation-research/blob/4c629fbb895c552c4ed466ad138b6f76e0ac9666/docs/data/catalog.json)

## 03 / 评测科学：从结果分数到可信测量

Princeton SAgE 的 Reliability 与 HAL 强调测量对象、配置及可复现运行协议；Log Analysis 指出仅有任务分数不足以判断基准效度。[1](https://proceedings.mlr.press/v306/rabanser26a.html)[2](https://arxiv.org/abs/2510.11977)[3](https://arxiv.org/abs/2605.08545) MAP 将视角移至实际生产，提示人工评价、工程配置及实际业务目标与公开榜单存在差异。[4](https://proceedings.mlr.press/v306/pan26a.html) 应先界定被测单位是模型、模型-Harness组合还是完整部署系统。

AgentSuite 与 Hardening Agent Benchmarks 把评测基础设施也作为被测对象，检查评分规则、环境及参考执行。[5](https://proceedings.mlr.press/v306/suh26a.html)[6](https://arxiv.org/abs/2606.08960) GAUGE 提醒主观满意度与客观任务成功可能产生分歧，Lost in Simulation 说明模拟用户也会引入测量偏差。[7](https://aclanthology.org/2026.emnlp-industry.190/)[8](https://aclanthology.org/2026.acl-long.2192/) 应分别报告结果、用户体验、过程质量、成本及风险，而非任意加权成通用总分。

方法论建议：固定模型、Harness、工具、环境版本；以任务为统计单位区分重复运行与独立样本；报告置信区间、评审一致性、失败分类和复现条件。采用配对实验而非直接拼接不同论文数值。基准修复还应验证合法解仍能通过。

## 04 / Harness、测试生成与故障模型

HarnessTester、Tangent 与 Model–Harness Boundary Bugs 从测试充分性、开发实践和真实缺陷出发，强调非确定性模型输出与确定性代码的交互是独立缺陷来源。[9](https://arxiv.org/abs/2610.04921)[10](https://research.ibm.com/publications/tangent-an-empirical-study-of-testing-practices-for-llm-based-agent-applications)[11](https://arxiv.org/abs/2607.15684) AgentBug-Smith 将真实 issue 转成可复现测试实例，α-Smith 将框架测试扩展到工作流组合。[12](https://arxiv.org/abs/2609.37864)[13](https://arxiv.org/abs/2612.20320) 核心问题是哪些覆盖准则能预测未知缺陷发现，而非只增加代码行覆盖。

SpecOps 组织真实环境测试的生成、准备、执行和验证；AgentEval 通过黑盒交互学习工作流与边界；AgenTest 从业务规则生成多轮场景；DIVERT 利用状态快照探索交互分支。[14](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/250/SpecOps-A-Fully-Automated-AI-Agent-Testing-Framework-in-Real-World-GUI-Environments)[15](https://arxiv.org/abs/2607.06873)[16](https://arxiv.org/abs/2610.28116)[17](https://aclanthology.org/2026.acl-industry.112/) 契约、工作流、真实缺陷与执行反馈可作为不同的生成种子，但学习出的现有行为不是正确规范。

FLARE、LogicHunter 与 AgentRobustBench 体现覆盖引导、语义缺陷检测及真实故障驱动的扰动测试；llmmas-otel 与 MCP-Injector 强调遥测及工具故障注入。[18](https://arxiv.org/abs/2604.05289)[19](https://arxiv.org/abs/2607.06195)[20](https://arxiv.org/abs/2605.11928)[21](https://conf.researchr.org/details/icst-2026/icst-2026-testing-tools-and-data-showcase/5/Observability-and-Fault-Injection-for-LLM-Based-Multi-Agent-Systems-in-Software-Engin)[22](https://neurips.cc/virtual/2026/poster/151564) 应区分环境故障、工具返回错误、状态错配、模型行为异常及框架错误；区分注入故障、自然缺陷、开发者确认及修复。

建议比较固定回归集、随机或模板生成、无反馈生成与覆盖引导生成，在等预算下衡量确认缺陷数、覆盖、重复缺陷率、误报及复现成本。探索性采样可发现罕见问题，但不直接估计生产故障率。

## 05 / 测试预言：从语言评审到主动证据

测试预言决定测试是否通过。对于正确解不唯一的Agent，仅用参考文本或单一LLM-as-a-Judge易忽略业务状态、权限与合法替代解。τ²-Bench 提供双控制、共享状态及程序化目标检查；AgentPex 从指令提取规则并检查轨迹。[23](https://proceedings.mlr.press/v306/barres26a.html)[24](https://www.microsoft.com/en-us/research/publication/willful-disobedience-automatically-detecting-failures-in-agentic-traces/)

LogicHunter 与 AJ-Bench 将裁判扩展为能够主动获取文档、代码、工具或环境证据的智能体；GAUGE 说明满意度评分可能偏离实际成功。[19](https://arxiv.org/abs/2607.06195)[25](https://aclanthology.org/2026.findings-acl.1269/)[7](https://aclanthology.org/2026.emnlp-industry.190/) 潜力在于以证据支持判断，而非以更强模型代替规则。裁判仍可能选择错误证据、改变环境或受不可信数据影响。

提出分层混合预言：L1确定性状态/工具契约，L2轨迹时序及权限规则，L3证据约束语义判定，L4独立人工复核。分别测量精确率、召回率、拒判、校准和成本；允许不确定，不强制二元结论。人工标注应盲于被测方法并保留争议案例。

## 06 / 可观测性、故障归因与修复回归

TraceElephant 强调完整输入与输出的重要性；Who&When Pro 和 AgenTracer 利用受控失败形成责任组件与步骤标签。[26](https://aclanthology.org/2026.acl-long.912/)[27](https://arxiv.org/abs/2607.09996)[28](https://arxiv.org/abs/2509.03312) 合成单故障数据可构建可控基准，但无法代替真实系统中的多因一果、异步失败和跨组件传播。

AgentRx、OAT 与 ErrorProbe 分别采用约束证据、成功轨迹偏离及主动诊断记忆；AgentForesight 将诊断扩展至运行中的轨迹前缀。[29](https://aclanthology.org/2026.findings-emnlp.598/)[30](https://arxiv.org/abs/2607.12747)[31](https://aclanthology.org/2026.findings-acl.98/)[32](https://arxiv.org/abs/2605.08715) 异常检测、关键步骤定位、因果归因、在线预警是不同任务，不宜直接比较各论文的F1。预警还应考虑正常自纠、延迟及误报。

DoVer 以干预重放检验故障解释；HarnessFix 将失败映射到 Harness 实现并提出补丁；PROBE 连接诊断与恢复。[33](https://arxiv.org/abs/2512.06749)[34](https://arxiv.org/abs/2606.06324)[35](https://arxiv.org/abs/2605.08717) 修复必须使目标缺陷不再出现并通过独立回归集，一次成功重跑不足以证明根因已解决。

建议统一可重放轨迹，记录组件版本、输入输出、状态前后差分、权限及时间关系；定义故障证据、诊断假设、干预与结果关系。分别报告定位、因果验证、实际恢复及新增回归。

## 07 / 运行时验证、监控与安全

AgentSpec 通过可执行约束语言控制动作，RefineAct 从任务生成前后置条件并验证动作。[36](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents)[37](https://doi.org/10.1145/3832783.3834409) 验证器位于执行边界，而非只依赖模型提示。TAP 探索形式化契约及守卫；VFM 尝试并行检查多条自然语言准则。[38](https://arxiv.org/abs/2612.19882)[39](https://arxiv.org/abs/2611.23074) 统计验证与形式化证明的保证强度不同。

Monitoring Monitorability、SLEIGHT-Bench 和 METR 12月研究将监控器作为独立被测对象。[40](https://proceedings.mlr.press/v306/guan26h.html)[41](https://arxiv.org/abs/2605.16626)[42](https://metr.org/blog/2026-12-15-monitorability/) 被测模型与监控模型共同演进不保证检测增长超过风险行为增长。需要测量正常行为误拦截、覆盖、延迟和风险处置结果。

部署前测试发现未知错误，运行时约束限制明确高风险动作，持续监测识别环境变化与质量退化。三层不可相互替代。验证规格正确性、相关动作拦截覆盖及状态读取可信度，保留人工确认与接管。安全实验仅在授权隔离环境进行。

## 08 / 长时任务、记忆、协作与真实用户

AMA-Bench、MemoryArena、CompAct-Bench 和 LOCA-bench 分别评价长程记忆、跨会话依赖、压缩后继续执行及上下文增长。[43](https://proceedings.mlr.press/v306/zhao26bs.html)[44](https://proceedings.mlr.press/v306/he26am.html)[45](https://arxiv.org/abs/2611.25673)[46](https://proceedings.mlr.press/v306/zeng26g.html) 状态保持、记忆冲突、更新正确性、重复操作及恢复比单次回忆准确率更直接关系系统质量。建议固定执行器和环境，对照压缩、更新及恢复前后的行为。

COOP²、ProtocolBench 与协作收益饱和研究强调通信及协作架构独立于单模型能力。[47](https://arxiv.org/abs/2603.00349)[48](https://proceedings.mlr.press/v306/du26l.html)[49](https://doi.org/10.1038/s42256-026-01268-y) 控制总预算并与单体架构比较，分别测量约束传播、角色一致性、消息成本、任务质量与故障隔离。增加智能体数量不必然提高可靠性。

Computer Agent Arena、CAR-bench 与 Lost in Simulation 提醒真实交互包括澄清、打断、拒绝不可行任务、控制及偏好差异。[50](https://openreview.net/forum?id=3x4SDbXbgl)[51](https://aclanthology.org/2026.acl-long.1886/)[8](https://aclanthology.org/2026.acl-long.2192/) 模拟用户适合扩充测试，但需要真人样本校准。SWE-Milestone 将持续开发中的依赖及错误积累转化为可测任务，[52](https://proceedings.mlr.press/v306/deng26d.html) 提醒不能从单个任务成功率外推长期质量。

## 09 / 研究团队与技术体系地图

地图按方法和研究对象划分代表性团队，不按引用量、学校排名或实力排序。每个团队可同时参与多个方向。表中选取现有跟踪目录的部分研究线，完整55个团队见首页团队目录；跨机构归属沿用原记录，本轮未重新核实全部作者单位。

综合上述研究，提出AER五层工作性架构：测量基础、组件与契约测试、业务与系统行为测试、故障诊断与修复回归、在线质量保障。可观测性、数据版本、测试预言与独立证据贯穿各层。此架构是编辑综合，不是现有标准，不代表工具已能无缝组合。

- 01 测量基础：效度、重复性、评测基础设施
- 02 组件与契约：Harness、工具、记忆、协议
- 03 系统行为测试：业务规则、测试生成、故障注入
- 04 诊断与回归：证据、干预、修复、持续回归
- 05 在线质量保障：运行时验证、监控、人工接管

| 研究方向 | 代表性跟踪团队（非排名） | 关注问题 |
| --- | --- | --- |
| 测量科学与可信基准 | [Princeton SAgE](https://sage.cs.princeton.edu/)；[UC Berkeley · RDI / AgentBeats](https://rdi.berkeley.edu/agentx-agentbeats)；[METR](https://metr.org/)；[Scale AI · Benchmark Integrity](https://arxiv.org/html/2609.34262v1) | 效度、重复性、评测协议与真实部署 |
| 软件工程与自动化测试 | [UIUC · Yiling Lou](https://yilinglou.github.io/publication.html)；[Tsinghua · Zhenpeng Chen](https://chenzhenpeng18.github.io/publication)；[Tulane · Hridesh Rajan / collaborators](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/83/AgentInspect-Diagnosing-Behavioral-Failures-in-Artificial-Intelligence-Agents)；[Purdue · Xiangyu Zhang / SpecOps](https://conf.researchr.org/profile/icse-2026/xiangyuzhang)；[IBM Research · AI for Code](https://research.ibm.com/publications/tangent-an-empirical-study-of-testing-practices-for-llm-based-agent-applications)；[University of Ottawa Nanda Lab / Lero · Lionel Briand](https://www.nanda-lab.ca/team/director)；[HKUST · CASTLE](https://cse.hkust.edu.hk/pg/research/projects/scc/castle/)；[Huazhong University of Science and Technology · Haoyu Wang / Yanjie Zhao](https://conf.researchr.org/track/issta-2026/issta-2026-research-papers)；[ECNU · Chengcheng Wan / collaborators](https://arxiv.org/html/2604.05289v1) | Harness、测试生成、业务规则、覆盖与主动裁判 |
| 诊断、混沌工程与修复 | [Microsoft Research · Agentic Systems](https://www.microsoft.com/en-us/research/publication/agentrx-diagnosing-ai-agent-failures-from-execution-trajectories/)；[ISCAS · Qing Wang / Junjie Wang](https://arxiv.org/html/2604.22708v1)；[TU Delft / JetBrains Research · Software Engineering](https://research.tudelft.nl/en/organisations/software-engineering/publications/)；[University of Luxembourg · SnT SEDAN / CHAOS-MAS](https://akiannillo.github.io/2026-10-27-CHAOS-MAS-funded/)；[UW–Madison · Sharon Li](https://pages.cs.wisc.edu/~sharonli/index.html)；[University of Toronto · Hans-Arno Jacobsen / AgentChaosBench](https://conf.researchr.org/details/ase-2026/trust-2026-papers/12/AgentChaosBench-Benchmarking-External-Fault-Detection-and-Localization-in-Agentic-Sy) | 可观测性、故障注入、因果归因、回归 |
| 运行时验证与安全 | [SMU · Chris Poskitt / Jun Sun](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents)；[University of Toronto / Vector Institute · Sheila McIlraith](https://vectorinstitute.ai/team/sheila-mcilraith/)；[ETH Zurich · SPY Lab](https://github.com/ethz-spylab)；[OpenAI · Monitorability research](https://openai.com/safety-alignment/monitorability-evals/)；[Anthropic · Alignment / Safeguards](https://alignment.anthropic.com/)；[Google Research · Agentic Security](https://research.google/people/107150/) | 规格执行、监控、权限与防护质量 |
| 记忆、协作与人机交互 | [UC San Diego · Jishen Zhao / AMA-Bench](https://arxiv.org/html/2602.22769v1)；[CMU · Carlee Joe-Wong / COOP²](https://happyeureka.github.io/coop2/)；[Stanford · SALT-NLP / Diyi Yang](https://sail.stanford.edu/blog/iclr-2026/)；[UC Irvine · Sameer Singh / Cohere](https://arxiv.org/html/2601.17087v1)；[Fudan / Tencent Hunyuan / Tsinghua SIGS · CompAct-Bench](https://arxiv.org/html/2611.25673v1)；[HKUST (Guangzhou) · Jia Li / EvoMemBench](https://arxiv.org/html/2605.18421v1) | 长期状态、压缩、协作、模拟用户效度 |

## 10 / 2027 科研议程：可证伪假设与最小实验

优先级按照问题明确性、可复现实验基础、与系统质量的直接关系及实际应用价值进行编辑判断，而非预测论文录用。每项研究先冻结数据、被测版本、对照方法及主要指标，保留独立测试任务、重复运行与不确定性分析。

优先推进可信测试预言与业务场景自动生成的结合，其次是因果归因及长期回归。这些问题既可形成独立科研贡献，也能服务第三方智能体测试。模型推理、批量运行、轻量评审及对照实验可基于GPU资源开展，规模取决于设计与资源条件。无需以构建庞大通用平台为科研起点。

| 研究方向 | 可证伪假设 | 实验与对照 | 指标 |
| --- | --- | --- | --- |
| P1 · 主动证据测试预言 | 主动获取状态与工具证据能否在等预算下减少误判？ | AJ-Bench、τ²-Bench；规则、静态LLM裁判、主动裁判 | 精确率、召回率、拒判、成本、跨域迁移 |
| P2 · 契约与覆盖引导业务测试 | 组合规格和分支探索能否发现更多经确认的真实缺陷？ | AgenTest、AgentEval、DIVERT；随机、模板、无反馈生成 | 独立缺陷数、覆盖、复现率、误报 |
| P3 · 反事实归因与修复验证 | 重放干预能否提高真实根因验证及修复成功率？ | Who&When Pro、DoVer、HarnessFix；直接日志分析 | 责任定位、反事实确认、恢复、回归 |
| P4 · 长时状态与上下文回归 | 压缩及记忆更新的状态契约能否预测后续失败？ | CompAct-Bench、AMA-Bench、SWE-Milestone；无压缩及常规压缩 | 状态一致性、任务保持、重复操作、成本 |
| P5 · 轻量监控与在线质量保障 | 分级验证能否在固定误报率下更早识别失败？ | AgentForesight、VFM、Monitoring Monitorability；规则、通用裁判 | 检测率、误报、延迟、正常任务效用 |

## 11 / 局限、结论与长期维护

样本存在机构、关键词、语言、索引与发表时间偏差，不能由标签数推断整个学界的发表规模、增长率或科研空白。119项记录含一项2025年基础文献，118项年度记录不全是首次在2026年公开的论文，其中含报告、预印本、工具及附属会议成果。发表类型沿用原目录，不能一律称为同行评议论文。

16项间接引用快照的底层更新时间未知，全目录103项缺失不等于零，直接数据库查询仍有缺口；13项年度记录的selection字段待补齐。部分会议状态仅由作者或机构记录支持，外部逐篇元数据、全文审核及独立复现尚未完成。AgenTracer-v2、ToolFuzz等候选保留待核。

研究截止12月17日，12月18日至31日须在实际日期之后补检。后续优先修正书目、补充直接引用、补查候选与复现关键论文，再形成年度终版。原季度综述继续保留。

中心判断：智能体评测正在向完整系统的质量工程演进。测试发现、独立裁判、可观测性、可验证诊断、修复回归及运行时保障应形成相互验证的技术链。真正有价值的研究不是仅增加评测分数，而是提供可重复、可审计、可解释的系统质量证据。

## 12 / 参考文献

正文引用52项代表性目录记录。

1. [Towards a Science of AI Agent Reliability](https://proceedings.mlr.press/v306/rabanser26a.html) — 2026-07 · ICML 2026
2. [Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation](https://arxiv.org/abs/2510.11977) — 2026 · ICLR 2026
3. [Log analysis is necessary for credible evaluation of AI agents](https://arxiv.org/abs/2605.08545) — 2026-05-08 · 预印本 / ICML 2026 Workshop
4. [Measuring Agents in Production](https://proceedings.mlr.press/v306/pan26a.html) — 2026-07 · ICML 2026
5. [AgentSuite: Toward More Reliable Agent Evaluation with a Component-Based Benchmark Auditing Pipeline](https://proceedings.mlr.press/v306/suh26a.html) — 2026-07 · ICML 2026
6. [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960) — 2026-06-08 · 预印本
7. [GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents](https://aclanthology.org/2026.emnlp-industry.190/) — 2026-10 · EMNLP 2026 Industry Track
8. [Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations](https://aclanthology.org/2026.acl-long.2192/) — 2026-07 · ACL 2026 Long Papers
9. [Complex Agents, Shallow Tests: Demystifying and Enhancing Test Adequacy of Agent Harness in the Wild](https://arxiv.org/abs/2610.04921) — 2026-10-04 · 预印本
10. [Tangent: An Empirical Study of Testing Practices for LLM-Based Agent Applications](https://research.ibm.com/publications/tangent-an-empirical-study-of-testing-practices-for-llm-based-agent-applications) — 2026-10-12 · ASE 2026
11. [Understanding Agent-Reactive Bugs at the Model-Harness Boundary: An Empirical Study of LLM Agent Issue Reports](https://arxiv.org/abs/2607.15684) — 2026-07-17 · 预印本
12. [AgentBug-Smith: Automatically Reproducing Real-World Harness Bugs in Agentic Systems](https://arxiv.org/abs/2609.37864) — 2026-09-29 · 预印本
13. [α-Smith: Workflow-Level Fuzzing for Agent Frameworks](https://arxiv.org/abs/2612.20320) — 2026-12-13 · 预印本
14. [SpecOps: A Fully Automated AI Agent Testing Framework in Real-World GUI Environments](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/250/SpecOps-A-Fully-Automated-AI-Agent-Testing-Framework-in-Real-World-GUI-Environments) — 2026-04 · ICSE 2026 Research Track
15. [Mining Workflow Graphs for Black-Box Boundary Testing of Conversational LLM Agents](https://arxiv.org/abs/2607.06873) — 2026-07-08 · 预印本
16. [AgenTest: Mining Business Rules to Test LLM Agents for Business Logic Bugs](https://arxiv.org/abs/2610.28116) — 2026-10-20 · 预印本
17. [Efficient Agent Evaluation via Diversity-Guided User Simulation](https://aclanthology.org/2026.acl-industry.112/) — 2026-07 · ACL 2026 Industry Track
18. [FLARE: Agentic Coverage-Guided Fuzzing for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2604.05289) — 2026-04-07 · 预印本
19. [LogicHunter: Testing LLM Agent Frameworks with an Agentic Oracle](https://arxiv.org/abs/2607.06195) — 2026-10 · ISSTA 2026
20. [AgentRobustBench: A Sim-to-Real Benchmark and Domain-Randomized RL Recipe for Tool-Use Agents](https://arxiv.org/abs/2605.11928) — 2026 · NeurIPS 2026（Evaluations & Datasets）
21. [Observability and Fault Injection for LLM-Based Multi-Agent Systems in Software Engineering](https://conf.researchr.org/details/icst-2026/icst-2026-testing-tools-and-data-showcase/5/Observability-and-Fault-Injection-for-LLM-Based-Multi-Agent-Systems-in-Software-Engin) — 2026-05 · ICST 2026 Testing Tools and Data Showcase
22. [The Scaling Paradox of Tool-Calling LLM Agents Under Realistic MCP Faults](https://neurips.cc/virtual/2026/poster/151564) — 2026 · NeurIPS 2026（作者确认接收）
23. [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://proceedings.mlr.press/v306/barres26a.html) — 2026-07 · ICML 2026
24. [Willful Disobedience: Automatically Detecting Failures in Agentic Traces](https://www.microsoft.com/en-us/research/publication/willful-disobedience-automatically-detecting-failures-in-agentic-traces/) — 2026-03 · CAIS 2026 Industry Spotlight
25. [AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation](https://aclanthology.org/2026.findings-acl.1269/) — 2026-07 · ACL 2026 Findings
26. [Seeing the Whole Elephant: A Benchmark for Failure Attribution in LLM-based Multi-Agent Systems](https://aclanthology.org/2026.acl-long.912/) — 2026-07 · ACL 2026 Long Papers
27. [Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?](https://arxiv.org/abs/2607.09996) — 2026 · NeurIPS 2026（作者发表记录）
28. [AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?](https://arxiv.org/abs/2509.03312) — 2026 · ICLR 2026（官方会议目录）
29. [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](https://aclanthology.org/2026.findings-emnlp.598/) — 2026-10 · EMNLP 2026 Findings
30. [Tracing Agentic Failure from the Flow of Success](https://arxiv.org/abs/2607.12747) — 2026 · NeurIPS 2026（微软研究院发表记录）
31. [Towards Self-Improving Error Diagnosis in Multi-Agent Systems](https://aclanthology.org/2026.findings-acl.98/) — 2026-07 · ACL 2026 Findings
32. [AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems](https://arxiv.org/abs/2605.08715) — 2026 · NeurIPS 2026（作者项目页）
33. [DoVer: Intervention-Driven Auto Debugging for LLM Multi-Agent Systems](https://arxiv.org/abs/2512.06749) — 2026 · ICLR 2026（Microsoft Research 发表记录）
34. [From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](https://arxiv.org/abs/2606.06324) — 2026-06-04 · 预印本
35. [Debugging the Debuggers: Failure-Anchored Structured Recovery for Software Engineering Agents](https://arxiv.org/abs/2605.08717) — 2026-05 · 预印本
36. [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents) — 2026-04 · ICSE 2026 Research Track
37. [RefineAct: Automatic Runtime Verification of LLM Agent Actions](https://doi.org/10.1145/3832783.3834409) — 2026-10 · ASE 2026 Research Papers；Distinguished Paper Award（作者记录）
38. [AI Agent Governance with Formal Verification](https://arxiv.org/abs/2612.19882) — 2026-12-12 · 预印本
39. [Runtime Verification of Multiple Natural Language Criteria for Agent Governance](https://arxiv.org/abs/2611.23074) — 2026 · NeurIPS 2026（Vector Institute 发表记录）
40. [Monitoring Monitorability](https://proceedings.mlr.press/v306/guan26h.html) — 2026-07 · ICML 2026
41. [SLEIGHT-Bench: A Benchmark of Evasion Attacks Against Agent Monitors](https://arxiv.org/abs/2605.16626) — 2026-05-15 · 预印本
42. [Measuring AI Abilities to Conceal and Detect Off Task Actions](https://metr.org/blog/2026-12-15-monitorability/) — 2026-12-15 · METR 研究报告
43. [AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications](https://proceedings.mlr.press/v306/zhao26bs.html) — 2026-07 · ICML 2026
44. [Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks](https://proceedings.mlr.press/v306/he26am.html) — 2026-07 · ICML 2026
45. [CompAct-Bench: A Benchmark for Working-Context Compaction in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.25673) — 2026-11-19 · 预印本
46. [LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://proceedings.mlr.press/v306/zeng26g.html) — 2026-07 · ICML 2026
47. [COOP²: Defining, Observing, and Repairing Cooperation in LLM Multi-Agent Systems](https://arxiv.org/abs/2603.00349) — 2026 · NeurIPS 2026 Evaluations and Datasets（作者项目页）
48. [ProtocolBench: Which LLM MultiAgent Protocol to Choose?](https://proceedings.mlr.press/v306/du26l.html) — 2026-07 · ICML 2026
49. [Capable language models can outgrow the benefits of collaboration](https://doi.org/10.1038/s42256-026-01268-y) — 2026-07-24 · Nature Machine Intelligence 8, 1157–1172
50. [Computer Agent Arena: Toward Human-Centric Evaluation and Analysis of Computer-Use Agents](https://openreview.net/forum?id=3x4SDbXbgl) — 2026 · ICLR 2026
51. [CAR-bench: Evaluating the Consistency and Limit-Awareness of LLM Agents under Real-World Uncertainty](https://aclanthology.org/2026.acl-long.1886/) — 2026-07 · ACL 2026 Long Papers；Outstanding Paper Award（项目记录）
52. [SWE-Milestone: Evaluating AI Agents on Continuous Software Evolution](https://proceedings.mlr.press/v306/deng26d.html) — 2026-07 · ICML 2026

[完整固定目录](https://github.com/bitifirefly/agentic-evaluation-research/blob/4c629fbb895c552c4ed466ad138b6f76e0ac9666/docs/data/catalog.json) · [批次检索记录](../2026/batches/) · [网站全文](https://aer.edustack.org/reviews/2026-annual.html)
