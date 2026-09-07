#!/usr/bin/env python3
"""Check that the paper list is internally consistent and traceable.

Checks:
  1. No duplicate arXiv IDs within README.md
  2. Every arXiv link points to a syntactically valid ID
  3. README.md and README_zh.md have the same set of arXiv IDs
  4. Every arXiv ID in README.md can be found in at least one of:
     - CORPUS-LEDGER.md  (Tier A audited rows)
     - LITERATURE-DISCOVERY.md  (Tier B table + discovery queues)
  5. No broken markdown link syntax in paper entries

Exit non-zero on any failure so this can gate a commit.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SURVEY_ROOT = ROOT.parent  # harness-evolution/

README_EN = ROOT / "README.md"
README_ZH = ROOT / "README_zh.md"
LEDGER = SURVEY_ROOT / "CORPUS-LEDGER.md"
DISCOVERY = SURVEY_ROOT / "LITERATURE-DISCOVERY.md"

ARXIV_URL_RE = re.compile(r"arxiv\.org/abs/(\d{4}\.\d{4,5})")
ARXIV_BARE_RE = re.compile(r"\b(\d{4}\.\d{4,5})\b")
BLOG_LINK_RE = re.compile(r"\[\[(?:paper|code|blog)\]\]\(([^)]+)\)")


def extract_arxiv_ids(text: str) -> list[str]:
    return list(set(ARXIV_URL_RE.findall(text)) | set(ARXIV_BARE_RE.findall(text)))


def extract_entry_ids(readme_text: str) -> list[str]:
    ids = []
    for line in readme_text.splitlines():
        if line.startswith("- **"):
            found = ARXIV_URL_RE.findall(line)
            ids.extend(found)
    return ids


def check_duplicates(ids: list[str], source: str) -> list[str]:
    seen = {}
    problems = []
    for arxiv_id in ids:
        if arxiv_id in seen:
            problems.append(f"Duplicate arXiv ID {arxiv_id} in {source}")
        seen[arxiv_id] = True
    return problems


def check_link_syntax(text: str, source: str) -> list[str]:
    problems = []
    for i, line in enumerate(text.splitlines(), 1):
        if not line.startswith("- **"):
            continue
        links = BLOG_LINK_RE.findall(line)
        for url in links:
            if url.startswith("http") and " " in url:
                problems.append(f"{source}:{i}: URL contains space: {url}")
            if url.startswith("http") and not (
                url.startswith("https://") or url.startswith("http://")
            ):
                problems.append(f"{source}:{i}: malformed URL: {url}")
    return problems


def main() -> int:
    problems: list[str] = []

    if not README_EN.exists():
        problems.append(f"Missing {README_EN}")
        print("\n".join(f"ERROR: {p}" for p in problems), file=sys.stderr)
        return 1

    en_text = README_EN.read_text()
    en_ids = extract_entry_ids(en_text)

    # 1. Duplicates in English README
    problems.extend(check_duplicates(en_ids, "README.md"))

    # 2. Link syntax
    problems.extend(check_link_syntax(en_text, "README.md"))

    # 3. Bilingual sync
    if README_ZH.exists():
        zh_text = README_ZH.read_text()
        zh_ids = extract_entry_ids(zh_text)
        problems.extend(check_duplicates(zh_ids, "README_zh.md"))
        problems.extend(check_link_syntax(zh_text, "README_zh.md"))

        en_set, zh_set = set(en_ids), set(zh_ids)
        for missing in sorted(en_set - zh_set):
            problems.append(f"{missing} is in README.md but missing from README_zh.md")
        for extra in sorted(zh_set - en_set):
            problems.append(f"{extra} is in README_zh.md but missing from README.md")
    else:
        problems.append("README_zh.md not found")

    # 4. Traceability to upstream sources
    upstream_ids: set[str] = set()
    for src in (LEDGER, DISCOVERY):
        if src.exists():
            upstream_ids.update(extract_arxiv_ids(src.read_text()))
        else:
            problems.append(f"Upstream source not found: {src.name}")

    en_set = set(en_ids)
    untraced = sorted(en_set - upstream_ids)
    for arxiv_id in untraced:
        problems.append(
            f"{arxiv_id} is in README.md but not found in "
            "CORPUS-LEDGER.md or LITERATURE-DISCOVERY.md"
        )

    # Report
    if problems:
        for p in problems:
            print(f"ERROR: {p}", file=sys.stderr)
        return 1

    # Count non-blog entries (those with arXiv IDs)
    blog_count = sum(
        1
        for line in en_text.splitlines()
        if line.startswith("- **") and not ARXIV_URL_RE.search(line)
    )
    print(
        f"Consistent: {len(en_ids)} papers + {blog_count} blog entries, "
        f"no duplicates, bilingual sync OK, "
        f"all traceable to upstream sources"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
