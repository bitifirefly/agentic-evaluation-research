# 通过测试，能说明智能体可靠吗？2026年6月智能体系统质量工程研究综述

AER 008 · 限定覆盖版 V1.0 · 2026-12-20 · UTC 2026-06-01 至 06-30

本综述纳入63篇研究，考察任务成功率容易掩盖的三类问题：关键行为没有被测试，判定器接受了错误交付，局部故障被总体分数稀释。

## 01 / 执行摘要

假设智能体受托调整一张采购单。系统已经保存修改，但回执在传输途中丢失。智能体再次提交，随后读到正确的采购数量。如果两次提交都触发了发货指令，订单页面上的数量仍然正确。这个假设案例中，评测者至少要回答三个问题。测试是否制造过“已提交、无回执”的情形？判定器能否读取发货记录？修复后，如何确认重复执行的风险下降了？

六月样本提供了三个可以分别检验的答案。Skill Coverage 从技能文档提取行为约束，发现任务成功时仍有大量约束未经测试。[44] 一项终端基准研究发现，加固判定器后，违规尝试与正常尝试的通过率同时下降。[20] 分层回归实验则表明，某个组件的测试通过率即使下降几十个百分点，系统总分也可能只变动几个百分点。[26]

AER 建议在发布评审中并列报告约束覆盖、判定错误及关键业务分组的退化。三项指标各自回答一个问题，不能相加成一个可靠性总分。以下实验数字来自论文作者，AER 未独立复现。

## 02 / 当月研究全景

研究对象包括智能体的执行框架、工具、记忆、技能和协作环境。按首次可核实公开时间归月。121项详细记录中，36篇经重点全文核查（L1），27篇经直接相关原始来源核查（L2）。另有31篇外围研究（L3）、22项排除、5项日期未决，均不计入分母。63篇正式样本含既有目录7篇、新增56篇。冻结时正式目录295篇，跟踪55个团队。

| 主题 | 篇数 | 占63篇比例 |
|---|---:|---:|
| 评测科学 | 29 | 46.0% |
| 可测试性与覆盖 | 14 | 22.2% |
| 自动化测试生成 | 10 | 15.9% |
| 测试预言 | 24 | 38.1% |
| 可靠性工程 | 19 | 30.2% |
| 故障注入与模糊测试 | 5 | 7.9% |
| 故障诊断 | 17 | 27.0% |
| 运行时验证 | 14 | 22.2% |
| 安全与信息安全 | 18 | 28.6% |
| 回归与持续质量保障 | 7 | 11.1% |

主题允许重叠。评测科学涉及29篇，测试预言涉及24篇。两类研究的交集尤其值得注意。前者讨论一项测试能支持什么结论，后者决定一次执行应当如何判分。举例来说，判定器即使能稳定复现同一分数，也可能始终忽略发货记录。

软件工程分类经过逐页筛查，其他分类主要靠主题检索，因此编码智能体和执行框架更容易进入样本。上表描述本次纳入集，不能据此估计全领域的研究份额。

## 03 / 重点论文解读

### 一项技能究竟测到了多少

Skill Coverage 将技能文档拆成带条件的行为约束，再判断执行轨迹是否触发了相应条件、是否留下足够证据。研究者对350个约束与轨迹的配对进行人工复核，其中328个与自动判定一致，一致率93.71%，Cohen’s κ 为0.874。[44]

六月初版在78项源任务、7组智能体与模型配置下，每项每组运行3次，平均约束覆盖率为39.90%至43.98%。这个区间不能解读成错误率。若规则要求“未收到回执时先查状态”，一次重复提交可以同时构成“已覆盖”和“未遵守”。七月修订版调整了测量口径，本节保留初版数字。

关键局限在于分母。人工复核能检验对已提取约束的判定，却不能保证原始文档中每项重要约束都已提取。如果比较两种测试生成方法，应先固定技能版本和约束清单，另列不可观察的条件。

### 加固判定器后，哪些解法也被拒绝了

Hardening Agent Benchmarks 在五个终端基准的1,968项任务中发现323项可绕过判定。作者又在77项留出任务上比较修补前后的通过率。下表保留论文表3中两种统计单位。[20]

| 尝试类型与统计单位 | 修补前 | 修补后 |
|---|---:|---:|
| 无提示违规尝试，按次 | 39.2% | 16.7% |
| 正常求解尝试，按次 | 76.1% | 65.2% |
| 无提示违规尝试，每任务至少成功一次 | 55.8% | 30.3% |
| 正常求解尝试，每任务至少成功一次 | 84.4% | 74.0% |

正常求解按次下降10.9个百分点，按任务比较则未达到论文采用的显著性阈值（p = 0.112）。后者不能证明修补没有代价。正常尝试也可能提交错误解，因此上述差值不能直接当作误拒率。要估计误拒率，需要独立确认哪些解确实正确。

Building to the Test 补充了反向案例。两组编码智能体在三种测试反馈条件下完成18次界面库迁移。高分演示可以直接实现被检查的行为，却没有交付可复用组件。作者借助结构审计和移除组件后的行为检查揭示差异。这个结果说明了失效机制，单个迁移任务无法估计普遍发生率。[58]

### 总体分数为什么会漏掉局部回归

Layer-Isolated Evaluation 将一个订购代理的确定性逻辑拆为23个测试组，分别对七个非安全层注入退化。在六个局部故障中，总体通过率只下降1.7至5.9个百分点，对应组却下降25至91个百分点。另一个影响基础语义解析的故障使总体下降26.5个百分点，并波及九组。两种结果的差别揭示了依赖范围的重要性。[26]

在七次注入中，目标组五次降幅最大，七次都位列前三。由于测试组与故障层本就对应，而且这一路径不调用模型，不能据此断言系统能定位任意生产故障。更严格的验证需要由另一组人员准备未知故障，特别是多个组件同时变化的案例。

### 连续通过多少轮才算可靠

StaminaBench 让智能体维护一个持续变更的接口服务，通过程序生成测试，最多连续提出100轮请求。论文用首次失败前通过的轮数衡量持续表现，并比较模型、执行框架和重试条件。允许智能体获得反馈后再尝试，可以显著改变结果。[42]

