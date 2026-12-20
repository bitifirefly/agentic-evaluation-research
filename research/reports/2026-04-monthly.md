# 谁来检验智能体的裁判？2026年4月智能体系统质量工程研究综述

AER 006 · 限定覆盖版 V1.0 · 2026-12-20 · UTC 2026-04-01 至 04-30

仅依据任务的最终状态，能否判断智能体的执行过程符合业务规则？以一个假设的电商退款场景为例，平台规定智能体必须在获得授权后才能执行退款。对于同一笔申请，智能体可以先获得授权再退款，也可能先退款再补办授权。两种执行顺序下，客户账户的最终余额相同，但后一种顺序违反了事前授权规则。仅核对最终余额的评测方法无法识别这一违规行为。

## 01 / 执行摘要

本综述纳入2026年4月首次公开的20篇研究，围绕三个问题展开分析：如何发现执行异常，如何依据证据判定违规，以及如何验证故障恢复的有效性。AJ-Bench 让裁判主动查询环境，ClawMark 用确定性检查器读取业务状态，ToolMisuseBench 则把恢复与成功分开计分。[6][19][9] 三者分别改善了取证、判定和结果解释，却都不能单独保证检查器会拒绝短暂违规、接受合法绕行。

本期建议先测试判据本身。给同一业务结果配上多条已知合法与违规的轨迹，再故意删去一条检查规则。如果测试集仍然全绿，应先检查测试集能否暴露规则遗漏。全文的实验数字来自作者，AER 未独立复现。

## 02 / 研究全景

研究对象是智能体及其工具、记忆、执行框架和协作环境。以首次可核实公开月归属，先审计175篇存量，再开放补检。47条详细筛选记录中，核心全文核查16篇（L1），直接相关原始来源核查4篇（L2），外围8篇（L3），排除16篇，日期待核3篇。正式20篇含既有7篇、新入库13篇。冻结时总库188篇，跟踪55个团队。

| 主题 | 篇数 | 占20篇比例 |
| --- | --- | --- |
| 评测科学 | 9 | 45% |
| 可测试性与覆盖 | 8 | 40% |
| 自动化测试生成 | 2 | 10% |
| 测试预言 | 4 | 20% |
| 可靠性工程 | 8 | 40% |
| 故障注入与模糊测试 | 4 | 20% |
| 故障诊断 | 6 | 30% |
| 运行时验证 | 6 | 30% |
| 安全与信息安全 | 4 | 20% |
| 回归与持续质量保障 | 1 | 5% |

同一研究可贡献多个标签。评测科学覆盖9篇，直接标记回归的只有1篇。多项方法可用于回归，但论文是否验证了跨版本退化，需要另看配对试验。本期未取得可比引用快照，机构署名有交叉和未核项，独立团队数未知。

## 03 / 重点论文

裁判拿到更多证据，判断会改善多少？AJ-Bench [6] 的155项任务、516条轨迹显示，同模型开放取证工具后，作者报告平均提高约13个百分点。部分参考标签来自投票或脚本，不能把与标签更一致直接解释为对真实业务更准确。ClawMark [19] 在五项服务上布置1537个确定性检查器，提供另一种核对途径。规则写错时，重复执行仍会稳定地给出错误结论。

故障如何被发现？FLARE [2] 从智能体定义提取规格，用交互覆盖选择变异。16个应用报告的61次失败包含56次功能失败和5次崩溃，不能等同于61个独立缺陷。若需求提取与判错共享盲点，更多覆盖也可能重复遗漏同一种错误。可用框架历史缺陷的触发组合 [1] 留出一批外部对照。

任务成功能代表恢复吗？ToolMisuseBench [9] 初版三种规则策略的成功率同为25%，恢复表现仍可区分。HELM [20] 将扰动放在子目标边界，分别报告子目标、整任务和恢复。前者有固定工具故障，后者有可控模拟器，迁移到真实写操作仍需对账。

## 04 / 方法进展

发现、定位、确认要有不同的验收条件。DIVERT [4] 从同一快照探索不同分支，适合比较固定预算发现多少失败。TraceElephant [3] 补齐步骤输入和上下文，ErrorProbe [5] 用工具证据反查可疑步骤。完整轨迹中也可能有多个合理责任点，尤其当工具返回正确、智能体却理解错了业务目标时。

