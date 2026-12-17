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
