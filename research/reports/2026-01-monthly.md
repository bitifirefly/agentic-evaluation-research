# 从单次任务成功到可信执行：2026年1月智能体系统质量工程研究综述

From Task Success to Trustworthy Execution: January 2026 Agentic Systems Quality Engineering Review

AER REVIEW 003 · 2026-12-17 · 月度限定覆盖版 V1.0 · UTC 2026-01-01—01-31 · 冻结样本提交 `06157707947ce6874347625964c1d965238ffff1`

基于19篇在2026年1月首次可核实公开的研究，梳理智能体执行可靠性、轨迹诊断、测试预言和运行时验证。样本提示，任务成功不能替代独立的业务状态与过程证据；重复执行、可观测性和测试环境效度是质量保障的关键问题。本报告为回溯性限定覆盖版，不代表全领域发表总量或时间趋势。

## 1. 执行摘要

本期聚焦 Testing of Agents，即模型、Harness、工具、环境及协作机制组成的系统自身质量，而非以智能体测试传统软件。以目前最早可核实的首次公开月份划分样本，1月共有19篇入选本轮限定样本，另有2篇外围参考、1篇时间冲突待核、8项排除。出版与后续修订分开。

三项编辑判断：第一，重复执行的最终状态与执行路径均需测量；第二，评测环境和裁判自身可能制造误差，须独立校验；第三，工具调用监测、故障注入与运行时规则应相互补充。上述是跨论文方法归纳，不是统一实验的结果。


## 2. 研究全景

本期采用多标签统计；每篇可计入多个主题，因此各比例之和超过100%。下表仅表示当前纳入样本结构，可靠性工程与故障诊断较多，不能据此判断研究总体热度。

截至2026-12-17正式来源核验状态：8篇AAAI专题Workshop，6篇具有正式会议/论文集记录（含Findings及ICAIBD），5篇未独立确认正式发表的预印本。证据等级L1 1篇（DFAH十月v4），L2 18篇（原始来源核查，部分重点章节），未独立复现。机构声誉、引用次数不是本月筛选必要条件；机构归属按核查记录而非猜测具体实验室。

| 主题 | 篇数 | 样本占比 |
|---|---:|---:|
| 可靠性工程 | 15 | 78.9% |
| 故障诊断 | 11 | 57.9% |
| 评测科学 | 8 | 42.1% |
| 测试预言 | 8 | 42.1% |
| 运行时验证 | 6 | 31.6% |
| 可测试性与覆盖 | 4 | 21.1% |
| 安全与信息安全 | 4 | 21.1% |
| 故障注入与模糊测试 | 2 | 10.5% |
| 回归与持续质量保障 | 2 | 10.5% |
| 自动化测试生成 | 1 | 5.3% |


## 3. 重点论文

执行可靠性与可测试性：MAESTRO比较12种多智能体实例，提出统一的执行观测及评测接口；ReliabilityBench将重复运行、语义扰动和工具故障纳入测试，并以最终业务状态作为判据。其1280次执行来自有限的两模型、两架构，验证子集及重复次数较小，不能等同1280个独立任务。[5][7]

评测效度：Lost in Simulation比较真实参与者和模拟用户，提示用户模拟的代表性问题；Gaming the Judge通过保持网页动作与观察不变、改变推理描述的设计检验裁判是否受到误导。前者主要是零售任务，后者1月版与10月正式版结果不同；共同启发是独立业务状态和外部行为证据，而非把模型评语作为事实。[2][15]

真实工具复杂性：Beyond Perfect APIs提出WildAGTEval，用多轮环境及工具约束考察复杂性与执行。10月正式版报告7领域86函数、60种独立条件、约3.2万配置空间、300段多轮交互与11种模型，以上属于后续正式版而非1月规模，配置数不等于实测运行数。[6]

回放证据：DFAH将决策、工具集合、调用序列及证据支持拆分。经本轮重点核查的10月v4回顾2957条原有记录、12种配置、两个合成任务；某配置决策全一致率84%而工具序列仅26%。解析器默认标签、日志缺失和重复次数不等会影响解释；v4剔除初版不一致的Portfolio记录与未经证实推断。仅将研究问题归入1月，不将v4结果写成1月已有发现。[16]

