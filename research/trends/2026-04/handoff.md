# M04 → T01 月度交接 · 2026-12-20

冻结提交 d0e95a9b6969f289a96a398ce134c7cf42202066，筛选 blob 6486937c3cb39f5f0b46d0b4bc1aef4112bcd16b。沿用 v0.3 试行口径与 Q1 原编号。以下仅列候选回查入口，包含暂缓项。无新增正式边、等级或趋势认定。独立团队与独立证据分母未知，未做第二人复核。

[筛选](../../monthly/2026-04/screening.json) · [覆盖和修订](../../monthly/2026-04/search-log.md) · [研究机会](../../monthly/2026-04/opportunities.md) · [综述](../../reports/2026-04-monthly.md)

|线索|问题|四月目录 ID|限制|
|---|---|---|---|
|RT-C1-01|失败归因|traceelephant, errorprobe|定位有证据，修复后因果复测不足|
|RT-C1-02|Skill 效用|skill-usage-wild|检索策略与组件效果需分离|
|RT-C1-03|Skill 授权|skills-credential-risk, permission-gate|组件风险与动作权限的单位不同|
|RT-C2-04|重复执行|divert, logjack-evaluation|共享前缀与独立重复不可合并|
|RT-C2-05|动作前约束|permission-gate, embodied-runtime-governance|区分事前拒绝、执行中发现与恢复|
|RT-C2-06|记忆与行动|clawmark|轮次变化和事实更新尚未解耦|
|RT-C2-07|多智能体协调|agentwebbench, sentinelagent-delegation|责任分解与委托检查的真值不同|
|RT-C3-08|外部扰动|clawmark, helm-libero-recovery|自然变化与随机干预分列|
|RT-C3-09|受控故障恢复|toolmisusebench, helm-libero-recovery|工具与模拟操作的恢复分母不同|
|RT-C3-10|置信度校准||未确认同终点证据，留空|
|RT-C4-11|外部副作用|auditable-agents, sovereign-agentic-loops, resilient-write|仅供回查，日志重放无法证明业务等价|

优先核对 O01（aj-bench、clawmark）的独立真值及合法路径误拒。与 O02 部分提交、O04 过期状态做迁移对照。O03 留出技能版本，O05 按根任务分组，O06 分离规则与裁判。未据此更改 T01 既有重点选题或认定新颖性。

版本去重沿用 arXiv 主号。ToolMisuseBench 后续扩样不改变四月初版结论。YC-Bench 转三月迟到队列，AgentSuite 及两条公告月界待核。检索未全量分页，不能用作完整分母。季度末复查反证和同源依赖。未重算历史关系网络。增量一致性检查限月度样本、分级和标签，判据无变更。
