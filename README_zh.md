# Awesome Harness Self-Evolving

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**Harness 自演化**论文阅读清单——收录 LLM agent 将状态持久写入当前 rollout 之外、
后续调用重新加载该状态并改变行为的系统。在单轮更新内的候选搜索是 optimization；
状态跨调用存活才是本清单关注的 evolution。

[English](README.md) | [贡献指南](CONTRIBUTING.md)

---

## 目录

- [本清单的组织方式](#本清单的组织方式)
- [收录范围说明](#收录范围说明)
- [入门路线图](#入门路线图)
- [理论与分析](#理论与分析)
- [演化对象](#演化对象)
  - [指令 / Prompt 优化](#指令--prompt-优化)
  - [上下文、记忆与技能](#上下文记忆与技能)
  - [工作流与拓扑](#工作流与拓扑)
  - [可执行 Harness 代码](#可执行-harness-代码)
  - [优化器 / Meta-level](#优化器--meta-level)
  - [模型–Harness 联合 (边界)](#模型harness-联合-边界)
- [评估与验证](#评估与验证)
  - [评估与 Benchmark](#评估与-benchmark)
  - [安全与失败分析](#安全与失败分析)
- [综述与工程博客](#综述与工程博客)

---

## 本清单的组织方式

方法类分区遵循同一个问题：**系统持久写入的是什么？** 一段指令、一条记忆或技能、
一张工作流图、harness 代码、还是优化器本身——写入对象决定了搜索空间、副作用面
和回滚难度。类别是描述性标签，不是成熟度阶梯。

阅读清单中任何一篇论文时，三个问题可以快速定位它：

1. **什么在持久化？** 哪个产物在当前 rollout 结束后存活、被后续运行重新加载——
   哪些只是运行期状态？
2. **谁在写入？** 自动提议器、搜索控制器，还是需要人工批准的门？
3. **测试结果能否阻止写入？** 候选是被直接提交、因为在优化集上得分最高而被保留、
   还是必须在提议过程从未见过的数据上通过评估才能写入？三种答案能支持的结论
   截然不同。

全清单分三大部分：**理论与分析**（前置）提供这三个问题背后的统计与优化视角；
**演化对象**是清单主体，按第一个问题组织方法类文献；**评估与验证**收集第三个
问题所需的基础设施。综述与工程博客收尾。

## 收录范围说明

以下三类工作**刻意排除**在本清单之外：

1. **仅运行时自纠错**（如 Self-Refine、Self-Debug）——修正是当次任务的输出，
   不持久化到后续调用。
2. **纯权重自改进**（如 SPIN、TTRL、Self-Rewarding LM）——基座模型本身被更新，
   不符合冻结模型前提。
3. **静态 Agent 框架**（如 ReAct、CodeAct、AutoGen）——提供 agentic 脚手架，
   但不基于运行时反馈演化它。

模型与 harness 联合更新的系统作为边界参照单独列出。

## 入门路线图

从以下论文开始，可快速建立对 harness 自演化领域的整体认知：

1. **Reflexion** (NeurIPS'23) — 语言反思：agent 将失败反思存入记忆，指导后续试探。
2. **Voyager** (arXiv'23) — 开放世界具身 agent，持久技能库随探索不断增长。
3. **DSPy** (ICLR'24) — 声明式 LLM 程序编译为优化后的 pipeline，自动选择 prompt 和
   示例。
4. **ADAS** (arXiv'24) — 将 agent 设计本身建模为搜索问题：meta-agent 在代码空间中发现
   新架构。
5. **DGM** (arXiv'25) — Darwin Gödel Machine：agent 通过开放式进化重写自身代码。
6. **Harness Updating ≠ Harness Benefit** (arXiv'26) — 关键分析：能更新 harness 和
   能从更新中受益是两种不同能力。
7. **Harness Engineering for Self-Improvement** (Lilian Weng, 2026) —
   从指令到代码的 harness 工程阶梯。

---

## 理论与分析

*建议先读：三个阅读问题背后的统计框架（holdout 复用、稳定性、自适应数据分析）
与零阶优化对应关系。*

- **The Ladder** — A Reliable Leaderboard for Machine Learning Competitions. ICML'15. [[paper]](https://arxiv.org/abs/1502.04585)
- **Reusable Holdout** — Generalization in Adaptive Data Analysis and Holdout Reuse. NeurIPS'15. [[paper]](https://arxiv.org/abs/1506.02629)
- **Train Faster, Generalize Better** — Stability of Stochastic Gradient Descent. ICML'16. [[paper]](https://arxiv.org/abs/1509.01240)
- **PAC-Bayes for Prompts** — Understanding Prompt Engineering May Not Require Rethinking Generalization. arXiv'23. [[paper]](https://arxiv.org/abs/2310.03957)
- **ZOPO** — Localized Zeroth-Order Prompt Optimization. arXiv'24. [[paper]](https://arxiv.org/abs/2403.02993)
- **Statistical Limits** — On The Statistical Limits of Self-Improving Agents. TMLR'26. [[paper]](https://arxiv.org/abs/2510.04399)
- **AdaEvolve** — Adaptive LLM Driven Zeroth-Order Optimization. arXiv'26. [[paper]](https://arxiv.org/abs/2602.20133)
- **GAMBLe** — Don't Gamble, GAMBLe: An Analytical Framework for AI-Driven Research Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2606.02863)
- **Mutation Without Variation** — Convergence Dynamics in LLM-Driven Program Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2606.05408)
- **What Fits Doesn't Overfit** — Compression and Generalization in ML Research Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2606.11045)
- **SEA** — Self-Evolving Agents with Anytime-Valid Certificates. arXiv'26. [[paper]](https://arxiv.org/abs/2607.00871)
- **IMABO** — Bandits in Prod: Hyperparameter Optimization at Inference Time. arXiv'26. [[paper]](https://arxiv.org/abs/2609.01335)

---

## 演化对象

*清单主体，按主要持久写入对象组织（第一个问题）。前四类承载了大部分文献；
后两类刻意小、也刻意独立：优化器是可编辑面的自反端点——它是写入其他一切对象的
机制本身；模型–Harness 联合更新标记的是冻结模型这一收录范围的边界。两者对组织
问题的回答方式各不相同，都不是杂项收纳筐。*

### 指令 / Prompt 优化

*历史前身：单轮 prompt 搜索，建立了候选生成的基本模式，尚未实现跨任务持久演化。*

- **APE** — Large Language Models Are Human-Level Prompt Engineers. ICLR'23. [[paper]](https://arxiv.org/abs/2211.01910)
- **ProTeGi** — Automatic Prompt Optimization with "Gradient Descent" and Beam Search. arXiv'23. [[paper]](https://arxiv.org/abs/2305.03495)
- **EvoPrompt** — Connecting LLMs with Evolutionary Algorithms Yields Powerful Prompt Optimizers. ICLR'24. [[paper]](https://arxiv.org/abs/2309.08532)
- **OPRO** — Large Language Models as Optimizers. ICLR'24. [[paper]](https://arxiv.org/abs/2309.03409) [[code]](https://github.com/google-deepmind/opro)
- **Promptbreeder** — Self-Referential Self-Improvement via Prompt Evolution. arXiv'23. [[paper]](https://arxiv.org/abs/2309.16797)
- **DSPy** — Compiling Declarative Language Model Calls into Self-Improving Pipelines. ICLR'24. [[paper]](https://arxiv.org/abs/2310.03714)
- **TextGrad** — Automatic "Differentiation" via Text. arXiv'24. [[paper]](https://arxiv.org/abs/2406.07496)
- **MIPROv2** — Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs. arXiv'24. [[paper]](https://arxiv.org/abs/2406.11695)
- **GEPA** — Reflective Prompt Evolution Can Outperform Reinforcement Learning. arXiv'25. [[paper]](https://arxiv.org/abs/2507.19457) [[code]](https://github.com/gepa-ai/gepa)

### 上下文、记忆与技能

*跨任务的记忆、经验库、工具库和技能集合，随调用不断积累。*

- **Reflexion** — Language Agents with Verbal Reinforcement Learning. NeurIPS'23. [[paper]](https://arxiv.org/abs/2303.11366)
- **CREATOR** — Tool Creation for Disentangling Abstract and Concrete Reasoning of Large Language Models. EMNLP'23. [[paper]](https://arxiv.org/abs/2305.14318)
- **Voyager** — An Open-Ended Embodied Agent with Large Language Models. arXiv'23. [[paper]](https://arxiv.org/abs/2305.16291)
- **ExpeL** — LLM Agents Are Experiential Learners. AAAI'24. [[paper]](https://arxiv.org/abs/2308.10144)
- **CRAFT** — Customizing LLMs by Creating and Retrieving from Specialized Toolsets. ICLR'24. [[paper]](https://arxiv.org/abs/2309.17428)
- **AWM** — Agent Workflow Memory. arXiv'24. [[paper]](https://arxiv.org/abs/2409.07429)
- **SkillWeaver** — Web Agents can Self-Improve by Discovering and Honing Skills. arXiv'25. [[paper]](https://arxiv.org/abs/2504.07079)
- **Dynamic Cheatsheet** — Test-Time Learning with Adaptive Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2504.07952)
- **Mem0** — Building Production-Ready AI Agents with Scalable Long-Term Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2504.19413)
- **Memp** — Exploring Agent Procedural Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2508.06433) [[code]](https://github.com/zjunlp/MemP)
- **ReasoningBank** — Scaling Agent Self-Evolving with Reasoning Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2509.25140) [[code]](https://github.com/google-research/reasoning-bank)
- **ACE** — Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models. arXiv'25. [[paper]](https://arxiv.org/abs/2510.04618)
- **MemAct** — Memory as Action: Autonomous Context Curation for Long-Horizon Agentic Tasks. arXiv'25. [[paper]](https://arxiv.org/abs/2510.12635)
- **Evo-Memory** — Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2511.20857)
- **CodeMem** — Architecting Reproducible Agents via Dynamic MCP and Procedural Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2512.15813)
- **MemEvolve** — Meta-Evolution of Agent Memory Systems. arXiv'25. [[paper]](https://arxiv.org/abs/2512.18746)
- **MemGovern** — Enhancing Code Agents through Learning from Governed Human Experiences. arXiv'26. [[paper]](https://arxiv.org/abs/2601.06789)
- **MCE** — Meta Context Engineering via Agentic Skill Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2601.21557)
- **MemSkill** — Learning and Evolving Memory Skills for Self-Evolving Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2602.02474)
- **SkillRL** — Evolving Agents via Recursive Skill-Augmented Reinforcement Learning. arXiv'26. [[paper]](https://arxiv.org/abs/2602.08234)
- **Memex** — Scaling Long-Horizon LLM Agents via Indexed Experience Memory. arXiv'26. [[paper]](https://arxiv.org/abs/2603.04257)
- **UI-Voyager** — A Self-Evolving GUI Agent Learning via Failed Experience. arXiv'26. [[paper]](https://arxiv.org/abs/2603.24533)
- **Trace2Skill** — Distill Trajectory-Local Lessons into Transferable Agent Skills. arXiv'26. [[paper]](https://arxiv.org/abs/2603.25158)
- **SkillForge** — Forging Domain-Specific, Self-Evolving Agent Skills in Cloud Technical Support. arXiv'26. [[paper]](https://arxiv.org/abs/2604.08618)
- **SkillOpt** — Executive Strategy for Self-Evolving Agent Skills. arXiv'26. [[paper]](https://arxiv.org/abs/2605.23904)
- **MUSE-Autoskill** — Self-Evolving Agents via Skill Creation, Memory, Management, and Evaluation. arXiv'26. [[paper]](https://arxiv.org/abs/2605.27366)
- **SkillAdaptor** — Self-Adapting Skills for LLM Agents from Trajectories. arXiv'26. [[paper]](https://arxiv.org/abs/2606.01311) [[code]](https://github.com/zjunlp/SkillAdaptor)
- **FederatedSkill** — Federated Learning for Agentic Skill Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2606.03143)
- **SkillCAT** — Contrastive, Assessment-Augmented and Topology-Aware Skill Self-Evolution for LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2606.13317)
- **SkillAudit** — Ground-Truth-Free Skill Evolution via Paired Trajectory Auditing. arXiv'26. [[paper]](https://arxiv.org/abs/2606.14239)
- **Janus** — The Past Is Prologue: A Plug-in Controller for Selective Updates in Sequentially Evolving LLM Memory. arXiv'26. [[paper]](https://arxiv.org/abs/2606.31121)
- **SkillOpt-Lite** — Better and Faster Agent Self-evolution via One Line of Vibe. arXiv'26. [[paper]](https://arxiv.org/abs/2607.03451) [[code]](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite)
- **SESA** — Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember. arXiv'26. [[paper]](https://arxiv.org/abs/2607.29468)
- **Argus** — A General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks. arXiv'26. [[paper]](https://arxiv.org/abs/2608.05144) [[code]](https://github.com/lbx154/Argus)
- **MindMemOS** — A Portable and Self-Evolving Memory Operating Layer for AI Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2608.12428)

### 工作流与拓扑

*演化步骤序列、节点图和多 agent 角色结构。*

- **GPTSwarm** — Language Agents as Optimizable Graphs. ICML'24. [[paper]](https://arxiv.org/abs/2402.16823) [[code]](https://github.com/metauto-ai/gptswarm)
- **EvoAgent** — Towards Automatic Multi-Agent Generation via Evolutionary Algorithms. ACL'25. [[paper]](https://arxiv.org/abs/2406.14228)
- **AFlow** — Automating Agentic Workflow Generation. arXiv'24. [[paper]](https://arxiv.org/abs/2410.10762) [[code]](https://github.com/FoundationAgents/AFlow)
- **AgentSquare** — Automatic LLM Agent Search in Modular Design Space. arXiv'24. [[paper]](https://arxiv.org/abs/2410.06153) [[code]](https://github.com/tsinghua-fib-lab/AgentSquare)
- **EvoMAC** — Self-Evolving Multi-Agent Collaboration Networks for Software Development. arXiv'24. [[paper]](https://arxiv.org/abs/2410.16946)
- **MaAS** — Multi-agent Architecture Search via Agentic Supernet. arXiv'25. [[paper]](https://arxiv.org/abs/2502.04180)
- **MASS** — Multi-Agent Design: Optimizing Agents with Better Prompts and Topologies. arXiv'25. [[paper]](https://arxiv.org/abs/2502.02533)
- **ScoreFlow** — Mastering LLM Agent Workflows via Score-based Preference Optimization. arXiv'25. [[paper]](https://arxiv.org/abs/2502.04306) [[code]](https://github.com/Gen-Verse/ScoreFlow)
- **FlowReasoner** — Reinforcing Query-Level Meta-Agents. arXiv'25. [[paper]](https://arxiv.org/abs/2504.15257) [[code]](https://github.com/sail-sg/FlowReasoner)
- **Self-Organizing Agent Network** — LLM-based Workflow Automation. arXiv'25. [[paper]](https://arxiv.org/abs/2508.13732)
- **Recursive MAS** — Recursive Multi-Agent Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2604.25917)

### 可执行 Harness 代码

*演化控制流、工具实现、middleware、agent 代码库和程序产物。*

- **ELM** — Evolution through Large Models. arXiv'22. [[paper]](https://arxiv.org/abs/2206.08896)
- **ADAS** — Automated Design of Agentic Systems. arXiv'24. [[paper]](https://arxiv.org/abs/2408.08435)
- **SICA** — A Self-Improving Coding Agent. arXiv'25. [[paper]](https://arxiv.org/abs/2504.15228)
- **SEW** — Self-Evolving Agentic Workflows for Automated Code Generation. arXiv'25. [[paper]](https://arxiv.org/abs/2505.18646)
- **Alita** — Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution. arXiv'25. [[paper]](https://arxiv.org/abs/2505.20286)
- **DGM** — Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents. arXiv'25. [[paper]](https://arxiv.org/abs/2505.22954) [[code]](https://github.com/jennyzzt/dgm)
- **ShinkaEvolve** — Towards Open-Ended and Sample-Efficient Program Evolution. arXiv'25. [[paper]](https://arxiv.org/abs/2509.19349)
- **Huxley-Gödel Machine** — Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine. arXiv'25. [[paper]](https://arxiv.org/abs/2510.21614)
- **Live-SWE-agent** — Can Software Engineering Agents Self-Evolve on the Fly?. arXiv'25. [[paper]](https://arxiv.org/abs/2511.13646)
- **ThetaEvolve** — Test-time Learning on Open Problems. arXiv'25. [[paper]](https://arxiv.org/abs/2511.23473) [[code]](https://github.com/ypwang61/ThetaEvolve)
- **AlphaEvolve** — A Coding Agent for Scientific and Algorithmic Discovery. arXiv'25. [[paper]](https://arxiv.org/abs/2506.13131)
- **GEA** — Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing. arXiv'26. [[paper]](https://arxiv.org/abs/2602.04837)
- **AutoHarness** — Improving LLM Agents by Automatically Synthesizing a Code Harness. arXiv'26. [[paper]](https://arxiv.org/abs/2603.03329)
- **AutoAgent** — Evolving Cognition and Elastic Memory Orchestration for Adaptive Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2603.09716)
- **Meta-Harness** — End-to-End Optimization of Model Harnesses. arXiv'26. [[paper]](https://arxiv.org/abs/2603.28052) [[code]](https://yoonholee.com/meta-harness/)
- **Agentic Harness Engineering** — Observability-Driven Automatic Evolution of Coding-Agent Harnesses. arXiv'26. [[paper]](https://arxiv.org/abs/2604.25850)
- **Continual Harness** — Online Adaptation for Self-Improving Foundation Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2605.09998)
- **MOSS** — Self-Evolution through Source-Level Rewriting in Autonomous Agent Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2605.22794)
- **DemoEvolve** — Overcoming Sparse Feedback in Agentic Harness Evolution with Demonstrations. arXiv'26. [[paper]](https://arxiv.org/abs/2605.24539)
- **Adaptive Auto-Harness** — Sustained Self-Improvement for Agentic System Deployment on Open-Ended Task Streams. arXiv'26. [[paper]](https://arxiv.org/abs/2606.01770)
- **HarnessFix** — From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws. arXiv'26. [[paper]](https://arxiv.org/abs/2606.06324)
- **Self-Harness** — Harnesses That Improve Themselves. arXiv'26. [[paper]](https://arxiv.org/abs/2606.09498)
- **HarnessX** — A Composable, Adaptive, and Evolvable Agent Harness Foundry. arXiv'26. [[paper]](https://arxiv.org/abs/2606.14249)
- **Recursive Harness Self-Improvement**. arXiv'26. [[paper]](https://arxiv.org/abs/2607.15524)
- **DarwinX** — Evolving Agent Harnesses Through Natural Selection. arXiv'26. [[paper]](https://arxiv.org/abs/2608.07545)
- **Ouroboros** — A Self-Developing Frontier Coding Agent with Reviewed Core Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2608.08311)
- **Hierarchical Self-Improvement** — A Framework for Task-Specific Evolvable Agent Harnesses. arXiv'26. [[paper]](https://arxiv.org/abs/2608.08466)
- **SHAPER** — Self-Evolving Embodied Agents via Skill-Harness Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2608.11350)
- **Evo-Harness** — Context-to-Harness Skill Compilation for Self-Evolving Agents. EMNLP'26. [[paper]](https://arxiv.org/abs/2608.15071)
- **HarnessEvolve** — Learning from Reference Trajectories for Reliable Agent Self-Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2609.00829)
- **HarnessDev** — Can LLMs Create and Evolve Their Own Agent Harness? arXiv'26. [[paper]](https://arxiv.org/abs/2609.01437)

### 优化器 / Meta-level

*演化优化或改进机制本身的系统。*

- **STOP** — Self-Taught Optimizer: Recursively Self-Improving Code Generation. COLM'24. [[paper]](https://arxiv.org/abs/2310.02304)
- **Gödel Agent** — A Self-Referential Agent Framework for Recursively Self-Improvement. ACL'25. [[paper]](https://arxiv.org/abs/2410.04444)
- **Hyperagents** — Hyperagents. arXiv'26. [[paper]](https://arxiv.org/abs/2603.19461)

### 模型–Harness 联合 (边界)

*同时更新模型权重与 harness 状态的系统，作为边界参照收录。*

- **SEAL** — Self-Adapting Language Models. arXiv'25. [[paper]](https://arxiv.org/abs/2506.10943)
- **SIA** — Self Improving AI with Harness & Weight Updates. arXiv'26. [[paper]](https://arxiv.org/abs/2605.27276)
- **EvoHarness-RL** — Learning Self-Evolving Runtime Harness for Long-Horizon LLM Agents. COLM'26. [[paper]](https://arxiv.org/abs/2608.05446)
- **HAT** — Training Agents to Evolve with Their Harness: TaoLive Digital Avatar Agent Technical Report. arXiv'26. [[paper]](https://arxiv.org/abs/2608.15763) — 通过训练适应变化的 Harness，并固定权重评估开发者审核后的更新。
- **SafeEvolve** — Harness-Policy Co-Evolution from Agent Experience for Safety Alignment. arXiv'26. [[paper]](https://arxiv.org/abs/2609.02786)

## 评估与验证

*一次更新凭什么被确认、又可能怎么出错——第三个问题所需的 benchmark、
leaderboard 完整性以及失败与安全分析。*

### 评估与 Benchmark

*度量 agent 和 harness 演化质量的 benchmark、leaderboard 与分析。*

- **SWE-bench** — Can Language Models Resolve Real-World GitHub Issues?. ICLR'24. [[paper]](https://arxiv.org/abs/2310.06770)
- **AI Agents That Matter** — AI Agents That Matter. arXiv'24. [[paper]](https://arxiv.org/abs/2407.01502)
- **CORE-Bench** — Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark. arXiv'24. [[paper]](https://arxiv.org/abs/2409.11363)
- **ScienceAgentBench** — Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery. ICLR'25. [[paper]](https://arxiv.org/abs/2410.05080)
- **MLE-bench** — Evaluating Machine Learning Agents on Machine Learning Engineering. arXiv'24. [[paper]](https://arxiv.org/abs/2410.07095)
- **AgentHarm** — A Benchmark for Measuring Harmfulness of LLM Agents. ICLR'25. [[paper]](https://arxiv.org/abs/2410.09024)
- **RE-Bench** — Evaluating frontier AI R&D capabilities of language model agents against human experts. arXiv'24. [[paper]](https://arxiv.org/abs/2411.15114)
- **Are Solved Issues Really Solved** — An Empirical Study on SWE-bench. arXiv'25. [[paper]](https://arxiv.org/abs/2503.15223)
- **The Leaderboard Illusion** — The Leaderboard Illusion. arXiv'25. [[paper]](https://arxiv.org/abs/2504.20879)
- **EXP-Bench** — Can AI Conduct AI Research Experiments?. arXiv'25. [[paper]](https://arxiv.org/abs/2505.24785)
- **HAL** — Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation. arXiv'25. [[paper]](https://arxiv.org/abs/2510.11977)
- **Terminal-Bench** — Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces. arXiv'26. [[paper]](https://arxiv.org/abs/2601.11868)
- **EvoTrace** — What Do Evolutionary Coding Agents Evolve? arXiv'26. [[paper]](https://arxiv.org/abs/2605.20086)
- **Harness Updating ≠ Harness Benefit** — Disentangling Evolution Capabilities in Self-Evolving LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2605.30621) [[code]](https://github.com/A-EVO-Lab/a-evolve/tree/release/harness-evolution)
- **SEAGym** — An Evaluation Environment for Self-Evolving LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2606.17546)
- **EVOHARNESSBENCH** — Can Your Agents Keep Pace with an Evolving Harness? arXiv'26. [[paper]](https://arxiv.org/abs/2609.04280)

### 安全与失败分析

*Harness 自演化中的安全风险、失败归因与治理机制。*

- **Reward Hacking** — Defining and Characterizing Reward Hacking. NeurIPS'22. [[paper]](https://arxiv.org/abs/2209.13085)
- **Reward Overoptimization** — Scaling Laws for Reward Model Overoptimization. ICML'23. [[paper]](https://arxiv.org/abs/2210.10760)
- **Sycophancy to Subterfuge** — Investigating Reward-Tampering in Large Language Models. arXiv'24. [[paper]](https://arxiv.org/abs/2406.10162)
- **Why Do MAS Fail** — Why Do Multi-Agent LLM Systems Fail?. arXiv'25. [[paper]](https://arxiv.org/abs/2503.13657)
- **Which Agent Causes Failures** — On Automated Failure Attribution of LLM Multi-Agent Systems. arXiv'25. [[paper]](https://arxiv.org/abs/2505.00212)
- **AgenTracer** — Who Is Inducing Failure in the LLM Agentic Systems?. arXiv'25. [[paper]](https://arxiv.org/abs/2509.03312)
- **Where LLM Agents Fail** — Where LLM Agents Fail and How They can Learn From Failures. arXiv'25. [[paper]](https://arxiv.org/abs/2509.25370)
- **Misevolution** — Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents. ICLR'26. [[paper]](https://arxiv.org/abs/2509.26354)
- **Fault-Tolerant Sandboxing** — A Transactional Approach to Safe Autonomous Execution. arXiv'25. [[paper]](https://arxiv.org/abs/2512.12806)
- **Beyond Static Sandboxing** — Learned Capability Governance for Autonomous AI Agents. NeurIPS'26. [[paper]](https://arxiv.org/abs/2604.11839)

## 综述与工程博客

*关于 harness 架构与自演化的综述、立场论文和工程视角。*

- **A Survey of Self-Evolving Agents** — What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence. arXiv'25. [[paper]](https://arxiv.org/abs/2507.21046)
- **Comprehensive Survey** — A Comprehensive Survey of Self-Evolving AI Agents: Bridging Foundation Models and Lifelong Agentic Systems. arXiv'25. [[paper]](https://arxiv.org/abs/2508.07407)
- **Memory Mechanisms Survey** — A Survey of Agent Memory in the Second Half: Towards Self-Evolving and Long-Horizon Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2602.06052)
- **Externalization Survey** — Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering. arXiv'26. [[paper]](https://arxiv.org/abs/2604.08224)
- **Code as Agent Harness** — Toward Executable, Verifiable, and Stateful Agent Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2605.18747)
- **Self-Improvements Survey** — Self-Improvements in Modern Agentic Systems: A Survey. arXiv'26. [[paper]](https://arxiv.org/abs/2607.13104)
- **DSH Security Assessment** — Evaluating Resistance to Indirect Prompt Injection（DeepSeek Harness 第三方安全评估）. arXiv'26. [[paper]](https://arxiv.org/abs/2608.16393)
- **Harness Engineering** — Anatomy, Architecture, and Evolution of Coding Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2609.00006)
- **Harness Engineering for Self-Improvement** — Lilian Weng, 2026. [[blog]](https://lilianweng.github.io/posts/2026-07-04-harness/)

---

## 贡献

欢迎推荐论文！请提交 PR 或 issue。每条新论文需提供经确认的 arXiv/venue 链接和一句话分类理由。
新条目需先在上游 `LITERATURE-DISCOVERY.md` 登记后方可出现在本清单。

## 引用

```bibtex
@misc{harness_self_evolving_list_2026,
  title        = {Awesome Harness Self-Evolving: A Reading List},
  author       = {Wei, Chuyang and Shen, Yifei},
  year         = {2026},
  howpublished = {\url{https://github.com/Weichy9218/Awesome-Harness-Self-Evolving}}
}
```

## 许可

[MIT](LICENSE)。论文元数据版权归原作者所有。
