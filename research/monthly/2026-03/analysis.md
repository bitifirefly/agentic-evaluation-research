# M03-A · 初步分析（待M03-C核查）

基于摘要与目录的研究线索，不代表全文审查、独立复现、正式月度样本或学界新增方法。

| 既有纵向主线 | 三月存量候选及待检验问题 |
|---|---|
| 独立业务状态与轨迹Oracle | [AgentPex](https://arxiv.org/abs/2603.23806) 从指令中抽取行为约束；[SWE-ABS](https://arxiv.org/abs/2603.00520) 检验原基准的错误放行；[RewardHackingAgents](https://arxiv.org/abs/2603.11337) 将评分完整性作为目标。需区分结果正确、过程合规及评分基础设施自身可信。 |
| 组件与真实环境测试 | [SpecOps](https://arxiv.org/abs/2603.10268) 测试真实GUI系统；[ResearchEnvBench](https://arxiv.org/abs/2603.06739) 执行环境成功判据具有方法参考价值，但仍需核清范围。Skill版本和记忆一致性本批未充分检索。 |
| 故障诊断与修复 | [AgentFixer](https://arxiv.org/abs/2603.29848) 结合检测、根因和改进；[EmCoop/COOP²](https://arxiv.org/abs/2603.00349v1) 从合作约束出发，后续版本修复不可倒填。需比较真实干预、定位准确与修复回归。 |
| 长时执行与持续保障 | [EvoClaw/SWE-Milestone](https://arxiv.org/abs/2603.13428v1) 将连续需求演进与错误累积纳入评测；[METR时间跨度说明](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/) 提供指标敏感性背景。检验隔离任务与连续任务口径差异。 |
| 安全与正常效用 | [公开竞赛研究](https://arxiv.org/abs/2603.15714) 和RewardHackingAgents提供独立可观测结果及评价完整性线索；竞赛分布与现实发生率不同。仅研究测量与防御，不记录攻击载荷。 |

[METR维护者审查说明](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) 可作为SWE-ABS的互补研究背景，前者观察人工可合并性，后者增强自动判据；两者样本并不相同，不能直接比较比例。

目前不据数量推断真实学界增长；暂不登记正式科研机会或判断学术空白，待补检及全文核查后基于限定样本形成可证伪假设。下一检查点M03-B1。


## M03-B1 · 方法线索（摘要初筛，待C核验）

| 主线 | 代表新增研究 | 研究问题（待验证） |
|---|---|---|
| 测试覆盖及生成 | [SafeAudit](https://arxiv.org/abs/2603.18245)、[AgentAssay](https://arxiv.org/abs/2603.02601) | 是否能把工作流覆盖、业务约束覆盖与确认缺陷发现率关联，按相同预算检验组合覆盖增益？安全任务不能直接推广至一般业务故障。 |
| 测试预言及判据效度 | [PAE](https://arxiv.org/abs/2603.03116)、[AgentProcessBench](https://arxiv.org/abs/2603.14465)、[Cloud-OpsBench](https://arxiv.org/abs/2603.00468) | 独立状态、过程约束和步骤标注联合判据能否发现结果评分漏报，同时避免误拒合法替代路径？ |
| Skill组件保障 | [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401v1)、[SkillTester](https://arxiv.org/abs/2603.28815) | 同任务、同环境配对与版本回归的实际效度，功能和安全判据、成本应分开。 |
| 故障诊断及回归 | [MP-Bench](https://arxiv.org/abs/2603.25001)、[EAGER](https://arxiv.org/abs/2603.21522)、[AgentTrace](https://arxiv.org/abs/2603.14688)、[TRAJEVAL](https://arxiv.org/abs/2603.24631) | 多解根因真值、轨迹表征与真实修复复测之间的关系；诊断准确并不自动等于修复有效。 |
| 长时可靠性与回归 | [Beyond pass@1](https://arxiv.org/abs/2603.29231)、[Efficient Benchmarking](https://arxiv.org/abs/2603.23749)、[AgentAssay](https://arxiv.org/abs/2603.02601) | 按任务时长、脚手架、运行次数区分可靠性与排名保真；低成本筛查不能替代完整发布门禁。 |
| 运行时条件与安全 | [Solver-Aided Verification](https://arxiv.org/abs/2603.20449)、[Trace-Based Assurance](https://arxiv.org/abs/2603.18096)、[Tool Affordance](https://arxiv.org/abs/2603.20320) | 可执行约束与实际副作用的联合观察，以及策略翻译、误阻断、覆盖外行为问题。 |

本批优先级按方法与Testing of Agents的直接性排序，不以论文作者单位、摘要报告的增益或检索排名代替质量筛选。记忆候选主要集中于会话／个性化及架构改进，跨会话实际行动的独立测试证据仍需定向补检。所有科研问题仅为初步假设，未核新颖性、实验可行性、商务需求或产品差异化。无独立复现。


## M03-B2 · 会议和团队线索的补充分析（待C）

- **业务知识、流程与独立状态联合Oracle**：[τ-Knowledge](https://arxiv.org/abs/2603.04370) 将非结构化知识与工具输出合并至可验证的业务状态，区别于单独检索质量或单轮工具调用。可设计同一任务下知识正确但动作错误、动作正确但政策冲突的分层测试；C核查可替代合法轨迹及重复试验。
- **校准与主动补证**：[GLEAN](https://arxiv.org/abs/2603.02798) 从领域规则到逐步证据、置信度与主动补证的机制，对独立业务预言有潜在价值；作者报告来自临床语境，不能直接外推到通用Agent或视为独立验证。可研究用业务规则不确定性驱动测试预算分配和拒判机制。
- **异构验证器与长时工作流**：[Vision2Web](https://arxiv.org/abs/2603.26648) 用GUI执行及视觉评价联合检查分层软件开发任务。C核查合并判据、自动评分与人工一致性及合法实现变体；与SpecOps区分：前者对编码Agent产出评测，后者测试Agent行为。
- **多Agent协作活性／一致性**：[Can AI Agents Agree?](https://arxiv.org/abs/2603.01213) 在受控通信与异常成员环境下测试一致性、活性，提供与COOP²及故障归因候选对照的线索。可研究不依赖主观LLM评分的协议不变量、停止条件和恢复指标，不能把单一模拟结果泛化至开放环境。
- [AsgardBench](https://arxiv.org/abs/2603.15888) 的可控状态变化、条件分支和反馈隔离，以及[自组织协作对比](https://arxiv.org/abs/2603.28990)的架构变量控制，可作为边界方法，待确定其是否贡献测试科学而非能力优化。

记忆—行动一致性与非安全故障注入仍缺乏充分检索覆盖；ICML/会议横向回溯发现多项方法较早首公开线索，不能以正式发表月份替代研究出现月。此批不登记已确认学术空白或商业价值，不提前发布主题趋势。
