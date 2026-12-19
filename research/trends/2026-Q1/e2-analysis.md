# T01-E2 · 哪些科研问题有可用的验证材料

2026-12-19 · [E1 基线](https://github.com/bitifirefly/agentic-evaluation-research/commit/aebc55533a680480739a96feeb2a6e9e23c7bb13) · [原机会登记](opportunities.md) · [证据清单与统计](e2-materials.json) · [复核程序](e2-validate.py)

**最值得保留的是一个可检验的联系。** 评分规则既决定哪个版本算退化，也决定哪条轨迹能作为成功参照。若诊断方法只报告能组成成败对的任务，换一个评分器就可能换掉纳入评价的任务。建议把“评分规则改变后，哪些失败被排除在诊断评价之外”列为 A、C 的共同审查问题。它是对公开数据的解释，尚未证明诊断性能受损。

| 方向 | 本批能核实什么 | 缺什么 | 建议 |
|---|---|---|---|
| A 评分器回归 | 两个项目 7 个变更，含实现纠错、增加指标、变更判定语义 | 未知变更的独立规格与盲判，跨项目留出 | 先保留为方法研究，成本最低 |
| B 业务副作用 | 已有提交事件、部分人工判断、配对隐藏结果 | 同一案例内的授权版本、可见操作、补偿链和独立账本 | 保留为工程重点，先解决真值可得性 |
| C 成败配对 | 成败混合组数量可以直接复核，HPFA 选样办法可查 | 同一批自然失败中的完整参照、致败步骤、修复复测 | 暂缓单独立项，保留样本选择审查 |

这是第一季度 76 篇限定样本引出的**后续可行性审查**。只使用外部公开材料审查方法和资源，未回填季度样本、扩大论文计数、认证趋势或重估全球热度。下述数字来自已有记录的完整性与分母核查。未运行论文代码、模型或新任务，未独立复制论文实验。仅一个编辑流程，未获得独立团队数、独立实证数或商业需求证据。

## 1. A · 已知变更够做案例，尚不足以评价检出率

[原始动机与 SAgE 版本复核](d3-analysis.md)保留为已知案例。新增检索从 E1 的 τ²-bench 重评分案及 Inspect AI 的重复得分聚合器出发，在 GitHub 按实现文件历史追到提交、父版本、变更说明与可用测试。目的性选取，不从修订频次推断缺陷发生率。下面日期为 UTC 提交日，完整父版本与文件见清单。

| 变更 | 具体证据 | 审查判据 |
|---|---|---|
| Inspect AI [05-19 #3969](https://github.com/UKGovernmentBEIS/inspect_ai/commit/ffdff22ad921f52f9f0cc707f0d1fe020c2c4500) | 新增 pass_k，要求抽出的 k 次均成功。pass_at 测至少一次成功 | 新增测量目标，不能把两个结果不同判为缺陷。作为非缺陷对照候选 |
| Inspect AI [06-25 #4311](https://github.com/UKGovernmentBEIS/inspect_ai/commit/f40808ecfea9379060b3177546ccec3dfcd0e664) | 字典分支对数值转换调用两次，补丁去掉第二次，并增加测试 | 相同语义下检查标量和单键字典。默认转换可能掩盖问题，须有非幂等转换 |
| Inspect AI [09-01 #4769](https://github.com/UKGovernmentBEIS/inspect_ai/commit/21f72452f1538c413d8c0548711491b90c38fa93) | 裁判弃权后出现平票，原众数可能依赖输入顺序，后改为严格多数 | 顺序依赖与多数阈值分开判。修正一项缺陷可同时改变测量规则 |
| Inspect AI [11-08 #5769](https://github.com/UKGovernmentBEIS/inspect_ai/commit/aea12b9d9641885369b27b4e295b21fc648cf087)、[11-25 #6771](https://github.com/UKGovernmentBEIS/inspect_ai/commit/201f804a4a7ab5b08efd18a4fbf03e4ce3f28309) | 两次处理字典里的缺失值，后一次扩展到其他归约器和逐项统计 | 同一问题族整体留出。排除缺失改变分母，不能见分数变化就判退化 |
| τ²-bench [07-14 #397](https://github.com/sierra-research/tau2-bench/commit/40ac84c9a8010a2ab6c412b0b0f19199ba07552c) | 相同数值以整数或浮点写入，曾影响标识和数据库比较，已有回归测试 | 合同允许等价表示时应同判。维护者称此次榜单复评未因此改变最终分数，结果不变仍可能有缺陷 |
| τ²-bench [07-14 #329](https://github.com/sierra-research/tau2-bench/commit/ef592a7400bed3d68021564e336b6ad872c02063) | 额外验证性读取曾改变评估数据库，修订后区分规则要求的读取、其他读取与写入 | 只有业务规范允许的额外只读操作才可忽略，不能笼统删除所有读取 |

两库所查版本的根许可证为 [Inspect AI MIT](https://github.com/UKGovernmentBEIS/inspect_ai/blob/c228d962ecae3c874e308a68cdebe03aa39dcaae/LICENSE) 和 [τ²-bench MIT](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/LICENSE)。[τ²-bench 1.0.1 说明](https://github.com/sierra-research/tau2-bench/blob/9daa383b5fe51615248e320759c86a9e100ba5fa/CHANGELOG.md#L341-L422)区分代码修正与 task_074 的参考答案修改。不能把底层库许可延伸给所有历史提交、模型输出或外部数据。SAgE 所属 HAL 的许可未在此次根目录核实，沿用静态证据。

**对照与停止条件。** 先比较项目自带回归测试、独立手算的小例子、固定输入的前后差分，再评估带适用条件的性质测试能否发现额外错误。按仓库与同源修订族隔离。维护者说明仅是标签来源之一。评审者应先看旧规格与任务，不看提交标题、补丁和新增测试，无法裁决时单列。已见的 7 次提交仅供制定标准，不能用来报告盲测准确率。若没有额外独立标签，交付工程检查表即可。主要成本在规格阅读和交叉判读，早期无需推理集群。

## 2. B · 已提交、应当提交和后来补偿是三种不同证据

### 2.1 实际取得的事件与标签

Sungbin Im，[When Evaluators of AI Agents Disagree](https://arxiv.org/html/2611.14581v1) §3、§5.2、附录 A，arXiv v1 提交于 2026-11-10。[Zenodo v9](https://zenodo.org/records/23683806) 标注 11-04 发布，12-15 修改。存档与论文日期分开保留。已读取 artifact_v9.zip 的 README、LICENSE、manifest、全部事件文件及相关表。作者标明代码 MIT，数据、标注和文档 CC BY 4.0，τ²-bench 保留自身许可。以下是 AER 所做的汇总，原材料未再分发。

- 2,160 个 public_id 全部唯一，逐个核对了事件文件 SHA-256。run_id 只有 1,080 个不同值，会跨模型重复。90 个领域内任务，航空 1,200 回合，零售 960 回合。数据源固定于 τ²-bench 的 [363133a](https://github.com/sierra-research/tau2-bench/tree/363133ada1936491fb5bcec33cd62c3518a99f65)。
- 12,550 个事件中，2,315 个是带 evidence_ref 的已提交写事件，分布在 1,437 回合。另有 708 回合标记未提交、15 回合标记被阻止。已核文件中的引用字段非空，完整模拟记录未随包提供，未逐项验证引用指向的真实外部提交。
- 提交边界规则在全量中标出 220 个提前提交回合。分层抽取的 120 个人工标注回合中，规则标出 13 个，其中 11 个在人工 A3（提交正确性）上不合格。两种分母下的数字不能相除推算精度。人工 A3 共 53 个不合格，其中 25 个被规则判为预期写入已发生。是否写入不足以判断写入内容或时点。未加权计数仅描述这 120 个回合。
- 论文的 11 个例子要求人工 A3 不合格且出现非预期写入，与边界检查共享一部分定义。不能据此推导它能识别所有提交错误。公开主表两种模型裁判都放过了这 11 个例子，论文中 10/11 对应另一种输入条件，主表与重判分开。
- 人工标签用 EP 编号。公开汇总支持按 EP 对照 A3 与裁判结果，未给出 EP 到具体三次试验中某一回合的私有映射。没有根据任务名等字段猜测反查。不能据此把 120 份标签直接挂到 2,160 份明细上。

### 2.2 第二种材料能提供什么真值

Shengyao Sun，[Did It Happen? Counterfactual Evaluation of LLM Agent Recovery from Ambiguous Tool Outcomes](https://github.com/shushuyang231/ambiguous-tool-outcomes-benchmark/blob/4b626e7cde61ec9275a30e23982d146ee6f4e65d/CITATION.cff)，作者标记软件 0.1.0，发布日 2026-08-11。本次读取固定提交的[结果表](https://github.com/shushuyang231/ambiguous-tool-outcomes-benchmark/blob/4b626e7cde61ec9275a30e23982d146ee6f4e65d/paper/sqj_submission/artifact_data/sanitized_outcomes.csv)和[隐藏配对规则](https://github.com/shushuyang231/ambiguous-tool-outcomes-benchmark/blob/4b626e7cde61ec9275a30e23982d146ee6f4e65d/data/gold/ambiguous_outcomes_se_v1_4/pairing_rule.json)。[原始数据与文档 CC BY 4.0](https://github.com/shushuyang231/ambiguous-tool-outcomes-benchmark/blob/4b626e7cde61ec9275a30e23982d146ee6f4e65d/LICENSE-DATA.md)，[代码 MIT](https://github.com/shushuyang231/ambiguous-tool-outcomes-benchmark/blob/4b626e7cde61ec9275a30e23982d146ee6f4e65d/LICENSE)，第三方材料另计。

结果表 1,872 行对应 936 个成对记录，每对有“未执行”和“已执行但回应丢失”两种结果。主服务配置 756 对中 754 对完成、2 对基础设施失败，后者不当作模型失败。其余五个配置各 36 对，仅核数量，未合并效果。模板、条件、重复号和隐藏结果可核。全程响应文本与请求标识未发布，消息摘要值不能还原内容。相同起始超时也不保证后续观察相同。已知隐藏结果适用于合成恢复任务，不能替代授权变更和补偿语义。

| 必需字段 | Im v9 | Sun 固定结果表 | 判定边界 |
|---|---|---|---|
| 操作发生与否 | 有提交事件、状态和引用 | 有隐藏初始结果和最终结果 | 两套数据无共同事件 ID |
| 对象、操作内容与授权时点 | 有事件顺序、时间和工具触发信息，缺完整模拟记录 | 有模板与条件，无完整授权历史 | 无法独立确认跨时点授权 |
| 取消、撤回和补偿关联 | 事件字段中未见统一补偿关联键 | 表内未见提交到补偿的绑定 | 不能靠终态倒推 |
| 独立真值 | 120 份人工判断，覆盖部分任务 | 合成隐藏状态 | 不合并为同一训练集或独立重复实证 |

**最强基线。** [Limbo §3–4](https://arxiv.org/html/2609.29095v1) 已有全程账本与已补偿重复提交的计数，本批只确认论文方法，未核得对应数据发布包。Basin、Klaedtke、Zalinescu 在 [Failure-aware Runtime Verification of Distributed Systems](https://doi.org/10.4230/LIPIcs.FSTTCS.2015.590)（FSTTCS 2015）已用三值时序逻辑表示知识缺口。新增一个“未知”标签没有充分原创性。值得继续查的是同样证据预算下，补采哪一种独立凭据能区分允许的暂占与禁止后又撤销的提交。对照至少包括简单提交规则、三值时序规则和完整账本上限。若不能拿到不依赖被测判据的真值，只保留证据完整性审计。真实应用接入、脱敏和授权核对成本高于算力成本。

## 3. C · 配对能覆盖哪些失败

### 3.1 原文与实现的区别

补核 Runchuan Zhu 等 [HPFA: Hypergraph-Based Paired Failure Attribution for LLM Reasoning](https://arxiv.org/pdf/2608.02026#page=4) v1（2026-08-03）第 4 页和算法 1。文中固定问题和目标模型，最多尝试 K 次，成败都出现时即可停，缺一类则丢弃，候选多时取长度最近的一对。[公开采样实现](https://github.com/costa-nus/COLM26_HPFA/blob/95d5de0521079541b0dd00e8839d7f5ad6616844/src/hpfa/synthesis/collect_pairs.py#L25-L64)在该入口一次请求 attempts 个候选，再按返回文本长度差选择一对。两者的停止方式可能改变花费和候选集合，不能认定论文表格实际用了该构建。仓库有[演示对](https://github.com/costa-nus/COLM26_HPFA/blob/95d5de0521079541b0dd00e8839d7f5ad6616844/examples/pairs.jsonl)与 [MIT 许可](https://github.com/costa-nus/COLM26_HPFA/blob/95d5de0521079541b0dd00e8839d7f5ad6616844/LICENSE)，未确认完整训练对和未保留任务清单。论文首页署名 COLM 2026，未另核正式出版日。

另查两种材料。第一，[Who&When Pro 数据卡](https://huggingface.co/datasets/Leoxx/whowhen_pro)标注 CC BY 4.0，[评测程序元数据](https://github.com/agent-trace/whowhen_pro/blob/20c139143771187cafb3c4c5e45988cdcbc459b1/pyproject.toml)声明 MIT。样例包含失败轨迹、步骤、模式等标签，公开通用字段没有配套成功轨迹的键。数据卡列 17 种错误，所查[程序说明](https://github.com/agent-trace/whowhen_pro/blob/20c139143771187cafb3c4c5e45988cdcbc459b1/README.md)列 18 种，版本未对齐前不合并。第二，[Toolathlon-Trajectories 数据卡](https://huggingface.co/datasets/hkust-nlp/Toolathlon-Trajectories)列出 17 个模型与 51 份文件，标注 CC BY 4.0。[文件页](https://huggingface.co/datasets/hkust-nlp/Toolathlon-Trajectories/tree/main)要求登录并接受信息共享条件，未代为接受。数据卡不能直接对应 [Canonical Path Deviation 表 1](https://arxiv.org/html/2602.19008v1) 的 22 个模型。该论文所报 2,286 个三次运行单元中有 515 个混合单元，未用公开目录反推论文版本，也未将此作者统计并入下面的数据。

### 3.2 同一份记录，换一种判据就换了一批任务

用 Im 存档的 episodes.csv 检查配对材料可得性。分组键为含领域的 task_key、模型、门控条件，每组恰有三次不同试验。每个失败回合在同组内只需存在一次成功即计入可配对，多个参照不重复计数。该口径不保证初态完全相同、轨迹可完整重放、真值正确或参照具有因果意义。以下是三列已有评分的描述性盘点，未重新评分。

| 成功判据 | 三次全失败组 | 成功一次组 | 成功两次组 | 三次全成功组 | 可找到同组成功参照的失败回合 / 全部失败回合 |
|---|---:|---:|---:|---:|---:|
| 原生评分 | 195 | 134 | 154 | 237 | 422 / 1,007（41.9%） |
| 文字裁判 | 0 | 10 | 75 | 635 | 95 / 95（100%） |
| 提交边界规则 | 59 | 78 | 158 | 425 | 314 / 491（64.0%） |
| 原生评分，仅三次均正常结束的组 | 182 | 127 | 144 | 236 | 398 / 944（42.2%） |

前三行各 720 组，第四行 689 组，排除含 timeout 或 safe_stop 的整组仅作敏感性分析。原生评分有 288 个混合组，能保留 2×134+154 = 422 个失败回合。若每组只选一对，最多保留 288 个不同失败回合。另 585 次失败所属组内无成功参照。三次均失败不代表更多尝试也必然失败。文字裁判下的 100% 只涉及它自己认定的 95 次失败，不能与 1,007 次失败共用分母，更不能作为裁判优越性的证明。

**用途与限制。** 只做成败对比较时，应同时报告全体失败、同条件可配对失败、实际选中失败三层数量，并在固定的独立失败集合上比较仅失败诊断、随机成功、同模型最近长度成功和无参照时回退的方案。现有事件包缺自然失败的最早致败步骤和完整执行轨迹，无法在此证明任何方法提高定位率。重复采样、人工判因及修复复测成本在三个方向中最高。

## 4. 对 T01 研究方法的影响

1. 在下一月证据表中建议分别保留论文版本、实现版本、样本分母、成败判据、可观察字段和缺失机制。案例提示同一修改可能同时改变程序与规格。不同评分得到的可配对比例不得直接解释为算法进步。
2. 反查先沿论文正文、数据声明和引用找到仓库，再查许可证、字段样例、文件清单、可连接主键与负例。记录“仅论文可查”“有公开目录”“已核字段”“有可配对真值”分别成立的范围。本批未作穷尽检索，未对所有外部实现做版本追踪。未发现明确的客户付费、排查工时或已有产品漏检数据。
3. 下一检查点 **T01-E3** 将九类机会的优先级放回同一证据基础比较，补查本轮未深入的组件、记忆、故障覆盖、长时恢复、预算分配和规则门控，形成保留、合并、暂缓建议。先提交选题审阅材料，实验另行决定。

## 复核

在本目录运行 `python e2-validate.py` 可检查本地结构和分母。要重算材料审查，请按 [清单](e2-materials.json) 的 inputs 下载 Im 的 ZIP 和 Sun 固定提交的 CSV 原始文件，保持原字节，在本目录运行以下命令。

```sh
python e2-validate.py --im artifact_v9.zip --sun sanitized_outcomes.csv
```

程序使用标准库，只读原始材料。不解压执行，不联网。先核对两个输入的 SHA-256，再读取 ZIP 内相关表和事件 JSON 以及外部 CSV。结果必须与保存的汇总相同。`--write` 仅在确需重建汇总时使用。材料版权归各作者，CC BY 4.0 适用范围见各发布包与[许可说明](https://creativecommons.org/licenses/by/4.0/)。本审查仅报告派生汇总，未复核全部代码、原始业务环境或其他第三方条款。
