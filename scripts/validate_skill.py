#!/usr/bin/env python3
"""Validate Vibe SWE Kit skill structure, links, line budget, and Mermaid blocks."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "vibe-swe-kit"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS_DIR = SKILL_DIR / "references"

MAX_SKILL_LINES = 140
MAX_REF_LINES = 140
MAX_TEMPLATES_LINES = 180
ALLOWED_MERMAID_TYPES = (
    "flowchart",
    "sequenceDiagram",
    "erDiagram",
    "stateDiagram-v2",
    "classDiagram",
)

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def check_frontmatter(text: str, errors: list[str]) -> None:
    """Verify SKILL.md starts with valid YAML frontmatter containing name and description."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append("skills/vibe-swe-kit/SKILL.md: missing opening '---' frontmatter fence.")
        return

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break

    if end_idx is None:
        errors.append("skills/vibe-swe-kit/SKILL.md: missing closing '---' frontmatter fence.")
        return

    fm_lines = lines[1:end_idx]
    fm_text = "\n".join(fm_lines)

    name_match = re.search(r"^name:\s*(.+)$", fm_text, re.MULTILINE)
    if not name_match or name_match.group(1).strip().strip("\"'") != "vibe-swe-kit":
        errors.append("skills/vibe-swe-kit/SKILL.md: frontmatter must specify 'name: vibe-swe-kit'.")

    desc_match = re.search(r"^description:\s*(.*)$", fm_text, re.MULTILINE)
    if not desc_match:
        errors.append("skills/vibe-swe-kit/SKILL.md: frontmatter must include 'description'.")
        return

    inline_val = desc_match.group(1).strip()
    if inline_val in ("", ">", ">-", "|", "|-"):
        # Multi-line YAML scalar: ensure at least one indented content line follows.
        desc_line_idx = next(i for i, line in enumerate(fm_lines) if line.startswith("description:"))
        body = []
        for line in fm_lines[desc_line_idx + 1 :]:
            if re.match(r"^[A-Za-z0-9_-]+:\s*", line):
                break
            if line.strip():
                body.append(line.strip())
        if not body:
            errors.append("skills/vibe-swe-kit/SKILL.md: frontmatter 'description' is empty.")


def check_markdown_file(path: Path, errors: list[str]) -> set[Path]:
    """Validate code fences, Mermaid diagram headers, and relative links in a Markdown file."""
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
                if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                if not raw_target.startswith(("./", "../")):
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
            if fence_match and fence_match.group(1)[0] == fence_char and len(fence_match.group(1)) >= fence_len and not fence_match.group(2).strip():
                if fence_lang == "mermaid":
                    first_stmt = next(
                        (ln.strip() for ln in mermaid_lines if ln.strip() and not ln.strip().startswith("%%")),
                        "",
                    )
                    if not any(first_stmt.startswith(t) for t in ALLOWED_MERMAID_TYPES):
                        errors.append(
                            f"{rel_display}:{fence_start_line}: unsupported or empty Mermaid diagram '{first_stmt}'. "
                            f"Allowed: {', '.join(ALLOWED_MERMAID_TYPES)}."
                        )
                in_fence = False
                fence_lang = ""
            elif fence_lang == "mermaid":
                mermaid_lines.append(line)

    if in_fence:
        errors.append(f"{rel_display}:{fence_start_line}: unclosed code fence.")

    return rel_links_resolved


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
            f"skills/vibe-swe-kit/SKILL.md: {skill_line_count} lines exceeds progressive-disclosure limit of {MAX_SKILL_LINES}."
        )

    md_files = [
        ROOT / "README.md",
        ROOT / "CONTRIBUTING.md",
        SKILL_MD,
        *sorted(REFS_DIR.glob("*.md")),
    ]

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

    if errors:
        print("Vibe SWE Kit validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Vibe SWE Kit validation PASSED: {len(md_files)} markdown files checked, "
        f"{len(ref_files)} references linked, SKILL.md is {skill_line_count}/{MAX_SKILL_LINES} lines, "
        f"largest reference is {max_ref_name} ({max_ref_seen} lines)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
