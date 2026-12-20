# 五月初筛分析 · M05-R1

以下仅为原文摘要和引文回查所得问题。研究结果均待深读，不作独立验证、趋势或商业需求结论。[审计与范围](search-log.md) · [四月交接](../../trends/2026-04/handoff.md)

## 优先检验判据的证据来源

[结果证据边界](https://arxiv.org/abs/2605.10448)指出，点击保存不保证改对了指定记录。作者提出先说明每项任务要保存哪些证据，再检查实际运行记录。[OpenComputer](https://arxiv.org/abs/2605.19769)引入真实应用的状态检查端点、检查器改进及轨迹记录。[AuditRepairBench](https://arxiv.org/abs/2605.04624)研究修复选择接触评测信号后排名的变化。三者暂作问题关联，无直接继承推断。

对四月 O01 的影响是需要分开检验三件事。运行是否留下足够证据，检查器是否读对状态，待测系统是否曾用同一信号选择输出。建议把证据缺失单列为不可判定。在等终态合法绕行、短暂违规和误写其他对象上，比较独立真值下的误放行、误拒及拒判。检查器改进与最终验收若共享规则或样本，需补留出任务与盲审。

## 三个四月补检入口的独立判断

|初版|直接相关依据|R2 应寻找的反证|
|---|---|---|
|[Harness-Bench](https://arxiv.org/abs/2605.27922v1)|跨模型比较执行框架配置，贴近组件回归|预算、工具、权限及恢复方式是否同时变化。v2 已改题，不重复计数|
|[WildClawBench](https://arxiv.org/abs/2605.10912v1)|原生执行框架、容器与混合判分，可检验长任务复现条件|容器外服务和隐状态能否重置，裁判与规则冲突如何处理|
|[Consistency as a Testable Property](https://arxiv.org/abs/2605.10516v1)|对输出一致性和轨迹稳定性分别建模|语义等价如何确认，合法多路径是否被误罚，持续答错是否仍高分。11月修订另记|

## 覆盖、诊断与复现

[结构覆盖](https://arxiv.org/abs/2605.26521)将角色、工具允许边、禁止边和委托边转化为生成义务，运行时核对证据。O02 可检验同一结构覆盖率下，部分提交、过期状态和重复副作用是否仍然漏检。需区分禁止边被尝试并拒绝、实际越权和没有触发。与[连续评估的预测区间](https://arxiv.org/html/2605.19779v1)所说的统计覆盖分开。

[技能配对轨迹](https://arxiv.org/abs/2605.11946)可为 O03 增加过程对照，但同任务有无技能仍可能受采样差异影响。O04 回查 [MINTEval](https://arxiv.org/abs/2605.18565) 的外部事实变化与行动后果。O05 用 [Rollout Cards](https://arxiv.org/abs/2605.12131) 查可重放的最低记录条件。O06 对照 [AgentTrust](https://arxiv.org/abs/2605.04785) 的动作前拦截与 [AgentForesight](https://arxiv.org/abs/2605.08715) 的失败预警，不能合并为同一终点。R2 再登记成本、竞争风险和商业证据。

## 给 T01 的可回查线索

下表是初版参考文献中的明确引用。仅确认书目关联，未确认方法继承、团队独立或实验复用。沿用四月线索编号，暂未写入正式关系网络。

|五月来源及定位|历史记录|核查方向|
|---|---|---|
|[MASPrism](https://arxiv.org/html/2605.07509v1) §2.1.2、§2.1.3、§6.2|[三月多视角归因](https://arxiv.org/abs/2603.25001)|RT-C1-01，标签和故障单位是否相同|
|[Counterfactual Trace Auditing](https://arxiv.org/html/2605.11946v1) §2，参考文献10|[三月 SkillTester](https://arxiv.org/abs/2603.28815)|RT-C1-02，区分技能效用和授权|
|[Consistency](https://arxiv.org/html/2605.10516v1) §1、§3|[二月可靠性研究](https://arxiv.org/abs/2602.16666)|RT-C2-04，独立重复与语义扰动分列|
|[Harness-Bench](https://arxiv.org/html/2605.27922v1) §2|[四月 ClawMark](https://arxiv.org/abs/2604.23781)|RT-C2-06 仅作回查，引用长程环境不足以证明测量记忆行动一致性|

别名备忘：[AgentHijack](https://arxiv.org/abs/2605.25707) 与 [ICML](https://proceedings.mlr.press/v306/sun26ba.html) 题名和六名作者一致。LongMINT / MINTEval、MCPShield / Content-Aware Attack Detection、Harness-Bench 两题名分别按同一编号归并。R2 核查各版本实质差异。五月不开展季度分析。