协作与不确定性：CooperBench的编码协作任务考察协调质量而非仅代码正确性；Agentic Confidence Calibration与Agentic Uncertainty Quantification分别研究轨迹置信度校准及不确定性控制。需区分风险识别是否准确和干预是否改善结果，两者不是同一指标。[3][1][4]


## 4. 方法进展

测试输入：从静态题目到业务约束、工具状态和故障组合。Beyond Success Rate在ToolBench、WebArena引入故障并评价恢复；ReliabilityBench把可确定核验的业务状态和重复运行结合。建议在同一业务场景中分别操纵输入表述、外部工具行为、上下文和模型配置，报告可确认缺陷及恢复成功率，不只报平均成功率。[11][7]

测试判据：将最终状态、过程约束、权限和语义目标分层。AEMA提出分步骤裁判与审计聚合，但固定发票流程的证据不能推广到全部业务；Certifying LLM Agent Risks研究统计风险认证，覆盖保证依赖风险和分布假设，不能被理解为整个系统绝对安全。[10][12]

故障诊断：When Agents Fail to Act将调用错误细分为初始化、参数、执行和结果解释等12类，作者使用1980个确定性实例；内部表示检测研究利用开放权重模型内部状态识别错误工具调用，而Trajectory Guard在语义匹配与序列结构两个维度识别异常，合成异常可能带来循环偏差，长轨迹性能下降。三者分别指向组件单测、白盒检测、轨迹检测；检出不等于根因证明。[8][14][17]

监控与运行时保障：AgentTrace提出操作、认知、上下文三种事件的日志模式，使用装饰器和OpenTelemetry关联；主要是工程设计，缺乏系统量化对照。IntentGuard核验计划与工具调用是否偏离任务意图；TrustBench提出执行前校验和规则插件，但其实证主要来自问答代理。两者均不能替代授权、独立状态检查与副作用控制。[19][18][13]

安全评测：SafePro在职业任务中检验代理不安全行为，作者范围为275项任务、9个行业、51种职业；实验中的裁判判定并非实际损害概率。对产品可设计已授权的业务安全回归、误拦截与正常任务完成率联合度量。[9]


## 5. 基准与资源

