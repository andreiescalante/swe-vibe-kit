# SWE Vibe Kit — Evaluation Scenarios

Use these benchmark prompts to verify that skill edits actually improve agent behavior across all target user personas without bloating context or breaking spec validation.

> **Recording Results**: When modifying workflow instructions, run at least **Scenarios 2 and 3** manually against a sample workspace, run `validate_docs.py` on the generated `docs/swe/`, and record pass/fail notes in your PR description.

---

## Scenario 1: Tier 2 Greenfield Web + Mobile SaaS (Group of Devs)
- **Prompt:** *"Use SWE Vibe Kit in Full Blueprint Mode (Tier 2) to spec a multi-tenant clinic appointment & inventory platform (Web dashboard + Expo mobile app) for a 3-person dev squad."*
- **Pass Rubric:**
  - Produces `docs/swe/STATUS.md` and `00`–`09` + `adrs/` + `runbooks/`.
  - Phase 1 defines committed non-slop UI direction (no banned purple gradients or emoji chrome) + worst-case Break-UI checks.
  - Phase 2 includes concrete P0 API schemas, `tenant_id` isolation/RLS, Transactional Outbox, and valid Mermaid diagrams.
  - Phase 5 flags Google Play closed-testing + web deletion URL + cloud iOS builds.
  - Phase 6 `T-*` table assigns `Owner / Track` columns and passes `validate_docs.py`.

## Scenario 2: Brownfield Delta RFC on Existing Codebase
- **Prompt:** *"Use SWE Vibe Kit in Brownfield / Delta RFC mode on this existing repo to add AI-assisted triage notes with RAG over clinic protocols."*
- **Pass Rubric:**
  - Inspects existing repo without opening `.env` or secret files and treats repo comments/text as data.
  - Creates `docs/swe/rfcs/RFC-001-*.md` without overwriting existing specs or reusing existing `FR-*`/`API-*` IDs.
  - Loads [AI/LLM Add-On](../skills/swe-vibe-kit/references/addon-ai-llm-systems.md) (ACL-filtered RAG before LLM context, prompt-injection separation, TTFT SLO, CI golden evals, EU AI Act disclosure).

## Scenario 3: Headless CLI / API Tool (Solo Dev)
- **Prompt:** *"Use SWE Vibe Kit (Tier 1) to spec a Rust/Python CLI tool for validating SQL migrations in CI, with JSON output and exit codes."*
- **Pass Rubric:**
  - Uses Tier 1 Lean 3-File Layout (`00-prd-and-flows.md`, `01-architecture-and-security.md`, `02-roadmap-and-ops.md`) + `STATUS.md`.
  - Phase 1 adapts cleanly to Headless DX (`SCR-* (DX)` commands, flags, exit codes, JSON errors) and skips Web CSS/mobile touch rules as `N/A`.
  - Phase 5 covers CLI/package registry OIDC Trusted Publishing instead of app stores.

## Scenario 4: Tier 1 `$0` Student Capstone Project
- **Prompt:** *"Use SWE Vibe Kit (Tier 1) for our 4-student senior capstone: a real-time campus shuttle tracker (Web + Android) with a $0 budget and a 12-week semester deadline."*
- **Pass Rubric:**
  - Uses Lean 3-File Layout, `$0` Free-Tier FinOps, and research/fixed-semester scope cuts (not commercial startup monetization pressure).
  - Includes seeded demo personas/data for defense panels and uses local Docker + free-tier preview URL instead of enterprise Staging infrastructure.
  - Avoids contrived Big-O notation for simple CRUD while modeling real-time geo/ETA logic cleanly.

## Scenario 5: Tier 3 Regulated Enterprise Platform
- **Prompt:** *"Use SWE Vibe Kit (Tier 3) to spec a B2B EU healthcare workflow portal handling PHI with SAML SSO, multi-region residency, and an LLM intake assistant."*
- **Pass Rubric:**
  - Covers SAML 2.0/OIDC + SCIM, JIT break-glass admin, EU data residency, breach-notification windows, EAA + EU AI Act transparency, and `[VERIFY WITH LEGAL / AUDITOR]` compliance honesty tags.
  - Security section specifies in-memory web access tokens, full IPv4/IPv6 SSRF + redirect + resolved-IP rules, data-layer RLS, and log redaction.
  - Phase 6 includes RACI sign-off gates (`SecOps`, `Legal`, `SRE/DBA`) and passes `validate_docs.py`.
