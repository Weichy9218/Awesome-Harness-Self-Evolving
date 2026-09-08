# Awesome Harness Self-Evolving

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated reading list on **harness self-evolving** — systems where an LLM agent
durably writes state outside the current rollout and a later invocation reloads
that state to change behavior. Optimization searches within one update loop;
evolution records state that survives into later invocations.

[中文版](README_zh.md) | [Contributing](CONTRIBUTING.md)

---

## Contents

- [How This List Is Organized](#how-this-list-is-organized)
- [Scope Notes](#scope-notes)
- [Reading Roadmap](#reading-roadmap)
- [Theory & Analysis](#theory--analysis)
- [Evolution Objects](#evolution-objects)
  - [Instruction / Prompt Optimization](#instruction--prompt-optimization)
  - [Context, Memory & Skill](#context-memory--skill)
  - [Workflow & Topology](#workflow--topology)
  - [Executable Harness Code](#executable-harness-code)
  - [Optimizer / Meta-level](#optimizer--meta-level)
  - [Joint Model–Harness (Boundary)](#joint-modelharness-boundary)
- [Evaluation & Validation](#evaluation--validation)
  - [Evaluation & Benchmarks](#evaluation--benchmarks)
  - [Safety & Failure Analysis](#safety--failure-analysis)
- [Surveys & Engineering Blogs](#surveys--engineering-blogs)

---

## How This List Is Organized

The method sections follow a single question: **what does the system
persistently write?** An instruction, a memory or skill entry, a workflow
graph, harness code, or the optimizer itself — the write object determines
the search space, the side-effect surface, and how hard rollback is. The
categories are descriptive, not a maturity ladder.

When reading any paper here, three questions locate it quickly:

1. **What persists?** Which artifact survives the current rollout and gets
   reloaded by a later run — and which is runtime-only?
2. **Who writes it?** An automated proposer, a search controller, or a
   human-approved gate?
3. **Can a test block the write?** Is a candidate committed directly, kept
   because it scored highest on the optimization set, or held back until it
   passes evaluation on data the proposal never saw? The three answers
   support very different claims.

The list runs in three parts. **Theory & Analysis** (up front) supplies the
statistical and optimization lenses behind these questions. **Evolution
Objects** — the body of the list — organizes methods by question 1.
**Evaluation & Validation** collects the infrastructure for question 3.
Surveys and engineering blogs close the list.

## Scope Notes

Three types of work are **deliberately excluded** from this list:

1. **Runtime-only self-correction** (e.g., Self-Refine, Self-Debug) — corrections
   are task outputs consumed within the same rollout; nothing persists for later
   invocations.
2. **Weight-only self-improvement** (e.g., SPIN, TTRL, Self-Rewarding LM) — the
   base model itself is updated, violating the frozen-model premise.
3. **Static agent frameworks** (e.g., ReAct, CodeAct, AutoGen) — these provide
   agentic scaffolding but do not evolve it based on runtime feedback.

Joint model–harness systems are included as boundary references in a dedicated
section.

## Reading Roadmap

Start here for a quick orientation of the field:

1. **Reflexion** (NeurIPS'23) — Introduces verbal reinforcement: the agent
   reflects on failures and stores reflections for future trials.
2. **Voyager** (arXiv'23) — Open-ended embodied agent that grows a persistent
   skill library by composing verified programs.
3. **DSPy** (ICLR'24) — Compiles declarative LLM programs into optimized
   pipelines, automating prompt and demonstration selection.
4. **ADAS** (arXiv'24) — Frames agent design itself as a search problem: a
   meta-agent discovers novel agent architectures in code.
5. **DGM** (arXiv'25) — Darwin Gödel Machine: agents rewrite their own code
   through open-ended evolutionary self-improvement.
6. **Harness Updating ≠ Harness Benefit** (arXiv'26) — Critical analysis
   showing that the ability to update a harness and the ability to benefit
   from updates are distinct capabilities.
7. **Harness Engineering for Self-Improvement** (Lilian Weng, 2026) —
   Engineering perspective on the harness ladder from instructions to code.

---

## Theory & Analysis

*Read first: the statistical frameworks (holdout reuse, stability, adaptive
data analysis) and zeroth-order optimization correspondences behind the three
questions above.*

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

## Evolution Objects

*The body of the list, organized by the primary persistent write object
(question 1). The first four categories carry most of the literature. The last
two are deliberately small and deliberately separate: the optimizer is the
reflexive endpoint of the editable surface — the mechanism that writes
everything else — and joint model–harness updates mark the frozen-model scope
boundary. Each answers the organizing question differently; neither is a
leftover bucket.*

### Instruction / Prompt Optimization

*Historical predecessors: single-run prompt search that established candidate-generation patterns before cross-task persistent evolution.*

- **APE** — Large Language Models Are Human-Level Prompt Engineers. ICLR'23. [[paper]](https://arxiv.org/abs/2211.01910)
- **ProTeGi** — Automatic Prompt Optimization with "Gradient Descent" and Beam Search. arXiv'23. [[paper]](https://arxiv.org/abs/2305.03495)
- **EvoPrompt** — Connecting LLMs with Evolutionary Algorithms Yields Powerful Prompt Optimizers. ICLR'24. [[paper]](https://arxiv.org/abs/2309.08532)
- **OPRO** — Large Language Models as Optimizers. ICLR'24. [[paper]](https://arxiv.org/abs/2309.03409) [[code]](https://github.com/google-deepmind/opro)
- **Promptbreeder** — Self-Referential Self-Improvement via Prompt Evolution. arXiv'23. [[paper]](https://arxiv.org/abs/2309.16797)
- **DSPy** — Compiling Declarative Language Model Calls into Self-Improving Pipelines. ICLR'24. [[paper]](https://arxiv.org/abs/2310.03714)
- **TextGrad** — Automatic "Differentiation" via Text. arXiv'24. [[paper]](https://arxiv.org/abs/2406.07496)
- **MIPROv2** — Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs. arXiv'24. [[paper]](https://arxiv.org/abs/2406.11695)
- **GEPA** — Reflective Prompt Evolution Can Outperform Reinforcement Learning. arXiv'25. [[paper]](https://arxiv.org/abs/2507.19457) [[code]](https://github.com/gepa-ai/gepa)

### Context, Memory & Skill

*Cross-task memory, experience libraries, tool libraries, and skill collections that grow across invocations.*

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

### Workflow & Topology

*Evolving step sequences, node graphs, and multi-agent role structures.*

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

### Executable Harness Code

*Evolving control flow, tool implementations, middleware, agent codebases, and program artifacts.*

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

### Optimizer / Meta-level

*Systems that evolve the optimization or improvement mechanism itself.*

- **STOP** — Self-Taught Optimizer: Recursively Self-Improving Code Generation. COLM'24. [[paper]](https://arxiv.org/abs/2310.02304)
- **Gödel Agent** — A Self-Referential Agent Framework for Recursively Self-Improvement. ACL'25. [[paper]](https://arxiv.org/abs/2410.04444)
- **Hyperagents** — Hyperagents. arXiv'26. [[paper]](https://arxiv.org/abs/2603.19461)

### Joint Model–Harness (Boundary)

*Systems that co-evolve model weights and harness state; included as boundary references.*

- **SEAL** — Self-Adapting Language Models. arXiv'25. [[paper]](https://arxiv.org/abs/2506.10943)
- **SIA** — Self Improving AI with Harness & Weight Updates. arXiv'26. [[paper]](https://arxiv.org/abs/2605.27276)
- **EvoHarness-RL** — Learning Self-Evolving Runtime Harness for Long-Horizon LLM Agents. COLM'26. [[paper]](https://arxiv.org/abs/2608.05446)
- **HAT** — Training Agents to Evolve with Their Harness: TaoLive Digital Avatar Agent Technical Report. arXiv'26. [[paper]](https://arxiv.org/abs/2608.15763) — Training for changing harnesses, with frozen-weight evaluation of developer-reviewed edits.
- **SafeEvolve** — Harness-Policy Co-Evolution from Agent Experience for Safety Alignment. arXiv'26. [[paper]](https://arxiv.org/abs/2609.02786)

## Evaluation & Validation

*How is an update confirmed, and what can go wrong — benchmarks, leaderboard
integrity, and the failure and safety analyses behind question 3.*

### Evaluation & Benchmarks

*Benchmarks, leaderboards, and analyses for measuring agent and harness evolution quality.*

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

### Safety & Failure Analysis

*Safety risks, failure attribution, and governance mechanisms in harness self-evolution.*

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

## Surveys & Engineering Blogs

*Surveys, position papers, and engineering perspectives on harness architecture and self-evolution.*

- **A Survey of Self-Evolving Agents** — What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence. arXiv'25. [[paper]](https://arxiv.org/abs/2507.21046)
- **Comprehensive Survey** — A Comprehensive Survey of Self-Evolving AI Agents: Bridging Foundation Models and Lifelong Agentic Systems. arXiv'25. [[paper]](https://arxiv.org/abs/2508.07407)
- **Memory Mechanisms Survey** — A Survey of Agent Memory in the Second Half: Towards Self-Evolving and Long-Horizon Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2602.06052)
- **Externalization Survey** — Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering. arXiv'26. [[paper]](https://arxiv.org/abs/2604.08224)
- **Code as Agent Harness** — Toward Executable, Verifiable, and Stateful Agent Systems. arXiv'26. [[paper]](https://arxiv.org/abs/2605.18747)
- **Self-Improvements Survey** — Self-Improvements in Modern Agentic Systems: A Survey. arXiv'26. [[paper]](https://arxiv.org/abs/2607.13104)
- **DSH Security Assessment** — Evaluating Resistance to Indirect Prompt Injection (third-party assessment of DeepSeek Harness). arXiv'26. [[paper]](https://arxiv.org/abs/2608.16393)
- **Harness Engineering** — Anatomy, Architecture, and Evolution of Coding Agents. arXiv'26. [[paper]](https://arxiv.org/abs/2609.00006)
- **Harness Engineering for Self-Improvement** — Lilian Weng, 2026. [[blog]](https://lilianweng.github.io/posts/2026-07-04-harness/)

---

## Contributing

Paper suggestions are welcome! Please open a PR or issue. Each new paper should
have a confirmed arXiv/venue link and a one-line placement rationale. New entries
are first registered in the upstream `LITERATURE-DISCOVERY.md` before appearing
on this list.

## Citation

```bibtex
@misc{harness_self_evolving_list_2026,
  title        = {Awesome Harness Self-Evolving: A Reading List},
  author       = {Wei, Chuyang and Shen, Yifei},
  year         = {2026},
  howpublished = {\url{https://github.com/Weichy9218/Awesome-Harness-Self-Evolving}}
}
```

## License

[MIT](LICENSE). Paper metadata belongs to the respective authors.
