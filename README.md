<!-- Reading list aligned with the Harness Evolution Survey v7. Generated catalogue
     blocks are rendered from data/papers.json and data/pending_audit.json. -->

# Awesome Harness Self-Evolving

This reading list follows a narrow audit object: a self-evolving harness writes
harness-owned state outside the current rollout, a later invocation reloads that
state and it affects behavior, and a candidate-level gate or explicit
deterministic write rule governs the transition. Optimization searches within
one update loop; evolution records state that survives into later invocations.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [中文](README_zh.md)

## How to read the tags

The catalogue is organized by four substrate eras rather than by a maturity
ladder. State-transition semantics and reuse reach are cross-cutting fields:

<!-- BEGIN:STATS -->
Cross-cutting tags are shown beside each title. **State-transition semantics** use `write-through`, `search-time selection`, or `separated confirmation` only when the committed record supplies that audit field; coverage entries remain `not protocol-audited`. **Reuse reach** is `time horizon × scope`; both values are `U` here until the survey's field-migration revision. These labels describe audit fields, not quality or maturity.
<!-- END:STATS -->

`U` means that the v7 reuse fields await the ledger field-migration revision.
For coverage entries, `not protocol-audited` is intentional; no transition
protocol is inferred from a title, benchmark, or the word “validation”. The
legacy editable-surface field remains available in the committed data for
provenance, but it is not the main README axis.

## Paper catalogue by substrate era

<!-- BEGIN:CATALOGUE -->

### Declarative text

**Prompt-optimization antecedents — historical antecedents pending audit**

