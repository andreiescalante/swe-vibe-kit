#!/usr/bin/env python3
"""Validate SWE Vibe Kit skill structure, links, line budgets, Mermaid, and docs validator."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "swe-vibe-kit"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS_DIR = SKILL_DIR / "references"
DOCS_VALIDATOR = SKILL_DIR / "scripts" / "validate_docs.py"

sys.path.insert(0, str(DOCS_VALIDATOR.parent))
from validate_docs import check_mermaid_block  # noqa: E402

MAX_SKILL_LINES = 140
MAX_REF_LINES = 140
MAX_TEMPLATES_LINES = 180

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def check_frontmatter(text: str, errors: list[str]) -> None:
    """Verify SKILL.md starts with valid YAML frontmatter containing name and description."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append("skills/swe-vibe-kit/SKILL.md: missing opening '---' frontmatter fence.")
        return

    end_idx = next((idx for idx in range(1, len(lines)) if lines[idx].strip() == "---"), None)
    if end_idx is None:
        errors.append("skills/swe-vibe-kit/SKILL.md: missing closing '---' frontmatter fence.")
        return

    fm_lines = lines[1:end_idx]
    fm_text = "\n".join(fm_lines)

    name_match = re.search(r"^name:\s*(.+)$", fm_text, re.MULTILINE)
    if not name_match or name_match.group(1).strip().strip("\"'") != "swe-vibe-kit":
        errors.append("skills/swe-vibe-kit/SKILL.md: frontmatter must specify 'name: swe-vibe-kit'.")

    desc_match = re.search(r"^description:\s*(.*)$", fm_text, re.MULTILINE)
    if not desc_match:
        errors.append("skills/swe-vibe-kit/SKILL.md: frontmatter must include 'description'.")
        return

    inline_val = desc_match.group(1).strip()
    if inline_val in ("", ">", ">-", "|", "|-"):
        desc_line_idx = next(i for i, line in enumerate(fm_lines) if line.startswith("description:"))
        body = []
        for line in fm_lines[desc_line_idx + 1 :]:
            if re.match(r"^[A-Za-z0-9_-]+:\s*", line):
                break
            if line.strip():
                body.append(line.strip())
        if not body:
            errors.append("skills/swe-vibe-kit/SKILL.md: frontmatter 'description' is empty.")


def check_markdown_file(path: Path, errors: list[str]) -> set[Path]:
    """Validate code fences, Mermaid diagram blocks, and all relative links in a Markdown file."""
    rel_links_resolved: set[Path] = set()
    lines = path.read_text(encoding="utf-8").splitlines()
    rel_display = path.relative_to(ROOT).as_posix()

    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_lang = ""
    fence_start_line = 0
    mermaid_lines: list[str] = []

    for lineno, line in enumerate(lines, start=1):
        stripped = line.lstrip()
        fence_match = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)

        if not in_fence:
            if fence_match:
                in_fence = True
                fence_char = fence_match.group(1)[0]
                fence_len = len(fence_match.group(1))
                fence_lang = fence_match.group(2).strip().split()[0].lower() if fence_match.group(2).strip() else ""
                fence_start_line = lineno
                mermaid_lines = []
                continue

            for match in LINK_RE.finditer(line):
                raw_target = match.group(1).strip().split()[0]
                if raw_target.startswith(("http://", "https://", "mailto:", "#", "<")):
                    continue
                target_path_str = raw_target.split("#", 1)[0]
                if not target_path_str:
                    continue
                resolved = (path.parent / target_path_str).resolve()
                if not resolved.exists():
                    errors.append(f"{rel_display}:{lineno}: broken relative link '{raw_target}'.")
                else:
                    rel_links_resolved.add(resolved)
        else:
            if (
                fence_match
                and fence_match.group(1)[0] == fence_char
                and len(fence_match.group(1)) >= fence_len
                and not fence_match.group(2).strip()
            ):
                if fence_lang == "mermaid":
                    check_mermaid_block(rel_display, fence_start_line, mermaid_lines, errors)
                in_fence = False
                fence_lang = ""
            elif fence_lang == "mermaid":
                mermaid_lines.append(line)

    if in_fence:
        errors.append(f"{rel_display}:{fence_start_line}: unclosed code fence.")

    return rel_links_resolved


