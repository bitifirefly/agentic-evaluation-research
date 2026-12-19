# AER 纵向分析数据规范 v0.2（审阅稿，尚未生效）
与既有 catalog 和 screening 共用 catalog_id，不修改 frozen screening。建议文件按季度维护；以下为目标结构，不把B1/B2试验JSON宣称为最终兼容格式。所有缺失为null并注明原因；日期YYYY/MM/DD精度分别留存（实际字符串YYYY、YYYY-MM、YYYY-MM-DD），URL为原始证据可定位地址。

| 实体 | 必要字段与约束 |
|---|---|
| sample | snapshot_id, source_commit, source_blobs, monthly_counts, paper_ids, selection_rule；固定ID去重，版本纠错另存 |
| evidence | evidence_id, catalog_id, url, source_kind, version, location (section/page/table), first_available_date, date_precision, checked, access_status, time_conflict, limitation；来源失效保留旧记录与核查状态 |
| claim | claim_id, catalog_id, evidence_ids, type (author_report/editor_inference), object, quality_attribute, problem, method, oracle, environment, metrics, findings, limitations, unresolved, artifact, verification_state；原子主张可多条，具体数值须有分母/条件，独立复现另记 |
| relation | relation_id, from_claim, to_claim, relation_type, direction nullable, support_evidence_ids, counterevidence_ids, explanation, scope, citation_state, independence_state, review_state, reviewer, checked, disputed_reason, version；同问题为无向，继承需引用及采用定位，互补方向为拟议接口非学术继承 |
| interface_hypothesis | hypothesis_id, producer_claim, consumer_claim, output_type, required_input_type, adapter, proposed_test, counterexample, verification_state；不得计为已实现融合 |
| research_thread | thread_id, problem_definition, first_observed_month, evidence_by_month, relation_ids, method_branches, progress, unresolved, counterevidence, independence_state, scope, state, version |
| trend | trend_id, thread_ids, type, supporting_months, evidence_ids, counterevidence_ids, coverage_limits, historical_view, assessment, state, reviewer, checked；类型见协议，数量仅描述样本 |
| opportunity | opportunity_id, relevant_thread_ids, hypothesis_ids, literature_evidence, gap_limit, novelty_search, falsifiable_test, baseline, metrics, resource_budget, engineering_evidence, commercial_evidence, risk, status |
 
关系类型：same-problem（可操作对象/质量属性一致，注明真值区别）；inheritance-confirmed（实际引用+采用）；improvement-demonstrated（直接可比证据）；divergence-supported（同一问题并有方法分歧证据）；complementary-hypothesis（待验证拟议接口）；adjacent；unknown/insufficient-evidence；unrelated-confirmed（须有明确排除依据）。关系状态 independent-review-pending / provisional / reviewed / disputed；未验证引用不自动晋升。来源级别和关系判断分离。禁止把未知当失败、当无引用、当无研究。T01-C 开始前应实现上述最小一致性检查并选择能维护的字段；不提前建设服务。