| Paper | Venue | State-transition semantics | Reuse reach (time × scope) | Links |
|---|---|---|---|---|
| **ProTeGi** · [Automatic Prompt Optimization with “Gradient Descent” and Beam Search](https://arxiv.org/abs/2305.03495) | arXiv'23 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2305.03495) |
| **TextGrad** · [TextGrad: Automatic “Differentiation” via Text](https://arxiv.org/abs/2406.07496) | arXiv'24 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2406.07496) |
| **APE** · [Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910) | arXiv'22 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2211.01910) |
| **OPRO** · [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) | arXiv'23 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2309.03409) [code](https://github.com/google-deepmind/opro) [audit](docs/audit-table.md#representative-systems) |
| **Promptbreeder** · [Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution](https://arxiv.org/abs/2309.16797) | arXiv'23 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2309.16797) |
| **MIPROv2** · [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs](https://arxiv.org/abs/2406.11695) | arXiv'24 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2406.11695) [audit](docs/audit-table.md#representative-systems) |
| **GEPA** · [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2507.19457) [code](https://github.com/gepa-ai/gepa) [audit](docs/audit-table.md#representative-systems) |

### Memory, context, and skill

| Paper | Venue | State-transition semantics | Reuse reach (time × scope) | Links |
|---|---|---|---|---|
| **Evo-Memory** · [Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857) | arXiv'25 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2511.20857) |
| **SkillForge** · [SkillForge: Forging Domain-Specific, Self-Evolving Agent Skills in Cloud Technical Support](https://arxiv.org/abs/2604.08618) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2604.08618) [audit](docs/audit-table.md#representative-systems) |
| **Reflexion** · [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) | arXiv'23 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2303.11366) [audit](docs/audit-table.md#representative-systems) |
| **Voyager** · [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) | arXiv'23 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2305.16291) [audit](docs/audit-table.md#representative-systems) |
| **ExpeL** · [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | arXiv'23 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2308.10144) |
| **Dynamic Cheatsheet** · [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952) | arXiv'25 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2504.07952) |
| **ReasoningBank** · [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](https://arxiv.org/abs/2509.25140) | arXiv'25 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2509.25140) [code](https://github.com/google-research/reasoning-bank) |
| **Memp** · [Memp: Exploring Agent Procedural Memory](https://arxiv.org/abs/2508.06433) | arXiv'25 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2508.06433) [code](https://github.com/zjunlp/MemP) |
| **ACE** · [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) | arXiv'25 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2510.04618) |
| **AWM** · [Agent Workflow Memory](https://arxiv.org/abs/2409.07429) | arXiv'24 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2409.07429) |
| **MemAct** · [Memory as Action: Autonomous Context Curation for Long-Horizon Agentic Tasks](https://arxiv.org/abs/2510.12635) | arXiv'25 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2510.12635) |
| **Trace2Skill** · [Trace2Skill: Distill Trajectory-Local Lessons into Transferable Agent Skills](https://arxiv.org/abs/2603.25158) | arXiv'26 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2603.25158) [audit](docs/audit-table.md#representative-systems) |
| **SkillCAT** · [SkillCAT: Contrastive, Assessment-Augmented and Topology-Aware Skill Self-Evolution for LLM Agents](https://arxiv.org/abs/2606.13317) | arXiv'26 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2606.13317) [audit](docs/audit-table.md#representative-systems) |
| **SkillAdaptor** · [SkillAdaptor: Self-Adapting Skills for LLM Agents from Trajectories](https://arxiv.org/abs/2606.01311) | arXiv'26 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2606.01311) [code](https://github.com/zjunlp/SkillAdaptor) [audit](docs/audit-table.md#representative-systems) |
| **SkillOpt** · [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) | arXiv'26 | separated confirmation | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.23904) [audit](docs/audit-table.md#representative-systems) |
| **SkillOpt-Lite** · [SkillOpt-Lite: Better and Faster Agent Self-evolution via One Line of Vibe](https://arxiv.org/abs/2607.03451) | arXiv'26 | separated confirmation | U × U (pending migration) | [abs](https://arxiv.org/abs/2607.03451) [code](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite) [audit](docs/audit-table.md#representative-systems) |

### Workflow, file, and code

| Paper | Venue | State-transition semantics | Reuse reach (time × scope) | Links |
|---|---|---|---|---|
| **GPTSwarm** · [GPTSwarm: Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) | arXiv'24 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2402.16823) [code](https://github.com/metauto-ai/gptswarm) |
| **MASS** · [Multi-Agent Design: Optimizing Agents with Better Prompts and Topologies](https://arxiv.org/abs/2502.02533) | arXiv'25 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2502.02533) |
| **ScoreFlow** · [ScoreFlow: Mastering LLM Agent Workflows via Score-based Preference Optimization](https://arxiv.org/abs/2502.04306) | arXiv'25 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2502.04306) [code](https://github.com/Gen-Verse/ScoreFlow) |
| **AFlow** · [AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762) | arXiv'24 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2410.10762) [code](https://github.com/FoundationAgents/AFlow) |
| **MaAS** · [Multi-agent Architecture Search via Agentic Supernet](https://arxiv.org/abs/2502.04180) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2502.04180) |
| **AgentSquare** · [AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153) | arXiv'24 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2410.06153) [code](https://github.com/tsinghua-fib-lab/AgentSquare) |
| **AutoHarness** · [AutoHarness: improving LLM agents by automatically synthesizing a code harness](https://arxiv.org/abs/2603.03329) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2603.03329) [audit](docs/audit-table.md#representative-systems) |
| **Meta-Harness** · [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2603.28052) [code](https://yoonholee.com/meta-harness/) [audit](docs/audit-table.md#representative-systems) |
| **Agentic Harness Engineering** · [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](https://arxiv.org/abs/2604.25850) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2604.25850) [audit](docs/audit-table.md#representative-systems) |
| **Continual Harness** · [Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998) | arXiv'26 | write-through | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.09998) |
| **ADAS** · [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) | arXiv'24 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2408.08435) |
| **ELM** · [Evolution through Large Models](https://arxiv.org/abs/2206.08896) | arXiv'22 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2206.08896) |
| **ThetaEvolve** · [ThetaEvolve: Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2511.23473) [code](https://github.com/ypwang61/ThetaEvolve) |
| **AlphaEvolve** · [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2506.13131) |
| **ShinkaEvolve** · [ShinkaEvolve: Towards Open-Ended and Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2509.19349) |
| **DGM** · [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2505.22954) |
| **SICA** · [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) | arXiv'25 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2504.15228) |
| **DemoEvolve** · [DemoEvolve: Overcoming Sparse Feedback in Agentic Harness Evolution with Demonstrations](https://arxiv.org/abs/2605.24539) | arXiv'26 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.24539) |
| **Self-Harness** · [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) | arXiv'26 | separated confirmation | U × U (pending migration) | [abs](https://arxiv.org/abs/2606.09498) [audit](docs/audit-table.md#representative-systems) |
| **STOP** · [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) | COLM'24 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2310.02304) [audit](docs/audit-table.md#representative-systems) |
| **MCE** · [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2601.21557) [audit](docs/audit-table.md#representative-systems) |
| **Gödel Agent** · [Gödel Agent: A Self-Referential Agent Framework for Recursively Self-Improvement](https://arxiv.org/abs/2410.04444) | arXiv'24 | search-time selection | U × U (pending migration) | [abs](https://arxiv.org/abs/2410.04444) |

### Plugin and ecosystem (emerging)

Pending discovery candidates are listed below; no paper is promoted into this era before registration and protocol audit.

### Reference lanes

| Paper | Venue | State-transition semantics | Reuse reach (time × scope) | Links |
|---|---|---|---|---|
| **SEAL** · [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) | arXiv'25 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2506.10943) |
| **SIA** · [SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.27276) |
| **AdaEvolve** · [AdaEvolve: Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2602.20133) |
| **AutoAgent** · [AutoAgent: Evolving Cognition and Elastic Memory Orchestration for Adaptive Agents](https://arxiv.org/abs/2603.09716) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2603.09716) |
| **Code as Agent Harness** · [Code as Agent Harness: Toward Executable, Verifiable, and Stateful Agent Systems](https://arxiv.org/abs/2605.18747) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.18747) |
| **Harness Updating Is Not Harness Benefit** · [Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents](https://arxiv.org/abs/2605.30621) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2605.30621) [code](https://github.com/A-EVO-Lab/a-evolve/tree/release/harness-evolution) |
| **Ouroboros** · [Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311) | arXiv'26 | not protocol-audited | U × U (pending migration) | [abs](https://arxiv.org/abs/2608.08311) [audit](docs/audit-table.md#representative-systems) |
<!-- END:CATALOGUE -->

## Pending audit and discovery

The following registration checklist is copied from the survey verification
proposal. Registration is a discovery status, not evidence of persistent
evolution. Names marked `awaiting locator` have no fabricated link or source.

<!-- BEGIN:BY-SURFACE -->
| Category | Names | Registration status | Audit note |
|---|---|---|---|
| plugin/ecosystem, registry | Alita; CodeMem; CORAL; Mem0; HarnessX; DeepSeek EIP/Cordis; MCP survey | registered; verification pending | Check whether the item is reusable state, transfer infrastructure, or a permission/evaluator constraint; do not infer persistent evolution from the name. |
| resource-to-skill / context-to-harness | SkillWeaver; MemSkill; MUSE-Autoskill; Evo-Harness; HarnessEvolve; Recursive Harness Self-Improvement; Hierarchical Self-Improvement; Adaptive Auto-Harness | registered; verification pending | Audit the primary object, reload path, candidate freeze, and promotion evidence; an abstract supports only a proposal-level description. |
| 3D / embodied skill | SHAPER | registered; verification pending | Record environment modality first; do not infer a gate or rollback from the title or abstract. |
| 3D / embodied skill | 3D-skillopt | awaiting locator | No formal title, version, or primary URL is available in this workspace. |
| GUI harness | UI-Voyager; ClawBench | registered; verification pending | Treat GUI as an environment modality; ClawBench is primarily an evaluation environment and is not itself an evolution protocol. |
| auto-research loop | CycleResearcher; AgentRxiv; Dolphin; NovelSeek; AI Co-scientist; ResearchAgent; Agent Laboratory; Autodata; FunSearch; AI Scientist | registered; verification pending | Separate one-shot pipelines, model-weight updates, and harness-state updates before assigning a substrate or protocol tag. |
| auto-research loop | AutoResearchClaw | awaiting locator | A reference mention exists, but no formal discovery entry and primary locator have been registered. |
| confirmation / security adjacent | Reveal; ScientistOne; Ouroboros; Beyond Static Sandboxing; Fault-Tolerant Sandboxing | registered; verification pending | Use these as confirmation, containment, or recovery audit leads; they do not replace source attribution for any protocol claim. |
| explicitly unregistered; no local locator | Argus | registered; verification pending | Argus: A General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks (arXiv 2608.05144; github.com/microsoft/ArgusAgent). Registered 2026-09-07; audit the durable project state, mission gates, and reload path before any protocol claim. |
<!-- END:BY-SURFACE -->

## Companion documents

| Document | Purpose |
|---|---|
| [docs/audit-table.md](docs/audit-table.md) | Field-level protocol notes and primary-source anchors |
| [docs/evaluation-protocol.md](docs/evaluation-protocol.md) | Evolution-trajectory reporting schema |
| [docs/literature-map.md](docs/literature-map.md) | Discovery and coverage map |
| [docs/open-problems.md](docs/open-problems.md) | Transfer, permission, evaluator, and governance questions |
| [docs/glossary.md](docs/glossary.md) | Symbols and protocol terms |

## Contributing

The catalogue is generated. Edit `data/paper-meta.md` for presentation metadata
and `data/papers.json` only through the upstream audit workflow. Add discovery
leads to `data/pending_audit.json` with a registration status; do not assign a
protocol or claim persistent evolution from an abstract alone.

Regenerate and check the rendered blocks with:

```bash
python3 scripts/build_readme.py
python3 scripts/check_consistency.py
```

## Citation

~~~bibtex
@misc{harness_self_evolving_list_2026,
  title        = {Awesome Harness Self-Evolving: A Reading List Organized by
                  Substrate Era and State-Transition Semantics},
  author       = {Wei, Chuyang and Shen, Yifei},
  year         = {2026},
  howpublished = {\url{https://github.com/Weichy9218/Awesome-Harness-Self-Evolving}}
}
~~~

## License

[MIT](LICENSE). Paper metadata belongs to the respective authors.
