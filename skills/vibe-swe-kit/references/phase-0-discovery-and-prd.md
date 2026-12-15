# Phase 0: Idea Review, Discovery & PRD

**Output file:** `docs/swe/00-project-charter-and-prd.md`

## 1. Idea Critique & Expansion Protocol

Before writing requirements, act as a principal product manager and systems architect reviewing the user's raw idea:

1. **Restate & Sharpen**: Summarize the core problem, target audience, and proposed solution in 3–5 crisp sentences.
2. **Challenge Weak Assumptions**: Identify at least 3 hidden assumptions (e.g., user behavior, data availability, monetization, latency, offline use, third-party dependencies, moderation/abuse).
3. **Surface Unmentioned Complexity**: Flag operational realities the user did not state (onboarding, permissions/roles, notifications, audit logs, billing/refunds, data import/export, admin tooling).
4. **Propose Concrete Enhancements**: Offer 2–4 high-value refinements or MVP scope cuts so the first release is realistic and cohesive.

---

## 2. Document Outline (`00-project-charter-and-prd.md`)

### 2.1 Context & Problem Statement
- Background, motivation, and why existing alternatives fall short.
- High-level product vision and value proposition.

### 2.2 Goals, Success Metrics & Explicit Non-Goals
- **Business & Product Goals**: Measurable outcomes (KPIs, activation, retention, latency, revenue, or cost targets).
- **Explicit Non-Goals (Out of Scope for v1)**: A bulleted list of features deliberately excluded from the initial release to prevent scope creep.

### 2.3 User Personas & Jobs-to-be-Done (JTBD)
- Table of primary/secondary personas, roles/permissions, technical literacy, device context, and core jobs-to-be-done.

### 2.4 Functional Requirements & User Stories
Assign stable IDs (`FR-01`, `FR-02`, ...) grouped by epic/capability. Each requirement must include:
- Priority (`P0 Must`, `P1 Should`, `P2 Could`)
- User story (`As a <role>, I want <action>, so that <outcome>`)
- Testable acceptance criteria using **Given / When / Then** or **EARS** syntax (`WHEN <trigger>, THE SYSTEM SHALL <behavior>`).

### 2.5 Non-Functional Requirements (NFRs)
Assign IDs (`NFR-01`, `NFR-02`, ...) with measurable numbers:
- **Performance**: p50 / p95 / p99 API latency, page load / TTI targets.
- **Throughput & Concurrency**: Requests per second (RPS), peak concurrent users.
- **Availability & Reliability**: Target **SLA / SLO / SLI** (e.g., 99.9% uptime = ~43.8 min/month downtime budget).
- **Scalability & Data Growth**: Expected 6-month and 2-year user/record/storage volume.
- **Compatibility**: Supported browsers, OS versions, minimum mobile OS targets.

### 2.6 Build vs. Buy Analysis & FinOps Cost Estimation
- Table comparing custom build vs. managed/OSS solutions for non-core capabilities (Auth, Payments, Email/SMS, Search, Storage, Analytics, AI APIs).
- Monthly cost estimate table across **Dev/Staging**, **Launch (e.g., 1k users)**, and **Scale (e.g., 50k users)** covering compute, database, storage/bandwidth, third-party APIs, and app store fees.

### 2.7 Feasibility, Constraints & Risk Register
- Technical, budget, timeline, legal, and third-party constraints.
- Risk Register table: `ID | Risk | Category | Likelihood | Impact | Mitigation / Contingency`.

### 2.8 Open Questions & Assumptions
- Table: `ID | Question / Assumption | Impacted Area | Recommended Default | Owner | Status`.

---

## 3. Tier Tailoring

- **Tier 1 (Solo MVP)**: Keep personas, NFRs, and FinOps concise (1–2 tables total); focus sharply on P0 `FR`s, explicit Non-Goals, and top 5 risks.
- **Tier 2 (Production App)**: Include full `FR`/`NFR` IDs, Build vs. Buy table, FinOps tiers, and complete Risk Register.
- **Tier 3 (Enterprise / Regulated)**: Add formal SLA/SLO error budgets, regulatory/audit stakeholder sign-offs, and multi-quarter release horizons.

## 4. Phase 0 Exit Checklist

- [ ] Idea was critically reviewed (not blindly echoed) and hidden complexities surfaced.
- [ ] Every `FR` has testable acceptance criteria and priority.
- [ ] Explicit Non-Goals are documented.
- [ ] `NFR`s contain concrete numeric targets rather than vague adjectives ("fast", "scalable").
- [ ] No silent `TBD`s remain outside the Open Questions table.