建议先冻结输入与工具版本，只替换疑似错误步骤，同时设置替换无关步骤的对照。以重复退款为例，若仅在替换疑似错误步骤后观察到重复退款率下降，则这一结果支持该步骤可能导致重复退款的假设。继续保留不干预的独立重跑组，按原始任务聚类报告不确定性。共享前缀的分支不能当作独立用户。

## 05 / 基准与资源

| 优先试用对象 | 可复用设计 | 进入工程前的检查 |
| --- | --- | --- |
| ClawMark [19] | 跨日状态快照与确定性检查 | 复位后检查时钟、异步队列和外部写入 |
| ToolMisuseBench [9] | 初版6800项任务，公开测试1000项 | 锁定版本，区分规则策略与真实模型 |
| SWE-chat [17] | 6000次公开开发会话中的操作记录 | 补采中途放弃样本，再估计生产失败率 |
| LIBERO-Recovery [20] | 固定扰动时点，分开测恢复 | 在目标环境重测延迟与不可逆操作 |

可先实现只读对账和离线重放。裁决记录可以重建 [14]，并不保证重复执行不会再发一封邮件。逐文件写入测试 [18] 也不能证明跨文件事务完整。以上评价限于论文描述，未逐项核验仓库许可、依赖安装和端到端可运行性。

## 06 / 新兴主题

组件质量需要分别观察是否选对、是否用对、是否有权使用。Skill 研究 [10] 把加载和检索拆开，凭据风险研究 [7] 用静态检查与隔离运行交叉核对。测试时宜固定模型和任务，分别切换检索器、组件版本和授权范围。日志环境的防御评测 [16] 还提示，观察通道本身也可能改变动作选择。

多智能体系统的难点在于谁有足够证据作出判断。AgentWebBench [8] 在部分任务中拆分请求者与内容提供方，委托链原型 [15] 分开检查确定性约束与语义意图。缺少证据时应单列无法归责，避免把最后执行者自动标为责任方。

## 07 / 趋势变化与跨月线索

一月至四月分别纳入19、22、35、20篇，合计96篇。前三个月的76篇维持冻结。四个月的检索覆盖和全文核查比例不同，正式环比与滚动趋势均记 NA。下列比较针对研究问题，未认定领域增速、独立重复验证或正式趋势。

一月 Gaming the Judge 将注意力引向评分漏洞，二月 MemoryArena 把记忆放回后续任务，三月程序性评测和轨迹保障进一步追问执行过程。四月可以把这几条线索放进同一实验：让外部事实在两轮之间改变，检查智能体是否重新取证，以及裁判能否识别过期判断。ClawMark 的73项三轮任务中，七个模型有六个在首次外部变化后得分下降。轮次也随之增加，需要增加同轮次、事实不变的对照。

二月 MAS-FIRE 的受控故障、三月 ChainFuzzer 的链路探索与四月 FLARE、DIVERT 提供了从注入到引导搜索的不同做法。系统化测试已有可操作的部件，但跨版本检出力仍缺独立验证。三月 SkillTester 之后，四月补充了技能选择和权限证据，尚不能证明某个版本更新引起退化。长上下文长度、经过时间与环境变化也仍需分别操控。

## 08 / 研究空白与科研机会

| 三月编号 | 四月证据带来的调整 | 可证伪的比较 |
| --- | --- | --- |
| O01 联合预言 | 主动取证已有竞争，优先检验裁判自身 | 相同终态下比较漏判违规与误拒合法绕行 |
| O02 故障恢复 | 从一般故障转向部分提交 | 检查超时重试后的重复写入与补偿 |
| O03 技能回归 | 分离选择错误与组件缺陷 | 锁定检索结果后配对切换版本 |
| O04 记忆与行动 | 外部变化提供测试条件 | 交叉操控记忆和事实，比较错误写回 |
| O05 预算回归 | 快照加快发现，也引入样本依赖 | 同预算比较分支与独立重跑的退化漏检 |
| O06 运行时验证 | 分开考察翻译、门控和恢复 [11][12][13] | 对照人工规则，同时测违规放行与合法任务保持 |

