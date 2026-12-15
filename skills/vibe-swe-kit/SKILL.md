---
name: vibe-swe-kit
description: >-
  End-to-end Software Engineering (SWE) specification and delivery workflow.
  Use when a user starts with a raw software, app, or system idea and wants
  the AI to critically review it, fill in missing SWE practices, produce a
  comprehensive documentation suite (PRD, UX/HCI, system & data architecture,
  ERDs & diagrams, domain logic & math, security & compliance, git & QA/testing
  strategy, staging/CI/CD & app publishing, operations & maintenance), and
  generate an actionable build roadmap before writing code.
---

# Vibe SWE Kit

Vibe SWE Kit turns a raw idea and user context into a complete, production-grade Software Engineering specification suite and build roadmap before code is written. It combines idea critique, gated SDLC documentation, visual diagrams, and rigorous execution planning.

## Core Principles

1. **Critique Before Coding**: Never jump straight from a vague prompt into application code. Review the idea, challenge weak assumptions, surface hidden edge cases, and fill in missing real-world SWE practices.
2. **Tailor Rigor to Project Tier**: Scale documentation depth to the project's real risk and team size instead of generating pointless boilerplate.
3. **Living Specs in `docs/swe/`**: Write structured Markdown documents with valid Mermaid diagrams under `docs/swe/` in the workspace (or the user's target project directory).
4. **No Silent `TBD`s**: Every unresolved decision must appear in an explicit **Open Questions & Assumptions** table with a recommended default.
5. **Progressive Disclosure**: Read **only** the reference guide for the active phase below rather than loading every reference file at once.

---

## Step 0: Intake, Critique & Tier Classification

Before generating documents, inspect the user's idea and context:

1. **Initial Review & Clarifying Questions**:
   - Identify gaps across target users, platforms (web, iOS, Android, API, desktop), scale, constraints (budget, timeline, solo vs. team), and compliance needs.
   - Ask **3–6 concise, high-leverage clarifying questions**. If the user explicitly asks for a one-shot blueprint without questions, proceed using clearly labeled assumptions.
2. **Classify Project Tier** (confirm with the user):
   - **Tier 1 — Solo MVP / Prototype**: Lean charter & PRD, core user flows, single-service architecture + ERD, essential auth/security, unit + smoke tests, single staging + deploy pipeline, compact roadmap.
   - **Tier 2 — Production Web / Mobile App**: Full 7-phase spec suite, UX/HCI + accessibility + edge states, API contracts + migrations + caching, full testing pyramid (unit, integration/API, Web/Mobile E2E, regression/smoke), isolated staging/UAT testing grounds, CI/CD + web/`.apk`/`.aab`/`.ipa` publishing, observability & maintenance plan.
   - **Tier 3 — Enterprise / High-Scale / Regulated**: Everything in Tier 2 plus formal SLA/SLO/SLI budgets, FinOps modeling, STRIDE threat model, GDPR/CCPA/PCI/HIPAA/SOC 2 controls, multi-region IaC, DR (`RPO`/`RTO`), contract/load/security/chaos testing, formal ADRs & on-call runbooks.
3. **Select Execution Mode**:
   - **Gated Mode (Default)**: Complete one phase, present a concise summary + open questions, and wait for user approval before advancing.
   - **Full Blueprint Mode**: Draft all `docs/swe/` documents in phase order, run the cross-document consistency audit, and present the full suite for review.

---

## Output Artifact Map (`docs/swe/`)

| Artifact Path | Purpose | Source Phase |
| :--- | :--- | :--- |
| `docs/swe/00-project-charter-and-prd.md` | Reviewed idea, goals, non-goals, PRD, NFRs, FinOps, risks | Phase 0 |
| `docs/swe/01-ux-hci-and-design.md` | HCI heuristics, user journeys, wireframes, UI system, a11y, i18n | Phase 1 |
| `docs/swe/02-system-and-data-architecture.md` | C4 diagrams, stack, networking, APIs, data pipelines, ERD, migrations | Phase 2 |
| `docs/swe/03-domain-logic-and-math.md` | Business rules, state machines, discrete math, algorithms & models | Phase 2 |
| `docs/swe/adrs/ADR-NNN-<slug>.md` | Architecture Decision Records for key trade-offs | Phase 2+ |
| `docs/swe/04-security-privacy-and-compliance.md` | STRIDE threat model, IAM, OWASP controls, secrets, privacy/legal | Phase 3 |
| `docs/swe/05-engineering-and-git-workflow.md` | Repo layout, Git branching/PR rules, local DX, linting/standards | Phase 4 |
| `docs/swe/06-qa-and-testing-strategy.md` | Manual QA, unit, API, Web/Mobile E2E, load, security & test data | Phase 4 |
| `docs/swe/07-environments-cicd-and-release.md` | Dev/staging/UAT testing grounds, CI/CD, zero-downtime, web/APK/IPA | Phase 5 |
| `docs/swe/08-operations-maintenance-and-evolution.md` | Observability, alerts, runbooks, DR, maintenance, user guides | Phase 5 |
| `docs/swe/09-implementation-roadmap.md` | Consistency audit, milestones, vertical slices, atomic build tasks | Phase 6 |

---

## Phase Routing & Execution Flow

Execute phases in order. Load **only** the reference guide for the phase you are currently executing:

| Phase | Focus | Reference Guide | Outputs Written |
| :--- | :--- | :--- | :--- |
| **Phase 0** | Idea Review, Discovery & PRD | [Phase 0: Discovery & PRD](./references/phase-0-discovery-and-prd.md) | `00-project-charter-and-prd.md` |
| **Phase 1** | UX, HCI & Design | [Phase 1: UX, HCI & Design](./references/phase-1-ux-hci-and-design.md) | `01-ux-hci-and-design.md` |
| **Phase 2** | Architecture, Data, Networks & Math | [Phase 2: Architecture, Data & Math](./references/phase-2-architecture-data-and-math.md) | `02-system-and-data-architecture.md`, `03-domain-logic-and-math.md`, `adrs/` |
| **Phase 3** | Cybersecurity, Privacy & Compliance | [Phase 3: Security & Compliance](./references/phase-3-security-and-compliance.md) | `04-security-privacy-and-compliance.md` |
| **Phase 4** | Engineering Workflow, Git & QA/Testing | [Phase 4: Engineering & QA](./references/phase-4-engineering-and-qa.md) | `05-engineering-and-git-workflow.md`, `06-qa-and-testing-strategy.md` |
| **Phase 5** | Testing Grounds, CI/CD, Publishing & Ops | [Phase 5: CI/CD, Release & Ops](./references/phase-5-cicd-release-and-ops.md) | `07-environments-cicd-and-release.md`, `08-operations-maintenance-and-evolution.md` |
| **Phase 6** | Consistency Audit, Roadmap & Build Handoff | [Phase 6: Roadmap & Build Handoff](./references/phase-6-roadmap-and-build-handoff.md) | `09-implementation-roadmap.md` |
| **Templates** | Reusable ADRs, Runbooks, Postmortems, Checklists | [Templates Index](./references/templates-index.md) | Used across Phases 2–6 |

---

## Universal Quality Rules

1. **Valid Mermaid Diagrams**: Use only `flowchart`, `sequenceDiagram`, `erDiagram`, `stateDiagram-v2`, or `classDiagram`. Quote labels containing parentheses, brackets, colons, or slashes (e.g., `A["API Gateway (HTTPS)"]`).
2. **Explicit Applicability**: If a section does not apply (e.g., `.apk`/`.ipa` mobile builds for a web-only app, or advanced math for simple CRUD), keep a one-line `N/A — <reason>` note rather than silently omitting it.
3. **Traceability**: Reference Requirement IDs (`FR-01`, `NFR-01`), ADR IDs (`ADR-001`), and Risk IDs (`RSK-01`) across documents so tests, security controls, and roadmap tasks trace back to requirements.
4. **Consistency Before Code**: Never begin application implementation until Phase 6's cross-document consistency audit passes with zero unresolved blockers.
