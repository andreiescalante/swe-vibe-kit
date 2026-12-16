# Phase 6: Consistency Audit, Roadmap & Build Handoff

**Output files:**
- `docs/swe/09-implementation-roadmap.md` *(Tier 1 Lean Layout: append to `docs/swe/02-roadmap-and-ops.md`)*
- `AGENTS.md` *(repo root, compact build-handoff pointer—generate/update with user approval)*

---

## 1. Cross-Document Consistency Audit (Mandatory Gate)

Before generating the implementation roadmap or writing application code, **re-read every file in `docs/swe/`** (do not audit from conversation memory) and fix any drift:

1. **PRD ↔ UX / DX**: Every `P0` `FR-*` has a defined `SCR-*` screen or headless DX surface, user flow, and edge-case UI/error state.
2. **PRD / UX ↔ Architecture & ERD**: Every screen/CLI action and requirement maps to an `API-*` contract (with concrete P0 schemas), database entity/column, and index.
3. **Architecture ↔ Domain Logic & Math**: Stateful entities have matching `stateDiagram-v2` transitions, invariants, outbox/concurrency controls, and property tests.
4. **Architecture ↔ Security & Multi-Tenancy**: Every endpoint enforces AuthN/AuthZ (including BOLA/IDOR and `tenant_id`/RLS checks if multi-tenant); PII in the ERD has classification, encryption, and deletion/export paths; CI/CD uses OIDC/pinned actions.
5. **AI / LLM Controls *(if in scope)***: Prompt versioning, ACL-filtered RAG, prompt-injection/tool boundaries, token caps, and CI eval gates align across Phases 0–4.
6. **Requirements ↔ QA**: Every `FR-*` and `NFR-*` has a corresponding verification method (Unit/Property, API/Integration, Web/Mobile/Desktop E2E, Evals, Load, Security, or Manual UAT).
7. **Architecture ↔ CI/CD & Ops**: Migrations use expand-and-contract; staging mirrors prod; backups/alerts/runbooks cover every stateful datastore and critical worker.
8. **Open Questions Check**: Audit every `OQ-*` table across all `docs/swe/` files—every blocker must be resolved by the user or explicitly assigned an approved default.
9. **Anti-Slop Audit Gate**: Run the 6-check gate in [System & Security Anti-Slop](./addon-system-and-security-anti-slop.md) Section **E** (and [UI/UX Craft & Anti-Slop](./addon-ui-ux-craft-and-anti-slop.md) if UI is in scope).
10. **Deterministic Script Check**: If Python is available, run `python <skill_dir>/scripts/validate_docs.py docs/swe` to lint for common Mermaid mistakes and deterministically check duplicate/dangling IDs, links, and unresolved `TBD`/`OQ-*` blockers before sign-off.

Record the audit results in a `Consistency Audit Summary` table at the top of `09-implementation-roadmap.md` (or `02-roadmap-and-ops.md` for Tier 1).

---

## 2. Document Outline (`09-implementation-roadmap.md`)

### 2.1 Consistency Audit Summary
- Table: `Check Area | Documents Verified | Status (Pass / Fixed) | Notes`.

### 2.2 Milestone & Vertical-Slice Strategy
Organize delivery into **vertical slices** (end-to-end thin slices of working UI + API + DB + tests + deploy) rather than building isolated layers in the dark:
- **Milestone 0 — Walking Skeleton & Pipelines**: Repo setup, Git rules, Docker/local DX, CI pipeline, empty app deployed to Staging Testing Ground, healthcheck + observability wired.
- **Milestone 1 — Core MVP (P0 Slices)**: Auth, core data model/migrations, primary end-to-end user workflow, unit/property + API + smoke tests passing on Staging.
- **Milestone 2 — Feature Complete & Hardening**: Remaining P0/P1 features, edge states, security/accessibility hardening, E2E suite, load/security scans (+ LLM evals if applicable).
- **Milestone 3 — UAT / Beta Testing Ground**: Staging UAT sign-off, TestFlight / Google Play Closed Track / Web Beta, Pre-Release Go/No-Go checklist (`./templates-index.md`).
- **Milestone 4 — Production Launch & Post-Launch Ops**: Staged/canary/blue-green launch, production smoke tests, monitoring & runbook validation, v1.1 backlog kickoff.

