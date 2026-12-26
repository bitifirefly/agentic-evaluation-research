# M07-R1 检索日志 · 2026-12-26

目标为 UTC [2026-07-01, 2026-08-01)。回溯检索，服务不保证遵守站点和日期运算符。以候选身份与原始事件分流。下述数均为发现阶段流量。

## 入口与分流

- main 1b7689275aa50b21b30936937a2295cf6e1c97ff。Issue #1 及评论、开放 PR、代码索引 M07 / Codex 和目标文件检查均未找到已启动的七月交接。未见专用协作规范。已读仓库指引、四项研究规范、六月报告与工作文件、趋势协议及 schema。未重复冻结六月。
- [正式目录](../../../../docs/data/catalog.json) 295项全量审计见 candidates.json 的 catalog_audit。date 七月42项，其中34条较早编号，4条七月编号，4条无编号。全库再得5条其他日期的七月编号。并集47项。另查所有无编号且无首发字段的26项（m0–25）。按无版本编号、DOI、规范化题名匹配并人工审查近似别名。自动队列323项中7条2607，全部另标 automatic。上半年六份 screening 的13条 pending 逐项保留在 history_pending。
- 检索服务共492式，首批可解析结果块4137个（含重复和无关项），46式未返回可读结果。原始文本出现246种七月编号，包括查询回显、参考文献和相邻条目，不能当作论文数。正文专项 l0–19 返回范围越界，单独以七月编号反查。每式请求最多15项，服务无可靠分页。一般预算4600 token，团队1800，补检约2100–3600。摘要直接打开失败时再试 v1、题名和索引。片段不足以晋升正式样本。原始 PDF 未上传，未执行论文代码。
- q/h/e 为摘要页、HTML、开放网页三种查法，l 为全文专项。b 为数据库、会议、引用与边界，m 为目录，t 为团队，s/a/v/z/r/x/y/p/u/c 为定向题名、版本、机构与边界回查。正式来源入口及 DOI 见各记录 sources。queries 记录检索结果含该编号的式号或人工关联，出现编号不保证该式提供了有效证据。
- 使用站点检索覆盖 OpenReview、OpenAlex、Semantic Scholar、Crossref、ACL Anthology、ACM、IEEE、DBLP、PMLR、USENIX 等，未对数据库 API 做全量翻页。OpenReview 未定位 AgentSuite 首个公开时间。b2、b11 未取得相应主站直接命中，b16 无结果。会议信息可能仅为日程、索引或作者自述，不能据此推断首次公开或同行评审。55个团队逐一用目录域名及名称检索，41式返回含目标主机的 URL，其余未证实该站命中。官网成果列表未逐一穷查。加入清单外实验室和按方法反查结果。

## 月表复核

