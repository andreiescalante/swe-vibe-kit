#!/usr/bin/env python3
"""Deterministic linter & ID/link validator for generated `docs/swe/` spec suites.

Note: RFC table rows reusing an existing ID (e.g., FR-01) are treated as mentions rather
than semantic clashes; Phase 6's cross-document audit checks semantic drift.
"""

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

CANONICAL_ID_RE = re.compile(r"\b((?:FR|NFR|RSK|OQ|SCR|API|T)-\d+|(?:ADR|RFC)-\d{3})\b")
TABLE_DEF_RE = re.compile(
    r"^\|\s*(?:\*\*)?((?:FR|NFR|RSK|OQ|SCR|API|T)-\d+|(?:ADR|RFC)-\d{3})\b(?:\*\*)?\s*\|"
)
HEADING_OR_BULLET_DEF_RE = re.compile(
    r"^(?:#{1,6}\s+|[-*]\s+\*\*)((?:FR|NFR|RSK|OQ|SCR|API|T)-\d+|(?:ADR|RFC)-\d{3})\b"
)
FILE_ID_RE = re.compile(r"^((?:ADR|RFC)-\d{3})\b")
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
TBD_RE = re.compile(r"\b(TBD|TODO)\b")
ER_KEY_TOKENS = {"PK", "FK", "UK"}

SHAPE_WRAPPERS = (
    ("(((", ")))"),
    ("[(", ")]"),
    ("([", "])"),
    ("[[", "]]"),
    ("((", "))"),
    ("{{", "}}"),
    ("[/", "/]"),
    ("[\\", "\\]"),
    ("[/", "\\]"),
    ("[\\", "/]"),
    ("[", "]"),
    ("(", ")"),
    ("{", "}"),
)
SPECIAL_LABEL_CHARS = set("():/{}[]")
BRACKET_PAIRS = {"[": "]", "(": ")", "{": "}"}
CLOSING_BRACKETS = {"]", ")", "}"}

SECONDARY_SECTION_KEYWORDS = (
    "priority",
    "release",
    "matrix",
    "traceability",
    "summary",
    "roadmap",
    "milestone",
)
PRIMARY_COL0_HEADERS = {
    "id",
    "fr-id",
    "fr id",
    "nfr-id",
    "nfr id",
    "rsk-id",
    "rsk id",
    "oq-id",
    "oq id",
    "scr-id",
    "scr id",
    "screen id",
    "api-id",
    "api id",
    "t-id",
    "task id",
    "req id",
    "requirement id",
    "risk id",
}
RESOLVED_STATUSES = {
    "resolved",
    "closed",
    "done",
    "approved",
    "approved default",
    "accepted",
    "deferred",
    "wontfix",
    "n/a",
}