### 2.3 Milestone Dependency Graph
- Mermaid `flowchart LR` showing milestone and slice dependencies and parallelizable workstreams.

### 2.4 Atomic Implementation Task Breakdown
Break milestones into small, independently verifiable tasks using canonical `T-01`, `T-02`, ... IDs:
- Table: `Task ID (T-01...) | Milestone | Title | Owner / Track | Linked Specs (FR/NFR/API/ADR) | Files / Components | Verification Command or Test | Status`
- For multi-dev squads, assign distinct tracks (`web`, `api`, `mobile`, `infra`) and serialize schema migrations/`docs/swe/` edits to prevent merge clashes. Each task should fit one focused session with an objective verification check.

### 2.5 Human Prerequisites & Secrets Handoff
Generate a plain-English checklist before **Milestone 0** and **Milestone 3** covering tasks only a human can perform:
- **Accounts & Consoles**: Exact third-party accounts to create (hosting, managed DB, auth, payments, Apple Developer / Google Play Console) and cloud iOS build setup if developing on Windows/Linux.
- **Secrets Placement**: Exact env/secret variable names to add in `.env.local` or CI/CD secrets—explicitly instruct the user **never to paste API keys or secrets into chat**.

### 2.6 Build Execution & Slice Verification Loop
Define how implementation proceeds after the user approves the roadmap:
1. **Create / Update `AGENTS.md` (with user approval)**: Write a concise (<80 lines) repo-root `AGENTS.md` (merging into any existing `AGENTS.md` rather than overwriting) summarizing stack, module boundaries, local run/test/lint commands, and links to `docs/swe/`.
2. **Repeatable Vertical-Slice Loop**: For each `T-*` task on a clean feature branch: re-read `docs/swe/STATUS.md` and linked `FR-*`/`API-*`/`SCR-*` → implement minimal slice + tests → run build, typecheck, unit/integration/smoke checks (and real browser/device visual check for UI) → mark `T-*` Done in `09-implementation-roadmap.md` *(or `02-roadmap-and-ops.md` for Tier 1)* and update `docs/swe/STATUS.md` → commit checkpoint.
3. **Anti-Thrash Circuit Breaker**: If the same build, migration, or test failure persists after **2 focused fix attempts**, stop—do not rewrite unrelated code—and report root cause plus 2 concrete options to the user.
4. **Keep Specs Synced (Delta RFCs)**: Update `docs/swe/` (or open `docs/swe/rfcs/RFC-NNN-<slug>.md` / `ADR-NNN`) immediately if implementation uncovers a necessary design change—never let code and specs silently diverge.
5. **Pre-Production Verification Gate**: Verify via local/preview checks (Tier 1) or Staging Testing Ground (Tier 2/3) using the Pre-Release Go/No-Go checklist before production.

---

## 3. Tier Tailoring & Exit Checklist

- **Tier 1 (Solo / Capstone)**: Compact consistency table, Milestone 0–2 + Launch (local/preview verification), 10–25 `T-*` atomic tasks (in `02-roadmap-and-ops.md`).
- **Tier 2**: Full consistency audit, Milestones 0–4, vertical-slice `T-*` table with `Owner / Track` & test commands, `AGENTS.md` handoff, Go/No-Go gate.
- **Tier 3**: Parallel workstream dependency graph, explicit RACI sign-off gates (SecOps, Legal, SRE/DBA) per milestone, staged rollout & game-day verification tasks.

**Phase 6 Exit Checklist:**
- [ ] All `docs/swe/` files were re-read and audited (plus `validate_docs.py` passed if Python is available) with zero blockers, unapproved `OQ-*` items, or Anti-Slop failures.
- [ ] Roadmap delivers a Working Skeleton + CI/CD + pre-prod verification (Staging for Tier 2/3; local/preview for Tier 1) in Milestone 0.
- [ ] Every atomic `T-*` task links back to spec IDs and specifies an objective verification step.
- [ ] Human Prerequisites & Secrets Handoff checklist and Slice Execution Loop are ready before Milestone 0 begins.
- [ ] Ready for user approval to generate `AGENTS.md` and begin Milestone 0 implementation.
