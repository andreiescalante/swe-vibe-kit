# SWE Vibe Kit — Reusable Operational Templates

Use these compact templates during Phases 2–6 and Delta / RFC runs to keep `docs/swe/` artifacts standardized and actionable.

---

## 1. Architecture Decision Record (`docs/swe/adrs/ADR-NNN-<slug>.md`)

```markdown
# ADR-NNN: <Short Title of Decision>

- **Status:** Proposed | Accepted | Deprecated | Superseded by ADR-XXX
- **Date:** YYYY-MM-DD
- **Linked Requirements:** FR-XX, NFR-XX

## Context
What architectural problem, constraint, or force is driving this decision?

## Decision
What concrete choice are we making?

## Alternatives Considered
| Option | Pros | Cons | Why Rejected / Accepted |
| :--- | :--- | :--- | :--- |
| Option A (Chosen) | ... | ... | ... |
| Option B | ... | ... | ... |

## Consequences & Trade-Offs
- **Positive:** ...
- **Negative / Debt Accepted:** ...
- **Follow-Up Actions:** ...
```

---

## 2. Operational Runbook (`docs/swe/runbooks/<alert-or-scenario>.md`)

```markdown
# Runbook: <Scenario / Alert Name>

- **Severity:** SEV-1 | SEV-2 | SEV-3 | SEV-4
- **Trigger / Alert:** <Metric condition or symptom>
- **Owner / Escalation:** <Role or team>

## Impact
What do users or internal systems experience when this triggers?

## Immediate Triage (First 5 Minutes)
1. Check dashboard / logs: `<link or query>`
2. Verify recent deployments or feature flag changes.
3. Confirm whether DB, cache, queue, or a third-party dependency is degraded.

## Mitigation / Recovery Steps
1. Step-by-step safe remediation (e.g., rollback deploy, flip kill-switch flag, scale workers).
2. Expected verification signal confirming recovery.

## Post-Incident Follow-Up
- Update status page if customer-facing.
- Open a blameless postmortem if SEV-1 or SEV-2.
```

---

## 3. Blameless Incident Postmortem (`docs/swe/postmortems/YYYY-MM-DD-<slug>.md`)

```markdown
# Postmortem: <Incident Title> (YYYY-MM-DD)

- **Severity:** SEV-1 | SEV-2 | **Duration:** <Start UTC – End UTC> | **Users Impacted:** <Scope>

## Summary
2–3 sentence plain-language summary of what broke, why, and how it was resolved.

## Timeline (UTC)
- `HH:MM` — Event / detection / mitigation / resolution.

## Root Cause & Contributing Factors
Focus on system, process, and tooling gaps—never blame individuals.

## What Went Well / What Went Poorly
- **Well:** ...
- **Poorly:** ...

## Action Items
| ID | Action | Type (Prevent / Detect / Mitigate) | Owner | Target Date |
| :--- | :--- | :--- | :--- | :--- |
| AI-1 | ... | ... | ... | ... |
```

---

## 4. Pre-Release Go / No-Go Checklist (`docs/swe/releases/vX.Y.Z-checklist.md`)

```markdown
# Release Checklist: vX.Y.Z (<Environment / Platform>)

- [ ] **Specs & Changelog:** `docs/swe/` updated; release notes & SemVer tag prepared.
- [ ] **CI Quality Gates:** Lint, typecheck, unit/property tests, and integration/isolation tests green.
- [ ] **Migrations:** Schema migrations tested on Staging; backward-compatible (expand-and-contract); DB backup snapshot verified.
- [ ] **Staging Verification:** Automated E2E + smoke suite green on Staging Testing Ground; manual UAT sign-off recorded.
- [ ] **Security & Privacy:** SCA/SAST scans clear of critical vulnerabilities; no secrets in bundle/repo; store privacy manifests/labels current.
- [ ] **Mobile / Desktop Specifics (if applicable):** Signed `.aab`/`.ipa`/desktop artifact tested on pre-prod track; staged rollout % configured; IAP/deletion/force-update rules verified.
- [ ] **Observability & Rollback:** Alerts active; rollback command / traffic switch / feature-flag kill switch tested and ready.
```

---

## 5. Incremental Change RFC (`docs/swe/rfcs/RFC-NNN-<slug>.md`)

*(Use in Brownfield / Delta Mode for major new features or post-launch changes without rewriting the entire `docs/swe/` suite.)*

```markdown
# RFC-NNN: <Feature or Change Title>

- **Status:** Draft | In Review | Approved | Implemented
- **Date:** YYYY-MM-DD
- **Linked Specs:** FR-XX, NFR-XX, API-XX, ADR-XXX

## Problem & Scope
- **Goal:** What user/system problem does this change solve?
- **Non-Goals:** What is explicitly out of scope?

## As-Is Baseline vs. Proposed Design
- **Current Behavior:** Summary of existing code/schema/API behavior inspected in repo.
- **Proposed Changes:** UI/DX surfaces (`SCR-*`), endpoints (`API-*`), schema migrations (expand-and-contract), and domain invariants.

## Security, Multi-Tenancy & Reliability Impact
- AuthZ / BOLA / `tenant_id` scoping changes, rate limits, AI/LLM guardrails (if applicable), and failure/rollback behavior.

## Verification & Rollout Plan
- Unit/property, integration, E2E/eval tests to add, feature flag / canary rollout, and metrics/alerts to watch.

## Affected `docs/swe/` Docs to Update
- [ ] List exact files (`00-*`, `02-*`, `04-*`, `09-*`, etc.) to keep in sync upon approval.
```

---

## 6. Workflow State Manifest (`docs/swe/STATUS.md`)

```markdown
# SWE Vibe Kit — Workflow State

- **Project Tier:** Tier 1 (Lean 3-File) | Tier 2 | Tier 3
- **Execution Mode:** Gated | Full Blueprint | Scoped / Delta
- **Active Track / Owner:** <Solo or Squad Track>
- **Last Updated:** YYYY-MM-DD

| Phase | Output Artifact | Status (Pending / In Progress / Approved) | Notes |
| :--- | :--- | :--- | :--- |
| Phase 0 | `00-project-charter-and-prd.md` | Approved | ... |

## Approved `OQ-*` Defaults & Waived Phases
- `OQ-01`: <Chosen default or resolution>
```
