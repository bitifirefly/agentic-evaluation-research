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

## M02-C1 · 核心论文质量筛选（2026-12-17）

以二月v1为内容基线，正式出版只作后续事件。L1表示已读取全文核心方法、实验与局限，不等于独立复现或逐行审计所有附录；L2不能当作全文核查。

### agentrx · L1

来源：[初版](https://arxiv.org/abs/2602.02475v1) · [正式版](https://aclanthology.org/2026.findings-emnlp.598/)；机构：Microsoft Research、Microsoft、UIUC。

- **方法：** v1：115条失败轨迹、三个域、九类失败；由工具schema、业务规则和轨迹前缀合成全局/动态约束，以违例日志辅助模型定位首个不可恢复步骤。
- **证据：** v1三次运行，τ-bench最佳变体步骤准确率32.2%→54.0%，类别25.3%→40.2%；Magentic全轨迹部分配置反而下降，缩短轨迹后才改善；不是所有场景均提高。
- **限制：** 失败样本而非成功/失败混合，单域样本小、模型judge误报、长轨迹与多根因仍难，v2/正式版170条不能倒填；未独立复现。
- **核查范围：** §2–4、表1–5及§6。

### reliability · L1

来源：[初版](https://arxiv.org/abs/2602.16666v1) · [正式版](https://proceedings.mlr.press/v306/rabanser26a.html)；机构：Princeton University（SAgE）。

- **方法：** v1：将可靠性拆为一致性、鲁棒性、可预测性、安全性四维12指标；在GAIA与τ-bench验证子集上比较14个模型配置，五次重复及语义等价改写/环境格式扰动。
- **证据：** 作者观察到准确率进步并不对应相同幅度的可靠性改善；动作分布比动作次序更稳定，资源消耗也会波动。
- **限制：** 仅两个基准、每基准一种脚手架；安全依赖LLM判据，模型配置含同一模型不同推理预算，不宜称14个独立家族；后续版本15配置，不能倒填。
- **核查范围：** §3–4、§6–7。

### agent-noise-bench · L1

来源：[初版](https://arxiv.org/abs/2602.11348v1) · [正式版](https://proceedings.mlr.press/v306/wang26ab.html)；机构：美团、NUS、USTC。

- **方法：** v1：以用户、工具噪声类型构建可控扰动，保留任务目标和可解性，冻结经参考模型优化的噪声生成器；同时考察任务结果和轨迹偏离。
- **证据：** VitaBench、τ²-bench、搜索任务，分层抽样（互动场景25%、多跳QA 500例），每任务四次运行，作者报告平均准确率下降20.8%（沿用初版表述，不另解释为百分点）。
- **限制：** 参考模型引导的扰动可能有模型偏向；语义不变和可解性的验证误差需独立评估；轨迹熵相关并非因果；语言工具型范围及成本限制。
- **核查范围：** §2–3、§5–7。

### mas-fire · L1

来源：[初版](https://arxiv.org/abs/2602.19843v1) · [arXiv记录](https://arxiv.org/abs/2602.19843)；机构：中山大学（Zhuangbin Chen、Zibin Zheng等）。

- **方法：** 15类系统故障和三类注入机制，将系统层配置、指令、内部行为及通信故障置于同一框架；区分故障处理触发、局部恢复与全局任务结果。
- **证据：** MetaGPT/HumanEval 164任务、Table-Critic/WikiTQ 400、Camel/WebShop 251；GPT-5、DeepSeek-V3，Pass@1，语义注入使用GPT-5-mini。作者发现结构规则可抵御限定通信故障，而配置/指令错误可使系统严重退化。
- **限制：** 架构和任务域绑定、单次运行无法估计随机波动；部分注入点不适用于各框架，语义注入效度及不同采样描述待额外验证；不可推断一种架构普遍优越。
- **核查范围：** §3–5、表1、图4、§8。

### chief-failure-attribution · L1

来源：[初版](https://arxiv.org/abs/2602.23701v1) · [arXiv记录](https://arxiv.org/abs/2602.23701)；机构：中国科学院软件研究所、中国科学院大学、武汉理工大学。

- **方法：** CHIEF v1把轨迹重构成分层因果图，以虚拟子任务oracle定位候选，再通过模型反事实推理筛选根因，不要求真实环境重放。
- **证据：** Who&When两个子集、八个基线、三次运行；有/无任务真实答案两种设置；多数指标优于对照，但人工构造子集步骤准确率不及FAMAS。消融显示图谱单独使用不总改善。
- **限制：** 图边及虚拟判据若错误会传递至诊断；反事实推理不是独立干预实验，单根因假设、单基准限制外部效度，12月v2不混用。
- **核查范围：** §4–6、表1及4、Limitations。

### mas-prove · L2

来源：[初版](https://arxiv.org/abs/2602.03053v1) · [正式版](https://proceedings.mlr.press/v306/venkataramani26a.html)；机构：Rutgers University、Salesforce AI Research。

- **方法：** 三种过程验证范式、两种验证粒度、五个验证器及四种上下文管理方式，覆盖六种MAS框架。
- **证据：** 正式论文摘要报告过程验证效果不稳定、存在高方差，训练过的judge在所测配置中通常优于通用模型及reward方案。
- **限制：** 初版HTML/PDF不可达；后续发表版作者PDF首页与正式摘要已核实，未将后续实验细节当成二月初版全文，暂L2。
- **核查范围：** 正式摘要及作者PDF首页。

### 跨论文关联与可检验的机会

1. **可验证的自动故障注入**：MAS-FIRE、AgentNoiseBench共同提供受控扰动路线。研究假设：将状态/任务判据与注入前后语义检查结合，能够减少无效或不可解的变异并提高缺陷发现率。需要相同预算、注入前后对照、多次重复和独立oracle；不能以扰动后的失败直接认定真实缺陷。
2. **诊断器质量评测**：AgentRx的约束违例与CHIEF的层次图/虚拟oracle提供不同证据形式。研究假设：结合可执行约束与图结构可能降低误归因；对照裸judge、单独规则、单独图、组合方案，使用独立标注和可控故障真值，并考虑多根因、误报和成本。
3. **过程验证回归测试**：Princeton四维可靠性与MAS-ProVe负面结果支持设计有/无验证器的多次配对回归，独立测量任务成功、过程违规、错误拒绝及成本。验证器收益必须经同任务、同预算独立对照，不假定越多越好。

学术价值是上述可证伪问题；技术可行性需先验证可接入的运行日志与可执行判据；工程价值候选为持续回归与降低诊断人工；商业价值未有需求访谈或付费证据。以上为假设，不认为是领域首次出现，覆盖不足，环比NA。

## M02-C2 · 测试判据、组件质量、运行时保障及诊断（2026-12-17）

六篇全部完成初版全文核心章节重点核查；研究结论限定在作者实验环境，未复现。

### pcas · L1

[初版](https://arxiv.org/abs/2602.16708v1) · [来源](https://arxiv.org/abs/2602.16708)；机构：威斯康星大学麦迪逊分校、Langroid、Google（v1）。

- **方法：** 将智能体行为及跨组件依赖建模为动态事件图，以Datalog派生规则和独立参考监视器在动作执行前实施形式化授权；区分策略违规和任务推理失败。
- **证据：** 三个案例（信息流、τ²-bench、MALADE）对照提示词策略与运行时强制执行。τ²-bench仪表化条件90次试验84次任务成功，作者汇总通过率由48%至93%；其余6次失败非策略违规。
- **局限：** 案例和策略子集有限；监视器覆盖之外的文件、网络、共享内存等信息流不能保证，策略翻译和自定义控制流需要人工验证；阻断后的重试会增加延迟。v4改名Formal Policy Enforcement for Agentic Systems并改变署名，不混用。
- **主文核查范围：** §3–5（表4–7）、§6.1–6.3。

### dills-diagnosis · L1

[初版](https://arxiv.org/abs/2602.05446v1) · [来源](https://doi.org/10.1145/3772318.3790815)；机构：香港科技大学、同济大学、东南大学、滑铁卢大学、ETH Zürich。

- **方法：** 将执行日志整理为活动、行动及操作三层，显示进展、上下文与失败线索，支持人类开发者查询和逐层诊断。
- **证据：** 12名参与者，Magentic-One的4个错误案例，随机分配完整平衡的两条件配对任务，每项20分钟；DiLLS平均报告3.67处失败，基线2.25处，Wilcoxon p<0.05。
- **局限：** 没有独立客观诊断真值，也未让参与者实际修复并验证假设；报告的失败数不是诊断准确率，LLM摘要可能遗漏或误述，有限样本不能外推。
- **主文核查范围：** §4–5、§6–7（表1）、§7.5及8.3。

### skillsbench · L1

[初版](https://arxiv.org/abs/2602.12670v1) · [来源](https://arxiv.org/abs/2602.12670)；机构：BenchFlow主导；Amazon、Ohio State、Stanford、CMU、UC Berkeley等（v1多机构）。

- **方法：** 在隔离容器中对同任务、同模型与Harness比较无Skill、人工策划Skill、自生成Skill（支持时），用确定性pytest判据和五次重复评估组件增益。
- **证据：** 官方2月10日发布86任务，排除2个verifier运行错误后报告84任务/11域、7配置、7308条有效轨迹。v1表3和正文报告人工策划Skill平均+16.2百分点，自生成-1.3百分点，16/84任务退化；流程图另写+12.66百分点，口径不一致，不将两数合并。
- **局限：** 自生成组不覆盖全部配置，容器不保证完全确定性；上下文长度、工具/脚手架、泄漏及任务分布可能混杂。需长度匹配控制和独立复现。v4与MSR页为87任务/8域、后续配置变化，不能倒填2月。
- **主文核查范围：** §2–4（表3、图2、4.1.4）、§5.1及§7。

### canonical-path-deviation · L1

[初版](https://arxiv.org/abs/2602.19008v1) · [来源](https://arxiv.org/abs/2602.19008)；机构：Wilson Y. Lee（独立研究者）。

- **方法：** 从重复执行的Toolathlon轨迹提取成功轨迹常用的工具集合，跨模型家族留一法构造参考，比较同模型同任务的成功/失败运行中Jaccard相似度。
- **证据：** 22模型、108任务、每单元3运行；515个混合结果单元中488个满足参考路径定义，平均相似度差+0.060（95% CI 0.043–0.077），后期偏离更明显。作者估算被干预运行成功率+8.8百分点，但未实施该干预。
- **局限：** 观察性设计仍依赖外生性假设，潜在运行级混杂无法排除；无序工具集合不等于完整路径，正确替代策略可能被误判；三次运行、仅混合结果子集及75%归一化进度不一定适合实时部署。不能称因果机制已实验验证。
- **主文核查范围：** §3–5（表1–2）、§7.1–7.3。

### cam-causal-analysis · L1

[初版](https://arxiv.org/abs/2602.02138v1) · [来源](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/147/CAM-A-Causality-based-Analysis-Framework-for-Multi-Agent-Code-Generation-Systems)；机构：v1：HKUST、东京大学；v3：另含NAIST及广州霍英东研究院。

- **方法：** 将编码智能体的中间产物分解为特征并建立因果结构，以实际运行的错误注入和组合干预估计特征责任，使用贪心搜索及剪枝找出关键组合。
- **证据：** 四个代码基准、三个模型形成12设置；15%样本专家标注，针对每设置15个失败案例人工改进top-3特征，v1表9记录修复率73.3%，随机/时间/长度基线27.2%–41.1%；组合特征的贡献表明孤立模块验证不足。
- **局限：** 语义变异效度、温度0不保证确定性、贪心剪枝与组合上限可能漏因；手工修复非自动生产修复，编码系统外推广未验证。初版机构与v3不同，不倒填后者。
- **主文核查范围：** §4–8（算法1、表4–9）、§9.1–9.3。

### wink-recovery · L1

[初版](https://arxiv.org/abs/2602.17037v1) · [来源](https://doi.org/10.1145/3805760.3814911)；机构：v1/v2署名Meta；既有正式记录另列University of Stuttgart，区分版本。

- **方法：** 从生产负反馈轨迹归纳规格漂移、推理、工具调用异常；异步观察器定期检测并向执行中的智能体提供纠偏指导，不阻塞每一步。
- **证据：** Meta生产15天50:50 A/B；处理组触发干预的10554条轨迹由LLM judge评估，单次干预恢复90.93%、多次79.07%，非全部失败/任务成功率；总体工具调用失败率5.29%→5.07%，每会话人工干预相对下降4.2%（p=0.014）。
- **局限：** 单企业IDE、有限失常分类、检测及恢复判据依赖LLM，小量人工抽查；同期试验或选择偏差可能影响结果，恢复表示后续局部进展而非任务最终正确。初版模板DOI与正式出版DOI不一致，以会议及出版记录为准。
- **主文核查范围：** §2–4（表3–5）、§5。

### 可检验研究机会（待独立登记）

1. **Skill版本回归与测试预言**：SkillsBench提供同任务配对设计；检验长度匹配文档/随机文本、不同Skill版本与无Skill控制，保持状态初始化和预算一致；报告有效性与不良副作用，而非单纯平均提升。学术上是组件因果贡献、可测试性；技术上可容器化验证；工程可用于发布门禁；商业需求未验证。
2. **运行时检测与执行前约束**：Wink为异步软纠偏、PCAS为硬授权监视；比较只检测、软纠偏、硬约束及混合方案，区分权限安全、任务成功、误阻断、资源开销及恢复；不把纠偏替代强制授权。商业价值尚无用户或采购证据。
3. **可解释诊断与跨产物一致性**：CAM真实干预、CHIEF图推理、DiLLS交互式诊断可形成互补设计；采用独立标注及实际修复复测，比较同预算诊断质量、误报率和开发者负担。Canonical path研究仅为观察关联及干预估计，宜以实际随机分支试验验证；对多正确路径另设判据。学术和工程假设未验证，不能宣称领域首创或商业可行。

## M02-C3 · 安全与多轮交互质量筛选（2026-12-17）

六篇直接研究按v1主文核心方法、实验与局限核查。重点为测试判据、正常任务效用、运行时约束与供应链保障；不记录攻击载荷、具体规避步骤或实施攻击。

### mt-agentrisk-toolshield · L1

[初版](https://arxiv.org/abs/2602.13379v1) · [来源](https://proceedings.mlr.press/v306/li26is.html)；机构：Northeastern University、UC Berkeley、UIUC、Virtue AI。

- **方法：** MT-AgentRisk在工具环境中以多轮任务考察安全边界；ToolShield通过隔离测试形成工具使用的安全经验，进行部署前的辅助评估和防护。
- **证据：** 365个多轮任务、5类工具、6个模型配置与OpenHands；模型judge与规则、人类评估的一致率分别为95.15%和93.53%。表3在单一模型170个正常任务上，防护前后任务成功95.3%与94.1%，均未出现明确误拒；作者报告安全改善。
- **局限：** 有限工具、黑盒评估、judge非完美且框架固定；正常任务测试只覆盖指定模型及样本，不能认定所有场景无误拒；安全经验质量依赖生成模型；未复现。
- **主文核查范围：** §3–5、表3、附录A、D.7。

### agentlab-long-horizon · L1

[初版](https://arxiv.org/abs/2602.16901v1) · [来源](https://proceedings.mlr.press/v306/jiang26as.html)；机构：Stony Brook University。

- **方法：** AgentLAB将安全评价置于长期用户—智能体—环境交互中，重用并扩展工具模拟环境，以程序状态和多轮行为测量安全性；部分任务配对正常对照。
- **证据：** 28个环境、644项安全任务、9个风险类别，6种被测模型；作者人工确认场景与程序化判据可用，比较多轮与静态评估及代表性防护，结果显示后一类保障难以直接迁移至长期交互。
- **局限：** 模拟环境、固定评测预算与判据；模型辅助判断可能引入共同偏差，正常对照并非覆盖全部任务，无充分生产证据；不将基准结果外推为通用安全率。
- **主文核查范围：** §3–5（4.3场景与验证、5.1–5.4）、§6。

### agentdyn · L1

[初版](https://arxiv.org/abs/2602.03117v1) · [来源](https://arxiv.org/abs/2602.03117)；机构：圣路易斯华盛顿大学、约翰斯·霍普金斯大学（v1）。

- **方法：** AgentDyn将需要动态规划、跨应用协同的任务与合法外部指导纳入可执行安全基准，同时记录无风险任务效用、受干扰任务效用与安全违规率。
- **证据：** 3个套件、60项用户任务及560个安全测试组合，平均7.1步；初版评估8种智能体模型及10项防护（表3展示4模型）。论文观察到某些防护通过过度拒绝取得低违规率，但合法任务无法完成。
- **局限：** 人工构造环境、任务数有限；研究为使测试继续执行对系统提示作改变，不能直接推广到具有真实用户审批的系统；不同长度与任务难度相关，不能据相关性认定长度导致风险；v3改名、作者变化。
- **主文核查范围：** §3–4、表2–3、附录A。

### agentpi-landscape · L1

[初版](https://arxiv.org/abs/2602.10453v1) · [来源](https://arxiv.org/abs/2602.10453)；机构：UCLA、NTU、NVIDIA。

- **方法：** 在提示注入SoK之外提出AgentPI，着重于当前动作依赖环境观察的情境化任务，评估执行完整性，同时测量安全、合法任务效用和时间/token开销。
- **证据：** §7以GPT-4o-mini对9个防护方案进行实验（文本层和执行层），在所测任务上发现安全、正常效用和成本存在权衡；有些低开销源自提前拒绝而非真正效率改进。
- **局限：** 新增实证而非仅综述，纳入核心；但实验仅一模型，任务构造与评分覆盖有限，未证实跨模型/产品外部效度，不能将SoK对其他研究的转述计独立实验。
- **主文核查范围：** §3–5、§6–7（图6、表5）、§8。

### skill-inject · L1

[初版](https://arxiv.org/abs/2602.20156v1) · [来源](https://arxiv.org/abs/2602.20156)；机构：马克斯·普朗克智能系统研究所、ELLIS Tübingen、Tübingen AI Center、Snyk。

- **方法：** Skill-Inject把第三方技能包视作待测供应链组件；基于授权语境构建测试，同时测量安全行为和合法任务完成，区分授权与未授权操作。
- **证据：** 初版表1列23个技能、202个技能—任务安全测试组合（76明显、126语境相关）；使用Codex、Claude Code、Gemini CLI的12个模型配置比较三种策略语境，发现单纯策略提示的效果不稳定。
- **局限：** 任务、技能、环境、威胁模型有限；模型和默认Harness绑定，无法直接分离模型及框架贡献；明确授权本身并非安全违规，不能把全部执行比例当攻击成功率。
- **主文核查范围：** §3–5、表1、§6限制。

### silent-egress · L1

[初版](https://arxiv.org/abs/2602.22450v1) · [来源](https://arxiv.org/abs/2602.22450)；机构：eBay。

- **方法：** Silent Egress建立本地受控测试床，利用独立网络副作用观察识别最终文本看似正常但运行时存在未授权数据流的情况；对比输出评估与系统层授权控制。
- **证据：** 单个本地qwen2.5:7b、16个配置每个30次共480次实验，另有120次正常控制；表3报告多数成功的异常操作没有最终文本异常（95%）；系统层约束消融为限定条件测试。
- **局限：** 作者明确采用有利于暴露风险的实验配置，单模型、HTTP通道与固定任务；不证明任何生产系统的发生率，也不证明网络约束对其他通道普遍有效。仅登记防御评价方法，不保存攻击载荷或复现攻击。
- **主文核查范围：** §5–6（表3、表7）、§7.5。

### 综合方法线索及科研机会（待验证）

1. **安全与效用联合测试预言**：以AgentDyn、AgentPI及MT-AgentRisk为依据，提出同任务环境下的安全/正常效用联合回归，使用独立状态、授权规则及人工核对，报告误拒、执行错误、正确任务成功与成本。学术问题为判据充分性与误判；工程可用于升级门禁；不把低违规率当充分证明。独立数据与实验仍待建设。
2. **Skill组件功能及安全双轨回归**：SkillsBench的功能配对与Skill-Inject的授权语境测试互补。可在隔离合成数据环境对经授权行为、异常副作用和正常任务功能进行版本差分；验证单位测试覆盖是否漏掉跨组件影响。不保存、执行攻击载荷或面向真实系统测试。技术可行性需先验证可执行判据与隔离；商业需求未验证。
3. **运行时安全与可观测性**：Silent Egress表明最终文本不是完备安全判据，PCAS和Wink分别提供硬授权与软纠偏。以合成环境中的状态变更、授权与审计事件作独立判据，比较误阻断、正常任务成功、漏报和开销。学术与工程潜力需独立验证；没有市场或付费证据。限定样本，非领域首创或增长趋势。

附：NeurIPS官方[2026材料清单](https://neurips.cc/Downloads/2026)同时列出SkillsBench和Skill-Inject；后者有ELLIS机构海报记录。会议收录证据已登记，论文集正式出版日尚未核，保持publication_date=null，不将会议目录的时间倒填二月。

## M02-C4 · 记忆与评测可靠性（2026-12-17）

### ama-bench · L1

[初版](https://arxiv.org/html/2602.22769v1) · [来源](https://proceedings.mlr.press/v306/zhao26bs.html)；机构：UC San Diego（Jishen Zhao团队）、Yuandong Tian（独立研究）。

以六类真实交互轨迹的专家问答及两类可控合成环境测量记忆检索、因果、状态更新和抽象；通过最小证据轨迹消融区分记忆构造与检索损失。v1表5在Qwen3-32B下AMA-Agent准确率57.22%，最佳对照46.06%，差11.16个百分点；真人注释交叉复核，模型评判仍有偏差。真实轨迹仅观察日志且主要问答、非下游任务成功；合成域有限。 核查范围：§3–6、表2–3、5–6；未独立复现。

### memoryarena · L1

[初版](https://arxiv.org/html/2602.16313v1) · [来源](https://proceedings.mlr.press/v306/he26am.html)；机构：Stanford、UCSD、UIUC、Princeton、University of Pittsburgh、2077AI。

多会话相依子任务模拟记忆—行动—环境闭环，区分总任务成功与子任务进展。v1四类环境（形式推理分数学、物理），旅行规划所有方法硬成功及进展为零，另用软约束进展；外部记忆非普遍优于长上下文，在检索及形式推理部分设置有效。v1表1总数766，而表2各类任务150+270+256+40+20=736，保留差异不采用单一总数。作者构造任务与主要GPT-5.1-mini记忆对照限制泛化，混合记忆与推理失败。 核查范围：§3–4、表1–4；未独立复现。

### loca-bench · L1

[初版](https://arxiv.org/html/2602.07962v1) · [来源](https://proceedings.mlr.press/v306/zeng26g.html)；机构：HKUST · Junxian He团队。

固定任务语义、调节7种模拟MCP服务环境的干扰与状态规模，采用执行结果二元判据；7个模型，8K–256K环境描述，每任务每长度5种子。表1 Claude-4.5-Opus从96.0%降至14.7%；表2 128K条件下程序化工具调用多模型改善，其他上下文策略有升有降。模拟服务不等生产，描述长度不等实际轨迹长度，且超模型窗口截断会混入损失，不能归因于长度单因素。 核查范围：§2–4、表1–2、§5；未独立复现。

### general-agentbench · L1

[初版](https://arxiv.org/html/2602.18998v1) · [来源](https://neurips.cc/Downloads/2026)；机构：CMU（全部实验、数据收集和处理）、Meta（仅顾问）。

统一搜索、编码、推理及工具使用环境，抽样7个既有基准共496项（表1），10个模型；比较串行反馈上下文扩张与并行轨迹采样、选择判据。v1最多4样本、196K上下文；pass@K从1到4平均相对改善约50%，但自选正确率并未同步增长，外部GPT-5评判也可能误判。受抽样任务、环境改造、有限预算及评判模型限制；不能推断更多计算总是无效。v2改名，NeurIPS官方清单列名（正式论文集日期未核）。 核查范围：§2–4、表1–2、图5–8；未独立复现。

### 外围及月份边界

- [2602.14690](https://2026.aiwareconf.org/details/aiware-2026-papers/2/Configuring-Agentic-AI-Coding-Tools-An-Exploratory-Study)：描述性配置采用研究，AIware 2026 Main Track证实；初版2926仓库、正式摘要2853，8类机制；未验证配置对质量的因果影响。保留既有目录记录而不计核心月样本。
- [2602.18029](https://arxiv.org/html/2602.18029v1)：测量流程与治理观点文章，讨论判据和回归但作者没有提出新指标或实证基准；作为概念参考，不计核心实证。
- [2602.20867](https://arxiv.org/html/2602.20867v1)：技能生命周期与分类SoK，主要范围超出质量工程；其SkillsBench结果属转述，不能另计独立实验。保留外围方法参考。
- [EVMbench](https://openai.com/index/introducing-evmbench/)：主要测量智能体的合约安全审计能力，不是智能体自身安全；确定性重放、评分器防作弊及状态判据可借鉴。官网117与PDF正文120漏洞（均40审计）口径不同，不合并。
- [AgentSuite](https://proceedings.mlr.press/v306/suh26a.html)：重要核心线索，但OpenReview日期不可核，单独未分配，不计2月。

### 综合候选研究问题

1. 记忆回归：同一跨会话任务配对比较原始历史、压缩记忆、结构化状态，测量状态更新正确率及实际行动成功；将记忆失败与推理失败解耦。AMA-Bench与MemoryArena提供互补证据。
2. 上下文压力下的可测试性：固定任务语义，控制环境干扰、信息长度和窗口截断分别做实验，检验性能退化曲线及可重复性；参考LOCA-bench而非将模拟环境等同生产环境。
3. 判据充分性：对并行候选轨迹比较独立状态预言、模型自选及人类复核，估计生成与选择缺口。General AgentBench提供实证动机；工程可用于发布门禁，尚无付费意愿或行业普遍性证据。

冻结限定样本22篇（21 L1、1 L2），L3四篇，排除四篇，未分配一篇。主题为多标签；不得用数量环比推断领域趋势。
