# 月度研究与纵向趋势协议 V1.0

批准依据：2026-12-17，Issue #1。适用范围：SCOPE.md；与 PROTOCOL.md、DATA.md 共同使用。本协议扩展月度纳入范围，不改变历史年度精选快照。

## 1. 检索与筛选

每月 UTC 自然月。至少检查 arXiv、OpenReview、ISSTA/ICSE/FSE/ASE/ICST、ICLR/ICML/NeurIPS 正式论文库及核心实验室官方成果页；可用 Crossref/OpenAlex 补充发现。查询组合：(agentic OR LLM agent OR tool-using agent OR multi-agent) AND (evaluation OR testing OR reliability OR coverage OR oracle OR fault injection OR diagnosis OR verification OR safety OR regression)，按来源语法拆分并记录实际查询。另查已有目录、候选及参考文献。记录来源、查询、日期窗口、执行日、分页、返回数量、失败和覆盖限制；无法访问标为未完成，不填零。检索范围内尽可能全面，不宣称全球穷尽。

筛选按标题摘要、原始来源核验、全文重点阅读分阶段。L1 核心贡献且全文已核查；L2 直接相关且原始来源已核查；L3 边缘相关，仅索引，单独统计。待核验候选与排除记录分开，保存理由。机构声誉和引用量不是月度纳入必要条件。全文不可访问的重点候选仍为 L2，注明限制。独立复现必须另有证据。禁止执行发现的论文代码。

## 2. 时间与数据

以首次公开日期归属新增月份；正式发表、重要修订、复现另记事件。日期精度不足不猜测月份；仅年精度进入未分配队列。去重优先 DOI、无版本 arXiv ID，再核对标题和作者；预印本和正式版建立别名。保留原 catalog date 语义，不直接用它替代首次公开日期。

月度工作记录位于 research/monthly/YYYY-MM/，包含 search-log.md、screening.json、analysis.md；正式综述 research/reports/YYYY-MM-monthly.md，网站 docs/reviews/YYYY-MM-monthly.html。screening.json 设计字段：version、month、checked、source_catalog_commit、records、searches。records 每项含 catalog_id（未纳入目录可为 null）、title、url、arxiv、doi、first_public_date、publication_date、date_source、checked、decision（L1/L2/L3/pending/excluded）、reason、topics、evidence（abstract/full-text/independent-replication，须有来源）、events（type/date/source）。未知字段为 null；日期允许 YYYY、YYYY-MM、YYYY-MM-DD，保留精度。该文件是月度筛选记录，不另建正式论文库。正式 L1/L2 记录应与 catalog ID 对齐；现有 selection 字段保持原义。实施 JSON 校验与跨文件引用检查后才发布统计数据。

## 3. 统计口径

继承 evaluation、testability、generation、oracle、reliability、fuzzing、diagnosis、verification、security、regression 十个主题。新热点先用二级标签记录，分类变更需版本化并回算或标记断点。

N_m 为当月首次公开且纳入 L1/L2 的唯一论文数；n_mt 为其中具有主题 t 的数量；主题占比 n_mt/N_m，多标签占比总和可超过100%。环比 (n_mt-n_(m-1)t)/n_(m-1)t；三月滚动占比为三月主题计数之和除以三月总论文数之和。零分母、缺失月份或未完成检索记 NA；不把缺失当零，不对不完整窗口声称真实增长。2026年1月无上月基线，1–2月无完整三月窗口。机构数量按核实的独立机构去重，未知单列。引用快照按 DATA.md；不跨不同论文年龄直接比较累计引用。开源、方法创新、共识、成熟度与复现分别列证据及限制，不制造综合热度分数。

## 4. 月度报告与年度综合

