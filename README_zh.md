# Awesome Harness Self-Evolving

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**Harness 自演化**论文阅读清单——收录 LLM agent 将状态持久写入当前 rollout 之外、
后续调用重新加载该状态并改变行为的系统。在单轮更新内的候选搜索是 optimization；
状态跨调用存活才是本清单关注的 evolution。

[English](README.md) | [贡献指南](CONTRIBUTING.md)

---

## 目录

- [指令 / Prompt 优化](#指令--prompt-优化)
- [上下文、记忆与技能](#上下文记忆与技能)
- [工作流与拓扑](#工作流与拓扑)
- [可执行 Harness 代码](#可执行-harness-代码)
- [优化器 / Meta-level](#优化器--meta-level)
- [模型–Harness 联合 (边界)](#模型harness-联合-边界)
- [评估与 Benchmark](#评估与-benchmark)
- [理论与分析](#理论与分析)
- [综述与工程博客](#综述与工程博客)

---

## 指令 / Prompt 优化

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

## 上下文、记忆与技能

*跨任务的记忆、经验库和技能集合，随调用不断积累。*

- **Reflexion** — Language Agents with Verbal Reinforcement Learning. NeurIPS'23. [[paper]](https://arxiv.org/abs/2303.11366)
- **Voyager** — An Open-Ended Embodied Agent with Large Language Models. arXiv'23. [[paper]](https://arxiv.org/abs/2305.16291)
- **ExpeL** — LLM Agents Are Experiential Learners. AAAI'24. [[paper]](https://arxiv.org/abs/2308.10144)
- **AWM** — Agent Workflow Memory. arXiv'24. [[paper]](https://arxiv.org/abs/2409.07429)
- **Dynamic Cheatsheet** — Test-Time Learning with Adaptive Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2504.07952)
- **SkillWeaver** — Web Agents can Self-Improve by Discovering and Honing Skills. arXiv'25. [[paper]](https://arxiv.org/abs/2504.07079)
- **Memp** — Exploring Agent Procedural Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2508.06433) [[code]](https://github.com/zjunlp/MemP)
- **ReasoningBank** — Scaling Agent Self-Evolving with Reasoning Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2509.25140) [[code]](https://github.com/google-research/reasoning-bank)
- **ACE** — Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models. arXiv'25. [[paper]](https://arxiv.org/abs/2510.04618)
- **MemAct** — Memory as Action: Autonomous Context Curation for Long-Horizon Agentic Tasks. arXiv'25. [[paper]](https://arxiv.org/abs/2510.12635)
- **Evo-Memory** — Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory. arXiv'25. [[paper]](https://arxiv.org/abs/2511.20857)
- **MemEvolve** — Meta-Evolution of Agent Memory Systems. arXiv'25. [[paper]](https://arxiv.org/abs/2512.18746)
- **MCE** — Meta Context Engineering via Agentic Skill Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2601.21557)
- **MemSkill** — Learning and Evolving Memory Skills for Self-Evolving Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2602.02474)
- **Trace2Skill** — Distill Trajectory-Local Lessons into Transferable Agent Skills. arXiv'26. [[paper]](https://arxiv.org/abs/2603.25158)
- **SkillForge** — Forging Domain-Specific, Self-Evolving Agent Skills in Cloud Technical Support. arXiv'26. [[paper]](https://arxiv.org/abs/2604.08618)
- **MUSE-Autoskill** — Self-Evolving Agents via Skill Creation, Memory, Management, and Evaluation. arXiv'26. [[paper]](https://arxiv.org/abs/2605.27366)
- **SkillOpt** — Executive Strategy for Self-Evolving Agent Skills. arXiv'26. [[paper]](https://arxiv.org/abs/2605.23904)
- **SkillAdaptor** — Self-Adapting Skills for LLM Agents from Trajectories. arXiv'26. [[paper]](https://arxiv.org/abs/2606.01311) [[code]](https://github.com/zjunlp/SkillAdaptor)
- **SkillCAT** — Contrastive, Assessment-Augmented and Topology-Aware Skill Self-Evolution for LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2606.13317)
- **SkillAudit** — Ground-Truth-Free Skill Evolution via Paired Trajectory Auditing. arXiv'26. [[paper]](https://arxiv.org/abs/2606.14239)
- **Janus** — The Past Is Prologue: A Plug-in Controller for Selective Updates in Sequentially Evolving LLM Memory. arXiv'26. [[paper]](https://arxiv.org/abs/2606.31121)
- **SkillOpt-Lite** — Better and Faster Agent Self-evolution via One Line of Vibe. arXiv'26. [[paper]](https://arxiv.org/abs/2607.03451) [[code]](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite)
- **SESA** — Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember. arXiv'26. [[paper]](https://arxiv.org/abs/2607.29468)
- **Argus** — A General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks. arXiv'26. [[paper]](https://arxiv.org/abs/2608.05144) [[code]](https://github.com/lbx154/Argus)
- **MindMemOS** — A Portable and Self-Evolving Memory Operating Layer for AI Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2608.12428)

## 工作流与拓扑

*演化步骤序列、节点图和多 agent 角色结构。*

- **GPTSwarm** — Language Agents as Optimizable Graphs. ICML'24. [[paper]](https://arxiv.org/abs/2402.16823) [[code]](https://github.com/metauto-ai/gptswarm)
- **AFlow** — Automating Agentic Workflow Generation. arXiv'24. [[paper]](https://arxiv.org/abs/2410.10762) [[code]](https://github.com/FoundationAgents/AFlow)
- **AgentSquare** — Automatic LLM Agent Search in Modular Design Space. arXiv'24. [[paper]](https://arxiv.org/abs/2410.06153) [[code]](https://github.com/tsinghua-fib-lab/AgentSquare)
- **EvoMAC** — Self-Evolving Multi-Agent Collaboration Networks for Software Development. arXiv'24. [[paper]](https://arxiv.org/abs/2410.16946)
- **MaAS** — Multi-agent Architecture Search via Agentic Supernet. arXiv'25. [[paper]](https://arxiv.org/abs/2502.04180)
- **MASS** — Multi-Agent Design: Optimizing Agents with Better Prompts and Topologies. arXiv'25. [[paper]](https://arxiv.org/abs/2502.02533)
- **ScoreFlow** — Mastering LLM Agent Workflows via Score-based Preference Optimization. arXiv'25. [[paper]](https://arxiv.org/abs/2502.04306) [[code]](https://github.com/Gen-Verse/ScoreFlow)
- **FlowReasoner** — Reinforcing Query-Level Meta-Agents. arXiv'25. [[paper]](https://arxiv.org/abs/2504.15257) [[code]](https://github.com/sail-sg/FlowReasoner)

## 可执行 Harness 代码

*演化控制流、工具实现、middleware、agent 代码库和程序产物。*

- **ELM** — Evolution through Large Models. arXiv'22. [[paper]](https://arxiv.org/abs/2206.08896)
- **ADAS** — Automated Design of Agentic Systems. arXiv'24. [[paper]](https://arxiv.org/abs/2408.08435)
- **SICA** — A Self-Improving Coding Agent. arXiv'25. [[paper]](https://arxiv.org/abs/2504.15228)
- **DGM** — Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents. arXiv'25. [[paper]](https://arxiv.org/abs/2505.22954) [[code]](https://github.com/jennyzzt/dgm)
- **ShinkaEvolve** — Towards Open-Ended and Sample-Efficient Program Evolution. arXiv'25. [[paper]](https://arxiv.org/abs/2509.19349)
- **Huxley-Gödel Machine** — Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine. arXiv'25. [[paper]](https://arxiv.org/abs/2510.21614)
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

## 优化器 / Meta-level

*演化优化或改进机制本身的系统。*

- **STOP** — Self-Taught Optimizer: Recursively Self-Improving Code Generation. COLM'24. [[paper]](https://arxiv.org/abs/2310.02304)
- **Gödel Agent** — A Self-Referential Agent Framework for Recursively Self-Improvement. ACL'25. [[paper]](https://arxiv.org/abs/2410.04444)

## 模型–Harness 联合 (边界)

*同时更新模型权重与 harness 状态的系统，作为边界参照收录。*

- **SEAL** — Self-Adapting Language Models. arXiv'25. [[paper]](https://arxiv.org/abs/2506.10943)
- **SIA** — Self Improving AI with Harness & Weight Updates. arXiv'26. [[paper]](https://arxiv.org/abs/2605.27276)
- **SafeEvolve** — Harness-Policy Co-Evolution from Agent Experience for Safety Alignment. arXiv'26. [[paper]](https://arxiv.org/abs/2609.02786)

## 评估与 Benchmark

*度量 harness 演化质量、轨迹归因和评估完整性的框架与分析。*

- **Harness Updating ≠ Harness Benefit** — Disentangling Evolution Capabilities in Self-Evolving LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2605.30621) [[code]](https://github.com/A-EVO-Lab/a-evolve/tree/release/harness-evolution)
- **EvoTrace** — What Do Evolutionary Coding Agents Evolve? arXiv'26. [[paper]](https://arxiv.org/abs/2605.20086)
- **SEAGym** — An Evaluation Environment for Self-Evolving LLM Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2606.17546)
- **EVOHARNESSBENCH** — Can Your Agents Keep Pace with an Evolving Harness? arXiv'26. [[paper]](https://arxiv.org/abs/2609.04280)

## 理论与分析

*零阶优化对应关系、统计视角与分析框架。*

- **AdaEvolve** — Adaptive LLM Driven Zeroth-Order Optimization. arXiv'26. [[paper]](https://arxiv.org/abs/2602.20133)
- **GAMBLe** — Don't Gamble, GAMBLe: An Analytical Framework for AI-Driven Research Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2606.02863)
- **Mutation Without Variation** — Convergence Dynamics in LLM-Driven Program Evolution. arXiv'26. [[paper]](https://arxiv.org/abs/2606.05408)

## 综述与工程博客

*关于 harness 架构与自演化的综述、立场论文和工程视角。*

- **A Survey of Self-Evolving Agents** — What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence. arXiv'25. [[paper]](https://arxiv.org/abs/2507.21046)
- **Code as Agent Harness** — Toward Executable, Verifiable, and Stateful Agent Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2605.18747)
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
