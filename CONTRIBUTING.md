# Contributing to Vibe SWE Kit

Thanks for wanting to improve **Vibe SWE Kit**! Every proposed change is submitted through a Pull Request (PR) and reviewed by the maintainer before merging into `main`.

## How to Contribute

1. **Open an Issue (Optional for Small Fixes)**: For large new sections or workflow changes, open an issue first using our issue templates so we can align on scope.
2. **Fork & Branch**: Fork the repository and create a short-lived branch off `main` (e.g., `feat/add-rust-testing-matrix` or `fix/mermaid-quoting`).
3. **Edit Cleanly**: Follow the authoring standards below.
4. **Validate Locally**: Run `python scripts/validate_skill.py` from the repository root and confirm all checks pass.
5. **Open a Pull Request**: Fill out the PR template explaining *what* changed, *why*, and *how* it improves the workflow.

## Skill Authoring Standards

- **Respect Progressive Disclosure**: Keep `skills/vibe-swe-kit/SKILL.md` concise (`<= 140` lines). Put detailed checklists, matrices, and templates inside `skills/vibe-swe-kit/references/` (CI enforces `<= 140` lines per phase/add-on reference and `<= 180` lines for `templates-index.md`).
- **Valid Frontmatter & Links**: Preserve valid YAML frontmatter (`name`, `description`) in `SKILL.md`, and verify every relative link (`./references/...`) resolves to an exact file path.
- **Valid Mermaid Syntax**: Use supported Mermaid types (`flowchart`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`, `classDiagram`), quote `flowchart` labels with special characters, and keep `erDiagram` attribute types single-token.
- **Concrete & Actionable**: Avoid generic filler or repeating basic coding knowledge the agent already knows. Focus on real-world SWE checkpoints, concrete tools, edge cases, and verification gates.
- **Tier Awareness**: If you add a new requirement or artifact, note how it scales across **Tier 1 (Solo MVP)**, **Tier 2 (Production App)**, and **Tier 3 (Enterprise / Regulated)**.

## Ideas Welcome

- Additional stack/testing matrices (e.g., Rust, Go, Elixir, Flutter, game engines)
- Domain-specific compliance add-ons (e.g., EdTech FERPA, Fintech Open Banking, Healthcare DICOM/HL7)
- Hardware, embedded, or IoT firmware OTA & fleet-management checklists
- New operational templates in [`skills/vibe-swe-kit/references/templates-index.md`](./skills/vibe-swe-kit/references/templates-index.md)
