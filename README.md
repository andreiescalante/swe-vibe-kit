# Vibe SWE Kit

**An end-to-end Software Engineering (`SKILL.md`) workflow for AI coding agents.**  
Start with a raw software, app, or system idea and let your agent critically review it, fill in real-world SWE practices, generate a complete specification suite with Mermaid diagrams, and produce an actionable build roadmap before writing code.

---

## Why Vibe SWE Kit?

Jumping straight from a prompt into application code leads to missing edge cases, tangled schemas, security holes, untested deployments, and production rewrites. **Vibe SWE Kit** guides your AI agent through the full Software Development Life Cycle (SDLC)—scaling rigor to your project size:

- **Tier 1 — Solo MVP / Prototype**: Lean charter & PRD, core flows, single-service architecture + ERD, essential security, unit + smoke tests, and a compact roadmap.
- **Tier 2 — Production Web / Mobile App**: Full 7-phase spec suite, UX/HCI + accessibility + edge states, API contracts + migrations + caching, full testing pyramid, isolated staging/UAT testing grounds, CI/CD + Web/`.apk`/`.aab`/`.ipa` publishing, and observability/maintenance plans.
- **Tier 3 — Enterprise / High-Scale / Regulated**: Formal SLA/SLO/SLI error budgets, FinOps modeling, STRIDE threat model, compliance controls (GDPR/CCPA/PCI/HIPAA/SOC 2), multi-region IaC, DR (`RPO`/`RTO`), contract/load/security/chaos testing, ADRs, and on-call runbooks.

---

## How It Works

1. **Step 0 — Intake, Critique & Classification**: The agent critiques your idea, challenges weak assumptions, surfaces hidden operational complexity, confirms your Project Tier (1–3), and runs in either **Gated Mode** (review phase-by-phase) or **Full Blueprint Mode** (generate all docs then review).
2. **Phases 0–6 — Living Specs in `docs/swe/`**:
   - `docs/swe/00-project-charter-and-prd.md` — Idea critique, goals, non-goals, PRD (`FR`/`NFR`), Build vs. Buy, FinOps, Risk Register
   - `docs/swe/01-ux-hci-and-design.md` — HCI heuristics, navigation maps, user journeys, wireframes, design system, WCAG 2.2 AA a11y, i18n, resilient UI states
   - `docs/swe/02-system-and-data-architecture.md` — C4 & sequence diagrams, tech stack, networking, API contracts, data pipelines, ERD, zero-downtime migrations
   - `docs/swe/03-domain-logic-and-math.md` — Business invariants, state machines, discrete math, algorithms, precision & quantitative models
   - `docs/swe/adrs/ADR-NNN-<slug>.md` — Architecture Decision Records
   - `docs/swe/04-security-privacy-and-compliance.md` — STRIDE threat model, IAM, OWASP controls, secrets management, supply-chain & compliance
   - `docs/swe/05-engineering-and-git-workflow.md` — Repo structure, Git branching/PR gates, local DX, coding standards
   - `docs/swe/06-qa-and-testing-strategy.md` — Manual QA/UAT, Unit (`Jest`/`Vitest`, `pytest`, `JUnit`), Integration/API (`Postman`, `REST Assured`), Web E2E (`Playwright`, `Cypress`, `Selenium`), Mobile E2E (`Appium`, `XCUITest`, `Espresso`), Smoke/Regression, Load, Security & Test Data
   - `docs/swe/07-environments-cicd-and-release.md` — Isolated testing grounds (Local → PR Preview → Dev → Staging/QA → UAT → Production), IaC/Docker, CI/CD, zero-downtime rollouts, Web & Mobile (`.apk`/`.aab`/`.ipa`) publishing
   - `docs/swe/08-operations-maintenance-and-evolution.md` — Observability, alerts, runbooks, `RPO`/`RTO` DR, maintenance, deprecation & user guides
   - `docs/swe/09-implementation-roadmap.md` — Cross-document consistency audit, vertical-slice milestones, dependency graph, and atomic verifiable build tasks

