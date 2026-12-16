# Phase 5: Testing Grounds, CI/CD, Publishing & Production Operations

**Output files:**
- `docs/swe/07-environments-cicd-and-release.md` *(Tier 1 Lean Layout: `docs/swe/02-roadmap-and-ops.md`)*
- `docs/swe/08-operations-maintenance-and-evolution.md` *(Tier 1: concise ops section inside `02-roadmap-and-ops.md`)*
- `docs/swe/runbooks/<alert-or-scenario>.md` *(Tier 2/3, using runbook template in `./templates-index.md`)*

> **Grounding Rule**: Apply [System & Security Anti-Slop](./addon-system-and-security-anti-slop.md) Section **A**—verify store policies, quotas, and OS signing limits or tag `[ASSUMPTION]`.

---

## Part A: `07-environments-cicd-and-release.md`

### 1. Separate Testing Grounds & Environment Strategy
Users must **never** see untested updates directly in production. Define isolated environments with parity:

| Environment | Purpose | Data Source | Who Accesses | Deploy Trigger |
| :--- | :--- | :--- | :--- | :--- |
| **Local** | Rapid development & unit tests | Local seeds / Docker | Developers | Manual |
| **PR Preview / Ephemeral** | Isolated feature review per PR | Seeded ephemeral DB | Devs & Reviewers | On PR open/push |
| **Dev / Integration** | Continuous integration of `main` | Synthetic / seeded | Internal team | Every merge to `main` |
| **Staging / QA Testing Ground** | Mirrors prod; runs full E2E, load, DAST & manual QA | Anonymized/synthetic prod-scale data | QA, PM, Devs | Release candidate / `main` |
| **UAT / Beta (Pre-Prod)** | Stakeholder & beta-tester sign-off (TestFlight / Play Closed Track) | Controlled beta data | Beta users / Stakeholders | Release tag |
| **Production** | Live end-users | Live customer data | Public / Customers | Gated promotion |

Include explicit rules for **environment parity** (same runtime, DB engine, container image promoted unchanged across environments, differing only in env config/secrets).

### 2. Infrastructure as Code (IaC) & Containerization
- Dockerfiles (multi-stage builds, non-root user, minimal base image) and orchestration (Cloud Run / ECS / Kubernetes / PaaS).
- IaC tooling (Terraform / OpenTofu / Pulumi) for reproducible VPC, DB, DNS, and IAM provisioning.

### 3. CI/CD Pipeline Architecture
Provide a Mermaid `flowchart LR` for the full pipeline:
1. **Commit / PR**: Lint → Typecheck → Unit/Property Tests → SAST & Secret Scan → Build & Container/Bundle Check.
2. **Merge to `main` / Release Candidate**: Integration, API & Isolation Tests → Build Immutable Artifact → SCA/Image Scan → Deploy to **Staging Testing Ground** → Automated Smoke + E2E + Accessibility (+ LLM Evals if applicable).
3. **Promotion Gate**: Manual approval (or automated canary metrics) → Pre-deploy DB migration check → Deploy to **Production** → Production Smoke Test → Notify & Monitor.

### 4. Deployment, Downtime Management & Rollbacks
- **Zero-Downtime Strategies**: Blue-Green deployments, Canary rollouts (e.g., 5% → 25% → 100% traffic shift), Rolling updates, and **Feature Flags** (decouple code deployment from feature activation).
- **Planned Maintenance Windows** (when breaking infra work is unavoidable): Advance user notice banner/email, read-only/maintenance mode page (`503` with `Retry-After`), backup snapshot beforehand, status page update.
- **Rollback Plan**: Instant traffic switch or immutable artifact redeploy; ensure DB migrations follow expand-and-contract so rolling back app code does not crash against a newer schema.

### 5. Building & Publishing Applications
*(Include every platform in scope; mark unused platforms `N/A — not in v1 scope`.)*

