# Phase 0: Idea Review, Discovery & PRD

**Output file:** `docs/swe/00-project-charter-and-prd.md` *(Tier 1 Lean Layout: `docs/swe/00-prd-and-flows.md`)*

> **Grounding Rule**: Apply [System & Security Anti-Slop](./addon-system-and-security-anti-slop.md) Section **A**—tag unverified cloud pricing, market figures, and NFR benchmarks as `[ASSUMPTION — verify before Milestone 0]`.

## 1. Idea Critique & Expansion Protocol

Before writing requirements, act as a principal product manager and systems architect reviewing the user's raw idea—never blindly validate it:

1. **Restate & Sharpen**: Summarize the core problem, target audience, and proposed solution in 3–5 crisp sentences.
2. **Brownfield As-Is Baseline (if existing codebase)**: Summarize existing stack, schemas, CI/CD, and constraints observed in the repo, separating *as-is* from *proposed*.
3. **Challenge Weak Assumptions (Red-Flag Lenses)**: Surface at least 3 concrete weaknesses across:
   - *Feature vs. Product check* *(for student/research capstones: swap for Research/Novelty Scope & Fixed-Semester Cut)*: Is this a standalone product or a thin wrapper/feature an incumbent already ships?
   - *Cold-start / distribution reality*: Where does initial data, liquidity, or user adoption come from on day one?
   - *10x scale or hostile-user failure mode*: What breaks first under abuse, bad inputs, or latency spikes?
4. **Surface Unmentioned Complexity**: Flag operational realities omitted by the user (onboarding, multi-tenancy/isolation, permissions/roles, notifications, audit logs, billing/refunds, data import/export, admin tooling).
5. **Propose Concrete Enhancements & Scope Cuts**: Offer 2–4 high-value refinements or ruthless v1 scope cuts so the first release is realistic and cohesive.

---

## 2. Document Outline (`00-project-charter-and-prd.md`)

### 2.1 Idea Critique, Refinements & As-Is Baseline
- Record the finalized output of Section 1 (core restatement, challenged assumptions, surfaced complexities, accepted refinements, and brownfield baseline if applicable).

### 2.2 Context & Problem Statement
- Background, motivation, and why existing alternatives fall short.
- High-level product vision and value proposition.

### 2.3 Goals, Success Metrics & Explicit Non-Goals
- **Business & Product Goals**: Measurable outcomes (KPIs, activation, retention, latency, revenue, or cost targets).
- **Explicit Non-Goals (Out of Scope for v1)**: Bulleted list of features deliberately excluded from the initial release to prevent scope creep.

### 2.4 User Personas, Tenancy & Jobs-to-be-Done (JTBD)
- Table of primary/secondary personas, roles/permissions, technical literacy, device context, and core jobs-to-be-done.
- **Multi-Tenancy Model** *(if B2B/multi-org, else `N/A`)*: Single-tenant vs. shared multi-tenant workspaces, org roles, and isolation expectations.

### 2.5 Functional Requirements & User Stories
Assign stable IDs (`FR-01`, `FR-02`, ...) grouped by epic/capability. Each requirement must include:
- Priority (`P0 Must`, `P1 Should`, `P2 Could`)
- User story (`As a <role>, I want <action>, so that <outcome>`)
- Testable acceptance criteria using **Given / When / Then** or **EARS** syntax (`WHEN <trigger>, THE SYSTEM SHALL <behavior>`).

### 2.6 Non-Functional Requirements (NFRs)
Assign IDs (`NFR-01`, `NFR-02`, ...) with measurable numbers:
- **Performance**: p50 / p95 / p99 API latency, page load / TTI targets (and **TTFT** / streaming latency if AI/LLM is in scope; see [AI/LLM Add-On](./addon-ai-llm-systems.md)).
- **Throughput & Concurrency**: Requests per second (RPS), peak concurrent users.
- **Availability & Reliability**: Target **SLA / SLO / SLI** (e.g., 99.9% uptime = ~43.8 min/month downtime budget).
- **Scalability & Data Growth**: Expected 6-month and 2-year user/record/storage volume.
- **Compatibility**: Supported browsers, OS versions, minimum mobile/desktop OS targets.

### 2.7 Build vs. Buy Analysis & FinOps Cost Estimation
- Table comparing custom build vs. managed/OSS solutions for non-core capabilities (Auth, Payments, Email/SMS, Search, Storage, Analytics, AI APIs).
- Monthly cost estimate table across **Dev/Staging** *(or **$0 Free-Tier / Demo** for student capstones/MVPs)*, **Launch (e.g., 1k users)**, and **Scale (e.g., 50k users)** covering compute, database, storage/bandwidth, third-party/LLM token budgets (if AI/LLM is in scope), and app store fees.

### 2.8 Feasibility, Constraints & Risk Register
- Technical, budget, timeline, legal, and third-party constraints (if mobile is in scope, flag store enrollment lead times, macOS/cloud CI needed to build iOS `.ipa` from Windows/Linux, and Google Play new-account closed-testing lead times early).
- Risk Register table with canonical IDs: `RSK-ID (RSK-01...) | Risk | Category | Likelihood | Impact | Mitigation / Contingency`.

### 2.9 Open Questions & Assumptions
- Table with canonical IDs (or `None` if all resolved): `OQ-ID (OQ-01...) | Question / Assumption | Impacted Area | Recommended Default | Owner | Status`.

---

## 3. Tier Tailoring

- **Tier 1 (Solo MVP / Capstone)**: Keep personas, NFRs, and `$0` Free-Tier FinOps concise (1–2 tables total); focus sharply on Idea Critique, P0 `FR`s, explicit Non-Goals, seeded demo personas/data (for capstones), and top 5 `RSK-*` items (write into `00-prd-and-flows.md`).
- **Tier 2 (Production App)**: Include full `FR`/`NFR` IDs, Build vs. Buy table, FinOps tiers, tenancy expectations, and complete Risk Register.
- **Tier 3 (Enterprise / Regulated)**: Add formal SLA/SLO error budgets, RACI stakeholder sign-offs (Product, SecOps, Legal, SRE/DBA), and multi-quarter release horizons.

## 4. Phase 0 Exit Checklist

- [ ] Idea was critically reviewed (not blindly echoed) and permanently captured in Section 2.1.
- [ ] Every `FR` has testable acceptance criteria and priority.
- [ ] Explicit Non-Goals are documented.
- [ ] `NFR`s contain concrete numeric targets rather than vague adjectives ("fast", "scalable").
- [ ] Risks use `RSK-*` IDs and no silent `TBD`s remain outside the `OQ-*` Open Questions table.
