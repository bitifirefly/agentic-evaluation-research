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

## M04-R1 · 开放及定向补检（2026-12-20）

从 2460d47cba78d91f001920192bb8455fb28f229f 接续 A。以 UTC 四月为目标窗口，检索式见 screening.searches。Web 日期条件与全文索引均会返回邻月、引用和错配，按原始条目复核。核查 arXiv cs.AI、cs.SE 月列表入口，未完整翻页。搜索结果仅有排序片段，召回率未知。检索覆盖 OpenReview、ICSE、ISSTA、FSE、ASE、ICST、ICLR、ICML、NeurIPS 及 Princeton、Microsoft、Google、Anthropic、OpenAI 等机构，按关键词抽查，未逐站枚举。会议举办月份不能替代公开时间。

去除已有编号后打开42个四月编号的摘要入口。25项进入详细筛选，含10直接、7边界、2日期待核、6对象不符。其余17项主要为架构、性能优化、领域应用或引文噪声，保留题名初筛回查编号 2604.13108、2604.22085、2604.14228、2604.24696、2604.19354、2604.06392、2604.25040、2604.11477、2604.19792、2604.26275、2604.11364、2604.11623、2604.00659、2604.09015、2604.10084、2604.12669、2604.03905。未以初筛结果判定其永久排除。五条另查v1摘要（2604.03088、.04978、.05485、.07833、.25850）。SkillRT 与 SkVM 同号。修订、机构、正式出版、DOI与实验留R2核查。按[公告规则](https://info.arxiv.org/help/availability.html)，4月30日提交的 2604.28093、2604.28049 需核对美国东部公告与UTC月界，暂不归月。

复查既有13条无ID和AgentSuite题名。未取得足以将它们归入四月的原始时间证据。2510.25744与Scaling Collaborative Effort、2512.08296与合作饱和研究存在题名/关联线索，待核作者及版本。SCUBA（2509.26506）和Stochasticity in Agentic Evaluations（2512.06710）有更早编号。AgentChaosBench检索命中2608.14680，关联待核。保留历史迟到队列。

累计43项详细筛选，四月待筛25项，未归月3项，排除15项。正式目录175篇、55团队不变。下一轮R2统一完成C阶段，优先复核月界、初版实证与独立真值。无独立复现。

校验通过 10 项单元测试、validate.py、43项筛选计数、主题、季度76篇基线及25条新增与目录和前三月筛选的编号和规范化题名检查。DOI和作者别名留R2。

## R2 · 核查、补检与冻结（2026-12-20）

基线 fa5090140d64857ccab0e592a1c8cd9968249e4f。从R1的43条继续。原25个四月候选、3条月份未决逐项回查。新增ClawMark、HELM、PASK与VLA长时记忆4项。共47条，16 L1、4 L2、8 L3、16排除、3未分配。原目录7条升级、新增13条，合计188篇、55团队。冻结标识为本节首次提交的Git SHA，R3以该提交回读。R1的175条种子与历史报告不变。

- 原始摘要、提交史、初版HTML及重点方法、实验、局限见 screening.json。2604.12948版本化入口失败后改用[无版本PDF](https://arxiv.org/pdf/2604.12948)，仅检出一版。部分机构仅列可核署名。会议版本按原始出版页及可核精度记录。COLM两条仅确认预论文集。Auditable Agents短版接收据作者备注。未核出版的条目保留预印本状态。
- [REALM工作坊版](https://aclanthology.org/2026.realm-1.28/)与[四月初版](https://arxiv.org/html/2604.01508v1)同题同作者组，作者顺序互换。训练/开发/测试从5000/800/1000改为6000/900/1200，新增小模型面板，禁止混合统计。SkillRT与SkVM、框架缺陷研究与Skill风险研究的改题沿用同一编号。
- [YC-Bench团队3月5日公开v0及实测](https://blog.collinear.ai/p/we-gave-claude-gemini-and-gpt-250k)，四月论文扩充实验。按研究对象去重，将三月作为当前可核最迟首公开月，保留更早版本疑问，不改Q1。AgentSuite论坛验证受阻，七月PMLR仅可作出版事件。2604.28093及2604.28049依据[公告时刻](https://info.arxiv.org/help/availability.html)可能跨UTC五月，未取得单篇公告时间，转五月复核。
- 额外检索式保存在 searches。网页日期过滤仍会返回后续出版页，未用排序推断日期。新搜到的2605.27922、2605.10912、2605.10516仅作为五月检索入口。未完整分页或逐团队枚举，未获取所有DOI，未执行论文代码或独立复现。
- 下一轮 M04-R3 以20篇样本完成九节月报、书目和网站发布、趋势增量交接及线上核验。六月才进行下一次季度分析。

校验通过10项仓库测试及validate.py（188/55/0）。1至4月96条正式记录按目录ID、已知arXiv、非空DOI及规范题名去重，20条与目录题名、主题、月份、作者信息存在性及证据URL核对通过。冻结筛选Git blob为6486937c3cb39f5f0b46d0b4bc1aef4112bcd16b。

## M04-R3 · 2026-12-20

无新增检索或改判。按 d0e95a9b6969f289a96a398ce134c7cf42202066 冻结的20篇生成书目和十主题统计。保留188篇目录及历史版本，趋势页增量单列。发布提交与部署回读见 Issue #1。
