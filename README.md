<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/icon-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/icon-light.svg" />
    <img alt="SWE Vibe Kit icon" src="./assets/icon-light.svg" width="56" height="56" />
  </picture>
</p>

# SWE Vibe Kit

**An end-to-end Software Engineering (`SKILL.md`) workflow for AI coding agents.**  
Start with a raw software, app, or system idea—or a major feature in an existing codebase—and let your agent critically review it, fill in real-world SWE practices, generate a complete specification suite with Mermaid diagrams, and produce an actionable build roadmap before writing code.

---

## Why SWE Vibe Kit?

Jumping straight from a prompt into application code leads to missing edge cases, tangled schemas, security holes, untested deployments, and production rewrites. **SWE Vibe Kit** guides your AI agent through the full Software Development Life Cycle (SDLC)—scaling rigor to your project size:

- **Tier 1 — Solo MVP / Prototype (Lean 3-File Layout)**: Combines charter/PRD & user flows (`00-prd-and-flows.md`), single-service architecture/ERD & essential security (`01-architecture-and-security.md`), and testing/CI/roadmap (`02-roadmap-and-ops.md`) without 10-file boilerplate.
- **Tier 2 — Production App**: Full 7-phase spec suite (`00`–`09`, `adrs/`, `runbooks/`), UX/DX + WCAG 2.2 AA a11y + edge states, concrete P0 API schemas + migrations + caching + multi-tenancy, full testing pyramid (including property tests & AI/LLM evals when applicable), isolated staging/UAT testing grounds, CI/CD + Web/Mobile/Desktop/CLI publishing, and observability/maintenance plans.
- **Tier 3 — Enterprise / High-Scale / Regulated**: Everything in Tier 2 plus formal SLA/SLO/SLI error budgets, FinOps modeling, STRIDE threat model, compliance controls (GDPR/CCPA/PCI/HIPAA/SOC 2), multi-region IaC, DR (`RPO`/`RTO`), contract/load/security/chaos testing, ADRs, and on-call runbooks.
- **Built-in Anti-Slop & Grounding Discipline**: Enforces committed domain-authentic Web & Mobile UI/UX craft (modern CSS, native dialogs, mobile touch/hover hygiene, honest dashboards, worst-case Break-UI checks), whole-system architecture rigor (no unprompted microservices or ghost diagram boxes), cybersecurity anti-theater (in-memory web tokens, data-layer authZ/RLS, complete IPv4/IPv6 SSRF blocks, log redaction), and strict repo-grounded spec writing without hallucinated claims.

---

## How It Works

