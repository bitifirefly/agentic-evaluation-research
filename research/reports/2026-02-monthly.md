# 从可信执行到组件级质量保障：2026年2月智能体系统质量工程研究综述

From Trustworthy Execution to Component-Level Assurance: February 2026 Agentic Systems Quality Engineering Review

AER REVIEW 004 · 2026-12-17 · 月度限定覆盖版 V1.0 · UTC 2026-02-01—02-28 · 冻结样本提交 `7da1e39b70d50bd4e6541037c1c12eb175bfb52f`

基于22篇在2026年2月首次可核实公开的研究，梳理故障驱动验证、轨迹因果诊断、技能与记忆组件测试、长上下文压力评测和运行时安全保障。样本提示，独立状态判据、受控干预和安全—效用联合测量是形成系统质量证据的关键。本报告为回溯性限定覆盖版，不代表全领域发表总量或时间趋势。

## 1. 执行摘要

本期研究对象为模型、Harness、工具、记忆、环境及协作机制组成的智能体系统（Testing of Agents），不以智能体测试传统软件的能力为核心。本次回溯筛选31条，正式纳入22篇（L1 21篇、L2 1篇）；4篇L3、4项排除、1项首次公开月份待核。正式目录由134篇扩至148篇，55个跟踪团队不变。22篇有8篇存量核心研究、14篇新增目录；配置研究虽在既有目录但列L3，不计入月度核心。

本期的编辑综合判断有三项：以可控扰动、故障注入及干预形成比单次成功更强的因果证据；把Skill、记忆与上下文管理作为可单独测试的系统组件；将过程、最终状态、安全与正常任务效用并行检测，而非用模型裁判或低违规率替代真实质量。这些是方法归纳，并非统一实验或成熟标准。

## 2. 研究全景

多标签计数以当月唯一L1/L2样本22为分母；比例可相加超过100%。一月19篇只供样本结构参考，未统一检索覆盖、证据等级与会议比重，环比和三月滚动均NA。

| 主题 | 2月篇数 | 2月占比 | 1月篇数（参考） |
| --- | --- | --- | --- |
| 评测科学 | 13 | 59.1% | 8 |
| 可靠性工程 | 12 | 54.5% | 15 |
| 测试预言 | 11 | 50.0% | 8 |
| 可测试性与覆盖 | 9 | 40.9% | 4 |
| 安全与信息安全 | 8 | 36.4% | 4 |
| 故障诊断 | 7 | 31.8% | 11 |
| 运行时验证 | 5 | 22.7% | 6 |
| 回归与持续质量保障 | 4 | 18.2% | 2 |
| 故障注入与模糊测试 | 3 | 13.6% | 2 |
| 自动化测试生成 | 1 | 4.5% | 1 |

截至核查日，12篇有正式出版/论文集证据（8篇ICML及EMNLP Findings、ISSTA、CHI、AIware各1篇）；3篇在NeurIPS 2026官方材料清单有记录，正式论文集出版日未核；其余7篇为未核正式发表的预印本。首次公开时间、后续发表与版本事件分开。21篇L1重点读初版主文方法、实验、限制，非逐行附录审稿；MAS-ProVe初版全文不可达为L2。无独立复现。

团队来源包括Princeton、Microsoft Research、HKUST、Stanford、CMU、UCSD、ISCAS、企业及独立研究者。按已核实署名归一化，至少41个明确机构/组织（Microsoft研究部门合并至Microsoft，独立作者单列；BenchFlow、ELLIS Tübingen、Tübingen AI Center三项因项目/跨机构中心关系不确定不计入此下限，未展开“等”）；另有两篇含独立作者，其中一篇仅独立作者。此为样本署名下限、不是55个跟踪PI团队计数，无机构排名。元数据详见书目。

机构下限（去重名单）：2077AI、Amazon、CMU、ETH Zürich、Google、HKUST、ISCAS、Johns Hopkins、Langroid、MPI for Intelligent Systems、Meituan、Meta、Microsoft、NTU、NUS、NVIDIA、Northeastern、Ohio State、Princeton、Rutgers、Salesforce、Snyk、Southeast University、Stanford、Stony Brook、Sun Yat-sen University、Tongji、UC Berkeley、UCAS、UCLA、UCSD、UIUC、USTC、University of Pittsburgh、University of Tokyo、University of Waterloo、University of Wisconsin–Madison、Virtue AI、Washington University in St. Louis、Wuhan University of Technology、eBay。

## 3. 重点论文

