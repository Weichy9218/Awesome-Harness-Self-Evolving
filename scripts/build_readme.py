#!/usr/bin/env python3
"""Render the survey-v7 reading list from committed data.

The paper catalogue remains data-driven. This renderer reorganizes the legacy
editable-surface field into the four substrate eras and adds cross-cutting
transition/reuse columns without introducing a new corpus snapshot or counts.
Pending discovery rows live in ``data/pending_audit.json`` and are rendered in
the final section of both READMEs.
"""

from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "papers.json"
PENDING = ROOT / "data" / "pending_audit.json"
AUDIT_PAGE = ROOT / "docs" / "audit-table.md"
AUDIT_ANCHOR = "docs/audit-table.md#representative-systems"
TODO = "TODO"

PROTOCOL_LABELS = {
    "en": {"write-through": "write-through", "search-time selection": "search-time selection", "separated confirmation": "separated confirmation"},
    "zh": {"write-through": "直写", "search-time selection": "搜索期选择", "separated confirmation": "分离确认"},
}

ERA_TITLES = {
    "en": {
        "declarative_text": "Declarative text",
        "memory_context_skill": "Memory, context, and skill",
        "workflow_file_code": "Workflow, file, and code",
        "plugin_ecosystem": "Plugin and ecosystem (emerging)",
        "reference_lanes": "Reference lanes",
    },
    "zh": {
        "declarative_text": "Declarative text：指令、prompt 与 demonstration",
        "memory_context_skill": "Memory、context 与 skill",
        "workflow_file_code": "Workflow、file 与 code",
        "plugin_ecosystem": "Plugin 与 ecosystem（emerging）",
        "reference_lanes": "Reference lanes",
    },
}

LEVEL_ORDER = {"L0": 0, "L1": 1, "L2": 2, "L3": 3, "L4": 4, "L5": 5, "—": 6}


def audited_ids():
    if not AUDIT_PAGE.exists():
        return set()
    body = AUDIT_PAGE.read_text().split("## Representative systems", 1)
    if len(body) < 2:
        return set()
    section = body[1].split("\n##", 1)[0]
    return set(re.findall(r"abs/(\d{4}\.\d{4,5})", section))


AUDITED = audited_ids()


def base_level(paper):
    return paper["level"].rstrip("†‡")


def era_for(paper):
    """Map the preserved legacy surface to the v7 substrate backbone."""
    level = base_level(paper)
    if level == "L0":
        return "declarative_text"
    if level == "L1":
        return "memory_context_skill"
    if level in {"L2", "L3", "L4"}:
        return "workflow_file_code"
    return "reference_lanes"


def headline(paper):
    name = f"**{paper['name']}**"
    if paper.get("title", TODO) == TODO:
        return f"[{name}]({paper['url']})"
    return f"{name} · [{paper['title']}]({paper['url']})"


def links_cell(paper):
    links = [f"[abs]({paper['url']})"]
    if paper.get("code", TODO) != TODO:
        links.append(f"[code]({paper['code']})")
    if paper["arxiv"] in AUDITED:
        links.append(f"[audit]({AUDIT_ANCHOR})")
    return " ".join(links)


def transition_cell(paper, lang):
    if paper["tier"] == "B":
        return "not protocol-audited"
    return PROTOCOL_LABELS[lang].get(paper.get("protocol", ""), "U")


def reuse_cell(_paper, lang):
    # The new reuse fields await the ledger migration; U is intentional.
    return "U × U (pending migration)" if lang == "en" else "U × U（待 field migration）"


