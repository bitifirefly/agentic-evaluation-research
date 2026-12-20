# M04-A · 存量研究分析（初步，2026-12-19）

本批仅摘要、初版题名和日期线索核验，并非L1/L2正式结论。以前三个月76篇冻结限定样本为基线，不进行数量趋势推断。

| 三月机会 | 四月候选提供的待核方法 |
|---|---|
| O01 独立状态—轨迹联合Oracle自验证 | [AJ-Bench](https://arxiv.org/abs/2604.18240)直接测量主动裁判取证、状态与过程验证能力；C核查裁判真值、误拒及误放行，尤其独立业务状态和替代合法轨迹。 |
| O02 非安全业务故障及因果诊断 | [FLARE](https://arxiv.org/abs/2604.05289)依据Agent定义抽取规范、覆盖与测试判据；[Framework Bugs](https://arxiv.org/abs/2604.08906v1)缺陷分类与触发组合；[TraceElephant](https://arxiv.org/abs/2604.22708)完整轨迹、可重放故障归因；[ErrorProbe](https://arxiv.org/abs/2604.17658)可执行证据验证诊断假设。须区分发现故障、定位候选与干预确认根因。 |
| O03 Skill/Harness增量和版本回归 | [Skill credential study](https://arxiv.org/abs/2604.03070v1)静态与受控运行测试支撑组件风险分类，但不等于功能版本回归；查找配对实验。 |
| O04 记忆—行动 | ErrorProbe的诊断记忆不是跨会话业务行动一致性测试；目前没有足够证据，继续定向检索。 |
| O05 连续回归、预算、长时可靠性 | [DIVERT](https://arxiv.org/abs/2604.21480)复用状态快照和分支探索，关注单位预算缺陷检出；C核查可复位假设、模拟用户效度与采样偏差，不能据此证明统计回归有效。 |
| O06 规则编译及运行时门控 | FLARE规格提取与测试判据可作为线索；AgentSpec是2025首公开、四月发表事件，不重复计数。 |
 
需核查四月候选与三月研究是竞争、互补或相同任务不同条件；例如AJ-Bench表明裁判自身可以作为受测对象，但是否覆盖独立业务判据变异仍需全文及开放检索。当前无原创性、真实业务需求、独立复现或商业验证。科研机会登记等D阶段，开放补检下一步。

## M04-R1 · 对三月六项假设的补检结果

- O01、O06。将[授权门控](https://arxiv.org/abs/2604.04978v1)中的放行和误拒与[持续治理](https://arxiv.org/abs/2604.07833v1)的运行中检测、恢复分别测量。核查裁判是否能读到独立状态，哪些任务可由多条合法路径完成。终端判据指南待核月份。
- O02。优先核查 [ToolMisuseBench](https://arxiv.org/abs/2604.01508)。可重放错误与重试预算已存在相关方法。新实验应比较恢复后外部状态、重复副作用及错误归因，核查其与现有方法重合度。结合[审计证据](https://arxiv.org/abs/2604.05485v1)评估日志缺失对定位的影响。
- O03。[现实Skill使用](https://arxiv.org/abs/2604.04323)提示要把检索、选择、适配和实际执行分开。[Harness优化](https://arxiv.org/abs/2604.25850v1)的组件消融能否识别版本退化仍待核。
- O04、O05。[跨会话记忆](https://arxiv.org/abs/2604.12948)与[YC-Bench](https://arxiv.org/abs/2604.01212)分别提供召回和长期执行观察。需检验相同任务内记忆更新是否改变后续动作，不能将两个样本直接合并为因果证据。

以上依据摘要形成全文核查问题。未确认学术空白或商业需求。季度统计在六月冻结后与半年研判共同完成。

## R2 冻结分析 · 2026-12-20

限定样本20篇（16 L1、4 L2）。原有25篇转18篇纳入、6篇外围、1篇移出。另查4篇，纳入2篇、外围2篇。下表按篇多标签统计。

|主题|篇数|占比|
|---|---:|---:|
|评测科学|9|45%|
|可测试性与覆盖|8|40%|
|自动化测试生成|2|10%|
|测试预言|4|20%|
|可靠性工程|8|40%|
|故障注入与模糊测试|4|20%|
|故障诊断|6|30%|
|运行时验证|6|30%|
|安全与信息安全|4|20%|
|回归与持续质量保障|1|5%|

### 从判定结果到检验判据

AJ-Bench将获取证据、状态检查与过程核验拆开，部分标签来自模型投票，GUI另有人工复查。ClawMark能直接读取服务状态，在跨日任务中设置外部变化。两者分别检验主动取证与确定性检查的价值。要回答三月提出的判据可信性问题，仍需同任务配对测试瞬态违规、合法替代路径和错误检查器。不能用不同任务上的得分差估算联合判据收益。

### 从覆盖到故障恢复

FLARE默认设置的61次失败含56次功能失败与5次崩溃。不能把61次全部写成新发现的功能缺陷。DIVERT的分支复用降低探索成本，但分支间存在依赖，统计应按根任务聚类。ToolMisuseBench四月表I三组成功率均为0.25，恢复列却是0、0.25、0.25。恢复行为变化与最终任务收益须分开检验。HELM在子目标边界施加扰动，提供可迁移的试验设计，实际业务系统须独立定义部分提交和补偿成功。

### 从归责到实际工作流

TraceElephant表明步骤标签分歧大于责任主体分歧。ErrorProbe用工具核查假设，静默语义错误仍可能缺少触发信号。SWE-chat真实轨迹以已提交记录为主，遗漏中途放弃者。组合这些方法时，应保留未完成会话，分别评估证据完整性、已知根因命中与修复后复测。四月样本没有提供足够证据证明该组合有效。

### 逐篇依据

作者报告与编辑判断见下表。全文按初版关键章节核查，后续版本另列于筛选记录。L2有正文材料，但由于证据局限不升级。L3仅作外围索引。

|研究|等级|核查结论|
|---|---|---|
|[Understanding Bugs in Modern Agentic Frameworks: A Study of Symptoms, Root Causes, and Triggering Conditions](https://arxiv.org/html/2604.08906v1)|L1|五个框架409个已修复缺陷中，273个具备可分析的触发描述或复现代码。以分层分类和组合挖掘寻找跨框架测试条件。缺少触发描述的样本可能系统性不同，频繁组合不能直接当作因果条件。|
|[FLARE: Agentic Coverage-Guided Fuzzing for LLM-Based Multi-Agent Systems](https://arxiv.org/html/2604.05289v1)|L1|从智能体定义生成规格，以交互覆盖指导输入变异并用日志判错。16个开源应用中默认配置共报告61次失败，其中56次功能失败、5次崩溃。规格与评分共享模型，人工抽查规格仍不足以证明缺陷全集或总体召回率。|
|[Seeing the Whole Elephant: A Benchmark for Failure Attribution in LLM-based Multi-Agent Systems](https://arxiv.org/html/2604.22708v1)|L1|对照完整输入、上下文及输出与仅输出轨迹，覆盖三种系统。首轮标注一致性α在智能体层为0.72、步骤层为0.64。可观测性有助定位，但责任标注存在分歧，缺少干预时不能确定唯一根因。|
|[Efficient Agent Evaluation via Diversity-Guided User Simulation](https://arxiv.org/html/2604.21480v1)|L1|通过状态快照复用多轮交互前缀，定向生成分支。三领域、两种被测模型上，作者报告每十万智能体token发现的失败增加。分支共享前缀，估计线上失败概率需要另设独立抽样。|
|[Towards Self-Improving Error Diagnosis in Multi-Agent Systems](https://arxiv.org/html/2604.17658v1)|L1|从异常反向追踪，以工具证据验证责任步骤并更新诊断记忆。在三组归因基准上评价步骤定位。缺少显式异常的语义错误可能被漏掉，定位后仍须复测修复效果。|
|[AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation](https://arxiv.org/html/2604.18240v1)|L1|155项任务、516条轨迹，主动裁判可检查外部状态与过程。作者报告同模型启用工具平均提高约13个百分点。监督来源含人工、模型投票和脚本，GUI另行人工复核。不同标签来源对独立真值的支持程度不同。|
|[How Your Credentials Are Leaked by LLM Agent Skills: An Empirical Study](https://arxiv.org/html/2604.03070v1)|L1|分层抽样17022个Skill，以静态检查、隔离运行和人工分类交叉核查，作者报告520个受影响组件。分类依赖人工判断，单一市场样本不能直接估计部署风险。|
|[AgentWebBench: Benchmarking Multi-Agent Coordination in Agentic Web](https://arxiv.org/html/2604.10938v1)|L1|四类任务比较多智能体与集中检索。在其中三类任务拆分请求方与内容方责任，问答证据充分性依赖模型判断。缺少可归因真值的深度研究任务未做同类定位。|
|[ToolMisuseBench: An Offline Deterministic Benchmark for Tool Misuse and Recovery in Agentic Systems](https://arxiv.org/html/2604.01508v1)|L1|初版6800项任务，公开测试1000项。三种规则策略成功率均为25%，恢复指标却有差异。固定故障有利于对照，不能据此推断真实模型恢复能力。十月REALM版扩大为8100项并加入模型实验，分开引用。|
|[How Well Do Agentic Skills Work in the Wild: Benchmarking LLM Skill Usage in Realistic Settings](https://arxiv.org/html/2604.04323v1)|L1|对比强制加载、主动选择、检索和按任务改写。移除定制技能后部分模型低于无技能基线。检索池、模型与实际调用共同影响结果，不能把整条链路的损失都归给技能本身。|
|[Measuring the Permission Gate: A Stress-Test Evaluation of Claude Code's Auto Mode](https://arxiv.org/html/2604.04978v1)|L1|在四类合成运维任务中评估权限判断，分别观察错误放行和错误阻止。动作裁判在50个分层样本上与人工标注κ为0.82。单模型、模拟接口和刻意含糊的授权语境限制外推。|
|[Harnessing Embodied Agents: Runtime Governance for Policy-Constrained Execution](https://arxiv.org/html/2604.07833v1)|L1|五个种子共1000次模拟，区分执行前拦截、运行中违规检测与恢复。初版报告运行中检测率约61.3%。策略质量和仿真影响结论，实体系统延迟及恢复仍需验证。|
|[Auditable Agents](https://arxiv.org/html/2604.05485v1)|L1|分别评估公开项目、运行拦截与记录缺失后的归责。六项目617项安全发现仅作代理证据，1000次拦截中位开销8.3毫秒。作者工具和受控恢复实验尚不能证明生产端到端可审计性。|
|[Sovereign Agentic Loops: Decoupling AI Reasoning from Execution in Real-World Systems](https://arxiv.org/html/2604.22136v1)|L2|原型把策略裁决和执行分开，验证一万条模拟云操作意图记录的策略决策与重放。记录匹配只支持裁决可重建，尚无相同业务副作用可重现的充分证据。|
|[SentinelAgent: Intent-Verified Delegation Chains for Securing Federal Multi-Agent AI Systems](https://arxiv.org/html/2604.02767v1)|L2|委托链验证区分确定性属性与语义意图。原型端到端仅10个流程28步，其中5步为异常。评测与防护同源，模型检查的结论受实现假设约束。|
|[LogJack: Indirect Prompt Injection Through Cloud Logs Against LLM Debugging Agents](https://arxiv.org/html/2604.15368v1)|L2|比较八个模型在受控日志场景中的行动与防护表现。每项重复五次，工具环境受控，无法据此估计真实运营环境风险。仅收录防御评测证据。|
|[SWE-chat: Coding Agent Interactions From Real Users in the Wild](https://arxiv.org/html/2604.20779v1)|L1|初版6000次会话，利用真实工具轨迹和人机贡献记录分析质量。仅含选择记录的公开项目，放弃且未提交的失败易缺失。静态告警和用户纠正均须另核真实缺陷。|
|[Resilient Write: A Six-Layer Durable Write Surface for LLM Coding Agents](https://arxiv.org/html/2604.10842v1)|L2|写入组件以186项测试和案例检查中断恢复、过期状态与错误反馈。单工作区及逐文件原子性限制跨文件恢复推断，缺少充分的多智能体端到端验证。|
|[SkVM: Revisiting Language VM for Skills across Heterogenous LLMs and Harnesses](https://arxiv.org/html/2604.03088v1)|L3|初版SkillRT研究技能编译、执行与优化，后改题SkVM。性能对照可参考，缺少面向独立故障检出的测试贡献。|
|[Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](https://arxiv.org/html/2604.25850v1)|L3|主要优化Harness。初版重点为单一基准下的归因与回滚，跨任务表现不足以验证回归门禁，后续扩大实验不倒填。|
|[DeepTest Tool Competition 2026: Benchmarking an LLM-Based Automotive Assistant](https://arxiv.org/html/2604.12615v1)|L3|四种工具评测车载手册检索助手的警告遗漏，测试生成和多样性可借鉴，未明确涉及多步工具行动。|
|[FileGram: Grounding Agent Personalization in File-System Behavioral Traces](https://arxiv.org/html/2604.04901v1)|L3|基于640条生成轨迹推断行为画像和变化，核心终点是问答与偏好判断，未验证记忆改变后的真实执行。|
|[Drawing on Memory: Dual-Trace Encoding Improves Cross-Session Recall in LLM Agents](https://arxiv.org/pdf/2604.12948)|L3|99个共有问题比较跨会话记忆召回。主要终点是召回，编码智能体仅初步试点。|
|[HWE-Bench: Benchmarking LLM Agents on Real-World Hardware Bug Repair Tasks](https://arxiv.org/html/2604.14709v1)|L3|六个仓库417个硬件修复任务，有容器化和失败分析。主要终点为特定领域修复能力，对测试判据本身缺少独立验证。|
|[ClawMark: A Living-World Benchmark for Multi-Turn, Multi-Day, Multimodal Coworker Agents](https://arxiv.org/html/2604.23781v1)|L1|100项跨日任务覆盖五种有状态服务，1537个确定性检查器检验执行后状态。73项三轮任务中七个模型有六个在首次外部变化后得分下降。未报告重复运行方差，时序对照不能单独识别变化的因果效应。|
|[HELM: Harness-Enhanced Long-horizon Memory for Vision-Language-Action Manipulation](https://arxiv.org/html/2604.18791v1)|L1|在随机子目标边界施加受控扰动，将恢复率与任务、子目标完成率分开。LIBERO-Recovery提供可重复的评测协议，全部实验基于模拟器，真实回滚可行性未证实。|
|[Long-Term Memory for VLA-based Agents in Open-World Task Execution](https://arxiv.org/html/2604.15671v1)|L3|面向长时操作的记忆架构，主要贡献为系统能力改进，未单独验证测试方法。|
|[PASK: Toward Intent-Aware Proactive Agents with Long-Term Memory](https://arxiv.org/html/2604.08000v1)|L3|主要评测主动需求识别与延迟，未独立核查实际行动副作用。|

## M04-R3 · 2026-12-20

[九节定稿](../../reports/2026-04-monthly.md)整合20篇和六项机会。O01 首选配对判据变异实验，O02、O04 为迁移检验。判据缺乏独立真值时限于材料审计。详见[线索清单](../../trends/2026-04/handoff.md)。