def self_test_docs_validator(errors: list[str]) -> None:
    """Smoke-test validate_docs.py against comprehensive valid and broken fixtures."""
    if not DOCS_VALIDATOR.exists():
        errors.append("Missing skill script: skills/swe-vibe-kit/scripts/validate_docs.py")
        return

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        valid_dir = tmp_path / "valid"
        (valid_dir / "adrs").mkdir(parents=True)
        (valid_dir / "rfcs").mkdir(parents=True)
        (valid_dir / "adrs" / "ADR-001-postgres.md").write_text(
            "# ADR-001: Use PostgreSQL\n\n- **Status:** Accepted\n- **Linked Requirements:** FR-01\n",
            encoding="utf-8",
        )
        (valid_dir / "rfcs" / "RFC-001-triage.md").write_text(
            "# RFC-001: AI Triage\n\n- **Status:** Approved\n- **Linked Specs:** FR-01, API-01, ADR-001\n\n"
            "## Impacted Existing Specs\n\n| Existing ID | Change |\n| :--- | :--- |\n| FR-01 | Extend notes |\n\n"
            "## Net-New Requirements\n\n| ID | Title |\n| :--- | :--- |\n| FR-02 | AI triage summary |\n\n"
            "### API-02: POST /api/v1/triage\n",
            encoding="utf-8",
        )
        (valid_dir / "00-project-charter-and-prd.md").write_text(
            "# PRD\n\nUses RFC-9457 error responses.\n\n"
            "| ID | Title |\n| :--- | :--- |\n| FR-01 | Login |\n\n"
            "### Release Priority\n\n| Requirement | Release |\n| :--- | :--- |\n| FR-01 | v1.0 |\n\n"
            "## Open Questions & Assumptions\n\n### Backend\n\nPending vendor TBD.\n\n"
            "| ID | Q | Area | Default | Owner | Status |\n"
            "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
            "| OQ-01 | Region? | Infra | us-east-1 | Lead | Open |\n"
            "| OQ-03 | Billing? | FinOps | Stripe | PM | Resolved (was blocker) |\n",
            encoding="utf-8",
        )
        (valid_dir / "02-system-and-data-architecture.md").write_text(
            "# Arch\n\nSee [ADR-001](adrs/ADR-001-postgres.md).\n\n"
            "| API-ID | Path |\n| :--- | :--- |\n| API-01 | POST /login (FR-01) |\n\n"
            "```mermaid\nflowchart TB\n  API[\"Gateway (HTTPS)\"] --> DB[(Postgres)]\n  A>Flag] --> API\n```\n\n"
            "```mermaid\nsequenceDiagram\n  Client->>API: Login#59; token\n```\n\n"
            "```mermaid\nerDiagram\n  USER {\n    uuid id PK\n    varchar(255) email\n  }\n```\n",
            encoding="utf-8",
        )
        (valid_dir / "06-qa-and-testing-strategy.md").write_text(
            "# QA\n\n| Linked FR | Test |\n| :--- | :--- |\n"
            "| FR-01 | Unit + API login test (RFC-001) |\n"
            "| FR-02 | Eval gate for API-02 |\n",
            encoding="utf-8",
        )
        (valid_dir / "STATUS.md").write_text(
            "# Status\n\n- `OQ-01`: us-east-1\n",
            encoding="utf-8",
        )
        res_ok = subprocess.run(
            [sys.executable, str(DOCS_VALIDATOR), str(valid_dir)],
            capture_output=True,
            text=True,
        )
        if res_ok.returncode != 0:
            errors.append(f"validate_docs.py self-test failed on valid fixture: {res_ok.stderr.strip()}")

        tier1_dir = tmp_path / "tier1_release_heading"
        tier1_dir.mkdir()
        (tier1_dir / "00-prd-and-flows.md").write_text(
            "# PRD & Flows\n\n## Release 1 Functional Requirements\n\n"
            "| ID | Priority | Story |\n| :--- | :--- | :--- |\n"
            "| FR-01 | P0 | Validate SQL migrations in CI |\n\n"
            "## Headless DX Surfaces\n\n"
            "| Screen ID | Platform | Command |\n| :--- | :--- | :--- |\n"
            "| SCR-01 | CLI | `migcheck check` |\n",
            encoding="utf-8",
        )
        (tier1_dir / "01-architecture-and-security.md").write_text(
            "# Arch & Security\n\n| API-ID | Interface | Output |\n| :--- | :--- | :--- |\n"
            "| API-01 | CLI exit codes (FR-01, SCR-01) | `{ \"violations\": [...] }` |\n",
            encoding="utf-8",
        )
        (tier1_dir / "02-roadmap-and-ops.md").write_text(
            "# Roadmap\n\n| Task ID | Milestone | Linked |\n| :--- | :--- | :--- |\n| T-01 | M1 | FR-01, API-01 |\n",
            encoding="utf-8",
        )
        res_tier1 = subprocess.run(
            [sys.executable, str(DOCS_VALIDATOR), str(tier1_dir)],
            capture_output=True,
            text=True,
        )
        if res_tier1.returncode != 0:
            errors.append(f"validate_docs.py self-test failed on Tier 1 Release 1 fixture: {res_tier1.stderr.strip()}")

        broken_dir = tmp_path / "broken"
        (broken_dir / "rfcs").mkdir(parents=True)
        (broken_dir / "00-project-charter-and-prd.md").write_text(
            "# PRD\n\n| ID | Title |\n| :--- | :--- |\n| FR-01 | One |\n| FR-01 | Dup |\n\n"
            "Pending TBD item.\n\n"
            "## Open Questions & Assumptions\n\n| ID | Q | Area | Default | Owner | Status |\n"
            "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
            "| OQ-02 | Billing? | FinOps | Stripe | PM | Blocker |\n",
            encoding="utf-8",
        )
        (broken_dir / "rfcs" / "RFC-001-conflict.md").write_text(
            "# RFC-001: Conflicting Meaning\n\n### FR-01: Redefine Login\n",
            encoding="utf-8",
        )
        (broken_dir / "02-system-and-data-architecture.md").write_text(
            "Links to API-99.\n\n"
            "```mermaid\nflowchart LR\n  A(API (HTTPS)) --> B\n  A[[[ -->\n```\n\n"
            "```mermaid\nsequenceDiagram\n  Client->>API: one; two\n```\n\n"
            "```mermaid\nerDiagram\n  USER {\n    double precision amount\n  }\n```\n",
            encoding="utf-8",
        )
        res_bad = subprocess.run(
            [sys.executable, str(DOCS_VALIDATOR), str(broken_dir)],
            capture_output=True,
            text=True,
        )
        if res_bad.returncode == 0:
            errors.append("validate_docs.py self-test unexpectedly passed on broken fixture.")
        else:
            for expected in (
                "Duplicate definition for FR-01",
                "rfcs/RFC-001-conflict.md:3",
                "Dangling reference to undefined API-99",
                "OQ-02 is marked 'Blocker'",
                "unquoted special character in flowchart label",
                "unclosed bracket in flowchart",
                "raw ';'",
                "multi-word attribute",
                "unresolved TBD",
            ):
                if expected not in res_bad.stderr:
                    errors.append(f"validate_docs.py self-test missed '{expected}' in broken fixture.")