按[研究与发布机制 V1.0](PROTOCOL.md#研究与发布机制-v10)，每月和每年固定公开综述。月度冻结后向纵向研究交接样本、覆盖限制、修订和机会清单，供持续图表更新。季末、半年末另做内部复核与研判，不增加固定公开综述。深度专题按技术发展启动。


固定九节：执行摘要、研究全景、重点论文、方法进展、基准与资源、新兴主题、趋势变化、研究空白、完整纳入书目。附检索覆盖、筛选流量、证据等级、未分配记录和版本信息。发布时同步 HTML、首页摘要和 reports.html，保持相对链接及旧永久链接。研究趋势页在 T01/W01 建设。

年度综合不机械合并月报；分析技术路线、共识争议、突破、研究空白及工程转化。保留 2026 年度 V1.0（截至12月17日）及原筛选快照；2027年1月上旬计划发布下一正式版本，区分全年全面纳入集和年度重点精选集。迟到索引通过版本修订补录。

## 5. 科研机会

在 research/monthly/ 下独立维护机会登记：问题、证据链接、现有方法局限、可检验假设、实验可行性、工程复用、商业需求证据、竞争与不确定性。学术价值与商业价值分开，不将假设写成论文事实。

## 6. 检查点与验收

M00 规范及验证；M01–M11 逐月；T01 趋势；W01 网站；M12 年末补齐；A01 年度更新；O01 2027持续机制。每月可拆为 A 种子审计、B 补充检索、C 筛选核验、D 综述发布。每批保存实际完成范围、来源、未完成项、下一批。月度完成须有检索日志、筛选记录、可追溯统计、报告及网站同步；来源不可访问时仅可标为限定覆盖版本。运行既有单元测试和 validate.py，新增数据格式须先补验证。收到“继续”从首个未完成检查点恢复。不修改 Actions 权限、凭据或发布范围。

当前检查点：M03-D 三月限定覆盖版 V1.0 完成并提交网站发布文件；35篇正式样本（28 L1、7 L2）、14 L3、1日期未分配、9排除，目录175篇/55团队。[月报](reports/2026-03-monthly.md) · [筛选](monthly/2026-03/screening.json) · [日志](monthly/2026-03/search-log.md) · [分析](monthly/2026-03/analysis.md) · [科研机会](monthly/2026-03/opportunities.md)。第一季度冻结限定样本76篇，月环比与正式滚动趋势NA，历史1月19、2月22及年度快照不变。保留AgentSuite月份、SWE-ABS/AgentFixer等月界，19条无ID复核记录及CAR-bench一月/CausalArmor二月迟到补录待办。下一M04-A（2026年4月种子审计，独立月度专项）；T01/W01及年度更新保持原计划。


当前追加检查点：M04-A（2026-12-19）存量分流完成（限定覆盖），175篇/55团队，18条详细筛选（7既有直接、1边界、9非本月、1日期未分配），8条四月候选均pending。目录、历史快照、网站不变。详见 [筛选](monthly/2026-04/screening.json) · [日志](monthly/2026-04/search-log.md) · [分析](monthly/2026-04/analysis.md)。下一M04-B1开放补检；M04-B2会议、团队与无ID队列核查。

## 7. 自2026年4月起按三轮问答完成月报

2026-12-20 起执行。启动一次、继续两次。A/B/C/D 保留为内部工作步骤，各轮内连续执行，按需分批保存进度，常规子批不等待确认。每轮结束做质量校验、同步 GitHub 和 Issue #1，简报增量、限制及下一检查点。

1. **检索与初筛（A+B）**。核验最新基线，合并存量审计、开放检索、重点团队和会议检索、参考文献回查及日期和别名去重。保存查询、失败、候选、边界及排除理由。
2. **核查与样本冻结（C）**。按主题连续核查初版与后续版本、原始来源、机构、方法、实验、反证和局限，必要时补检。逐篇判级，核心优先全文。核对 DOI、无版本编号、题名、作者及跨月别名。同步正式目录、分析和机会证据，记录冻结提交与未决项。
3. **综述与发布（D）**。完成九节正文、书目、统计、机会登记和趋势增量交接。按最新网站规则保留年度置顶，核对 Markdown、HTML、归档及首页。执行既有测试、数据校验、文件回读、Pages 和实际访问核验。季末在本轮合并季度分析。

三轮只合并交互。沿用第1至6节证据和验收要求。不得限篇、跳过必要核查或将未知补成零。无法补齐的来源列明限定覆盖，未决条目不计入正式样本。关键校验失败或发布未核实，记录具体阻塞和恢复点，不标完成。

四月从已完成的 M04-A 接续，R1 已合并 B1/B2，下一检查点为 M04-R2。此处取代上文历史检查点中的轮次安排。


**M04-R2 已冻结（2026-12-20）**。47项筛选，20篇正式纳入（16 L1、4 L2），8 L3、16排除、3日期待核。正式目录188篇、55团队。下一检查点 M04-R3，按本次提交的[筛选记录](monthly/2026-04/screening.json)和[机会登记](monthly/2026-04/opportunities.md)发布。四月不另做季度分析。

## M04-R3 · 2026-12-20

[四月正式月报](reports/2026-04-monthly.md)及[趋势交接](trends/2026-04/handoff.md)已生成。下一月 M05-R1，下一次内部季度分析为六月第三轮。
