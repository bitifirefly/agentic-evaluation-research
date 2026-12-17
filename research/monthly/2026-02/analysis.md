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
