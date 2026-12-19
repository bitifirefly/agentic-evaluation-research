# AER 纵向分析数据规范 v0.3 · 试行版

2026-12-20 · **负责人批准试行** · [F2 审阅版本](https://github.com/bitifirefly/agentic-evaluation-research/commit/8a86be4d712315faaeb31aaa97c989ec685792af) · [配套协议](PROTOCOL.md) · [上一稿](https://github.com/bitifirefly/agentic-evaluation-research/blob/8043d79604cb816e54fead5750c2df71b7d58cc9/research/trends/SCHEMA.md)

以下为新增记录的逻辑字段。可引用既有 JSON、Markdown 段落或固定提交下的表，避免复制目录数据。第一季度保留原文件、ID 和历史取值。未提供的字段不得假定已通过。此稿不要求迁移历史文件或建设新服务。

## 1. 标识、时间与空值

- 每批用 batch_id、schema_version、protocol_version、checked、reviewer、source_commit、source_blobs、prior_batch、scope、limitations 定位。版本修订保留原 ID，增加 revision、supersedes、reason。按实体类型、ID、修订号唯一。引用跨批对象时带批次和版本。
- catalog_id 指正式作品，不能用标题作主键。doi 规范化前缀及大小写，arxiv 去除末尾版本号，证据另存精确版本。多键指向不同作品时暂停合并。待核记录可用来源和局部 ID 标识，不能进入正式关系。
- 日期保存 YYYY、YYYY-MM 或 YYYY-MM-DD 的已知精度，按 UTC 分月。first_public_date 决定作品月份，publication_date、first_available_date、checked 分别表示正式出版、该证据可得和实际核查。事件保留 type、date、source、version 和不确定性。后续缺值不擦除旧证据。
- 未知使用 null 并在 missing_reason 按字段给原因。0 表示核实为零，空数组表示本次指定范围检查后为空。未检查须另记 not-assessed。百分比同时留分子、分母、单位与排除规则，无可用分母时数值为 null，展示为 NA。

## 2. 证据链与最小字段

| 实体及键 | 必需信息 | 约束 |
|---|---|---|
| 样本 snapshot_id | source_commit、source_blobs、selection_rule、months、paper_ids、counts、coverage | 引用每月 screening 与日志，记录冻结状态、检索变化。唯一作品数与 L1/L2、各月计数相符。 |
| 证据 evidence_id | catalog_id、url、source_kind、version、location、first_available_date、checked、access_status、time_conflict、limitation | 能定位原文节、表、页或存档。原文、实现和标注版本分开。 |
| 主张 claim_id | catalog_id、evidence_ids、type、object、quality_attribute、problem、defect、foundation、method、oracle、environment、metrics、findings、limitations、unresolved、artifact、verification_state | 每篇允许多条。区分 author_report、editor_inference、independent_replication。复现需独立记录。artifact 记资源、许可、版本、可得性、是否实测。 |
| 测量 endpoint_id | claim_id、role、target、oracle、unit、numerator、denominator、eligibility、budget、version、location | role 区分主要、次级及干预终点。记录全体、可比较、入选、未判定及排除原因。不同判据须检查交集。 |
| 候选 pair_id | 两个作品 ID、命中理由、词表与模型版本、screen_state、sampling_frame、seed | 无序键按作品 ID 排序。同月与跨月分开。待审与明确排除分别保存。 |
| 关系 relation_id | from_claim、to_claim、relation_type、direction、support_evidence_ids、counterevidence_ids、explanation、scope、citation_state、independence_state、review_state、reviewer、checked、version | 端点及证据可解引用。反例与替代解释单列。方向不得由 ID 或月份推断。 |
| 组合假设 hypothesis_id | producer_claim、consumer_claim、output_type、required_input_type、adapter、proposed_test、counterexample、verification_state | 只记拟议接口，未实证时不进直接关系集合。 |
| 依赖 dependency_id | 涉及作品、团队及机构来源、共享任务、数据、轨迹、标签、代码、模型、实验来源、判断与依据 | 独立研究组数与独立实证数分别可空。共享数据的不同分析另记方法差异。 |
| 线索 thread_id | problem_definition、first_observed_month、evidence_by_month、relation_ids、method_branches、progress、disagreement、unresolved、next_questions、counterevidence、independence_state、scope、state | 每一相邻月判断列具体关系 ID。隔月和同月关系不得补段。保留孤立、暂停、拆分及合并历史。 |
| 趋势 assessment_id | thread_ids、type、claim、window、view、common_gate、type_gate、support、counterevidence、sensitivity、state、review_refs、owner_decision | 一项明确命题一份判断。每个条件留结果、出处和理由。审核通过与发布决定分开。 |
| 机会 opportunity_id | monthly_ids、thread_ids、hypothesis_ids、literature_evidence、gap_limit、falsifiable_test、baseline、metrics、cost、feasibility、academic_value、engineering_value、commercial_evidence、competitors、originality_risk、stop_rule、status | 有来源的多对多映射，保留被合并问题。假设和已验证需求分开。 |
| 变更 change_id | prior_ref、new_ref、event_type、changed_fields、affected_ids、recheck_scope、decision、reason、checked | 新作、修订、出版、补录、更正、撤销、判据与覆盖变化分列。历史视图不可覆盖。 |

## 3. 判定约束

同问题 same-problem 为无向。inheritance-confirmed 需引用与实际采用，improvement-demonstrated 需比较证据，方向明确写出起点和终点含义。divergence-supported 需可核取舍。complementary-hypothesis、adjacent、unknown/insufficient-evidence、unrelated-confirmed 不作直接支撑。允许同一作品对有多个主张层关系。计数时标注作品对、关系或实证单元。

独立审阅记录沿用 [C5 评审包](2026-Q1/c5-review-packet.json) 的 fields_to_fill，追加判断所用材料版本、遮蔽情况、分歧和裁决。关系可标 provisional、independent-review-pending、disputed、reviewed。reviewed 需可追溯的独立判断，分歧未决保持 disputed。

趋势类型键与七项共同条件、各类型 required 键沿用 [D2 规则](2026-Q1/d2-rules.json)。每项结果限定 pass、partial、unknown、fail，附证据定位；缺键不通过。各状态按下表使用。

| 状态 | 使用条件 |
|---|---|
| not-assessed | 未定向检查 |
| insufficient | 已查但关键证据不足 |
| hypothesis-only | 尚待验证的组合或解释 |
| observed-signal | 有正向观察，尚未满足全部条件 |
| specific-claim-refuted | 明确反证推翻所述具体命题，须写明范围 |
| eligible-for-owner-review | 两组条件全部 pass，独立审阅有据，关键争议已处理。仅可提交审阅。 |

## 4. 第一季度兼容与复核

1. [快照](2026-Q1/snapshot.json)及月度筛选提供作品层。C1–C4 的 claims 与 evidence 为早期论文级记录，部分测量只保存在文本中。新抽取的次级终点需要独立定位，不能把旧字段空缺当作没有次级问题。
2. C1–C4 的 pairs 与 relations 保留原审查范围。按 [D1](2026-Q1/d1-edge-audit.json) 的 relation_id 和 thread_id 连接，再叠加 [D3](2026-Q1/d3-evidence.json) 的 existing_edge_updates。narrow_candidates 与 secondary_endpoint_probes 分列，不提升为直接关系。D2 是历史判断，发生 D3 更新时复核受影响命题。
3. [E1](2026-Q1/e1-crosswalk.json) 追溯月度机会与重点问题，[E3](2026-Q1/e3-audit.json) 保存去留建议。两个入口并查。批间变化与适用边界见 [F1](f1-analysis.md)。
4. 交付前检查引用完整、身份冲突、日期与证据时间、各口径分母、独立性未知值、重复导入、局部更新和全量重建一致性。模型参与时保留输入清单、模型及提示版本、参数和人工核查记录。第一季度脚本只覆盖已有结构与特定案例，无法自动验证研究语义或未来全部字段。