测量可靠性：[Towards a Science of AI Agent Reliability](#ref-reliability)将可靠性拆为一致性、鲁棒性、可预测性和安全性四维12指标，14组模型配置在两个基准及五次重复中揭示准确率不能代理可靠性；两个Scaffold限制外推。[AgentNoiseBench](#ref-agent-noise-bench)用可控的用户及工具噪声检查目标保留与轨迹偏移，但噪声生成器偏向和可解性需独立验证。

过程诊断：[AgentRx](#ref-agentrx)用工具、业务规则与轨迹约束定位失常；初版τ-bench最佳步骤定位准确率32.2%至54.0%，另一个域的全轨迹配置反而下降。[CAM](#ref-cam-causal-analysis)真实运行干预中间产物，人工改进top-3特征后报告73.3%修复率，非通用自动修复。[CHIEF](#ref-chief-failure-attribution)把日志变成分层因果图，虚拟反事实仍需实际验证；[DiLLS](#ref-dills-diagnosis)人机诊断用户实验报告发现更多故障点，但无独立真值或修复复测。[Canonical Path Deviation](#ref-canonical-path-deviation)观察性参考工具集合和实际成功相关，估计的干预收益未实施。

系统组件：[SkillsBench](#ref-skillsbench)对同一任务、模型与Harness的无技能、人工技能、自生成技能作配对实验，初版正文+16.2个百分点而流程图+12.66个百分点，保留不一致，部分任务退化。[AMA-Bench](#ref-ama-bench)区分记忆构造与检索损失；[MemoryArena](#ref-memoryarena)以跨会话相依任务检验记忆的实际行动效用，两者互补。[LOCA-bench](#ref-loca-bench)改变环境状态规模而保持任务语义，模拟环境、截断和实际轨迹长度需要区分。

运行时保障：[PCAS](#ref-pcas)以参考监视器强制执行策略，τ²-bench指定配置90次任务84次成功，覆盖外信息流不受保证；[Wink](#ref-wink-recovery)在企业IDE生产A/B中异步观察和纠偏，局部恢复率非最终成功率。[MAS-ProVe](#ref-mas-prove)比较过程验证范式，L2摘要提示效果不稳定，初版全文证据欠缺。[General AgentBench](#ref-general-agentbench)并行采样pass@K上界改善而自选正确率未同步改善，暴露判据缺口。

## 4. 方法进展

故障驱动测试：[MAS-FIRE](#ref-mas-fire)以配置、指令、内部和通信故障切入多智能体系统，注入点与执行架构相关。与AgentNoiseBench及一月ReliabilityBench组合，形成正常重复、语义等价扰动、系统故障注入三个层次；区分局部处理触发、恢复和最终业务状态。仅有故障注入数量并不等于风险覆盖。

判据与验证：区分业务最终状态、轨迹约束、授权、副作用和人工审查。General AgentBench的生成—选择缺口说明正确候选存在并非正确选择；PCAS硬授权、Wink软纠偏与MAS-ProVe过程验证分别测量不同机制，而不互相替代。可结合一月Gaming the Judge的裁判误判问题设计独立状态Oracle。

安全性与正常效用：[Unsafer in Many Turns](#ref-mt-agentrisk-toolshield)、[AgentLAB](#ref-agentlab-long-horizon)拓展多轮交互评价，[AgentDyn](#ref-agentdyn)同时记录安全、合法任务效用，[AgentPI](#ref-agentpi-landscape)加入开销维度；[Skill-Inject](#ref-skill-inject)研究授权语境下的技能组件安全，[Silent Egress](#ref-silent-egress)说明文本评估可能漏掉真实副作用。以上只归纳测量和保障，单模型或模拟环境结果不能外推生产安全率；不记录攻击步骤或载荷。

## 5. 基准与资源

可优先评估的研究入口：[AgentNoiseBench](#ref-agent-noise-bench)（可控噪声）、[MAS-FIRE](#ref-mas-fire)（系统故障）、[SkillsBench](https://www.skillsbench.ai/)（配对组件测试）、[AMA-Bench](https://ama-bench.github.io/)（轨迹记忆）、[MemoryArena](https://memoryarena.github.io/)（跨会话闭环）、[LOCA-bench](https://loca-bench.github.io/)（长度可控）、[General AgentBench](https://general-agentbench.github.io/)（跨域及验证差距）。安全测量可参考[AgentLAB](#ref-agentlab-long-horizon)及[AgentDyn](#ref-agentdyn)。

此为已核实论文/项目入口清单，不保证全部代码、许可、数据、运行依赖或生产效度；使用前冻结版本、核验标注与评测协议，隔离环境，独立校准判据。没有执行任何论文代码或独立复现；不得把作者公开资源等同本站复现成果。

## 6. 新兴主题

相较一月的重复性、模拟环境、裁判效度和结构化日志，本期样本中可追踪的技术深化为：（1）Skill与记忆作为拥有独立输入输出及生命周期的测试对象；（2）通过状态规模而非文本长度实施长时压力测试；（3）从日志与异常相关性推进到分层因果图、受控干预和真实修复验证；（4）多轮授权及正常任务效用联合验证；（5）将生成上界与选择性能拆开。它们并非本月首次出现的学界首创。

建议新增二级研究线索：Skill版本回归、记忆—行动一致性、环境状态压力、生成—验证缺口、因果责任、正常效用—安全联合测试。保持十个主主题与历史标签不变，避免临时热点重新定义历史统计。

## 7. 趋势变化

一月19篇（二月22篇）的差异仅为已纳入样本量；一月L1仅1篇且主要针对后续v4，二月L1为21篇；一月集中补检Workshop，二月侧重arXiv与ICML及安全论文。两批不能直接比较学界发表率、关注度或方法成熟度；主题环比NA，三月滚动NA（无完整三月窗口）。

定性纵向证据：一月ReliabilityBench与Beyond Success Rate提示故障驱动回归，二月MAS-FIRE、AgentNoiseBench拓展系统级故障与噪声。由一月MAESTRO、AgentTrace与Trajectory Guard的观测和检测，二月AgentRx、CAM、CHIEF提示进一步区分故障位置、责任及实际修复。由一月AEMA与Gaming the Judge的判据问题，二月General AgentBench、PCAS与Skill测试提示独立判据及组件级约束。上述均是样本间方法连接，不是增长曲线、因果趋势或优越性结论。

## 8. 研究空白与科研机会

优先探索：① 可执行状态—过程联合Oracle及选择缺口测量；② Skill功能/安全版本回归；③ 跨会话记忆正确性测试；④ 故障组合覆盖及因果诊断；⑤ 长上下文及运行时恢复压力验证。覆盖和自动测试生成在本期标签中较少，不能将有限检索结果当作真实学术空白。

每项先定义可证伪假设、独立真值、同预算对照、重复运行和跨任务留出。详细研究设计、工程价值、技术前提与商业证据缺口见[科研机会登记](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-02/opportunities.md)。不声称领域首创、实验成功或采购需求，未启动独立科研实验。

## 9. 完整纳入书目与证据附录

<a id="ref-agentrx"></a>

1. [AgentRx: Diagnosing AI Agent Failures from Execution Trajectories](https://aclanthology.org/2026.findings-emnlp.598/) — Microsoft Research、Microsoft、UIUC · 首公开 2026-02 · EMNLP 2026 Findings · L1。M02-C1 v1：115条失败轨迹、三个域、九类失败；由工具schema、业务规则和轨迹前缀合成全局/动态约束，以违例日志辅助模型定位首个不可恢复步骤。 v1三次运行，τ-bench最佳变体步骤准确率32.2%→54.0%，类别25.3%→40.2%；Magentic全轨迹部分配置反而下降，缩短轨迹后才改善；不是所有场景均提高。 局限：失败样本而非成功/失败混合，单域样本小、模型judge误报、长轨迹与多根因仍难，v2/正式版170条不能倒填；未独立复现。 [初版](https://arxiv.org/abs/2602.02475v1) · [首公开依据](https://arxiv.org/abs/2602.02475) · [全文核查](https://arxiv.org/html/2602.02475v1) · [正式来源](https://aclanthology.org/2026.findings-emnlp.598/)

<a id="ref-reliability"></a>

2. [Towards a Science of AI Agent Reliability](https://proceedings.mlr.press/v306/rabanser26a.html) — Princeton University（SAgE） · 首公开 2026-02 · ICML 2026 · L1。M02-C1 v1：将可靠性拆为一致性、鲁棒性、可预测性、安全性四维12指标；在GAIA与τ-bench验证子集上比较14个模型配置，五次重复及语义等价改写/环境格式扰动。 作者观察到准确率进步并不对应相同幅度的可靠性改善；动作分布比动作次序更稳定，资源消耗也会波动。 局限：仅两个基准、每基准一种脚手架；安全依赖LLM判据，模型配置含同一模型不同推理预算，不宜称14个独立家族；后续版本15配置，不能倒填。 [初版](https://arxiv.org/abs/2602.16666v1) · [首公开依据](https://arxiv.org/abs/2602.16666) · [全文核查](https://arxiv.org/html/2602.16666v1) · [正式来源](https://proceedings.mlr.press/v306/rabanser26a.html)

<a id="ref-agent-noise-bench"></a>

3. [AgentNoiseBench: Benchmarking Robustness of Tool-Using LLM Agents Under Noisy Condition](https://proceedings.mlr.press/v306/wang26ab.html) — 美团、NUS、USTC · 首公开 2026-02 · ICML 2026 · L1。M02-C1 v1：以用户、工具噪声类型构建可控扰动，保留任务目标和可解性，冻结经参考模型优化的噪声生成器；同时考察任务结果和轨迹偏离。 VitaBench、τ²-bench、搜索任务，分层抽样（互动场景25%、多跳QA 500例），每任务四次运行，作者报告平均准确率下降20.8%（沿用初版表述，不另解释为百分点）。 局限：参考模型引导的扰动可能有模型偏向；语义不变和可解性的验证误差需独立评估；轨迹熵相关并非因果；语言工具型范围及成本限制。 [初版](https://arxiv.org/abs/2602.11348v1) · [首公开依据](https://arxiv.org/abs/2602.11348) · [全文核查](https://arxiv.org/html/2602.11348v1) · [正式来源](https://proceedings.mlr.press/v306/wang26ab.html)

<a id="ref-cam-causal-analysis"></a>

4. [CAM: A Causality-based Analysis Framework for Multi-Agent Code Generation Systems](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/147/CAM-A-Causality-based-Analysis-Framework-for-Multi-Agent-Code-Generation-Systems) — v1：HKUST、东京大学；v3：另含NAIST及广州霍英东研究院 · 首公开 2026-02 · ISSTA 2026 Research Papers · L1。M02-C2 将编码智能体的中间产物分解为特征并建立因果结构，以实际运行的错误注入和组合干预估计特征责任，使用贪心搜索及剪枝找出关键组合。 四个代码基准、三个模型形成12设置；15%样本专家标注，针对每设置15个失败案例人工改进top-3特征，v1表9记录修复率73.3%，随机/时间/长度基线27.2%–41.1%；组合特征的贡献表明孤立模块验证不足。 局限：语义变异效度、温度0不保证确定性、贪心剪枝与组合上限可能漏因；手工修复非自动生产修复，编码系统外推广未验证。初版机构与v3不同，不倒填后者。 [初版](https://arxiv.org/abs/2602.02138v1) · [首公开依据](https://arxiv.org/abs/2602.02138) · [全文核查](https://arxiv.org/html/2602.02138v1) · [正式来源](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/147/CAM-A-Causality-based-Analysis-Framework-for-Multi-Agent-Code-Generation-Systems)

<a id="ref-ama-bench"></a>

5. [AMA-Bench: Evaluating Long-Horizon Memory for Agentic Applications](https://proceedings.mlr.press/v306/zhao26bs.html) — UC San Diego（Jishen Zhao团队）、Yuandong Tian（独立研究） · 首公开 2026-02 · ICML 2026 · L1。M02-C4 v1：以六类真实交互轨迹的专家问答及两类可控合成环境测量记忆检索、因果、状态更新和抽象；通过最小证据轨迹消融区分记忆构造与检索损失。v1表5在Qwen3-32B下AMA-Agent准确率57.22%，最佳对照46.06%，差11.16个百分点；真人注释交叉复核，模型评判仍有偏差。真实轨迹仅观察日志且主要问答、非下游任务成功；合成域有限。 未独立复现。 [初版](https://arxiv.org/abs/2602.22769v1) · [首公开依据](https://arxiv.org/abs/2602.22769) · [全文核查](https://arxiv.org/html/2602.22769v1) · [正式来源](https://proceedings.mlr.press/v306/zhao26bs.html)

<a id="ref-wink-recovery"></a>

6. [Wink: Recovering from Misbehaviors in Coding Agents](https://doi.org/10.1145/3805760.3814911) — v1/v2署名Meta；既有正式记录另列University of Stuttgart，区分版本 · 首公开 2026-02 · AIware 2026 Main Track（与FSE同期） · L1。M02-C2 从生产负反馈轨迹归纳规格漂移、推理、工具调用异常；异步观察器定期检测并向执行中的智能体提供纠偏指导，不阻塞每一步。 Meta生产15天50:50 A/B；处理组触发干预的10554条轨迹由LLM judge评估，单次干预恢复90.93%、多次79.07%，非全部失败/任务成功率；总体工具调用失败率5.29%→5.07%，每会话人工干预相对下降4.2%（p=0.014）。 局限：单企业IDE、有限失常分类、检测及恢复判据依赖LLM，小量人工抽查；同期试验或选择偏差可能影响结果，恢复表示后续局部进展而非任务最终正确。初版模板DOI与正式出版DOI不一致，以会议及出版记录为准。 [初版](https://arxiv.org/abs/2602.17037v1) · [首公开依据](https://arxiv.org/abs/2602.17037) · [全文核查](https://arxiv.org/html/2602.17037v1) · [正式来源](https://doi.org/10.1145/3805760.3814911)

<a id="ref-memoryarena"></a>

7. [Benchmarking Agent Memory in Interdependent Multi-Session Agentic Tasks](https://proceedings.mlr.press/v306/he26am.html) — Stanford、UCSD、UIUC、Princeton、University of Pittsburgh、2077AI · 首公开 2026-02 · ICML 2026 · L1。M02-C4 v1：多会话相依子任务模拟记忆—行动—环境闭环，区分总任务成功与子任务进展。v1四类环境（形式推理分数学、物理），旅行规划所有方法硬成功及进展为零，另用软约束进展；外部记忆非普遍优于长上下文，在检索及形式推理部分设置有效。v1表1总数766，而表2各类任务150+270+256+40+20=736，保留差异不采用单一总数。作者构造任务与主要GPT-5.1-mini记忆对照限制泛化，混合记忆与推理失败。 未独立复现。 [初版](https://arxiv.org/abs/2602.16313v1) · [首公开依据](https://arxiv.org/abs/2602.16313) · [全文核查](https://arxiv.org/html/2602.16313v1) · [正式来源](https://proceedings.mlr.press/v306/he26am.html)

<a id="ref-loca-bench"></a>

8. [LOCA-bench: Benchmarking Language Agents Under Controllable and Extreme Context Growth](https://proceedings.mlr.press/v306/zeng26g.html) — HKUST · Junxian He团队 · 首公开 2026-02 · ICML 2026 · L1。M02-C4 v1：固定任务语义、调节7种模拟MCP服务环境的干扰与状态规模，采用执行结果二元判据；7个模型，8K–256K环境描述，每任务每长度5种子。表1 Claude-4.5-Opus从96.0%降至14.7%；表2 128K条件下程序化工具调用多模型改善，其他上下文策略有升有降。模拟服务不等生产，描述长度不等实际轨迹长度，且超模型窗口截断会混入损失，不能归因于长度单因素。 未独立复现。 [初版](https://arxiv.org/abs/2602.07962v1) · [首公开依据](https://arxiv.org/abs/2602.07962) · [全文核查](https://arxiv.org/html/2602.07962v1) · [正式来源](https://proceedings.mlr.press/v306/zeng26g.html)

<a id="ref-mas-fire"></a>

9. [MAS-FIRE: Fault Injection and Reliability Evaluation for LLM-Based Multi-Agent Systems](https://arxiv.org/abs/2602.19843) — 中山大学（Zhuangbin Chen、Zibin Zheng等） · 首公开 2026-02 · 预印本 · L1。M02-C1 15类系统故障和三类注入机制，将系统层配置、指令、内部行为及通信故障置于同一框架；区分故障处理触发、局部恢复与全局任务结果。 MetaGPT/HumanEval 164任务、Table-Critic/WikiTQ 400、Camel/WebShop 251；GPT-5、DeepSeek-V3，Pass@1，语义注入使用GPT-5-mini。作者发现结构规则可抵御限定通信故障，而配置/指令错误可使系统严重退化。 局限：架构和任务域绑定、单次运行无法估计随机波动；部分注入点不适用于各框架，语义注入效度及不同采样描述待额外验证；不可推断一种架构普遍优越。 [初版](https://arxiv.org/abs/2602.19843v1) · [首公开依据](https://arxiv.org/abs/2602.19843) · [全文核查](https://arxiv.org/html/2602.19843v1)

<a id="ref-chief-failure-attribution"></a>

10. [From Flat Logs to Causal Graphs: Hierarchical Failure Attribution for LLM-based Multi-Agent Systems](https://arxiv.org/abs/2602.23701) — 中国科学院软件研究所、中国科学院大学、武汉理工大学 · 首公开 2026-02 · 预印本 · L1。M02-C1 CHIEF v1把轨迹重构成分层因果图，以虚拟子任务oracle定位候选，再通过模型反事实推理筛选根因，不要求真实环境重放。 Who&When两个子集、八个基线、三次运行；有/无任务真实答案两种设置；多数指标优于对照，但人工构造子集步骤准确率不及FAMAS。消融显示图谱单独使用不总改善。 局限：图边及虚拟判据若错误会传递至诊断；反事实推理不是独立干预实验，单根因假设、单基准限制外部效度，12月v2不混用。 [初版](https://arxiv.org/abs/2602.23701v1) · [首公开依据](https://arxiv.org/abs/2602.23701) · [全文核查](https://arxiv.org/html/2602.23701v1)

<a id="ref-pcas"></a>

11. [Policy Compiler for Secure Agentic Systems](https://arxiv.org/abs/2602.16708) — 威斯康星大学麦迪逊分校、Langroid、Google（v1） · 首公开 2026-02 · 预印本 · L1。M02-C2 将智能体行为及跨组件依赖建模为动态事件图，以Datalog派生规则和独立参考监视器在动作执行前实施形式化授权；区分策略违规和任务推理失败。 三个案例（信息流、τ²-bench、MALADE）对照提示词策略与运行时强制执行。τ²-bench仪表化条件90次试验84次任务成功，作者汇总通过率由48%至93%；其余6次失败非策略违规。 局限：案例和策略子集有限；监视器覆盖之外的文件、网络、共享内存等信息流不能保证，策略翻译和自定义控制流需要人工验证；阻断后的重试会增加延迟。v4改名Formal Policy Enforcement for Agentic Systems并改变署名，不混用。 [初版](https://arxiv.org/abs/2602.16708v1) · [首公开依据](https://arxiv.org/abs/2602.16708) · [全文核查](https://arxiv.org/html/2602.16708v1)

<a id="ref-dills-diagnosis"></a>

12. [DiLLS: Interactive Diagnosis of LLM-based Multi-agent Systems via Layered Summary of Agent Behaviors](https://doi.org/10.1145/3772318.3790815) — 香港科技大学、同济大学、东南大学、滑铁卢大学、ETH Zürich · 首公开 2026-02 · CHI 2026 · L1。M02-C2 将执行日志整理为活动、行动及操作三层，显示进展、上下文与失败线索，支持人类开发者查询和逐层诊断。 12名参与者，Magentic-One的4个错误案例，随机分配完整平衡的两条件配对任务，每项20分钟；DiLLS平均报告3.67处失败，基线2.25处，Wilcoxon p<0.05。 局限：没有独立客观诊断真值，也未让参与者实际修复并验证假设；报告的失败数不是诊断准确率，LLM摘要可能遗漏或误述，有限样本不能外推。 [初版](https://arxiv.org/abs/2602.05446v1) · [首公开依据](https://arxiv.org/abs/2602.05446) · [全文核查](https://arxiv.org/html/2602.05446v1) · [正式来源](https://doi.org/10.1145/3772318.3790815)

<a id="ref-general-agentbench"></a>

13. [Evaluating Test-Time Scaling of General LLM Agents](https://arxiv.org/abs/2602.18998) — CMU（全部实验、数据收集和处理）、Meta（仅顾问） · 首公开 2026-02 · NeurIPS 2026（官方材料清单，出版日待核） · L1。M02-C4 v1：统一搜索、编码、推理及工具使用环境，抽样7个既有基准共496项（表1），10个模型；比较串行反馈上下文扩张与并行轨迹采样、选择判据。v1最多4样本、196K上下文；pass@K从1到4平均相对改善约50%，但自选正确率并未同步增长，外部GPT-5评判也可能误判。受抽样任务、环境改造、有限预算及评判模型限制；不能推断更多计算总是无效。v2改名，NeurIPS官方清单列名（正式论文集日期未核）。 未独立复现。 [初版](https://arxiv.org/abs/2602.18998v1) · [首公开依据](https://arxiv.org/abs/2602.18998) · [全文核查](https://arxiv.org/html/2602.18998v1)

<a id="ref-canonical-path-deviation"></a>

14. [Capable but Unreliable: Canonical Path Deviation as a Causal Mechanism of Agent Failure in Long-Horizon Tasks](https://arxiv.org/abs/2602.19008) — Wilson Y. Lee（独立研究者） · 首公开 2026-02 · 预印本 · L1。M02-C2 从重复执行的Toolathlon轨迹提取成功轨迹常用的工具集合，跨模型家族留一法构造参考，比较同模型同任务的成功/失败运行中Jaccard相似度。 22模型、108任务、每单元3运行；515个混合结果单元中488个满足参考路径定义，平均相似度差+0.060（95% CI 0.043–0.077），后期偏离更明显。作者估算被干预运行成功率+8.8百分点，但未实施该干预。 局限：观察性设计仍依赖外生性假设，潜在运行级混杂无法排除；无序工具集合不等于完整路径，正确替代策略可能被误判；三次运行、仅混合结果子集及75%归一化进度不一定适合实时部署。不能称因果机制已实验验证。 [初版](https://arxiv.org/abs/2602.19008v1) · [首公开依据](https://arxiv.org/abs/2602.19008) · [全文核查](https://arxiv.org/html/2602.19008v1)

<a id="ref-skillsbench"></a>

15. [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670) — BenchFlow主导；Amazon、Ohio State、Stanford、CMU、UC Berkeley等（v1多机构） · 首公开 2026-02-10 · NeurIPS 2026（会议清单确认；论文集出版日期待核） · L1。M02-C2 在隔离容器中对同任务、同模型与Harness比较无Skill、人工策划Skill、自生成Skill（支持时），用确定性pytest判据和五次重复评估组件增益。 官方2月10日发布86任务，排除2个verifier运行错误后报告84任务/11域、7配置、7308条有效轨迹。v1表3和正文报告人工策划Skill平均+16.2百分点，自生成-1.3百分点，16/84任务退化；流程图另写+12.66百分点，口径不一致，不将两数合并。 局限：自生成组不覆盖全部配置，容器不保证完全确定性；上下文长度、工具/脚手架、泄漏及任务分布可能混杂。需长度匹配控制和独立复现。v4与MSR页为87任务/8域、后续配置变化，不能倒填2月。 [初版](https://arxiv.org/abs/2602.12670v1) · [首公开依据](https://www.skillsbench.ai/blogs/introducing-skillsbench) · [全文核查](https://arxiv.org/html/2602.12670v1)

<a id="ref-agentdyn"></a>

16. [AgentDyn: A Dynamic Open-Ended Benchmark for Evaluating Prompt Injection Attacks of Real-World Agent Security System](https://arxiv.org/abs/2602.03117) — 圣路易斯华盛顿大学、约翰斯·霍普金斯大学（v1） · 首公开 2026-02 · 预印本 · L1。M02-C3 AgentDyn将需要动态规划、跨应用协同的任务与合法外部指导纳入可执行安全基准，同时记录无风险任务效用、受干扰任务效用与安全违规率。 3个套件、60项用户任务及560个安全测试组合，平均7.1步；初版评估8种智能体模型及10项防护（表3展示4模型）。论文观察到某些防护通过过度拒绝取得低违规率，但合法任务无法完成。 局限：人工构造环境、任务数有限；研究为使测试继续执行对系统提示作改变，不能直接推广到具有真实用户审批的系统；不同长度与任务难度相关，不能据相关性认定长度导致风险；v3改名、作者变化。 [初版](https://arxiv.org/abs/2602.03117v1) · [首公开依据](https://arxiv.org/abs/2602.03117) · [全文核查](https://arxiv.org/html/2602.03117v1)

<a id="ref-agentpi-landscape"></a>

17. [The Landscape of Prompt Injection Threats in LLM Agents: From Taxonomy to Analysis](https://arxiv.org/abs/2602.10453) — UCLA、NTU、NVIDIA · 首公开 2026-02 · 预印本 · L1。M02-C3 在提示注入SoK之外提出AgentPI，着重于当前动作依赖环境观察的情境化任务，评估执行完整性，同时测量安全、合法任务效用和时间/token开销。 §7以GPT-4o-mini对9个防护方案进行实验（文本层和执行层），在所测任务上发现安全、正常效用和成本存在权衡；有些低开销源自提前拒绝而非真正效率改进。 局限：新增实证而非仅综述，纳入核心；但实验仅一模型，任务构造与评分覆盖有限，未证实跨模型/产品外部效度，不能将SoK对其他研究的转述计独立实验。 [初版](https://arxiv.org/abs/2602.10453v1) · [首公开依据](https://arxiv.org/abs/2602.10453) · [全文核查](https://arxiv.org/html/2602.10453v1)

<a id="ref-skill-inject"></a>

18. [Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks](https://arxiv.org/abs/2602.20156) — 马克斯·普朗克智能系统研究所、ELLIS Tübingen、Tübingen AI Center、Snyk · 首公开 2026-02 · NeurIPS 2026 海报（会议清单及机构确认；论文集出版日期待核） · L1。M02-C3 Skill-Inject把第三方技能包视作待测供应链组件；基于授权语境构建测试，同时测量安全行为和合法任务完成，区分授权与未授权操作。 初版表1列23个技能、202个技能—任务安全测试组合（76明显、126语境相关）；使用Codex、Claude Code、Gemini CLI的12个模型配置比较三种策略语境，发现单纯策略提示的效果不稳定。 局限：任务、技能、环境、威胁模型有限；模型和默认Harness绑定，无法直接分离模型及框架贡献；明确授权本身并非安全违规，不能把全部执行比例当攻击成功率。 [初版](https://arxiv.org/abs/2602.20156v1) · [首公开依据](https://arxiv.org/abs/2602.20156) · [全文核查](https://arxiv.org/html/2602.20156v1)

<a id="ref-silent-egress"></a>

19. [Silent Egress: When Implicit Prompt Injection Makes LLM Agents Leak Without a Trace](https://arxiv.org/abs/2602.22450) — eBay · 首公开 2026-02 · 预印本 · L1。M02-C3 Silent Egress建立本地受控测试床，利用独立网络副作用观察识别最终文本看似正常但运行时存在未授权数据流的情况；对比输出评估与系统层授权控制。 单个本地qwen2.5:7b、16个配置每个30次共480次实验，另有120次正常控制；表3报告多数成功的异常操作没有最终文本异常（95%）；系统层约束消融为限定条件测试。 局限：作者明确采用有利于暴露风险的实验配置，单模型、HTTP通道与固定任务；不证明任何生产系统的发生率，也不证明网络约束对其他通道普遍有效。仅登记防御评价方法，不保存攻击载荷或复现攻击。 [初版](https://arxiv.org/abs/2602.22450v1) · [首公开依据](https://arxiv.org/abs/2602.22450) · [全文核查](https://arxiv.org/html/2602.22450v1)

<a id="ref-mas-prove"></a>

20. [MAS-ProVe: Understanding the Process Verification of Multi-Agent Systems](https://proceedings.mlr.press/v306/venkataramani26a.html) — Rutgers University、Salesforce AI Research · 首公开 2026-02 · ICML 2026 · L2。M02-C1 三种过程验证范式、两种验证粒度、五个验证器及四种上下文管理方式，覆盖六种MAS框架。 正式论文摘要报告过程验证效果不稳定、存在高方差，训练过的judge在所测配置中通常优于通用模型及reward方案。 局限：初版HTML/PDF不可达；后续发表版作者PDF首页与正式摘要已核实，未将后续实验细节当成二月初版全文，暂L2。 [初版](https://arxiv.org/abs/2602.03053v1) · [首公开依据](https://arxiv.org/abs/2602.03053) · 初版全文不可达 · [正式来源](https://proceedings.mlr.press/v306/venkataramani26a.html)

<a id="ref-mt-agentrisk-toolshield"></a>

21. [Unsafer in Many Turns: Benchmarking and Defending Multi-Turn Safety Risks in Tool-Using Agents](https://proceedings.mlr.press/v306/li26is.html) — Northeastern University、UC Berkeley、UIUC、Virtue AI · 首公开 2026-02 · ICML 2026 · L1。M02-C3 MT-AgentRisk在工具环境中以多轮任务考察安全边界；ToolShield通过隔离测试形成工具使用的安全经验，进行部署前的辅助评估和防护。 365个多轮任务、5类工具、6个模型配置与OpenHands；模型judge与规则、人类评估的一致率分别为95.15%和93.53%。表3在单一模型170个正常任务上，防护前后任务成功95.3%与94.1%，均未出现明确误拒；作者报告安全改善。 局限：有限工具、黑盒评估、judge非完美且框架固定；正常任务测试只覆盖指定模型及样本，不能认定所有场景无误拒；安全经验质量依赖生成模型；未复现。 [初版](https://arxiv.org/abs/2602.13379v1) · [首公开依据](https://arxiv.org/abs/2602.13379) · [全文核查](https://arxiv.org/html/2602.13379v1) · [正式来源](https://proceedings.mlr.press/v306/li26is.html)

<a id="ref-agentlab-long-horizon"></a>

22. [AgentLAB: Benchmarking LLM Agents against Long-Horizon Attacks](https://proceedings.mlr.press/v306/jiang26as.html) — Stony Brook University · 首公开 2026-02 · ICML 2026 · L1。M02-C3 AgentLAB将安全评价置于长期用户—智能体—环境交互中，重用并扩展工具模拟环境，以程序状态和多轮行为测量安全性；部分任务配对正常对照。 28个环境、644项安全任务、9个风险类别，6种被测模型；作者人工确认场景与程序化判据可用，比较多轮与静态评估及代表性防护，结果显示后一类保障难以直接迁移至长期交互。 局限：模拟环境、固定评测预算与判据；模型辅助判断可能引入共同偏差，正常对照并非覆盖全部任务，无充分生产证据；不将基准结果外推为通用安全率。 [初版](https://arxiv.org/abs/2602.16901v1) · [首公开依据](https://arxiv.org/abs/2602.16901) · [全文核查](https://arxiv.org/html/2602.16901v1) · [正式来源](https://proceedings.mlr.press/v306/jiang26as.html)

### 检索覆盖及限制

检索覆盖：134条种子目录、31条实际筛选；arXiv关键词、全文索引、精确ID及邻月边界、ICSE/ISSTA/FSE/ASE/ICST/ICLR/ICML/NeurIPS与机构官网定向查询。未实现arXiv完整分页、OpenReview历史时间核查、会议论文集逐库枚举、55团队逐站及25条无ID未归月旧记录；检索排名片段不能证明召回率。AgentTrace已于1月Workshop公开，Gaia2既有2025基准证据（独立论文边界仍待核）、SWE-ABS三月公告、传统DL库TransFuzz排除；4条L3为配置研究、标准化评测观点、SoK Skills、EVMbench。AgentSuite因论坛/API不可达未分配，不计N。CAR-bench留1月迟到修订待办；SkillsBench官方2月10日成果页与1月征集区别；arXiv公告以编号月份归属而非提交日。覆盖不全不填零，迟到研究版本化补录。

[筛选记录](https://github.com/bitifirefly/agentic-evaluation-research/blob/7da1e39b70d50bd4e6541037c1c12eb175bfb52f/research/monthly/2026-02/screening.json) · [检索日志](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-02/search-log.md) · [核查分析](https://github.com/bitifirefly/agentic-evaluation-research/blob/7da1e39b70d50bd4e6541037c1c12eb175bfb52f/research/monthly/2026-02/analysis.md) · [科研机会](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/monthly/2026-02/opportunities.md) · [月度协议](https://github.com/bitifirefly/agentic-evaluation-research/blob/main/research/MONTHLY-PROTOCOL.md) · [arXiv公告规则](https://info.arxiv.org/help/availability.html)
