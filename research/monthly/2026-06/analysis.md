# 六月样本与证据分析 · M06-R2

2026-12-20 冻结限定覆盖样本。121项详细记录中，36篇 L1、27篇 L2，31篇 L3、22项排除、5项归月待定。正式分母63。L1 读到正文并核对关键方法和结果，L2 核过原始来源，正文核查深度不一。下列实验结果均由论文作者报告。证据位置与回查路径见[筛选记录](screening.json)。

## 一、样本结构

| 主题 | 篇数 | 占63篇 |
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

标签可重叠。故障注入与模糊测试共用 fuzzing，不能解读为5篇均实现了模糊测试器。回归标签也包括可用于回归的重复运行或配对比较，不意味着七篇均在真实持续集成环境部署。软件工程列表逐页检索使编码环境更易入样。

## 二、测试覆盖应怎样解释

[Skill Coverage](https://arxiv.org/abs/2606.20659) 初版第4节把技能约束与轨迹配对。人工复核350项，其中328项与自动覆盖判定一致（93.71%，κ=0.874）。78项源任务覆盖七组代理配置，每项每组取三条轨迹，平均约束覆盖39.90%–43.98%。七月修订版重新处理分母，不回填。这里的协议一致率、约束覆盖率、执行合规率是三个不同量。只触发某条规则但执行错误，也可以构成覆盖。

[A Framework for Evaluating Agentic Skills at Scale](https://arxiv.org/abs/2606.17819) 用约500项技能生成1000项任务，区分指令遵循和目标完成。[SkillJuror](https://arxiv.org/abs/2606.11543) 的410次配对试验显示组织方式也会影响结果。编辑判断是先固定技能版本和约束全集，再比较任务生成器，单独报告不可观测与无适用机会的约束。否则生成器可以通过改变分母获得高覆盖。

## 三、判定器的两个相反错误

[Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960) 表3提供同一批77项留出任务的双向证据。修补后，无提示违规尝试的单次通过率从39.2%降到16.7%，正常求解尝试也从76.1%降到65.2%。改按每任务至少一次成功，正常任务由84.4%到74.0%，原文 p=0.112。不能把单次和任务级检验混用，也不能据后者断言无损。[Building to the Test](https://arxiv.org/abs/2606.28430) 在18次运行中追加组件审计，说明表面功能满足测试时，实际交付可能缺少可复用组件。

[GroundEval](https://arxiv.org/abs/2606.22737) 用检索与授权轨迹判定证据是否成立，在案例中给出与两位模型评审明显不同的分数。[SafeClawBench](https://arxiv.org/abs/2606.18356) 的语义检查与沙箱实验按任务配对，347次沙箱损害有291次对应语义通过。两套协议的输入证据不同，不能直接计算同次运行的分类混淆矩阵。编辑建议同时保存原始任务目标、执行证据、真实副作用和裁判版本。

## 四、故障检测、定位和修复要分别验收

[Layer-Isolated Evaluation](https://arxiv.org/abs/2606.11686) 表3将故障分别放在七个非安全层。六项局部退化在总体仅下降1.7–5.9个百分点，对应组下降25–91个百分点。七次中五次目标组降幅最大，七次都在前三。分组与故障对应由设计部分保证，且纯测试路径不调用模型。仍需在未知缺陷和跨层故障上盲测。

[Knowledge-Based Zero-Replay Debugging of Multi-Agent LLM Traces](https://arxiv.org/abs/2606.14805) 表3以确定性重放为参照，在37类轨迹上，学习排序与中心性方法的前五分支召回为0.731和0.646。该指标衡量与重放参照的一致性。[REFLECT](https://arxiv.org/abs/2606.09071) 直接把干预结果反馈到归因。[From Failed Trajectories to Reliable LLM Agents](https://arxiv.org/abs/2606.06324) 初版则从轨迹提出执行框架变更。三个阶段分别需要候选召回、干预效果和未见任务上的净修复收益，不能把定位命中当作修复成功。

## 五、如何避免重复运行造成误判

[When Tools Fail](https://arxiv.org/abs/2606.05806) 把工具问题按显式或隐式、暂时或持续划分，[Beyond Function Calling](https://arxiv.org/abs/2606.25819) 进一步比较不同依赖结构。两项实验的恢复口径和分母不同。建议以同一初始快照配对建立无故障路径，单列恢复、正确停机、错误继续和附加代价。

[StaminaBench](https://arxiv.org/abs/2606.19613) 允许最多100轮变更，程序生成测试减少了主观判分。重复反馈与框架循环检测也会改变通过轮数。[LongDS-Bench](https://arxiv.org/abs/2605.30434) 的重置实验在同一任务的相同后续轮次比较，提示需保留重置时刻和此前状态。[CFAgentBench](https://arxiv.org/abs/2606.22000) 在可执行子集上记录了单次成功0.67与连续五次全成功0.38。全通过是更严格的终点，不能据此假设每次独立。编辑建议按任务聚类报告区间，把达到上限仍未失败的运行作右删失处理。

[What Breaks When LLMs Code? Characterizing Operational Safety Failures of Agentic Code Assistants](https://arxiv.org/abs/2605.30777) 从公开问题提取547起事件，326起被作者定为高或严重。该结果提示应把正常使用中的操作性损害纳入回归测试。公开问题缺少总执行量，不能由此推断线上事故率。

## 六、复现准备与边界

正式样本49篇记录了至少一项机构、项目或独立研究者身份，14篇归属留空。不是独立机构数。25个正式样本的资源页可打开，2项只有链接，36项未确认可用入口。页面可读不保证许可证、依赖、数据或外部服务齐备。没有执行论文代码、独立复现、商业验证或正式立项。

| 论文 | 可回查的资源入口 | 首次试验前需确认 |
|---|---|---|
| [SeClaw](https://arxiv.org/abs/2606.02302) | [资源](https://github.com/seclaw-eval/seclaw-eval) | 固定提交、依赖、环境重置和评分配置 |
| [MCP-Persona](https://arxiv.org/abs/2606.02470) | [资源](https://github.com/wwh0411/MCP-Persona) | 固定提交、依赖、环境重置和评分配置 |
| [DeskCraft](https://arxiv.org/abs/2606.03103) | [资源](https://github.com/mrwwk/DeskCraft) | 固定提交、依赖、环境重置和评分配置 |
| [StepFinder](https://arxiv.org/abs/2606.03467) | [资源](https://github.com/taiyu-zhu/StepFinder) | 固定提交、依赖、环境重置和评分配置 |
| [Self-Reflective APIs](https://arxiv.org/abs/2606.05037) | [资源](https://github.com/arquicanedo/self-reflective-apis) | 固定提交、依赖、环境重置和评分配置 |
| [DeployBench](https://arxiv.org/abs/2606.05238) | [资源](https://github.com/pentium3/DeployBench) | 固定提交、依赖、环境重置和评分配置 |
| [When Tools Fail](https://arxiv.org/abs/2606.05806) | [资源](https://github.com/Zhudongsheng75/ToolMaze) | 固定提交、依赖、环境重置和评分配置 |
| [From Failed Trajectories to Reliable LLM Agents](https://arxiv.org/abs/2606.06324) | [资源](https://github.com/HarnessFix/HarnessFix) | 固定提交、依赖、环境重置和评分配置 |
| [Lean4Agent](https://arxiv.org/abs/2606.06523) | [资源](https://github.com/RickySkywalker/Lean4Agent) | 固定提交、依赖、环境重置和评分配置 |
| [Benchmarking Open-Ended Multi-Agent Coordination in Language Agents](https://arxiv.org/abs/2606.08340) | [资源](https://github.com/alem-world/alem-env) | 固定提交、依赖、环境重置和评分配置 |
| [Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960) | [资源](https://github.com/few-sh/terminal-wrench) | 固定提交、依赖、环境重置和评分配置 |
| [AgentCanary](https://arxiv.org/abs/2606.10484) | [资源](https://github.com/antgroup/Agent3Sigma-Canary) | 固定提交、依赖、环境重置和评分配置 |
| [SkillJuror](https://arxiv.org/abs/2606.11543) | [资源](https://github.com/zhiyuchen-ai/skill-juror) | 固定提交、依赖、环境重置和评分配置 |
| [A Framework for Evaluating Agentic Skills at Scale](https://arxiv.org/abs/2606.17819) | [资源](https://huggingface.co/datasets/tesslio/task-evals-for-skills) | 链接未回读成功，先查可访问性 |
| [SafeClawBench](https://arxiv.org/abs/2606.18356) | [资源](https://huggingface.co/datasets/sairights/safeclawbench) | 数据版本、使用许可、样本与论文对应关系 |
| [StaminaBench](https://arxiv.org/abs/2606.19613) | [资源](https://github.com/amazon-science/StaminaBench) | 固定提交、依赖、环境重置和评分配置 |
| [Skill Coverage](https://arxiv.org/abs/2606.20659) | [资源](https://shuaijiumei.github.io/skillcoverage/) | 固定提交、依赖、环境重置和评分配置 |
| [TraceView](https://arxiv.org/abs/2606.22110) | [资源](https://github.com/SOAR-Lab/agent-traj-visualization) | 固定提交、依赖、环境重置和评分配置 |
| [GroundEval](https://arxiv.org/abs/2606.22737) | [资源](https://github.com/tenurehq/groundeval) | 固定提交、依赖、环境重置和评分配置 |
| [MemAudit](https://arxiv.org/abs/2606.24595) | [资源](https://github.com/sora1998/MemProbe) | 固定提交、依赖、环境重置和评分配置 |
| [Beyond Function Calling](https://arxiv.org/abs/2606.25819) | [资源](https://github.com/Foreverskyou/ToolBench-X) | 固定提交、依赖、环境重置和评分配置 |
| [Life After Benchmark Saturation](https://arxiv.org/abs/2606.26158) | [资源](https://github.com/nnadgi01/corebench-analysis) | 固定提交、依赖、环境重置和评分配置 |
| [How Much Static Structure Do Code Agents Need? A Study of Deterministic Anchoring](https://arxiv.org/abs/2606.26979) | [资源](https://github.com/mathieu0905/Code-Anchor) | 固定提交、依赖、环境重置和评分配置 |
| [Building to the Test](https://arxiv.org/abs/2606.28430) | [资源](https://github.com/yanuoma/b2t) | 固定提交、依赖、环境重置和评分配置 |
| [SWE-Together](https://arxiv.org/abs/2606.29957) | [资源](https://github.com/Togetherbench/SWE-Together) | 固定提交、依赖、环境重置和评分配置 |
| [LongDS-Bench](https://arxiv.org/abs/2605.30434) | [资源](https://github.com/zjunlp/DataMind) | 固定提交、依赖、环境重置和评分配置 |
| [What Breaks When LLMs Code? Characterizing Operational Safety Failures of Agentic Code Assistants](https://arxiv.org/abs/2605.30777) | [资源](https://github.com/resaid-lab/what_breaks_when_LLMs_code) | 链接未回读成功，先查可访问性 |

另见[机会登记](opportunities.md)和[日志](search-log.md)。本轮不生成季度、半年或趋势结论。