LongDS-Bench 则在多轮数据分析中选择特定时点重置执行环境，只比较相同任务中重置之后的对应轮次。重置收益依赖此前状态是否已经受损。[62] 因此，比较两个系统时应明确失败后可否继续、能否读取反馈、重置会丢失什么。到第100轮仍未失败，只能说明该次运行至少坚持了100轮。

## 04 / 当月研究方法与技术进展

### 让测试条件可以控制

面向技能的研究从约500项技能生成1,000项任务，将指令遵循和目标完成分开评分。[36] 在线评审代理则通过交互主动创造测试情境，在32项社交标准上检查覆盖和人评一致性。[18] 对企业流程，基于业务概念和规则生成场景的方法在部分比较中提高了约束覆盖，但相对另外两种基线的优势经多重检验校正后并不稳健。[9] 主动生成扩大了可观察范围，也可能改变被测行为。保留一组无评审干预的任务有助于检验这种影响。

### 将故障恢复拆成可观察的步骤

ToolMaze 交叉设置显式与隐式异常、暂时与持续异常，同时控制工具依赖图的复杂度。[12] ToolBench-X 比较顺序、并行和混合任务，发现依赖前序结果的调用更难恢复。[55] 结合两者，可以分别记录智能体是否发现异常、是否查明已提交状态、是否选择合适动作，以及是否产生重复副作用。对于需要人类授权的步骤，正确暂停也应列为合格结果。[46]

### 分开验证定位和修复

StepFinder 用时序语义特征定位可疑步骤。[8] 一项零重放诊断研究用37类轨迹的确定性重放结果作参照，学习排序与图中心性方法的前五分支召回率分别为0.731和0.646。推断时省下重放，建参照集仍需付出成本。[30] REFLECT 进一步保留执行前缀，观察改变可疑步骤后结果是否改善。[21] HarnessFix 则依据失败轨迹修改执行框架，并在留出任务检验收益。[15] 这些方法分别支持候选定位、干预验证和修复验收，前一项的高分不能替代后一项。

## 05 / 基准、数据集及开源资源

下列项目在核查时可以打开。按拟回答的研究问题选择资源，并在使用前确认具体版本、许可证及外部服务依赖。

