# M03-A · 存量审计与检索日志（2026-12-18）

基线：main `334d7f1bac0992b86a70b5726dc48475b237e318`；catalog blob `a0bd5efb43bac32c0eee8a20f7e4f3a8e27ca298`。已核验 AGENTS/README/SCOPE/PROTOCOL/DATA/MONTHLY-PROTOCOL、Issue #1及最近评论、1/2月正式报告与筛选记录、M02检索日志及机会登记。目录148篇、55团队；1月19篇，2月22篇（21 L1、1 L2），自动候选0且成功扫描时间为null（不代表无新论文）。M02 Pages build/deploy成功据Issue记录，自定义域名未独立核验。

## 实际检索及覆盖

| 来源 | 查询及结果 |
|---|---|
| 全148条目录、1月和2月筛选及自动候选 | 按已核实首公开日、arXiv编号、目录日期和别名全量机器分流。12条目录有三月编号/日期；补获ResearchEnvBench别名、再核AgentSuite，共14个存量详细筛选。另迁移SWE-ABS一条。148条唯一ID审计见 screening.seed_audit.records。 |
| arXiv | 精确核查13个不同ID：2603.11337/.15714/.00349/.10268/.29848/.13428/.09157/.23806/.00520/.06739；2508.17393、2604.03070、2509.05755；九条三月候选初版摘要。按[公告规则](https://info.arxiv.org/help/availability.html)仅留月精度，提交日另记；没有全库主题分页。 |
| 机构、正式出版源 | METR两条研究说明、IBM AgentFixer、MSR AgentPex、ICSE SpecOps、PMLR SWE-Milestone/SWE-ABS/AgentSuite、EACL ATA、IJCAI ResearchEnvBench、AAAI TrustBench、ScienceDirect Sensei及UAM作者PDF。核验等同研究条目及卷期/版本，未逐库枚举。 |
| 词名与邻月边界定向查询 | 13个无ID题名等（完整实际查询见 screening.searches）及SWE-ABS、AgentFixer、AgentSuite早期公开时间。ResearchEnvBench 2603.06739，另核2604.03070（skills-credential-risk）、2509.05755（coding-tool-security）；CAR-bench 2601.22027沿用M02核实线索，迟到M01补录待办。排名片段无完整返回数；19条无ID仍未归月，71条其他编号均只是分流线索，不代表排除。 |
| 受限来源 | AgentSuite OpenReview论坛人机验证、API/API2不可达；SWE-ABS项目提交历史API不可达；Sensei Crossref DOI API不可达。不能视为零。 |
| arXiv主题全量、OpenReview、会议与55团队 | 待M03-B1/B2，未完成检索，不计召回率。 |

## 结果及下一步

15条详细筛选：8直接候选（7既有、1迁入SWE-ABS），1范围边界候选（ResearchEnvBench），2研究说明背景，3非三月新增（ATA、Sensei、TrustBench），1首公开日未分配（AgentSuite）。直接和边界候选均pending，未进行L1/L2分级。目录、网站及历史快照不变；尚未独立复现或执行任何论文代码。

时间边界：COOP²初版EmCoop、SWE-Milestone初版EvoClaw，均按同ID合并；AgentFixer、COOP²、SWE-ABS的arXiv提交日为二月，公告编号为三月，暂归三月；尤其AgentFixer提交日2月18日、三月末编号，需继续查更早公开历史；ResearchGate二月标示非独立公开证明。SWE-ABS仓库创建记录不足以证明论文首公开；AgentSuite不强行归三月。TrustBench已计M01，三月arXiv不再计数。两条METR研究说明保留背景证据、不计正式论文N。

下一检查点 **M03-B1**：开放检索3月及邻月边界，优先自动化测试生成、覆盖/预言、故障注入、诊断、运行时与回归；同时检查Skill、记忆、长时执行与安全相关方法。M03-B2再做会议和团队定向检索，补查无ID与日期边界。三月还未冻结，不作环比或季度主题统计。

质量校验：基于固定GitHub提交通过连接器重建本地站点及验证文件快照；8项现有单元测试与validate.py（148篇/55团队/0候选）均通过。15条筛选JSON、148条唯一ID全量分流、日期/主题/来源链接、候选arXiv去重及1月19篇、2月22篇纳入集交叉检查通过。没有修改正式目录或历史快照。未执行论文代码。


## M03-B1 · 开放补检（2026-12-18）

基于main `475b5add7e5307caa3cfa10ae4bfd692d33d3acb`，catalog blob仍为 `a0bd5efb43bac32c0eee8a20f7e4f3a8e27ca298`。在web主题搜索（arXiv编号、日期限制与关键词组合）、全文索引、精确标题/ID反查中发现35条三月新线索；全部定位原始arXiv记录与提交/版本史。实际搜索式见 screening.searches（检索返回排序片段，无可核完整跨查询数量或召回率）。核验arXiv月列表首屏：cs.AI显示5137、cs.SE显示576项（类别总量含可能交叉列出，不是相关研究量）；export API以及show=1000访问失败，未完成逐页枚举，不将失败当零。另查全文索引主要用于发现，未作为L1证据。

- 35条新增筛选线索，与148条catalog、M01/M02筛选及M03-A记录按arXiv ID、规范化题名及已知别名交叉去重，未匹配正式库；18条直接候选、13条范围边界候选、3条对象不符、1条已撤回（A Judge Agent…，仅记录撤回事实）。
- 优先深读：AgentAssay（统计回归）、SafeAudit（覆盖充分性）、PAE（流程合规）、AgentProcessBench（步骤标注）、SWE-Skills-Bench/SkillTester（Skill双轨质量）、MP-Bench/EAGER/AgentTrace/TRAJEVAL（故障归因与修复），以及长时可靠性和求解器运行时验证。35个arXiv原始入口可定位；11条v1摘要端点可读、此外3个v1 HTML入口可达但未深读，其他暂按当前原始摘要及版本史，不倒填后续实验。初版及后续正式发表要在C核查；AgentTrace（2603.14688）不同于已有同名2602.10133。
- 边界：SkillCraft、LOGIGEN、Cloud-OpsBench等2月提交而3月编号暂归三月；COOP²/SWE-ABS/AgentFixer前批边界仍待查；AgentSuite未分配。TRAJEVAL初版与Coherence Collapse合并，SWE-Skills-Bench v1/v2实验规模不一致，须仅引用对应版本。已发现AgentRx三月机构博客为二月研究后续传播，不重复计数；MemoryArena等已入M02；TraceFix五月预印本、Agent Error Simulator九月正式记录留后续月份线索，未证实三月首公开。研究说明、传统测试任务、一般能力优化与领域能力基准不自动晋升；技术报告及独立作者不降低证据标准。
- 累计50条记录：26直接候选、14范围边界、2研究说明背景、3非三月新增、1未归月、3范围排除、1撤回排除。当前40条三月候选均pending，目录148/55不变。尚未独立复现、不运行论文代码、不记录安全测试载荷、不计算环比或季度趋势。

下一检查点 **M03-B2**：定向核查ICSE/ISSTA/FSE/ASE/ICST、ICLR/ICML/NeurIPS、OpenReview和重点团队官方成果；优先覆盖未获得充分证据的独立状态判据、非安全故障注入、记忆—行动一致性、回归测试，复核日期边界和19条无ID未归月记录。随后C按优先级分批核查初版主文及正式出版证据；不将当前候选数量当成最终纳入数。

质量校验：固定目录blob经本地git hash-object校验为 `a0bd5efb43bac32c0eee8a20f7e4f3a8e27ca298`；基于已重建站点快照8项单元测试及validate.py（148篇/55团队/0自动候选）通过。35条新增、50条累计筛选、148条种子分流、主题/日期/来源URL及本轮ID题名与前月交叉检查通过；不修改历史成果、站点或正式目录。


## M03-B2 · 会议与重点团队定向补检（2026-12-18）

基线 main `d88f85dc95f02981630c2e5570bd6d0ba266b837`；catalog blob `a0bd5efb43bac32c0eee8a20f7e4f3a8e27ca298`。对ICSE、ISSTA、FSE、ASE、ICST、ICLR、ICML、NeurIPS及OpenReview进行关键词/题名反查；与Princeton SAgE、Sierra/Berkeley、Stanford/CMU、MSR/IBM、清华/HKUST/UIUC/Purdue、Google/Anthropic/OpenAI/Meta、Amazon/Scale、Columbia/SMU/ETH、Oxford/Toronto/METR分组定向检索。实际搜索式、返回局限和6个新ID见 screening.searches。此为重点团队抽样与开放反查，**不是55个团队逐站全覆盖或会议逐篇枚举**；部分会议/组未得到可用独立命中，无完整召回统计。四组非安全故障注入、跨会话记忆—行动、回归与状态Oracle补检未带来额外已验证三月新ID（并非领域零结果）；AgentAssay等既有候选重复出现。OpenReview多处验证挑战，未取得完整首公开时间；ICST及NeurIPS等并无完整可核会刊检索覆盖。

### 新候选与跨会议去重

| arXiv | 判断 | 核对要点 |
|---|---|---|
| [τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge](https://arxiv.org/abs/2603.04370) | direct-candidate | 将非结构化业务知识、用户交互、工具输出与可验证的合规状态变化联合评测；C阶段核对独立状态Oracle与重复执行设计。 [ICML正式源](https://proceedings.mlr.press/v306/shi26ah.html)（2026-07）。 |
| [Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification](https://arxiv.org/abs/2603.02798) | direct-candidate | GLEAN把领域规则映射为逐步轨迹证据并校准置信度，对不确定样本开展主动补证；初步直接相关，C核对数据泄漏、校准与适用边界。 [ICML正式源](https://proceedings.mlr.press/v306/zhang26fc.html)（2026-07）。 |
| [Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification](https://arxiv.org/abs/2603.26648) | direct-candidate | 分层评测编码Agent，结合GUI验证与视觉判据、工作流用例；C核查验证器有效性、初版与正式版规模，不因领域基准自动纳入。 [ICML正式源](https://proceedings.mlr.press/v306/he26n.html)（2026-07）。 |
| [Can AI Agents Agree?](https://arxiv.org/abs/2603.01213) | direct-candidate | 以可控拜占庭成员比例、组规模与同步通信模拟测试协作一致性及活性，区分超时/无法收敛与值错误；C核对实验设计及真值。 |
| [AsgardBench -- Evaluating Visually Grounded Interactive Planning Under Minimal Feedback](https://arxiv.org/abs/2603.15888) | scope-boundary-candidate | 控制物体状态、位置、场景与反馈以隔离计划修复能力；偏具身能力评测，若方法可转用于Agent状态变化测试再判断。 |
| [Drop the Hierarchy and Roles: How Self-Organizing LLM Agents Outperform Designed Structures](https://arxiv.org/abs/2603.28990) | scope-boundary-candidate | 不同协作拓扑、模型与规模的比较实验；侧重架构性能，待核可靠性指标及可重复性是否足以纳入。 |

3篇ICML正式论文集（τ-Knowledge、GLEAN、Vision2Web）为后续发表事件，不替代首公开月份。以上6篇均以arXiv公告编号月暂归三月；只核原始摘要与版本史，未核完整初版，机构/早期公开史、实验及质量等级留C。另有会议线索（正式日期不等于首公开）：[AgentNoiseBench](https://arxiv.org/abs/2602.11348)、[AgentLAB](https://arxiv.org/abs/2602.16901)、[MemoryArena](https://arxiv.org/abs/2602.16313)、[Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666)、[Goal-Directedness](https://arxiv.org/abs/2602.08964)、[Implicit Intelligence](https://arxiv.org/abs/2602.20424)、[Trajectory-SFT](https://arxiv.org/abs/2602.01611)、[BioAgent Bench](https://arxiv.org/abs/2601.21800)、[Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778)、[Beyond the Final Answer](https://arxiv.org/abs/2510.02837)、[Measuring Agents in Production](https://arxiv.org/abs/2512.04123)、[UltraHorizon](https://arxiv.org/abs/2509.21766)、[NL2Repo-Bench](https://arxiv.org/abs/2512.12730)、[Human-agent interactions](https://arxiv.org/abs/2510.09801) 非三月arXiv编号；[Tool-calling RL](https://arxiv.org/abs/2606.00135)、[AgentWebBench](https://arxiv.org/abs/2604.10938)、[AgentHijack](https://arxiv.org/abs/2605.25707)、[STABLEVAL](https://arxiv.org/abs/2605.02122)、[RoTS](https://arxiv.org/abs/2605.29447)、[AgentBeats](https://arxiv.org/abs/2606.13608) 为后续编号线索，未证实三月公开。既有[ProtocolBench](https://proceedings.mlr.press/v306/du26l.html)存在更早OpenReview投稿线索，不按七月正式发表增加三月记录。ICSE workshop [Metrics Catalogue](https://conf.researchr.org/details/icse-2026/agent-2026-papers/13/A-Catalogue-of-Evaluation-Metrics-for-LLM-Based-Multi-Agent-Frameworks-in-Software-En)未证实三月首公开；ICLR Agents in the Wild [PDF](https://openreview.net/pdf?id=UFukKhqCpr)访问受限；两者先留日志线索，不计本月候选数。METR [Frontier Risk Report](https://metr.org/frontier-risk-report)覆盖二至三月风险但发布在后，不按报告观察窗口归三月。

### A阶段19条无ID日期队列逐题复核

保留A阶段冻结审计分流，以下为B2追加证据，不修改正式catalog或历史月度快照。5条获得可核非三月原始编号/机构说明日期证据（不是证明其更早公开史已穷尽），其余14条目前无可靠三月首次公开证据；其中部分有较早或较晚线索，仍不猜测。CausalArmor属二月arXiv编号且未列M02正式筛选，留M02增补候选作后续独立决策，不自动改变二月冻结N。

| catalog ID | 证据/线索 | 本轮判断 |
|---|---|---|
| agentinspect | [来源](https://publications.polymtl.ca/83262/) | 定位机构库/ISSTA，未证实首公开月份 |
| mast | [来源](https://arxiv.org/abs/2503.13657) | 同题作者，2025-03 arXiv；非2026-03 |
| emerging-trends | [来源](https://sage.cs.princeton.edu/trends/) | 官方项目定位，未证实早期版本日 |
| crux-followup | [来源](https://cruxevals.com/research-notes/crux-2-followup/) | 原研究说明定位，未证实首公开月份 |
| yehudai-agent-survey | [来源](https://arxiv.org/abs/2503.16416) | 与ACL2026作者相同，2025-03 arXiv，后于2026-04修订 |
| sensei-reverse | [来源](https://link.springer.com/article/10.1007/s42979-026-05237-5) | 正式来源定位，未证实此前公开史 |
| mcp-injector | [来源](https://neurips.cc/virtual/2026/poster/151564) | 原正式结果及作者项目线索，未定位日期可靠预印本 |
| apr-agent-traceability | [来源](https://www.cs.columbia.edu/~junfeng/papers/apr-agents/) | 原作者页面与ISSTA定位，未证实首公开月份 |
| refineact | [来源](https://lab-design.github.io/papers/ASE-26/) | 作者实验室及正式发表定位，未证实首公开月份 |
| metr-monitorability | [来源](https://arxiv.org/abs/2612.25063) | 同题原始arXiv 12月15日提交，12月机构说明；不计三月 |
| siren | [来源](https://safeguards.anthropic.com/2026/siren/) | 机构说明定位，未证实早期公开史 |
| causalarmor | [来源](https://arxiv.org/abs/2602.07918) | 同题同方法原始记录2月8日提交，ICML2026；核M02迟到线索，不计三月 |
| collaboration-saturation | [来源](https://www.nature.com/articles/s42256-026-01268-y) | 正式记录检索命中，原页访问失败，预印本待查 |
| scaling-collaborative-effort | [来源](https://www.cs.cmu.edu/~sherryw/assets/pubs/2025-collabagent.pdf) | 作者PDF早期题名线索；日期不可仅从路径确定 |
| metr-time-horizon-11 | [来源](https://evals.alignment.org/blog/2026-01-29-time-horizon-1-1/) | 明确Jan 29 2026机构说明；非三月 |
| ramp-ai-config | [来源](https://arxiv.org/abs/2608.25241) | 同题arXiv搜索命中8月编号，原页本轮未完整取得；待复核 |
| agentbreaker | [来源](https://zenodo.org/records/21063932) | ISSTA与artifact定位，未证实首次论文公开 |
| rely-se | [来源](https://conf.researchr.org/details/ase-2026/ase-2026-tools-and-data-sets/62/RELY-SE-A-Dashboard-for-Measuring-Operational-Reliability-of-AI-Coding-Agents) | 正式会议定位，首公开日待查 |
| computer-agent-arena | [来源](https://openreview.net/pdf/c89502c51b47570070dc2ff01ed59675c43abd51.pdf) | OpenReview早期投稿版本索引存在，精确公开日期未核实 |

### 遗留时间边界

- SWE-ABS：再查[正式ICML](https://proceedings.mlr.press/v306/yu26b.html)、[项目](https://github.com/OpenAgentEval/SWE-ABS)与组织仓库列表，后者仅显示活动元数据，早期页面内容不能证明论文结果当时公开；仍按3月公告编号暂归三月。
- AgentFixer：[IBM](https://research.ibm.com/publications/agentfixer-from-failure-detection-to-fix-recommendations-in-agentic-systems)正式四月，第三方二月提交元数据并非公开证据；暂归三月，优先核初版。COOP²保持A阶段边界披露。
- AgentSuite：[OpenReview](https://openreview.net/forum?id=2Exmr1eIKZ)再次被人机验证阻断，七月[PMLR](https://proceedings.mlr.press/v306/suh26a.html)不能证明此前不存在公开稿，不分配月份。

### 总结、校验与下一检查点

新增6条（4直接、2范围边界），累计56条详细筛选：30直接、16范围边界、2背景、3邻月/既有、1未归月、3范围排除、1撤回。46条三月候选尚未分级，**不是正式纳入N**。目录仍148篇/55团队；1月19、2月22及历史网站快照保持不变。未独立复现或执行论文代码。检索覆盖仍受排名及分页限制，特别是非安全故障注入、跨会话真实行动、完整会议/实验室检索；不把未检索到的结果当零。

下一检查点 **M03-C1**：优先读独立业务状态、过程预言、基准效度、自动化生成及覆盖候选的初版主文、实验与局限；逐项决定L1/L2/L3/排除，补核版本与机构。后续C2–Ck处理Skill、记忆、故障诊断、可靠性、运行时、回归及安全；C阶段不追求全部候选纳入。初步季度分析仅使用可比限定样本，正式冻结以后进行。

质量校验：固定目录blob git hash-object与GitHub一致；8项仓库单元测试及validate.py（148篇/55团队/0自动候选）通过；补充检查56条筛选、6条新ID唯一、与目录及前月ID/规范化题名不重复、日期/主题/证据URL、148条存量分流及M01/M02 L1+L2计数19/22通过。仅变更本月3个研究过程文件，无历史和网站改动。


## M03-C1 · 核心全文核查：测试预言、覆盖与基准效度（2026-12-18）

基线 main `9230d208b5e02ccbbbb8355354f87bac9d86e877`，目录148篇/55团队。恢复56条筛选记录；本批选择8条直接候选，按方法直接性而非机构名望或数量配额。逐一访问初版 arXiv HTML 主文、实验及选定局限/表格；全文证据及定位见 screening.json。所有8项均满足L1（核心方法+完整主文关键章节核查），7条为目录新增，1条既有SpecOps升级，目录155篇、55团队；尚未处理的38条三月直接/范围候选保持pending，另AgentSuite一项日期未分配，9项既有排除保留。没有冻结当月N，也没有独立复现。

| 论文 | 初版全文 | 后续发表及核验限制 |
|---|---|---|
| SpecOps: A Fully Automated AI Agent Testing Framework in Real-World GUI Environments | [v1](https://arxiv.org/html/2603.10268v1) §4、§5.1–5.10（表5、8–10）、§6 | [2026-04正式来源](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/250/SpecOps-A-Fully-Automated-AI-Agent-Testing-Framework-in-Real-World-GUI-Environments) |
| SWE-ABS: Adversarial Benchmark Strengthening Exposes Inflated Success Rates on Test-based Benchmark | [v1](https://arxiv.org/html/2603.00520v1) §3、§4.1–4.5（表1–3）、§5 | [2026-07正式来源](https://proceedings.mlr.press/v306/yu26b.html) |
| Who Tests the Testers? Systematic Enumeration and Coverage Audit of LLM Agent Tool Call Safety | [v1](https://arxiv.org/html/2603.18245v1) §3、§4.1–4.6（表1、预算实验）、§5及Limitations | [2026-10正式来源](https://aclanthology.org/2026.emnlp-main.73/) |
| Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation | [v1](https://arxiv.org/html/2603.03116v1) §3、§4.1–4.3（表2）、§5.1–5.2、§6 | 预印本，未核实正式发表 |
| AgentProcessBench: Diagnosing Step-Level Process Quality in Tool-Using Agents | [v1](https://arxiv.org/html/2603.14465v1) §3.1–3.3、§4.1–4.3（表3、4）、§5、附录A | [KDD会议清单](https://kdd2026.kdd.org/papers/)检索命中；[作者页](https://hytn.github.io/publications/kdd2026-agentprocessbench/)列名，ACM出版日期/DOI未核，直接find无匹配 |
| τ-Knowledge: Evaluating Conversational Agents over Unstructured Knowledge | [v1](https://arxiv.org/html/2603.04370v1) §3–4（任务设计、Review）、§5–7（表2、用户模拟检查）、§8 | [2026-07正式来源](https://proceedings.mlr.press/v306/shi26ah.html) |
| Guideline-Grounded Evidence Accumulation for High-Stakes Agent Verification | [v1](https://arxiv.org/html/2603.02798v1) §3.1–3.3、§4.1–4.3（表1、校准消融、专家研究）、§5/Impact | [2026-07正式来源](https://proceedings.mlr.press/v306/zhang26fc.html) |
| Vision2Web: A Hierarchical Benchmark for Visual Website Development with Agent Verification | [v1](https://arxiv.org/html/2603.26648v1) §2、§3.1–3.3、§4.1–4.4、§6 | [2026-07正式来源](https://proceedings.mlr.press/v306/he26n.html) |

具体核验：SWE-ABS再次检索2月公开史，当前未获得可核早于3月的论文公开证据（2/28提交，3月公告编号；项目创建不等于公开论文结果）。当前PMLR摘要与v1在251/500、19.78%等摘要核心数字一致；不将其他版本或未核清指标互换。SpecOps既有日期粒度由提交日降为公告月精度，正式4月保持不变。SafeAudit本轮补得EMNLP 2026正式集（10月、DOI），v2和正式版本不倒填；v1表1中有对照优于作者法的个别组合，避免正文“全部优势”的过度概括。AgentProcessBench的KDD官方网页搜索索引、作者页与初版模板互相印证列名，正式出版日/DOI仍留空；初版和正式清单存在作者单位变更，机构归属明确版本。τ-Knowledge最佳pass^1与最佳pass^4来自不同配置。其他3项ICML记录沿用B2正式来源，仅初版实验用于三月方法分析。GLEAN的校准实验人工平衡样本，不代表生产基率，跨病例隔离与迁移需核验。

本批未运行论文代码；安全研究仅登记防御评价与抽象方法，不保存攻击载荷。B2覆盖限制保留（OpenReview验证受限、非会议和55团队全量枚举，arXiv分页未穷尽）。1月19篇、2月22篇（21 L1/1 L2）及年度与历史月报快照不变。下一 **M03-C2**：Skill组件及记忆行动一致性、非确定性回归/长时可靠性（优先SWE-Skills-Bench、SkillTester、AgentAssay、Beyond pass@1、Efficient Benchmarking）；再进入故障诊断、运行时与安全。当前仅更新目录及研究状态，正式三月报告留D。

质量校验：8项仓库单元测试、validate.py（155篇/55团队/0自动候选）、56条筛选及148条冻结种子分流、8个L1目录ID/arXiv对应、初版全文证据、与1/2月已纳入集ID/题名去重、历史19/22计数均通过；本次仅目录、本月3过程文件及月度协议状态行更新，历史报告及快照未改。


## M03-C2 · Skill、记忆行动、非确定性回归与长时可靠性（2026-12-18）

基线 `da23cb9c3d5cf35d7a956de2593a0f4339b5ca60`。本轮选定14个待筛选记录，13篇初版HTML核查方法/实验/局限重点章节，SkillCraft初版HTML未取到、仅核[初版摘要](https://arxiv.org/abs/2603.00718v1)。未逐行审查附录，未运行论文代码或独立复现。按直接性和证据质量分类4 L1、2 L2、8 L3，既有SWE-Milestone升级，新增5正式目录条目；外围不计正式样本。

| arXiv | 初版核查范围 | 等级 |
|---|---|---|
| [2603.15401](https://arxiv.org/html/2603.15401v1) | §3–5 | L1 |
| [2603.29231](https://arxiv.org/html/2603.29231v1) | §3–7（含§7.3） | L1 |
| [2603.23749](https://arxiv.org/html/2603.23749v1) | §3–6 | L1 |
| [2603.13428](https://arxiv.org/html/2603.13428v1) | §3–5、局限 | L1 |
| [2603.28815](https://arxiv.org/html/2603.28815v1) | §2–7（表9） | L2 |
| [2603.02601](https://arxiv.org/html/2603.02601v1) | §3–10（含表5及E7） | L2 |
| [2603.02176](https://arxiv.org/html/2603.02176v1) | 方法、实验 | L3 |
| [2603.00718](https://arxiv.org/abs/2603.00718v1) | 初版摘要 | L3 |
| [2603.07670](https://arxiv.org/html/2603.07670v1) | §5–6 | L3 |
| [2603.04549](https://arxiv.org/html/2603.04549v1) | 方法、实验 | L3 |
| [2603.29194](https://arxiv.org/html/2603.29194v1) | 方法、实验 | L3 |
| [2603.23848](https://arxiv.org/html/2603.23848v1) | 方法、实验、局限 | L3 |
| [2603.25973](https://arxiv.org/html/2603.25973v1) | 方法、实验 | L3 |
| [2603.00188](https://arxiv.org/html/2603.00188v1) | 方法、实验 | L3 |

发表复核：按题名精确查询 SWE-Skills-Bench、SkillTester、Beyond pass@1、Efficient Benchmarking、AgentAssay、SWE-Milestone、SkillCraft、MemoryCD、BeliefShift，结果为排名检索片段，未穷尽。未核前五项的正式会议出版，以预印本/技术报告标记；[SWE-Milestone](https://proceedings.mlr.press/v306/deng26d.html)正式版ICML 2026保留7月出版及初版EvoClaw别名；[MemoryCD](https://aclanthology.org/2026.findings-emnlp.1804/) 10月Findings of EMNLP、DOI明确，仍L3。SkillCraft的HKUST记录、AgentAssay的Zenodo记录访问失败，OpenAIRE转引Zenodo给出年初日期及3月1日解禁但字段一致性未核，暂按arXiv公告月；SkillCraft/ST-Lite分别2/28与2/27提交，不把提交日当公开日。未得到早于3月已核实论文公开资料；保留后续复核。

质量判断：SkillTester表9为演示值，AgentAssay初版结果表/图/文字存在口径不一致，且其行为变化检出不代表实际功能退化检出，两者保留L2而非L1。SWE-Skills-Bench 49项、565需求初版数据；后来修订不混用。Beyond的23392已完成轮次与23760计划轮次分开，非独立复现，时长代理、领域混杂与样本选择限制。Efficient Benchmarking为排名保真、非绝对性能或缺陷检出保障。

累计56条：12 L1、2 L2、8 L3、24待核直接/边界、1 AgentSuite日期未分配、9排除。目录160篇、55团队；本月未冻结。B2及C1覆盖限制、19条无ID线索、SWE-ABS/AgentFixer月界、CAR-bench迟到一月修订保留。下一M03-C3：故障归因、行为异常、协作一致性与故障管理，其后运行时/安全及剩余边界。

质量校验：仓库8项单元测试及validate.py通过（160篇/55团队/0自动候选）；14个正式样本目录ID、arXiv、初版来源、3月归属、与1/2月ID及规范化题名去重均通过；42个非本批筛选记录及148条冻结种子审计保持不变，历史19/22计数不变。仅本批五文件变更。


## M03-C3 · 故障诊断、归因与多智能体协作（2026-12-18）

基线 `fb2a4eb52949bfd504730c80b83df5bf8fada0d3`。核查9条直接/范围候选：7个初版HTML、两个初版摘要及其可达最新版PDF，其中Can AI Agents Agree?为3/12同月v2（PDF首页标记），TRAJEVAL为5/26跨月v2，仅核后续版本线索，不能用v2补初版L1。两篇v1 HTML/PDF含显式版本、替代URL重试均受限。未执行论文代码、未逐行审查全部附录、无独立复现。5 L1、3 L2、1 L3；新增5目录条目、3既有升级（COOP²、AgentFixer、AgentPex）。

| arXiv | 核查范围 | 分级 |
|---|---|---|
| [2603.00349](https://arxiv.org/html/2603.00349v1) | §3–7（初版EmCoop） | L1 |
| [2603.29848](https://arxiv.org/html/2603.29848v1) | §3–8（表1–4） | L1 |
| [2603.23806](https://arxiv.org/html/2603.23806v1) | §3–6（§4.1–4.5） | L1 |
| [2603.25001](https://arxiv.org/html/2603.25001v1) | §3–6、§8（表2–5） | L1 |
| [2603.14688](https://arxiv.org/html/2603.14688v1) | §3–6、附录A/B | L2 |
| [2603.24631](https://arxiv.org/abs/2603.24631v1) | v1摘要；v2 PDF标题/摘要与方法线索 | L2 |
| [2603.21522](https://arxiv.org/html/2603.21522v1) | §2–4（表1–4） | L2 |
| [2603.01213](https://arxiv.org/pdf/2603.01213) | v1摘要与3月12日v2 PDF §3–5 | L1 |
| [2603.28990](https://arxiv.org/html/2603.28990v1) | §III–V（含IV-H、V-F） | L3 |

版本/出版核验：精确题名与venue开放检索（上述9篇、COOP² NeurIPS、AgentTrace AIWILD、AgentPex CAIS DOI、AgentFixer早期公开史、ETH共识及TRAJEVAL版本）。[EmCoop v1](https://arxiv.org/abs/2603.00349v1) 2/27提交，5/27 v2、12/12 v3；[作者项目页](https://happyeureka.github.io/coop2/)及[NeurIPS 2026清单](https://neurips.cc/Downloads/2026)列名，精确出版日/DOI未核，后续Repair新增实验不计3月。AgentFixer 2/18提交，3月编号；[第三方paper_notes](https://github.com/AkihikoWatanabe/paper_notes/issues/5119)实际4/5创建、papers.cool日期与v1提交同值，皆非2月公开证明；暂归3月，保留边界；[IBM](https://research.ibm.com/publications/agentfixer-from-failure-detection-to-fix-recommendations-in-agentic-systems)证实4/12 ICSE附属Workshop。AgentPex [MSR](https://www.microsoft.com/en-us/research/publication/willful-disobedience-automatically-detecting-failures-in-agentic-traces/)列CAIS Industry Spotlight与3月及ACM DOI，ACM原页直开受限，正式出版日留空；补全现有目录arXiv ID。AgentTrace [作者页](https://www.geoffreywtech.me/publications/agenttrace-causal-graph-tracing/)BibTeX列4月AIWILD@ICLR Workshop，与OpenReview索引页眉匹配，论坛及直开PDF被验证页阻断；非主会。AgentTrace 2603.14688与既有2602.10133同名不同研究。其余新增以预印本登记，未核实正式会议；检索排名片段不等于穷尽。TRAJEVAL/Coherence Collapse合并单ID，3月初版摘要与5月修订分开。

证据分级：MP-Bench的多标注视角衡量合理归因而不是反事实因果真值；AgentTrace附录的注入位置设置偏早，位置特征单独87.3%而全模型94.9%，L2；EAGER样本/阈值/隔离说明有限，L2。Can AI Agents Agree?同月v2全文核查，配置数、每项25次与正文600次的关系不清，避免引用总次数或聚合率，主要证据为受控一致性/活性测试方法。自组织架构论文侧重能力优化，仅外围L3；不能以作者的恢复分数断言真实系统韧性。保留此前覆盖限制及日期核验事项。

累计56条：17 L1、5 L2、9 L3、15待核直接/边界、1 AgentSuite日期未分配、9排除。165篇/55团队；M01 19、M02 22及年度快照不变。未冻结月度N。下一M03-C4：运行时验证、非安全故障注入/模糊测试、安全及完整性；随后剩余评测科学与范围边界M03-C5。

质量校验：8项仓库单元测试、validate.py（165篇/55团队/0自动候选）通过；22个正式样本目录ID/arXiv对应、L1全文证据、三月归属及与1/2月ID/规范化题名去重通过；47条未选筛选记录及148条冻结种子审计未变，历史19/22计数不变。本批仅五文件更新。


## M03-C4 · 运行时验证、故障注入、灰盒测试、安全与评测完整性（2026-12-18）

基线 `29a6a84615dd71597b5c6c50460b1e137b000374`。选定8条待核记录，7篇初版HTML及一篇唯一v1摘要/可达作者接受稿PDF（Tool Affordance显式v1 PDF/HTML不可达；arXiv仅v1，摘要一致，未确认PDF原始字节版本）。6 L1、1 L2、1 L3；正式目录新增5、既有升级2（RewardHackingAgents、IPI公开竞赛）。仅保存防御性研究方法、评测口径、总体实验和局限；不保存攻击载荷、复现攻击步骤或应用缺陷清单，不运行论文代码、无独立复现。

| arXiv | 核查范围 | 分级 |
|---|---|---|
| [2603.11337](https://arxiv.org/html/2603.11337v1) | §III–VII（表I–II） | L1 |
| [2603.15714](https://arxiv.org/html/2603.15714v1) | §3–4（评判、数据去重、结果） | L1 |
| [2603.20320](https://arxiv.org/pdf/2603.20320) | 唯一v1记录摘要；可达未加版本后缀PDF §III–VI | L1 |
| [2603.17639](https://arxiv.org/html/2603.17639v1) | §4–5（覆盖、实验与消融）、§6–7案例 | L1 |
| [2603.12614](https://arxiv.org/html/2603.12614v1) | §4–6（表3、5、6、9） | L1 |
| [2603.18096](https://arxiv.org/html/2603.18096v1) | §III–V（轨迹契约、故障注入及度量） | L2 |
| [2603.20449](https://arxiv.org/html/2603.20449v1) | §2–5、§7 | L1 |
| [2603.00540](https://arxiv.org/html/2603.00540v1) | §3–5及§6 | L3 |

出版/机构核验：逐题名+publication/venue检索，另查IEEE DOI、ENASE正式计划、Oxford OATML、UW作者页。RewardHackingAgents [DBLP](https://dblp.org/rec/conf/icde/AtinafuC26.html)与[IEEE作者页搜索索引](https://xplorestaging.ieee.org/author/37267919200)一致列ICDEW 2026 Workshop，DOI 10.1109/ICDEW71238.2026.00009，直接DOI及IEEE页受限，出版仅年精度。Tool Affordance [arXiv](https://arxiv.org/abs/2603.20320v1)关联正式DOI，[Cardiff Met正式机构索引](https://pure.cardiffmet.ac.uk/en/publications/the-causal-impact-of-tool-affordance-on-safety-alignment-in-llm-a/)显示ICECET 7/6–9会议、8/12出版（直开失败、索引片段核查），不混同三月初版。Trace-Based Assurance [ENASE计划](https://www.insticc.org/node/TechnicalProgram/ENASE/2026/presentationDetails/148403)列5/22短文报告，[出版索引](https://www.scitepress.org/PublishedPapers/2026/148403/)与researchr DOI线索一致；直接JS/出版页受限，出版日期仅年精度，完整实验未报告仍L2。IPI [Oxford OATML](https://oatml.cs.ox.ac.uk/publications/202603_Davies_PromptInjections.html)、Solver [UW作者页](https://homes.cs.washington.edu/~rjust/publ/WinstonWJ2026-abstract.html)均列arXiv，未核更晚正式出版；其余未核正式出版。LOGIGEN 2/28提交，按3月公告暂归，不作2月公开证据。检索排名片段非全量枚举。

质量口径：RewardHackingAgents可信评分与无操作对照检验完整性而非一般攻击概率；IPI去重交互/主动提交/成功记录三种分母不可混用，41场景含4预试，主结果排除预试、场景及评判方式异质。VeriGrey等额运行次数非等额token，黑盒为自建基线；ChainFuzzer依赖链抽样正确性不等于全路径召回，缺陷数是作者报告。Tool Affordance 1500是执行实例并非1500独立任务；Solver自动策略编译存在遗漏、最终人工调优且任务召回损失；Trace-Based方法非已验证实现。LOGIGEN训练目标与QA不同，L3保留可执行环境和状态判据的参考价值。不得以安全测试样本推断生产风险。

累计56条：23 L1、6 L2、10 L3、7直接/边界待核、1 AgentSuite日期未分配、9排除；目录170篇/55团队。历史快照不变，3月N未冻结。下一M03-C5：剩余环境/评测科学及范围边界、AgentSuite日期复核，必要时补检非安全故障注入和记忆行动一致性，再进入D。

质量校验：8项仓库单元测试、validate.py（170篇/55团队/0自动候选）通过；29正式样本目录ID、arXiv对应、L1全文来源、3月归属及与1/2月ID、DOI、规范化题名去重通过；48未选筛选记录与148冻结种子审计不变，历史19/22计数不变，仅五文件更新。


## M03-C5 · 评测环境、记忆—行动一致性、非安全恢复及范围边界（2026-12-18）

基线 `4ea79d507b24bbf53d6b141bbf7eb26891c940cc`。7项既有直接/边界候选，新增定向检索3项，AgentSuite日期复核1项。7+2篇初版HTML及1篇初版PDF重点核查；5 L1、1 L2、4 L3，另1日期未分配。正式库新增5，ResearchEnvBench既有记录补arXiv、DOI及全文证据。

| arXiv | 核查范围 | 判决 |
|---|---|---|
| [2603.06739](https://arxiv.org/html/2603.06739v1) | §3–5 | L1 |
| [2603.13724](https://arxiv.org/html/2603.13724v1) | §2–3、5 | L3 |
| [2603.00468](https://arxiv.org/html/2603.00468v1) | §3–5 | L1 |
| [2603.13594](https://arxiv.org/html/2603.13594v1) | §3–5及附录A | L1 |
| [2603.29199](https://arxiv.org/html/2603.29199v1) | §1–4 | L3 |
| [2603.29357](https://arxiv.org/html/2603.29357v1) | §2–8、10 | L3 |
| [2603.15888](https://arxiv.org/html/2603.15888v1) | §3–6 | L3 |
| [2603.18429](https://arxiv.org/html/2603.18429v1) | §3–6、附录C.2 | L1 |
| [2603.01357](https://arxiv.org/html/2603.01357v1) | §3–6、附录C.3 | L1 |
| [2603.01548](https://arxiv.org/pdf/2603.01548v1) | PDF §3–5（表4及限制） | L2 |

定向查询（Web排名结果，非穷尽；执行日2026-12-18）：`site:arxiv.org/abs/2603 agent memory action consistency benchmark stale memory tool state evaluation`、`site:arxiv.org/abs/2603 LLM agent fault injection tool failure recovery benchmark reliability non security`；另 `agent memory benchmark action tool use state updates March 2026 after:2026-03-01 before:2026-04-01 arxiv`、`agent tool failure fault injection resilience March 2026 after:2026-03-01 before:2026-04-01 arxiv`（排名搜索请求上限分别24、25，混合题名/出版查询；实际返回非全量且含非三月结果，不作为命中率）。补获AndroTMem、ASTRA-bench、Graph-Based Self-Healing Tool Routing三项；前两者是直接测试记忆/行动关联的证据，后者为mock结构实验，L2。检索还出现2月已收MemoryArena（不重复计）及后续月ToolMisuseBench（2604.01508）、STALE（2605.06527）、When Tools Fail（2606.05806）、Self-Healing Agentic Orchestrators（2606.01416）等线索，不作三月纳入或三月零结果证据。此前对arXiv/OpenReview/学会与团队覆盖限制继续有效。

版本与出版核查：ResearchEnvBench [IJCAI正式集](https://ijcai.org/proceedings/2026/48)主会，DOI 10.24963/ijcai.2026/48，三月v1及3/11 v2；保留既有8月出版日期。Testing with AI Agents [MSR Mining Challenge计划](https://2026.msrconf.org/details/msr-2026-mining-challenge/60/Testing-with-AI-Agents-An-Empirical-Study-of-Test-Generation-Frequency-Quality-and)4/13报告、[Groningen机构书目](https://research.rug.nl/nl/publications/testing-with-ai-agents-an-empirical-study-of-test-generation-freq/)索引线索及检索摘要列7/31出版（详见screening中原始链接），不因正式发表而放宽范围。EnterpriseOps-Gym [ICML PMLR](https://proceedings.mlr.press/v306/malay26a.html)7月正式集，作者列表及成绩与三月v1不同，不混用。Cloud-OpsBench [arXiv](https://arxiv.org/abs/2603.00468) v1 2/28提交、三月编号公告，8/22 v2、11/6 v3增加故障及证据图，月度只用v1 452例/40类，非后续754例/57类。AEC-Bench [Nomic发布](https://www.nomic.ai/news/aec-bench-a-multimodal-benchmark-for-agentic-systems-in-architecture-engineering-and-construction)4/2，三月编号、3/31提交；精确公告日未核，L3不计N。BenchScope同为3/31提交且L3。AsgardBench微软研究机构页列3月arXiv；AndroTMem未核后续正式发表；ASTRA-bench 11/5修订、12月机构索引不等于12月首发。Graph工作稿题面2月不是公开证据，3月arXiv唯一v1；初版HTML不可达，PDF可达。AgentSuite [OpenReview](https://openreview.net/forum?id=2Exmr1eIKZ)再遇人机验证，[PMLR](https://proceedings.mlr.press/v306/suh26a.html)7月正式出版，首次公开仍不确定，保持未分配。

严格范围：传统软件测试生成、AEC领域能力、具身规划能力、通用测量冗余四项作为外围参考；并非质量差。ResearchEnvBench隐藏执行探针与自报一致性、Cloud-OpsBench快照重放并分离结果/过程、EnterpriseOps-Gym独立SQL业务预言、AndroTMem依赖状态锚点、ASTRA-bench业务轨迹里程碑与禁止事件有直接QA价值。Graph只有确定性mock工具与LLM，虽读全文不作L1真实运行证据。均未运行论文代码或独立复现。

累计59候选：28 L1、7 L2、14 L3、1日期未分配、9排除。目录175篇/55团队；候选限定覆盖正式样本35，尚待D核验冻结。历史M01 19、M02 22、年度快照不变。下一M03-D：正式月报、限定样本季度主题结构、科研机会登记、网站及归档同步。仍有迟到索引和月界不确定性，不据篇数推断增长。

质量校验：8项单元测试通过，validate.py（175篇/55团队/0自动候选）通过；本地测试脚本与main回读一致。35正式样本逐项校验目录ID/arXiv、三月归属、L1全文证据，与1/2月及三月内部ID/arXiv/DOI/规范化题名去重；48既有已判决记录不变，148冻结种子审计不变，历史19/22不变；原目录仅ResearchEnvBench一项升级，新增5项。本批仅五文件更新。


## M03-D · 限定覆盖版 V1.0 冻结及发布（2026-12-18）

以 C5 提交 `d6b622b73a537b053ad54b6e086b2e99d8250a4f` 为不可变样本依据，59条候选逐项判决记录、148条冻结种子审计均保留，不再增删。正式35篇（28 L1、7 L2）、14 L3、9排除、1日期未分配；正式目录175篇/55团队。新增目录27项、既有8项；不改现有 catalog 或历史月/年度快照。生成九节报告、完整书目、科研机会与网站HTML；主页最新综述、归档、README、项目检查点同步。季度限定样本19+22+35=76（50 L1、26 L2），仅据冻结标签计算描述性合并占比，环比与正式滚动趋势NA；未作额外检索、独立复现或实验，不声称全部研究、真实增长或商业需求。遗留覆盖和月界见报告。下一M04-A独立月度专项；站点工作流部署及实际域名回读另核验。

质量校验：新增M03站点测试（保留M02归档正文与摘要一致性检查，首页最新摘要断言移至M03）；9项单元测试、validate.py（175篇/55团队/0候选）通过。35条书目ID与目录日期/来源/arXiv/主题一致，L1全文证据、三月内部和三个月跨月ID/arXiv/DOI/规范化题名去重、季度十主题表MD/HTML一致、全部站点本地链接/锚点通过。59条判决和148条种子记录逐项未改；1/2月筛选、历史页面和年度快照经主分支回读与本地测试快照一致。11文件交付，不改catalog或历史快照，未改发布权限或工作流。