def strip_quotes_and_pipes(line: str) -> str:
    """Replace double-quoted strings and |edge labels| with spaces for bracket checking."""
    out: list[str] = []
    i = 0
    n = len(line)
    in_quote = False
    in_pipe = False
    while i < n:
        ch = line[i]
        if ch == '"' and not in_pipe:
            in_quote = not in_quote
            out.append(" ")
        elif ch == "|" and not in_quote:
            in_pipe = not in_pipe
            out.append(" ")
        elif in_quote or in_pipe:
            out.append(" ")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def check_flowchart_line(rel_display: str, ln_no: int, line: str, errors: list[str]) -> None:
    """Lint a single Mermaid flowchart line for unbalanced brackets and unquoted special labels."""
    s = line.strip()
    if s.startswith(("subgraph ", "end", "style ", "classDef ", "class ", "linkStyle ", "direction ", "click ")):
        return

    # 1. Check balanced brackets outside quotes, |edge labels|, and asymmetric A>Flag] shapes
    cleaned = strip_quotes_and_pipes(s)
    cleaned = re.sub(r"\b([A-Za-z0-9_]+)>([^\]\n]*)\]", r"\1 \2 ", cleaned)
    stack: list[str] = []
    for ch in cleaned:
        if ch in BRACKET_PAIRS:
            stack.append(BRACKET_PAIRS[ch])
        elif ch in CLOSING_BRACKETS:
            if not stack or stack[-1] != ch:
                errors.append(f"{rel_display}:{ln_no}: unbalanced bracket '{ch}' in flowchart.")
                return
            stack.pop()
    if stack:
        errors.append(f"{rel_display}:{ln_no}: unclosed bracket in flowchart.")
        return

    # 2. Extract node shape labels: <id><shape_opener>...<shape_closer>
    i = 0
    n = len(s)
    in_quote = False
    in_pipe = False
    while i < n:
        ch = s[i]
        if ch == '"' and not in_pipe:
            in_quote = not in_quote
            i += 1
            continue
        if ch == "|" and not in_quote:
            in_pipe = not in_pipe
            i += 1
            continue
        if in_quote or in_pipe:
            i += 1
            continue

        if ch == ">" and i > 0 and re.match(r"[A-Za-z0-9_]", s[i - 1]):
            end_pos = -1
            q = False
            for j in range(i + 1, n):
                if s[j] == '"':
                    q = not q
                elif not q and s[j] == "]":
                    end_pos = j
                    break
            if end_pos != -1:
                inner = s[i + 1 : end_pos].strip()
                if inner and not (inner.startswith('"') and inner.endswith('"')):
                    if any(bad in inner for bad in SPECIAL_LABEL_CHARS):
                        errors.append(
                            f"{rel_display}:{ln_no}: unquoted special character in flowchart label '>{inner}]'."
                        )
                i = end_pos + 1
                continue

        if ch in ("[", "(", "{") and i > 0 and re.match(r"[A-Za-z0-9_.:-]", s[i - 1]):
            matched = False
            for opener, closer in SHAPE_WRAPPERS:
                if s.startswith(opener, i):
                    end_pos = -1
                    if len(opener) == 1:
                        depth = 0
                        q = False
                        for j in range(i, n):
                            cj = s[j]
                            if cj == '"':
                                q = not q
                            elif not q:
                                if cj == opener:
                                    depth += 1
                                elif cj == closer:
                                    depth -= 1
                                    if depth == 0:
                                        end_pos = j
                                        break
                    else:
                        q = False
                        j = i + len(opener)
                        while j <= n - len(closer):
                            if s[j] == '"':
                                q = not q
                            elif not q and s.startswith(closer, j):
                                end_pos = j
                                break
                            j += 1

                    if end_pos != -1:
                        inner = s[i + len(opener) : end_pos].strip()
                        if inner and not (inner.startswith('"') and inner.endswith('"')):
                            if any(bad in inner for bad in SPECIAL_LABEL_CHARS):
                                errors.append(
                                    f"{rel_display}:{ln_no}: unquoted special character in flowchart label '{opener}{inner}{closer}'."
                                )
                        i = end_pos + len(closer)
                        matched = True
                        break
            if matched:
                continue
        i += 1


def check_mermaid_block(
    rel_display: str,
    start_line: int,
    lines: list[str],
    errors: list[str],
) -> None:
    """Lint Mermaid diagram headers and common syntax traps."""
    non_empty = [
        (idx, ln)
        for idx, ln in enumerate(lines, start=start_line + 1)
        if ln.strip() and not ln.strip().startswith("%%")
    ]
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
            check_flowchart_line(rel_display, ln_no, ln, errors)


def is_rfc_file(path: Path, docs_dir: Path) -> bool:
    """Return True if path lives in rfcs/ or is named RFC-NNN-*.md."""
    rel = path.relative_to(docs_dir).as_posix()
    return rel.startswith("rfcs/") or bool(re.match(r"^RFC-\d{3}\b", path.stem))