def render_stats(_payload, lang):
    if lang == "en":
        return (
            "Cross-cutting tags are shown beside each title. **State-transition semantics** "
            "use `write-through`, `search-time selection`, or `separated confirmation` only "
            "when the committed record supplies that audit field; coverage entries remain "
            "`not protocol-audited`. **Reuse reach** is `time horizon × scope`; both values "
            "are `U` here until the survey's field-migration revision. These labels describe "
            "audit fields, not quality or maturity."
        )
    return (
        "横向标签显示在每个标题旁。**state-transition semantics** 只有在现有记录提供审计字段时才使用 "
        "`write-through`、`search-time selection` 或 `separated confirmation`；覆盖条目保留 "
        "`not protocol-audited`。**reuse reach** 采用 `time horizon × scope`，在 survey 完成 field migration "
        "前两项均记为 `U`。这些标签是审计字段，不表示质量或成熟度。"
    )


def render_catalogue(payload, lang):
    head = (
        "| Paper | Venue | State-transition semantics | Reuse reach (time × scope) | Links |\n|---|---|---|---|---|"
        if lang == "en"
        else "| 论文 | 出处 | state-transition semantics | reuse reach（time × scope） | 链接 |\n|---|---|---|---|---|"
    )
    era_keys = ("declarative_text", "memory_context_skill", "workflow_file_code", "plugin_ecosystem", "reference_lanes")
    groups = {key: [] for key in era_keys}
    for paper in sorted(payload["papers"], key=lambda p: (era_keys.index(era_for(p)), LEVEL_ORDER.get(base_level(p), 99), p.get("cid") or p["arxiv"])):
        groups[era_for(paper)].append(paper)

    rows = []
    for era in era_keys:
        if era == "plugin_ecosystem":
            rows.extend([f"\n### {ERA_TITLES[lang][era]}", "", "Pending discovery candidates are listed below; no paper is promoted into this era before registration and protocol audit." if lang == "en" else "待审计候选列在下方；完成登记和 protocol audit 前，不将论文纳入本分区。"])
            continue
        if not groups[era]:
            continue
        rows.extend([f"\n### {ERA_TITLES[lang][era]}", ""])
        if era == "declarative_text":
            label = "Prompt-optimization antecedents — historical antecedents pending audit" if lang == "en" else "Prompt-optimization antecedents——historical antecedents，待审计"
            rows.extend([f"**{label}**", ""])
        rows.append(head)
        for paper in groups[era]:
            rows.append(
                f"| {headline(paper)} | {paper['venue']} | {transition_cell(paper, lang)} "
                f"| {reuse_cell(paper, lang)} | {links_cell(paper)} |"
            )
    return "\n".join(rows)


def render_pending(lang):
    records = json.loads(PENDING.read_text()) if PENDING.exists() else []
    if lang == "en":
        rows = ["| Category | Names | Registration status | Audit note |", "|---|---|---|---|"]
        for row in records:
            rows.append(f"| {row['category']} | {row['names']} | {row['status_en']} | {row['note_en']} |")
    else:
        rows = ["| 类别 | 名称 | 登记状态 | 审计备注 |", "|---|---|---|---|"]
        for row in records:
            rows.append(f"| {row['category']} | {row['names']} | {row['status_zh']} | {row['note_zh']} |")
    return "\n".join(rows)


def splice(text, name, body, path):
    begin, end = f"<!-- BEGIN:{name} -->", f"<!-- END:{name} -->"
    if begin not in text or end not in text:
        raise SystemExit(f"ERROR: {path.name} is missing the {name} markers")
    head, rest = text.split(begin, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{begin}\n{body}\n{end}{tail}"


def main():
    if not DATA.exists():
        print(f"ERROR: missing {DATA}", file=sys.stderr)
        return 1
    payload = json.loads(DATA.read_text())
    for lang, filename in (("en", "README.md"), ("zh", "README_zh.md")):
        path = ROOT / filename
        text = path.read_text()
        text = splice(text, "STATS", render_stats(payload, lang), path)
        text = splice(text, "CATALOGUE", render_catalogue(payload, lang), path)
        text = splice(text, "BY-SURFACE", render_pending(lang), path)
        path.write_text(text)
        print(f"rendered v7 blocks into {filename}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