1. **Step 0 — Intake, Discovery, Critique & Classification**: On greenfield or brownfield repos, the agent inspects existing code/`docs/swe/`, critiques your idea, challenges weak assumptions, confirms your Project Tier (1–3), and runs in **Gated Mode** (review phase-by-phase), **Full Blueprint Mode**, or **Scoped / Delta RFC Mode**.
2. **Phases 0–6 — Living Specs in `docs/swe/`** *(Tier 2/3 layout below; Tier 1 uses the Lean 3-File Layout)*:
   - `docs/swe/STATUS.md` — Saved tier, mode, phase progress, and approved `OQ-*` defaults for clean session resume
   - `docs/swe/00-project-charter-and-prd.md` — Idea critique & baseline, goals, non-goals, PRD (`FR`/`NFR`), Build vs. Buy, FinOps (`$0` capstone/MVP through scale), Risk Register (`RSK-*`)
   - `docs/swe/01-ux-hci-and-design.md` — HCI heuristics, navigation maps, user journeys, wireframes or headless CLI/API DX (`SCR-*`), Web Vitals, WCAG 2.2 AA a11y, i18n, resilient UI states
   - `docs/swe/02-system-and-data-architecture.md` — C4 & sequence diagrams, tech stack (with Golden-Path defaults), networking, concrete P0 API schemas (`API-*`), multi-tenancy, transactional outbox, webhook replay safety, ERD, zero-downtime migrations & backfills
   - `docs/swe/03-domain-logic-and-math.md` — Business invariants, state machines, discrete math, algorithms, precision & quantitative models
   - `docs/swe/adrs/ADR-NNN-<slug>.md` — Architecture Decision Records
   - `docs/swe/04-security-privacy-and-compliance.md` — STRIDE threat model, IAM, tenant isolation, OWASP / LLM security, secrets, CI/CD OIDC & supply-chain security, privacy & compliance
   - `docs/swe/05-engineering-and-git-workflow.md` — Repo structure, Git branching/PR gates, local DX, coding standards
   - `docs/swe/06-qa-and-testing-strategy.md` — Manual QA/UAT, Unit & Property-Based (`fast-check`/`Hypothesis`), Integration/API & Isolation tests, Web/Mobile/Desktop E2E, LLM Evals, Smoke/Regression, Load, Security & Test Data
   - `docs/swe/07-environments-cicd-and-release.md` — Isolated testing grounds (Local → PR Preview → Dev → Staging/QA → UAT → Production), IaC/Docker, CI/CD, zero-downtime rollouts, Web, Android (`.apk`/`.aab`), iOS (`.ipa`), Desktop (`.dmg`/MSIX/AppImage), CLI/SDK & Browser Extension publishing
   - `docs/swe/08-operations-maintenance-and-evolution.md` & `docs/swe/runbooks/` — Observability, alerts, operational runbooks, `RPO`/`RTO` DR, maintenance, deprecation & user guides
   - `docs/swe/09-implementation-roadmap.md` & `AGENTS.md` *(optional handoff)* — Cross-document consistency audit, vertical-slice milestones, dependency graph, atomic `T-*` build tasks, Human Prerequisites & Secrets Handoff, and Slice Execution Loop pointer
   - `docs/swe/rfcs/RFC-NNN-<slug>.md` — Incremental Change RFCs for **Brownfield / Delta Mode**

---

## Installation

### Option 1: Agent Skills CLI (`skills.sh`)
```bash
npx skills add andreiescalante/swe-vibe-kit
```

### Option 2: Antigravity (Global — Available in All Projects)
Copy `skills/swe-vibe-kit/` cleanly into your global Antigravity skills folder (removing any previous copy first so updates never nest):
```bash
# macOS / Linux
mkdir -p ~/.gemini/config/skills && rm -rf ~/.gemini/config/skills/swe-vibe-kit && cp -R skills/swe-vibe-kit ~/.gemini/config/skills/swe-vibe-kit
```
```powershell
# Windows PowerShell
$target = "$env:USERPROFILE\.gemini\config\skills\swe-vibe-kit"
New-Item -ItemType Directory -Force (Split-Path $target) | Out-Null
if (Test-Path $target) { Remove-Item -Recurse -Force $target }
Copy-Item -Recurse -Force ".\skills\swe-vibe-kit" $target
```

### Option 3: Per-Project (Antigravity / Multi-Agent Standard)
Copy `skills/swe-vibe-kit/` cleanly into your project's `.agents/skills/` directory:
```bash
mkdir -p .agents/skills && rm -rf .agents/skills/swe-vibe-kit && cp -R skills/swe-vibe-kit .agents/skills/swe-vibe-kit
```

### Option 4: Claude Code / Cursor / Codex
Copy `skills/swe-vibe-kit/` into your tool's skills directory (for example `.claude/skills/swe-vibe-kit/` or `~/.claude/skills/swe-vibe-kit/`), replacing any existing `swe-vibe-kit/` folder on upgrade.

---

## Quick Usage Example

In a new or existing project, prompt your AI agent:

> "Use **SWE Vibe Kit** on this idea: I want to build a multi-tenant appointment & inventory web + mobile app for local clinics. Start in Gated Mode."

Or for an existing codebase:

> "Use **SWE Vibe Kit** in Brownfield / Delta RFC mode to spec adding AI-powered triage notes with RAG over clinic protocols."

The agent will load `SKILL.md`, inspect any existing code/`docs/swe/`, review your scope critically, confirm your Project Tier, and walk you through each phase before writing application code.

---

## What's Included