优先实验可由两组学生分工。一组在隔离订单系统构造正常退款、合法换序、越权后冲正和重复提交，另一组在看不到判据实现的条件下依据授权记录与独立账本标注。按业务模板留出测试集，冻结轨迹后离线比较终态脚本、轨迹规则、主动裁判和联合方案。

再让第三方删改检查器的授权条件或时序边界，排除行为等价的变异。分别报告非等价变异检出率、误放行率、误拒率、拒判比例和单例成本。若真值由同一生成器产生，停止效度判断。若等预算下漏检未改善或误拒代价过高，保留简单方案。

可交付脱敏轨迹集、检查器变异工具与回归测试框架。学术新颖性仍需核对相邻领域工作。企业验收是应用假设，缺少付费和维护成本证据。

## 09 / 完整纳入书目与证据附录

以下各项首次可核实公开月均为2026年4月，精度到月。题名按筛选记录，署名列首位作者与团队线索。发表状态按12月20日目录，后续版本不回填初版实验。L1 核查全文重点章节，L2 仅按直接来源支持的范围使用。

1. [Understanding Bugs in Modern Agentic Frameworks: A Study of Symptoms, Root Causes, and Triggering Conditions](https://arxiv.org/html/2604.08906v1) · L1 · Xiaowen Zhang 等 · Concordia University · ASE 2026 研究论文 2026-10 · [版本记录](https://arxiv.org/abs/2604.08906)。五个框架409个已修复缺陷中，273个具备可分析的触发描述或复现代码。以分层分类和组合挖掘寻找跨框架测试条件。缺少触发描述的样本可能系统性不同，频繁组合不能直接当作因果条件。

2. [FLARE: Agentic Coverage-Guided Fuzzing for LLM-Based Multi-Agent Systems](https://arxiv.org/html/2604.05289v1) · L1 · Mingxuan Hui 等 · 西安电子科技大学、北京大学等 · 预印本  · [版本记录](https://arxiv.org/abs/2604.05289)。从智能体定义生成规格，以交互覆盖指导输入变异并用日志判错。16个开源应用中默认配置共报告61次失败，其中56次功能失败、5次崩溃。规格与评分共享模型，人工抽查规格仍不足以证明缺陷全集或总体召回率。

3. [Seeing the Whole Elephant: A Benchmark for Failure Attribution in LLM-based Multi-Agent Systems](https://arxiv.org/html/2604.22708v1) · L1 · Mengzhuo Chen 等 · 中科院软件所、国科大等 · ACL 2026 Long Papers 2026-07 · [版本记录](https://arxiv.org/abs/2604.22708)。对照完整输入、上下文及输出与仅输出轨迹，覆盖三种系统。首轮标注一致性α在智能体层为0.72、步骤层为0.64。可观测性有助定位，但责任标注存在分歧，缺少干预时不能确定唯一根因。

4. [Efficient Agent Evaluation via Diversity-Guided User Simulation](https://arxiv.org/html/2604.21480v1) · L1 · Itay Nakash 等 · IBM Research · ACL 2026 Industry Track 2026-07 · [版本记录](https://arxiv.org/abs/2604.21480)。通过状态快照复用多轮交互前缀，定向生成分支。三领域、两种被测模型上，作者报告每十万智能体token发现的失败增加。分支共享前缀，估计线上失败概率需要另设独立抽样。

5. [Towards Self-Improving Error Diagnosis in Multi-Agent Systems](https://arxiv.org/html/2604.17658v1) · L1 · Jiazheng Li 等 · King’s College London、Amazon Alexa AI等 · ACL 2026 Findings 2026-07 · [版本记录](https://arxiv.org/abs/2604.17658)。从异常反向追踪，以工具证据验证责任步骤并更新诊断记忆。在三组归因基准上评价步骤定位。缺少显式异常的语义错误可能被漏掉，定位后仍须复测修复效果。

6. [AJ-Bench: Benchmarking Agent-as-a-Judge for Environment-Aware Evaluation](https://arxiv.org/html/2604.18240v1) · L1 · Wentao Shi 等 · 中国科学技术大学、新加坡国立大学、美团 · ACL 2026 Findings 2026-07 · [版本记录](https://arxiv.org/abs/2604.18240)。155项任务、516条轨迹，主动裁判可检查外部状态与过程。作者报告同模型启用工具平均提高约13个百分点。监督来源含人工、模型投票和脚本，GUI另行人工复核。不同标签来源对独立真值的支持程度不同。

7. [How Your Credentials Are Leaked by LLM Agent Skills: An Empirical Study](https://arxiv.org/html/2604.03070v1) · L1 · Zhihao Chen 等 · 福建师范大学、南洋理工大学等 · ASE 2026 Research Papers 2026-10 · [版本记录](https://arxiv.org/abs/2604.03070)。分层抽样17022个Skill，以静态检查、隔离运行和人工分类交叉核查，作者报告520个受影响组件。分类依赖人工判断，单一市场样本不能直接估计部署风险。

8. [AgentWebBench: Benchmarking Multi-Agent Coordination in Agentic Web](https://arxiv.org/html/2604.10938v1) · L1 · Shanshan Zhong 等 · Carnegie Mellon University、Anaxi Labs · ICML 2026 2026-07 · [版本记录](https://arxiv.org/abs/2604.10938)。四类任务比较多智能体与集中检索。在其中三类任务拆分请求方与内容方责任，问答证据充分性依赖模型判断。缺少可归因真值的深度研究任务未做同类定位。

9. [ToolMisuseBench: An Offline Deterministic Benchmark for Tool Misuse and Recovery in Agentic Systems](https://arxiv.org/html/2604.01508v1) · L1 · Akshey Sigdel 等 · Akshey Sigdel、Rista Baral（独立研究者） · REALM 2026 Workshop 2026-10 · [版本记录](https://arxiv.org/abs/2604.01508)。初版6800项任务，公开测试1000项。三种规则策略成功率均为25%，恢复指标却有差异。固定故障有利于对照，不能据此推断真实模型恢复能力。十月REALM版扩大为8100项并加入模型实验，分开引用。

10. [How Well Do Agentic Skills Work in the Wild: Benchmarking LLM Skill Usage in Realistic Settings](https://arxiv.org/html/2604.04323v1) · L1 · Yujian Liu 等 · UC Santa Barbara、MIT CSAIL、MIT-IBM等 · COLM 2026 预论文集 2026 · [版本记录](https://arxiv.org/abs/2604.04323)。对比强制加载、主动选择、检索和按任务改写。移除定制技能后部分模型低于无技能基线。检索池、模型与实际调用共同影响结果，不能把整条链路的损失都归给技能本身。

11. [Measuring the Permission Gate: A Stress-Test Evaluation of Claude Code's Auto Mode](https://arxiv.org/html/2604.04978v1) · L1 · Zimo Ji 等 · 香港科技大学等 · 预印本  · [版本记录](https://arxiv.org/abs/2604.04978)。在四类合成运维任务中评估权限判断，分别观察错误放行和错误阻止。动作裁判在50个分层样本上与人工标注κ为0.82。单模型、模拟接口和刻意含糊的授权语境限制外推。

12. [Harnessing Embodied Agents: Runtime Governance for Policy-Constrained Execution](https://arxiv.org/html/2604.07833v1) · L1 · Xue Qin 等 · 哈尔滨工业大学等 · 预印本  · [版本记录](https://arxiv.org/abs/2604.07833)。五个种子共1000次模拟，区分执行前拦截、运行中违规检测与恢复。初版报告运行中检测率约61.3%。策略质量和仿真影响结论，实体系统延迟及恢复仍需验证。

13. [Auditable Agents](https://arxiv.org/html/2604.05485v1) · L1 · Yi Nian 等 · 南加州大学 FORTIS Lab · 预印本  · [版本记录](https://arxiv.org/abs/2604.05485)。分别评估公开项目、运行拦截与记录缺失后的归责。六项目617项安全发现仅作代理证据，1000次拦截中位开销8.3毫秒。作者工具和受控恢复实验尚不能证明生产端到端可审计性。

14. [Sovereign Agentic Loops: Decoupling AI Reasoning from Execution in Real-World Systems](https://arxiv.org/html/2604.22136v1) · L2 · Jun He 等 · OpenKedge.io · 预印本  · [版本记录](https://arxiv.org/abs/2604.22136)。原型把策略裁决和执行分开，验证一万条模拟云操作意图记录的策略决策与重放。记录匹配只支持裁决可重建，尚无相同业务副作用可重现的充分证据。

15. [SentinelAgent: Intent-Verified Delegation Chains for Securing Federal Multi-Agent AI Systems](https://arxiv.org/html/2604.02767v1) · L2 · KrishnaSaiReddy Patil · KrishnaSaiReddy Patil（机构未核） · 预印本  · [版本记录](https://arxiv.org/abs/2604.02767)。委托链验证区分确定性属性与语义意图。原型端到端仅10个流程28步，其中5步为异常。评测与防护同源，模型检查的结论受实现假设约束。

16. [LogJack: Indirect Prompt Injection Through Cloud Logs Against LLM Debugging Agents](https://arxiv.org/html/2604.15368v1) · L2 · Harsh Shah · Harsh Shah（独立研究者） · 预印本  · [版本记录](https://arxiv.org/abs/2604.15368)。比较八个模型在受控日志场景中的行动与防护表现。每项重复五次，工具环境受控，无法据此估计真实运营环境风险。仅收录防御评测证据。

17. [SWE-chat: Coding Agent Interactions From Real Users in the Wild](https://arxiv.org/html/2604.20779v1) · L1 · Joachim Baumann 等 · Stanford University · COLM 2026 预论文集 2026 · [版本记录](https://arxiv.org/abs/2604.20779)。初版6000次会话，利用真实工具轨迹和人机贡献记录分析质量。仅含选择记录的公开项目，放弃且未提交的失败易缺失。静态告警和用户纠正均须另核真实缺陷。

18. [Resilient Write: A Six-Layer Durable Write Surface for LLM Coding Agents](https://arxiv.org/html/2604.10842v1) · L2 · Justice Owusu Agyemang 等 · Sperix Labs、KNUST等 · 预印本  · [版本记录](https://arxiv.org/abs/2604.10842)。写入组件以186项测试和案例检查中断恢复、过期状态与错误反馈。单工作区及逐文件原子性限制跨文件恢复推断，缺少充分的多智能体端到端验证。

19. [ClawMark: A Living-World Benchmark for Multi-Turn, Multi-Day, Multimodal Coworker Agents](https://arxiv.org/html/2604.23781v1) · L1 · Fanqing Meng 等 · Evolvent AI、新加坡国立大学、MIT等 · 预印本  · [版本记录](https://arxiv.org/abs/2604.23781)。100项跨日任务覆盖五种有状态服务，1537个确定性检查器检验执行后状态。73项三轮任务中七个模型有六个在首次外部变化后得分下降。未报告重复运行方差，时序对照不能单独识别变化的因果效应。

20. [HELM: Harness-Enhanced Long-horizon Memory for Vision-Language-Action Manipulation](https://arxiv.org/html/2604.18791v1) · L1 · Zijian Zeng 等 · 清华大学、阿里巴巴、蚌埠大学 · 预印本  · [版本记录](https://arxiv.org/abs/2604.18791)。在随机子目标边界施加受控扰动，将恢复率与任务、子目标完成率分开。LIBERO-Recovery提供可重复的评测协议，全部实验基于模拟器，真实回滚可行性未证实。

### 检索覆盖及限制

检索涉及 arXiv、OpenReview、ICSE、ISSTA、FSE、ASE、ICST、ICLR、ICML、NeurIPS 以及团队官方成果页。部分入口受限，未完成全量分页、全部团队枚举或所有早期版本追溯。47条是详细判定记录，不能作为数据库返回总数。未取到的结果保持未知。

依据 UTC 首次可核实公开时间，区分投稿、公告、修订与出版。YC-Bench 三月已有公开材料，转迟到队列。AgentSuite 早期公开时间待核。2604.28093 和 2604.28049 的公告可能跨入 UTC 五月，暂不纳入。按目录标识、已知 DOI、无版本 arXiv 编号、规范题名及作者线索核对，仍可能存在未发现的别名。

[筛选](../monthly/2026-04/screening.json) · [日志](../monthly/2026-04/search-log.md) · [分析](../monthly/2026-04/analysis.md) · [机会](../monthly/2026-04/opportunities.md) · [交接](../trends/2026-04/handoff.md)
