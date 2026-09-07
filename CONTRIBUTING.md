# Contributing

Pull requests are welcome. This reading list aims for broad coverage and
reader-friendliness — every entry needs a confirmed arXiv/venue link and a
clear category placement.

## 1. How the data flows

```text
CORPUS-LEDGER.md  (Tier A: audited systems, upstream survey)
LITERATURE-DISCOVERY.md  (discovery queue & Tier B, upstream survey)
        │
        ▼  (manual transcription)
README.md / README_zh.md  (this repository, hand-maintained)
data/paper-meta.md  (bibliographic metadata reference)
```

The README files are **hand-maintained** — edit them directly. The upstream
`LITERATURE-DISCOVERY.md` is the single registration point for new papers;
every paper on this list should be traceable there or in `CORPUS-LEDGER.md`.

## 2. Adding a paper

1. Confirm the paper has a stable arXiv ID or published venue.
2. Check that it fits the scope: the system writes durable state outside the
   current rollout, and a later invocation reloads that state to change behavior.
   Pure weight-only self-improvement (SPIN, TTRL, etc.) is excluded.
3. Add a line to the appropriate category in **both** `README.md` and
   `README_zh.md`, following the existing format:
   ```
   - **ShortName** — Full Title. Venue'YY. [[paper]](https://arxiv.org/abs/XXXX.XXXXX) [[code]](https://github.com/...)
   ```
4. If the paper is not yet in the upstream `LITERATURE-DISCOVERY.md`, note this
   in your PR description — registration happens upstream.
5. Run the consistency check before opening a PR:
   ```bash
   python3 scripts/check_consistency.py
   ```

## 3. What the check script verifies

- No duplicate arXiv IDs
- README.md and README_zh.md have the same set of papers
- Every paper is traceable to `CORPUS-LEDGER.md` or `LITERATURE-DISCOVERY.md`
- No broken link syntax

## 4. Fixing metadata

- **Title** — use the title from the paper itself. If a paper was accepted at a
  venue, update `arXiv'YY` to the venue short form (e.g., `ICLR'24`, `EMNLP'26`).
- **Code** — link the canonical repository, not a mirror or fork. Leave out the
  `[[code]]` tag if no official repo exists; do not guess.

## 5. Categories

Papers are organized by their primary persistent write target, following the
survey's evolution-object taxonomy:

| Category | What evolves |
|---|---|
| Instruction / Prompt Optimization | Instruction text (historical predecessors) |
| Context, Memory & Skill | Cross-task memory, experience, tool libraries, skill entries |
| Workflow & Topology | Step sequences, node graphs, role structures |
| Executable Harness Code | Control flow, tools, middleware, agent codebases |
| Optimizer / Meta-level | The improvement mechanism itself |
| Joint Model–Harness | Model weights + harness state (boundary references) |
| Safety & Failure Analysis | Risks, failure attribution, governance for evolution |
| Evaluation & Benchmarks | Benchmarks, leaderboards, attribution analyses |
| Theory & Analysis | ZO correspondences, statistical perspectives |
| Surveys & Engineering Blogs | Surveys, position papers, engineering perspectives |

Within each category, papers are sorted chronologically.

## 6. Scope

The edited object must be **model-external state**, modified using **run-time
feedback**, with the **base model frozen**. Joint model–harness systems are
included as boundary references. Harness *design* work and purely weight-side
methods are out of scope.
