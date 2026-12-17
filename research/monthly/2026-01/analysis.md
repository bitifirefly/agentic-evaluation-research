# M01-C1 · 2026年1月证据与收录（限定覆盖）

核查日：2026-12-17。基线119条，新增6篇，目录为125条。保留年度V1.0统计快照。

## 时间口径
arXiv官方[可用性说明](https://info.arxiv.org/help/availability.html)明确标识符分配于首次公告月份，因此直接核验到的2601号文献可记录2026-01精度。不能将v1提交日当公开日。该日期为当前最早可核实的公开月份，不断言全球首次；跨平台更早证据允许补正。月度分类仍待结构测试论文的2025出版线索核验。AEMA workshop官网明确1月27日公开；正文内部存在日期冲突。ReliabilityBench正文题页标2025，未发现更早的可验证公开记录；此类内部日期不作为公开日期。WildAGTEval匿名OpenReview版本页日期无法访问，保留回溯任务。

## 新增论文
- [MAESTRO: Multi-Agent Evaluation Suite for Testing, Reliability, and Observability](https://arxiv.org/abs/2601.00481) — 预印本；KAUST、MPI-SWS、北航、LUMS。统一多智能体系统执行观测，基于12种实例比较架构、模型及工具配置下的重复运行、资源与故障。论文在所测实例中发现结构相似不保证执行稳定，部分失效仅在检查结果时可见。可借鉴跨框架轨迹接口与灰色故障定位；受架构样本、输入和裁判限制。
- [Beyond Perfect APIs: Evaluating LLM Agents Under Realistic API Complexity](https://aclanthology.org/2026.emnlp-main.1965/) — EMNLP 2026 主会；Amazon、KAIST、Pittsburgh、UIUC。WildAGTEval将工具文档约束及运行时复杂度组合用于多轮Agent评测。正式版报告7领域86函数、60种可独立启用的条件、约3.2万配置及300段多轮交互，11个模型的对照暴露累积复杂度下性能下降和错误宣称完成。正式版与1月预印本实验规模不同；3.2万是配置空间，不是已运行次数。
- [ReliabilityBench: Evaluating LLM Agent Reliability Under Production-Like Stress Conditions](https://arxiv.org/abs/2601.06112) — 预印本（独立研究）；Aayush Gupta（论文致谢说明独立开展）。以重复运行、语义扰动、工具故障构造可靠性测试维度，并以最终业务状态而非文本一致性为判据。作者报告1280次执行、两模型与两架构、四领域；每领域验证子集仅5项任务，重复次数k=2，合成环境，代码及数据的复现条件尚待核查。
- [When Agents Fail to Act: A Diagnostic Framework for Tool Invocation Reliability in Multi-Agent LLM Systems](https://ink.library.smu.edu.sg/sis_research/11347/) — ICAIBD 2026 会议论文；Singapore Management University（Zhaoxia Wang）；其他作者单位未核验。按工具初始化、参数、执行及结果解释划分12类故障，通过1980个确定性实例测试调用可靠性。适合作为工具层单元测试和错误分类参考，尚未核查任务多样性与复杂多智能体协作的外部有效性。
- [SafePro: Evaluating the Safety of Professional-Level AI Agents](https://arxiv.org/abs/2601.06663) — 预印本；UCSC、UCSB、Cisco Research。面向专业任务环境的安全评测，275项任务覆盖9行业51职业；以OpenHands CodeAct代理实际执行并由LLM裁判判定不安全行为，比较安全提示及守护方案。覆盖主要为美国职业和单用户指令工作流，并非全面多智能体安全或真实损害发生率。
- [AEMA: Verifiable Evaluation Framework for Trustworthy and Controlled Agentic LLM Systems](https://trustagenticai.github.io/AAAI2026/paper.html) — AAAI 2026 Trustworthy Agentic AI Workshop；Accenture（工作完成单位）；作者另列UCSD、UCI。将多智能体业务工作流评估拆成计划、分步骤裁判和可审计汇总，并与单裁判及人工参考对比。固定发票流程重复实验显示一致性潜力；任务范围窄、连续评分仍有波动，不能据此声称普遍有效。

## 工程研究建议（假设，未作实验）
1. 统一Agent轨迹和模型/工具适配层，借鉴MAESTRO；对同一用例多次执行后用轨迹结构和业务结果联合识别不稳定性。
2. 以WildAGTEval、ReliabilityBench构建工具复杂度/语义等价/故障扰动分层测试，优先选择可确定核验业务最终状态的任务。对比只看单次成功率的基线。
3. 将SafePro用于专业工作流安全评测设计参考；针对特定业务边界建立人工抽检，避免把裁判标签当客观损害。
4. 使用When Agents Fail to Act的工具错误分类和AEMA的分阶段评估作为诊断/审计参考，另行验证泛化性。

## 阶段限制
10篇纳入均为L2：已核验原始来源，部分仅重点章节核查，不标L1或独立复现。所有检索未完成全库分页；本样本数不能作为完整月度规模。下一步优先核心论文方法、实验数据和局限核查（晋升L1须符合协议），并检查AAAI workshop正式目录与其他遗漏来源（现发现 Beyond Success Rate、Certifying LLM Agent Risks 待确认范围、首次公开日及去重）；再发布限定覆盖月报。METR基准更新单列。
 
## 校验
提交前：现有6项单元测试通过、validate.py通过（125 papers, 55 groups, 0 candidates）；本批一次性跨文件校验通过（13条、10个唯一L2目录引用、主题与arXiv ID一致）。未将一次性校验加入CI。

## M01-C2 · 专题补检、证据深化

本批 6 篇新增，目录 125→131；1月已核验纳入 16 篇。不是完整月度总数。AAAI专题研讨会官方列表仅检查部分区段与9个着重标题；不是全量检索。

- [Beyond Success Rate: Benchmarking Robustness in Tool-Using Language Agents](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/17.pdf) — Gdańsk University of Technology；L2。在ToolBench、WebArena注入工具和环境故障，提出恢复率、不可恢复故障率等指标，并以三种较早模型开展对照。作者报告GPT-4 Turbo在故障率0.3条件下恢复率59.4%；训练干预报告改善，但未独立验证数据、实现、统计不确定性和现行模型的泛化性。
- [Certifying LLM Agent Risks in Diverse Scenarios](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/19.pdf) — University of Illinois Urbana-Champaign；L2。比较集中不等式、共形与在线共形三类生成风险上界，在编码及模拟浏览任务中评价。实验为20次重采样；在线方案报告93.8%覆盖，不能视作所有场景均满足95%目标。统计保证依赖风险定义、采样及适用假设，不等于整个Agent绝对安全。
- [Real-Time Trust Verification for Safe Agentic Actions using TrustBench](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/22.pdf) — Arizona State University、UCLA；L2。提出执行前校验与领域规则插件，结合置信度校准和模型裁判判断是否允许动作。实证主要使用MedQA、FinQA、TruthfulQA问答代理任务，不能将作者报告的风险改善直接理解为生产Agent动作安全的真实提升。1月Workshop已经公开，3月arXiv另计版本。
- [Internal Representations as Indicators of Hallucinations in Agent Tool Selection](https://arxiv.org/abs/2601.05214) — Amazon；L2。利用生成时最后层表示训练轻量二分类器，检测工具名、参数或调用缺失等错误，覆盖三个开放权重模型，每模型2411个抽取的调用实例。作者报告72.7%至86.4%准确率；参考调用匹配未必覆盖等价工具行为，且需模型内部状态，不适用于纯黑盒模型API。
- [Gaming the Judge: How Unfaithful Chain-of-Thought Can Undermine Agent Evaluation](https://aclanthology.org/2026.findings-emnlp.1636/) — University of Michigan、LG AI Research、UIUC；L2。通过固定网页执行的动作和观察、仅改变推理记录的对照，研究裁判错误将失败判为成功的风险；800条轨迹。1月版与10月正式版结果报告不同，均说明仅靠评判模型或额外推理不足以解决有效性问题。应以可观察业务状态及行为证据校验，不外推其他任务域。
- [Replayable Financial Agents: A Determinism-Faithfulness Assurance Harness for Tool-Using LLM Agents](https://arxiv.org/abs/2601.15322) — IBM Financial Services Market（v4作者单位）；L1。将最终决策、工具集合、调用顺序及证据支持拆分为回放目标。10月v4复核2957条原有记录、12种配置、两个合成任务；某配置84%案例决策全一致但工具序列仅26%。解析器默认标签、工具日志缺失、局部8次与云端3次重复不等、回顾性分析限制结论；v4主动排除初版不一致的Portfolio记录及未经验证的样本量推断等，不引用旧版为已验证结果。公开离线资料未执行。

### 核心证据细化：对产品测试的启发

- **回放不等于稳定性，不等于业务正确。** DFAH v4明确区分最终结果、工具集合、调用顺序、参数和结果。案例级全一致率随重复次数改变，比较时须统一重复数；记录缺失与真正空路径必须区分。同一标签不意味着执行路径相同。该论文在1月公开、10月大幅修订，v4为本次L1核查对象；1月报告仅使用初版研究问题，较晚的实证、更正及删减另行标注。v4附录D明确剔除不一致的Portfolio样本等早期内容，故不采用早期版本的未经验证样本量启发式或相关性结论。未运行论文代码或实验证据包。
- **测试判据也需要被测试。** Gaming the Judge保持外部执行观测不变，检查裁判受推理描述影响的程度。拟设计状态断言优先、轨迹证据审查次之的分层Oracle，并用同一批任务比较裁判稳定性与人工参考；不是宣称新方法已经验证。
- **动作前检测与动作后恢复是两个层次。** 工具幻觉检测关注模型输出，故障注入关注环境与恢复，运行时规则关注业务约束。对一个业务流程分别记录错误选工具、错误参数、环境故障、最终状态和恢复结果，避免合并成一个模糊成功率。开放权重模型内部表示探针与API黑盒测试应分开比较。
- **风险上界不等于系统安全。** 共形认证依赖任务和风险定义，在线分布漂移下的观测覆盖也可能低于目标。对TrustBench仅采用其执行前验证的研究思路，问答代理证据不支持真实业务动作安全结论。

### 分离日期和待办

- 两篇更早公开的研究：Stochasticity in Agentic Evaluations（2025-12）、Evaluating Control Protocols for Untrusted AI Agents（2025-11），仅记1月Workshop发表事件。未新增到本批目录。
- TrustBench是1月Workshop先公开，3月arXiv；不得仅按arXiv月份归属。
- 结构化测试论文出现在2025 IEEE BigData官方Industrial & Government录取清单，编号N264；其arXiv作者备注称主会。正式公开全文日期与轨道仍有待核实，暂不纳入1月。
- Workshop列表更多候选（Agent-SafetyBench、ShieldBench、IntentGuard、Reflection-Driven Control等）和会议/机构系统检索尚待覆盖；其中可能有更早预印本或只做模型级评测，不能直接纳入。剩余优先候选为补检队列，不声称全量。下一检查点 M01-C3：按正式目录补充分支、核验剩余高优先研究，准备限定覆盖月报；不改变原年度快照。

### 本批验证
提交前6项单元测试、validate.py通过（131 papers,55 groups,0 candidates）；一次性跨文件校验通过（21记录、16唯一纳入、日期/ID/主题匹配、L1证据来源存在）。未加入CI。


## M01-C3 · 样本冻结（限定覆盖）

本轮新增3篇L2，目录131→134；1月纳入19篇（L1 1、L2 18），共30条筛选记录。如下新增论文均为AAAI专题Workshop，非主会论文：

- [Trajectory Guard - A Lightweight, Sequence-Aware Model for Real-Time Anomaly Detection in Agentic AI](https://arxiv.org/abs/2601.00516) — Laksh Advani（独立研究）；学习任务与轨迹的语义匹配及步骤序列结构，用异常检测判别多步执行偏差。作者在合成数据报告F1 0.88–0.94，在RAS-Eval与Who&When外部标注数据上报告召回率0.86–0.92；合成异常可能产生循环偏差，长轨迹性能下降，检出异常不等同于定位根因。
- [IntentGuard: Safeguard LLM Agents via Intent Alignment](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/47.pdf) — RMIT University、University of Melbourne、YepAI；在计划与工具调用两个层次核验执行是否偏离用户任务意图，以提示注入防护测试比较基线。作者报告防护改善；判断依赖底层模型推理，不能替代权限、业务状态断言或真实生产安全验证。
- [AgentTrace: A Structured Logging Framework for Agent System Observability](https://trustagenticai.github.io/AAAI2026/AAAI-Workshop/73.pdf) — University of California, Berkeley（具体实验室未核实）；面向Agent运行时的结构化日志，区分操作、认知和上下文事件，借助装饰器及OpenTelemetry关联轨迹。属于可观测性和测试基础设施设计，Workshop正文主要展示架构与实现方式，未见系统化量化对照；不据此声称低开销或诊断准确率已经验证。2月arXiv是后续公开版本。

Blue Teaming仅评估单次调用，列L3；ShieldBench为模型级安全权重编辑研究，排除。Agent-SafetyBench (2024-12)、Reflection-Driven Control (2025-12)、Are We Done Yet? (2025-11)、When Refusals Fail (2025-12) 均不作为1月新增。AgentTrace最早可确认1月Workshop、2月arXiv。另有MCP可靠性理论、其他Workshop候选及会议检索线索尚未核对完毕；不推断其月份或计为新增。AgentSuite的OpenReview首公开时间仍待核，ICML正式论文不等同于首次公开。

研究启发：将系统执行观测与异常检测分离，利用结构化事件建立独立状态Oracle；检测器应同时校验任务意图和执行次序，但不能取代授权规则或真实业务状态检查。应区分设计性贡献与实证证据强度。尚无独立复现。

冻结仅针对本轮月报：仍缺arXiv完整分页、OpenReview历史公开日期、正式会议库完整检索与55个跟踪团队逐站覆盖。报告应列出覆盖缺口，不能称1月真实发表总量或进行趋势增长判断。允许后续以版本化补录修订；不无限延长第一版。下一步M01-D：九节正式限定覆盖综述及网站更新。


## M01-D · 限定覆盖月报 V1.0（2026-12-17）

发布原文 [2026-01-monthly.md](../../reports/2026-01-monthly.md)，网站 `docs/reviews/2026-01-monthly.html`，同步首页与综述归档。19篇样本不变；统计按首次公开时间，多标签允许重叠。独立 [科研机会登记](opportunities.md) 三项假设；未经实验，不是已验证技术或商业结论。保留年度V1.0及先前报告永久链接。下一步 M02-A。未完成的1月检索允许按版本修订，不影响2月启动，不做1月总量或环比推断。