| File | Role |
| :--- | :--- |
| [`skills/swe-vibe-kit/SKILL.md`](./skills/swe-vibe-kit/SKILL.md) | Main orchestrator, intake/discovery protocol, tiering, and phase router |
| [`skills/swe-vibe-kit/references/phase-0-discovery-and-prd.md`](./skills/swe-vibe-kit/references/phase-0-discovery-and-prd.md) | Idea critique, brownfield baseline, PRD, NFRs, Build vs. Buy, FinOps, Risk Register |
| [`skills/swe-vibe-kit/references/phase-1-ux-hci-and-design.md`](./skills/swe-vibe-kit/references/phase-1-ux-hci-and-design.md) | HCI heuristics, flows, wireframes/headless DX, Web Vitals, design tokens, a11y, i18n |
| [`skills/swe-vibe-kit/references/phase-2-architecture-data-and-math.md`](./skills/swe-vibe-kit/references/phase-2-architecture-data-and-math.md) | C4 diagrams, stack, networking, P0 API schemas, multi-tenancy, outbox, ERD, migrations & math |
| [`skills/swe-vibe-kit/references/phase-3-security-and-compliance.md`](./skills/swe-vibe-kit/references/phase-3-security-and-compliance.md) | STRIDE threat model, IAM, tenant isolation, OWASP, CI/CD & supply-chain security, privacy |
| [`skills/swe-vibe-kit/references/phase-4-engineering-and-qa.md`](./skills/swe-vibe-kit/references/phase-4-engineering-and-qa.md) | Git workflow, local DX, manual QA, unit/property tests, isolation & E2E testing pyramid |
| [`skills/swe-vibe-kit/references/phase-5-cicd-release-and-ops.md`](./skills/swe-vibe-kit/references/phase-5-cicd-release-and-ops.md) | Testing grounds, CI/CD, rollbacks, Web/Mobile/Desktop/CLI/Extension publishing & SRE ops |
| [`skills/swe-vibe-kit/references/phase-6-roadmap-and-build-handoff.md`](./skills/swe-vibe-kit/references/phase-6-roadmap-and-build-handoff.md) | Consistency audit, vertical-slice roadmap, `AGENTS.md` handoff & Delta RFC workflow |
| [`skills/swe-vibe-kit/references/addon-ai-llm-systems.md`](./skills/swe-vibe-kit/references/addon-ai-llm-systems.md) | Optional add-on for LLM prompting, ACL-filtered RAG, OWASP LLM security, evals & FinOps |
| [`skills/swe-vibe-kit/references/addon-ui-ux-craft-and-anti-slop.md`](./skills/swe-vibe-kit/references/addon-ui-ux-craft-and-anti-slop.md) | Self-contained Web/Mobile UI/UX craft, modern CSS/touch hygiene, honest charts & Break-UI anti-slop |
| [`skills/swe-vibe-kit/references/addon-system-and-security-anti-slop.md`](./skills/swe-vibe-kit/references/addon-system-and-security-anti-slop.md) | Section-scoped grounding, architecture rigor, cybersecurity anti-theater & Phase 6 audit gate |
| [`skills/swe-vibe-kit/references/templates-index.md`](./skills/swe-vibe-kit/references/templates-index.md) | Reusable ADR, Runbook, Blameless Postmortem, Go/No-Go, Incremental RFC & `STATUS.md` templates |
| [`skills/swe-vibe-kit/scripts/validate_docs.py`](./skills/swe-vibe-kit/scripts/validate_docs.py) | Deterministic Python checker for generated `docs/swe/` specs (common Mermaid lints, IDs, links, `TBD`/`OQ-*`) |
| [`evals/scenarios.md`](./evals/scenarios.md) | Benchmark evaluation prompts and rubrics across Tier 1–3, Brownfield, Capstone & Enterprise |

---

## Contributing & Review Policy

Community contributions, domain add-ons, and improvements are welcome! All additions and edits are submitted via **Pull Request** and reviewed by the maintainer before merging into `main`. See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

## License

[MIT](./LICENSE)
