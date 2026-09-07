<!-- 与 Harness Evolution Survey v7 对齐的阅读清单。生成区块来自
     data/papers.json 与 data/pending_audit.json。 -->

# Awesome Harness Self-Evolving

本清单采用一个可审计的对象定义：self-evolving harness 把 harness-owned
state 写出当前 rollout，后续 invocation 能重新加载并影响行为，并由候选级
gate 或明确的确定性写入规则约束转移。optimization 只描述一个 update loop
内的搜索；evolution 要求 state 进入后续 invocation。

[English](README.md)

## 如何阅读标签

清单按四个 substrate era 组织，不构成成熟度阶梯。state-transition semantics
和 reuse reach 是横向字段：

<!-- BEGIN:STATS -->
横向标签显示在每个标题旁。**state-transition semantics** 只有在现有记录提供审计字段时才使用 `write-through`、`search-time selection` 或 `separated confirmation`；覆盖条目保留 `not protocol-audited`。**reuse reach** 采用 `time horizon × scope`，在 survey 完成 field migration 前两项均记为 `U`。这些标签是审计字段，不表示质量或成熟度。
<!-- END:STATS -->

`U` 表示 v7 reuse 字段等待 ledger field-migration revision。覆盖条目标记为
`not protocol-audited`；不能从标题、benchmark 或论文中的 “validation” 一词
反推出 transition protocol。提交的数据保留旧 editable-surface 字段作为
provenance，但它不再是 README 的主轴。

## 按 substrate era 浏览论文

<!-- BEGIN:CATALOGUE -->

### Declarative text：指令、prompt 与 demonstration

**Prompt-optimization antecedents——historical antecedents，待审计**

