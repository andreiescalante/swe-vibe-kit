# Vibe SWE Kit — Reusable Operational Templates

Use these compact templates during Phases 2–6 to keep `docs/swe/` artifacts standardized and actionable.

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

- **Severity:** SEV-1 | SEV-2 | SEV-3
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

## 3. Blameless Incident Postmortem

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

## 4. Pre-Release Go / No-Go Checklist

```markdown
# Release Checklist: vX.Y.Z (<Environment / Platform>)

- [ ] **Specs & Changelog:** `docs/swe/` updated; release notes & SemVer tag prepared.
- [ ] **CI Quality Gates:** Lint, typecheck, unit tests, and integration/API tests green.
- [ ] **Migrations:** Schema migrations tested on Staging; backward-compatible (expand-and-contract); DB backup snapshot verified.
- [ ] **Staging Verification:** Automated E2E + smoke suite green on Staging Testing Ground; manual UAT sign-off recorded.
- [ ] **Security & Privacy:** SCA/SAST scans clear of critical vulnerabilities; no secrets in bundle/repo; store privacy manifests/labels current.
- [ ] **Mobile Store Specifics (if applicable):** Signed `.aab`/`.ipa` tested via Play Internal/Closed track or TestFlight; staged rollout % configured; force-update config verified.
- [ ] **Observability & Rollback:** Alerts active; rollback command / traffic switch / feature-flag kill switch tested and ready.
```
