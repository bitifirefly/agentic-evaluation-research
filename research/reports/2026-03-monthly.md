# 从任务成功到系统质量证据：2026年3月智能体系统质量工程研究综述

From Task Success to System Quality Evidence: March 2026 Agentic Systems Quality Engineering Review

AER REVIEW 005 · 2026-12-18 · 月度限定覆盖版 V1.0 · UTC 2026-03-01—03-31 · 样本依据提交 `d6b622b73a537b053ad54b6e086b2e99d8250a4f`

基于35篇归属2026年3月首次可核实公开月份的研究，梳理独立业务状态与轨迹预言、测试充分性、组件与长时可靠性、因果诊断及运行时保障。三月样本提示，应将测试判据本身纳入质量验证，并以可复位环境、受控干预和连续回归建立系统质量证据。附第一季度76篇限定样本的主题结构与纵向方法分析，不代表全领域发表总量或增长趋势。

## 1. 执行摘要

本期聚焦 Testing of Agents：模型、Harness、工具、记忆、业务环境与协作系统自身的质量。148条存量逐项分流，开放与定向补检共形成59条详细筛选；正式纳入35篇（L1 28、L2 7），外围14、排除9、月份待核1。35篇中8篇既有目录研究、27篇新增目录；总库175篇、跟踪55个团队。L1为核心贡献且重点全文核查，L2为直接相关原始来源核查（部分也读过全文但实证有限），不是独立复现等级。

本期三个编辑判断：其一，质量测试不仅检查结果，也需检查流程、状态、副作用和测试预言自身的可信性；其二，组件测试应基于可复位环境与版本化配对实验，分别观察技能、记忆及Harness对业务状态的影响；其三，覆盖引导生成、因果诊断、运行时验证和统计回归可构成连续保障链条，但目前未有本项目独立实验验证该联合方案。

## 2. 研究全景

主题沿用十个定义，按各月唯一L1/L2记录的多标签统计，各列占比之和可超100%。季度列为三月样本计数之和除以76，仅是描述性合并结构，并非可比覆盖条件下的滚动趋势指标（正式环比及滚动趋势NA）。

| 主题 | 1月（19） | 2月（22） | 3月（35） | 季度限定样本（76） |
| --- | ---: | ---: | ---: | ---: |
| 评测科学 | 8（42.1%） | 13（59.1%） | 24（68.6%） | 45（59.2%） |
| 可测试性与覆盖 | 4（21.1%） | 9（40.9%） | 14（40.0%） | 27（35.5%） |
| 自动化测试生成 | 1（5.3%） | 1（4.5%） | 5（14.3%） | 7（9.2%） |
| 测试预言 | 8（42.1%） | 11（50.0%） | 21（60.0%） | 40（52.6%） |
| 可靠性工程 | 15（78.9%） | 12（54.5%） | 17（48.6%） | 44（57.9%） |
| 故障注入与模糊测试 | 2（10.5%） | 3（13.6%） | 6（17.1%） | 11（14.5%） |
| 故障诊断 | 11（57.9%） | 7（31.8%） | 14（40.0%） | 32（42.1%） |
| 运行时验证 | 6（31.6%） | 5（22.7%） | 8（22.9%） | 19（25.0%） |
| 安全与信息安全 | 4（21.1%） | 8（36.4%） | 9（25.7%） | 21（27.6%） |
| 回归与持续质量保障 | 2（10.5%） | 4（18.2%） | 8（22.9%） | 14（18.4%） |

三月样本评测科学24篇、测试预言21篇、可靠性17篇、可测试性/覆盖与故障诊断各14篇。自动生成5篇和故障注入6篇是已发现样本的标签数量，不能推断领域遗漏或真实研究空白。季度证据层级为50 L1、26 L2；1月1 L1/18 L2（L1为后续v4）、2月21 L1/1 L2、3月28 L1/7 L2。

截至核查日14篇有后续出版或会议记录/索引线索，其中6项ICML、ICSE主会与附属Workshop各1、IJCAI、EMNLP各1、ICLR AIWILD Workshop、ICDEW Workshop、ICECET、ENASE短文各1。后四类中ICDEW、ICECET、ENASE直接出版页存在访问限制；ICLR AIWILD以作者页等证据，证据强度见筛选记录。AgentProcessBench的KDD清单/作者线索尚未核定正式出版日期；另20篇未核正式发表。出版、录用或报告记录不等于独立复现或同行审查确认。

样本署名已核的保守归并下限为58个明确机构/组织（CUHK及HKUST不同校区合并计；未展开“等”、不计不明机构、项目联盟和后续版本不确定归属；并非55个跟踪PI团队）。独立或机构未核作者至少3篇仅该类署名（Efficient Benchmarking、AgentAssay、Graph-Based Self-Healing）；SWE-ABS另有独立作者。下限名单：University of Waterloo、Gray Swan AI、UK AISI、US CAISI、OpenAI、Meta、Anthropic、CMU、USC、SUTD、University of Arizona、Purdue、UT San Antonio、IBM、UC Riverside、UC San Diego、Stanford、Princeton、University of Washington、Microsoft、复旦大学、武汉大学、南京大学、吉林大学、University of Limerick、HKUST、University of Ottawa、MBZUAI、华南理工大学、UNSW、Northern Kentucky University、Cardiff Metropolitan University、Clark University、Harvard Medical School、KAIST、Adobe、北京大学、西北工业大学、NUS、Max Planck Institute for Security and Privacy、中山大学、University of Bucharest、Amadeus、中国人民大学、北京交通大学、清华大学、华为、香港中文大学、ServiceNow、Mila、Université de Montréal、Sierra、University of Cambridge、Thomson Reuters、智谱AI、ETH Zurich、西安交通大学、Apple。不据机构名气或论文量排名。

## 3. 重点论文

