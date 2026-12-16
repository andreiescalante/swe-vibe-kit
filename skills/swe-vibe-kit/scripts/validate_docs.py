#!/usr/bin/env python3
"""Deterministic validator for generated SWE Vibe Kit `docs/swe/` spec suites."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ALLOWED_MERMAID_TYPES = (
    "flowchart",
    "sequenceDiagram",
    "erDiagram",
    "stateDiagram-v2",
    "classDiagram",
)

CANONICAL_ID_RE = re.compile(r"\b((?:FR|NFR|RSK|OQ|SCR|API|ADR|RFC|T)-\d+)\b")
TABLE_DEF_RE = re.compile(r"^\|\s*(?:\*\*)?((?:FR|NFR|RSK|OQ|SCR|API|ADR|RFC|T)-\d+)\b(?:\*\*)?\s*\|")
HEADING_OR_BULLET_DEF_RE = re.compile(
    r"^(?:#{1,6}\s+|[-*]\s+\*\*)((?:FR|NFR|RSK|OQ|SCR|API|ADR|RFC|T)-\d+)\b"
)
FILE_ID_RE = re.compile(r"^((?:ADR|RFC)-\d+)\b")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
TBD_RE = re.compile(r"\b(TBD|TODO)\b")
ER_KEY_TOKENS = {"PK", "FK", "UK"}


def check_mermaid_block(
    rel_display: str,
    start_line: int,
    lines: list[str],
    errors: list[str],
) -> None:
    """Validate Mermaid diagram header and common syntax traps."""
    non_empty = [(idx, ln) for idx, ln in enumerate(lines, start=start_line + 1) if ln.strip() and not ln.strip().startswith("%%")]
    if not non_empty:
        errors.append(f"{rel_display}:{start_line}: empty Mermaid diagram.")
        return

    first_line_no, first_stmt = non_empty[0]
    first_stmt_stripped = first_stmt.strip()
    diagram_type = next((t for t in ALLOWED_MERMAID_TYPES if first_stmt_stripped.startswith(t)), None)
    if diagram_type is None:
        errors.append(
            f"{rel_display}:{first_line_no}: unsupported Mermaid diagram '{first_stmt_stripped}'. "
            f"Allowed: {', '.join(ALLOWED_MERMAID_TYPES)}."
        )
        return

    if diagram_type == "sequenceDiagram":
        for ln_no, ln in non_empty[1:]:
            cleaned = re.sub(r"#\d+;|&[A-Za-z0-9]+;", "", ln)
            if ";" in cleaned:
                errors.append(
                    f"{rel_display}:{ln_no}: raw ';' in sequenceDiagram (use '#59;' or omit semicolons)."
                )

    elif diagram_type == "erDiagram":
        in_entity = False
        for ln_no, ln in non_empty[1:]:
            s = ln.strip()
            if s.endswith("{"):
                in_entity = True
                continue
            if s == "}":
                in_entity = False
                continue
            if in_entity:
                no_comment = re.sub(r'"[^"]*"', "", s).strip()
                parts = no_comment.split()
                if len(parts) >= 3:
                    extra = [p.strip(",") for p in parts[2:]]
                    if not all(tok in ER_KEY_TOKENS for tok in extra):
                        errors.append(
                            f"{rel_display}:{ln_no}: possible multi-word attribute type in erDiagram ('{s}')."
                        )

    elif diagram_type == "flowchart":
        for ln_no, ln in non_empty[1:]:
            s = ln.strip()
            if s.startswith(("subgraph ", "end", "style ", "classDef ", "class ", "linkStyle ")):
                continue
            for m in re.finditer(r"\b[A-Za-z0-9_-]+\[([^\[\]]+)\]", s):
                label = m.group(1).strip()
                if not (label.startswith('"') and label.endswith('"')):
                    if any(ch in label for ch in ("(", ")", ":", "/", "{", "}")):
                        errors.append(
                            f"{rel_display}:{ln_no}: unquoted special character in flowchart label '[{label}]'."
                        )


def validate_docs_dir(docs_dir: Path) -> list[str]:
    """Validate all Markdown specs under docs_dir and return a list of errors."""
    errors: list[str] = []
    if not docs_dir.exists() or not docs_dir.is_dir():
        return [f"Target directory does not exist: {docs_dir}"]

    md_files = sorted(docs_dir.rglob("*.md"))
    if not md_files:
        return [f"No Markdown files found under {docs_dir}"]

    defined_ids: dict[str, list[str]] = {}
    referenced_ids: dict[str, list[str]] = {}

    for path in md_files:
        rel_display = path.relative_to(docs_dir).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()

        file_match = FILE_ID_RE.match(path.stem)
        if file_match:
            defined_ids.setdefault(file_match.group(1), []).append(f"{rel_display}:filename")

        in_fence = False
        fence_char = ""
        fence_len = 0
        fence_lang = ""
        fence_start = 0
        mermaid_lines: list[str] = []
        in_open_questions = False

        for lineno, line in enumerate(lines, start=1):
            stripped = line.lstrip()
            fence_match = re.match(r"^(`{3,}|~{3,})(.*)$", stripped)

            if not in_fence:
                if fence_match:
                    in_fence = True
                    fence_char = fence_match.group(1)[0]
                    fence_len = len(fence_match.group(1))
                    fence_lang = fence_match.group(2).strip().split()[0].lower() if fence_match.group(2).strip() else ""
                    fence_start = lineno
                    mermaid_lines = []
                    continue

                if re.match(r"^#{1,6}\s+", stripped):
                    in_open_questions = "open questions" in stripped.lower()

                # Relative markdown links
                for match in LINK_RE.finditer(line):
                    raw_target = match.group(1).strip().split()[0]
                    if raw_target.startswith(("http://", "https://", "mailto:", "#", "<")):
                        continue
                    target_file = raw_target.split("#", 1)[0]
                    if target_file and not (path.parent / target_file).resolve().exists():
                        errors.append(f"{rel_display}:{lineno}: broken link '{raw_target}'.")

                # Unresolved TBD/TODO outside Open Questions and STATUS.md
                if not in_open_questions and path.name != "STATUS.md":
                    if TBD_RE.search(line):
                        errors.append(f"{rel_display}:{lineno}: unresolved TBD/TODO outside Open Questions.")

                # Canonical ID definitions vs references (skip header/placeholder lines like FR-01...)
                is_table_header = bool(re.match(r"^\|\s*(?:Task ID|Screen ID|API-ID|RSK-ID|OQ-ID)\b", stripped))
                if not is_table_header and "..." not in line:
                    def_id = None
                    t_match = TABLE_DEF_RE.match(stripped)
                    h_match = HEADING_OR_BULLET_DEF_RE.match(stripped)
                    if t_match:
                        def_id = t_match.group(1)
                    elif h_match:
                        def_id = h_match.group(1)

                    if def_id:
                        defined_ids.setdefault(def_id, []).append(f"{rel_display}:{lineno}")
                        if def_id.startswith("OQ-") and t_match:
                            cells = [c.strip() for c in stripped.strip("|").split("|")]
                            if len(cells) >= 6:
                                default_val = cells[3].lower()
                                status_val = cells[-1].lower()
                                if ("open" in status_val or "blocker" in status_val) and default_val in ("", "-", "tbd", "n/a", "none"):
                                    errors.append(
                                        f"{rel_display}:{lineno}: {def_id} is {cells[-1]} without a Recommended Default."
                                    )

                    for id_match in CANONICAL_ID_RE.finditer(line):
                        cid = id_match.group(1)
                        if cid != def_id:
                            referenced_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")
            else:
                if (
                    fence_match
                    and fence_match.group(1)[0] == fence_char
                    and len(fence_match.group(1)) >= fence_len
                    and not fence_match.group(2).strip()
                ):
                    if fence_lang == "mermaid":
                        check_mermaid_block(rel_display, fence_start, mermaid_lines, errors)
                    in_fence = False
                    fence_lang = ""
                elif fence_lang == "mermaid":
                    mermaid_lines.append(line)

        if in_fence:
            errors.append(f"{rel_display}:{fence_start}: unclosed code fence.")

    for cid, locs in sorted(defined_ids.items()):
        if len(locs) > 1:
            errors.append(f"Duplicate definition for {cid}: {', '.join(locs)}")

    for cid, locs in sorted(referenced_ids.items()):
        if cid not in defined_ids:
            errors.append(f"Dangling reference to undefined {cid} at {', '.join(locs[:3])}")

    return errors


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/swe")
    errors = validate_docs_dir(target.resolve())
    if errors:
        print(f"SWE Vibe Kit docs validation FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    md_count = len(list(target.resolve().rglob("*.md")))
    print(f"SWE Vibe Kit docs validation PASSED: {md_count} spec file(s) verified under {target}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
