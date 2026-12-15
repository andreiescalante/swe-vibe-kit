# Phase 4: Engineering Setup, Git Workflow & QA / Testing Strategy

**Output files:**
- `docs/swe/05-engineering-and-git-workflow.md`
- `docs/swe/06-qa-and-testing-strategy.md`

---

## Part A: `05-engineering-and-git-workflow.md`

### 1. Repository & Codebase Structure
- Monorepo vs. Polyrepo decision (link ADR if non-trivial).
- Directory tree blueprint showing apps (`web`, `mobile`, `api`, `worker`), shared packages (`types`, `ui`, `validation`), `docs/swe/`, `infra/`, and `tests/`.
- Module boundary rules (e.g., domain logic stays framework-agnostic; UI never imports DB drivers).

### 2. Git & Version Control Strategy
- **Branching Model**:
  - *Recommended default*: **Trunk-Based Development** (short-lived feature branches off `main`, PRs merged within 1–2 days, release tags `vX.Y.Z`) or **GitFlow** when multiple long-lived release versions must be maintained.
- **Branch Naming & Commits**: `feat/<slug>`, `fix/<slug>`, `chore/<slug>`; **Conventional Commits** (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `ci:`) to enable automated changelogs & SemVer bumps.
- **Pull Request & Branch Protection Rules**:
  - Require passing CI checks (lint, typecheck, unit/integration tests, security scan).
  - PR template (What changed, Linked `FR-*`, How verified, Screenshots/migration notes).
  - `CODEOWNERS` for sensitive paths (`security`, `migrations`, `infra`).
  - Merge strategy (Squash-and-merge for clean `main` history) and linear history / signed commits if Tier 3.

### 3. Local Developer Experience (DX) & Onboarding
- Prerequisites & pinned runtime versions (`.nvmrc`, `.python-version`, `mise.toml`, or `Dockerfile`).
- One-command bootstrap (`make dev` / `pnpm dev` / `docker compose up`) and `.env.example` documenting every variable with safe dummy defaults.
- Pre-commit hooks (formatting, linting, secret scanning) without slowing down commits.

### 4. Coding Standards & Static Quality Gates
- Formatter, linter, strict type-checking rules, and complexity/dead-code checks.
- Error handling, structured logging conventions, and documentation/docstring policy.

---

## Part B: `06-qa-and-testing-strategy.md`

### 1. Testing Pyramid & Quality Gates
Include a Mermaid `flowchart` or summary table showing test layers, ownership, trigger cadence (pre-commit / every PR / staging deploy / nightly), and target execution budgets:
- **Unit (~60–70%)** → fast, isolated, runs on every save & PR.
- **Integration & API (~20–25%)** → real DB/service contracts, runs on every PR.
- **UI / E2E (~5–10%)** → critical user journeys across Web & Mobile, runs on PR/staging.
- **Smoke & Regression** → smoke (<5 min) after every deploy; full regression pre-release.

### 2. Manual QA Process
- **Exploratory Testing Charters**: Time-boxed sessions probing usability, edge cases, interrupted flows, and device/network quirks.
- **Test Plans & UAT Sign-Off**: Human verification checklist in the **Staging / UAT testing ground** before production release.
- **Bug Report & Triage Matrix**: Standardized template (Environment, Build/Commit, Steps to Reproduce, Expected vs. Actual, Logs/Screenshots) + `P0 Blocker | P1 Critical | P2 Major | P3 Minor` SLA rules.

### 3. Unit Testing
Choose stack-appropriate frameworks and define strict isolation rules (mock external network/clocks; avoid brittle over-mocking of internal collaborators):
- **JavaScript / TypeScript**: `Jest` or `Vitest`
- **Python**: `pytest`
- **Java / Kotlin**: `JUnit` (JUnit 5 + Mockito)
- **Other**: Go `testing`, Swift `Swift Testing` / `XCTest`, etc.

### 4. Integration & API Testing
- **Backend / API Contract & Workflow Suites**:
  - `Postman` (collections + Newman CLI in CI) or `REST Assured` (JVM) or `Supertest` / `httpx` + `pytest`.
- **Database & Dependency Integration**: Use ephemeral containers (**Testcontainers** / Docker Compose test DB) to test real SQL migrations, constraints, transactions, and webhook/queue handlers.

### 5. UI & End-to-End (E2E) Automation
Select the right tool per platform and define anti-flake standards (semantic/test-id locators, deterministic waits, independent test state):
- **Web UI**:
  - **Playwright** *(recommended default for modern cross-browser speed, auto-wait, trace viewer)*
  - **Cypress** *(great DX for SPA component + browser workflows)*
  - **Selenium** *(use when legacy browser grid / enterprise JVM ecosystem requires WebDriver)*
- **Mobile Apps** *(mark `N/A` if web-only)*:
  - **Cross-Platform**: **Appium** (or Maestro/Detox where specified)
  - **iOS Native**: **XCUITest**
  - **Android Native**: **Espresso**

### 6. Regression & Smoke Testing
- **Smoke Suite (<5 min)**: Critical path health check (app boots, auth works, primary read/write flow succeeds, billing/webhook endpoint healthy) executed automatically on every staging & production deployment.
- **Regression Suite**: Full automated + critical manual matrix executed before major releases, schema changes, or dependency upgrades.

### 7. Non-Functional & Specialized Testing
- **Performance, Load, Stress & Soak Testing**: `k6`, `Locust`, or `JMeter` against staging with production-like volumes to verify `NFR-*` p95/p99 latency and detect memory leaks.
- **Contract Testing**: `Pact` or OpenAPI schema validation so frontend/mobile and backend never drift silently.
- **Security Testing**: **SAST** (Semgrep/CodeQL), **DAST** (OWASP ZAP against staging), **SCA** (Dependabot/Snyk/Trivy), plus manual pentest cadence for Tier 3.
- **Accessibility & Visual Regression**: `axe-core` automated WCAG checks in Playwright/Cypress + screenshot diffing for critical components.

### 8. Test Data Management
- Deterministic seed scripts and data factories (`faker` + fixed seeds).
- Strict prohibition against copying raw production PII to local/staging; use anonymized or synthetic datasets.

---

## Tier Tailoring & Exit Checklist

- **Tier 1**: Trunk-based Git, PR checks, unit (`Jest`/`pytest`/`JUnit`) + API smoke + critical-path Playwright/mobile E2E + manual smoke checklist.
- **Tier 2**: Full testing pyramid, Postman/REST Assured or equivalent API suite, Playwright/Cypress/Selenium + Appium/XCUITest/Espresso matrix as applicable, staging smoke/regression, basic load + SAST/SCA.
- **Tier 3**: Full non-functional suite (k6/JMeter load, Pact contracts, DAST, axe-core, visual regression), strict CODEOWNERS, anonymized staging data pipeline.

**Phase 4 Exit Checklist:**
- [ ] Git branching, commit convention, and PR protection rules are unambiguous.
- [ ] Every testing layer names concrete tools, triggers, and pass/fail gates.
- [ ] Automated smoke & regression suites run against isolated test data—never production PII.
