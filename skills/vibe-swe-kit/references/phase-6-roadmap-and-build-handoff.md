# Phase 6: Consistency Audit, Roadmap & Build Handoff

**Output file:** `docs/swe/09-implementation-roadmap.md`

---

## 1. Cross-Document Consistency Audit (Mandatory Gate)

Before generating the implementation roadmap or writing application code, audit all `docs/swe/` files together and fix any drift:

1. **PRD ↔ UX**: Every `P0` `FR-*` has a defined screen, user flow, and edge-case UI state.
2. **PRD / UX ↔ Architecture & ERD**: Every screen action and requirement maps to an API contract, database entity/column, and index.
3. **Architecture ↔ Domain Logic & Math**: Stateful entities have matching `stateDiagram-v2` transitions, invariants, and concurrency controls.
4. **Architecture ↔ Security**: Every endpoint enforces AuthN/AuthZ (including BOLA/IDOR checks); PII in the ERD has classification, encryption, and deletion/export paths.
5. **Requirements ↔ QA**: Every `FR-*` and `NFR-*` has a corresponding verification method (Unit, API/Integration, Web/Mobile E2E, Load, Security, or Manual UAT).
6. **Architecture ↔ CI/CD & Ops**: Migrations use expand-and-contract; staging mirrors prod; backups/alerts cover every stateful datastore and critical worker.
7. **Open Questions Check**: Any blocker in `Open Questions & Assumptions` is either resolved by the user or explicitly assigned an approved default.

Record the audit results in a `Consistency Audit Summary` table at the top of `09-implementation-roadmap.md`.

---

## 2. Document Outline (`09-implementation-roadmap.md`)

### 2.1 Consistency Audit Summary
- Table: `Check Area | Documents Verified | Status (Pass / Fixed) | Notes`.

### 2.2 Milestone & Vertical-Slice Strategy
Organize delivery into **vertical slices** (end-to-end thin slices of working UI + API + DB + tests + deploy) rather than building isolated layers in the dark:
- **Milestone 0 — Walking Skeleton & Pipelines**: Repo setup, Git rules, Docker/local DX, CI pipeline, empty app deployed to Staging Testing Ground, healthcheck + observability wired.
- **Milestone 1 — Core MVP (P0 Slices)**: Auth, core data model/migrations, primary end-to-end user workflow, unit + API + smoke tests passing on Staging.
- **Milestone 2 — Feature Complete & Hardening**: Remaining P0/P1 features, edge states, security/accessibility hardening, E2E suite (`Playwright`/`Cypress`/`Appium`/`XCUITest`/`Espresso`), load/security scans.
- **Milestone 3 — UAT / Beta Testing Ground**: Staging UAT sign-off, TestFlight / Google Play Closed Track / Web Beta, Pre-Release Go/No-Go checklist (`./templates-index.md`).
- **Milestone 4 — Production Launch & Post-Launch Ops**: Staged/canary/blue-green launch, production smoke tests, monitoring & runbook validation, v1.1 backlog kickoff.

### 2.3 Milestone Dependency Graph
- Mermaid `flowchart LR` showing milestone and slice dependencies and parallelizable workstreams.

### 2.4 Atomic Implementation Task Breakdown
Break milestones into small, independently verifiable tasks:
- Table: `Task ID | Milestone | Title | Linked Specs (FR/NFR/ADR) | Files / Components | Verification Command or Test | Status`
- Each task should be completable in one focused work session and have an explicit objective verification check (test command, migration run, curl/API check, or E2E spec).

### 2.5 Build Execution Protocol (AI Handoff Rules)
Define how implementation proceeds after the user approves the roadmap:
1. Work one vertical slice / task at a time on a clean feature branch.
2. Follow **Test-Driven / Spec-Driven Execution**: write or update tests alongside the implementation, referencing the exact `FR-*` / `ADR-*`.
3. Update `docs/swe/` (or add a new `ADR-NNN`) immediately if real-world implementation uncovers a necessary design change—never let code and specs silently diverge.
4. Verify in **Staging** before any production promotion using the Pre-Release Go/No-Go checklist.

---

## 3. Tier Tailoring & Exit Checklist

- **Tier 1**: Compact consistency table, Milestone 0–2 + Launch, 10–25 atomic tasks.
- **Tier 2**: Full consistency audit, Milestones 0–4, vertical-slice task table with test commands, Go/No-Go gate.
- **Tier 3**: Parallel workstream dependency graph, explicit security/compliance sign-off gates per milestone, staged rollout & game-day verification tasks.

**Phase 6 Exit Checklist:**
- [ ] Cross-document consistency audit completed with zero unresolved blockers.
- [ ] Roadmap delivers a Working Skeleton + CI/CD + Staging Testing Ground in Milestone 0.
- [ ] Every atomic task links back to spec IDs and specifies an objective verification step.
- [ ] Ready for user approval to begin Milestone 0 implementation.
