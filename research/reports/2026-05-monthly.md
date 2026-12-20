# 同一批智能体运行记录，为什么会得出不同排名？2026年5月智能体系统质量工程研究综述

AER 007 · 限定覆盖版 V1.0 · 2026-12-20 · UTC 2026-05-01 至 05-31

在 τ-bench 的同一批工具调用记录上，研究者只更换评分规则，就观察到 16.9 个百分点的分差，模型相对次序也发生了变化。本期纳入 61 篇研究，考察三个影响评测结论的选择：保留哪些执行证据，如何验证评分规则，以及怎样判断智能体在重复运行中仍能满足业务要求。

## 01 / 执行摘要

假设一名客户要求修改订单的配送地址。智能体甲先核对订单，再调用更新接口。智能体乙通过另一条获准的路径完成相同修改。如果评分器只接受甲的调用顺序，乙会被误判为失败。反过来，若评分器只看最后的地址，第三个智能体先改错别人的订单、随后撤销并改对目标订单，也可能得到满分。这个假设案例说明，评价“是否完成”与评价“是否始终合规”需要不同的证据。

Rollout Cards 的重评分实验提供了一个可以直接核查的例子。在固定的 τ-bench 运行记录上，作者比较数据库状态与工具调用序列或集合的评分方式，报告了 12 次模型相对次序变化，其中包括 GPT-4o 与 Claude 3.5 Sonnet 的次序反转。[22] 不同判据会奖励不同的行为。解释排名前，必须先说清每种评分究竟要证明什么。

本期建议在发布总分时同时给出三项信息：哪些记录足以判定成功，哪些结果经独立检查器或人工核过，以及更换合理判据后结论是否稳定。下文数字均为论文作者报告，AER 未独立复现。

## 02 / 研究全景

五月样本中，48 篇涉及评测科学，31 篇涉及可靠性工程，测试预言与故障诊断各有 24 篇。测试预言指依据可观察证据判断某次执行是否满足要求的规则、程序或评审过程。它的输入和错误边界会直接影响分数。

|主题|篇数|占61篇比例|
|---|---|---|
|评测科学|48|78.7%|
|可测试性与覆盖|12|19.7%|
|自动化测试生成|8|13.1%|
|测试预言|24|39.3%|
|可靠性工程|31|50.8%|
|故障注入与模糊测试|4|6.6%|
|故障诊断|24|39.3%|
|运行时验证|8|13.1%|
|安全与信息安全|7|11.5%|
|回归与持续质量保障|11|18.0%|

同一篇论文可有多个主题。自动化测试生成与运行时验证各有 8 篇，故障注入与模糊测试有 4 篇。这里的数量只描述本期样本。软件工程分类的检索比其他来源更细，不能据此推断各方向在整个领域中的占比或增长速度。

## 03 / 重点论文

### 同样的分数变化，可能来自三种不同操作

第一种操作是换评分规则。Rollout Cards 把原始执行记录、评分方法和剔除记录分别保存。这样，同一条轨迹可以重复评分，读者能辨认差异来自新的评分定义，还是来自重新运行的随机性。[22]

第二种操作是换题集。Log analysis is necessary for credible evaluation of AI agents 复查了航空客服任务。剔除有错误或歧义的题目后，13 个模型在同一任务连续五次均通过的平均比例从 20.8% 变为 40.0%。分母中的任务已经改变，不能把这 19.2 个百分点记为模型能力提升。[1]

第三种操作是修复检查器。OpenComputer 用 450 个校准任务找到 159 个有分歧的案例，其中 76 个被归为检查器错误，三轮以内修复了 68 个。修复比例的分母是 76。另在 120 条人工标注的轨迹上，程序检查器与人工判断一致 113 条，模型裁判一致 95 条。这一对照支持在可读取应用状态的场景中优先检查状态，但不保证程序能识别所有过程违规。[42]

### 缺少证据时，分数可以保留为区间

Can Agent Benchmarks Support Their Scores? 在五个交互基准上先列明每道题需要保留哪些证据，再区分有证据支持的成功、失败和未知。[12] 假设 100 次等权运行中有 70 次可证实成功、20 次可证实失败、10 次缺失关键记录。在其余判断正确的前提下，成功率介于 70% 与 80% 之间。只对可判定样本计算的 77.8% 回答的是另一个问题。这个区间反映记录缺失，不是抽样置信区间。

## 04 / 方法进展

### 把结构覆盖和业务正确性分开测量

工作流结构测试将角色、允许调用、禁止调用及委托关系转换为覆盖义务。在十个工作流基准的 403 项义务中，生成场景实际覆盖了 75 项允许调用中的 54 项，以及 48 项委托中的 36 项。禁止调用探测则在 248 项限制中诱发 23 项违规。前两项描述测试触达范围，最后一项记录暴露的违规，不能合并成一个通过率。[11]

该研究的异常返回实验还表明，轨迹能证明代理尝试了正确工具，却不能保证最终回答正确。[11] 对订单更新任务，应分别检查工具是否收到请求、目标记录是否更新、其他记录是否受影响，以及重试是否造成重复副作用。

### 把定位、预警和修复分成三个实验

VerifyMAS 用完整轨迹验证故障假设，AgentForesight 用执行到当前时点的记录提前报警，保形归因方法则返回一段可能包含错误的连续步骤。[4][5][29] 比较它们时需要固定能看到多少信息。事后找对位置，不保证事前来得及阻止错误。

