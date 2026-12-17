# M02-A · 初步审计分析

本阶段不是月度综述或冻结统计。9条有二月公告的存量候选，其中8条直接相关优先、1条外围建议；后续证据可能改变归月及纳入判断。2条既有研究版本排除于本月新增（Gaia2仍待复核独立贡献边界），1条时间未定。未改目录及历史快照。

| 存量线索 | 技术价值与后续核查 |
|---|---|
| [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](https://arxiv.org/abs/2602.02475v1) | M02-A 初筛：轨迹级可执行约束、失败步骤定位及分类。v1摘要为115条失败轨迹，8月v2为170条，不能混用。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666v1) | M02-A 初筛：将可靠性划分四维、12项指标；v1为14种模型，后续版为15种；需深读两基准适用限制。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [AgentNoiseBench: Benchmarking Robustness of Tool-Using LLM Agents Under Noisy Condition](https://arxiv.org/abs/2602.11348v1) | M02-A 初筛：注入可控用户及工具噪声并保持任务可解，适合故障驱动测试；需核对噪声效度。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [CAM: A Causality-based Analysis Framework for Multi-Agent Code Generation Systems](https://arxiv.org/abs/2602.02138v1) | M02-A 初筛：通过干预中间产物评估多智能体编码系统内部组件贡献，属于Testing of Agents；后续版指标变化，需版本化比较。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications](https://arxiv.org/abs/2602.22769v1) | M02-A 初筛：用真实及可扩展合成轨迹对Agent记忆子系统进行测试；需区分QA指标与下游行为正确性。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [Wink: Recovering from Misbehaviors in Coding Agents](https://arxiv.org/abs/2602.17037v1) | M02-A 初筛：来自生产轨迹的失常分类及异步纠偏，作者报告超万条轨迹和在线A/B；单次干预子集不代表全部失败。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [Configuring Agentic AI Coding Tools: An Exploratory Study](https://arxiv.org/abs/2602.14690v1) | M02-A 初筛：配置机制与仓库使用的描述性研究，v1样本2926，后续版2853且标题变化；未验证配置对质量的因果影响，建议L3。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks](https://arxiv.org/abs/2602.16313v1) | M02-A 初筛：跨会话相互依赖的记忆与执行回路测试，待查任务可控性与迁移性。 机构归属、正式版及更早公开线索待C阶段复核。 |
| [LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://arxiv.org/abs/2602.07962v1) | M02-A 初筛：固定任务语义、调控环境状态及上下文增长，对模型与Scaffold联合压力测试；待查环境代表性。 机构归属、正式版及更早公开线索待C阶段复核。 |

## 版本和边界
- AgentTrace一月 Workshop 已纳入；二月 arXiv 仅登记事件。
- Gaia2于2025年9月在Meta ARE公开核心基准；先保留版本关系、不重复计数，历史OpenReview精确公开时间未核实。
- CAR-bench 2601.22027 是一月潜在遗漏，登记补录待办，不修改已冻结1月19篇报告；ATA、AgentPex、COOP²不计二月（后者区分提交与公告）。
- AgentSuite具有评测审计价值，但最早公开日期待核，暂不归月。
- AgentRx v1 115条、v2 170条失败轨迹；可靠性论文v1 14模型、后续15模型；配置研究v1 2926仓库、后续2853，标题亦有变化。后续严格引用特定版本，不将后续结果倒填二月。

## 初步方法线索（非趋势结论）
由一月的重复运行、独立判据和轨迹观测，二月种子显示可继续研究多维可靠性度量、轨迹约束诊断、对中间产物实施干预、受控环境噪声、生产失常恢复及跨会话记忆测试。不声称这些方法于二月首次出现，也不据样本数计算环比。

## 下一检查点
M02-B1开放补检；再M02-B2会议与实验室来源；M02-C核查时间、团队、方法、实验和局限，正式对齐catalog；M02-D形成报告和网站。所有机会仅是候选研究问题，尚无实验或市场验证。

## M02-B1 · 新发现的研究（初筛，待C）

| 论文 | 初版机构 | 方法价值与待查限制 |
|---|---|---|
| [MAS-FIRE: Fault Injection and Reliability Evaluation for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2602.19843) | 中山大学（Zhuangbin Chen、Zibin Zheng等） | 将多智能体内部与协作层语义故障分为15类，对三种架构实施受控注入并区分不同层的容错行为。需核查注入是否真实、任务抽样和可迁移性；作者报告闭环架构对部分故障更稳健，不等于所有架构普遍优越。 |
| [From Flat Logs to Causal Graphs: Hierarchical Failure Attribution for LLM-based Multi-Agent Systems](https://arxiv.org/abs/2602.23701) | 中国科学院软件研究所、中国科学院大学、武汉理工大学 | CHIEF以层次因果图组织轨迹、合成中间判据回溯、反事实筛查根因。v1报告Who&When对照8种方法；需核查因果图边及反事实有效性、基准标注、12月修订差异。 |
| [Policy Compiler for Secure Agentic Systems](https://arxiv.org/abs/2602.16708) | 威斯康星大学麦迪逊分校、Langroid、Google（v1署名机构） | PCAS以事件依赖图和声明式规则实施调用前策略约束，与单纯提示词约束区分；需核查监视器覆盖和依赖追踪可靠性。10月v4更名Formal Policy Enforcement for Agentic Systems且作者变化，同一ID仅计一次。 |
| [DiLLS: Interactive Diagnosis of LLM-based Multi-agent Systems via Layered Summary of Agent Behaviors](https://arxiv.org/abs/2602.05446) | 香港科技大学、同济大学、东南大学、滑铁卢大学、苏黎世联邦理工学院 | 活动、行动及操作三个层次组织执行信息，并用交互式诊断支持开发者；论文用户研究提供可用性证据，需核查人数、任务、对照以及总结遗漏。CHI 2026会议记录已找到。 |
| [Benchmark Test-Time Scaling of General LLM Agents](https://arxiv.org/abs/2602.18998) | 卡内基梅隆大学（实验）；Meta（仅顾问） | 统一跨域环境对照串行与并行推理预算扩展，指出上下文限制和验证缺口。直接涉及评测有效性而非单一能力排行；需核查任务分布、预算定义和9月版本变化。 |
| [Capable but Unreliable: Canonical Path Deviation as a Causal Mechanism of Agent Failure in Long-Horizon Tasks](https://arxiv.org/abs/2602.19008) | 独立研究者 Wilson Y. Lee | 利用Toolathlon同一模型同一任务多次运行中成功和失败轨迹比较路径偏离，提出中途监控；需核查成功轨迹参考是否造成标签泄漏、因果识别以及替代正确路径。不因非名校排除。 |
| [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670) | BenchFlow主导；Ohio State、Stanford、CMU、UC Berkeley等跨机构（v1署名） | 对有无Skills及自生成Skills实施配对测试与确定性判据，支持组件质量评价；1月5日征集贡献为项目启动，2月10日研究结果发布暂归二月。v1摘要86任务/11领域/7配置，84任务结果子集；v4为87任务/8域/18配置，不能合并。 |
| [AgentDyn: A Dynamic Open-Ended Benchmark for Evaluating Prompt Injection Attacks of Real-World Agent Security System](https://arxiv.org/abs/2602.03117) | 圣路易斯华盛顿大学、约翰斯·霍普金斯大学（v1） | 开放动态环境安全基准，同时考察防护与合法任务完成，60任务、560安全测试用例。需核查模拟环境外部效度及评分规则；5月v3更名并增加作者。 |
| [The Landscape of Prompt Injection Threats in LLM Agents: From Taxonomy to Analysis](https://arxiv.org/abs/2602.10453) | UCLA、NTU、NVIDIA | 综述之外引入AgentPI情境依赖任务并对代表性防护实证比较，关注安全、效用和延迟的联合测量；需核查情境构造、指标及覆盖。 |
| [Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks](https://arxiv.org/abs/2602.20156) | 马克斯·普朗克智能系统研究所、ELLIS Tübingen、Tübingen AI Center、Snyk | 以202个技能与任务组合评估Skill供应链安全，同时报告正常任务效用；需核查任务代表性、执行隔离及跨框架效度。 |
| [Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak Without a Trace](https://arxiv.org/abs/2602.22450) | eBay | 本地测试床表明只看最后文本可能遗漏运行中网络副作用；把网络层证据作为判据，需核查模型单一、模拟设置及可泛化性。 |
| [Towards More Standardized AI Evaluation: From Models to Agents](https://arxiv.org/abs/2602.18029) | G42、独立研究者 | 将智能体评价视为测量与治理流程，讨论Harness、环境、评估错误及回归保障；作者明确未提出新指标或基准，暂作外围方法参考。 |
| [SoK: Agentic Skills -- Beyond Tool Use in LLM Agents](https://arxiv.org/abs/2602.20867) | 悉尼科技大学、CSIRO Data61 | 综述技能生命周期、系统设计、安全、治理和确定性评测，重点不限于质量工程，暂列外围，避免将转述SkillsBench实验重复视为独立实验。 |
| [LLM-Powered Silent Bug Fuzzing in Deep Learning Libraries via Versatile and Controlled Bug Transfer](https://arxiv.org/abs/2602.23065) | 尚未核查 | TransFuzz使用LLM测试PyTorch、TensorFlow、MindSpore等传统深度学习软件库，不研究Agent系统自身质量。方法可能迁移但不计本月直接研究。 |

### 值得进一步研究的组合
- MAS-FIRE与AgentNoiseBench：从工具/输入噪声拓展到智能体内部及协作层语义故障注入；需设立明确的故障注入有效性与独立oracle，比较同预算的随机与风险驱动方法。
- CHIEF与AgentRx、DiLLS：由扁平日志转向有语义的事件图、合成子任务判据、人工可理解的交互诊断；需以独立根因标注核查准确性及误归因。
- PCAS与Skill-Inject、AgentPI、Silent Egress：由最终文本判定拓展至授权状态、实际副作用和多个组件边界，防止正常任务被过度阻断；不得把有限实验推断为实际生产通用保证。
- SkillsBench配对评测：构造同一任务和环境下的Skill开关/版本差分测试，为持续质量保障提供方法基础；v1和后续版的统计口径不同。

以上均为方法关联和待检验假设，不代表领域新颖性、实验复现或商业可行性结论。

## M02-B2 · 定向补检方法线索（待C）

| 论文 | 初步证据与方向 |
|---|---|
| [MAS-ProVe](https://arxiv.org/abs/2602.03053) | Rutgers、Salesforce；ICML 2026；比较过程判据、粒度和上下文管理，负面结果提示单纯加入验证器不必然提高MAS可靠性，需核对原始实验及方差。 |
| [Unsafer in Many Turns](https://arxiv.org/abs/2602.13379) | Northeastern、Berkeley、UIUC、Virtue AI；ICML 2026；多轮工具安全基准及自动工具测试，为工具接入前安全质量验证提供候选思路；需核实效用和评价独立性。 |
| [AgentLAB](https://arxiv.org/abs/2602.16901) | Stony Brook；ICML 2026；面向长期交互的安全评估，以独立环境和安全判据检验系统行为，而非仅看最后文本。外部效度待核。 |
| [EVMbench](https://cdn.openai.com/evmbench/evmbench.pdf) | OpenAI、Paradigm、OtterSec；外围领域能力基准，其可执行状态判据和重放机制值得参考，但不计核心质量工程候选。 |

生产观察背景：[Anthropic 2月18日研究网页](https://www.anthropic.com/research/measuring-agent-autonomy)研究实际使用中的自主性和监督行为，有助于提出部署后的监控指标；非正式纳入论文，也不等于跨产品普遍结论。

值得C阶段重点考察：过程验证器自身的可信度与误判成本；跨多轮工具交互的持续安全测试；同一轨迹在独立判据与模型判据下的差异。与一月的观测相联系，但尚未证明方法领域首次出现或趋势增长。SWE-ABS暂归3月候选待公开史核实；AgentSuite日期仍未核实。覆盖不全，环比NA。
