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