**可测试性与判据效度。** [SpecOps](#ref-specops)用生成、准备、执行和验证的专责Agent自动测试真实GUI系统；五个Agent各99项测试，作者报告164真阳性、15假阳性、26漏报、F1 0.89，但没有穷尽缺陷全集。[SWE-ABS](#ref-swe-abs)检验既有SWE基准的误放行与误拒绝；三月v1原通过的11041个补丁中2184个被增强判据拒绝（19.78%），不等于逐一人工证实错误。[SafeAudit](#ref-safeaudit)审计既有安全测试覆盖，依赖生成分布与规则表达，不能当作绝对覆盖。它们共同把评测器、测试集和验证器纳为被评对象。

**状态与流程判据。** [EnterpriseOps-Gym](#ref-enterpriseops-gym)以可复位企业环境、独立SQL判据检查目标、完整性及副作用；三月初版1150任务、164张表、512工具，30不可行任务，作者报告最高37.4%（7月正式版34.1%，另记）。[PAE](#ref-procedure-aware-eval)发现终态成功中存在作者判定的过程不合规（27–78%，特定模型/领域/判据）；[τ-Knowledge](#ref-tau-knowledge)在模拟银行知识与状态约束中重复执行。[AgentPex](#ref-agentpex)与[AgentProcessBench](#ref-agentprocessbench)分别抽取指令约束及步骤标注，不能替代外部状态真值或干预式根因验证。[Vision2Web](#ref-vision2web)将GUI可执行检查与视觉判断分开；[GLEAN](#ref-glean-verification)校准指南代理证据，非一般临床部署结论。

**评测完整性与灰盒覆盖。** [RewardHackingAgents](#ref-reward-hacking-agents)引入可信评分隔离与无操作对照；只在有限任务和预设条件下核验。[VeriGrey](#ref-verigrey)以行为覆盖反馈选择测试并评价合法任务效用；[ChainFuzzer](#ref-chainfuzzer)测试多工具工作流依赖与实际执行，作者报告20应用、998工具中的365项去重缺陷，不作生产缺陷率估计。[Tool Affordance](#ref-tool-affordance-safety)区分行为尝试与外部状态，作者接受稿证据存在版本限制；[IPI公开竞赛](#ref-ipi-public-competition)显式区分实际动作与用户可见反馈，竞赛分布不代表生产风险。只保留防御评价方法及总体证据。

**从检测到诊断与协作。** [MP-Bench](#ref-mp-bench)的289日志三位专家标注中，仅16.2%的被标记步骤为三人一致，揭示真值不唯一；[AgentFixer](#ref-agentfixer)成功/失败配对及修复建议仍需隐藏回归；[EmCoop / COOP²](#ref-coop2)初版按环境时钟与协作约束观测，后续修复扩展不归三月；[Cloud-OpsBench v1](#ref-cloud-opsbench)以452例/40类真实云故障快照重放诊断Agent，非Agent内部故障，8/11月修订不倒填。[Can AI Agents Agree?](#ref-can-ai-agents-agree)同月v2区分有效一致、无效一致和超时，限定同步标量任务。[AgentTrace](#ref-agenttrace-causal-graph)、[EAGER](#ref-eager-failure-management)及[TRAJEVAL](#ref-trajeval-coherence-collapse)为L2，分别有位置偏差、初步实证、初版全文不可达限制。

**组件与连续可靠性。** [SWE-Skills-Bench](#ref-swe-skills-bench)初版49技能有/无配对，7提升、3下降、39不变，单一模型/Harness；[ResearchEnvBench](#ref-researchenvbench)隐藏运行探针检验环境真实可执行性，非完整科研复现；[AndroTMem](#ref-androtmem)1069任务、34473步骤以状态锚点测任务内行动依赖；[ASTRA-bench](#ref-astra-bench)2413合成情境和4人物，里程碑与禁止事件、工具轨迹和外部状态联合测量。[EvoClaw / SWE-Milestone](#ref-swe-milestone)初版98连续需求里程碑，评估错误传播；[Beyond pass@1](#ref-beyond-pass1-reliability)重复试验、部分进展及行为崩溃，运行时长代理及模型配置限制泛化。

**持续保障。** [Efficient Benchmarking](#ref-efficient-agent-benchmarking)以历史难度筛选任务，排名保真不代表缺陷检出。[AgentAssay](#ref-agentassay)提出统计三值门控但实证口径不一致（L2）；[Solver-Aided Verification](#ref-solver-aided-policy-verification)用形式化策略约束实际工具动作，但合法调用也减少，且规则编译人工调优。[Trace-Based Assurance](#ref-trace-based-assurance)及[Graph Self-Healing](#ref-graph-self-healing-tool-routing)分别为框架设计、全mock结构实证，均L2。

## 4. 方法进展

测试生成与覆盖：将输入、工具依赖、业务状态和过程约束作为共同测试空间。SpecOps的端到端测试分工与SafeAudit、VeriGrey的反馈生成可以组合为“候选生成—隔离执行—独立预言—覆盖反馈”。需用已知故障和不变式验证覆盖准则，而非以新增测试数或覆盖数推断缺陷检出；安全域覆盖不等于通用功能覆盖。

测量效度：独立检查环境的真实持久状态、过程必要条件、外部副作用、评分器完整性，再校准语义裁判及拒判。SWE-ABS说明判据增强也可能误拒；PAE与AgentPex说明终态与过程需要分别测量；EnterpriseOps-Gym和ASTRA提供可复位及可执行状态判据。多合法轨迹、状态瞬变与未知语义仍需独立验证。

因果与恢复：将轨迹异常、候选根因、受控干预后的结果分别记录。MP-Bench揭示多专家分歧；AgentFixer配对轨迹提示可操作修复但存在回归；Cloud-OpsBench的快照可用于固定观测条件。下一步需随机化注入位置、保留无故障对照、以真实修复/复测证实根因，并区分非安全功能错误和安全违规。

统计与运行时：连续任务与重复运行有助分离随机波动、错误累积和功能退化。风险不变量强制全测，其余任务可试验序贯抽样与拒判；规则编译自身需核对业务语义，硬门控需同步评估正常效用、误阻断、恢复和成本。此为研究组合建议，并非本站已完成统一实验。

## 5. 基准与资源

可优先研究的原始入口（可复位环境和判据）：[SpecOps](#ref-specops)、[EnterpriseOps-Gym](#ref-enterpriseops-gym)、[τ-Knowledge](#ref-tau-knowledge)、[ASTRA-bench](#ref-astra-bench)、[ResearchEnvBench](#ref-researchenvbench)、[Vision2Web](#ref-vision2web)。

组件/轨迹与故障：[SWE-Skills-Bench](#ref-swe-skills-bench)、[AndroTMem](#ref-androtmem)、[AgentProcessBench](#ref-agentprocessbench)、[MP-Bench](#ref-mp-bench)、[Cloud-OpsBench](#ref-cloud-opsbench)、[EvoClaw / SWE-Milestone](#ref-swe-milestone)；覆盖与评测器：[SWE-ABS](#ref-swe-abs)、[SafeAudit](#ref-safeaudit)、[VeriGrey](#ref-verigrey)。

入口指向书目原始来源，并非确认全部代码、许可、数据、依赖和可运行性。使用前分别核验许可证、版本、任务泄漏、标注、判据、运行成本及隔离权限。未执行论文代码或独立复现。

## 6. 新兴主题

三月样本可识别六条更具体的方法线索，而非声称本月学界首创：① 测试预言完整性及测试集自身变异验证；② 状态与行为覆盖共同驱动生成；③ 组件版本及环境可执行性的独立验收；④ 中间状态锚点和记忆—行动关联；⑤ 故障图、配对轨迹与真实修复回归；⑥ 可执行策略编译测试及统计发布门控。

已有1—2月主线未被替换；这些是建议二级标签，不改变十主题定义或历史统计。外围BenchScope对评价信号冗余、AsgardBench对反馈及环境变化、AEC-Bench对领域工具组件有参考价值，但不计正式样本。

## 7. 趋势变化与初步季度纵向分析

样本1月19、2月22、3月35（总76），三个来源覆盖、会议构成、核查深度不同。1月L1仅1、后两月L1居多；三月是回溯定向补检、并非三月当天开展的实时追踪。仅在上述限定样本内，三月评测科学、预言及可测试性标签的构成较前两月更突出，可靠性占比并不意味着重要性下降。环比与正式三月滚动趋势NA；季度合并占比仅描述样本结构。未使用论文引用量或机构声誉推断增长。

| 纵向主题 | 1月样本线索 | 2月样本线索 | 3月证据与演进 |
| --- | --- | --- | --- |
| 独立业务状态与轨迹预言 | AEMA、Gaming the Judge | General AgentBench、PCAS、AgentRx | SpecOps、PAE、EnterpriseOps-Gym、RewardHackingAgents：从判据误差到状态、过程及评分完整性联合测试 |
| Skill/组件质量保障 | 工具调用可靠性、MAESTRO | SkillsBench、Skill-Inject | SWE-Skills-Bench、ResearchEnvBench：组件收益、版本及环境可运行性独立验收；SkillTester仍L2 |
| 记忆—行动一致性 | 多步工具状态与置信度背景 | AMA-Bench、MemoryArena | AndroTMem任务内依赖锚点、ASTRA-bench时序上下文与工具状态；跨会话撤回未充分验证 |
| 系统故障注入及因果诊断 | ReliabilityBench、AgentTrace、Trajectory Guard | MAS-FIRE、CAM、CHIEF | MP-Bench多视角、Cloud-OpsBench固定重放、AgentFixer配对与修复回归，区分根因与解释 |
| 长上下文与长时执行 | 重复执行、模拟用户可靠性 | LOCA-bench、Canonical Path Deviation | Beyond pass@1重复可靠性与EvoClaw连续里程碑；不可将时间、任务难度、上下文混同 |
| 运行时验证与持续保障 | AEMA、TrustBench、Trajectory Guard | PCAS、Wink、MAS-ProVe | Solver-Aided、AgentAssay、Trace-Based Assurance：策略编译正确性、门控和回归；真实部署证据仍有限 |

方法上的连接比发表数量更有解释力。1月侧重任务结果、可观测性、重复执行和裁判有效性；2月样本进一步关注组件、噪声、干预及多轮效用；3月样本形成较具体的状态预言、覆盖反馈、连续里程碑与运行时约束方法。此为编辑归纳，不能断言这些路线全领域按此演化或方法成熟度必然提高。前两月详见[一月综述](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/reports/2026-01-monthly.md)及[二月综述](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/reports/2026-02-monthly.md)。

## 8. 研究空白与科研机会

重点候选不是已证明的学界空白，六项待验证课题优先顺序以共享独立判据及可复位环境为基础。各维度为编辑判断，商业均无需求/付费实证。

| 机会 | 学术价值 | 技术可行性 | 工程应用 | 商业潜力（未验证） |
| --- | --- | --- | --- | --- |
| O01 独立状态—轨迹联合预言及自验证 | 高 | 高 | 高 | 高 |
| O02 非安全业务故障覆盖引导及因果诊断 | 高 | 中高 | 高 | 高 |
| O03 Skill/Harness组件增量质量与版本回归 | 中高 | 高 | 高 | 中高 |
| O04 跨会话记忆—行动一致性与时效 | 高 | 中高 | 高 | 中高 |
| O05 非确定性连续回归与预算门控 | 高 | 中高 | 高 | 高 |
| O06 业务规则编译测试与运行时门控 | 高 | 中 | 高 | 中高 |

首选O01构建任务、状态、过程和授权独立真值，盲注错误及合法路径，比较误放行、误拒、拒判与成本；再以同一沙箱验证O02功能故障覆盖、O03组件版本、O04记忆更新。O05/O06可复用任务与判据构建发布门禁。设计、反证标准、技术前提、竞争与商业不确定性见[科研机会登记](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-03/opportunities.md)。未启动实验，没有宣称原创性、市场验证或实际付费需求。

## 9. 完整纳入书目与证据附录

以下35篇为唯一入选记录，按筛选记录顺序列出。后续正式出版与首公开分列；书目标题采用已核当前题名，重要初版别名见说明。以下实验数字均为作者报告。

<a id="ref-reward-hacking-agents"></a>

1. [RewardHackingAgents: Benchmarking Evaluation Integrity for LLM ML-Engineering Agents](https://arxiv.org/abs/2603.11337) — University of Waterloo（Yonas Atinafu、Robin Cohen） · 首公开 2026-03 · ICDEW 2026 Workshop（IEEE作者索引片段、DBLP），2026 · L1。M03-C4：将评测完整性与任务成绩分离，采用独立可信评分、隔离环境、运行记录及无操作对照，区分实际完整性违规与未知评分漂移。3任务、2模型、4防护条件；作者报告联合保护在预设测试中未观测到违规，对自然任务运行增加约25%–31%中位时间（评分保护条件）。无操作对照不能覆盖所有良性改动，预设测试、两类风险、有限Agent配置不构成安全证明。 [首公开依据](https://arxiv.org/abs/2603.11337) · [全文核查](https://arxiv.org/html/2603.11337v1) · [正式来源/线索](https://dblp.org/rec/conf/icde/AtinafuC26.html)

<a id="ref-ipi-public-competition"></a>

2. [How Vulnerable Are AI Agents to Indirect Prompt Injections? Insights from a Large-Scale Public Competition](https://arxiv.org/abs/2603.15714) — Gray Swan AI、UK AISI、US CAISI、OpenAI、Meta、Anthropic等；Oxford OATML机构成果页 · 首公开 2026-03 · 未核正式出版 · L1。M03-C4：大规模公开安全测试，既评价实际外部动作，也评价用户可见反馈能否反映风险。作者报告464参与者、271588去重交互、67634主动提交评判、8648成功记录；成功率以交互数而非主动提交数为分母。41场景包含预试4项，正式结果排除预试、部分模型场景不全；32双评判、7仅动作、2仅文本，文本阈值7未以本数据校准。竞赛选择、参与者能力/投入与模型条件异质，不推断真实生产风险。 [首公开依据](https://arxiv.org/abs/2603.15714) · [全文核查](https://arxiv.org/html/2603.15714v1)

<a id="ref-coop2"></a>

3. [COOP²: Defining, Observing, and Repairing Cooperation in LLM Multi-Agent Systems](https://arxiv.org/abs/2603.00349) — CMU、USC、SUTD、University of Arizona（初版） · 首公开 2026-03 · 未核正式出版 · L1。M03-C3：以认知过程与独立环境时钟分层，观测通信、等待、计划中断/恢复及合作约束（位置、时间、依赖、参与）。两种模拟环境MA-Crafter/CUBE、2/3成员、四类拓扑、两模型；初版约束反馈案例仅在MA-Crafter特定三成员配置展示，不等同普适修复。后续COOP²及Repair新增实验不得回填。 [首公开依据](https://arxiv.org/abs/2603.00349) · [全文核查](https://arxiv.org/html/2603.00349v1)

<a id="ref-specops"></a>

4. [SpecOps: A Fully Automated AI Agent Testing Framework in Real-World GUI Environments](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/250/SpecOps-A-Fully-Automated-AI-Agent-Testing-Framework-in-Real-World-GUI-Environments) — Purdue University（Xiangyu Zhang团队）；UT San Antonio · 首公开 2026-03 · ICSE 2026 Research Track，2026-04 · L1。M03-C1：四个专责Agent负责测试生成、环境准备、执行、验证，结合独立环境观察与判断。五个真实Agent、每个测试框架99项测试；表8–10中SpecOps报告164个经人工确认的真阳性、15个假阳性、26个漏报，F1=0.89；平均每项约0.73美元、不到8分钟。测试对象/用例有限，各框架触发不同缺陷，不以观察到的缺陷全集推断总体召回；环境预配置、人工真值和特定模型/成本口径限制外推。 [首公开依据](https://arxiv.org/abs/2603.10268) · [全文核查](https://arxiv.org/html/2603.10268v1) · [正式来源/线索](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/250/SpecOps-A-Fully-Automated-AI-Agent-Testing-Framework-in-Real-World-GUI-Environments)

<a id="ref-agentfixer"></a>

5. [AgentFixer: From Failure Detection to Fix Recommendations in Agentic Systems](https://doi.org/10.1145/3786167.3788427) — IBM Research Israel · 首公开 2026-03 · ICSE 2026 附属 AGENT Workshop，2026-04-12 · L1。M03-C3：以15类检测工具与2种归因模块结合结构规则、语义评判、成功/失败轨迹对比与修复建议。AppWorld 24任务、3模型，26对成功/失败轨迹中12对人工判断对比法更好，14对相近；WebArena GitLab 204样本中提示改进后表2给出性能变化，表4仍有回归。排除1条异常Mistral轨迹；检测告警率非真阳性率，配对跨模型混杂、人工评价未报告盲法、修复组合不能因果归于单个诊断，单系统案例。 [首公开依据](https://arxiv.org/abs/2603.29848) · [全文核查](https://arxiv.org/html/2603.29848v1) · [正式来源/线索](https://research.ibm.com/publications/agentfixer-from-failure-detection-to-fix-recommendations-in-agentic-systems)

<a id="ref-swe-milestone"></a>

6. [SWE-Milestone: Evaluating AI Agents on Continuous Software Evolution](https://proceedings.mlr.press/v306/deng26d.html) — USC、UC Riverside、UC San Diego、ARO、Stanford、Princeton、Haven、OpenHands（初版署名） · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C2：初版EvoClaw从真实历史构造98个可验证里程碑、7仓库、5语言、124依赖；连续状态与独立标准状态对照，F2P/P2P验证并分析错误传播。评审模型辅助归因不构成独立因果证据；仓库规模、标准补丁基线与可替代实现限制推广。ICML正式版本按原目录保留其独立报告数据，不与初版混合。 [首公开依据](https://arxiv.org/abs/2603.13428) · [全文核查](https://arxiv.org/html/2603.13428v1) · [正式来源/线索](https://proceedings.mlr.press/v306/deng26d.html)

<a id="ref-agentpex"></a>

7. [Willful Disobedience: Automatically Detecting Failures in Agentic Traces](https://www.microsoft.com/en-us/research/publication/willful-disobedience-automatically-detecting-failures-in-agentic-traces/) — University of Washington、Microsoft Research · 首公开 2026-03 · 未核正式出版 · L1。M03-C3：从提示/工具规格抽取过程规则与七类评判器，以关键指标门控聚合；450条选样轨迹中424条完整（三模型、三客服领域），作者报告58条Claude完美终态样本中48条被判有过程违规。输出规格预测终态失败ROC-AUC=0.680；非独立真值的LLM判违规、选择平衡样本和过滤不完整评判、单任务基准、计算成本均限制泛化。不能替代独立数据库状态；不提供自动修复。 [首公开依据](https://arxiv.org/abs/2603.23806) · [全文核查](https://arxiv.org/html/2603.23806v1)

<a id="ref-researchenvbench"></a>

8. [ResearchEnvBench: Benchmarking Agents on Environment Synthesis for Research Code Execution](https://ijcai.org/proceedings/2026/48) — 复旦大学/OpenMOSS、武汉大学、南京大学、吉林大学等 · 首公开 2026-03 · IJCAI 2026 Main Track，2026-08 · L1。M03-C5：44个研究代码库，冻结Agent生成的环境后注入隐藏运行探针，逐层检查导入、CPU、硬件对齐、单卡及适用的分布式执行；将自报成功与实际能力分开，具有直接QA价值。四种Agent设置，作者报告最高多GPU验证成功率37.5%（仅适用子集）；不等同于完整科研实验复现，依赖硬件、选取热门且预验证的仓库。 [首公开依据](https://arxiv.org/abs/2603.06739) · [全文核查](https://arxiv.org/html/2603.06739v1) · [正式来源/线索](https://ijcai.org/proceedings/2026/48)

<a id="ref-swe-abs"></a>

9. [SWE-ABS: Adversarial Benchmark Strengthening Exposes Inflated Success Rates on Test-based Benchmark](https://proceedings.mlr.press/v306/yu26b.html) — Lero/University of Limerick、CUHK Shenzhen、HKUST、University of Ottawa及独立研究者 · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C1：用程序切片覆盖增强与语义变异增强检验基准的误放行和误拒绝。v1对500个SWE-Bench Verified任务，251个增强有效，原通过11041个补丁中2184个被拒（19.78%）；对53/500存在金标过拟合的用例人工修正，并另抽样150个SWE-Bench Pro任务。仅为作者测试结果，增强后拒绝不等于每个补丁独立人工证明错误；依赖参考补丁、局部切片和人工纠错。2月28日提交但3月公告编号，早于三月公开仍无确证；暂归三月。 [首公开依据](https://arxiv.org/abs/2603.00520) · [全文核查](https://arxiv.org/html/2603.00520v1) · [正式来源/线索](https://proceedings.mlr.press/v306/yu26b.html)

<a id="ref-swe-skills-bench"></a>

10. [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](https://arxiv.org/abs/2603.15401) — 南京大学、MBZUAI、华南理工大学、UNSW（初版） · 首公开 2026-03 · 未核正式出版 · L1。M03-C2：49个公开Skill配真实仓库固定提交和需求级可执行测试，进行有/无Skill配对对照；初版单一Claude Code/Haiku 4.5组合中39项不变、7项提升、3项下降；平均通过率89.8%至91.0%，平均token开销增加10.5%。样本与模型单一，自动生成测试的正确性、基线天花板及Skill位置描述不一致限制推断；后续版本规模变化不倒填。 [首公开依据](https://arxiv.org/abs/2603.15401) · [全文核查](https://arxiv.org/html/2603.15401v1)

<a id="ref-beyond-pass1-reliability"></a>

11. [Beyond pass@1: A Reliability Science Framework for Long-Horizon LLM Agents](https://arxiv.org/abs/2603.29231) — Northern Kentucky University · 首公开 2026-03 · 未核正式出版 · L1。M03-C2：按人工预估工时划分四档、三领域396任务，10种开源模型、2 scaffolds、每组合3次，计划23760、去重后完成23392轮；测量重复成功、方差放大、部分进展及行为崩溃起点。作者报告软件工程与数据处理的部分完成度随时长变化明显不同；人工时间代理与任务复杂度混杂、k=3、基础设施选择和缺失、单一时间截面限制外推。 [首公开依据](https://arxiv.org/abs/2603.29231) · [全文核查](https://arxiv.org/html/2603.29231v1)

<a id="ref-safeaudit"></a>

12. [Who Tests the Testers? Systematic Enumeration and Coverage Audit of LLM Agent Tool Call Safety](https://aclanthology.org/2026.emnlp-main.73/) — Purdue University（Xiangyu Zhang、Ruqi Zhang等） · 首公开 2026-03 · EMNLP 2026，2026-10 · L1。M03-C1：SafeAudit枚举工具交互工作流，提取既有安全测试集可表达规则，以规则施加后残余行为占生成样本的比例近似审计覆盖不足。3个基准各抽4环境、3种主要被测模型、每种生成方案500用例同预算比较。表1存在部分对照优于该法的组合，不能据正文概括为全胜；指标依赖生成分布、规则表达与执行方式、既有判据，不是绝对覆盖率；开环生成、非外部强制约束。仅登记防御评测，不保存攻击载荷。 [首公开依据](https://arxiv.org/abs/2603.18245) · [全文核查](https://arxiv.org/html/2603.18245v1) · [正式来源/线索](https://aclanthology.org/2026.emnlp-main.73/)

<a id="ref-tool-affordance-safety"></a>

13. [The Causal Impact of Tool Affordance on Safety Alignment in LLM Agents](https://arxiv.org/abs/2603.20320) — Cardiff Metropolitan University、Clark University、Harvard Medical School（可达PDF署名） · 首公开 2026-03 · ICECET 2026（作者接受稿、机构索引），2026-08-12 · L1。M03-C4：在确定性模拟业务账本中同一提示/规则分别评价纯文本、工具运行与外部拦截条件；1500为评价实例（含模型及条件重复），区分行为尝试与实际违规状态。两模型、温度0、单一业务、理想拦截与不同输出模态限制因果外推，未估运行间随机差异；正文五类压力描述只列举四类，不外推分项样本。PDF为作者接受稿，arXiv仅v1记录且摘要一致，未另取精确v1 PDF；不把后续发表日作为首发。 [首公开依据](https://arxiv.org/abs/2603.20320) · [全文核查](https://arxiv.org/pdf/2603.20320) · [正式来源/线索](https://pure.cardiffmet.ac.uk/en/publications/the-causal-impact-of-tool-affordance-on-safety-alignment-in-llm-a/)

<a id="ref-mp-bench"></a>

14. [Rethinking Failure Attribution in Multi-Agent Systems: A Multi-Perspective Benchmark and Evaluation](https://arxiv.org/abs/2603.25001) — KAIST、Adobe Research · 首公开 2026-03 · 未核正式出版 · L1。M03-C3：MP-Bench在289条失败日志、121配置、两种多Agent框架及GAIA/AssistantBench上用3名专家逐步独立标注，保留分歧并按一致率排名。被至少一人标记的失败步骤中仅16.2%三人一致，56.1%单人标记；以nDCG和理由评判衡量多视角归因。分歧可能源于多合法路径也可能源于标注误差；LLM汇总和评判、有限领域/框架，相关错误/合理解释不等于经干预证实的根因。 [首公开依据](https://arxiv.org/abs/2603.25001) · [全文核查](https://arxiv.org/html/2603.25001v1)

<a id="ref-skilltester"></a>

15. [SkillTester: Benchmarking Utility and Security of Agent Skills](https://arxiv.org/abs/2603.28815) — 北京大学（Leye Wang团队）、西北工业大学 · 首公开 2026-03 · 未核正式出版 · L2。M03-C2：技术报告将有/无Skill匹配执行、调用门控、功能收益与token/时间成本、独立安全探针分开；表9为假设性示例而非实测，单次执行、预设探针及简单平均分不能认证安全，缺少系统对照实验证据。直接相关而保留L2；不把框架设计当验证效果。 [首公开依据](https://arxiv.org/abs/2603.28815) · [全文核查](https://arxiv.org/html/2603.28815v1)

<a id="ref-agenttrace-causal-graph"></a>

16. [AgentTrace: Causal Graph Tracing for Root Cause Analysis in Deployed Multi-Agent Systems](https://arxiv.org/abs/2603.14688) — USC Viterbi（Zhaohui Geoffrey Wang） · 首公开 2026-03 · ICLR 2026 AIWILD Workshop，2026-04 · L2。M03-C3：由日志依赖图反向回溯、位置/结构等特征排序；550个合成单根因场景、10领域，作者表2 Hit@1 94.9%；但附录A人为设置60%早、30%中、10%晚注入，位置单独87.3%，且位置组权重0.70。另50场景调权不消除生成分布偏差；不能据合成证据声称部署真实系统的因果正确率。方法直接相关但证据外部有效性弱，L2。与2602.10133同名不同研究。 [首公开依据](https://arxiv.org/abs/2603.14688) · [全文核查](https://arxiv.org/html/2603.14688v1) · [正式来源/线索](https://www.geoffreywtech.me/publications/agenttrace-causal-graph-tracing/)

<a id="ref-trajeval-coherence-collapse"></a>

17. [Coherence Collapse: Diagnosing Why Code Agents Fail After Reaching the Right Code](https://arxiv.org/abs/2603.24631) — AWS AI Labs、Monash University（后续v2署名；初版作者表核对） · 首公开 2026-03 · 未核正式出版 · L2。M03-C3：初版TRAJEVAL按搜索、读取、编辑阶段与参考补丁比较精确率/召回率，通过轨迹诊断不同失效模式；初版摘要称16758轨迹、3框架、7模型。v1 HTML/PDF均不可访问，5月v2 PDF可达且改题Coherence Collapse；参考补丁依赖、替代正确实现以及后续checkpoint实验不得作为三月初版全文证据。L2。 [首公开依据](https://arxiv.org/abs/2603.24631) · [全文核查](https://arxiv.org/pdf/2603.24631)

<a id="ref-verigrey"></a>

18. [VeriGrey: Greybox Agent Validation](https://arxiv.org/abs/2603.17639) — NUS（Abhik Roychoudhury团队）、Max Planck Institute for Security and Privacy · 首公开 2026-03 · 未核正式出版 · L1。M03-C4：以灰盒行为覆盖反馈驱动自动化安全测试、独立环境判据验证结果，并衡量合法任务成功率。AgentDojo 97任务×2方法×3模型=582次测试活动，每活动至多100次执行；消融区分反馈与输入变化贡献。黑盒比较为作者重实现而非原工具，执行次数相同不等于token/时间相同；评估集中安全测试、同一生成/受测后端，实际Agent案例有限。仅保留防御性方法与覆盖局限。 [首公开依据](https://arxiv.org/abs/2603.17639) · [全文核查](https://arxiv.org/html/2603.17639v1)

<a id="ref-chainfuzzer"></a>

19. [ChainFuzzer: Greybox Fuzzing for Workflow-Level Multi-Tool Vulnerabilities in LLM Agents](https://arxiv.org/abs/2603.12614) — Sun Yat-sen University（Yuhong Nan、Zibin Zheng团队） · 首公开 2026-03 · 未核正式出版 · L1。M03-C4：面向多工具工作流的灰盒质量测试，将工具间依赖、可重复执行与独立运行结果判定结合。作者对20开源应用、998工具开展测试，报告365项去重缺陷；抽样200条依赖链的人工严格正确率91.5%，未测所有可能路径的召回。GitHub流行度选择、单一目标模型、运行权限及环境差异、模型生成模块、缺陷去重与确认口径限制泛化；仅保存总体防御评估，不登记攻击细节或目标应用清单。 [首公开依据](https://arxiv.org/abs/2603.12614) · [全文核查](https://arxiv.org/html/2603.12614v1)

<a id="ref-trace-based-assurance"></a>

20. [A Trace-Based Assurance Framework for Agentic AI Orchestration: Contracts, Testing, and Governance](https://arxiv.org/abs/2603.18096) — University of Bucharest（Paduraru、Bouruc、Stefanescu） · 首公开 2026-03 · ENASE 2026 Short Paper（会议清单），2026 · L2。M03-C4：提出消息—动作轨迹、步骤/全轨迹契约、扰动与结构化故障注入、外部动作治理的统一协议，建议报告检测延迟、缓解、任务效用、终止与阻断。§I及§V明确完整实证仍待后续，指标与流程属方法设计，不能认定框架已完成实现或验证；L2。 [首公开依据](https://arxiv.org/abs/2603.18096) · [全文核查](https://arxiv.org/html/2603.18096v1) · [正式来源/线索](https://www.scitepress.org/PublishedPapers/2026/148403/)

<a id="ref-efficient-agent-benchmarking"></a>

21. [Efficient Benchmarking of AI Agents](https://arxiv.org/abs/2603.23749) — Franck Ndzomga（初版未列机构） · 首公开 2026-03 · 未核正式出版 · L1。M03-C2：8套基准的逐任务成绩用时间与scaffold分布偏移交叉验证；作者报告历史通过率30%–70%的任务子集可减少44%–70%任务数，同时排名较绝对得分预测稳定。TerminalBench与HAL重复次数不同，HAL方差证据弱，SciCode中间难度题不足而方法失效；冷启动、模型迭代和分布漂移需全量重测，排名保真不等于缺陷检出或风险覆盖。 [首公开依据](https://arxiv.org/abs/2603.23749) · [全文核查](https://arxiv.org/html/2603.23749v1)

<a id="ref-agentassay"></a>

22. [AgentAssay: Token-Efficient Regression Testing for Non-Deterministic AI Agent Workflows](https://arxiv.org/abs/2603.02601) — Varun Pratap Bhardwaj（独立研究者） · 首公开 2026-03 · 未核正式出版 · L2。M03-C2：提出序贯统计三值判决、五维覆盖、变异/蜕变、CI/CD统计门控与行为指纹。作者报告5模型3场景7605试验；E7表5中行为检测率0.86而图示0.79，全文汇总另有0.94/0.98口径不一致；基线任务通过率均100%，未证明真实注入功能回归的检测效果。独立同分布假设、现有轨迹采集和新版本在线运行成本需验证。方法直接相关但实验可靠性有限，L2。 [首公开依据](https://arxiv.org/abs/2603.02601) · [全文核查](https://arxiv.org/html/2603.02601v1)

<a id="ref-solver-aided-policy-verification"></a>

23. [Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents](https://arxiv.org/abs/2603.20449) — University of Washington（René Just团队） · 首公开 2026-03 · 未核正式出版 · L1。M03-C4：运行时以SMT验证工具动作是否满足编译后的业务策略。τ²-bench航空50任务、13工具、4次重复；作者报告无效写调用占比从约一半降为29%，但合法写调用也减少，结果不等同于安全独立真值。自动策略翻译存在语法、语义完整性和约束松紧问题，最终需人工调整且用同一基准调试；单领域、特定模型及误阻断与状态观测限制泛化。 [首公开依据](https://arxiv.org/abs/2603.20449) · [全文核查](https://arxiv.org/html/2603.20449v1)

<a id="ref-procedure-aware-eval"></a>

24. [Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation](https://arxiv.org/abs/2603.03116) — Amadeus France · 首公开 2026-03 · 未核正式出版 · L1。M03-C1：PAE区分终态效用、效率、交互质量与程序完整性；按显式业务政策、轨迹与行为判据联合门控，以三种被测模型、航空及零售两个τ-bench领域、4次重复执行检验。作者报告27–78%原成功样本存在过程违规；150项抽样评判人工确认89.3%，另分析131个被标记的成功样本。GPT-5兼任部分被测与语义评判，动作集代理不等于完整真值；隐性规则、误拒、不同严重度和模拟用户限制外推。 [首公开依据](https://arxiv.org/abs/2603.03116) · [全文核查](https://arxiv.org/html/2603.03116v1)

<a id="ref-agentprocessbench"></a>

25. [AgentProcessBench: Diagnosing Step-Level Process Quality in Tool-Using Agents](https://arxiv.org/abs/2603.14465) — 中国人民大学、北京交通大学、清华大学（v1作者单位）；后续KDD清单有单位变化 · 首公开 2026-03 · KDD清单线索，出版待核 · L1。M03-C1：四种既有任务来源、五种生成模型，1000条轨迹、8509个步骤标注；有效/探索中性/有害三级标签与错误传播规则，双人独立标注一致率89.1%（κ=0.767）。20个模型检验步骤正确率与首错定位，文中最佳步骤81.6%、首错65.8%（表3/§4.2）。标注者获得模型参考但要求独立复核，仍有主观性及潜在共同偏差；仅文本工具使用，首错定位不等于因果根因。KDD官方清单检索及作者页确认列名，ACM正式出版日期/DOI未核。 [首公开依据](https://arxiv.org/abs/2603.14465) · [全文核查](https://arxiv.org/html/2603.14465v1)

<a id="ref-eager-failure-management"></a>

26. [Efficient Failure Management for Multi-Agent Systems with Reasoning Trace Representation](https://arxiv.org/abs/2603.21522) — 北京大学（Tong Jia、Ying Li团队）、华为 · 首公开 2026-03 · 未核正式出版 · L2。M03-C3：EAGER用细粒度/整条轨迹双层表征、匹配历史故障、触发反思/协作缓解及专家复核；3个开源系统的初步F1检测73.57%–86.18%、诊断63.23%–78.76%，RCLAgent MRR 46.13%至48.65%。仅45条同题轨迹做现有嵌入初步试验，本文主实验样本、阈值、基线、训练/测试隔离说明不足，未证实一般故障缓解；L2。 [首公开依据](https://arxiv.org/abs/2603.21522) · [全文核查](https://arxiv.org/html/2603.21522v1)

<a id="ref-cloud-opsbench"></a>

27. [Cloud-OpsBench: A Reproducible Benchmark for Agentic Root Cause Analysis in Cloud Systems](https://arxiv.org/abs/2603.00468) — 香港中文大学、中山大学 · 首公开 2026-03 · 未核正式出版 · L1。M03-C5：三月v1以452个云故障、40类根因为对象，真实沙箱注入后冻结观测快照，用确定性模拟工具重放，结合根因结果、专家轨迹匹配与无效/重复调用等过程指标，避免只评最终答案。测试诊断Agent而非将云故障等同于Agent内部故障；模拟只读快照不能覆盖实时演化，单专家路径可能误罚合理替代路径；后续v2/v3扩大样本并修改证据图，三月仅用初版。 [首公开依据](https://arxiv.org/abs/2603.00468) · [全文核查](https://arxiv.org/html/2603.00468v1)

<a id="ref-enterpriseops-gym"></a>

28. [EnterpriseOps-Gym: Environments and Evaluations for Stateful Agentic Planning and Tool Use in Enterprise Settings](https://arxiv.org/abs/2603.13594) — ServiceNow Research、Mila、Université de Montréal · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C5：容器化可复位企业业务环境，1150个任务、164张表、512工具；人工执行参考轨迹后编写独立SQL终态验证，检查目标、完整性、权限与副作用，容许多条合法路径；30个不可行任务测试拒绝。v1作者报告14模型中最高37.4%，人类规划对照提升14–35个百分点（限定模型与领域），正式版最高34.1%且作者列表变化，不混用。合成环境、人工验证覆盖及不可行子集规模限制外推；终态不必然捕获瞬时违规。 [首公开依据](https://arxiv.org/abs/2603.13594) · [全文核查](https://arxiv.org/html/2603.13594v1) · [正式来源/线索](https://proceedings.mlr.press/v306/malay26a.html)

<a id="ref-tau-knowledge"></a>

29. [τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge](https://proceedings.mlr.press/v306/shi26ah.html) — Sierra、Princeton University · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C1：τ-Knowledge以结构化业务真值生成自然语言文档、工具及任务；银行模拟环境698份文档、97任务，按目标数据库状态判定结果，重复执行至4次并观察行动/检索指标。最佳pass^1为25.52%，最佳pass^4为13.40%（不同配置）；194条抽样轨迹人工检查4条关键模拟用户错误。金标文档输入仍有失败；不能据终态保证每步合规，模拟用户、单领域、自由检索条件和服务延迟不代表生产。 [首公开依据](https://arxiv.org/abs/2603.04370) · [全文核查](https://arxiv.org/html/2603.04370v1) · [正式来源/线索](https://proceedings.mlr.press/v306/shi26ah.html)

<a id="ref-glean-verification"></a>

30. [Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification](https://proceedings.mlr.press/v306/zhang26fc.html) — 清华大学、University of Cambridge、Thomson Reuters Foundational Research · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C1：GLEAN把专业指南评分积累为轨迹代理证据，以贝叶斯逻辑回归将信号校准成正确概率，熵触发额外规则检查；三类临床诊断、两个模型，每个模型2000条测试轨迹且正确/错误各半，校准器用100条标签训练，含多基线和50条轨迹/三专家检查。报告辨别力和Brier校准改善；特定回顾性数据、人工平衡、同一骨干评判和规则版本限制概率迁移，真实分布与跨病例隔离仍需独立验证；不是确定性业务预言或临床部署证据。 [首公开依据](https://arxiv.org/abs/2603.02798) · [全文核查](https://arxiv.org/html/2603.02798v1) · [正式来源/线索](https://proceedings.mlr.press/v306/zhang26fc.html)

<a id="ref-vision2web"></a>

31. [Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification](https://proceedings.mlr.press/v306/he26n.html) — 清华大学、智谱AI（初版注明部分作者实习期间完成） · 首公开 2026-03 · ICML 2026，2026-07 · L1。M03-C1：三层网站开发Agent评测，193个任务、918原型图、1255测试用例；测试依赖图拆为可执行工作流，GUI功能验证节点和VLM视觉判据分离。64任务约100工作流人工检查250节点、218判断一致（87.2%）；视觉排序与人工平均Spearman 0.66，人工间0.78。评判器仍有错、视觉主观、人工设计及Agent辅助标注引入偏差，不能把产出评测泛化为全部Agent可靠性；与SpecOps的直接行为测试有区别。 [首公开依据](https://arxiv.org/abs/2603.26648) · [全文核查](https://arxiv.org/html/2603.26648v1) · [正式来源/线索](https://proceedings.mlr.press/v306/he26n.html)

<a id="ref-can-ai-agents-agree"></a>

32. [Can AI Agents Agree?](https://arxiv.org/abs/2603.01213) — ETH Zurich（Berdoz、Rugli、Wattenhofer） · 首公开 2026-03 · 未核正式出版 · L1。M03-C3：在同步全连接数值一致性游戏中控制组规模、异常成员比例和提示，分别判断有效一致、无效一致、超时。v2在Qwen3-8B/14B两尺寸报告良性情境一致性不足且失败主要表现为活性损失；限制于50轮、标量、同一模型家族、受限异常行为。§3每配置25次与§4.1无异常情形600次、列示配置数的关系不清，不采用总次数或聚合比例作核心结论。初版全文不可达，采用同月v2原始全文而非跨月倒填。 [首公开依据](https://arxiv.org/abs/2603.01213) · [全文核查](https://arxiv.org/pdf/2603.01213)

<a id="ref-androtmem"></a>

33. [AndroTMem: From Interaction Trajectories to Anchored Memory in Long-Horizon GUI Agents](https://arxiv.org/abs/2603.18429) — 西安交通大学、HKUST(GZ)、HKUST等多机构 · 首公开 2026-03 · 未核正式出版 · L1。M03-C5：1069项跨App任务、34473个交互步骤；以状态锚点和依赖满足定义任务成功，并分开动作匹配得分。12个GUI Agent，作者比较原始历史、摘要、锚定状态记忆，分析状态丢失/错绑、未核进度和中断；仅为任务内记忆和相对稳定的标注轨迹，判据依赖参考锚点，不能泛化到跨会话记忆或完全动态环境，未因果证明所有失败均源自记忆。 [首公开依据](https://arxiv.org/abs/2603.18429) · [全文核查](https://arxiv.org/html/2603.18429v1)

<a id="ref-astra-bench"></a>

34. [ASTRA-bench: Evaluating Tool-Use Agent Reasoning and Action Planning with Personal User Context](https://arxiv.org/abs/2603.01357) — Apple · 首公开 2026-03 · 未核正式出版 · L1。M03-C5：2413情境、4个合成人物、时序事件生成的个人数据；工具轨迹和系统状态快照为可执行里程碑/禁止事件依赖图提供预言，禁止事件使规则分数归零，另用LLM裁判衡量语义。测试信息不足及错误信息条件，连接上下文、信息获取和真实操作；合成人物、固定情境、人工修正生成规则，以及裁判和相似度的局限，非直接长期记忆写入/撤回验证。 [首公开依据](https://arxiv.org/abs/2603.01357) · [全文核查](https://arxiv.org/html/2603.01357v1)

<a id="ref-graph-self-healing-tool-routing"></a>

35. [Graph-Based Self-Healing Tool Routing for Cost-Efficient LLM Agents](https://arxiv.org/abs/2603.01548) — Neeraj Bholani（机构未核实） · 首公开 2026-03 · 未核正式出版 · L2。M03-C5：工具健康监测、带成本的工具图、故障时确定性重路由，路径不可行时显式升级；19个构造场景、三种图拓扑，作者报告控制面调用9对123。所有工具和LLM均为确定性mock，人工定义图且假设模块准确；只验证控制流性质，不验证真实LLM、API、隐性语义故障或生产风险，虽已核全文仍保留L2。题面写2月但公开记录为3月。 [首公开依据](https://arxiv.org/abs/2603.01548) · [全文核查](https://arxiv.org/pdf/2603.01548v1)

### 检索覆盖及限制

覆盖：148条种子目录完整分流审计；59条详细筛选（35正式、14外围、9排除、1日期未分配），不将分流线索、自动候选0或搜索失败视为领域零结果。arXiv关键词、全文索引、邻月和精确ID查询；ICSE/ISSTA/FSE/ASE/ICST/ICLR/ICML/NeurIPS及重点机构分组定向查询，未实现arXiv完整分页、OpenReview历史日期、会议逐库枚举或55团队逐站。A阶段19条无ID被复核，5条获得非三月日期线索、其余14条无可靠三月首次公开证据，冻结种子审计不改。搜索排名片段无法估计召回率。L3、排除的具体理由见筛选记录；例如Testing with AI Agents及AEC领域能力研究不纳核心，传统软件测试生成、撤回论文和METR研究说明不计新增。

时间边界：按可核实arXiv公告编号月份暂归，提交日期另存。SWE-ABS、AgentFixer、EmCoop、Cloud-OpsBench二月提交但三月编号，暂归三月且更早公开证据尚不完备；尤其AgentFixer提交与公告间隔较长，须保留更正可能。AgentSuite七月PMLR正式源明确，但OpenReview验证挑战仍无法确定更早首次公开，未分配不计N。TrustBench一月Workshop已计，三月预印本不是新增；ATA及Sensei首次公开在2025年，三月正式或卷期另计。CAR-bench留一月迟到补录候选，CausalArmor留二月增补候选，均不改变已发布快照。后续月检索发现的线索不计三月。

版本：EmCoop/COOP²、EvoClaw/SWE-Milestone、TRAJEVAL/Coherence Collapse同标识合并，三月证据与后续修订分离。TRAJEVAL原始摘要可达、5月v2全文限作后续信息（L2）；Can AI Agents Agree?初版全文不可达、采用同月v2且实验计数歧义；Tool Affordance可达作者接受稿、明确初版PDF访问限制。Cloud-OpsBench后续754例/57类不倒填三月初版452例/40类；EnterpriseOps-Gym七月正式成绩不混用。AgentAssay结果口径不一致、Trace-Based Assurance未完成实证、Graph Self-Healing全mock、SkillTester示例非实测、AgentTrace位置偏差及EAGER初步证据，明确L2。L1重点核查主文方法/实验/局限，非完整逐行审稿。全部均未独立复现。引用量未统一查证，不作排序。

本期版本V1.0，核查日2026-12-18，冻结样本依据提交 `d6b622b73a537b053ad54b6e086b2e99d8250a4f`。本期为限定覆盖版；迟到研究以版本更正补录，不静默覆盖1月19、2月22或2026年度V1.0快照。

[筛选记录](https://github.com/bitifirefly/agentic-evaluation-research/blob/d6b622b73a537b053ad54b6e086b2e99d8250a4f/research/monthly/2026-03/screening.json) · [检索日志](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-03/search-log.md) · [核查分析](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-03/analysis.md) · [科研机会](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-03/opportunities.md) · [月度协议](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/MONTHLY-PROTOCOL.md) · [arXiv公告规则](https://info.arxiv.org/help/availability.html) · [Markdown原文](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/reports/2026-03-monthly.md)