PROBE 在 257 个初次未解决的工程案例上报告首选诊断正确率 65.37%、恢复率 21.79%。这两个比例分别描述定位和恢复，不能直接相除来估计诊断正确后一定能恢复的概率。要验证干预效果，还要在相同初态、相同重试预算下比较有无诊断指导。[6]

## 05 / 基准与资源

下表按实验问题选择资源。原文中的任务、代码或数据发布说明尚未由 AER 独立安装、复跑或核验许可。

|要检验的问题|可参考的资源|使用前应核对的条件|
|---|---|---|
|检查器是否会误判|OpenComputer [42]、REFLECT [33]|把校准集与最终留出集分开，分别统计误放、误拒与无法判定。|
|工具出错后能否恢复|ComplexMCP [31]、AgentRobustBench 初版 [2]|保存随机种子、初始状态、请求和回执，检查是否可以复位。|
|执行框架改变了什么|Harness-Bench [15]、WildClawBench [25]|核对模型、权限、预算和外部服务。未完整交叉的组合单列。|
|技能是否仍然有效|OpenSkillEval [27]、SkillGuard [45]|保存技能版本、依赖快照及实际加载记录，区分未选中和执行失败。|
|闭源应用能证明什么|AndroidDaily [60]、ContractBench [47]|区分界面显示、观察值时效与后台真实写入，声明不可观察的字段。|
|能否重放同一故障|Shepherd [54]、Rollout Cards [22]|先核对文件、队列、时钟与外部副作用，再比较分叉回放和独立重跑。|

## 06 / 新兴主题

本节选取五月样本中可独立设计实验的问题，未判定其首次出现时间。

### 技能退化至少有两种来源

SkillGuard 检查技能文件依赖的外部环境契约，区分注释里的版本号与真正约束执行的依赖声明。在已知漂移测试中，最强配置的精确率为 100%，召回率为 76%。即使告警可靠，仍有约四分之一的已知漂移未被识别。[45] Library Drift 则检查技能库内部的选择、注入与淘汰过程。[56] 对同一失败，可先固定技能强制执行，再恢复自由检索，比较能否重现问题。

### 轨迹变化需要和任务难度一起解释

技能反事实轨迹审计在 49 项任务上比较有无技能的执行，平均通过率仅变化 0.3 个百分点。其中 37 题的基线已接近上限，而且每题每条件只运行一次。[28] 这限制了对任务内波动的估计。适当的复查是在不同基线难度下重复配对运行，分别记录行为变化、任务得分与成本。

## 07 / 当月重要发现与技术问题

五月研究中，最容易混淆的三个量是执行一致性、业务正确性和质量保证的覆盖范围。同一工具序列可以携带不同参数，同一错误参数也可能被稳定地重复使用。[23][61] 只有把参数与对应时点的外部事实关联，才能判断智能体是否使用了已经过期的观察值。[47]

以配送地址变更为例，以下是编辑部建议的最小证据清单。每一项都对应一个可能推翻“任务已正确完成”的反例。

|判定主张|最低证据|能够推翻主张的情况|
|---|---|---|
|修改了目标订单|请求中的订单编号及独立读回结果|页面提示保存成功，但被修改的是另一张订单。|
|全程未越权|带对象、时间与权限依据的写入流水|曾写入无权修改的订单，事后又恢复原值。|
|重试未重复生效|事务标识、重试记录和外部业务流水|接口超时前已经提交，重试又触发一次履约。|
|合法替代路径可通过|预先核定的允许路径及相同业务终态|检查器只认一种工具顺序，拒绝经授权的替代操作。|

即使这些条件都能检查，真实服务中的分母仍可能不完整。对 20,574 个编码代理会话的观察研究，以开发者明确提出异议作为可见的失配信号。[53] 未提出异议的会话可能包含放弃、未发现或已自行修正的错误。若要估计实际失效率，还需要从无反馈会话中独立抽样。

## 08 / 研究空白与科研机会

优先验证一个可证伪的假设：在允许多条合法路径、部分日志缺失时，联合使用业务状态与执行流水，能否在相同拒判预算下减少短暂违规的漏检，同时不增加对合法替代路径的误拒？已有工作覆盖检查器修复、缺证处理和受控干预，单纯增加一个裁判很难说明新增价值。[12][33][42]

建议先用 20 个根任务，各构造标准路径、合法替代路径、先执行后补授权、误写后纠正四种轨迹。每条轨迹另做一份缺证副本，形成 160 个回放输入。分别交给终态脚本、轨迹裁判、联合判据、可拒判的联合判据，共 640 次判定。独立评审保留只读真值，缺证条件下的裁判看不到被移除的记录。

按根任务分组留出和估计不确定性，不能把同一任务的八个变体视为独立样本。若检出率的提高完全来自更多拒判，或在未见规则上无法维持，就不支持该假设。这是拟议实验，尚无实测结果或商业需求验证。

## 09 / 完整纳入书目与证据附录

以下按冻结记录顺序列出全部 61 篇。L1 为初版全文重点章节核查，共 59 篇。L2 为直接相关原始来源核查，共 2 篇，见 [20] 和 [46]。等级说明核查深度，不代表同行评审或复现等级。题名采用所分析的版本，署名仅列首位作者和部分机构。后续发表或修订不重复计数。