- **Web Applications**:
  - Production build & asset optimization (code splitting, compression, immutable cache headers for hashed assets, `no-cache` for HTML).
  - Hosting & Edge/CDN (Vercel / Cloudflare / AWS CloudFront / GCP), custom domain, TLS auto-renewal, SEO (`robots.txt`, `sitemap.xml`, OpenGraph).
- **Android Mobile Apps (`.apk` / `.aab`)**:
  - Build **`.apk`** for direct QA sideloading/testing and signed **`.aab`** (Android App Bundle) for Google Play.
  - Upload key + Google Play App Signing (store keystore securely in CI secrets, never in repo).
  - Google Play Console release tracks: **Internal Testing → Closed Beta → Open Beta → Production** (staged rollout percentage + crash-rate halt; note new personal Play Console accounts require a closed-beta period—e.g., 12+ opted-in testers for 14 continuous days—before Production access).
  - Play Console Data Safety form, target API level compliance, ProGuard/R8 shrinking + mapping file upload.
- **iOS Mobile Apps (`.ipa`)**:
  - Build signed **`.ipa`** via Xcode Cloud / Fastlane / EAS; manage distribution certificates & provisioning profiles (`match` or cloud-managed). *(Windows/Linux builders cannot compile `.ipa` locally and must use cloud CI such as Expo EAS Build, Xcode Cloud, or Codemagic.)*
  - Distribution flow: **TestFlight Internal → TestFlight External Beta → App Store Review → Phased Release**.
  - App Store Connect checklist: Privacy Manifest (`PrivacyInfo.xcprivacy`), App Privacy nutrition labels, screenshots, review demo credentials, export compliance.
