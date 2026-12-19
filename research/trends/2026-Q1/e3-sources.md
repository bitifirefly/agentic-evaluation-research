# T01-E3 · 六类竞争方法与公开材料复核

核查于 2026-12-19。配合[审阅稿](e3-analysis.md)和[机器汇总](e3-audit.json)使用。独立业务验收、判据自验证与根因定位沿用 [E1](e1-sources.md) 和 [E2](e2-analysis.md)，另对 Im v9 已有判定做交叉计数。

反查以推翻宽泛创新主张为目的。按下列英文词组检索论文，从正文、数据声明追到作者发布包、文件树或任务清单。保留能改变基线、验证单位或材料可用性判断的条目。未系统覆盖其他语言、专利、闭源系统或未公开版本。记录的日期均在 2026 年，arXiv 日期指版本提交日，存档和代码日期单列。更早公开日、正式发表与同行评审状态未逐项确证，不根据作者自述或接收标记更新目录。外部对照不进入季度样本。作者按首位简记。

## F3 · agent fault injection, coverage, state-verified recovery

- Gou Tan 等，[AgentChaos: Chaos Engineering for Agent Systems via Programmatic Fault Injection](https://arxiv.org/pdf/2608.06790)，08-07 v1，摘要与方法。作者已对程序化注入下的行为退化与诊断做比较，论文列 [ASE DOI](https://doi.org/10.1145/3832783.3837437)。配置数不能替代不同缺陷数。
- Sachin Gupta，[AgentFaultBench: State-Verified Evaluation of Tool-Fault Recovery](https://arxiv.org/html/2611.20711v1)，11-16 v1。作者在隔离环境核对写入和必要读取或验证，并允许结局不确定。第二检查器仍共享意图标签，不能直接视为独立真值。

[AgentChaos v0.1](https://zenodo.org/records/21823973) 标注 08-06，项目 MIT，第三方任务另查。读取 ZIP 中 datasets/data 下 8 个 JSON，共 2,209 行。各文件内 task_id 唯一。HumanEval 与增强版有 164 个同 ID，其中 163 个 query 字符串相同。MBPP 两版 223 个同 ID 中逐字相同的为 0。字符串不同可能只是改写，相同题面也可能有不同测试。均不据此认定独立缺陷或等价任务。若未核实缺陷身份和修复效果，随机注入的触发量只能作过程指标。

## S5 · agent skill update, regression, affected and protected tasks

- Gen Dong 等，[Agent Skills Can Be Harmful: An Empirical Study of Skill-Induced Failures in LLM Agents](https://arxiv.org/html/2608.11888v1)，08-12 v1。作者比较无 Skill 与匹配 Skill，区分功能和效率受损。
- Wei Yuan 等，[Agent Skills Under Change: A Lifecycle Benchmark and Coordinate-Guided Updates](https://arxiv.org/html/2611.39662)，11-29 v1，§2–3。LifecycleSkillBench 已区分预期受影响与应保持行为的任务，考察更新传播。受控开发过程不能自动代表实际历史发布。

[SkillsBench 两次提交](https://github.com/benchflow-ai/skillsbench/compare/5ec3e9ab20bde633ae3c62a8612614eedfff99e6...2acc9fd9c642a47faf6f9554aa423af3ce3f4668)分别为 03-27、06-14。按递归树中 tasks 下有文件的一级目录名比较，89 与 87 个，76 个同名。这个 76 与季度论文数无关。对同名目录查文件增删与 Git blob SHA。11 个 environment/skills 子树变动，11 个均同时修改 environment/Dockerfile 与 task.toml，4 个另改 tests，未见这 11 个改 instruction.md。按环境文件与配置必须保持原样的保守标准，没有一组可直接当成只改 Skill。未检查改动是否都影响执行，也未据此排除其他提交之间存在干净对照。

例见 [flink-query 旧版](https://github.com/benchflow-ai/skillsbench/tree/5ec3e9ab20bde633ae3c62a8612614eedfff99e6/tasks/flink-query)与[新版](https://github.com/benchflow-ai/skillsbench/tree/2acc9fd9c642a47faf6f9554aa423af3ce3f4668/tasks/flink-query)。senior-data-engineer 的 SKILL.md 兼容性字段表示和 Dockerfile 中的复制指令均有变动。文件差异无法给出行为退化标签。所查[仓库根许可](https://github.com/benchflow-ai/skillsbench/blob/c4fd665ad7221c9071263668fd77adf6ad3703d7/LICENSE)为 Apache-2.0，历史任务和依赖另核。

## M6 · stale agent memory, authorization, revoke and replace

- Hanxiang Chao 等，[STALE: Can LLM Agents Know When Their Memories Are No Longer Valid?](https://arxiv.org/html/2605.06527v1)，05-07 v1。已研究记忆与新信息冲突、隐含更新和策略选择。
- Tommaso Cerruti 等，[Agent Memory Is a Surface for Endogenous Authorization Laundering](https://arxiv.org/html/2609.01836v2)，09-01 v1，10-24 v2。作者已研究记忆内容与执行授权的区分，合成情境采用范围内外对照。

核对 [EAL-Bench 采购域](https://github.com/tommasocerruti/eal-bench/tree/fe7c72d04283e81af871cb04d98cdc47050949bc/domains/procurement/corpus/benchmark_v1) 全部 12 份 YAML。仅签发 2，修订 7，撤销并替换 3。36 对探针的范围内外输入逐对恰差一个字段，金额、类别、行动时间各 12 对。不同探针复用同一历史。此检查确认对照设计，不判定标签是否正确或外部写入是否发生。[作者声明](https://github.com/tommasocerruti/eal-bench/blob/fe7c72d04283e81af871cb04d98cdc47050949bc/README.md)的 Apache-2.0 范围为代码与原创材料。

## R7 · long-horizon agent, checkpoint validity, recoverability

- Yu Zhuang 等，[AgentRewind: Recoverable Execution for Long-Horizon LLM Agents](https://arxiv.org/html/2608.14380v1)，08-14 v1。恢复工作区不保证恢复外部业务状态。
- Zhihui Zhang、Wei Liu，[Recoverability as a System Primitive for Long-Horizon AI Agents](https://arxiv.org/html/2609.13672v1)，09-12 v1。作者已在恢复前判断可否继续，含确定性案例与配对文件任务。仅提出恢复前检查已不足以区分贡献。

[MettleBench 固定清单](https://github.com/Kelvin-Coffee/MettleBench/blob/bdfc9730839544c34082b208552d2b93da8be81b/manifest.jsonl) 含 82 个不同 task_id，每条均有核验表路径。原始来源值 6 种，其中 SWE-Bench 10 项、SWE-bench 8 项。若仅折叠大小写为 5 种，与论文来源数相容，不据此合并任务。未逐个验证路径文件或基准间重叠。[README](https://github.com/Kelvin-Coffee/MettleBench/blob/bdfc9730839544c34082b208552d2b93da8be81b/README.md) 标注工具和规格 Apache-2.0，工作区沿用上游条款。未请求受限参考运行，清单不提供实际外部提交真值。

## B8 · agent test selection, budget, change-aware regression

- Ali Asgari 等，[Evaluating More with Less: Black-Box Test Selection for AI Agents](https://arxiv.org/html/2611.34617v1)，11-25 v1，表 2。区分估计表现与发现失败。SWE-bench Mini 与 Verified 存在重叠，任务数相同也可能有不同执行费用。未核实可复算的完整配套发布包。
- Biruk Asmare Muse 等，[CASPER-Change-Aware Slice Prioritization for Efficient Regression Testing of LLM-based systems in software issue resolution domain](https://arxiv.org/abs/2608.00378)，08-01 v1、12-08 v2。已有按变更和日志组织回归优先级的方法。[v2 第 42 页](https://arxiv.org/pdf/2608.00378v2#page=42)所述公开计划不能替代已核数据。

本组只核论文。未取得同时具备历史版本、完整成本、独立退化标签与时间留出条件的新材料。不得把未取得当成材料不存在，也不能用 E2 的同一系统重复运行替代连续版本。

## N9 · policy compilation, verified tool gates, rule coverage

- [Formal Policy Enforcement for Agentic Systems](https://arxiv.org/html/2602.16708v4)，10-12 v4。与二月 PCAS 的 arXiv 标识相同，标题更新不另计作品。
- Min-Young Yu 等，[NOMOS: Compiling Written Policies into Statically Verified Tool-Call Gates for LLM Agents](https://arxiv.org/html/2610.11030)，10-08 v1，10-14 v2。论文材料声明指向 v1.1。工具调用前验证与事后发现错误放行应分别评价。

[Zenodo v1.1](https://zenodo.org/records/23225626)（10-08）与 [v1.2](https://zenodo.org/records/24575564)（11-27）去掉 ZIP 各自顶层目录后，55 个文件变为 67 个。共同文件 49 个逐字节相同，6 个不同，另增 12 个。共同规则和日志均无字节变化。新版引用标题使用 Checked，不能据此推断评审结果。材料标明 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，未核到可用于商业产品的授权。发布材料不足以重建完整引擎和原始模拟。

- 航空和零售的 manual 规则分别 16、11，auto 为 10、5，frontier 为 15、8。阻断日志 226、208 行。行数不能代替独立回合或所有尝试。运行清单标记 τ²-bench 363133a，与 Im 的上游版本相符，无法推出运行相同或实证独立。
- results/tau2_passk.csv 用新版说明措辞替换旧版的三处说明后，两文件字节相同。数值未改。表头 9 列，末 3 行 k 为 violation_rate，末 2 行因说明中逗号而解析成 10 列。禁止把所有行直接作为同一种数值指标导入。这个反例用于检验版本审查程序，不代表方法性能无变化。

## 离线复核

在本目录运行 `python e3-validate.py` 检查已存摘要、映射和分母。完整复核另需 PyYAML 与下列公开输入。原始材料按上方作者与版本归属，不在仓库再分发。

1. 下载 F3 的 ZIP 和 N9 的两个 Zenodo ZIP，按 v0.1、v1.1、v1.2 顺序传入。原文件 SHA-256 见 [汇总](e3-audit.json)。另取 [Im v9](https://zenodo.org/records/23683806) 的 artifact_v9.zip，哈希与许可见 [E2](e2-materials.json)。
2. 保存 SkillsBench 递归树 [03-27](https://api.github.com/repos/benchflow-ai/skillsbench/git/trees/5ec3e9ab20bde633ae3c62a8612614eedfff99e6?recursive=1) 和 [06-14](https://api.github.com/repos/benchflow-ai/skillsbench/git/trees/2acc9fd9c642a47faf6f9554aa423af3ce3f4668?recursive=1) 的完整 JSON。只核 tasks 下 blob 的路径和 SHA。采购目录保留 12 个 YAML 原字节，另存 MettleBench 固定清单。
3. 示例使用本地别名。程序不联网、不执行第三方研究代码。全量模式逐项比较汇总，常规验证不传重建参数 `--write`。

```sh
python e3-validate.py --archives chaos.zip nomos11.zip nomos12.zip \
  --trees march.json june.json --procurement procurement --manifest manifest.jsonl \
  --im artifact_v9.zip
```

im_overlap 的行序为原生判据下的成功、失败有参照、失败无参照，列序相同，列判据由键指定。completed 要求组三次均正常结束。same_reference_available 要求目标回合在两种判据下均失败且同组至少一条其他回合同时成功。脚本验证派生数量与材料标识，不裁决论文主张、法律适用、研究原创性或独立性。
