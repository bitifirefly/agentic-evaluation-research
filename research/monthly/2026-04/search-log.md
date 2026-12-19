# M04-A · 存量审计（2026-12-19）

基线 main `ac4bc2d7be7854db51240278e1e1bc46b65c53ad`，catalog blob `209b1d57356ba4aba409eee8b765daf5d8656d78`。恢复 AGENTS、README、SCOPE、PROTOCOL、DATA、MONTHLY-PROTOCOL、Issue #1、1–3月正式报告、M01–M03筛选、M03日志/分析/机会；核对目录175篇/55团队，前三月正式样本19/22/35，共76个唯一目录ID。前三月历史快照不变。自动候选0、last_successful_scan=null，不代表没有新论文。

## 全量分流及实际检索

175条存量逐项以既有首公开证据、arXiv无版本编号、目录日期及既有别名分流；具体见 screening.seed_audit.records。分流是检索线索而不是完整首公开核查。

| 分类 | 数量 |
|---|---:|
| other-arxiv-announcement-month-hint | 67 |
| no-arxiv-unassigned-or-dated-organization-note | 13 |
| prior-screened-date | 78 |
| unassigned-date | 1 |
| april-direct-pending | 7 |
| outside-month-detailed | 9 |

精确 arXiv 原始记录、初版摘要及版本史核查见 screening.searches。对更早公开的2025论文、CAR-bench/ CausalArmor别名及AgentSuite复查；AgentInspect、MCP故障及RefineAct等定向标题搜索未找到可确认的四月首公开证据。已沿用M03无ID复查线索，仍有13条无arXiv日期待复核或有机构说明日期、1条AgentSuite未归月。67条其他arXiv编号只是分流线索；不得认为已排除更早公开史。尚未开展arXiv主题全量分页、会刊逐篇或55团队逐站检索；不计算召回率。

## 四月候选（未正式分级）

| 来源 | 判断 |
|---|---|
| [Understanding Bugs in Modern Agentic Frameworks: A Study of Symptoms, Root Causes, and Triggering Conditions](https://arxiv.org/abs/2604.08906) | 五层框架缺陷分类及触发条件挖掘；初版题名 Dissecting Bug Triggers and Failure Modes in Modern Agentic Frameworks: An Empirical Study，后续题名/实验调整待C核对。 |
| [FLARE: Agentic Coverage-Guided Fuzzing for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2604.05289) | 从多智能体定义抽取规格、测试预言与覆盖空间，覆盖引导测试；C核查缺陷检出、覆盖判据及合法行为。 |
| [Seeing the Whole Elephant: A Benchmark for Failure Attribution in LLM-based Multi-Agent Systems](https://arxiv.org/abs/2604.22708) | 完整执行轨迹与可重放环境的故障归因基准，C核查真值、因果证据及可复现性。 |
| [Efficient Agent Evaluation via Diversity-Guided User Simulation](https://arxiv.org/abs/2604.21480) | 基于快照的多轮用户模拟、分支探索与覆盖，C核查状态可重放及缺陷检出成本。 |
| [Towards Self-Improving Error Diagnosis in Multi-Agent Systems](https://arxiv.org/abs/2604.17658) | 基于异常追溯、可执行证据验证假设及经过验证的记忆，C核查独立真值与实际修复闭环。 |
| [AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation](https://arxiv.org/abs/2604.18240) | 评价具备环境交互的裁判Agent，区分取证、状态核验及过程核验；C核查裁判真值、误放行/误拒及交叉任务有效性。 |
| [How Your Credentials Are Leaked by LLM Agent Skills: An Empirical Study](https://arxiv.org/abs/2604.03070) | 既有正式版补获初版别名 Credential Leakage in LLM Agent Skills: A Large-Scale Empirical Study；静态与隔离执行相结合的Skill安全测试。 |
| [AgentWebBench: Benchmarking Multi-Agent Coordination in Agentic Web](https://arxiv.org/abs/2604.10938) | M03-B2保留线索，协作检索与证据质量评测；主要为领域任务能力，待核是否直接贡献测试科学。 |

7条既有目录直接候选；AgentWebBench为M03-B2移交范围边界线索，尚未纳入目录。初版与后续正式版分开，四月公告编号只保留月精度，提交日另记。6条目录日期显示四月但更早编号/已收录的记录（AgentSpec、Beyond Final Code、SpecOps、AgentFixer、DiLLS、AgentTrace）不计四月新增；AgentTrace目录日期不认作已核出版事件。另有3条前月别名及迟到线索（2025 coding-tool-security、M01 CAR-bench、M02 CausalArmor）不归四月。AgentSuite OpenReview仍有验证墙，PMLR七月来源不证明先前未公开，维持月份未分配。Framework Bugs和Skill Credentials初版题名不同，按同ID去重。

详细筛选18条：7直接、1边界、9非四月、1日期未分配。以上8条四月候选均pending，0条新目录、0条正式等级决定（非四月最终N）。不修改目录、网站、历史报告及年度快照。不执行论文代码，不独立复现，不做环比。

下一检查点 **M04-B1**：开放补检，重点独立业务状态与裁判效度、覆盖/自动生成、真实非安全故障、工具/Harness/Skill、记忆行动、持续回归；随后B2会议和重点团队、无ID队列及时间边界复核。

质量校验：连接器按固定提交重建站点及测试所需快照，catalog git hash-object与基线blob一致；9项仓库单元测试、validate.py（175篇/55团队/0自动候选）通过。附加检查：175个唯一ID分流、18条详细记录、前月19/22/35共76唯一目录ID、8个四月候选与前月正式ID/arXiv不重复、主题、HTTPS来源及计数一致。未独立复现。