- **Mobile Store Policy & Monetization Traps** *(if Android/iOS in scope)*:
  - Digital goods/subscriptions must comply with Apple StoreKit / Google Play Billing IAP rules (or approved external-purchase entitlements).
  - Apps offering account creation **must** provide **both** in-app self-service account deletion (mandatory for App Store & Play) **and a public web URL** where users can request account and data deletion (submitted in Google Play's Data safety form).
- **Versioning & Mobile Update Governance**:
  - **Semantic Versioning (`MAJOR.MINOR.PATCH`)** + monotonically increasing build numbers (`versionCode` / `CFBundleVersion`).
  - OTA updates (for React Native/Expo/Capacitor where store rules allow—JS/assets only, never native binary changes).
  - **Minimum Supported Version / Force-Update Gate**: Remote config check prompting or forcing upgrade when an old build has a critical security fix or breaking API change.
  - **Web Bundle & Mobile Binary Size Budgets**: Enforce explicit CI size budgets for web JS bundles and Android `.aab`/`.apk` & iOS `.ipa` binaries (audit duplicate native SDKs, unused assets/locales, and transitive package weight before release).
- **Desktop Applications** *(if desktop in scope, else `N/A`)*:
  - **macOS**: Signed `.app`/`.dmg`/`.pkg` with Apple Developer ID + **notarization** (`notarytool`) + hardened runtime.
  - **Windows**: **Azure Artifact Signing** (formerly Trusted Signing) or Authenticode with consistent publisher identity + timestamping (note EV certificates no longer bypass SmartScreen instantly—reputation builds over downloads, or distribute via Microsoft Store MSIX).
  - **Linux**: `AppImage` / `Flatpak` / `.deb` / `.rpm` checksums; signed auto-update channels (Electron/Tauri/Sparkle).
- **CLI, SDK & Package Registries** *(if library/CLI/API SDK in scope, else `N/A`)*:
  - Automated tag-triggered publishing to npm / PyPI / crates.io / container registries with **OIDC Trusted Publishing**, build provenance/attestations, and strict SemVer compatibility checks.
- **Browser Extensions** *(if extension in scope, else `N/A`)*:
  - Manifest V3 minimal host permissions + justification notes, CSP compliance (no remote code execution), Chrome Web Store / Firefox AMO review & staged rollout.

---

## Part B: `08-operations-maintenance-and-evolution.md`

### 1. Observability (Logs, Metrics, Traces)
- **Structured Logging**: JSON logs with `timestamp`, `level`, `requestId`, `userId` (never log PII/secrets/tokens).
- **Metrics & Dashboards**: RED metrics (Rate, Errors, Duration) + USE metrics (Utilization, Saturation, Errors) + business KPIs (and LLM token/TTFT metrics if applicable).
- **Distributed Tracing & Error Tracking**: OpenTelemetry trace propagation across client → API → worker/DB; Sentry/Crashlytics for frontend & mobile/desktop crash symbolication.

### 2. Alerting, Runbooks & Incident Management
- Actionable alerts tied to SLO burn rate or critical failures (avoid alert fatigue).
- Link every critical alert to an **Operational Runbook** under `docs/swe/runbooks/<alert-or-scenario>.md` (use template in `./templates-index.md`).
- **Incident Severity Levels (`SEV-1` to `SEV-4`)**, escalation paths, public **Status Page** communication cadence during downtime, and **Blameless Postmortems** (`docs/swe/postmortems/`) within 48 hours of `SEV-1`/`SEV-2`.

### 3. Backup, Restore Drills & Disaster Recovery (DR)
- Define concrete targets: **RPO** (max acceptable data loss, e.g., <= 5 min / 1 hr) and **RTO** (max acceptable recovery time, e.g., <= 30 min / 4 hr).
- Automated backup schedule, cross-region replication (Tier 2/3), and **scheduled restore drills** (an untested backup is not a backup).

### 4. Ongoing Maintenance Cadence
- Weekly/biweekly dependency & security patch reviews (automated PRs via Dependabot/Renovate).
- Scheduled OS/SDK/browser/mobile-store target-API updates.
- Tech debt budget (e.g., 15–20% capacity per sprint/cycle) and periodic cost/FinOps audits.

### 5. Future Updates, Telemetry & Lifecycle Management
- **Product Analytics & Feedback Loop**: Funnel/feature usage tracking (privacy-compliant), beta tester feedback channels, and data-driven backlog prioritization.
- **Feature Flags & Experiments**: Safe progressive rollout of future updates and kill switches.
- **Deprecation & Sunsetting Policy**: Notice windows, API `Sunset` headers, migration guides for breaking changes.

### 6. Documentation, User Guides & Support
- **API Docs**: Auto-generated OpenAPI/Swagger or GraphQL playground published from source.
- **End-User Guides & FAQs**: Onboarding walkthroughs, troubleshooting docs, release notes/changelog.
- **Admin / Operator Playbooks**: Moderation, refunds, tenant support, manual overrides with audit logging.

---

## Open Questions & Assumptions
- Log unresolved release/ops decisions using `OQ-*` IDs (`OQ-ID | Question / Assumption | Impacted Area | Recommended Default | Owner | Status`), or `None`.

## Tier Tailoring & Exit Checklist

- **Tier 1 (Solo / Capstone)**: Local Docker/seeds + free-tier preview URL + Prod, automated CI deploy, basic health checks & error tracking (Sentry), automated DB backups, simple release checklist (in `02-roadmap-and-ops.md`).
- **Tier 2**: Full testing grounds (PR preview, Dev, Staging, UAT/TestFlight/Play tracks), zero-downtime rollouts, platform release specs, observability + `runbooks/` + restore drills.
- **Tier 3**: Multi-region DR (`RPO`/`RTO`), canary automation, SLO burn-rate paging, formal incident command, change-freeze/CAB windows, private registries/egress proxies, and quarterly game-day/chaos & restore drills.

**Phase 5 Exit Checklist:**
- [ ] Every update passes through pre-production verification (isolated Staging Testing Ground for Tier 2/3; local Docker + preview URL for Tier 1) before reaching live users.
- [ ] Rollout, downtime communication, and rollback procedures are documented and compatible with DB migrations.
- [ ] All target platforms (Web, Android, iOS, Desktop, CLI/SDK, Browser Extension) have concrete build, signing, policy, and publishing steps.
- [ ] Observability, RPO/RTO backups, `runbooks/`, maintenance cadences, and `OQ-*` items are defined.