| 论文 | 出处 | state-transition semantics | reuse reach（time × scope） | 链接 |
|---|---|---|---|---|
| **ProTeGi** · [Automatic Prompt Optimization with “Gradient Descent” and Beam Search](https://arxiv.org/abs/2305.03495) | arXiv'23 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2305.03495) |
| **TextGrad** · [TextGrad: Automatic “Differentiation” via Text](https://arxiv.org/abs/2406.07496) | arXiv'24 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2406.07496) |
| **APE** · [Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910) | arXiv'22 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2211.01910) |
| **OPRO** · [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) | arXiv'23 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2309.03409) [code](https://github.com/google-deepmind/opro) [audit](docs/audit-table.md#representative-systems) |
| **Promptbreeder** · [Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution](https://arxiv.org/abs/2309.16797) | arXiv'23 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2309.16797) |
| **MIPROv2** · [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs](https://arxiv.org/abs/2406.11695) | arXiv'24 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2406.11695) [audit](docs/audit-table.md#representative-systems) |
| **GEPA** · [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2507.19457) [code](https://github.com/gepa-ai/gepa) [audit](docs/audit-table.md#representative-systems) |

### Memory、context 与 skill

| 论文 | 出处 | state-transition semantics | reuse reach（time × scope） | 链接 |
|---|---|---|---|---|
| **Evo-Memory** · [Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857) | arXiv'25 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2511.20857) |
| **SkillForge** · [SkillForge: Forging Domain-Specific, Self-Evolving Agent Skills in Cloud Technical Support](https://arxiv.org/abs/2604.08618) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2604.08618) [audit](docs/audit-table.md#representative-systems) |
| **Reflexion** · [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) | arXiv'23 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2303.11366) [audit](docs/audit-table.md#representative-systems) |
| **Voyager** · [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) | arXiv'23 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2305.16291) [audit](docs/audit-table.md#representative-systems) |
| **ExpeL** · [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | arXiv'23 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2308.10144) |
| **Dynamic Cheatsheet** · [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952) | arXiv'25 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2504.07952) |
| **ReasoningBank** · [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](https://arxiv.org/abs/2509.25140) | arXiv'25 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2509.25140) [code](https://github.com/google-research/reasoning-bank) |
| **Memp** · [Memp: Exploring Agent Procedural Memory](https://arxiv.org/abs/2508.06433) | arXiv'25 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2508.06433) [code](https://github.com/zjunlp/MemP) |
| **ACE** · [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) | arXiv'25 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2510.04618) |
| **AWM** · [Agent Workflow Memory](https://arxiv.org/abs/2409.07429) | arXiv'24 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2409.07429) |
| **MemAct** · [Memory as Action: Autonomous Context Curation for Long-Horizon Agentic Tasks](https://arxiv.org/abs/2510.12635) | arXiv'25 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2510.12635) |
| **Trace2Skill** · [Trace2Skill: Distill Trajectory-Local Lessons into Transferable Agent Skills](https://arxiv.org/abs/2603.25158) | arXiv'26 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2603.25158) [audit](docs/audit-table.md#representative-systems) |
| **SkillCAT** · [SkillCAT: Contrastive, Assessment-Augmented and Topology-Aware Skill Self-Evolution for LLM Agents](https://arxiv.org/abs/2606.13317) | arXiv'26 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2606.13317) [audit](docs/audit-table.md#representative-systems) |
| **SkillAdaptor** · [SkillAdaptor: Self-Adapting Skills for LLM Agents from Trajectories](https://arxiv.org/abs/2606.01311) | arXiv'26 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2606.01311) [code](https://github.com/zjunlp/SkillAdaptor) [audit](docs/audit-table.md#representative-systems) |
| **SkillOpt** · [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) | arXiv'26 | 分离确认 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.23904) [audit](docs/audit-table.md#representative-systems) |
| **SkillOpt-Lite** · [SkillOpt-Lite: Better and Faster Agent Self-evolution via One Line of Vibe](https://arxiv.org/abs/2607.03451) | arXiv'26 | 分离确认 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2607.03451) [code](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite) [audit](docs/audit-table.md#representative-systems) |

### Workflow、file 与 code

| 论文 | 出处 | state-transition semantics | reuse reach（time × scope） | 链接 |
|---|---|---|---|---|
| **GPTSwarm** · [GPTSwarm: Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) | arXiv'24 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2402.16823) [code](https://github.com/metauto-ai/gptswarm) |
| **MASS** · [Multi-Agent Design: Optimizing Agents with Better Prompts and Topologies](https://arxiv.org/abs/2502.02533) | arXiv'25 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2502.02533) |
| **ScoreFlow** · [ScoreFlow: Mastering LLM Agent Workflows via Score-based Preference Optimization](https://arxiv.org/abs/2502.04306) | arXiv'25 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2502.04306) [code](https://github.com/Gen-Verse/ScoreFlow) |
| **AFlow** · [AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762) | arXiv'24 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2410.10762) [code](https://github.com/FoundationAgents/AFlow) |
| **MaAS** · [Multi-agent Architecture Search via Agentic Supernet](https://arxiv.org/abs/2502.04180) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2502.04180) |
| **AgentSquare** · [AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153) | arXiv'24 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2410.06153) [code](https://github.com/tsinghua-fib-lab/AgentSquare) |
| **AutoHarness** · [AutoHarness: improving LLM agents by automatically synthesizing a code harness](https://arxiv.org/abs/2603.03329) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2603.03329) [audit](docs/audit-table.md#representative-systems) |
| **Meta-Harness** · [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2603.28052) [code](https://yoonholee.com/meta-harness/) [audit](docs/audit-table.md#representative-systems) |
| **Agentic Harness Engineering** · [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](https://arxiv.org/abs/2604.25850) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2604.25850) [audit](docs/audit-table.md#representative-systems) |
| **Continual Harness** · [Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998) | arXiv'26 | 直写 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.09998) |
| **ADAS** · [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) | arXiv'24 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2408.08435) |
| **ELM** · [Evolution through Large Models](https://arxiv.org/abs/2206.08896) | arXiv'22 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2206.08896) |
| **ThetaEvolve** · [ThetaEvolve: Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2511.23473) [code](https://github.com/ypwang61/ThetaEvolve) |
| **AlphaEvolve** · [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2506.13131) |
| **ShinkaEvolve** · [ShinkaEvolve: Towards Open-Ended and Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2509.19349) |
| **DGM** · [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2505.22954) |
| **SICA** · [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) | arXiv'25 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2504.15228) |
| **DemoEvolve** · [DemoEvolve: Overcoming Sparse Feedback in Agentic Harness Evolution with Demonstrations](https://arxiv.org/abs/2605.24539) | arXiv'26 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.24539) |
| **Self-Harness** · [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) | arXiv'26 | 分离确认 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2606.09498) [audit](docs/audit-table.md#representative-systems) |
| **STOP** · [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) | COLM'24 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2310.02304) [audit](docs/audit-table.md#representative-systems) |
| **MCE** · [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2601.21557) [audit](docs/audit-table.md#representative-systems) |
| **Gödel Agent** · [Gödel Agent: A Self-Referential Agent Framework for Recursively Self-Improvement](https://arxiv.org/abs/2410.04444) | arXiv'24 | 搜索期选择 | U × U（待 field migration） | [abs](https://arxiv.org/abs/2410.04444) |

### Plugin 与 ecosystem（emerging）

待审计候选列在下方；完成登记和 protocol audit 前，不将论文纳入本分区。

### Reference lanes

| 论文 | 出处 | state-transition semantics | reuse reach（time × scope） | 链接 |
|---|---|---|---|---|
| **SEAL** · [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) | arXiv'25 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2506.10943) |
| **SIA** · [SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.27276) |
| **AdaEvolve** · [AdaEvolve: Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2602.20133) |
| **AutoAgent** · [AutoAgent: Evolving Cognition and Elastic Memory Orchestration for Adaptive Agents](https://arxiv.org/abs/2603.09716) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2603.09716) |
| **Code as Agent Harness** · [Code as Agent Harness: Toward Executable, Verifiable, and Stateful Agent Systems](https://arxiv.org/abs/2605.18747) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.18747) |
| **Harness Updating Is Not Harness Benefit** · [Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents](https://arxiv.org/abs/2605.30621) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2605.30621) [code](https://github.com/A-EVO-Lab/a-evolve/tree/release/harness-evolution) |
| **Ouroboros** · [Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311) | arXiv'26 | not protocol-audited | U × U（待 field migration） | [abs](https://arxiv.org/abs/2608.08311) [audit](docs/audit-table.md#representative-systems) |
<!-- END:CATALOGUE -->

## Pending audit 与 discovery

下面的登记核对表来自 survey 核验提案。登记状态只是 discovery 信息，不是
persistent evolution 的证据。`awaiting locator` 不提供虚构链接或出处。

<!-- BEGIN:BY-SURFACE -->
| 类别 | 名称 | 登记状态 | 审计备注 |
|---|---|---|---|
| plugin/ecosystem, registry | Alita; CodeMem; CORAL; Mem0; HarnessX; DeepSeek EIP/Cordis; MCP survey | 已登记；待核对 | 核对其属于可复用 state、transfer infrastructure，还是 permission/evaluator 约束；不能从名称推断 persistent evolution。 |
| resource-to-skill / context-to-harness | SkillWeaver; MemSkill; MUSE-Autoskill; Evo-Harness; HarnessEvolve; Recursive Harness Self-Improvement; Hierarchical Self-Improvement; Adaptive Auto-Harness | 已登记；待核对 | 核对 primary object、reload、candidate freeze 和 promotion evidence；摘要只支持提出/报告层面的描述。 |
| 3D / embodied skill | SHAPER | 已登记；待核对 | 先记录 environment modality；不能从标题或摘要推断 gate 或 rollback。 |
| 3D / embodied skill | 3D-skillopt | awaiting locator | 当前工作区没有正式题名、版本或 primary URL。 |
| GUI harness | UI-Voyager; ClawBench | 已登记；待核对 | GUI 是 environment modality；ClawBench 主要是评测环境，本身不是 evolution protocol。 |
| auto-research loop | CycleResearcher; AgentRxiv; Dolphin; NovelSeek; AI Co-scientist; ResearchAgent; Agent Laboratory; Autodata; FunSearch; AI Scientist | 已登记；待核对 | 先区分 one-shot pipeline、model-weight update 和 harness-state update，再决定 substrate 或 protocol tag。 |
| auto-research loop | AutoResearchClaw | awaiting locator | 已有参考文献中的提及，但尚未登记正式 discovery 条目和 primary locator。 |
| confirmation / security adjacent | Reveal; ScientistOne; Ouroboros; Beyond Static Sandboxing; Fault-Tolerant Sandboxing | 已登记；待核对 | 仅作为 confirmation、containment 或 recovery 的审计线索；不能替代 protocol claim 的 source attribution。 |
| explicitly unregistered; no local locator | Argus | 已登记；待核对 | Argus: A General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks（arXiv 2608.05144；github.com/microsoft/ArgusAgent）。2026-09-07 已登记；协议结论前需审计 durable project state、mission gate 与 reload 路径。 |
<!-- END:BY-SURFACE -->

## 配套文档

| 文档 | 用途 |
|---|---|
| [docs/audit-table.md](docs/audit-table.md) | 字段级 protocol 记录与 primary-source anchor |
| [docs/evaluation-protocol.md](docs/evaluation-protocol.md) | evolution trajectory 报告 schema |
| [docs/literature-map.md](docs/literature-map.md) | discovery 与 coverage map |
| [docs/open-problems.md](docs/open-problems.md) | transfer、permission、evaluator 与治理问题 |
| [docs/glossary.md](docs/glossary.md) | 符号和 protocol 术语 |

## 贡献

目录由脚本生成。展示元数据改 `data/paper-meta.md`；`data/papers.json` 的
protocol 与 substrate 字段遵循上游 audit workflow。新的 discovery 线索写入
`data/pending_audit.json` 并保留登记状态；仅凭摘要不能赋予 protocol 或
persistent evolution 结论。

重新生成并检查：

```bash
python3 scripts/build_readme.py
python3 scripts/check_consistency.py
```

## 引用

~~~bibtex
@misc{harness_self_evolving_list_2026,
  title        = {Awesome Harness Self-Evolving: A Reading List Organized by
                  Substrate Era and State-Transition Semantics},
  author       = {Wei, Chuyang and Shen, Yifei},
  year         = {2026},
  howpublished = {\url{https://github.com/Weichy9218/Awesome-Harness-Self-Evolving}}
}
~~~

## 许可

[MIT](LICENSE)。论文元数据归各自作者所有。