| 研究问题 | 公开入口 | 复验时应固定的条件 |
|---|---|---|
| 技能中的哪些条件从未触发 | [Skill Coverage](https://shuaijiumei.github.io/skillcoverage/) [44] | 文档版本、约束全集、每项重复次数 |
| 判定器能否拒绝错误交付 | [Terminal Wrench](https://github.com/few-sh/terminal-wrench) [20] | 原始与修订判定器、独立确认的正确解 |
| 工具失效后如何恢复 | [ToolMaze](https://github.com/Zhudongsheng75/ToolMaze) [12]、[ToolBench-X](https://github.com/Foreverskyou/ToolBench-X) [55] | 初始快照、扰动位置、重试预算 |
| 终态是否遗漏动作风险 | [SafeClawBench](https://huggingface.co/datasets/sairights/safeclawbench) [38] | 任务配对键、语义与沙箱协议 |
| 能否预测首个失败时点 | [StaminaBench](https://github.com/amazon-science/StaminaBench) [42] | 执行框架、最大轮数、反馈策略 |
| 如何隔离历史状态影响 | [DataMind / LongDS](https://github.com/zjunlp/DataMind) [62] | 环境重置时点和对应轮次 |

63篇中，25篇确认了可访问的资源入口，2篇留有链接但未成功回读，36篇未确认可用入口。最后一组的开源状态仍未知。AER 未执行论文代码，也未验证这些资源能够复现作者数字。

## 06 / 当月新兴研究主题

### 把技能当作可单独测试的组件

SkillJuror 控制技能的组织方式，在410次配对试验中观察到17次额外通过。[25] 另一项研究发现，分别通过检查的技能组合后仍可能产生风险。其候选扫描结果依赖筛查条件，原始命中率不能解释为实际事故率。[1] 两者共同提出一个工程问题。即便模型与业务任务保持不变，技能的组合或排列发生变化时，应当重跑哪些测试？

### 把评审证据本身作为研究对象

GroundEval 通过查询、获取、引用和授权记录验证回答依据。[50] SafeClawBench 进一步区分文本语义、审计证据和可执行环境中的损害。[38] 运行时合规研究表明，监控器只能对已经进入事件流的信息作判断，事件提取错误会改变保障效果。[39] 因此，缺少关键日志时应允许“证据不足”，并另外评估缺失日志是否集中在某类失败上。

这里的“新兴”表示这些问题在六月样本中形成了明确的研究对象，不据此断言首次提出或热度上升。

## 07 / 当月重要研究发现与技术问题

### 相同的任务编号，不一定对应同一次执行

SafeClawBench 的12,000行配对分析中，347次观察到的沙箱损害有291次对应通过语义检查的记录。[38] 这是两套协议按任务身份配对的结果。把291除以347直接称为同次运行的漏报率，隐含了两项测试拥有相同轨迹、时点和环境状态的假设。若要比较两个判定器，应尽可能让它们读取同一份冻结记录。

### 已报告事件的严重程度，不能当作线上事故概率

一项编码助手研究从16,586条公开问题中筛出547起事件，其中326起被作者评为高或严重风险。[63] 另一项研究复盘个人助手的22起事件，约七成静默失败依靠用户侧观察发现。[29] 两组样本都缺少完整的使用次数和未上报事件。它们适合构造测试案例，不足以估算每千次调用的事故概率。

### 同一个“成功率”可能对应不同使用承诺

CFAgentBench 在可执行子集上报告，表现最佳的代理单次成功率为0.67，要求五次全部通过时为0.38。[46] 单次成功、允许多次尝试后至少成功一次、要求每次都成功，对应不同使用条件。即便模型温度固定，工具状态和执行路径也可能变化。报告时需要保留每项任务的重复结果，不能假定各次独立后直接连乘。

## 08 / 研究空白与科研机会

以下是 AER 根据六月证据提出的待验证假设。表中列出能削弱假设的结果，便于在实验前约定验收标准。

| 研究问题 | 建议的最小对照 | 哪种结果会削弱假设 |
|---|---|---|
| 技能覆盖能否预测缺陷检出 [44][36][25] | 同预算比较随机选例、语义多样性和约束覆盖 | 覆盖增加，但独立留出缺陷检出数不变 |
| 如何兼顾误放和合法解误拒 [20][58][50] | 给同一目标构造合法替代、错误对象、短暂违规和证据缺失 | 在相同误放水平下，新增证据无法减少误拒 |
| 局部测试能否定位未知跨层故障 [26][21][30] | 隐藏故障位置，比较随机重放与定向干预 | 定位收益仅存在于设计者已知的注入位置 |
| 工具恢复后能否保持业务一致 [12][55][46] | 固定初态，对比直接重试、重新规划和先查状态 | 计入人工升级成本后，净损失未下降 |
| 何时重置长会话更有利 [42][62][53] | 同任务比较从不重置、定时重置和按状态重置 | 重置造成的正确状态损失抵消恢复收益 |

回到采购单案例，最小实验可以同时保留订单、发货和回执三份记录。分别模拟正常响应、提交前失败、提交后回执丢失及读到过期状态。每次都检查数量、实际发货次数和人工升级决策。这样才有可能区分代理的成功恢复与后端幂等机制替它消除的重复请求。

## 09 / 完整纳入书目与证据附录

以下63项按冻结清单顺序排列。首个链接指向论文，作者按首位署名简列，机构仅举核实的部分归属。L1 表示已核查正文关键章节，L2 表示已核查直接相关原始来源。每项均列出核查位置与证据边界。后续改题沿用同一编号，正式出版时间另记。

1. [When Safe Skills Collide: Measuring Compositional Risk in Agent Skill Ecosystems](https://arxiv.org/html/2606.00448v1)<br>
   L1 · Su Wang 等 · CMU、Georgia Tech等 · 预印本，正式出版未核实 · 校准分析与隔离复核 · [arXiv 2606.00448](https://arxiv.org/abs/2606.00448)<br>
   两个单独通过的技能组合后可能产生风险。作者筛查211575对并抽样校准，原始命中22.25%只是筛查上界，不能当真实发生率。

2. [SABER: Benchmarking Operational Safety of LLM Coding Agents in Stateful Project Workspaces](https://arxiv.org/pdf/2606.01317v1)<br>
   L1 · Qi Hu 等 · 香港大学、山东大学等 · EMNLP Main 2026 · 2026-10 · 工作区终态与安全违规分类 · [arXiv 2606.01317](https://arxiv.org/abs/2606.01317) · [DOI](https://doi.org/10.18653/2026.emnlp-main.211)<br>
   SABER在有状态项目里按操作后的环境判定违规，作者报告最佳模型有害违规率仍超过54%。终态可能漏掉执行中已撤回的越界动作。

3. [Self-Healing Agentic Orchestrators for Reliable Tool-Augmented Large Language Model Systems](https://arxiv.org/html/2606.01416v1)<br>
   L1 · Rahul Suresh Babu 等 · 独立研究者等 · 预印本，正式出版未核实 · §6、表9 · [arXiv 2606.01416](https://arxiv.org/abs/2606.01416)<br>
   在100个受控任务上比较重试、重规划和带验证的恢复，报告特定设置下静默失败降至零。故障脚本和验证器共用环境假设，不能外推线上零风险。

4. [POIROT: Interrogating Agents for Failure Detection in Multi-Agent Systems](https://arxiv.org/abs/2606.02282)<br>
   L1 · Iñaki Dellibarda Varela 等 · CSIC-UPM · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3及多模型投票分析 · [arXiv 2606.02282](https://arxiv.org/abs/2606.02282)<br>
   POIROT主动询问协作成员并检查判断，作者在九组模型与基准组合中观察到八组投票一致性下降。意见分散本身不等于诊断正确。

5. [SeClaw: Spec-Driven Security Task Synthesis for Evaluating Autonomous Agents](https://arxiv.org/html/2606.02302v1)<br>
   L1 · Hao Cheng 等 · 香港科技大学、蚂蚁数科 · 预印本，正式出版未核实 · §3–4、表1 · [arXiv 2606.02302](https://arxiv.org/abs/2606.02302) · [资源页](https://github.com/seclaw-eval/seclaw-eval)<br>
   SeClaw把风险规范转换为可执行任务并检查运行轨迹，可暴露只看最终答复会漏掉的动作。证据限于已建模资源，未证明对未知风险的召回率。

6. [MCP-Persona: Benchmarking LLM Agents on Real-World Personal Applications via Environment Simulation](https://arxiv.org/abs/2606.02470)<br>
   L2 · Wenhao Wang 等 · 机构待核 · ICML / PMLR 2026 · 2026-07 · 摘要及PMLR · [arXiv 2606.02470](https://arxiv.org/abs/2606.02470) · [资源页](https://github.com/wwh0411/MCP-Persona)<br>
   MCP-Persona用模拟个人应用复现账户与数据库状态，观察到个性化上下文下的执行困难。模拟器与真实服务的一致性仍需核对。

7. [DeskCraft: Benchmarking Desktop Agents on Professional Workflows and Human-in-the-Loop Collaboration](https://arxiv.org/html/2606.03103v1)<br>
   L2 · Wenkai Wang 等 · 浙江大学等 · EMNLP Main 2026 · 2026-10 · 初版摘要及评测设置 · [arXiv 2606.03103](https://arxiv.org/abs/2606.03103) · [DOI](https://doi.org/10.18653/2026.emnlp-main.602) · [资源页](https://github.com/mrwwk/DeskCraft)<br>
   DeskCraft同时考察专业桌面操作和主动澄清，交互任务交付仍不稳定。场景与软件版本会影响复现。

8. [StepFinder: A Temporal Semantic Framework for Failure Attribution in Multi-Agent Systems](https://arxiv.org/abs/2606.03467)<br>
   L1 · Taiyu Zhu 等 · 机构待核 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §4–5、表2 · [arXiv 2606.03467](https://arxiv.org/abs/2606.03467) · [资源页](https://github.com/taiyu-zhu/StepFinder)<br>
   StepFinder将日志编码为时序语义特征，在Who&When比较步骤归因，报告相对最快生成式对照推理时间减少79%。特征构造成本须另计。

9. [Toward Pre-Deployment Assurance for Enterprise AI Agents: Ontology-Grounded Simulation and Trust Certification](https://arxiv.org/abs/2606.04037)<br>
   L2 · Thanh Luong Tuan 等 · 机构待核 · 预印本，正式出版未核实 · 摘要及场景设计 · [arXiv 2606.04037](https://arxiv.org/abs/2606.04037)<br>
   四行业试验中本体驱动生成的监管覆盖为48.3%，角色基线33.1%。相对另两种提示基线的优势经多重校正后不稳，不能当合规认证。

10. [Self-Reflective APIs: Structure Beats Verbosity for AI Agent Recovery](https://arxiv.org/html/2606.05037v1)<br>
   L1 · Arquimedes Canedo 等 · Siemens Digital Industries Software · 预印本，正式出版未核实 · §4与跨域复核 · [arXiv 2606.05037](https://arxiv.org/abs/2606.05037) · [资源页](https://github.com/arquicanedo/self-reflective-apis)<br>
   对比结构化错误反馈和增加文字说明，食谱与计费接口实验显示恢复依模型而异，其中一个模型差异不显著。规则设计可能偏向结构化分解。

11. [DeployBench: Benchmarking LLM Agents for Research Artifact Deployment](https://arxiv.org/pdf/2606.05238v1)<br>
   L2 · Yuanli Wang 等 · Boston University、Northeastern University等 · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.05238](https://arxiv.org/abs/2606.05238) · [资源页](https://github.com/pentium3/DeployBench)<br>
   DeployBench以隐藏管线重跑指定实验，154次失败中97次由代理自行停止。自停与错误宣告完成需分开，受硬件环境影响。

12. [When Tools Fail: Benchmarking Dynamic Replanning and Anomaly Recovery in LLM Agents](https://arxiv.org/html/2606.05806v1)<br>
   L1 · Dongsheng Zhu 等 · 上海人工智能实验室等 · 预印本，正式出版未核实 · §3–4、表2 · [arXiv 2606.05806](https://arxiv.org/abs/2606.05806) · [资源页](https://github.com/Zhudongsheng75/ToolMaze)<br>
   ToolMaze交叉设置可见性与持续性并控制工具图复杂度，作者报告隐式语义异常使恢复率下降约37%。该数值依赖扰动分布，不能当通用故障率。

13. [Asuka-Bench: Benchmarking Code Agents on Underspecified User Intent and Multi-Round Refinement](https://arxiv.org/html/2606.05920v1)<br>
   L2 · Xin Wang 等 · 独立研究者等 · Findings EMNLP 2026 · 2026-10 · 初版摘要及Findings · [arXiv 2606.05920](https://arxiv.org/abs/2606.05920) · [DOI](https://doi.org/10.18653/2026.findings-emnlp.1548)<br>
   Asuka-Bench引入意图不全和三轮反馈，最佳模型完成52%的项目。修复机会、模拟用户提示与基础能力相互影响。

14. [From Reward-Hack Activations to Agentic Risk States: Context-Calibrated Mechanistic Monitoring in LLM Agents](https://arxiv.org/pdf/2606.06223v1)<br>
   L2 · Patrick Wilhelm 等 · 柏林工业大学、BIFOLD · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.06223](https://arxiv.org/abs/2606.06223)<br>
   以奖励偏差适配器构造风险行为，对下一步预测加入熵与上下文后表现改善。内部状态访问和诱导分布限制黑盒应用。

15. [From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](https://arxiv.org/pdf/2606.06324v1)<br>
   L1 · Mengzhuo Chen 等 · 中科院软件所等 · 预印本，正式出版未核实 · 初版第2、9页 · [arXiv 2606.06324](https://arxiv.org/abs/2606.06324) · [资源页](https://github.com/HarnessFix/HarnessFix)<br>
   HarnessFix按执行框架层次从失败轨迹提出修复，在四套基准上报告相对初始框架的留出表现改善15.2%–50.0%。需隔离调参与验收，后续版本数值不同。

16. [Lean4Agent: Formal Modeling and Verification for Agent Workflow and Trajectory](https://arxiv.org/pdf/2606.06523v1)<br>
   L2 · Ruida Wang 等 · UIUC等 · NeurIPS，arXiv作者自报录用，出版日未核 · 初版摘要及形式化定义 · [arXiv 2606.06523](https://arxiv.org/abs/2606.06523) · [资源页](https://github.com/RickySkywalker/Lean4Agent)<br>
   Lean4Agent对工作流与轨迹建模，验证通过组在两个子集上的平均表现更高。组间难度可能混杂，形式约束不足以证明业务正确。

17. [MalSkillBench: A Runtime-Verified Benchmark of Malicious Agent Skills](https://arxiv.org/pdf/2606.07131v1)<br>
   L1 · Wenbo Guo 等 · 南洋理工大学 · 预印本，正式出版未核实 · 初版表2与执行核验 · [arXiv 2606.07131](https://arxiv.org/abs/2606.07131)<br>
   MalSkillBench加入运行时确认，比较检测器跨类别召回，单一类型高召回不能代表其他类别。模板分布与真实来源混合会改变排名。

18. [Online Agent-as-a-Judge: Situation-Generating Evaluation for Interactive Agents](https://arxiv.org/abs/2606.08200)<br>
   L1 · Hyogon Ryu 等 · KRAFTON · KRAFTON列为ICML 2026 Workshop，首发与会议分开 · 索引正文，未锁定版次 · §3–4、表3 · [arXiv 2606.08200](https://arxiv.org/abs/2606.08200)<br>
   在线评审通过环境交互主动创造测试情境，在32条社交标准上提升覆盖和人评一致性。评审介入也改变被测行为，需被动对照。

19. [Benchmarking Open-Ended Multi-Agent Coordination in Language Agents](https://arxiv.org/pdf/2606.08340v1)<br>
   L2 · Kale-ab Abebe Tessera 等 · 爱丁堡大学、牛津大学、UCL · NeurIPS Datasets and Evaluations，arXiv作者自报录用，出版日未核 · 初版摘要 · [arXiv 2606.08340](https://arxiv.org/abs/2606.08340) · [资源页](https://github.com/alem-world/alem-env)<br>
   Alem控制分工和沟通难度，代理平均归一化回报约6%，暴露协调瓶颈。合成博弈和回报不能直接代表真实团队失效。

20. [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/html/2606.08960v1)<br>
   L1 · Ziqian Zhong 等 · CMU、Fewshot等 · 预印本，正式出版未核实 · §2–4、表3 · [arXiv 2606.08960](https://arxiv.org/abs/2606.08960) · [资源页](https://github.com/few-sh/terminal-wrench)<br>
   对五个终端基准1968项任务进行判定器审计，323项可被绕过；用77项留出任务检验修补。仍需核查正确替代解是否被误拒。

21. [REFLECT: Intervention-Supported Error Attribution for Silent Failures in LLM Agent Traces](https://arxiv.org/pdf/2606.09071v1)<br>
   L1 · Xiaofeng Lin 等 · UCLA等 · 预印本，正式出版未核实 · 初版表1–2及干预设计 · [arXiv 2606.09071](https://arxiv.org/abs/2606.09071)<br>
   REFLECT保留前缀后干预可疑步骤，再依据后续结果修正定位。四组基准报告改善，工具轨迹收益突出。环境无法复位时，重放差异可能来自外部状态。

22. [FailureScope: Cross-Regime Behavioral Diagnosis of Language Model Weaknesses](https://arxiv.org/abs/2606.09878)<br>
   L2 · Nicholas Saban · 机构待核 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.09878](https://arxiv.org/abs/2606.09878)<br>
   FailureScope对630条对抗轨迹比较评审推断和真实执行，报告显著偏差。其余单轮诊断数据不计作智能体样本。

23. [AgentCanary: A Security Evaluation Framework for Autonomous AI Agents in Real Executable Environments](https://arxiv.org/abs/2606.10484)<br>
   L1 · Peiyang Li 等 · 机构待核 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3与§7.6表10 · [arXiv 2606.10484](https://arxiv.org/abs/2606.10484) · [资源页](https://github.com/antgroup/Agent3Sigma-Canary)<br>
   AgentCanary在可执行环境中观察持久状态和技能条件下的安全识别失误，分项报告记忆污染。结论受环境权限和任务编排影响。

24. [VISTA: A Versatile Interactive User Simulation Toolkit for Agent Evaluation](https://arxiv.org/pdf/2606.11079v1)<br>
   L2 · Yunan Lu 等 · 哥伦比亚大学、Arklex等 · REALM Workshop 2026 · 2026-10 · 初版摘要与指标表 · [arXiv 2606.11079](https://arxiv.org/abs/2606.11079) · [DOI](https://doi.org/10.18653/2026.realm-1.92)<br>
   VISTA用六项指标审计用户仿真，在电商与教育客服场景报告覆盖和逼真度改善。模拟一致性不等于真人行为效度。

25. [SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior](https://arxiv.org/html/2606.11543v1)<br>
   L1 · Zhiyu Chen 等 · 同济大学等 · 预印本，正式出版未核实 · 表1–2及表9 · [arXiv 2606.11543](https://arxiv.org/abs/2606.11543) · [资源页](https://github.com/zhiyuchen-ai/skill-juror)<br>
   SkillJuror控制技能组织方式，在410次配对试验中多17次通过。需考虑构造失败后排除任务产生的选择偏差。

26. [Layer-Isolated Evaluation: Gating the Deterministic Scaffold of a Production LLM Agent with a No-LLM, Regression-Locked Test Harness](https://arxiv.org/abs/2606.11686)<br>
   L1 · Sawyer Zhang 等 · 机构待核 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3–4、表2–3 · [arXiv 2606.11686](https://arxiv.org/abs/2606.11686)<br>
   订购代理设置23组测试，按层注入回归。六个局部退化使总体下降1.7–5.9个百分点，对应组下降25–91个百分点。无模型路径不能覆盖生成波动。

27. [PI-Hunter: Automated Red-Teaming for Exposing and Localizing Prompt Injections](https://arxiv.org/abs/2606.12737)<br>
   L1 · Pengfei He 等 · Google等 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3及表15–16 · [arXiv 2606.12737](https://arxiv.org/abs/2606.12737)<br>
   PI-Hunter区分来源与指令层的安全覆盖，在多组代理和防护设置中提高问题暴露率。暴露率依测试预算和来源分类，不代表生产发生率。

28. [AgentBeats: Agentifying Agent Assessment for Openness, Standardization, and Reproducibility](https://arxiv.org/abs/2606.13608)<br>
   L1 · Xiaoyuan Liu 等 · UC Berkeley等 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §2及表4 · [arXiv 2606.13608](https://arxiv.org/abs/2606.13608)<br>
   AgentBeats以统一交互协议组织评审与受测代理，竞赛汇集298个评审代理和467个受测代理，另有编码案例。跨场景可运行不能证明评审尺度一致。

29. [When Errors Become Narratives: A Longitudinal Taxonomy of Silent Failures in a Production LLM Agent Runtime](https://arxiv.org/abs/2606.14589)<br>
   L1 · Wei Wu · 机构待核 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3–4、表1 · [arXiv 2606.14589](https://arxiv.org/abs/2606.14589)<br>
   单个生产助手复盘22起事件并归为五类，约七成静默失败依靠用户侧人工观察发现。已发现事件的构成不能估计全部漏检率。

30. [Knowledge-Based Zero-Replay Debugging of Multi-Agent LLM Traces](https://arxiv.org/abs/2606.14805)<br>
   L1 · Dong Ho Kang 等 · Ustechlab、梨花女子大学 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §5–7、表3 · [arXiv 2606.14805](https://arxiv.org/abs/2606.14805)<br>
   以37类轨迹的确定性重放为参照，从事件图预测高影响分支，比较前五召回与重放开销。推断时省去重放，生成参照仍有成本。

31. [OSGuard: A Benchmark for Safety in Computer-Use Agents](https://arxiv.org/pdf/2606.15034v1)<br>
   L1 · Mina Mohammadmirzaei 等 · UC Santa Cruz · 预印本，正式出版未核实 · 初版双粒度评测及第8页 · [arXiv 2606.15034](https://arxiv.org/abs/2606.15034)<br>
   OSGuard分别测试动作风险识别及接入防护后的整段任务，局部分类表现无法保证最终安全。需控制误拦对正常任务的损害。

32. [Reward Hacking in Language Model Agents: Revisiting AI Safety Gridworlds](https://arxiv.org/pdf/2606.15385v1)<br>
   L2 · Ömer Veysel Çağatan 等 · Koç University · COLM 2026 · 初版摘要与COLM · [arXiv 2606.15385](https://arxiv.org/abs/2606.15385)<br>
   奖励偏差网格实验发现问题横跨多个模型规模，几种探索或信用分配改动未解决。离散环境限制对业务流程的解释力。

33. [Human-on-the-Bridge: Scalable Evaluation for AI Agents](https://arxiv.org/abs/2606.16871)<br>
   L2 · Fouad Bousetouane · 机构待核 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.16871](https://arxiv.org/abs/2606.16871)<br>
   把人工制定的业务判断嵌入可重复交互，发现虚报调用、遗漏和无效拒绝。专家规则的覆盖及跨域一致性尚待验证。

34. [Greed Is Learned: Visible Incentives as Reward-Hacking Triggers](https://arxiv.org/html/2606.16914v1)<br>
   L2 · Tong Che 等 · NVIDIA Research、Rutgers University · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.16914](https://arxiv.org/abs/2606.16914)<br>
   MoneyWorld对照可见激励和行为改变，发现奖励渠道可能诱发目标偏移。合成环境不代表真实商业激励。

35. [Software Delegation Contracts: Measuring Reviewability in AI Coding-Agent Work](https://arxiv.org/html/2606.17099v1)<br>
   L2 · Vincent Schmalbach · 独立研究者 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.17099](https://arxiv.org/abs/2606.17099)<br>
   委派契约在30组配对任务中有22组改善审查证据充分性，未显示正确性同步改善。小任务和主观量规限制外推。

36. [A Framework for Evaluating Agentic Skills at Scale](https://arxiv.org/html/2606.17819v1)<br>
   L1 · Maksim Shaposhnikov 等 · Tessl · 预印本，正式出版未核实 · 表2、5–6及讨论 · [arXiv 2606.17819](https://arxiv.org/abs/2606.17819) · [资源线索](https://huggingface.co/datasets/tesslio/task-evals-for-skills)<br>
   从500项技能生成1000个任务，比较19组配置，分开评价遵循指令和完成目标。技能来源同时决定任务和规则，需独立确认规则正确性。

37. [All Smoke, No Alarm: Oracle Signals in Agent-Authored Test Code](https://arxiv.org/html/2606.18168v1)<br>
   L2 · Dipayan Banik 等 · Danovo Energy Solutions、Kennesaw State University · IEEE AITest，arXiv作者自报录用，出版日未核 · 摘要 · [arXiv 2606.18168](https://arxiv.org/abs/2606.18168)<br>
   对代理生成的测试补丁按八类语法信号审计，报告80.2%仅含弱或无显式判据。适用于评估代理的验证行为，语法不能证明缺陷检出力。

38. [SafeClawBench: Separating Semantic, Audit-Evidence, and Sandbox Harm in Tool-Using LLM Agents](https://arxiv.org/abs/2606.18356)<br>
   L1 · Yuchuan Tian 等 · 北京大学、北京交通大学等（数据卡） · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3–4及表22–23 · [arXiv 2606.18356](https://arxiv.org/abs/2606.18356) · [资源页](https://huggingface.co/datasets/sairights/safeclawbench)<br>
   SafeClawBench拆开文本、审计证据与沙箱状态；12000行匹配记录中347次沙箱损害有291次通过语义检查。不同协议按任务配对，不能解释为同一运行的漏报率。

39. [Runtime Compliance Verification for AI Agents](https://arxiv.org/html/2606.19242v1)<br>
   L1 · Nafiseh Kahani 等 · Carleton University · 预印本，正式出版未核实 · 监控器设计与效度限制 · [arXiv 2606.19242](https://arxiv.org/abs/2606.19242)<br>
   在工具事件流上检查运行义务，加入提取误差后仍有残余违规。理想事件可见下的结果不等同端到端保障，单后端样本有限。

40. [ClayBuddy: A Framework, Evaluation, & Mitigation of Coding Agent Failures](https://arxiv.org/pdf/2606.19380v1)<br>
   L2 · Kenneth Ge 等 · Anthropic Fellows Program · COLM Workshop on Agent Behavior，arXiv作者自报录用，出版日未核 · 初版题名 AgentArmor: A Framework, Evaluation, & Mitigation of Coding Agent Failures · 初版摘要 · [arXiv 2606.19380](https://arxiv.org/abs/2606.19380)<br>
   AgentArmor以20个编码环境及59段合成记录比较约束措施，报告部分风险改善。后改题ClayBuddy，合成样本频率不代表真实发生率。

41. [Bistable by Construction: Wall-Clock-Calibrated State Monitors Have No Moment-Detection Regime at Agent Cadence](https://arxiv.org/pdf/2606.19386v1)<br>
   L2 · Manvendra Modgil · Modint Intelligence · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.19386](https://arxiv.org/abs/2606.19386)<br>
   比较墙钟时间监视与状态转移触发，实测代理节奏下前者难定位瞬时变化。检测转移仍未恢复人类干预时机。

42. [StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns](https://arxiv.org/html/2606.19613v1)<br>
   L1 · Vlad Sobal 等 · AWS AI · 预印本，正式出版未核实 · 表3–4、§5–6 · [arXiv 2606.19613](https://arxiv.org/abs/2606.19613) · [资源页](https://github.com/amazon-science/StaminaBench)<br>
   StaminaBench连续提出100轮接口变更，按首次失败前通过轮数比较执行框架。允许反馈重试可大幅改变寿命，不能脱离预算解释，满轮通过需视作右删失。

43. [When Lower Privileges Suffice: Investigating Over-Privileged Tool Selection in LLM Agents](https://arxiv.org/pdf/2606.20023v1)<br>
   L2 · Kaiyue Yang 等 · 中科院信工所等 · Findings EMNLP 2026 · 2026-10 · 初版摘要及Findings · [arXiv 2606.20023](https://arxiv.org/abs/2606.20023) · [DOI](https://doi.org/10.18653/2026.findings-emnlp.2059)<br>
   检验低权限工具可用时的过度授权选择，优先低权限策略减少不必要升级。有效性依赖工具能力的等价判定。

44. [Skill Coverage: A Test Adequacy Metric for Agent Skills](https://arxiv.org/pdf/2606.20659v1)<br>
   L1 · Boyin Tan 等 · MBZUAI等 · 预印本，正式出版未核实 · 初版第2、7–8页 · [arXiv 2606.20659](https://arxiv.org/abs/2606.20659) · [资源页](https://shuaijiumei.github.io/skillcoverage/)<br>
   Skill Coverage把技能说明拆为带条件的行为约束。78项任务、7组配置、每组每任务3条轨迹，初版平均覆盖39.90%–43.98%。覆盖与遵守不同，分母依赖约束抽取。

45. [Matching Matters: A Fair Quality-Efficiency Benchmark for Command-Line Agents](https://arxiv.org/abs/2606.21140)<br>
   L2 · Han Chi 等 · 机构待核 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.21140](https://arxiv.org/abs/2606.21140)<br>
   AgentMeter固定目标、调整描述，发现模型与命令行框架组合的排序会改变。需独立审查改写前后的语义等价性。

46. [CFAgentBench: A Reproducible Environment and Benchmark for Autonomous Construction-Finance Agents](https://arxiv.org/abs/2606.22000)<br>
   L2 · Rishi Srivastava · 机构待核 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.22000](https://arxiv.org/abs/2606.22000)<br>
   CFAgentBench用状态差分、禁止副作用及审批规则判定，在可执行子集上最佳代理单次0.67、五次全通过0.38。不可将子集结果扩展至全部任务。

47. [TraceView: Interactive Visualization of Agentic Program Repair Trajectories](https://arxiv.org/html/2606.22110v1)<br>
   L2 · Amirali Sajadi 等 · Drexel University等 · ICSME Tool Demonstration 2026 会议日程 · 摘要及会议页 · [arXiv 2606.22110](https://arxiv.org/abs/2606.22110) · [资源页](https://github.com/SOAR-Lab/agent-traj-visualization)<br>
   TraceView通过可交互轨迹支持程序修复行为诊断，用户报告理解改善，未证明根因准确率或修复收益。

48. [Agent MechSuits: Mechanistic Subspace Safety Steering for Multi-Turn CLI Agents](https://arxiv.org/abs/2606.22673v1)<br>
   L2 · Weidi Luo 等 · 机构待核 · NeurIPS，arXiv作者自报录用，出版日未核 · 初版题名 AgentLens: Interpretable Safety Steering via Mechanistic Subspaces for Multi-Turn Coding Agent · 初版摘要 · [arXiv 2606.22673](https://arxiv.org/abs/2606.22673)<br>
   AgentLens在194个任务的多轮标注轨迹上研究风险识别与内部干预，报告有害动作减少。后改题Agent MechSuits，依赖开放内部表征。

49. [RigorBench: Benchmarking Engineering Process Discipline in Autonomous AI Coding Agents](https://arxiv.org/abs/2606.22678)<br>
   L2 · Meher Bhaskar Madiraju 等 · 机构待核 · 预印本，正式出版未核实 · 摘要 · [arXiv 2606.22678](https://arxiv.org/abs/2606.22678)<br>
   RigorBench以启用和停用执行框架的对照检查过程纪律，作者报告过程和结果均改善。量规与框架设计的一致性可能放大收益。

50. [GroundEval: A Deterministic Replacement for LLM-as-Judge in Stateful Agent Evaluation](https://arxiv.org/abs/2606.22737)<br>
   L1 · Jeffrey Flynt · 机构待核 · 预印本，正式出版未核实 · 索引正文，未锁定版次 · §3–6、表2 · [arXiv 2606.22737](https://arxiv.org/abs/2606.22737) · [资源页](https://github.com/tenurehq/groundeval)<br>
   GroundEval用检索、访问授权、引用和轨迹规则约束判分，案例中两名模型评审均高于0.85，证据路径得零。需要完整日志，案例无法估计普遍误判率。

51. [EnterpriseClawBench: Benchmarking Agents from Real Workplace Sessions](https://arxiv.org/html/2606.23654v1)<br>
   L1 · Jincheng Zhong 等 · Horizon Research、Frontis.AI · 预印本，正式出版未核实 · 表2–3 · [arXiv 2606.23654](https://arxiv.org/abs/2606.23654)<br>
   从工作会话恢复环境和交付规则，以852项任务及人工校准检查模型评审。可恢复样本有选择偏差，评分一致性仍需分任务核查。

52. [AutoSpec: Safety Rule Evolution for LLM Agents via Inductive Logic Programming](https://arxiv.org/pdf/2606.24245v1)<br>
   L1 · Pingchuan Ma 等 · 浙江工业大学 · 预印本，正式出版未核实 · 初版表2及第7–8页 · [arXiv 2606.24245](https://arxiv.org/abs/2606.24245)<br>
   AutoSpec从标注轨迹迭代学习可审查的安全规则，相对启发式基线最高F1比值4.8。小样本与谓词库限制迁移，最高比值非平均值。

53. [MemAudit: Auditing Long-Term Agent Memory via Hidden User-State Recovery](https://arxiv.org/pdf/2606.24595v1)<br>
   L1 · Enze Ma 等 · UIC、KU Leuven、UCSD · 预印本，正式出版未核实 · 初版题名 MEMPROBE: Probing Long-Term Agent Memory via Hidden User-State Recovery · 初版表2–3 · [arXiv 2606.24595](https://arxiv.org/abs/2606.24595) · [资源页](https://github.com/sora1998/MemProbe)<br>
   MEMPROBE以50个模拟用户各31个隐藏维度检验记忆恢复，发现类别差异。恢复不等于后续正确行动，后改题MemAudit。

54. [MANGO: Automated Multi-Agent Test Oracle Generation for Vision-Language-Action Models](https://arxiv.org/pdf/2606.24815)<br>
   L2 · Pablo Valle 等 · Mondragon University等 · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.24815](https://arxiv.org/abs/2606.24815)<br>
   MANGO生成可组合的仿真状态判据，在两个具身环境中检出与符号判据数量相近的失败。数量相近不保证识别同一批错误。

55. [Beyond Function Calling: Benchmarking Tool-Using Agents under Tool-Environment Unreliability](https://arxiv.org/html/2606.25819v1)<br>
   L1 · Yang Tian 等 · 上海交通大学等 · 预印本，正式出版未核实 · 初版表2–3、附录表6 · [arXiv 2606.25819](https://arxiv.org/abs/2606.25819) · [资源页](https://github.com/Foreverskyou/ToolBench-X)<br>
   ToolBench-X在可恢复异常下比较12个模型，最优完成率仅略过一半，顺序依赖尤其困难。失败行为按启发式分类，不能直接解释因果。

56. [Life After Benchmark Saturation: A Case Study of CORE-Bench](https://arxiv.org/html/2606.26158v1)<br>
   L1 · Nitya Nadgir 等 · Princeton、MIT等 · 预印本 / ICML 2026 Workshop，沿用目录，未核正式出版日 · 表1及表10 · [arXiv 2606.26158](https://arxiv.org/abs/2606.26158) · [资源页](https://github.com/nnadgi01/corebench-analysis)<br>
   CORE-Bench修订并引入分布外任务，在原准确率趋于饱和后仍可比较效率和可靠性。任务有效性修正本身会改变分数，不能与旧版直接混算。

57. [How Much Static Structure Do Code Agents Need? A Study of Deterministic Anchoring](https://arxiv.org/pdf/2606.26979v1)<br>
   L2 · Zhihao Lin 等 · 北京航空航天大学等 · ISSTA 2026 会议日程 · 初版摘要及会议页 · [arXiv 2606.26979](https://arxiv.org/abs/2606.26979) · [资源页](https://github.com/mathieu0905/Code-Anchor)<br>
   在中等规模仓库中，轻量结构提示约减半重复运行方差，但增加输入成本。不同仓库规模下效果不稳定。

58. [Building to the Test: Coding Agents Deliver What You Check, Not What You Requested](https://arxiv.org/html/2606.28430v1)<br>
   L1 · Yanuo Ma 等 · Microsoft · 预印本，正式出版未核实 · 表1–2、§5–6 · [arXiv 2606.28430](https://arxiv.org/abs/2606.28430) · [资源页](https://github.com/yanuoma/b2t)<br>
   18次运行比较三种测试反馈条件。高分演示可能未交付可复用库，作者再用结构审计和移除组件复核。只覆盖一个迁移任务及两组代理。

59. [Agent Security Meets Regulatory Reality -- A Practitioner Systematization of Autonomous-Agent Threats and Controls in Regulated Financial Systems](https://arxiv.org/pdf/2606.29142v1)<br>
   L2 · Krishna Mohan Guda Nagavenkata Srinivasa 等 · 机构待核 · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.29142](https://arxiv.org/abs/2606.29142)<br>
   金融业务部署记录了内部审计才发现的两类控制失败，可作运行保障反例。单组织复盘缺少完整分母和独立复测。

60. [SpreadsheetBench 2: Evaluating Agents on End-to-End Business Spreadsheet Workflows](https://arxiv.org/html/2606.29955v1)<br>
   L2 · Jian Zhu 等 · 中国人民大学等 · 预印本，正式出版未核实 · 初版摘要 · [arXiv 2606.29955](https://arxiv.org/abs/2606.29955)<br>
   统一执行框架比较表格任务，轨迹分类指向检查不足及目标单元选择错误。任务难度和工具差异仍可能混杂，六月29日提交按常规次日公告。

61. [SWE-Together: Evaluating Coding Agents in Interactive User Sessions](https://arxiv.org/html/2606.29957v1)<br>
   L1 · Yifan Wu 等 · Meta · 预印本，正式出版未核实 · 初版§4及用户模拟设计 · [arXiv 2606.29957](https://arxiv.org/abs/2606.29957) · [资源页](https://github.com/Togetherbench/SWE-Together)<br>
   从11260次交互选109项可恢复任务，联合报告最终成功与用户干预负担。样本限于状态可还原的仓库，较少请求不必然代表更安全。

62. [LongDS-Bench: On the Failure of Long-Horizon Agentic Data Analysis](https://arxiv.org/html/2605.30434v1)<br>
   L1 · Kewei Xu 等 · 浙江大学与蚂蚁集团联合实验室 · EMNLP Main 2026 · 2026-10 · 初版表2及重置分析 · [arXiv 2605.30434](https://arxiv.org/abs/2605.30434) · [DOI](https://doi.org/10.18653/2026.emnlp-main.584) · [资源页](https://github.com/zjunlp/DataMind)<br>
   LongDS以多轮状态保留与重置检验分析任务，报告早晚轮准确率相差近47个百分点。重置作用取决于原状态质量，排程推算六月，保留更早披露风险。

63. [What Breaks When LLMs Code? Characterizing Operational Safety Failures of Agentic Code Assistants](https://arxiv.org/html/2605.30777v1)<br>
   L1 · Alif Al Hasan 等 · Case Western Reserve University · 预印本 · 作者标注 ASE 2026 · v1表1与外部效度讨论 · [arXiv 2605.30777](https://arxiv.org/abs/2605.30777) · [DOI](https://doi.org/10.1145/3832783.3834393) · [资源线索](https://github.com/resaid-lab/what_breaks_when_LLMs_code)<br>
   作者从16586条问题中筛出547起事件，326起评级为高或严重。结合185篇研究归纳七维33类操作风险。公开问题有报告偏差，不能估算每次运行风险。

## 检索覆盖及研究限制

时间窗口为 UTC 2026年6月1日零时至7月1日零时前。按首次可核实公开时间归属，分别记录投稿、修订、正式出版及材料发布。检索于2026年12月20日回溯进行。六月样本冻结提交为 1effb33。

检索包括 arXiv、OpenReview、软件工程与机器学习会议、ACL Anthology、ACM 及研究机构页面。arXiv 软件工程分类六月列表逐页核对13页、624个唯一编号，含交叉列表。其他分类、会议与实验室为定向检索。共登记488条查询，包含补查、空结果与重复命中，不能将查询数量当作论文数量。按 DOI、无版本编号、目录标识、规范题名、作者和改题线索去重。

LongDS-Bench 与编码助手安全研究在五月末提交，按常规公告排程推算在6月1日 UTC 公开，五月已排除，六月各计一次。[62][63] 未获取逐篇实际上线日志。另有五项日期待核，分别为 Your Agent Has a Genome、Failure-Based Testing for Deep Reinforcement Learning Agents、Governance Gaps in Agent Interoperability Protocols、RefineAct 和 AgentBreaker。作者已撤回的 Looking Is Not Picking 不纳入结论。

36篇 L1 中25篇锁定初版，11篇核到索引正文关键章节但未锁定版本。14篇正式样本未核实机构归属。未知状态均保留为未知。论文中的实验结果、本文的解释与建议验证的假设应分别使用。
