# T01-E1 · 原创性反查记录

核查日 2026-12-19。与 [季度机会登记](opportunities.md) 配套。Q1 的论文与版本定位沿用 [D3 原文记录](d3-evidence.json) 和 [版本检查](d3-analysis.md)。下列外部资料只用来挑战当前选题，不回填历史样本，不授予月度证据等级，不作为已验证趋势、独立复现或采购证据。作者名按第一作者简记，日期指 arXiv 初次提交或页面所标版本，正式出版与更早公开时间未另核。未查明同行评审状态。

## 查找与保留办法

先固定 D3 提出的三个问题，再按可能推翻原创性的已有能力检索。网页检索以 arXiv 原文和厂商一手材料为主。保留能具体改变比较基线、否证宽泛主张或指出测量偏差的记录。排除二手排行、仅泛谈可靠性的材料和未能定位作者与方法的页面。英文定向检索，非穷尽综述。以下为复查用检索式摘要，搜索排序会改变。未查全代码、专利、中文文献、其他学术库和未公开工作。没有利用未检出结果断言全球空白。

| 目标 | 检索词组 | 必须考虑的替代解释 |
|---|---|---|
| A | agent reliability, outcome consistency, metric validity, variance, evaluation harness, re-grading, scoring versions, leaderboard | 改动可能修复原错误，也可能改变测量对象。平台版本变化、任务更换与算法缺陷须分开。 |
| B | agent benchmarks, final state, intermediate states, side effects, undone, commit, ledger, temporary violations | 全量账本可能已经足够。若看不到真实提交，恢复终态既不能证明从未提交，也不能证明一定违规。 |
| C | agent failure attribution, paired, same task, successful trajectories, contrastive, reference | 成功轨迹可得性、模型能力、训练集泄漏及标签构造都能制造表面优势。 |
| 工程 | grading bugs, agent evals, offline evaluation, regression, trace debugging, LangSmith Engine | 现有平台、简单规则或人工排查可能已满足需求。 |

## A · 重复测量指标

- **A1** Harsh Raj 等，[Consistency as a Testable Property: Statistical Methods to Evaluate AI Agent Reliability](https://arxiv.org/html/2605.10516v1)，[提交记录](https://arxiv.org/abs/2605.10516)，2026-05-11 v1，另有 11-07 v2。核 v1 §2 及轨迹一致性部分。作者用 U 统计量与核方法处理输出和轨迹一致性，并明确讨论 Rabanser 等的两种轨迹度量。统计定义已有研究，不能把再次提出一致性当增量，也不能把核相似度的性质强加给全部成功率。
- **A2** Yangze Liu，[Silent Instrument Errors Reorder Agent Leaderboards](https://arxiv.org/html/2611.04399v1)，2026-11-03 v1，§3.2–3.4、§5。作者审查 HAL 和 τ²-bench，报告漏评分、裁判动作混入轨迹、重评版本导致结果变化等问题，已建议报告评分覆盖、标记动作来源、固定版本并输出差异。与 SAgE 涉及的 HAL 生态有重叠，不将其当作独立验证 SAgE 公式的第二份实验。§3.3 同时限制 B 和 C 的日志可信度。
- **A3** Stylianos Psychias 等，[LLM Evaluation Discrepancies and How to Prevent Them](https://arxiv.org/html/2612.11906v1)，[提交记录](https://arxiv.org/abs/2612.11906v1)，2026-12-07 v1，§5–6。已讨论同名评测的规格差异、重复传播和 EvalSpec。可比性元数据作为基线。通用模型评测结果不能直接证明智能体发布门禁的有效性。

## B · 已撤销的副作用

- **B1** Jiapeng Li，[Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents](https://arxiv.org/html/2609.29095v1)，2026-09-24 v1，§3 Outcomes、§4 Grading。Limbo 在确定性沙箱区分全程已提交次数与最终保留次数，已补偿的重复操作仍计入，还检查非预期写入和旁及损害。它也分析延迟提交下的不可区分信息。直接否定“首先发现终态漏掉已撤销重复操作”。其执行恢复问题与事后审计的可判定范围要分开。
- **B2** Sungbin Im，[When Evaluators of AI Agents Disagree: An Empirical Study of Native Scoring, LLM Judges, and Commit-Boundary Checks on tau2-bench](https://arxiv.org/html/2611.14581v1)，[提交记录](https://arxiv.org/abs/2611.14581v1)，2026-11-10 v1，§3.3 及摘要。作者对 2160 个回合比较原生评分、两类模型裁判和提交检查。是否应写与是否已写的规则已识别文中 11 次禁止写入。作者明确限定该判定无法证明写入内容正确。与 A2 共用基准背景，未核实轨迹是否重合。

## C · 成功参照与诊断

- **C1** Samuel Yeh 等，[Tracing Agentic Failure from the Flow of Success](https://arxiv.org/html/2607.12747v2)，[提交记录](https://arxiv.org/abs/2607.12747v2)，2026-07-14 v1，10-10 v2。核 v2 §3–4，OAT 从成功轨迹学习动态模式，再检测失败轨迹的偏离。作为成功样本建模的对照，区别于推断时给每条失败轨迹配一条成功参照。
- **C2** Runchuan Zhu 等，[HPFA: Hypergraph-Based Paired Failure Attribution for LLM Reasoning](https://arxiv.org/abs/2608.02026)，索引日期 2026-08-03，仅取到 arXiv 索引摘要，固定版本与全文待核。作者已比较失败路径与成功参考路径的超边，报告涉及数学和智能体编程。配对思想已有直接竞争，不能从摘要推断其是否已控制同模型、路径多样性与参考缺失。
- **C3** Jiale Liu 等，[Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?](https://arxiv.org/abs/2607.09996v2)，2026-07-10 v1，10-09 v2，取 v2 摘要。已有精确重放成功前缀再注入故障的标签构造。不能把注入点等同于自然失败中最早可修复的步骤。区别于 Q1 中 AgentRx 与 CHIEF 使用的 Who&When，未确认两代数据集间独立性。

## 一手工程资料

- **P1** Anthropic Engineering，[Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)，页示 2026-01-09，采用核查时可见内容。任务与评分器段落给出文件路径、精度等导致误判的案例，建议阅读轨迹并核对评分。适用 A、B。企业自述可以证明有人处理此类问题，不能估算普遍程度。示例同时改变了测试配置，不能归出单一修复效果。
- **P2** LangChain，[Evaluation types](https://docs.langchain.com/langsmith/evaluation-types)，动态文档，首发未知。离线版本比较与历史样本回测是已有功能。A、B 的增量需与这些能力结合自定义规则比较，不从文档缺项推断产品做不到。
- **P3** LangChain，[How We Built LangSmith Engine, Our Agent for Improving Agents](https://www.langchain.com/blog/how-we-built-langsmith-engine-our-agent-for-improving-agents)，页示 2026-05-19，§3 及前序筛查。厂商已描述扫描轨迹、深查可疑案例与代码、发现重复问题的流程。C 需证明可验证的定位收益。没有直接测得该产品精度、部署成本或购买意愿。

上述八篇学术材料与三份工程材料都是选题对照，单篇有多处用途时只留一个编号。外部作者结果未由 AER 复现。未运行任何外部代码。