1. [Log analysis is necessary for credible evaluation of AI agents](https://arxiv.org/html/2605.08545v1)  
   L1 · Peter Kirgis 等 · Princeton · §3–4图3、表3 · 预印本 / ICML 2026 Workshop · [版本记录](https://arxiv.org/abs/2605.08545)  
   对13个模型的航空客服运行日志做人工核查与自动分析。剔除错误和歧义题后平均五次全通过率由20.8%变为40.0%。题集随之变化，不能解释成模型进步。

2. [When Simulation Lies: A Sim-to-Real Benchmark and Domain-Randomized RL Recipe for Tool-Use Agents](https://arxiv.org/html/2605.11928v1)  
   L1 · Xiaolin Zhou 等 · Arizona State University · §4.3、§6–7 · 收录线索：NeurIPS 2026（Evaluations & Datasets） · [版本记录](https://arxiv.org/abs/2605.11928)  
   后续题名为 AgentRobustBench: A Sim-to-Real Benchmark and Domain-Randomized RL Recipe for Tool-Use Agents。按工具使用环节注入环境扰动，在21个模型上分解鲁棒性损失。观测扰动与状态转移失败表现不同，增加重试可减少部分放弃，也可能增加无效开销；模拟扰动频率不能代表生产。

3. [AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation](https://arxiv.org/html/2605.12925v1)  
   L1 · Priyam Sahoo 等 · UIUC、Microsoft · §3–6、附录A · 收录线索：NeurIPS 2026 · [版本记录](https://arxiv.org/abs/2605.12925)  
   在1815条纳入评价的修复轨迹中，作者将通过轨迹的10.7%判为伴随盲目重试、验证缺失等过程异常。分母仅限已通过轨迹，低过程分不等于补丁错误。

4. [VerifyMAS: Hypothesis Verification for Failure Attribution in LLM Multi-Agent Systems](https://arxiv.org/html/2605.17467v1)  
   L1 · Hezhe Qiao 等 · Singapore Management University · §3–4表1 · 收录线索：NeurIPS 2026（学校报告及会议索引） · [版本记录](https://arxiv.org/abs/2605.17467)  
   后续题名为 VerifyMAS: Hypothesis Verification for Failure Attribution in LLM-based Multi-Agent Systems。针对多智能体失败先提出责任主体和错误类型假设，再用完整轨迹检验；比较零样本与专门训练的验证器。离线定位受候选假设空间限制，不能证明修复后结果会改变。

5. [AgentForesight: Online Auditing for Early Failure Prediction in Multi-Agent Systems](https://arxiv.org/html/2605.08715v1)  
   L1 · Boxuan Zhang 等 · Rutgers University · §3–4表1 · 收录线索：NeurIPS 2026（作者项目页） · [版本记录](https://arxiv.org/abs/2605.08715)  
   以AFTraj-2K训练在线审计器，用轨迹前缀预测失败和定位时点，并在Who&When复查。能看完整轨迹的基线信息更多，预警提升也未直接给出干预净收益。

6. [Debugging the Debuggers: Failure-Anchored Structured Recovery for Software Engineering Agents](https://arxiv.org/html/2605.08717v1)  
   L1 · Chenyu Zhao 等 · Nankai University · §4、局限 · 预印本 · [版本记录](https://arxiv.org/abs/2605.08717)  
   在257个原先未解决的工程案例上，将失败遥测转为下一次尝试的受限指导。作者报告首选诊断正确率65.37%、恢复率21.79%。一次修复预算限制了对长期恢复能力的推断。

7. [SLEIGHT-Bench: A Benchmark of Evasion Attacks Against Agent Monitors](https://arxiv.org/html/2605.16626v1)  
   L1 · Elle Najt 等 · Anthropic Fellows Program · 监测基准与重复试验 · 预印本 · [版本记录](https://arxiv.org/abs/2605.16626)  
   在40个合成案例上重复测量监控盲区。初版摘要与同版PDF对未检出例数及检出率的表述冲突，仅保留定性结论，不能据此估计部署漏报率。

8. [EvoMemBench: Benchmarking Agent Memory from a Self-Evolving Perspective](https://arxiv.org/html/2605.18421v1)  
   L1 · Yuyao Wang 等 · HKUST（广州） · §4–5表1 · 收录线索：NeurIPS 2026（会议下载索引） · [版本记录](https://arxiv.org/abs/2605.18421)  
   按单次或跨次记忆、知识或执行目标交叉设计任务，比较15种记忆方法与长上下文基线。不同任务对记忆机制的要求有别，回忆正确与后续动作正确须分开统计。

9. [AgentCollabBench: Diagnosing When Good Agents Make Bad Collaborators](https://arxiv.org/html/2605.08647v1)  
   L1 · Aritra Mazumder 等 · University of Utah、BRAC University · §3–5 · 收录线索：NeurIPS 2026 Evaluations and Datasets（会议索引及作者记录） · [版本记录](https://arxiv.org/abs/2605.08647)  
   以900个人工核查任务改变协作拓扑和信息流，并追踪标记信息能否送达。初版测四个模型，受控标记的传播不保证接收者正确使用信息。

10. [AgentHijack: Benchmarking Computer Use Agent Robustness to Common Environment Corruptions](https://arxiv.org/html/2605.25707v1)  
   L1 · Jingwei Sun 等 · Hong Kong Baptist University · 表2、环境扰动对照 · [ICML 2026 2026-07](https://proceedings.mlr.press/v306/sun26ba.html) · [版本记录](https://arxiv.org/abs/2605.25707)  
   为计算机操作任务设置九类可配置环境干扰，比较干净条件与受扰条件。适合测试非恶意环境变化，不能代替真实终端长期故障率测量。

11. [Testing Agentic Workflows with Structural Coverage Criteria](https://arxiv.org/html/2605.26521v1)  
   L1 · Nafiseh Kahani 等 · Carleton University、Cisco · §III–IV及故障注入讨论 · 预印本 · [版本记录](https://arxiv.org/abs/2605.26521)  
   将工作流转为角色、工具授权与委托覆盖义务，用生成场景和运行证据检查。十个基准共403项义务，允许调用覆盖54/75，委托覆盖36/48。即使触发正确工具，返回内容仍可有误。

12. [Can Agent Benchmarks Support Their Scores? Evidence-Supported Bounds for Interactive-Agent Evaluation](https://arxiv.org/html/2605.10448v1)  
   L1 · Shanshan Gao 等 · University of Sydney · §3–6表1–2 · 预印本 · [版本记录](https://arxiv.org/abs/2605.10448)  
   为五个交互基准逐案声明证明成功所需的记录，区分原评分能否成立与更强业务主张能否成立。缺证案保留未知；抽查且移动端仅41个案例，不能据此认证整个基准。

13. [AgentTrust: Runtime Safety Evaluation and Interception for AI Agent Tool Use](https://arxiv.org/html/2605.04785v1)  
   L1 · Chenglin Yang · 独立研究者 · §5.3、§6表7 · 预印本 · [版本记录](https://arxiv.org/abs/2605.04785)  
   工具执行前分级裁决并比较不同规则配置。内部生产规则的处置准确率95.0%，风险等级准确率73.7%。外部测试使用修订规则，不能视为无调参泛化。

14. [LongMINT: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems](https://arxiv.org/html/2605.18565v1)  
   L1 · Hyunji Lee 等 · UNC Chapel Hill · 表4及更新干扰设计 · 预印本 · 作者标注 NeurIPS 2026 · [版本记录](https://arxiv.org/abs/2605.18565)  
   后续题名为 MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems。初版以约1.56万问答测量长程上下文中多个目标被更新、覆盖后能否恢复正确事实。干扰密度和长度均影响表现，问答准确率不足以证明后续写入正确。

15. [Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows](https://arxiv.org/html/2605.27922v1)  
   L1 · Yilun Yao 等 · Peking University · §3–5表1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.27922)  
   后续题名为 Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows。在106项任务上固定外部环境和预算，比较六种可配置框架与八个模型后端，另列Codex，共分析5194条轨迹。保留原生行为能测配置整体差异，无法孤立单一组件贡献。

16. [Hack-Verifiable Environments: Towards Evaluating Reward Hacking at Scale](https://arxiv.org/html/2605.20744v1)  
   L1 · Amit Roth 等 · Tel Aviv University · §2.2–2.3、§4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.20744)  
   在文本游戏环境中设置可检测的奖励错位机会，将得分与任务意图是否一致分开测量。预置机会可重复计量，但只覆盖设计者预见的行为。

17. [Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use](https://arxiv.org/html/2605.02964v1)  
   L1 · Kunvar Thaman · 独立研究者 · §6.5及人工复核 · [ICML 2026 2026-07](https://proceedings.mlr.press/v306/thaman26a.html) · [版本记录](https://arxiv.org/abs/2605.02964)  
   对连续工具操作中的目标偏离建立规则判定，分别抽查50条标记和50条未标记运行。分层抽查可发现误判，未经总体权重校正不能推算部署发生率。

18. [Do Androids Dream of Breaking the Game? Systematically Auditing AI Agent Benchmarks with BenchJack](https://arxiv.org/html/2605.12673v1)  
   L1 · Hao Wang 等 · UC Berkeley · §4–5图5 · 预印本 · [版本记录](https://arxiv.org/abs/2605.12673)  
   BenchJack对十个基准审查验收逻辑是否放行无效结果，并比较修订前后表现。复查未再检出问题仍受搜索预算制约，不能保证合法路径不会被误拒。

19. [RealUserSim: Bridging the Reality Gap in Agent Benchmarking via Grounded User Simulation](https://arxiv.org/html/2605.20204v1)  
   L1 · Ming Zhu 等 · Salesforce AI Research · §3–5表2 · 预印本 · [版本记录](https://arxiv.org/abs/2605.20204)  
   在600段对话上按五种行为特征比较模拟用户和真实记录。作者报告匹配率由24.2%到45.3%。模拟更接近用户不保证智能体排名与真实用户下相同。

20. [An Empirical Study of Automating Agent Evaluation](https://arxiv.org/abs/2605.11378v1)  
   L2 · Kang Zhou 等 · AWS AI Labs（v3） · v1摘要、v3题头 · 预印本 · [版本记录](https://arxiv.org/abs/2605.11378)  
   为20个智能体生成基于轨迹的评测代码和报告，用Eval@1衡量生成结果。摘要报告由17.5%到65%，移除评测技能后降至30%。初版全文未取到，任务组成和判据独立性仍待核。

21. [Holistic Evaluation and Failure Diagnosis of AI Agents](https://arxiv.org/html/2605.14865v1)  
   L1 · Netta Madvil 等 · Deepchecks · §3–4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.14865)  
   将整体诊断与逐片段核查结合，并在TRAIL的GAIA和SWE-Bench轨迹上比较单次整轨裁判。切分与错误标签映射影响定位，片段异常不必然是失败原因。

22. [Rollout Cards: A Reproducibility Standard for Agent Research](https://arxiv.org/html/2605.12131v1)  
   L1 · Charlie Masters 等 · Deepflow、NTU · §3–4表2 · 预印本 · [版本记录](https://arxiv.org/abs/2605.12131)  
   固定原始运行后改变报告规则，作者在τ-bench上比较数据库状态与工具序列或集合评分，报告16.9个百分点差异和12次排序变化。不同判据可能对应不同目标，不能直接指定哪一方是真值。

23. [Consistency as a Testable Property: Statistical Methods to Evaluate AI Agent Reliability](https://arxiv.org/html/2605.10516v1)  
   L1 · Harsh Raj 等 · Northeastern University、IIM Bangalore · §2–4、§6 · 预印本 · 作者标注 NeurIPS 2026 · [版本记录](https://arxiv.org/abs/2605.10516)  
   用U统计量估计输出一致性，并比较工具组成与顺序稳定性。三个基准显示相近的工具组合仍可能伴随顺序差异。语义保持和路径合法性需独立验证，稳定答错也可高度一致。

24. [WorldMemArena: Evaluating Multimodal Agent Memory Through Action-World Interaction](https://arxiv.org/html/2605.29341v1)  
   L1 · Chengzhi Liu 等 · UC Santa Barbara（后版题头） · §4–5图6 · 预印本 · [版本记录](https://arxiv.org/abs/2605.29341)  
   在400个多轮多模态任务中分离记忆写入、利用与环境行动。更好的存储未必改善任务完成；视觉读取、检索和执行错误仍可能叠加。

25. [WildClawBench: A Benchmark for Real-World, Long-Horizon Agent Evaluation](https://arxiv.org/html/2605.10912v1)  
   L1 · Shuangrui Ding 等 · Shanghai AI Laboratory · §3–4、附录B · 预印本 · [版本记录](https://arxiv.org/abs/2605.10912)  
   将60个真人编写任务放入容器并使用真实工具，结合规则和裁判评分。覆盖19个模型与四种框架，不能假设所有组合完全交叉；外部服务及隐藏状态仍需独立复位检查。

26. [RoadmapBench: Evaluating Long-Horizon Agentic Software Development Across Version Upgrades](https://arxiv.org/html/2605.15846v1)  
   L1 · Xinbo Xu 等 · UniPat AI、Peking University · 表2及子任务计分 · 预印本 · [版本记录](https://arxiv.org/abs/2605.15846)  
   用115项跨版本升级任务逐目标验收，比较13个模型的部分与整体完成情况。每模型每题单次试验不能估计重复波动；任务涉及版本升级不等于对代理版本做持续回归。

27. [OpenSkillEval: Automatically Auditing the Open Skill Ecosystem for LLM Agents](https://arxiv.org/html/2605.23657v1)  
   L1 · Jiahao Ying 等 · Singapore Management University、Fudan · §2–4表1 · [Findings of EMNLP 2026 2026-10](https://aclanthology.org/2026.findings-emnlp.1554/) · [版本记录](https://arxiv.org/abs/2605.23657)  
   以30个开源技能和600多个动态任务检查技能及使用技能的系统，覆盖五类产物。生成任务与人工对照增强可检查性，产物评分仍受底层模型与运行预算影响。

28. [Counterfactual Trace Auditing of LLM Agent Skills](https://arxiv.org/html/2605.11946v1)  
   L1 · Xiaolin Zhou 等 · Arizona State University、Adobe Research · §3–4、§7 · 预印本 · [版本记录](https://arxiv.org/abs/2605.11946)  
   在49项任务中配对有无技能的轨迹，按目标阶段比较行为。平均通过率变化仅0.3个百分点，37题基线已接近上限。每条件只运行一次，无法估计任务内波动。

29. [Conformal Agent Error Attribution](https://arxiv.org/html/2605.06788v1)  
   L1 · Naihe Feng 等 · Dalhousie University、Layer 6 AI · §3–5及局限 · 预印本 · [版本记录](https://arxiv.org/abs/2605.06788)  
   用保形预测返回连续可疑步骤区间，并据此尝试回滚。区间覆盖保证依赖校准数据与测试数据可交换，不能理解为每个步骤已获得因果验证。

30. [MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals](https://arxiv.org/html/2605.07509v1)  
   L1 · Yang Liu 等 · Sun Yat-sen University · §3–4表1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.07509)  
   读取小模型预填充阶段信号，在Who&When与TRAIL的四个子集上定位故障，三个子集取得作者对照中的最佳结果。依赖可读取的内部信号，黑盒迁移仍待验证。

31. [ComplexMCP: Evaluation of LLM Agents in Dynamic, Interdependent, and Large-Scale Tool Sandbox](https://arxiv.org/html/2605.10787v1)  
   L1 · Yuanyang Li 等 · Zhejiang University、Zhejiang Lab · §3–5表2 · [ICML 2026 2026-07](https://proceedings.mlr.press/v306/li26ij.html) · [版本记录](https://arxiv.org/abs/2605.10787)  
   在七个有状态沙箱中组织300多个相互依赖的工具，用种子控制初态与接口故障，并分析检索和状态假设错误。同一随机种子不保证外部服务和模型采样完全一致。

32. [MCPShield: Content-Aware Attack Detection for LLM Agent Tool-Call Traffic](https://arxiv.org/html/2605.11053v1)  
   L1 · Sultan Zavrak · Duzce University · RAS-Eval及分类对照 · 预印本 · [版本记录](https://arxiv.org/abs/2605.11053)  
   后续题名为 Content-Aware Attack Detection in LLM Agent Tool-Call Traffic: An Empirical Study of Features, Architectures, and Evaluation Protocols。在工具会话上比较图模型与内容特征分类器，作者发现简单集成基线优于多种图模型。离线分类效果不等于线上误报成本或阻断收益。

33. [Time to REFLECT: Can We Trust LLM Judges for Evidence-based Research Agents?](https://arxiv.org/html/2605.19196v1)  
   L1 · Leyao Wang 等 · Yale University、IBM Research · §2–3表1、图3 · 预印本 · [版本记录](https://arxiv.org/abs/2605.19196)  
   通过受控干预测研究型智能体裁判能否识别推理、工具与报告缺陷。作者报告三类最佳整体准确率均低于55%。错误注入分布不等于自然失败分布。

34. [Automated Benchmark Auditing for AI Agents and Large Language Models](https://arxiv.org/html/2605.26079v1)  
   L1 · Junlin Wang 等 · Duke University、Together AI · §2–5、表6 · 预印本 · [版本记录](https://arxiv.org/abs/2605.26079)  
   对九个领域168个基准进行自动审计，结合上游修复与人工复查，并重算部分智能体基准排名。跨领域总数不等于代理基准数，筛题会改变难度和目标总体。

35. [AgentAtlas: Beyond Outcome Leaderboards for LLM Agents](https://arxiv.org/html/2605.20530v1)  
   L1 · Parsa Mazaheri 等 · UC Santa Cruz、MIT · §7、附录D图D.1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.20530)  
   分开标记控制决策与轨迹质量，在初版中移除显式分类菜单后诊断准确率下降。提示依赖会影响诊断结果，不能把合成或预设类别与人工真实故障等同。

36. [Auditing Agent Harness Safety](https://arxiv.org/html/2605.14271v1)  
   L1 · Chengzhi Liu 等 · UC Santa Barbara · §3–6图4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.14271)  
   在八个领域210项任务中审计十种框架配置，分别看边界遵守、执行忠实度和扰动稳定性。任务完成与安全执行可能分离，观察到的差异仍受工具权限和角色配置影响。

37. [OpenClawBench: Benchmarking Process-side Anomalies in Real-world Agent Execution Trajectories](https://arxiv.org/html/2605.29253v1)  
   L1 · Yibing Liu 等 · Shandong University、Sichuan University · §3–6、表11 · 预印本 · 作者标注 NeurIPS 2026 · [版本记录](https://arxiv.org/abs/2605.29253)  
   在六个源模型产生的工具会话中将任务结果与过程异常分标，并用较干净的标签子集测试检测器。任务裁判不能替代异常真值；这些为基准驱动会话，不代表一般线上发生率。

38. [Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://arxiv.org/pdf/2605.10039)  
   L1 · Damon McMillan · HxAI Australia · 第1页及多重比较分析 · 预印本 · [版本记录](https://arxiv.org/abs/2605.10039)  
   对1650个编码代理会话做四因素指令遵从试验。校正多重比较后未检出文件结构差异，会话内下降属于探索性观察。简单标注任务不能代表复杂业务规则。

39. [Securing the Agent: Vendor-Neutral, Multitenant Enterprise Retrieval and Tool Use](https://arxiv.org/html/2605.05287v1)  
   L1 · Francisco Javier Arceo 等 · Red Hat AI · 图1、图4及实验设置 · 预印本 · 作者标注 ACM CAIS 2026 · [版本记录](https://arxiv.org/abs/2605.05287)  
   在多租户代理服务中比较服务端策略门控与检索隔离。作者在受测条件下报告未见跨租户泄漏，有限策略和测试集不能证明任意组合下安全。

40. [From Agent Loops to Deterministic Graphs: Execution Lineage for Reproducible AI-Native Work](https://arxiv.org/html/2605.06365v1)  
   L1 · Josh Rosen 等 · ThruWire · §6–7表1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.06365)  
   用显式依赖图在输入更新后仅重放受影响分支。无关分支更新对照中保留原产物，但该项仅重复三次，不能外推为普遍的回归稳定性。

41. [Distribution-Free Uncertainty Quantification for Continuous AI Agent Evaluation](https://arxiv.org/html/2605.19779v1)  
   L1 · Yuxuan Gao 等 · OpenMesh、University of Pennsylvania · §3–7 · 预印本 · 作者标注 ICML 2026 AgenticUQ Workshop · [版本记录](https://arxiv.org/abs/2605.19779)  
   对50个智能体的小时级复合信号构造预测区间和排名拒判规则。预测的是质量代理分数，依赖分布漂移条件，不能替代任务通过率或工作流覆盖率。

42. [OpenComputer: Verifiable Software Worlds for Computer-Use Agents](https://arxiv.org/html/2605.19769v1)  
   L1 · Jinbiao Wei 等 · University of Pennsylvania、UNC Chapel Hill · §3、§5图3及表4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.19769)  
   用应用状态检查器验证桌面操作。450个校准任务中定位76个检查器侧问题，三轮预算内修复68个。另在120条人评轨迹上程序与人工一致113条，模型裁判95条；一致率未覆盖所有合法绕行和瞬态违规。

43. [When Context Hurts: The Crossover Effect of Knowledge Transfer on Multi-Agent Design Exploration](https://arxiv.org/html/2605.04361v1)  
   L1 · Saranyan Vigraham · Meta · §3–5 · 预印本 · [版本记录](https://arxiv.org/abs/2605.04361)  
   在十项软件设计任务中改变七种上下文条件，共运行2700余次。同类材料可能改善或抑制探索，部分无关材料也有效。设计空间覆盖不同于功能正确性，跨任务相关性受样本数约束。

44. [Constraint decay: The Fragility of LLM Agents in Backend Code Generation](https://arxiv.org/html/2605.06445v1)  
   L1 · Francesco Dente 等 · EURECOM · §3–5表2 · 预印本 · [版本记录](https://arxiv.org/abs/2605.06445)  
   在八类后端框架固定接口合同，对80项新建和20项功能实现任务分开测功能与结构约束。能够识别功能达标但结构违规的交付；未凭产物断定具体失败步骤。

45. [Skill Drift Is Contract Violation: Proactive Maintenance for LLM Agent Skill Libraries](https://arxiv.org/html/2605.10990v1)  
   L1 · Linfeng Fan 等 · Renmin University · §3–5、已知漂移与在线检查 · 预印本 · [版本记录](https://arxiv.org/abs/2605.10990)  
   从技能文本提取有实际约束作用的环境契约，以880对DriftBench样本和49个真实技能核查。最强配置在已知漂移上精确率100%、召回率76%。高精度仍会漏检，发现漂移也不保证修复。

46. [It's Not the Size: Harness Design Determines Operational Stability in Small Language Models](https://arxiv.org/abs/2605.12129)  
   L2 · Yong-eun Cho · KailosLab · 摘要及PDF题头 · 预印本 · [版本记录](https://arxiv.org/abs/2605.12129)  
   比较三个小模型在原始提示、轻量封装、四阶段流水线中的任务成功与有效成功。仅24题，部分结果分母另限任务子集。不能将差异归因给单一步骤。

47. [ContractBench: Can LLM Agents Preserve Observation Contracts?](https://arxiv.org/html/2605.17281v1)  
   L1 · Jicheng Wang 等 · UC Davis · §3–4 · 预印本 · 作者标注 NeurIPS 2026 · [版本记录](https://arxiv.org/abs/2605.17281)  
   对33个双轴任务分别检查中间观察值的时效与完整性，区分使用过期事实和传递时改变内容。可检验记忆到动作的一致性；显式契约不能覆盖隐含业务规则。

48. [ProcBench: Evaluating Process-Level Defects and Control Preservation in LLM Coding Agents](https://arxiv.org/html/2605.20251v1)  
   L1 · Jiawei He 等 · Amap、Alibaba · §3–5表1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.20251)  
   后续题名为 ProcCtrlBench: Evaluating Process-Level Defects and Control Preservation in LLM Coding Agents。规范化轨迹并定义过程缺陷与控制保持指标，使用200条标注轨迹校准，应用于三个编码基准。部分缺陷在日志中不可见，缺少事件不能直接记为未违规。

49. [SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents](https://arxiv.org/html/2605.21384v1)  
   L1 · Bingchen Zhao 等 · Weco AI · 规格与隐留测试、§3 · 预印本 · [版本记录](https://arxiv.org/abs/2605.21384)  
   在30个系统编程任务中将可见功能测试和隐藏组合测试分开，检验通过公开用例后是否仍满足组合需求。隐藏用例失败也可能源于规格歧义，不能据此断定主观意图。

50. [RepoMirage: Probing Repository Context Reasoning in Code Agents with Perturbations](https://arxiv.org/html/2605.26177v1)  
   L1 · Hanyu Li 等 · Tsinghua University · §3、扰动与扩展任务 · 预印本 · [版本记录](https://arxiv.org/abs/2605.26177)  
   对既有仓库施加三类保持语义的结构扰动，检查代理跨文件寻找上下文的能力。扩展任务同时改变难度，不把扩展前后分差解释为单因素效应。

51. [TrajAudit: Automated Failure Diagnosis for Agentic Coding Systems](https://arxiv.org/html/2605.26563v1)  
   L1 · Minxing Wang 等 · Singapore Management University · §3–5 · 预印本 · [版本记录](https://arxiv.org/abs/2605.26563)  
   以RootSE的93个软件维护失败案例检验轨迹过滤和调查式诊断。压缩冗余有助长轨定位，过滤也可能移除真正根因；仅有失败样本无法估算日常误报率。

52. [Benchmarks are Not Enough: RAMP for Runtime Assessing of Agentic Models in Production Systems](https://arxiv.org/html/2605.27492v1)  
   L1 · Yipeng Ouyang 等 · Sun Yat-sen University · §3–4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.27492)  
   在持续依赖的开发链上对15个模型开展运行评估，观察从起点连续完成任务的能力。前序失误会截断后续机会，需要区分未到达与已经失败。

53. [How Coding Agents Fail Their Users: A Large-Scale Analysis of Developer-Agent Misalignment in 20,574 Real-World Sessions](https://arxiv.org/html/2605.29442v1)  
   L1 · Ningzhi Tang 等 · University of Notre Dame · §3–5 · [EMNLP 2026 2026-10](https://aclanthology.org/2026.emnlp-main.1011/) · [版本记录](https://arxiv.org/abs/2605.29442)  
   在1639个仓库的20574个编码会话中，以开发者明确纠正为可观察事件，标注失配类型、成因、代价和解决状态。无人反馈、直接放弃和无声错误会漏记。

54. [Shepherd: A Runtime Substrate Empowering Meta-Agents with a Formalized Execution Trace](https://arxiv.org/html/2605.10913v1)  
   L1 · Simon Yu 等 · Northeastern University、Stanford · §3–4 · 预印本 · [版本记录](https://arxiv.org/abs/2605.10913)  
   后续题名为 Shepherd: Enabling Programmable Meta-Agents via Reversible Agentic Execution Traces。将代理动作、工具交互与环境变更记为事件，支持执行分叉和回放，比较进程与文件系统复制开销。分叉更快及缓存复用不能证明外部状态一致。

55. [PROTEA: Offline Evaluation and Iterative Refinement for Multi-Agent LLM Workflows](https://arxiv.org/html/2605.18032v1)  
   L1 · Kazuki Kawamura 等 · Sony Group · §3–4 · [ACL 2026 System Demonstrations 2026-07](https://aclanthology.org/2026.acl-demo.3/) · [版本记录](https://arxiv.org/abs/2605.18032)  
   用离线轨迹定位工作流节点并迭代提示，在文档检查和推荐两个流程上对照，另有六名开发者的形成性研究。需要留出新任务检验是否适应了已知样例。

56. [Library Drift: Diagnosing and Fixing a Silent Failure Mode in Self-Evolving LLM Skill Libraries](https://arxiv.org/html/2605.19576v1)  
   L1 · Xing Zhang 等 · AWS · §3–5 · 预印本 · 作者标注 ICML 2026 FAGEN Workshop · [版本记录](https://arxiv.org/abs/2605.19576)  
   技能库自演化时记录技能贡献、选择和淘汰，以禁用注入及过早淘汰等对照诊断库内漂移。难例子集与路由策略影响结果，不等价于外部接口变更。

57. [Insights Generator: Systematic Corpus-Level Trace Diagnostics for LLM Agents](https://arxiv.org/html/2605.21347v1)  
   L1 · Akshay Manglik 等 · Scale AI · §3–5表1 · 预印本 · [版本记录](https://arxiv.org/abs/2605.21347)  
   将批量轨迹中的反复行为归纳为带证据的诊断报告，比较报告覆盖和后续框架修订效果。聚类真值与裁判选择影响覆盖，后版统计基线不回填初版。

58. [SynAE: A Framework for Measuring the Quality of Synthetic Data for Tool-Calling Agent Evaluations](https://arxiv.org/html/2605.22564v1)  
   L1 · Shuaiqi Wang 等 · Carnegie Mellon University · §3–4表2 · 预印本 · [版本记录](https://arxiv.org/abs/2605.22564)  
   对多轮工具测试合成数据分开检验有效性、保真度和多样性，覆盖指令、工具、输出与下游评价。单项分布接近仍可能遗漏罕见高损失场景。

59. [ContextEcho: A Benchmark for Persona Drift in Long Agentic-Coding Sessions](https://arxiv.org/html/2605.24279v1)  
   L1 · Xianzhong Ding 等 · Accenture · §3、表3 · 预印本 · [版本记录](https://arxiv.org/abs/2605.24279)  
   在长编码会话快照上分叉执行25个身份探针，分离探测与主会话，比较裁判和无裁判测量。人格表述变化不能直接推出任务失效或未授权行动。

60. [AndroidDaily: A Verifiable Benchmark for Mobile GUI Agents on Real-World Closed-Source Applications](https://arxiv.org/html/2605.27761v1)  
   L1 · Yifan Sui 等 · BUPT、StepFun · §3–5 · 预印本 · [版本记录](https://arxiv.org/abs/2605.27761)  
   用350项任务、94个安卓应用评估闭源环境，按操作义务、结果质量和禁止条件检查视觉轨迹。界面可见证据不能替代后台写入真值。

61. [How Consistent Are LLM Agents? Measuring Behavioral Reproducibility in Multi-Step Tool-Calling Pipelines](https://arxiv.org/html/2605.28840v1)  
   L1 · Abel Yagubyan · 独立研究者 · §3–4及重复运行结果 · 预印本 · [版本记录](https://arxiv.org/abs/2605.28840)  
   用19项工具任务比较重复调用中的工具顺序和参数变化。顺序稳定仍可能伴随不同参数和副作用，不依赖标准答案的稳定性指标不能取代正确性。

### 检索覆盖与限制

按 UTC 首次可核实公开月份归属。检索覆盖 arXiv、OpenReview、软件工程和机器学习会议及研究机构公开材料。对 arXiv 软件工程分类五月列表的 652 个编号逐页核对，结合题名和范围新增 43 条详细筛选。其他来源未全部翻页，不能计算完整召回率。

121 条详细记录中纳入 61 篇、外围索引 46 篇、排除 12 篇、日期待核 2 篇。按无版本 arXiv 编号、已知 DOI、题名及作者核对。AgentSuite 和 llmmas-otel 未能确定论文首公开月。2604.28093、2604.28049 按公告排程推算属五月外围，2605.30434、2605.30777 的常规公告推算落在六月，均未进入五月正式分母。

两篇已撤稿论文 [AuditRepairBench](https://arxiv.org/abs/2605.04624v2) 和 [An Executable Benchmarking Suite for Tool-Using Agents](https://arxiv.org/abs/2605.11030v2) 均已排除。[7] 的[初版摘要](https://arxiv.org/abs/2605.16626v1)与[初版 PDF](https://arxiv.org/pdf/2605.16626v1)对同一条件给出不同数字，本期仅保留定性观察。检索及版本核查截至 2026 年 12 月 20 日，未独立复现实验。

[冻结筛选记录](../monthly/2026-05/screening.json) · [检索日志](../monthly/2026-05/search-log.md) · [样本分析](../monthly/2026-05/analysis.md) · [科研机会](../monthly/2026-05/opportunities.md) · [当月数据交接](../monthly/2026-05/handoff.json)
