# Phase 3: Cybersecurity, Privacy & Compliance

**Output file:** `docs/swe/04-security-privacy-and-compliance.md`

## 1. Document Outline (`04-security-privacy-and-compliance.md`)

### 1.1 Threat Modeling (STRIDE) & Trust Boundaries
- Mermaid `flowchart` marking **Trust Boundaries** (untrusted internet, edge/WAF, application tier, internal services, data tier, third-party APIs).
- **STRIDE Matrix**: Evaluate Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, and Elevation of Privilege with concrete mitigations linked to components.

### 1.2 Identity & Access Management (IAM)
- **Authentication (AuthN)**: Strategy (OAuth 2.0 / OIDC, passkeys/WebAuthn, email+password with Argon2id/bcrypt, MFA/TOTP), account lockout, brute-force protection, email verification, password reset token expiry.
- **Session & Token Lifecycle**: Access token TTL (short-lived), refresh token rotation & revocation, secure cookie flags (`HttpOnly`, `Secure`, `SameSite`) vs. mobile secure enclave/Keychain/Keystore storage.
- **Authorization (AuthZ)**: RBAC / ABAC / ReBAC policy model, default-deny enforcement, **BOLA/IDOR** prevention (object-level ownership checks on every query/mutation).

### 1.3 Application & API Security (OWASP Top 10 / ASVS)
- Strict schema validation at all boundaries (body, query, path, headers, file uploads).
- Injection prevention (parameterized queries/ORM, context-aware output encoding, CSP for XSS).
- CSRF protection, SSRF allowlisting for outbound webhooks/fetches, safe file upload handling (MIME sniffing, size limits, virus/malware scan, separate non-executable storage domain).
- Audit logging of security-sensitive events (login, MFA change, role change, data export, billing changes) with tamper-evident timestamps and actor IDs.

### 1.4 Data Protection & Secrets Management
- **Data Classification Table**: `Public | Internal | Confidential | Restricted (PII / Auth / Payment)` with encryption, masking, and retention rules per class.
- **Encryption**: TLS 1.2+/1.3 in transit; AES-256 / cloud KMS at rest; field-level encryption for highly sensitive secrets/tokens.
- **Secrets Management**: Zero secrets committed to Git; `.env` only for local non-prod; KMS/Secrets Manager/Vault in staging & prod; secret rotation cadence and leak detection (`gitleaks` / GitHub secret scanning).

### 1.5 Network, Infrastructure & Supply-Chain Security
- **Edge & Network**: WAF rules, per-IP and per-tenant rate limiting, DDoS mitigation, least-privilege IAM roles and firewall/security-group rules.
- **Supply Chain**: Lockfiles & pinned dependency versions, automated **SCA** vulnerability scanning (Dependabot/Snyk/Trivy), container image minimal base images + scanning, **SBOM** generation for Tier 2/3.

### 1.6 Privacy, Legal & Regulatory Compliance
- **User Privacy & Data Rights**: Privacy Policy & Terms of Service checklist, cookie/consent handling, **GDPR / CCPA** self-service data export and account deletion/anonymization workflows.
- **Domain Regulations** (mark `N/A` if not triggered, otherwise specify controls):
  - Payments: **PCI-DSS** (use Stripe/Adyen hosted fields/elements so raw PAN never touches backend servers).
  - Healthcare: **HIPAA** (BAA, PHI isolation, audit trails).
  - Enterprise B2B: **SOC 2 / ISO 27001** readiness.
  - Children: **COPPA / GDPR-K** age-gating if applicable.
- **Open-Source License Compliance**: Automated license check to prevent accidental copyleft (`GPL`/`AGPL`) contamination in proprietary distribution.

### 1.7 Open Questions & Assumptions
- Log unresolved compliance/legal decisions with defaults.

---

## 2. Tier Tailoring

- **Tier 1 (Solo MVP)**: Focus on AuthN/AuthZ, OWASP top risks (injection, XSS, IDOR), TLS, secrets out of Git, basic rate limiting, and privacy basics.
- **Tier 2 (Production App)**: Full STRIDE table, data classification, audit logs, SCA/secret scanning in CI, GDPR deletion/export flow, license check.
- **Tier 3 (Enterprise / Regulated)**: Full OWASP ASVS target level, KMS key rotation, SBOM/signed artifacts, pentest cadence, formal regulatory control mapping (SOC 2/HIPAA/PCI).

## 3. Phase 3 Exit Checklist

- [ ] Trust boundaries and STRIDE threats are mapped to concrete mitigations.
- [ ] Object-level authorization (IDOR/BOLA) and secrets handling are explicitly specified.
- [ ] Data classification and privacy deletion/export paths align with the ERD in Phase 2.
- [ ] Supply-chain & dependency scanning are wired into the planned CI flow.
