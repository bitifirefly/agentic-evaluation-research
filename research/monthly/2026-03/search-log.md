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
