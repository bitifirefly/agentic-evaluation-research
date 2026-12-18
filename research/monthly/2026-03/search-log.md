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
