# 2026 年 6 月 · M06-R1 检索与初筛

执行日 2026-12-20。首次公开窗口为 UTC [2026-06-01, 2026-07-01)。[结构化记录](screening.json)保存目录版本、逐项分流、实际查询、来源、版本事件、分类和理由。只作限定覆盖初筛，不发布正式统计。

## 基线与去重

开始于 d0e95a9，工作中快进到 794363a（四月正式发布），目录未变。已读项目规则、Issue #1 及评论、正式目录和自动候选。一至四月筛选记录的正式样本为 19、22、35、20。随后同步 2503a14，已读五月 R1 筛选78项、日志及初步分析。五月正式报告与 opportunities 尚缺。R2 冻结前重读最新 main、上述文件及新到的月界候选。

188 条逐项分流。历史筛选有其他月份日期 116 条，其他 arXiv 编号月提示 46 条，缺编号且未由此前日期分流 19 条，六月编号 7 条。55 团队，自动队列空，不能推断自动扫描已成功。7 条中 DeskCraft 目录为十月会议，仍回查六月预印本。19 条按题名逐一补搜（Q131–149），发现 RefineAct 的[录用消息](https://lab-design.github.io/news/2026/06/19/refineact-ase-2026/)与 AgentBreaker 的[材料索引](https://zenodo.org/records/21063932)，两项仅列日期队列。其余未取得可支持归入六月的新证据。接受日期、数据库更新时间均不作首发。

## 检索路径与流量

- [arXiv cs.SE 六月列表](https://arxiv.org/list/cs.SE/2026-06)含交叉列表。首屏及 show=50&skip=50…600 每次加50，13页624个唯一编号，顺序见 cs_se_ids。一次性 show=2000 失败后改为逐页。题名同时匹配 agent|harness|skill[s ]|mcp|swe-bench 和 evaluat|bench|test|reliab|risk|safe|fault|fail|robust|diagnos|verif|secur|monitor|assur|trust|regress|trac|assess|behavio|bug|measur|audit（忽略大小写）得75条，另选10条治理、恢复、监督等相关题名。未入详细筛选的题名未逐篇读摘要。cs.AI、cs.CL 仅查看六月列表入口。五月和七月 cs.SE 查首屏，非逐页。
- searches.key 对应 Q 编号。Q1–16、35–78、120–125 开放主题与日期补检，含覆盖、生成、判定、故障注入、模糊测试、归因、运行时、记忆、回归及多智能体。Q17–25、33–34 定向 OpenReview、ICSE、ISSTA、FSE、ASE、ICST、ICLR、ICML、NeurIPS、ACL Anthology、ACM。Q26–32、119 等定向 Google、Microsoft、Anthropic、OpenAI、METR、Berkeley、Stanford、Princeton。Q79–100、115–118、126–149 追查题名、版本、邻月及机构来源。Q101–114 引号编号检索未补回原页。
- 每式只取搜索服务首批（请求至多10项、3800 token），无稳定分页。150式共解析963个结果标题块，含重复及无关结果，26式未解析到结果块记 null。parsed_hits 为可解析块数，june_ids 为 URL 可识别的六月编号，均非数据库命中总量。检索器未严格执行域名和日期过滤。另试全文索引 agent testing evaluation reliability after:2026-06-01 before:2026-07-01，返回八月等错位片段，未作日期证据。原站摘要、会议及机构站点存在访问缺口，未枚举全部论文集或55团队。未做引用数据库全量爬取。
- [ToolMaze 初版参考文献](https://arxiv.org/html/2606.05806v1)回查 ReliabilityBench 2601.06112、AgentProp-Bench 2604.16706、STT-arena 2605.18548。[Hacker-Fixer 初版参考文献](https://arxiv.org/html/2606.08960v1)回查 EvilGenie 2511.21654、RvB 2601.19726。均有早期编号，排除六月新增。AgentBeats 初版 HTML 未取到。会议线索 SpecOps 已归三月，Grounding AI Agents in Contracts 命中 2608.17177，AgentChaosBench 与 2608.14680 的对应仍待证。Agent-Pex 项目页有三月成果，不按网页命中月新增。
- 以无版本编号合并多次命中，核对既有 ID、已知 DOI 及规范题名。2606.24595 的 MEMPROBE 与 MemAudit 同号合并；作者字段来自原页或检索片段，跨平台改题、作者顺序和缺 DOI 条目仍需 R2 复核。仅有能力榜单、使用智能体测外部软件、训练或一般领域应用的结果按理由分流。检索结果中的纯数学、图像检索、通信等明显非目标噪声未建逐篇记录。

## 归月与证据

[arXiv 公告规则](https://info.arxiv.org/help/availability.html)区分提交与公告。2606 只给月份线索。00448、01317、01416、01494 的 v1 提交在五月末；29955、29957、31372、31498 在六月29–30日提交，尤其美东夏令时20时对应 UTC 次日零时，不能按提交日认定。逐项核对早期公开稿与实际公告。四月遗留 2604.28093、2604.28049 在 Q129–130 回查，未见支持六月首发的证据；[AgentSuite](https://proceedings.mlr.press/v306/suh26a.html)仅确认七月正式记录，OpenReview 首发仍未知。AgentWatch 有六月机构白皮书，须查学生项目先行披露。

120条详细记录含117条 arXiv、1项机构白皮书及2项无编号日期线索。46直接、54范围边界、2日期未分配均 pending；18范围排除。71条取到原站摘要，其中64条仍待核。其余为题名、搜索片段或事件线索。原站摘要可能是修订版，版本事件仅列已解析信息。first_public_date 保留 null 直至 R2 判定。没有正式分级、独立复现或冻结分母。

Q150 复核五月移交的 [LongDS-Bench](https://arxiv.org/abs/2605.30434)。v1 提交为 05-28 18:00:20 UTC，按常规排程为 06-01 00:00 UTC 公告，非实测。八月、九月修订单列。五月与六月均留待核记录，正式计数前只能归属一个月。AgentSuite 的 OpenReview 本轮仍未取得有效日期。五月 cs.SE 另尝试 skip=450、500、550、600、650，前四页未解析，末页2条，不能排除同期其他迟到项。

下一检查点 M06-R2。对100项直接及范围候选和2项日期线索核查，重点补齐未读原页、五月交接、同题异名、初版、实验与复现证据。只交付六月数据，不处理跨月分析。
## M06-R2 · 2026-12-20 · 限定冻结

执行基线 b653b707801e439970871b89f683672cde02f91e。重新核对五月及目录。冻结前五月状态为 M05-R2-frozen，五月61篇已冻结，新增交接已复查。六月初筛的120条全部保留，102条待核记录本次处理为35 L1、27 L2、31 L3、4排除、5日期待核。保留初筛排除18，另增五月移交1篇L1，合计121项。目录原239篇，复用7项、新增56项，现295篇、55个跟踪团队。正式ID清单见 freeze.ids。冻结版本为首次含本节的提交。

### 证据取得与补检

- screening.searches 的 Q151–252 按初筛待核顺序逐题检索作者、出版与资源；Q253–289 包含日期、会议、资源及别名追踪；Q290–353 对初判的64项用题名加 before:2026-06-01 补查早期披露；Q354–377 补查未确定机构；Q378–387 追查 OpenReview、ICML 等。每式首批至多10条，日期过滤未严格生效，parsed_hits 仍以可解析标题块计，重复不去作总量推断。Q388–389查五月新移交，Q390–488为99个原候选编号补查撤稿状态。精确编号查询常返回空结果，未命中不能证明无撤稿。338式有2237个可解析块，107式未解析。
- 按编号取 arXiv 原页、v1 摘要、初版 HTML 或 PDF，直开失败时回查原始索引的正文、会议、作者站和资源。L1 中25篇锁定v1，11篇从 arXiv 索引取得正文关键章节但未锁版本，review_source 为原始入口，review_locator 为复查位置。L2 以摘要或原始记录为最低要求。AgentArmor/ClayBuddy、AgentLens/Agent MechSuits、MEMPROBE/MemAudit 按同号合并。会议日程与作者自报录用不代替正式出版日。正式版与资源事件按可证精度保留，不以核查日期填补。
- 按目录ID、无版本编号、非空DOI、规范题名检查，结合作者与别名核对。AgentBeats 与[四作者立场文](https://proceedings.mlr.press/v306/liu26gy.html)共享评测理念，作者范围和实验不同，不把立场文当作同一正式版。[Human-on-the-Bridge](https://arxiv.org/abs/2606.16871) 与[配套工程论文](https://arxiv.org/abs/2605.24134)分开。未系统覆盖付费全文、所有非英文成果和私有复现实验。SkillGuard 与 AgentRiskBOM 仅二级材料，限L3。
- [Reins AI](https://www.reinsai.com/portfolio/monitoring-agentic-systems-before-theyre-reliable)及[研讨会论文](https://openreview.net/pdf/312460bd720865cac32bc423938490fce6380500.pdf)指向五月26日，[Monitoring Agentic Systems Before They're Reliable](https://arxiv.org/abs/2606.02494) 移交五月复核。[伯克利五月19日消息](https://www.ischool.berkeley.edu/news/2026/awards-honor-may-2026-graduates)已披露 AgentWatch 成果，六月为白皮书。[Reproducing, Analyzing, and Detecting Reward Hacking in Rubric-Based Reinforcement Learning](https://arxiv.org/abs/2606.04923) 主要为模型训练。另有 [Looking Is Not Picking](https://arxiv.org/abs/2606.16364v3) 在Q205的版本历史及[镜像](https://arxiv.cnoctave.top/abs/2606.16364)中明确标注11月22日撤稿，旧摘要未同步，排除。
- [What Breaks When LLMs Code? Characterizing Operational Safety Failures of Agentic Code Assistants](https://arxiv.org/abs/2605.30777) 周五提交，同样推算6月1日UTC公告，[作者组](https://resaid-lab.github.io/posts/what-breaks-when-llms-code/)六月11日介绍。五月明确将两篇移出其分母。
- [LongDS-Bench](https://arxiv.org/abs/2605.30434) 五月28日18:00:20 UTC 提交，按[排程](https://info.arxiv.org/help/availability.html)暂计六月。五月末提交的00448、01317、01416、01494按六月公告；29955、29957暂计六月30日。无逐篇上线秒级日志，出现更早公开时另行修订。
- 日期未决五项为 [Your Agent Has a Genome](https://arxiv.org/abs/2606.15579)（四月索引日期）、[Failure-Based Testing for Deep Reinforcement Learning Agents](https://arxiv.org/abs/2606.31372) 与 [Governance Gaps in Agent Interoperability Protocols](https://arxiv.org/abs/2606.31498)（推算七月1日UTC）、RefineAct（[机构库](https://publications.polymtl.ca/83285/)晚于消息）、AgentBreaker（[材料](https://zenodo.org/records/21063932)不代替论文）。均不入分母。机构信息未确认则留空。复现及商业需求未实测。

[当月分析](analysis.md) · [机会登记](opportunities.md)。M06-R3 以冻结清单发布月报，发布前再核五月交接及并行目录，保留其他月份和趋势工作。

## M06-R3 · 2026-12-20

[六月月报](../../reports/2026-06-monthly.md)与[静态页面](https://aer.edustack.org/reviews/2026-06-monthly.html)按冻结提交 1effb336df137c55ce13cc4ffe88728791111dd4 发布。63篇（36 L1、27 L2），31 L3、22排除、5项日期待核。六月冻结时目录295篇、55团队。五月移交两项仅六月计数。年度置顶与历史快照保留。未独立复现，未改动趋势数据。部署及在线核验见 [Issue #1](https://github.com/bitifirefly/agentic-evaluation-research/issues/1) 的 M06-R3 记录。后续迟到证据按版本修订。