---

## Installation

### Option 1: Agent Skills CLI (`skills.sh`)
```bash
npx skills add andreiescalante/vibe-swe-kit
```

### Option 2: Antigravity (Global — Available in All Projects)
Copy `skills/vibe-swe-kit/` into your global Antigravity skills folder:
```bash
# macOS / Linux
mkdir -p ~/.gemini/config/skills
cp -r skills/vibe-swe-kit ~/.gemini/config/skills/vibe-swe-kit
```
```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force ".\skills\vibe-swe-kit" "$env:USERPROFILE\.gemini\config\skills\vibe-swe-kit"
```

### Option 3: Per-Project (Antigravity / Multi-Agent Standard)
Copy `skills/vibe-swe-kit/` into your project's `.agents/skills/` directory:
```bash
mkdir -p .agents/skills
cp -r skills/vibe-swe-kit .agents/skills/vibe-swe-kit
```

### Option 4: Claude Code / Cursor / Codex
Copy `skills/vibe-swe-kit/` into your tool's skills directory (for example `.claude/skills/vibe-swe-kit/` or `~/.claude/skills/vibe-swe-kit/`).

---

## Quick Usage Example

In a new or existing project, prompt your AI agent:

> "Use **Vibe SWE Kit** on this idea: I want to build a multi-tenant appointment & inventory web + mobile app for local clinics. Start in Gated Mode."

The agent will load `SKILL.md`, review your idea critically, confirm your Project Tier, and walk you through each phase into `docs/swe/` before writing application code.

---

## What's Included

| File | Role |
| :--- | :--- |
| [`skills/vibe-swe-kit/SKILL.md`](./skills/vibe-swe-kit/SKILL.md) | Main orchestrator, intake protocol, tiering, and phase router |
| [`skills/vibe-swe-kit/references/phase-0-discovery-and-prd.md`](./skills/vibe-swe-kit/references/phase-0-discovery-and-prd.md) | Idea critique, PRD, NFRs, Build vs. Buy, FinOps, Risk Register |
| [`skills/vibe-swe-kit/references/phase-1-ux-hci-and-design.md`](./skills/vibe-swe-kit/references/phase-1-ux-hci-and-design.md) | HCI heuristics, flows, wireframes, design tokens, a11y, i18n |
| [`skills/vibe-swe-kit/references/phase-2-architecture-data-and-math.md`](./skills/vibe-swe-kit/references/phase-2-architecture-data-and-math.md) | C4 diagrams, stack, networking, APIs, ERD, migrations, discrete/applied math |
| [`skills/vibe-swe-kit/references/phase-3-security-and-compliance.md`](./skills/vibe-swe-kit/references/phase-3-security-and-compliance.md) | STRIDE threat model, IAM, OWASP, secrets, privacy & compliance |
| [`skills/vibe-swe-kit/references/phase-4-engineering-and-qa.md`](./skills/vibe-swe-kit/references/phase-4-engineering-and-qa.md) | Git workflow, local DX, manual QA & full automated testing pyramid |
| [`skills/vibe-swe-kit/references/phase-5-cicd-release-and-ops.md`](./skills/vibe-swe-kit/references/phase-5-cicd-release-and-ops.md) | Testing grounds, CI/CD, downtime/rollbacks, Web/APK/IPA publishing & SRE ops |
| [`skills/vibe-swe-kit/references/phase-6-roadmap-and-build-handoff.md`](./skills/vibe-swe-kit/references/phase-6-roadmap-and-build-handoff.md) | Consistency audit, vertical-slice roadmap & build handoff rules |
| [`skills/vibe-swe-kit/references/templates-index.md`](./skills/vibe-swe-kit/references/templates-index.md) | Reusable ADR, Runbook, Blameless Postmortem & Go/No-Go templates |

---

## Contributing & Review Policy

Community contributions, domain add-ons, and improvements are welcome! All additions and edits are submitted via **Pull Request** and reviewed by the maintainer before merging into `main`. See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

## License

[MIT](./LICENSE)