可优先核验的实验资源包括：[MAESTRO](https://arxiv.org/abs/2601.00481)（跨架构观测）、[CooperBench 项目](https://cooperbench.com/)（编码协作）、[WildAGTEval](https://arxiv.org/abs/2601.00268)（工具复杂性）、[SafePro 项目](https://safeprobench.github.io/safepro/)（职业任务安全）和[Trajectory Guard](https://arxiv.org/abs/2601.00516)（使用合成和外部标注轨迹）。这些是论文或项目入口，不保证所需数据、许可、代码或运行依赖已完整核实。

另有[METR Time Horizon 1.1](https://metr.org/blog/2026-01-29-time-horizon-1-1/)基准修订事件。它属于1月更新而非新增论文，单列，不进入19篇样本。使用上述资源前应核对版本、授权、环境可恢复性、业务状态标注与基准污染风险。未执行论文代码。


## 6. 新兴主题

本样本的三个值得持续跟踪的主题：（1）执行轨迹的一致性与可回放性，而不是只看最终文字；（2）评测效度和裁判的抗误判能力，尤其是模拟用户与推理记录；（3）将可观测性、故障注入、异常检测、执行前约束组合为质量保障闭环。此处的“新兴”指本样本中显现的研究组合，不表示这些主题在1月首次提出。

二级跟踪标签建议为：重复运行与回放、评测环境效度、轨迹级Oracle、工具故障恢复、运行时意图与权限。暂不调整既有十主题分类，不用少量样本重建研究体系。


## 7. 趋势变化

1月为本轮月度跟踪起点，无可比12月基线；环比及三月滚动占比均为NA。当前样本未完成统一来源检索，不能据其论文数推断同比、增长率或学术关注强度。Workshop贡献在19篇中占8篇，显著受本批次定向补检影响。

回溯性分析使用2026-12-17所能核实的版本，较晚正式发表和重大修订仅作为后续事件；未来按首次公开口径去重，例如TrustBench和AgentTrace为1月Workshop已有记录，3月和2月arXiv不再计作新论文。迟到索引和新发现以版本化更正处理。


## 8. 研究空白与科研机会

机会A：业务状态驱动的多层Oracle。假设：联合确定性状态、可审计轨迹与独立语义判据，比单一结果评分更能发现过程性缺陷。以同一组冻结轨迹及人工标注构造对照，测量误报、漏报、跨业务泛化与标注分歧。证据为Lost in Simulation、Gaming the Judge、AEMA；尚未证明方法优于后续同类工作。

机会B：重复运行与故障注入的回归测试。假设：在统一运行次数、预算和可恢复环境下，按业务风险组合故障比只重复正常用例更早发现真实缺陷。随机、模板、风险驱动方案比较，记录确认缺陷数、恢复率和每个确认缺陷成本。证据为ReliabilityBench、Beyond Success Rate及DFAH。不能假定合成故障完全代表生产故障。

机会C：低成本轨迹检测与因果诊断。假设：结构化事件和轻量异常检测可缩小候选失败步骤，再通过受控回放确认根因。以分层留出任务和跨框架迁移检查检测召回、错误归因、延迟及复现稳定性。证据为MAESTRO、AgentTrace、Trajectory Guard与工具调用分类工作。异常检测结果本身不是因果证据。

以上都是研究假设，非已证实的全领域空白。商业需求仅有论文任务及研究动机的间接证据，缺少真实客户购买意愿、部署成本及竞品验证；不据此给出市场规模或立项收益。另有独立机会登记保存可检验假设与限制。


## 9. 完整纳入书目与证据附录

以下列出19篇核心样本，日期为现有最早可核实公开时间；正式记录状态截至12月17日，不能用后续发表状态倒推当时已同行评审。月份精度来自arXiv首次公告标识规则；Workshop日期来自官方清单。

1. [Agentic Confidence Calibration](https://arxiv.org/abs/2601.15778) — Salesforce AI Research；首公开 2026-01；ICML 2026（正式论文集核验）；L2；[发表记录](https://proceedings.mlr.press/v306/zhang26gy.html)。轨迹特征校准与跨域验证，八个基准；仍需复核数据划分和跨框架迁移限制。

2. [Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations](https://arxiv.org/abs/2601.17087) — UC Irvine、Cohere（存量目录）；首公开 2026-01；ACL 2026 Long Papers（正式论文集核验）；L2；[发表记录](https://aclanthology.org/2026.acl-long.2192/)。四国真实参与者与模拟用户对照，测试环境代表性；单一零售任务域限制外推。

3. [CooperBench: Why Coding Agents Cannot be Your Teammates Yet](https://arxiv.org/abs/2601.13295) — Stanford University、SAP Labs US（官方项目页）；首公开 2026-01；预印本；存量目录另列ICLR MALGAI Workshop，未复核workshop；L2。600余协作编码任务，对比协作与单Agent；测试协调质量而非仅代码质量，限制为编码协作。

4. [Agentic Uncertainty Quantification](https://arxiv.org/abs/2601.15703) — Salesforce AI Research；首公开 2026-01；EMNLP Findings 2026（正式论文集核验）；L2；[发表记录](https://aclanthology.org/2026.findings-emnlp.1416/)。将不确定性作为记忆和选择性反思的控制信号；需检查校准与任务收益是否一致，不与同团队ACC合并。

5. [MAESTRO: Multi-Agent Evaluation Suite for Testing, Reliability, and Observability](https://arxiv.org/abs/2601.00481) — KAUST、MPI-SWS、北航、LUMS；首公开 2026-01；预印本；L2。统一多智能体系统执行观测，基于12种实例比较架构、模型及工具配置下的重复运行、资源与故障。论文在所测实例中发现结构相似不保证执行稳定，部分失效仅在检查结果时可见。可借鉴跨框架轨迹接口与灰色故障定位；受架构样本、输入和裁判限制。

6. [Beyond Perfect APIs: Evaluating LLM Agents Under Realistic API Complexity](https://arxiv.org/abs/2601.00268) — Amazon、KAIST、Pittsburgh、UIUC；首公开 2026-01；EMNLP 2026 主会；L2；[发表记录](https://aclanthology.org/2026.emnlp-main.1965/)。WildAGTEval将工具文档约束及运行时复杂度组合用于多轮Agent评测。正式版报告7领域86函数、60种可独立启用的条件、约3.2万配置及300段多轮交互，11个模型的对照暴露累积复杂度下性能下降和错误宣称完成。正式版与1月预印本实验规模不同；3.2万是配置空间，不是已运行次数。

7. [ReliabilityBench: Evaluating LLM Agent Reliability Under Production-Like Stress Conditions](https://arxiv.org/abs/2601.06112) — Aayush Gupta（论文致谢说明独立开展）；首公开 2026-01；预印本（独立研究）；L2。以重复运行、语义扰动、工具故障构造可靠性测试维度，并以最终业务状态而非文本一致性为判据。作者报告1280次执行、两模型与两架构、四领域；每领域验证子集仅5项任务，重复次数k=2，合成环境，代码及数据的复现条件尚待核查。

8. [When Agents Fail to Act: A Diagnostic Framework for Tool Invocation Reliability in Multi-Agent LLM Systems](https://arxiv.org/abs/2601.16280) — Singapore Management University（Zhaoxia Wang）；其他作者单位未核验；首公开 2026-01；ICAIBD 2026 会议论文；L2；[发表记录](https://ink.library.smu.edu.sg/sis_research/11347/)。按工具初始化、参数、执行及结果解释划分12类故障，通过1980个确定性实例测试调用可靠性。适合作为工具层单元测试和错误分类参考，尚未核查任务多样性与复杂多智能体协作的外部有效性。

9. [SafePro: Evaluating the Safety of Professional-Level AI Agents](https://arxiv.org/abs/2601.06663) — UCSC、UCSB、Cisco Research；首公开 2026-01；预印本；L2。面向专业任务环境的安全评测，275项任务覆盖9行业51职业；以OpenHands CodeAct代理实际执行并由LLM裁判判定不安全行为，比较安全提示及守护方案。覆盖主要为美国职业和单用户指令工作流，并非全面多智能体安全或真实损害发生率。

10. [AEMA: Verifiable Evaluation Framework for Trustworthy and Controlled Agentic LLM Systems](https://arxiv.org/abs/2601.11903) — Accenture（工作完成单位）；作者另列UCSD、UCI；首公开 2026-01；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。将多智能体业务工作流评估拆成计划、分步骤裁判和可审计汇总，并与单裁判及人工参考对比。固定发票流程重复实验显示一致性潜力；任务范围窄、连续评分仍有波动，不能据此声称普遍有效。

11. [Beyond Success Rate: Benchmarking Robustness in Tool-Using Language Agents](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/17.pdf) — Gdańsk University of Technology；首公开 2026-01-27；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。在ToolBench、WebArena注入工具和环境故障，提出恢复率、不可恢复故障率等指标，并以三种较早模型开展对照。作者报告GPT-4 Turbo在故障率0.3条件下恢复率59.4%；训练干预报告改善，但未独立验证数据、实现、统计不确定性和现行模型的泛化性。

12. [Certifying LLM Agent Risks in Diverse Scenarios](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/19.pdf) — University of Illinois Urbana-Champaign；首公开 2026-01-27；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。比较集中不等式、共形与在线共形三类生成风险上界，在编码及模拟浏览任务中评价。实验为20次重采样；在线方案报告93.8%覆盖，不能视作所有场景均满足95%目标。统计保证依赖风险定义、采样及适用假设，不等于整个Agent绝对安全。

13. [Real-Time Trust Verification for Safe Agentic Actions using TrustBench](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/22.pdf) — Arizona State University、UCLA；首公开 2026-01-27；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[arXiv](https://arxiv.org/abs/2603.09157)；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。提出执行前校验与领域规则插件，结合置信度校准和模型裁判判断是否允许动作。实证主要使用MedQA、FinQA、TruthfulQA问答代理任务，不能将作者报告的风险改善直接理解为生产Agent动作安全的真实提升。1月Workshop已经公开，3月arXiv另计版本。

14. [Internal Representations as Indicators of Hallucinations in Agent Tool Selection](https://arxiv.org/abs/2601.05214) — Amazon；首公开 2026-01；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。利用生成时最后层表示训练轻量二分类器，检测工具名、参数或调用缺失等错误，覆盖三个开放权重模型，每模型2411个抽取的调用实例。作者报告72.7%至86.4%准确率；参考调用匹配未必覆盖等价工具行为，且需模型内部状态，不适用于纯黑盒模型API。

15. [Gaming the Judge: How Unfaithful Chain-of-Thought Can Undermine Agent Evaluation](https://aclanthology.org/2026.findings-emnlp.1636/) — University of Michigan、LG AI Research、UIUC；首公开 2026-01；EMNLP 2026 Findings；L2；[arXiv](https://arxiv.org/abs/2601.14691)。通过固定网页执行的动作和观察、仅改变推理记录的对照，研究裁判错误将失败判为成功的风险；800条轨迹。1月版与10月正式版结果报告不同，均说明仅靠评判模型或额外推理不足以解决有效性问题。应以可观察业务状态及行为证据校验，不外推其他任务域。

16. [Replayable Financial Agents: A Determinism-Faithfulness Assurance Harness for Tool-Using LLM Agents](https://arxiv.org/abs/2601.15322) — IBM Financial Services Market（v4作者单位）；首公开 2026-01；预印本；作者备注原版获ICLR 2026金融AI Workshop接收，正式目录未独立核实；L1；[10月v4核查](https://arxiv.org/html/2601.15322v4)（另见[1月初版](https://arxiv.org/abs/2601.15322v1)）。将最终决策、工具集合、调用顺序及证据支持拆分为回放目标。10月v4复核2957条原有记录、12种配置、两个合成任务；某配置84%案例决策全一致但工具序列仅26%。解析器默认标签、工具日志缺失、局部8次与云端3次重复不等、回顾性分析限制结论；v4主动排除初版不一致的Portfolio记录及未经验证的样本量推断等，不引用旧版为已验证结果。公开离线资料未执行。

17. [Trajectory Guard - A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI](https://arxiv.org/abs/2601.00516) — Laksh Advani（独立研究）；首公开 2026-01；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。学习任务与轨迹的语义匹配及步骤序列结构，用异常检测判别多步执行偏差。作者在合成数据报告F1 0.88–0.94，在RAS-Eval与Who&When外部标注数据上报告召回率0.86–0.92；合成异常可能产生循环偏差，长轨迹性能下降，检出异常不等同于定位根因。

18. [IntentGuard: Safeguard LLM Agents via Intent Alignment](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/47.pdf) — RMIT University、University of Melbourne、YepAI；首公开 2026-01-27；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。在计划与工具调用两个层次核验执行是否偏离用户任务意图，以提示注入防护测试比较基线。作者报告防护改善；判断依赖底层模型推理，不能替代权限、业务状态断言或真实生产安全验证。

19. [AgentTrace: A Structured Logging Framework for Agent System Observability](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/73.pdf) — University of California, Berkeley（具体实验室未核实）；首公开 2026-01-27；AAAI 2026 Trustworthy Agentic AI Workshop；L2；[arXiv](https://arxiv.org/abs/2602.10133)；[发表记录](https://trustagenticai.github.io/AAAI2026/paper.html)。面向Agent运行时的结构化日志，区分操作、认知和上下文事件，借助装饰器及OpenTelemetry关联轨迹。属于可观测性和测试基础设施设计，Workshop正文主要展示架构与实现方式，未见系统化量化对照；不据此声称低开销或诊断准确率已经验证。2月arXiv是后续公开版本。

### 检索覆盖、排除与版本

检索覆盖：初始119篇种子目录，15篇本月新增目录记录、4篇存量归月；共30条筛选。arXiv、AAAI Workshop、ACL Anthology、PMLR及机构资料已定向核查；未实现arXiv完整分页、OpenReview历史公开时间核验、软件工程与机器学习会议库逐库全面筛查或55个团队逐站完整扫描。NeurIPS等部分来源不可访问；未查不填零。仍有未筛完的候选线索（例如MCP可靠性理论与AgentSuite的首公开日期）。1篇结构化测试研究的2025出版日期冲突仍待核。6项既往研究的1月Workshop发表事件、1项METR更新、1篇模型级研究排除；2篇外围参考不纳入。未独立复现任何论文；L1仅针对DFAH十月v4，非逐篇全文评审。

[筛选记录](https://github.com/bitifirefly/agentic-evaluation-research/blob/06157707947ce6874347625964c1d965238ffff1/research/monthly/2026-01/screening.json) · [检索日志](https://github.com/bitifirefly/agentic-evaluation-research/blob/06157707947ce6874347625964c1d965238ffff1/research/monthly/2026-01/search-log.md) · [核查分析](https://github.com/bitifirefly/agentic-evaluation-research/blob/06157707947ce6874347625964c1d965238ffff1/research/monthly/2026-01/analysis.md) · [月度协议](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/MONTHLY-PROTOCOL.md) · [arXiv公告规则](https://info.arxiv.org/help/availability.html)