def is_owner_file(prefix: str, path: Path, docs_dir: Path, in_open_questions: bool) -> bool:
    """Return True if this core file/section is the canonical definition home for prefix."""
    rel = path.relative_to(docs_dir).as_posix()
    name = path.name
    if prefix in ("FR", "NFR", "RSK"):
        return name.startswith("00-")
    if prefix == "SCR":
        return name.startswith(("01-", "00-prd-and-flows"))
    if prefix == "API":
        return name.startswith(("02-", "01-architecture-and-security"))
    if prefix == "T":
        return name.startswith(("09-", "02-roadmap-and-ops"))
    if prefix == "ADR":
        return rel.startswith("adrs/") or bool(re.match(r"^ADR-\d{3}\b", path.stem))
    if prefix == "RFC":
        return is_rfc_file(path, docs_dir)
    if prefix == "OQ":
        return in_open_questions and name != "STATUS.md"
    return False


def is_primary_table_def(table_col0: str, heading_title: str) -> bool:
    """Avoid treating secondary summary/priority tables in PRDs as duplicate ID definitions."""
    if any(kw in heading_title for kw in SECONDARY_SECTION_KEYWORDS):
        return False
    if not table_col0:
        return True
    norm = re.sub(r"\(.*?\)", "", table_col0).replace("*", "").replace("`", "").strip().lower()
    return norm in PRIMARY_COL0_HEADERS