[cs.SE](https://arxiv.org/list/cs.SE/2026-07?skip=0&show=2000) 首屏和每50项至 skip=800，部分失败或截断，交换参数及100项重试，最终用 show=2000 大页按首段、行3860及7090合并，序号1–808齐全。[cs.MA](https://arxiv.org/list/cs.MA/2026-07?skip=0&show=2000) 首屏及50项分段至300，部分失败，改读大页得到1–315。按各自编号去重后并集1101项。标题粗筛式为 `t=>/agent|harness|skill[s ]|mcp|swe-bench/i.test(t)&&/evaluat|bench|test|reliab|risk|safe|fault|fail|robust|diagnos|verif|secur|monitor|assur|trust|regress|trac|assess|behavio|bug|measur|audit|recover|govern|enforce|supervis|drift|compaction/i.test(t)`，分别命中123和60项，再按评测对象、治理、记忆、运行时、变更与可观测性补查。未对所有标题读摘要。cs.AI、CL、CR、HC、LG仅各看七月首50条，八月cs.SE首50。六月末cs.SE尾页直开失败，使用六月冻结记录和题名搜索。
 
[公告规则](https://info.arxiv.org/help/availability.html)及[标识符](https://info.arxiv.org/help/arxiv_identifier.html)说明提交与公告不同。美国东部夏令时20时对应UTC次日零时。日期只保留可证精度，月末有冲突暂挂。自动元数据 published 仅作提交线索。对月末 2607.28871、29175、29405 等查到八月聚合记录，版本可能不同，不据此直接转月。

参考文献反查 2607.22368 → EdgeBench；2607.27294 → Vera；2607.28871 → EvoOtter、SWE-Doctor、2607.05139。六月 Skill Coverage、Who&When、τ-bench 研究线见 b38–40、c12–15。项目页包括 AgentLTL、AgentSuite、CRUX 等线索。对 M06 的技能充分性、异常恢复和误判问题只做发现，不做跨月归纳。

## 逐式记录

列依次为式号、可解析结果块、文本出现的七月编号、查询。NA 表示没有可用结果，域名命中不可视为完整搜库。编号允许重复出现于多式。

```text
q0	7	2607.18754 2607.12747 2607.07989 2607.27443 2607.14166 2607.25992	site:arxiv.org/abs/2607 LLM agent failure attribution trajectory diagnosis "Jul" 2026
q1	5	2607.22368 2607.05904 2607.14166 2607.20866	site:arxiv.org/abs/2607 agent benchmark validity reward hacking evaluator judge "Jul" 2026
q2	6	2607.14166 2607.13579	site:arxiv.org/abs/2607 agent harness testing fault injection fuzzing coverage "Jul" 2026
q3	7	2607.14166 2607.16946	site:arxiv.org/abs/2607 tool calling agent robustness recovery failures MCP "Jul" 2026
q4	7	2607.14166 2607.16946	site:arxiv.org/abs/2607 multi-agent systems reliability coordination failure "Jul" 2026
q5	8	2607.08716 2607.27773 2607.21962 2607.07666 2607.25992 2607.16946	site:arxiv.org/abs/2607 agent memory consistency long horizon evaluation "Jul" 2026
q6	6	2607.14166 2607.06786 2607.20712 2607.18731	site:arxiv.org/abs/2607 runtime verification agent policy enforcement monitor "Jul" 2026
q7	7	2607.01793 2607.04686 2607.20121 2607.27294 2607.20982 2607.05775 2607.14166	site:arxiv.org/abs/2607 LLM agents safety evaluation tool use benchmark "Jul" 2026
q8	4	2607.14166 2607.06786 2607.18886	site:arxiv.org/abs/2607 agent regression test production observability "Jul" 2026
q9	8	2607.06195 2607.11042 2607.06873 2607.16345 2607.14166 2607.06233 2607.24000	site:arxiv.org/abs/2607 agent test generation test oracle agentic workflows "Jul" 2026
q10	7	2607.28367 2607.28074 2607.16946	site:arxiv.org/abs/2607 computer use web agents evaluation benchmark reproducibility "Jul" 2026
q11	7	2607.20866 2607.16946	site:arxiv.org/abs/2607 agent simulation user simulator evaluation tau bench "Jul" 2026
q12	9	2607.13579 2607.25011	site:arxiv.org/abs/2607 agent skills testing benchmark harness "Jul" 2026
q13	5	2607.28874 2607.14166 2607.20680	site:arxiv.org/abs/2607 agent reliability uncertainty calibration selective intervention "Jul" 2026
q14	6	2607.14166 2607.20680	site:arxiv.org/abs/2607 agent benchmark stateful enterprise side effects "Jul" 2026
q15	5	2607.09345 2607.14166 2607.14816 2607.18886	site:arxiv.org/abs/2607 coding agents benchmark contamination flaky tests "Jul" 2026
q16	5	2607.06233 2607.14166 2607.20866 2607.25781 2607.18731	site:arxiv.org/abs/2607 agent trajectory process verification error localization "Jul" 2026
q17	6	2607.14166	site:arxiv.org/abs/2607 agent evaluation security sandbox monitoring "Jul" 2026
q18	7	2607.20866	site:arxiv.org/abs/2607 agentic planning benchmark evaluation environment drift "Jul" 2026
q19	10	2607.14166 2607.16946 2607.25011	site:arxiv.org/abs/2607 multi-turn agent policy compliance evaluation "Jul" 2026
l0	15	2607.12747	LLM agent failure attribution trajectory diagnosis after:2026-06-30 before:2026-08-01
l1	15	2607.22368	agent benchmark validity reward hacking evaluator judge after:2026-06-30 before:2026-08-01
l2	15	2607.28271	agent harness testing fault injection fuzzing coverage after:2026-06-30 before:2026-08-01
l3	15		tool calling agent robustness recovery failures MCP after:2026-06-30 before:2026-08-01
l4	15		multi-agent systems reliability coordination failure after:2026-06-30 before:2026-08-01
l5	15		agent memory consistency long horizon evaluation after:2026-06-30 before:2026-08-01
l6	15		runtime verification agent policy enforcement monitor after:2026-06-30 before:2026-08-01
l7	15	2607.21635 2607.14285	LLM agents safety evaluation tool use benchmark after:2026-06-30 before:2026-08-01
l8	15		agent regression test production observability after:2026-06-30 before:2026-08-01
l9	15	2607.11042 2607.06195	agent test generation test oracle agentic workflows after:2026-06-30 before:2026-08-01
l10	15		computer use web agents evaluation benchmark reproducibility after:2026-06-30 before:2026-08-01
l11	15	2607.20536	agent simulation user simulator evaluation tau bench after:2026-06-30 before:2026-08-01
l12	15		agent skills testing benchmark harness after:2026-06-30 before:2026-08-01
l13	15		agent reliability uncertainty calibration selective intervention after:2026-06-30 before:2026-08-01
l14	15	2607.25987 2607.25398	agent benchmark stateful enterprise side effects after:2026-06-30 before:2026-08-01
l15	15	2607.07946	coding agents benchmark contamination flaky tests after:2026-06-30 before:2026-08-01
l16	15		agent trajectory process verification error localization after:2026-06-30 before:2026-08-01
l17	15		agent evaluation security sandbox monitoring after:2026-06-30 before:2026-08-01
l18	15		agentic planning benchmark evaluation environment drift after:2026-06-30 before:2026-08-01
l19	15	2607.12619	multi-turn agent policy compliance evaluation after:2026-06-30 before:2026-08-01
h0	8	2607.12747 2607.18754 2607.07989 2607.27443 2607.06233 2607.14166	site:arxiv.org/html/2607 LLM agent failure attribution trajectory diagnosis
h1	9	2607.22368 2607.05904 2607.20866	site:arxiv.org/html/2607 agent benchmark validity reward hacking evaluator judge
h2	8	2607.14166	site:arxiv.org/html/2607 agent harness testing fault injection fuzzing coverage
h3	7	2607.14166	site:arxiv.org/html/2607 tool calling agent robustness recovery failures MCP
h4	9	2607.14166 2607.06786 2607.20772	site:arxiv.org/html/2607 multi-agent systems reliability coordination failure
h5	7	2607.08716 2607.25992	site:arxiv.org/html/2607 agent memory consistency long horizon evaluation
h6	9	2607.14166	site:arxiv.org/html/2607 runtime verification agent policy enforcement monitor
h7	7	2607.20121 2607.27294 2607.05775 2607.20982 2607.14166	site:arxiv.org/html/2607 LLM agents safety evaluation tool use benchmark
h8	9	2607.24000	site:arxiv.org/html/2607 agent regression test production observability
h9	13	2607.06195 2607.11042 2607.24000 2607.05031	site:arxiv.org/html/2607 agent test generation test oracle agentic workflows
h10	7	2607.17288	site:arxiv.org/html/2607 computer use web agents evaluation benchmark reproducibility
h11	10		site:arxiv.org/html/2607 agent simulation user simulator evaluation tau bench
h12	7	2607.28200 2607.17288	site:arxiv.org/html/2607 agent skills testing benchmark harness
h13	6	2607.28874 2607.14166	site:arxiv.org/html/2607 agent reliability uncertainty calibration selective intervention
h14	7	2607.14166	site:arxiv.org/html/2607 agent benchmark stateful enterprise side effects
h15	8	2607.24000 2607.14816 2607.14166	site:arxiv.org/html/2607 coding agents benchmark contamination flaky tests
h16	9	2607.10933 2607.13579 2607.14166	site:arxiv.org/html/2607 agent trajectory process verification error localization
h17	8	2607.14166 2607.09954	site:arxiv.org/html/2607 agent evaluation security sandbox monitoring
h18	12	2607.20866 2607.17288	site:arxiv.org/html/2607 agentic planning benchmark evaluation environment drift
h19	7	2607.14166 2607.13579	site:arxiv.org/html/2607 multi-turn agent policy compliance evaluation
e0	11	2607.01061 2607.22293 2607.28609 2607.07663 2607.14327 2607.08740	LLM agent failure attribution trajectory diagnosis "2607." arxiv "July 2026"
e1	7	2607.28609 2607.07663 2607.21324	agent benchmark validity reward hacking evaluator judge "2607." arxiv "July 2026"
e2	12	2607.07663 2607.28568 2607.28609 2607.10695 2607.28887 2607.00462 2607.21461 2607.13766 2607.04867 2607.22677	agent harness testing fault injection fuzzing coverage "2607." arxiv "July 2026"
e3	10	2607.28887 2607.07946 2607.10891 2607.01061	tool calling agent robustness recovery failures MCP "2607." arxiv "July 2026"
e4	8	2607.21324 2607.22293 2607.07663 2607.01061	multi-agent systems reliability coordination failure "2607." arxiv "July 2026"
e5	11	2607.14327 2607.21324 2607.01061 2607.08740 2607.26113 2607.22677 2607.13766 2607.12199 2607.22293	agent memory consistency long horizon evaluation "2607." arxiv "July 2026"
e6	10	2607.13766 2607.07663 2607.28609 2607.21461	runtime verification agent policy enforcement monitor "2607." arxiv "July 2026"
e7	8	2607.21324 2607.26113 2607.07946 2607.07663	LLM agents safety evaluation tool use benchmark "2607." arxiv "July 2026"
e8	10	2607.21324 2607.22677 2607.28568 2607.10695	agent regression test production observability "2607." arxiv "July 2026"
e9	10	2607.01061 2607.13766 2607.22677 2607.07946 2607.06000 2607.28609 2607.28887	agent test generation test oracle agentic workflows "2607." arxiv "July 2026"
e10	8	2607.21324 2607.07946 2607.01061 2607.12199 2607.26113	computer use web agents evaluation benchmark reproducibility "2607." arxiv "July 2026"
e11	11	2607.21324 2607.26113 2607.25672 2607.22677 2607.11822 2607.28609 2607.27506 2607.15705	agent simulation user simulator evaluation tau bench "2607." arxiv "July 2026"
e12	10	2607.07663 2607.07946 2607.21324 2607.01061 2607.28609 2607.13766	agent skills testing benchmark harness "2607." arxiv "July 2026"
e13	12	2607.11822 2607.08654 2607.06000 2607.10695	agent reliability uncertainty calibration selective intervention "2607." arxiv "July 2026"
e14	11	2607.22957 2607.12199 2607.15705 2607.22677 2607.17799 2607.08920 2607.10695 2607.29677 2607.27506	agent benchmark stateful enterprise side effects "2607." arxiv "July 2026"
e15	8	2607.07946 2607.28887 2607.21324 2607.29677 2607.27506	coding agents benchmark contamination flaky tests "2607." arxiv "July 2026"
e16	13	2607.01061 2607.13766 2607.22293 2607.06370 2607.28422 2607.28887 2607.09959	agent trajectory process verification error localization "2607." arxiv "July 2026"
e17	12	2607.12199 2607.21324 2607.06000 2607.22957 2607.13766 2607.10695 2607.22677 2607.14327	agent evaluation security sandbox monitoring "2607." arxiv "July 2026"
e18	9	2607.01061 2607.21324 2607.13766 2607.28609 2607.22677	agentic planning benchmark evaluation environment drift "2607." arxiv "July 2026"
e19	10	2607.13766 2607.21324 2607.12199 2607.22677	multi-turn agent policy compliance evaluation "2607." arxiv "July 2026"
b0	7		site:openreview.net "agents" "evaluation" reliability July 2026 LLM
b1	8		site:openalex.org "agents" "evaluation" reliability July 2026 LLM
b2	8		site:semanticscholar.org "agents" "evaluation" reliability July 2026 LLM
b3	7		site:crossref.org "agents" "evaluation" reliability July 2026 LLM
b4	13		site:aclanthology.org "agents" "evaluation" reliability July 2026 LLM
b5	6		site:dl.acm.org "agents" "evaluation" reliability July 2026 LLM
b6	6		site:ieeexplore.ieee.org "agents" "evaluation" reliability July 2026 LLM
b7	8		site:dblp.org "agents" "evaluation" reliability July 2026 LLM
b8	13		site:proceedings.mlr.press "agents" "evaluation" reliability July 2026 LLM
b9	7		site:usenix.org "agents" "evaluation" reliability July 2026 LLM
b10	7		site:icml.cc "agents" "evaluation" reliability July 2026 LLM
b11	6		site:iclr.cc "agents" "evaluation" reliability July 2026 LLM
b12	11		site:neurips.cc "agents" "evaluation" reliability July 2026 LLM
b13	6		site:conf.researchr.org "agents" "evaluation" reliability July 2026 LLM
b14	8		site:aaai.org "agents" "evaluation" reliability July 2026 LLM
b15	7		site:ijcai.org "agents" "evaluation" reliability July 2026 LLM
b16	NA		site:aamas2026.org "agents" "evaluation" reliability July 2026 LLM
b17	7		site:ndss-symposium.org "agents" "evaluation" reliability July 2026 LLM
b18	7		site:ieee-security.org "agents" "evaluation" reliability July 2026 LLM
b19	10		ISSTA 2026 "LLM agents" testing reliability July proceedings
b20	12		ICSE 2026 "LLM agents" testing reliability July proceedings
b21	11		FSE 2026 "LLM agents" testing reliability July proceedings
b22	14		ASE 2026 "LLM agents" testing reliability July proceedings
b23	8		ICST 2026 "LLM agents" testing reliability July proceedings
b24	7		CHI 2026 "LLM agents" testing reliability July proceedings
b25	7		CCS 2026 "LLM agents" testing reliability July proceedings
b26	14		ACL 2026 "LLM agents" testing reliability July proceedings
b27	15		EMNLP 2026 "LLM agents" testing reliability July proceedings
b28	9		NAACL 2026 "LLM agents" testing reliability July proceedings
b29	12		"AgentSuite" arxiv OpenReview date preprint
b30	15		"Capable language models can outgrow the benefits of collaboration" arxiv OpenReview date preprint
b31	15		"Scaling Collaborative Effort with Agents" arxiv OpenReview date preprint
b32	14		"CAR-bench" arxiv OpenReview date preprint
b33	15		"RefineAct" runtime verification publication
b34	15		"AgentBreaker" web agents paper 2026
b35	7	2607.28986 2607.29886	site:arxiv.org/abs/2608 agent evaluation "31 Jul 2026"
b36	6		site:arxiv.org/abs/2606 "30 Jun 2026" agent benchmark
b37	6	2607.00271 2607.00266 2607.00241 2607.00110	site:arxiv.org/abs/2607 "30 Jun 2026" agent
b38	4		site:arxiv.org/abs/2607 "Skill Coverage" agents testing
b39	6	2607.09996	site:arxiv.org/abs/2607 "Who&When" failure attribution
b40	2		site:arxiv.org/abs/2607 "tau-bench" simulator reliability
b41	13	2607.06195	"LogicHunter" ISSTA DOI
b42	14		"Towards a Science of Scaling Agent Systems" Kim 260 configurations
b43	5		site:arxiv.org help announcement schedule submission UTC identifier
t0	1		site:sage.cs.princeton.edu "Princeton SAgE" agents evaluation reliability "July" 2026
t1	1		site:yilinglou.github.io "UIUC" agents evaluation reliability "July" 2026
t2	2		site:chenzhenpeng18.github.io "Tsinghua" agents evaluation reliability "July" 2026
t3	3		site:conf.researchr.org "Tulane" agents evaluation reliability "July" 2026
t4	6		site:www.microsoft.com "Microsoft Research" agents evaluation reliability "July" 2026
t5	7		site:research.ibm.com "IBM Research" agents evaluation reliability "July" 2026
t6	4		site:sky.cs.berkeley.edu "UC Berkeley" agents evaluation reliability "July" 2026
t7	4		site:github.com "ETH Zurich" agents evaluation reliability "July" 2026
t8	3		site:rdi.berkeley.edu "UC Berkeley" agents evaluation reliability "July" 2026
t9	4		site:www.cs.cmu.edu "CMU" agents evaluation reliability "July" 2026
t10	8		site:metr.org "METR" agents evaluation reliability "July" 2026
t11	NA		site:jxzhangjhu.github.io "Salesforce AI Research" agents evaluation reliability "July" 2026
t12	NA		site:www.nanda-lab.ca "University of Ottawa Nanda Lab / Lero" agents evaluation reliability "July" 2026
t13	4		site:cse.hkust.edu.hk "HKUST" agents evaluation reliability "July" 2026
t14	1		site:mcislab.github.io "Queen’s University" agents evaluation reliability "July" 2026
t15	2		site:miso.es "Universidad Autónoma de Madrid" agents evaluation reliability "July" 2026
t16	4		site:conf.researchr.org "Huazhong University of Science and Technology" agents evaluation reliability "July" 2026
t17	6		site:www.shinhwei.com "Concordia University" agents evaluation reliability "July" 2026
t18	6		site:arxiv.org "ECNU" agents evaluation reliability "July" 2026
t19	4		site:arxiv.org "CMU" agents evaluation reliability "July" 2026
t20	NA		site:ids.nus.edu.sg "NUS IDS / USTC AlphaLab" agents evaluation reliability "July" 2026
t21	NA		site:akiannillo.github.io "University of Luxembourg" agents evaluation reliability "July" 2026
t22	4		site:arxiv.org "Scale AI" agents evaluation reliability "July" 2026
t23	7	2607.16319	site:arxiv.org "ISCAS" agents evaluation reliability "July" 2026
t24	NA		site:huazhengwang.github.io "Oregon State / Penn State / AG2" agents evaluation reliability "July" 2026
t25	4		site:computing.smu.edu.sg "SMU" agents evaluation reliability "July" 2026
t26	NA		site:zbox1005.github.io "Rutgers" agents evaluation reliability "July" 2026
t27	6		site:pages.cs.wisc.edu "UW–Madison" agents evaluation reliability "July" 2026
t28	6		site:www.cs.columbia.edu "Columbia" agents evaluation reliability "July" 2026
t29	5		site:conf.researchr.org "SMU" agents evaluation reliability "July" 2026
t30	7		site:openai.com "OpenAI" agents evaluation reliability "July" 2026
t31	3		site:alignment.anthropic.com "Anthropic" agents evaluation reliability "July" 2026
t32	5		site:oatml.cs.ox.ac.uk "Oxford" agents evaluation reliability "July" 2026
t33	1		site:vectorinstitute.ai "University of Toronto / Vector Institute" agents evaluation reliability "July" 2026
t34	4		site:research.google "Google Research" agents evaluation reliability "July" 2026
t35	8		site:arxiv.org "UC San Diego" agents evaluation reliability "July" 2026
t36	NA		site:happyeureka.github.io "CMU" agents evaluation reliability "July" 2026
t37	4		site:sail.stanford.edu "Stanford" agents evaluation reliability "July" 2026
t38	8		site:arxiv.org "UC Irvine" agents evaluation reliability "July" 2026
t39	NA		site:arxiv.org "Fudan / Tencent Hunyuan / Tsinghua SIGS" agents evaluation reliability "July" 2026
t40	NA		site:arxiv.org "HKUST (Guangzhou)" agents evaluation reliability "July" 2026
t41	8		site:conf.researchr.org "Purdue" agents evaluation reliability "July" 2026
t42	NA		site:research.tudelft.nl "TU Delft / JetBrains Research" agents evaluation reliability "July" 2026
t43	5		site:conf.researchr.org "SMU" agents evaluation reliability "July" 2026
t44	4		site:2026.aiwareconf.org "Meta" agents evaluation reliability "July" 2026
t45	5		site:conf.researchr.org "University of Toronto" agents evaluation reliability "July" 2026
t46	2		site:conf.researchr.org "KAIST" agents evaluation reliability "July" 2026
t47	1		site:researchportal.hkust.edu.hk "HKUST NLP" agents evaluation reliability "July" 2026
t48	NA		site:agenthijack.github.io "HKBU TMLR" agents evaluation reliability "July" 2026
t49	9		site:www.amazon.science "Amazon Science" agents evaluation reliability "July" 2026
t50	2		site:xlang.ai "XLANG Lab" agents evaluation reliability "July" 2026
t51	NA		site:car-bench.github.io "University of Augsburg / BMW" agents evaluation reliability "July" 2026
t52	1		site:www.hongyidu.ai "Jiaxuan You / Hongyi Du" agents evaluation reliability "July" 2026
t53	NA		site:taubench.com "Sierra / Princeton Language & Intelligence / Toronto" agents evaluation reliability "July" 2026
t54	NA		site:arxiv.org "Meta SuperIntelligence Labs" agents evaluation reliability "July" 2026
m0	11		"AgentInspect: Diagnosing Behavioral Failures in Artificial Intelligence Agents" July 2026 earlier preprint arxiv
m1	11		"Why Do Multi-Agent LLM Systems Fail?" July 2026 earlier preprint arxiv
m2	12		"Emerging Trends in AI Agent Evaluation" July 2026 earlier preprint arxiv
m3	10		"Can frontier AI agents conduct open-ended AI research? Follow-up experiments with GPT-6 Astra and Claude Fable 5.1" July 2026 earlier preprint arxiv
m4	13		"A Survey on Evaluation of LLM-based Agents" July 2026 earlier preprint arxiv
m5	10		"AgentSuite: Toward More Reliable Agent Evaluation with a Component-Based Benchmark Auditing Pipeline" July 2026 earlier preprint arxiv
m6	9		"Impact of modeling assumptions on time horizon results" July 2026 earlier preprint arxiv
m7	10		"Many SWE-bench-Passing PRs Would Not Be Merged into Main" July 2026 earlier preprint arxiv
m8	13		"Agent-Testing Agent: A Meta-Agent for Automated Testing and Evaluation of Conversational AI Agents" July 2026 earlier preprint arxiv
m9	9		"Automated end-to-end testing for conversational agents" July 2026 earlier preprint arxiv
m10	8		"Reverse Engineering of Chatbot Behaviour for Automated Testing" July 2026 earlier preprint arxiv
m11	8		"The Scaling Paradox of Tool-Calling LLM Agents Under Realistic MCP Faults" July 2026 earlier preprint arxiv
m12	10		"Understanding Automated Program Repair Agents Through the Lens of Traceability: An Empirical Study" July 2026 earlier preprint arxiv
m13	13		"RefineAct: Automatic Runtime Verification of LLM Agent Actions" July 2026 earlier preprint arxiv
m14	12		"Measuring AI Abilities to Conceal and Detect Off Task Actions" July 2026 earlier preprint arxiv
m15	12		"Measuring and mitigating agent sandbox escape with Siren" July 2026 earlier preprint arxiv
m16	12		"Causal Armor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution" July 2026 earlier preprint arxiv
m17	11		"Capable language models can outgrow the benefits of collaboration" July 2026 earlier preprint arxiv
m18	11		"Scaling Collaborative Effort with Agents" July 2026 earlier preprint arxiv
m19	8		"Time Horizon 1.1" July 2026 earlier preprint arxiv
m20	12		"A Few Pages of Markdown: Committed AI Configuration and Lower Quality Cost after Coding-Agent Adoption" July 2026 earlier preprint arxiv
m21	10		"AgentBreaker: Evaluating Context-Aware Indirect Prompt Injection Risks in Modern Web Agents" July 2026 earlier preprint arxiv
m22	11		"Red-Teaming Coding Agents from a Tool-Invocation Perspective: An Empirical Security Assessment" July 2026 earlier preprint arxiv
m23	7		"RELY-SE: A Dashboard for Measuring Operational Reliability of AI Coding Agents" July 2026 earlier preprint arxiv
m24	10		"CAR-bench: Evaluating the Consistency and Limit-Awareness of LLM Agents under Real-World Uncertainty" July 2026 earlier preprint arxiv
m25	10		"Computer Agent Arena: Toward Human-Centric Evaluation and Analysis of Computer-Use Agents" July 2026 earlier preprint arxiv
s0	12	2607.00345	"Registry-Governed Agent Lifecycle:Completing EDDOps with Evaluation-DrivenRegistration, Promotion, and Retirement on AWS AgentCore" arxiv 2607.00345
s1	15	2607.00990	"SWE-Doctor: Guiding Software Engineering Agents with Runtime Diagnosis from Multi-Faceted Bug Reproduction Tests" arxiv 2607.00990
s2	13	2607.01087	"Cheap Code, Costly Judgment: A Case Study on Governable Agentic Software Engineering" arxiv 2607.01087
s3	15	2607.01136	"Skills Are Not Islands: Measuring Dependency and Risk in Agent Skill Supply Chains" arxiv 2607.01136
s4	15	2607.01211	"Are Performance-Optimization Benchmarks Reliably Measuring Coding Agents?" arxiv 2607.01211
s5	15	2607.02294	"Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions" arxiv 2607.02294
s6	14	2607.02436	"Reasoning effort, not tool access, buys first-try reliability in agentic code generation: an observational study" arxiv 2607.02436
s7	15	2607.02579	"When Not to Write Memory: Governing False Promotion from Correlated Agent Traces" arxiv 2607.02579
s8	14	2607.02599	"AgentLTL: A Trace-Verification Framework for Measuring, Enforcing, and Training Procedural Compliance in Tool-Using LLM Agents" arxiv 2607.02599
s9	13	2607.02606	"ChainSWE: Benchmarking Coding Agents on Multi-Bug Software Maintenance" arxiv 2607.02606
s10	15	2607.02882	"Diagnosis-Driven Automatic Repair for Agentic Workflow via Symbolic Inference" arxiv 2607.02882
s11	14	2607.03510	"CAGE-1: Control, Assurance, and Governance Evaluation for Enterprise Agentic AI" arxiv 2607.03510
s12	11	2607.03525	"GameEngineBench: Full-Session Verification of Coding Agents in a Networked Game Engine" arxiv 2607.03525
s13	13	2607.04034	"The "I Don't Know" Filter: Enhancing Agentic Reliability in Function Calling" arxiv 2607.04034
s14	15	2607.04212	"An Evaluation of Role-Based Multi-Agent Code Generation on Repository-Scale Problems" arxiv 2607.04212
s15	15	2607.04974	"A Comprehensive Study of Implementation Bugs in Multi-modal Agents" arxiv 2607.04974
s16	15	2607.06078	"Collaborative Multi-Agent Testing for Emergent Failure Discovery in Autonomous Driving Systems" arxiv 2607.06078
s17	15	2607.06184	"What Resolve Rate Hides: Trajectory Structure Diagnostics for Coding Agents" arxiv 2607.06184
s18	15	2607.06273	"AgentTether: Graph-Guided Diagnosis and Runtime Intervention for Reliable LLM Agent Operation" arxiv 2607.06273
s19	15	2607.06713	"Reliable and Developer-Aligned Evaluation of Agents for Software Engineering" arxiv 2607.06713
s20	15	2607.08124	"TTHE: Test-Time Harness Evolution" arxiv 2607.08124
s21	13	2607.09510	"Failure is a Process: The Anatomy of CLI Coding Agent Trajectories" arxiv 2607.09510
s22	15	2607.09902	"Do These Violent Delights Have Violent Ends? Measuring the Post-Merge Fate of Agentic Code" arxiv 2607.09902
s23	14	2607.11098	"AgentCheck: A Reproduce-Intervene-Mitigate Workbench for LLM Agents over MCP" arxiv 2607.11098
s24	14	2607.12068	"Beyond Test Presence: Assessing the Quality and Robustness of Agent-Generated Tests in Open-Source Projects" arxiv 2607.12068
s25	15	2607.12469	"Agent-Safety Evaluations as Load-Bearing Evidence: A Vendor-Neutral, Cross-Harness Reconstructability Metric" arxiv 2607.12469
s26	12	2607.13071	"Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes" arxiv 2607.13071
s27	15	2607.13091	"Self-Improving AI Coding Agents Through Accumulated Behavioral Rules: A Closed-Loop Framework" arxiv 2607.13091
s28	15	2607.14336	"Copy-on-Write Scoring: Application-Specific Agent Evaluations" arxiv 2607.14336
s29	15	2607.16740	"Agentic Code Review in the Terminal: A Trajectory-Level Analysis of Behavior, Cost, and Human-Alignment" arxiv 2607.16740
s30	11	2607.17044	"Where Does Agent Reliability Come From? A Cross-Benchmark Decomposition of Verification Loops, Specialist Models, and Scaffolding in a Production Enterprise Agent" arxiv 2607.17044
s31	15	2607.17937	"When and How Context Rot Appears in Coding Agents: A White-Box Study of Agent Skills in Code Auditing" arxiv 2607.17937
s32	11	2607.18316	"Binding Drift in Multi-Step Tool-Augmented Agents" arxiv 2607.18316
s33	11	2607.20478	"Verifier-First Evaluation of Agentic LLMs for Infrastructure-as-Code Generation" arxiv 2607.20478
s34	15	2607.21909	"Claim Plane: Enforceable Change Intents and Dynamic Scope for Parallel Coding Agents" arxiv 2607.21909
s35	15	2607.22015	"Are Production Cloud Skills Adequately Tested? Measuring and Governing Skill Test Adequacy in Practice" arxiv 2607.22015
s36	8	2607.27309	"SIGIL: Skill Compilation for Reliable and Efficient Agent Execution" arxiv 2607.27309
s37	14	2607.27409	"SWE-NFI: Studying and Benchmarking Coding Agents for Non-Functional Improvements" arxiv 2607.27409
s38	15	2607.28871	"Validation Evidence in LLM Repair Agents: How Much of What Passes Actually Tests the Bug?" arxiv 2607.28871
s39	15	2607.29175	"Execution-First Synthetic Tool-Use Trace Generation for LLM Agents" arxiv 2607.29175
s40	13	2607.04958	"Look-Ahead-Freedom as Temporal Non-Interference: A Verifiable Correctness Property for Backtesting and Agentic Trading Pipelines" arxiv 2607.04958
s41	13	2607.06624	"AgentLens: Production-Assessed Trajectory Reviews for Coding Agent Evaluation" arxiv 2607.06624
s42	15	2607.08028	"From Prompts to Contracts: Harness Engineering for Auditable Enterprise LLM Agents" arxiv 2607.08028
s43	15	2607.09016	"SLBench: Evaluating How LLM Agents Follow Logical Relations in Skills" arxiv 2607.09016
s44	14	2607.09711	"EvoClawBench: Can Agents Learn Reusable Skills from Their Own Runs?" arxiv 2607.09711
s45	15	2607.13083	"Phantom Guardrails: When Self-Improving Agent Harnesses Fix Failures That Never Happened" arxiv 2607.13083
s46	15	2607.13396	"Set-shifting Behavioral Test for Harnessed Agents" arxiv 2607.13396
s47	14	2607.17641	"Verify, Repair, Repeat, or Stop? Robust Stopping for Noisy Verify-Repair Loops in LLM Agents" arxiv 2607.17641
s48	12	2607.20759	"IssueTrojanBench: Benchmarking AI Coding Agents Against Malicious Issue Requests" arxiv 2607.20759
s49	15	2607.20911	"Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction" arxiv 2607.20911
s50	15	2607.22569	"Execution-Grounded Security Testing for Coding Agents in Software Engineering Pipelines" arxiv 2607.22569
s51	12	2607.24577	"Evaluating Fuzz Testing for Reinforcement Learning Agents" arxiv 2607.24577
s52	15	2607.25364	"Explanation-Bound Tool Execution for AI Agents: Server-Verified Action Claims Without Trusting Model Rationales" arxiv 2607.25364
s53	15	2607.27636	"HALO: Heterogeneous Admission through Localized Obligations for Safe Agentic Execution" arxiv 2607.27636
s54	12	2607.28545	"ORCA-bench: How Ready Are Language Model Agents for Oncall?" arxiv 2607.28545
s55	15	2607.29405	"Beyond Component Testing: Validating Agentic AI Systems" arxiv 2607.29405
a0	15	2607.13465	"DevicesWorld: Benchmarking Cross-Device Agents in Heterogeneous Environments" 2607.13465 authors arxiv
a1	15	2607.13705	"AgentCompass: A Unified Evaluation Infrastructure for Agent Capabilities" 2607.13705 authors arxiv
a2	15	2607.14573	"Alipay-PIBench: A Realistic Payment Integration Benchmark for Coding Agents" 2607.14573 authors arxiv
a3	15	2607.14642	"MCPEvol-Bench: Benchmarking LLM Agent Performance Across Dynamic Evolutions of MCP Servers" 2607.14642 authors arxiv
a4	15	2607.14890	"Proof-or-Stop: Don't Trust the Agent, Trust the Evidence -- Loop Engineering for Verifiable Evidence-Gated Lifecycle Control" 2607.14890 authors arxiv
a5	15	2607.16215	"RAIL Guard: Closing the Evaluation-to-Remediation Gap in Responsible AI for LLM Agents" 2607.16215 authors arxiv
a6	15	2607.27191	"Can AI agents conduct open-ended AI research? Early evidence from two case studies" 2607.27191 authors arxiv
a7	15	2607.06873	"Mining Workflow Graphs for Black-Box Boundary Testing of Conversational LLM Agents" 2607.06873 authors arxiv
a8	14	2607.06195	"LogicHunter: Testing LLM Agent Frameworks with an Agentic Oracle" 2607.06195 authors arxiv
a9	15	2607.15684	"Understanding Agent-Reactive Bugs at the Model-Harness Boundary: An Empirical Study of LLM Agent Issue Reports" 2607.15684 authors arxiv
a10	14	2607.22368	"Do Agent Benchmarks Measure Capability? Protocol Validity in the Age of Agentic AI" 2607.22368 authors arxiv
a11	14	2607.09996	"Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?" 2607.09996 authors arxiv
a12	15	2607.12747	"Tracing Agentic Failure from the Flow of Success" 2607.12747 authors arxiv
a13	13	2607.18754	"AgentDebugX: An Open-Source Toolkit for Failure Observability, Attribution, and Recovery in LLM Agents" 2607.18754 authors arxiv
a14	15	2607.05277	"Untrusted Content Masking for Web Agents with Security Guarantees" 2607.05277 authors arxiv
a15	15	2607.07989	"Who Broke the System? Failure Localization in LLM-Based Multi-Agent Systems" 2607.07989 authors arxiv
a16	15	2607.27443	"Leveraging Trajectory Graphs for Pre-Execution Error Diagnosis in Agentic LLM Systems" 2607.27443 authors arxiv
a17	13	2607.14166	"Stop Means Stop: Measuring and Repairing the Enforcement Gap in Agent-Framework Control Primitives" 2607.14166 authors arxiv
a18	15	2607.25992	"MemLens: A Value-Aware Memory Management System with Interactive Analytics for LLM-based Agents" 2607.25992 authors arxiv
a19	14	2607.05904	"More Convincing, Not More Correct: Self-Play Reward Hacking of Reference-Free LLM Judges" 2607.05904 authors arxiv
a20	15	2607.08716	"Remember When It Matters: Proactive Memory Agent for Long-Horizon Agents" 2607.08716 authors arxiv
a21	15	2607.27773	"ChronoMem: Version Control and Semantic Rollback for Large Language Model Agent Memory" 2607.27773 authors arxiv
a22	15	2607.21962	"Ground Truth First: A Longitudinal Evaluation Instrument for Agent Memory, and the Tenure Crossover in Memory-Architecture Rankings" 2607.21962 authors arxiv
a23	15	2607.07666	"A hierarchical memory architecture overcomes context limits in long-horizon multi-agent computational modeling" 2607.07666 authors arxiv
a24	15	2607.01793	"Safety Testing LLM Agents at Scale: From Risk Discovery to Evidence-Grounded Verification" 2607.01793 authors arxiv
a25	15	2607.04686	"ToolFailBench: Diagnosing Tool-Use Failures in LLM Agents" 2607.04686 authors arxiv
a26	15	2607.20121	"OpenSkillRisk: Benchmarking Agent Safety When Using Real-World Risky Third-Party Skills" 2607.20121 authors arxiv
a27	14	2607.27294	"AgentS4D: Benchmarking Runtime Risks across the Execution Lifecycle of LLM-Based Workspace Agents" 2607.27294 authors arxiv
a28	15	2607.20982	"GuardianAgentBench: Where Agents Fail and How to Guard Them" 2607.20982 authors arxiv
a29	14	2607.05775	"Beyond the Leaderboard: A Synthesis of Tool-Use, Planning, and Reasoning Failures in Large Language Model Agents" 2607.05775 authors arxiv
a30	15	2607.21635	"Toward User-Conditioned Evaluation of Personal LLM Agents under Temporal Interventions" 2607.21635 authors arxiv
a31	15	2607.14285	"ToolAlignBench: Investigating Alignment Conflicts in Tool-Calling Enabled LLMs" 2607.14285 authors arxiv
a32	15	2607.11042	"BackendForge: Benchmarking Agentic End-to-End Code Generation with Backend Services" 2607.11042 authors arxiv
a33	15	2607.16345	"AEVAL: From Anecdotal to Deterministic Testing for Agentic Skill Workflows" 2607.16345 authors arxiv
a34	15	2607.28367	"How Benchmarks Mis-Score Computer-Use Agents" 2607.28367 authors arxiv
a35	15	2607.28074	"Echoverse: Deep, Evolving Environments for Training Computer-Use Agents at Scale" 2607.28074 authors arxiv
a36	15	2607.20536	"AppWorld-UL: Benchmarking Diverse Agent-User Interactions for Tool-Use" 2607.20536 authors arxiv
a37	13	2607.25987	"IH-Benchmark: A Conflict-Centered Benchmark for Instruction-Hierarchy Robustness in Large Language Models" 2607.25987 authors arxiv
a38	15	2607.25398	"HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following" 2607.25398 authors arxiv
a39	13	2607.07946	"DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks" 2607.07946 authors arxiv
a40	15	2607.12619	"Agentic Service-Oriented Computing: A Manifesto for the Next Frontier of Service-Oriented Computing" 2607.12619 authors arxiv
a41	15	2607.22014	"Zero-Shot Mission-Level Evaluation for Aerial MLLM Agents" 2607.22014 authors arxiv
a42	15	2607.08983	"Adaptive Supervision of Coding Agents for Test Generation" 2607.08983 authors arxiv
a43	15	2607.24300	"Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents" 2607.24300 authors arxiv
a44	15	2607.04242	"Progress- and Reliability-Oriented Group Policy Optimization for Agentic Reinforcement Learning" 2607.04242 authors arxiv
a45	15	2607.11185	"SCALECUA: Scaling Computer Use Agents with Verifiable Task Synthesis and Efficient Online RL" 2607.11185 authors arxiv
a46	15	2607.27937	"From Scoring to Acting: Outcome-Verified Comparative Self-Distillation for LLM Agents" 2607.27937 authors arxiv
a47	15	2607.29549	"AMTFV: Agentic Mathematical Tool-Flow Verification for LLM Self-Correction" 2607.29549 authors arxiv
a48	15	2607.17288	"SAGA: Synthetic Agentic Graph Architecture for Temporal Benchmark Generation" 2607.17288 authors arxiv
a49	14	2607.05031	"LLM-Based Test Oracles: Source-of-Authority Taxonomy -- A Systematic Literature Review" 2607.05031 authors arxiv
a50	12	2607.07769 2607.07252	"2606.31372" 2606.31372 authors arxiv
a51	12		"2606.31498" 2606.31498 authors arxiv
a52	12		"2606.15579" 2606.15579 authors arxiv
v0	9	2607.00334	"Managed Autonomy at Runtime: Gear-Based Safety and Governance for Single- and Multi-Agent Cyber-Physical Systems" 2607.00334 arxiv
v1	14	2607.00692	"Self-GC: Self-Governing Context for Long-Horizon LLM Agents" 2607.00692 arxiv
v2	11	2607.01470	"World Feedback for Clinical Agents: Diagnosing RL in FHIR Environments" 2607.01470 arxiv
v3	11	2607.02716	"Evaluating Large Language Models for Decision-Making in Agent-Based Urban Mobility Simulations" 2607.02716 arxiv
v4	8	2607.02814	"SovereignNegotiation-Bench: Evaluating User-Owned Personal Agents In Delegated Bargaining Under Privacy, Consent, Evidence, And Institutional Pressure" 2607.02814 arxiv
v5	9	2607.05318	"PiSAs: Benchmarking Contextual Integrity in Multi-User Agentic Systems" 2607.05318 arxiv
v6	12	2607.07689	"Agent Delivery Engineering Predictive Reliability Framework" 2607.07689 arxiv
v7	13	2607.10811	"Distributed Agent System: Fault-Tolerant Collaboration Among Embodied Agents" 2607.10811 arxiv
v8	11	2607.10814	"Auditing Belief-Conditioned LLM Agents in Hidden-Information Social Deduction Games" 2607.10814 arxiv
v9	9	2607.15434	"Coercion and Deception in AI-to-AI Management: An Agentic Benchmark of Unprompted Escalation" 2607.15434 arxiv
v10	2	2607.27556	"Evaluating Agentic Bioinformatics through Function, Evidence, and Validation" 2607.27556 arxiv
v11	11	2607.19670	"Same Game, Different Story: A Minimal Conservative Strategic Robustness Benchmark for Large Language Model Agents" 2607.19670 arxiv
v12	11	2607.21912	"Reliability-Contagion Feasibility in LLM Multi-Agent Networks" 2607.21912 arxiv
v13	10	2607.22188	"Draining the Energy Commons: Self-Defeating Over-Appropriation as a Coordination Failure in Agentic LLM Collectives" 2607.22188 arxiv
v14	10	2607.22758	"Spectral Dynamics of Semantic Drift in Clinical Multi-Agent Language Model Networks" 2607.22758 arxiv
v15	12	2607.27429	"Auditing Emergent LLM-Agent Collaboration through Cooperation-Obligation Coupling" 2607.27429 arxiv
v16	14	2607.27958	"$Σ$-Mem: An Online Reliability Memory for LLM-based Multi-Agent Systems" 2607.27958 arxiv
v17	8	2607.06001	"Information Limits and Attractor Dynamics in Economies of Frontier LLM Agents: A Pre-Registered Test" 2607.06001 arxiv
v18	11	2607.07097	"Operational Reframing and Approval-Framed Delegation in Multi-Agent LLM Safety" 2607.07097 arxiv
v19	11	2607.07989	"Who Broke the System? Failure Localization in LLM-Based Multi-Agent Systems" 2607.07989 arxiv
v20	13	2607.09766	"Norm Enforcement for AI Agents: Robustly Shaping Behavior in Multi-Agent Systems" 2607.09766 arxiv
v21	12	2607.09770	"Verification of Adaptive Agentic Controllers through Finite Rule Revision" 2607.09770 arxiv
v22	10	2607.09996	"Who&When Pro: Can LLMs Really Attribute Failures in AI Agents?" 2607.09996 arxiv
v23	12	2607.11276	"Automated Textbook Auditing with Multi-Agent LLM Systems" 2607.11276 arxiv
v24	13	2607.12790	"Who Grades the Grader? Co-Evolving Evaluation Metrics and Skills for Self-Improving LLM Agents" 2607.12790 arxiv
v25	10	2607.13998	"The Dynamic Verifiable Multi-Agent Human Agentic Loyalty Loop (DVM-HALL) Model and the Net Human-Agent Score (NHAS) in Autonomous Commerce" 2607.13998 arxiv
v26	10	2607.14256	"Disagreement-Guided Agentic Data Curation for Multimodal Safety" 2607.14256 arxiv
v27	15	2607.14275	"AI Agents Do Not Fail Alone:The Context Fails First" 2607.14275 arxiv
v28	10	2607.14611	"Bad Memory: Evaluating Prompt Injection Risks from Memory in Agentic Systems" 2607.14611 arxiv
v29	11	2607.15095	"Digital Pantheon: Simulating and Auditing Coalition Formation with LLM Agents" 2607.15095 arxiv
v30	13	2607.16109	"The Honest Quorum Problem: Epistemic Byzantine Fault Tolerance for Agentic Infrastructure" 2607.16109 arxiv
v31	10	2607.18548	"Engineering Trustworthy Agentic AI for Critical Systems" 2607.18548 arxiv
v32	10	2607.18659	"Broken Gates: Re-evaluating Web Bot Defenses in the Age of LLM Agents" 2607.18659 arxiv
v33	6	2607.19267	"They'll Verify. They Just Won't Act. How Authority Framing and Laundered Code Turn a Trusted Agentic CI/CD Pipeline Into an Attack Surface" 2607.19267 arxiv
v34	6	2607.19430	"ChannelGuard: From Borrowed Safety to Application-Controlled Defenses in Multi-Agent LLMs" 2607.19430 arxiv
v35	14	2607.21495	"Toward Continuous Assurance for the Democratization of AI Agent Creation in Industry" 2607.21495 arxiv
v36	10	2607.23438	"Separating Capability from Permission: A Governance Framework for Agentic AI Autonomy Levels" 2607.23438 arxiv
v37	12	2607.27484	"Skill Use or Skill Theater? Evaluating the Reasoning Backroom in Skill-Augmented Language Agents" 2607.27484 arxiv
c0	15		"Completion" "Scaling Collaborative Effort with Agents" arxiv 2510
c1	15		"AgentSuite" Suh auditing OpenReview 2026 first publication
c2	1		"AgentSuite" ICML 2026 Suh site:icml.cc
c3	15		"2606.31372" arxiv Failure-Based Testing for Deep Reinforcement Learning Agents
c4	NA		"2606.31498" "Governance Gaps" site:arxiv.org
c5	NA		site:arxiv.org "Your Agent Has a Genome" 2606.15579
c6	9		"AgentBreaker" site:dl.acm.org publication date
c7	NA		"RefineAct" site:dl.acm.org date
c8	11		"Capable language models" Kim collaboration arxiv 2512.08296 260
c9	4		"CAR-bench" site:aclanthology.org
c10	9		"AgentDebugX" site:aclanthology.org
c11	15	2607.06873	"AgentEval" Liting Lin boundary testing project github
c12	1	2607.09996	"Who&When Pro" site:whowhenpro.github.io
c13	15	2607.06624	"AgentLens" production trajectories github regression
c14	15	2607.24300	"Self-Authored Verification" arxiv github
c15	3	2607.22015	"Testing" "Skill Coverage" "production cloud skills" 2607
c16	NA		"Agentic" site:arxiv.org "31 Jul 2026" "2608" benchmark
x0	NA		site:arxiv.org/abs "2607.02882"
x1	NA		site:arxiv.org/abs "2607.27309"
x2	NA		site:arxiv.org/abs "2607.14256"
x3	NA		site:arxiv.org/abs "2607.19267"
x4	NA		site:arxiv.org/abs "2607.19430"
x5	NA		site:arxiv.org/abs "2607.08983"
x6	NA		site:arxiv.org/abs "2606.15579"
x7	NA		site:arxiv.org/abs "2607.27443"
x8	NA		site:arxiv.org/abs "2607.28367"
x9	NA		site:arxiv.org/abs "2607.22015"
x10	NA		site:arxiv.org/abs "2607.07989"
y0	NA		site:arxiv.org/abs "Completion" "Scaling Collaborative Effort" Shen
y1	1	2607.27443	site:arxiv.org "Leveraging Trajectory Graphs" authors diagnosis July
y2	4	2607.25992	site:arxiv.org "MemLens" value aware 2607.25992 authors
y3	5	2607.17288	site:arxiv.org "SAGA" "Synthetic Agentic Graph Architecture" authors
y4	1		site:arxiv.org "Your Agent Has a Genome" authors
y5	7		"2606.31498" announcement July 1 2026 agents
y6	NA		site:arxiv.org/list/cs.SE "2606.31372" July
y7	NA		site:arxiv.org/list/cs.MA "2606.31498"
y8	13		"AgentSuite" agent-suite GitHub Suh ICML arxiv OpenReview "2026"
y9	10	2607.02579	"When Not to Write Memory" before:2026-07-01
y10	14	2607.09711	"EvoClawBench" before:2026-07-01
y11	15	2607.22569	"Execution-Grounded Security Testing" before:2026-07-01
y12	NA		site:arxiv.org/list/cs.SE "2607.29405" 31 Jul 2026
y13	11	2607.18754 2607.18826 2607.23809 2607.16617	"AgentDebugX" preprint "2607.18754" July 2026
y14	NA		site:arxiv.org "Agentic Systems" "31 Jul 2026" 2608 benchmark reliability
z0	14	2607.01213	"RepoRescue: An Empirical Study of LLM Agents on Whole-Repository Compatibility Rescue" arxiv
z1	12	2607.01456	"From Anatomy to Smells: An Empirical Study of SKILL.md in Agent Skills" arxiv
z2	15	2607.03238	"An Empirical Study of Downstream Adaptation for Agent Skills" arxiv
z3	14	2607.17012	"Schema-Bound LLM Control of Scientific Instrumentation through Model Context Protocol Skills" arxiv
z4	14	2607.18347	"A Decision-Centered Reference Architecture for Trustworthy Agentic Commerce" arxiv
z5	14	2607.18970	"Skillware: A Software Ontology and Engineering Lifecycle for Persistent Behavioral Artifacts" arxiv
z6	2	2607.25619	"SkillGate: Cost Efficient Runtime Malicious Skill File Detection in Coding Agents" arxiv
z7	9	2607.26313	"SARC-DQ: Runtime Data-Quality Gating for Agentic AI: Silent Evidence Defects, the Incompetence Shield, and Downstream-Only Remediation" arxiv
z8	13	2607.26819	"A First Look at Coding Agents' Compliance with AI Contribution Rules in Open-Source Communities" arxiv
z9	12	2607.02389	"Steerability via constraints: a substrate for scalable oversight of coding agents" arxiv
z10	15	2607.09493	"Shared Selective Persistent Memory for Agentic LLM Systems" arxiv
z11	8	2607.20972	"Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents" arxiv
z12	8	2607.25566	"ARCHER: Agentic Rule and Compliance Harness for Executable Regulations" arxiv
r0	1	2607.06873	site:arxiv.org "Mining Workflow Graphs for Black-Box Boundary Testing of Conversational LLM Agents"
r1	1	2607.06195	site:arxiv.org "LogicHunter: Testing LLM Agent Frameworks with an Agentic Oracle"
r2	1	2607.18754	site:arxiv.org "AgentDebugX: An Open-Source Toolkit for Failure Observability, Attribution, and Recovery in LLM Agents"
r3	1	2607.05277	site:arxiv.org "Untrusted Content Masking for Web Agents with Security Guarantees"
r4	NA		site:arxiv.org "Who Broke the System? Failure Localization in LLM-Based Multi-Agent Systems"
r5	1	2607.27443	site:arxiv.org "Leveraging Trajectory Graphs for Pre-Execution Error Diagnosis in Agentic LLM Systems"
r6	5	2607.25992	site:arxiv.org "MemLens: A Value-Aware Memory Management System with Interactive Analytics for LLM-based Agents"
r7	1	2607.07666	site:arxiv.org "A hierarchical memory architecture overcomes context limits in long-horizon multi-agent computational modeling"
r8	1	2607.01793	site:arxiv.org "Safety Testing LLM Agents at Scale: From Risk Discovery to Evidence-Grounded Verification"
r9	1	2607.20121	site:arxiv.org "OpenSkillRisk: Benchmarking Agent Safety When Using Real-World Risky Third-Party Skills"
r10	1	2607.20982	site:arxiv.org "GuardianAgentBench: Where Agents Fail and How to Guard Them"
r11	1	2607.21635	site:arxiv.org "Toward User-Conditioned Evaluation of Personal LLM Agents under Temporal Interventions"
r12	1	2607.14285	site:arxiv.org "ToolAlignBench: Investigating Alignment Conflicts in Tool-Calling Enabled LLMs"
r13	1	2607.11042	site:arxiv.org "BackendForge: Benchmarking Agentic End-to-End Code Generation with Backend Services"
r14	1	2607.16345	site:arxiv.org "AEVAL: From Anecdotal to Deterministic Testing for Agentic Skill Workflows"
r15	1	2607.28367	site:arxiv.org "How Benchmarks Mis-Score Computer-Use Agents"
r16	1	2607.28074	site:arxiv.org "Echoverse: Deep, Evolving Environments for Training Computer-Use Agents at Scale"
r17	1	2607.12619	site:arxiv.org "Agentic Service-Oriented Computing: A Manifesto for the Next Frontier of Service-Oriented Computing"
r18	1	2607.22014	site:arxiv.org "Zero-Shot Mission-Level Evaluation for Aerial MLLM Agents"
r19	1	2607.04242	site:arxiv.org "Progress- and Reliability-Oriented Group Policy Optimization for Agentic Reinforcement Learning"
r20	1	2607.29549	site:arxiv.org "AMTFV: Agentic Mathematical Tool-Flow Verification for LLM Self-Correction"
r21	5	2607.17288	site:arxiv.org "SAGA: Synthetic Agentic Graph Architecture for Temporal Benchmark Generation"
r22	10	2607.05031	site:arxiv.org "LLM-Based Test Oracles: Source-of-Authority Taxonomy -- A Systematic Literature Review"
r23	1		site:arxiv.org "Governance Gaps in Agent Interoperability Protocols: What MCP, A2A, and ACP Cannot Express"
r24	1		site:arxiv.org "Your Agent Has a Genome: Sequence-Level Behavioral Analysis and Runtime Governance of LLM-Powered Autonomous Agents"
r25	NA		site:arxiv.org "Diagnosis-Driven Automatic Repair for Agentic Workflow via Symbolic Inference"
r26	2	2607.04034	site:arxiv.org "The "I Don't Know" Filter: Enhancing Agentic Reliability in Function Calling"
r27	1	2607.04212	site:arxiv.org "An Evaluation of Role-Based Multi-Agent Code Generation on Repository-Scale Problems"
r28	1	2607.13091	site:arxiv.org "Self-Improving AI Coding Agents Through Accumulated Behavioral Rules: A Closed-Loop Framework"
r29	1	2607.18316	site:arxiv.org "Binding Drift in Multi-Step Tool-Augmented Agents"
r30	NA		site:arxiv.org "Are Production Cloud Skills Adequately Tested? Measuring and Governing Skill Test Adequacy in Practice"
r31	NA		site:arxiv.org "SIGIL: Skill Compilation for Reliable and Efficient Agent Execution"
r32	1	2607.27409	site:arxiv.org "SWE-NFI: Studying and Benchmarking Coding Agents for Non-Functional Improvements"
r33	1	2607.13083	site:arxiv.org "Phantom Guardrails: When Self-Improving Agent Harnesses Fix Failures That Never Happened"
r34	1	2607.13396	site:arxiv.org "Set-shifting Behavioral Test for Harnessed Agents"
r35	1	2607.13465	site:arxiv.org "DevicesWorld: Benchmarking Cross-Device Agents in Heterogeneous Environments"
r36	1	2607.14573	site:arxiv.org "Alipay-PIBench: A Realistic Payment Integration Benchmark for Coding Agents"
r37	1	2607.16215	site:arxiv.org "RAIL Guard: Closing the Evaluation-to-Remediation Gap in Responsible AI for LLM Agents"
r38	1	2607.19670	site:arxiv.org "Same Game, Different Story: A Minimal Conservative Strategic Robustness Benchmark for Large Language Model Agents"
r39	1	2607.21912	site:arxiv.org "Reliability-Contagion Feasibility in LLM Multi-Agent Networks"
r40	1	2607.22758	site:arxiv.org "Spectral Dynamics of Semantic Drift in Clinical Multi-Agent Language Model Networks"
r41	1	2607.27429	site:arxiv.org "Auditing Emergent LLM-Agent Collaboration through Cooperation-Obligation Coupling"
r42	1	2607.27958	site:arxiv.org "$Σ$-Mem: An Online Reliability Memory for LLM-based Multi-Agent Systems"
r43	1	2607.06001	site:arxiv.org "Information Limits and Attractor Dynamics in Economies of Frontier LLM Agents: A Pre-Registered Test"
r44	1	2607.07097	site:arxiv.org "Operational Reframing and Approval-Framed Delegation in Multi-Agent LLM Safety"
r45	1	2607.09770	site:arxiv.org "Verification of Adaptive Agentic Controllers through Finite Rule Revision"
r46	1	2607.11276	site:arxiv.org "Automated Textbook Auditing with Multi-Agent LLM Systems"
r47	1	2607.13998	site:arxiv.org "The Dynamic Verifiable Multi-Agent Human Agentic Loyalty Loop (DVM-HALL) Model and the Net Human-Agent Score (NHAS) in Autonomous Commerce"
r48	1	2607.14275	site:arxiv.org "AI Agents Do Not Fail Alone:The Context Fails First"
r49	1	2607.14611	site:arxiv.org "Bad Memory: Evaluating Prompt Injection Risks from Memory in Agentic Systems"
r50	1	2607.15095	site:arxiv.org "Digital Pantheon: Simulating and Auditing Coalition Formation with LLM Agents"
r51	1	2607.16109	site:arxiv.org "The Honest Quorum Problem: Epistemic Byzantine Fault Tolerance for Agentic Infrastructure"
r52	2	2607.18548	site:arxiv.org "Engineering Trustworthy Agentic AI for Critical Systems"
r53	NA		site:arxiv.org "They'll Verify. They Just Won't Act. How Authority Framing and Laundered Code Turn a Trusted Agentic CI/CD Pipeline Into an Attack Surface"
r54	NA		site:arxiv.org "ChannelGuard: From Borrowed Safety to Application-Controlled Defenses in Multi-Agent LLMs"
r55	1	2607.21495	site:arxiv.org "Toward Continuous Assurance for the Democratization of AI Agent Creation in Industry"
r56	1	2607.23438	site:arxiv.org "Separating Capability from Permission: A Governance Framework for Agentic AI Autonomy Levels"
r57	1	2607.27484	site:arxiv.org "Skill Use or Skill Theater? Evaluating the Reasoning Backroom in Skill-Augmented Language Agents"
r58	1	2607.01456	site:arxiv.org "From Anatomy to Smells: An Empirical Study of SKILL.md in Agent Skills"
r59	1	2607.18347	site:arxiv.org "A Decision-Centered Reference Architecture for Trustworthy Agentic Commerce"
r60	1	2607.18970	site:arxiv.org "Skillware: A Software Ontology and Engineering Lifecycle for Persistent Behavioral Artifacts"
r61	1	2607.26313	site:arxiv.org "SARC-DQ: Runtime Data-Quality Gating for Agentic AI: Silent Evidence Defects, the Incompetence Shield, and Downstream-Only Remediation"
r62	1	2607.26819	site:arxiv.org "A First Look at Coding Agents' Compliance with AI Contribution Rules in Open-Source Communities"
p0	5		"10.1109/ACCESS.2026.3740448" publication date Khan
p1	NA		site:openreview.net "AgentSuite" "Suh" 2026 COBA
p2	1		site:proceedings.mlr.press agent auditing "AgentSuite" 2026
p3	9		site:aclanthology.org "AgentDebugX" doi
p4	NA		site:dl.acm.org "RefineAct" 3834409
p5	9		site:dl.acm.org "AgentBreaker" 3832165 published date
p6	NA		site:openalex.org "LogicHunter" 3832142
p7	NA		site:semanticscholar.org "AgentTether" 2026
p8	8	2607.28871 2607.28942	"2607.28871" "Aug" validation evidence arxiv announced July
p9	5	2607.29405 2607.29320 2607.29087 2607.29626 2607.29468 2607.28990 2607.28802	"2607.29405" "August" arxiv July
p10	6	2607.14166	site:arxiv.org/list/cs.SE/2026-08 agents July 31
p11	5		site:arxiv.org/list/cs.SE/2026-06 "Governance Gaps"
p12	12		"Scaling Collaborative Effort" arxiv Shen paper 2025 ID 2510.
p13	10		"Observability and Fault Injection" multi agents ICST 2026 paper author release date
p14	NA		site:arxiv.org "Agentic" "2608" evaluation agents
u0	2	2607.28367 2607.28379 2607.28377 2607.28373 2607.28375	"2607.28367" arxiv "Aug 03 2026" cs July 31
u1	3	2607.28074 2607.28073 2607.28070 2607.28041	"2607.28074" arxiv "Aug 03 2026" cs July 31
u2	5	2607.29549 2607.29595 2607.29594 2607.29559 2607.29585 2607.29535	"2607.29549" arxiv "Aug 03 2026" cs July 31
u3	7	2607.29175 2607.29178 2607.29177 2607.29174	"2607.29175" arxiv "Aug 03 2026" cs July 31
u4	3	2607.28545 2607.28550 2607.28542 2607.28531 2607.28554 2607.28548 2607.28557	"2607.28545" arxiv "Aug 03 2026" cs July 31
u5	5	2607.29405	"2607.29405" arxiv "Aug 03 2026" cs July 31
```

## 团队对应与目标主机命中

- t0 · [sage](https://sage.cs.princeton.edu/) · 见目标主机
- t1 · [uiuc](https://yilinglou.github.io/publication.html) · 见目标主机
- t2 · [tsinghua](https://chenzhenpeng18.github.io/publication) · 见目标主机
- t3 · [tulane](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/83/AgentInspect-Diagnosing-Behavioral-Failures-in-Artificial-Intelligence-Agents) · 见目标主机
- t4 · [msr](https://www.microsoft.com/en-us/research/publication/agentrx-diagnosing-ai-agent-failures-from-execution-trajectories/) · 见目标主机
- t5 · [ibm](https://research.ibm.com/publications/tangent-an-empirical-study-of-testing-practices-for-llm-based-agent-applications) · 见目标主机
- t6 · [berkeley](https://sky.cs.berkeley.edu/project/mast/) · 见目标主机
- t7 · [eth](https://github.com/ethz-spylab) · 见目标主机
- t8 · [berkeley-rdi](https://rdi.berkeley.edu/agentx-agentbeats) · 见目标主机
- t9 · [cmu-neulab](https://www.cs.cmu.edu/~neulab/publications.html) · 见目标主机
- t10 · [metr](https://metr.org/) · 见目标主机
- t11 · [salesforce](https://jxzhangjhu.github.io/) · 未确认，待补
- t12 · [nanda-lero](https://www.nanda-lab.ca/team/director) · 未确认，待补
- t13 · [hkust-castle](https://cse.hkust.edu.hk/pg/research/projects/scc/castle/) · 见目标主机
- t14 · [queens-sail](https://mcislab.github.io/publications.html) · 见目标主机
- t15 · [uam-miso](https://miso.es/) · 见目标主机
- t16 · [hust-haoyu](https://conf.researchr.org/track/issta-2026/issta-2026-research-papers) · 见目标主机
- t17 · [concordia-tan](https://www.shinhwei.com/) · 见目标主机
- t18 · [ecnu-agent-testing](https://arxiv.org/html/2604.05289v1) · 见目标主机
- t19 · [cmu-raghunathan](https://arxiv.org/html/2606.08960v1) · 见目标主机
- t20 · [nus-ids-ustc](https://ids.nus.edu.sg/publications.html) · 未确认，待补
- t21 · [lux-sedan](https://akiannillo.github.io/2026-10-27-CHAOS-MAS-funded/) · 未确认，待补
- t22 · [scale-eval](https://arxiv.org/html/2609.34262v1) · 见目标主机
- t23 · [iscas-harness](https://arxiv.org/html/2604.22708v1) · 见目标主机
- t24 · [osu-ag2](https://huazhengwang.github.io/) · 未确认，待补
- t25 · [smu-pang](https://computing.smu.edu.sg/newsletter/pre-conference-talk-qiao-hezhe-verifymas-hypothesis-verification-failure-attribution-llm) · 见目标主机
- t26 · [rutgers-tang](https://zbox1005.github.io/agent-foresight/) · 未确认，待补
- t27 · [uw-sharon-li](https://pages.cs.wisc.edu/~sharonli/index.html) · 见目标主机
- t28 · [columbia-apr](https://www.cs.columbia.edu/~junfeng/papers/apr-agents/) · 见目标主机
- t29 · [smu-runtime](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/29/AgentSpec-Customizable-Runtime-Enforcement-for-Safe-and-Reliable-LLM-Agents) · 见目标主机
- t30 · [openai-monitorability](https://openai.com/safety-alignment/monitorability-evals/) · 见目标主机
- t31 · [anthropic-safeguards](https://alignment.anthropic.com/) · 见目标主机
- t32 · [oxford-oatml](https://oatml.cs.ox.ac.uk/publications/202603_Davies_PromptInjections.html) · 见目标主机
- t33 · [toronto-vector](https://vectorinstitute.ai/team/sheila-mcilraith/) · 见目标主机
- t34 · [google-agent-security](https://research.google/people/107150/) · 见目标主机
- t35 · [ucsd-agent-memory](https://arxiv.org/html/2602.22769v1) · 见目标主机
- t36 · [cmu-cooperation](https://happyeureka.github.io/coop2/) · 未确认，待补
- t37 · [stanford-salt](https://sail.stanford.edu/blog/iclr-2026/) · 见目标主机
- t38 · [uci-cohere](https://arxiv.org/html/2601.17087v1) · 见目标主机
- t39 · [fudan-compaction](https://arxiv.org/html/2611.25673v1) · 未确认，待补
- t40 · [hkustgz-memory](https://arxiv.org/html/2605.18421v1) · 未确认，待补
- t41 · [purdue-specops](https://conf.researchr.org/profile/icse-2026/xiangyuzhang) · 见目标主机
- t42 · [delft-jetbrains](https://research.tudelft.nl/en/organisations/software-engineering/publications/) · 未确认，待补
- t43 · [smu-process](https://conf.researchr.org/details/icse-2026/icse-2026-research-track/98/Beyond-Final-Code-A-Process-Oriented-Error-Analysis-of-Software-Development-Agents-i) · 见目标主机
- t44 · [meta-wink](https://2026.aiwareconf.org/details/aiware-2026-papers/26/Recovering-from-Misbehaviors-in-Coding-Agents) · 见目标主机
- t45 · [toronto-chaos](https://conf.researchr.org/details/ase-2026/trust-2026-papers/12/AgentChaosBench-Benchmarking-External-Fault-Detection-and-Localization-in-Agentic-Sy) · 见目标主机
- t46 · [kaist-agent-security](https://conf.researchr.org/details/issta-2026/issta-2026-research-papers/74/AgentBreaker-Evaluating-Context-Aware-Indirect-Prompt-Injection-Risks-in-Modern-Web-) · 见目标主机
- t47 · [hkust-nlp](https://researchportal.hkust.edu.hk/en/publications/loca-bench-benchmarking-language-agents-under-controllable-and-ex/) · 见目标主机
- t48 · [hkbu-tmlr](https://agenthijack.github.io/) · 未确认，待补
- t49 · [amazon-agent-eval](https://www.amazon.science/publications/traject-bench-a-trajectory-aware-benchmark-for-evaluating-agentic-tool-use) · 见目标主机
- t50 · [xlang](https://xlang.ai/publications) · 见目标主机
- t51 · [augsburg-bmw](https://car-bench.github.io/car-bench/) · 未确认，待补
- t52 · [uiuc-protocol](https://www.hongyidu.ai/papers/protocolbench) · 见目标主机
- t53 · [sierra-tau](https://taubench.com/) · 未确认，待补
- t54 · [meta-are](https://arxiv.org/html/2602.11964v1) · 未确认，待补

## 覆盖缺口

优先用作者页、开放论文库和会议正式集补缺，检查 ACL、ICML 之外无预印本论文以及工业技术报告。按 title/DOI 别名回查首版，特别是审批、状态漂移、用户模拟、长程记忆和生产回归。限定覆盖，不比较月份产量。