def main() -> int:
    errors: list[str] = []

    if not SKILL_MD.exists():
        print(f"ERROR: Missing {SKILL_MD}", file=sys.stderr)
        return 1

    skill_text = SKILL_MD.read_text(encoding="utf-8")
    skill_line_count = len(skill_text.splitlines())

    check_frontmatter(skill_text, errors)
    if skill_line_count > MAX_SKILL_LINES:
        errors.append(
            f"skills/swe-vibe-kit/SKILL.md: {skill_line_count} lines exceeds progressive-disclosure limit of {MAX_SKILL_LINES}."
        )

    md_files = [
        ROOT / "README.md",
        ROOT / "CONTRIBUTING.md",
        SKILL_MD,
        *sorted(REFS_DIR.glob("*.md")),
    ]
    evals_md = ROOT / "evals" / "scenarios.md"
    if evals_md.exists():
        md_files.append(evals_md)

    skill_links: set[Path] = set()
    for md_file in md_files:
        if not md_file.exists():
            errors.append(f"Missing expected file: {md_file.relative_to(ROOT).as_posix()}")
            continue
        resolved = check_markdown_file(md_file, errors)
        if md_file == SKILL_MD:
            skill_links = resolved

    ref_files = sorted(REFS_DIR.glob("*.md"))
    max_ref_seen = 0
    max_ref_name = ""
    for ref_file in ref_files:
        ref_lines = len(ref_file.read_text(encoding="utf-8").splitlines())
        ref_limit = MAX_TEMPLATES_LINES if ref_file.name == "templates-index.md" else MAX_REF_LINES
        if ref_lines > ref_limit:
            errors.append(
                f"{ref_file.relative_to(ROOT).as_posix()}: {ref_lines} lines exceeds anti-bloat limit of {ref_limit}."
            )
        if ref_lines > max_ref_seen:
            max_ref_seen = ref_lines
            max_ref_name = ref_file.name
        if ref_file.resolve() not in skill_links:
            errors.append(
                f"Orphaned reference file not linked from SKILL.md: {ref_file.relative_to(ROOT).as_posix()}"
            )

    self_test_docs_validator(errors)

    if errors:
        print("SWE Vibe Kit validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"SWE Vibe Kit validation PASSED: {len(md_files)} markdown files checked, "
        f"{len(ref_files)} references linked, SKILL.md is {skill_line_count}/{MAX_SKILL_LINES} lines, "
        f"largest reference is {max_ref_name} ({max_ref_seen} lines), validate_docs.py self-test OK."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