def check_oq_row(rel_display: str, lineno: int, candidate_id: str, stripped_line: str, errors: list[str]) -> None:
    """Validate Open Questions table row status and Recommended Default."""
    cells = [c.strip() for c in stripped_line.strip("|").split("|")]
    if len(cells) < 6:
        return
    default_val = cells[3].lower()
    raw_status = cells[-1]
    status_lower = raw_status.lower()
    primary_status = re.split(r"[(\[:—–-]", status_lower, maxsplit=1)[0].strip()

    if primary_status in RESOLVED_STATUSES:
        return
    if primary_status in ("blocker", "blocked") or "blocker" in status_lower:
        errors.append(
            f"{rel_display}:{lineno}: {candidate_id} is marked '{raw_status}' and must be resolved before Phase 6."
        )
    elif primary_status == "open" and default_val in ("", "-", "tbd", "n/a", "none"):
        errors.append(
            f"{rel_display}:{lineno}: {candidate_id} is {raw_status} without a Recommended Default."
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
    secondary_owner_candidates: list[tuple[str, str, int]] = []
    rfc_candidates: list[tuple[str, bool, str, int, str, bool]] = []

    for path in md_files:
        rel_display = path.relative_to(docs_dir).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        in_rfc = is_rfc_file(path, docs_dir)

        file_defined_id: str | None = None
        file_match = FILE_ID_RE.match(path.stem)
        if file_match:
            candidate = file_match.group(1)
            prefix = candidate.split("-", 1)[0]
            if is_owner_file(prefix, path, docs_dir, False):
                file_defined_id = candidate
                defined_ids.setdefault(candidate, []).append(f"{rel_display}:filename")

        in_fence = False
        fence_char = ""
        fence_len = 0
        fence_lang = ""
        fence_start = 0
        mermaid_lines: list[str] = []
        oq_heading_level: int | None = None
        current_heading = ""
        in_table = False
        table_col0 = ""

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
                    in_table = False
                    table_col0 = ""
                    continue

                h_lvl_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
                if h_lvl_match:
                    lvl = len(h_lvl_match.group(1))
                    current_heading = h_lvl_match.group(2).lower()
                    if "open questions" in current_heading:
                        oq_heading_level = lvl
                    elif oq_heading_level is not None and lvl <= oq_heading_level:
                        oq_heading_level = None

                in_open_questions = oq_heading_level is not None

                is_table_line = stripped.startswith("|")
                is_table_header_row = False
                is_table_sep_row = False
                if is_table_line:
                    if not in_table:
                        in_table = True
                        is_table_header_row = True
                        first_cell = stripped.strip("|").split("|", 1)[0]
                        table_col0 = first_cell.strip()
                    elif re.match(r"^\|\s*:?-{2,}", stripped):
                        is_table_sep_row = True
                else:
                    in_table = False
                    table_col0 = ""

                for match in LINK_RE.finditer(line):
                    raw_target = match.group(1).strip().split()[0]
                    if raw_target.startswith(("http://", "https://", "mailto:", "#", "<")):
                        continue
                    target_file = raw_target.split("#", 1)[0]
                    if target_file and not (path.parent / target_file).resolve().exists():
                        errors.append(f"{rel_display}:{lineno}: broken link '{raw_target}'.")

                if not in_open_questions and path.name != "STATUS.md":
                    if TBD_RE.search(line):
                        errors.append(f"{rel_display}:{lineno}: unresolved TBD/TODO outside Open Questions.")

                is_legacy_header = bool(re.match(r"^\|\s*(?:Task ID|Screen ID|API-ID|RSK-ID|OQ-ID)\b", stripped))
                is_placeholder_row = bool(
                    re.match(r"^\|\s*(?:\*\*)?(?:FR|NFR|RSK|OQ|SCR|API|ADR|RFC|T)-\d+\.{2,}", stripped)
                )
                if not is_table_header_row and not is_table_sep_row and not is_legacy_header and not is_placeholder_row:
                    def_id: str | None = None
                    t_match = TABLE_DEF_RE.match(stripped)
                    h_match = HEADING_OR_BULLET_DEF_RE.match(stripped)
                    candidate_id = t_match.group(1) if t_match else (h_match.group(1) if h_match else None)

                    if candidate_id:
                        prefix = candidate_id.split("-", 1)[0]
                        if in_rfc and candidate_id != file_defined_id:
                            is_heading_def = bool(h_match) and not t_match
                            if prefix == "OQ" and in_open_questions and t_match:
                                check_oq_row(rel_display, lineno, candidate_id, stripped, errors)
                            rfc_candidates.append(
                                (candidate_id, is_heading_def, rel_display, lineno, stripped, in_open_questions)
                            )
                            def_id = candidate_id
                        elif is_owner_file(prefix, path, docs_dir, in_open_questions):
                            allow_table = not t_match or is_primary_table_def(table_col0, current_heading)
                            if candidate_id.startswith("OQ-") and t_match:
                                check_oq_row(rel_display, lineno, candidate_id, stripped, errors)
                            if allow_table:
                                if candidate_id != file_defined_id:
                                    def_id = candidate_id
                                    defined_ids.setdefault(def_id, []).append(f"{rel_display}:{lineno}")
                            else:
                                def_id = candidate_id
                                secondary_owner_candidates.append((candidate_id, rel_display, lineno))

                    for id_match in CANONICAL_ID_RE.finditer(line):
                        cid = id_match.group(1)
                        if cid != def_id and cid != file_defined_id:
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

    # Pass 2a: fallback-register secondary owner-file tables only if not already defined in primary tables
    primary_defined_keys = set(defined_ids.keys())
    for cid, rel_display, lineno in secondary_owner_candidates:
        if cid in primary_defined_keys:
            referenced_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")
        else:
            defined_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")

    # Pass 2b: resolve Delta RFC ID additions vs. references vs. clashes
    core_defined_keys = set(defined_ids.keys())
    for cid, is_heading_def, rel_display, lineno, _stripped, in_oq in rfc_candidates:
        prefix = cid.split("-", 1)[0]
        if prefix == "OQ" and not in_oq:
            referenced_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")
            continue
        if cid in core_defined_keys:
            if is_heading_def:
                defined_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")
            else:
                referenced_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")
        else:
            defined_ids.setdefault(cid, []).append(f"{rel_display}:{lineno}")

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
