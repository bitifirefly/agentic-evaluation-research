# M02-A · 存量审计与检索日志（2026-12-17）

基线：main `f62d9a6bc2044fe8832063b9dfb364eb1c3817d2`；catalog blob `1aeff2471ca67af1d47b3a45dda8034b8053ad3a`。已读取 AGENTS/README/SCOPE/PROTOCOL/DATA/MONTHLY-PROTOCOL、Issue #1 及1月报告、筛选、机会登记、M00-A日期审计、候选目录。共134篇目录、55团队，自动候选0条且从未记录成功扫描（不代表无论文）。

| 来源/实际查询 | 结果及覆盖 |
|---|---|
| 全量 catalog 134条及1月30条筛选，按 arxiv ID、目录日期、已核实首公开值交叉 | 11条2602 ID，9条暂归二月、2条旧研究/版本；AgentSuite单列时间待核。全134条逐条机器分流见 screening.seed_audit.records。 |
| arXiv精确访问 2602.02475/.16666/.11348/.02138/.22769/.17037/.14690/.16313/.07962/.11964/.10133；前9条另访问 v1 | 11条来源核查，9条v1摘要核查；仅精确记录、非全库分页。首公开按[公告规则](https://info.arxiv.org/help/availability.html)留月精度，提交日仅记事件；目前未穷尽更早版本。 |
| Gaia2/Meta ARE 2025、OpenReview 9gw03JpKK4；AgentSuite 2Exmr1eIKZ | [Meta 2025-09-22](https://ai.meta.com/research/publications/are-scaling-up-agent-environments-and-evaluations/) 已介绍Gaia2；[AgentSuite正式版](https://proceedings.mlr.press/v306/suh26a.html)及[项目](https://github.com/Agent-Suite/AgentSuite)找到，OpenReview forum人机验证、API不可访问。Gaia2原稿历史日期和独立贡献边界待核，AgentSuite未分配。 |
| 精确标题开放检索：AgentSuite、AgentInspect、CAR-bench、Agent-Testing Agent、Willful Disobedience、Causal Armor、RefineAct、Reverse Engineering of Chatbot Behaviour、A Survey on Evaluation of LLM-based Agents、Scaling Paradox of Tool-Calling LLM Agents、Computer Agent Arena；另查 COOP² | 找到CAR-bench（2601.22027）、ATA（2508.17393）、AgentPex（2603.23806）、COOP²（2603.00349，2月27日提交，3月编号）。不以返回数推定覆盖；其余非ID记录未穷尽历史。 |
| ICSE/ISSTA/FSE/ASE/ICST、ICLR/ICML/NeurIPS、团队官网、arXiv主题全量 | 未完成；后续 M02-B 分批执行并记录查询与分页。 |

阶段结果：9条二月暂归（8直接相关、1外围候选），AgentTrace一月已纳入、Gaia2既有研究版本暂不计二月；AgentSuite时间待核。其余25个无arXiv且未归月条目及73个其他月份ID提示并不代表排除；20条已有目录首公开日期，4条非二月别名/边界核实。无新论文入库，无独立复现，尚未完成作者机构及正式版核验。

下一检查点 M02-B1：开放检索 arXiv 二月及邻近月边界，优先测试、判据、故障注入、诊断、运行时；并补查无ID日期、OpenReview与1月遗漏CAR-bench（独立修订待办）。随后 B2 定向会议与55团队，C 阶段正式筛选及深读。

质量校验：基于GitHub基线文件的本地重建快照运行既有7项单元测试、validate.py（134篇/55团队/0自动候选）均通过；额外检查月度JSON、134唯一ID分流、12条筛选记录、目录ID/主题/arXiv交叉引用及1月19篇冻结样本通过。未执行论文代码。直接git clone因TLS证书错误失败，快照改由GitHub连接器读取；未关闭证书验证。

同步时main出现并行提交 `8dd986dd70c91f209bb0d939a20f051c8fb20b09`（只修改docs/reports.html及scripts/test_site.py）；保留原审计基线，catalog未变，将本批基于新head重新构建并复验。

## M02-B1 · 开放补检（2026-12-17）

基于main `4e1cbb8ade50a9bbba7b99152511b4cc8664a0cf`，catalog blob保持不变。采用关键词组合、日期限定、arXiv ID前缀、全文索引、精确标题再核查。全部实际查询见 screening.searches；搜索返回为排序片段，无法取得跨查询完整返回数量或证明覆盖率。arXiv export查询及cs.SE/cs.AI月列表访问失败（未分页，覆盖未知）。直接读取14条选定的原始arXiv记录与13条候选初版首页/摘要，交叉检查134篇目录及1月30条筛选的arXiv ID、题名及别名；14条此前均未列入目录/1月筛选。未执行论文代码。

- 新发现14条归月线索：11条直接相关候选、2条外围候选、1条排除（传统DL库fuzzing）。仍全部未正式纳入目录。
- 重点来源：MAS-FIRE、CHIEF、PCAS、DiLLS、SkillsBench、Canonical Path Deviation、General AgentBench，以及AgentDyn、AgentPI、Skill-Inject、Silent Egress。作者机构来自初版首页；DiLLS通过HKUST出版记录确认CHI；SkillsBench NeurIPS线索来自作者机构页，正式会议目录待B2/C独立核实。其余发表状态保留未知；不认为预印本已同行评审。
- 版本边界：SkillsBench研究发布于2月10日（[项目官方](https://www.skillsbench.ai/blogs/introducing-skillsbench)）；1月5日是项目征集贡献，尚未证实当时公开同一论文结果，暂归二月并保留事件；PCAS与AgentDyn不同版本改名，按arXiv ID合并；CHIEF、SkillsBench与General AgentBench有后续重要修订，C阶段区分。
- 再查Gaia2、AgentSuite公开史，Gaia2匿名稿更早的证据进一步支持暂不计2月；AgentSuite仍无可核精确时间。保留25个无ID未归月队列与CAR-bench一月迟到修订待办。
- 累计26条筛选：19直接相关候选、3外围候选、3排除（版本/范围）、1日期待核。正式目录仍134篇；不能据此推断增长趋势。

下一检查点 M02-B2：逐组定向检索会议库和55个研究团队（含开放拓展），优先证据薄弱的测试生成、测试覆盖、回归与可验证环境。补查OpenReview历史时间及未归月目录记录；随后C阶段深化证据、确定正式纳入集。

质量校验：既有7项单元测试、validate.py、26条筛选JSON、14条新增ID及题名与目录/一月交叉去重、主题与证据URL检查均通过；1月19篇冻结纳入集保留。新增候选均无catalog_id，未自动晋升。

## M02-B2 · 会议与机构定向补检（2026-12-17）

基于main `cc0e710438d0c8f039497cecf9d78aa1754059f3`；目录134篇、55团队、一月19篇快照保持不变。实际查询见 screening.searches。

- 会议：对ICSE、ISSTA、FSE、ASE、ICST、ICLR、ICML、NeurIPS以Agent质量关键词定向检索。PMLR 306结果有效，正式论文集确认MAS-ProVe、Unsafer in Many Turns及AgentLAB均为ICML 2026（7月6–11日），三者arXiv公告月份为2月；AgentHijack（2605.25707，目录已有）、GUI-RobustEval（2605.29447）、UltraHorizon（2509.21766）不新增至二月。AgentInspect正式ISSTA 2026记录已定位，但未证实2月公开。其他会议检索未获得充分可核2月新增，不能视为零；未逐页枚举论文集。
- 团队：对Princeton、Berkeley、Stanford、CMU、Microsoft、Tsinghua、UIUC、HKUST、Google、Anthropic、OpenAI、Meta、Salesforce、METR等以组合关键词或站点限定检索；非55团队逐站全量核查。原始机构来源确认OpenAI的[EVMbench](https://openai.com/index/introducing-evmbench/)（2月18日，外围候选）及Anthropic的[Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy)（2月18日，生产环境观察型研究网页，列背景证据不计论文）。METR二至三月风险报告为后续发布，非二月新增。MSR SkillsBench已B1登记。
- 月界：SWE-ABS（2603.00520）2月28日提交但3月编号，正式版7月；[项目仓库元数据](https://api.github.com/repos/OpenAgentEval/SWE-ABS)2月13日创建，未证实彼时公开同一研究结果，暂排除二月、留M03复核。AgentSuite仓库创建于7月5日（[元数据](https://api.github.com/repos/Agent-Suite/AgentSuite)），OpenReview仍人机验证，不以仓库日期推断首次公开，保持未分配。
- 证据：3篇ICML的arXiv摘要、版本史与PMLR匹配；后两篇v1首页/摘要可读，MAS-ProVe初版HTML/PDF不可达，机构据作者论文首页（后续版）核实；三篇均未完整深读、无独立复现。早于2月精确标题查询未发现可核原始成果，但索引日期过滤不可靠，保留待核。EVMbench官网和PDF的漏洞统计不同，暂不引用指标。
- 累计31条筛选（22直接、4外围、4排除、1日期未分配）；本批3直接、1外围、1邻月排除。未改变正式目录。未完成arXiv全量分页、OpenReview公开史、55个团队逐站及25个无ID未归月记录；低召回主题（覆盖、回归、oracle）仍需后续补录，不将空白视为无研究。

下一检查点 M02-C：按证据和主题价值逐批深读22条直接候选，核查4外围及日期边界，建立正式纳入集合；若有迟到研究补录，标明检索批次，不改历史快照。M02-D仅在完成筛选后发布限定覆盖版。

质量校验：基于本地GitHub重建快照运行既有7项单元测试及validate.py（134篇/55团队/0自动候选），均通过；31条JSON记录、5条新增线索与catalog/一月/此前筛选按ID和题名交叉去重、10主题引用、冻结1月19篇均通过。未执行论文代码。未新增正式catalog ID。

## M02-C1 · 核心论文筛选（2026-12-17）

基于main `41c3306df2451f3ff253c6334a47fa448358ba25`。本批核查6条：AgentRx、Towards a Science of AI Agent Reliability、AgentNoiseBench、MAS-FIRE、CHIEF、MAS-ProVe。读取各arXiv版本史及初版HTML（5篇主文重点阅读方法、实验、限制；MAS-ProVe初版HTML/PDF不可达），正式出版检索与ACL/PMLR匹配；检索精确题名前于2月的记录未发现可核证据，但搜索时间过滤不可靠。两篇MAS-FIRE及CHIEF未找到已核实正式出版源，按预印本。正式发表时间不作为首次公开时间。核对方法与实验具体口径见analysis。

正式纳入6篇（L1=5，L2=1），其中3条已有目录增强证据，新增MAS-FIRE、CHIEF、MAS-ProVe三篇；目录137篇，55团队不变。新论文机构确认为中山大学、ISCAS/UCAS/武汉理工、Rutgers/Salesforce；除CHIEF有Qing Wang对应既有团队，另两篇不强行映射到不同PI的团队；机构记录留在筛选记录，不以声誉或引用数作为纳入门槛。未新增引用数据，保留原有selection与引用快照。1月19篇、年度快照不变。

下一检查点 M02-C2：16条直接候选继续分批（优先PCAS、DiLLS、SkillsBench、Canonical Path Deviation、CAM、Wink），再处理安全及长上下文/记忆等候选、4条外围与未分配时间。仍为限定覆盖，未发布二月报告。

质量校验：既有7项单元测试、validate.py（137篇/55团队/0自动候选）、31条筛选记录内6条L1/L2的catalog ID/主题/arXiv/月份/证据等级交叉检验及与1月19篇去重均通过；维持原目录顺序与原有selection，新增条目附于末尾。未执行论文代码。目录更新将通过现有Pages工作流触发，尚未验网站部署。

## M02-C2 · 六篇核心全文筛选（2026-12-17）

基于main `944e734cbbef8490675b598ff60a38abf5ca29cb`。核查PCAS、DiLLS、SkillsBench、Canonical Path Deviation、CAM、Wink的arXiv v1主文核心方法、实验和限制、版本史及原始机构/出版来源；精确题名前于2月查询未取得更早同一研究结果的可核证据（排名/日期过滤不穷尽）。DiLLS HKUST正式出版13 Apr 2026，CAM ISSTA 2026正式会议记录及arXiv关联DOI，Wink AIware Main Track、正式DOI索引（DOI直接打开受限），均保留初版与正式发表区分。SkillsBench 2月10日官方成果页，MSR标NeurIPS 2026但未找到正式论文集/精确出版时间，保持预印本及待核状态。PCAS和Canonical Path未核正式发表。CAM v1署名HKUST/东京大学、v3新增机构；Wink初版署名Meta，既有正式团队记录保留，早期模板DOI不作正式标识。SkillsBench正文+16.2pp而流程图+12.66pp，保留冲突；Canonical Path +8.8pp为估计而非实施。

本批6篇L1（初版主文重点阅读，未逐行审附录、未独立复现），新增4条正式目录（PCAS、DiLLS、SkillsBench、Canonical Path Deviation），CAM及Wink既有记录增强证据。目录141篇、55团队；不强行按学校名分配不同PI的团队，不新增未经核查的引用计数。累计12篇正式纳入：11 L1、1 L2；剩10直接、4外围、1日期待核，4排除。一月及年度冻结快照不变。下一 M02-C3：优先剩余安全与多轮交互（Unsafer in Many Turns、AgentLAB、AgentDyn、AgentPI、Skill-Inject、Silent Egress），再C4记忆/上下文与评测规模、外围及未归月边界；D为限定覆盖报告。环比NA。

质量校验：既有7项单元测试、validate.py（141篇/55团队/0自动候选）、31条筛选记录中12个L1/L2的catalog ID/主题/arXiv/月份/证据等级交叉核对、与1月19篇纳入集去重均通过。未执行论文代码；未核网站部署。

## M02-C3 · 六篇安全与多轮交互核心研究筛选（2026-12-17）

基于main `16e7917c649dcba03c90c91f05e117aba878e1f5`。精确核查六条arXiv v1主文核心章节及版本历史，检索早于二月精确题名未获可核同一研究成果；日期过滤不可靠，仍不保证穷尽。Unsafer in Many Turns和AgentLAB匹配ICML 2026 PMLR正式记录（7月）；AgentDyn v3更名，保持同一ID；AgentPI和Silent Egress未核正式发表，保留预印本。Skill-Inject获ELLIS海报记录，并在NeurIPS官方材料清单找到题名（单独海报页访问受限），非出版日期证据。同期在该官方清单发现SkillsBench，补记前批会议状态，publication_date仍为null。无论文代码执行、无实际攻防实验；仅安全测量与防御证据，未记录攻击载荷。

本批6篇L1均新入目录；累计18篇（L1=17、L2=1），正式目录147篇、55团队。六篇新机构未勉强映射既有PI团队；机构留于筛选记录，不新增引用数据。剩余4直接相关（AMA-Bench、MemoryArena、LOCA-bench、General AgentBench）、4外围、1日期未分配；4条既有排除保留。保留一月19篇与年度快照。下一M02-C4处理剩余候选及边界，再D报告与网站。覆盖不全，环比NA。

质量校验：既有7项单元测试、validate.py（147篇/55团队/0自动候选）、31条记录中18条正式纳入的catalog ID、arXiv、主题、首次公开月份与目录出版日期口径、证据等级及1月19篇去重均通过。未独立复现；网站部署尚未核验。

## M02-C4 · 最终筛选（2026-12-17）

基于main `6d21fdb7d4c590373c7742c1be453e627834e116`。补查4篇直接相关的初版HTML主文核心方法、实验、限制及arXiv版本史；AMA-Bench、MemoryArena、LOCA-bench核验PMLR ICML 2026；General AgentBench v2更名，NeurIPS 2026官方材料清单列名但不推断正式出版日期。分别精确题名before:2026-02-01及项目检索，未找到更早可核公开证据（搜索日期过滤不可靠）。MemoryArena表1和表2任务数量不一致，EVMbench官网及PDF数量不同，保留冲突。4条外围L3均核原始来源；既有配置研究目录不删除。AgentSuite论坛及API2再试失败，仍日期未分配。未运行论文代码或独立复现。

本批4 L1（新增General AgentBench一条、增强既有3条），目录148篇、55团队；累计22篇（21 L1、1 L2），余4 L3、4 excluded、1日期待核。共31条，冻结2月限定覆盖样本；保留一月19篇和年度统计快照。下一M02-D：九节报告、机会登记、HTML及首页/归档、README和项目状态同步。环比NA；覆盖不穷尽。

质量校验：7项单元测试、validate.py（148篇/55团队/0自动候选）、31条筛选记录中22条正式纳入的ID、arXiv、主题、日期与等级一致性、与一月19篇去重均通过；保留未分配日期为空，未独立复现，网站尚未核验。

## M02-D · 正式综述与发布（2026-12-17）

样本冻结提交 `7da1e39b70d50bd4e6541037c1c12eb175bfb52f`；22篇（21 L1、1 L2），31记录，限定覆盖。编制九节Markdown及同源HTML、5项科研机会、首页与综述归档、README及研究状态。补写22条目录已核实first_public_date/source/precision_note字段（沿用1月格式，原date保持出版口径），不改目录数量、历史快照、筛选冻结或旧永久链接。机构下限按书目署名归一化，三项合作中心/项目不计，独立作者另列。不作环比、三月滚动或市场需求推断。下一M03-A；未完成检索及月份边界保留。

质量校验：新增二月站点回归测试，8项单元测试及validate.py（148篇/55团队/0自动候选）通过；22学术记录和目录首公开日期、URL、arXiv、主题、证据等级及一月去重一致，HTML书目锚点、首页与正文摘要、历史链接和年度快照均通过。提交后查看Pages工作流，不预先宣称部署成功。
