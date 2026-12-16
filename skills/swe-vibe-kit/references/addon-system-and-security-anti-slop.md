# Add-On: Whole-System & Cybersecurity Anti-Slop

Load **only the section matching your active phase** (`A` in **all phases 0–6**, `B` in Phase 2, `C` in Phase 3, `D` in Phase 4, `E` in Phase 6) so context stays sharp and focused.

---

## A. Anti-Hallucination & Spec Grounding (All Phases)

- **Verify or Label**: Never invent library versions, API signatures, cloud quotas, benchmarks, or regulatory clauses—verify directly from repo/docs or mark `[ASSUMPTION — verify before Milestone 0]`.
- **Ban Hollow Spec Phrases**: Reject filler (*"ensure high scalability"*, *"implement robust security"*, *"optimize performance"*, *"handle edge cases gracefully"*). Every non-trivial claim must bind **`mechanism -> numeric bound -> verification test`**.
- **Zero Textbook Padding**: Never explain generic concepts (REST, ACID, JWT, CI/CD); write only project-specific decisions, exact schemas, failure modes, and invariants.

## B. Whole-System & Architecture Anti-Slop (Phase 2)

- **No Premature Distributed Complexity**: Reject unprompted microservices, Kafka, Kubernetes, GraphQL federation, or active-active multi-region for Tier 1 / early Tier 2 unless an explicit scaling or org-boundary constraint justifies an `ADR-*`. Default to a modular monolith + managed Postgres/queue.
- **No Ghost Diagram Boxes**: Every component in C4/sequence diagrams must specify protocol, timeout budget, retry/DLQ policy, circuit breaker/fallback, and failure behavior. Never draw a cache or queue without invalidation and failure rules.
- **Server-Authoritative & Lifecycle-Complete**: Never trust client-supplied prices, discounts, roles, quotas, or `tenant_id`; reject untyped `any` P0 API payloads, unindexed hot queries, and happy-path-only designs that omit edits, deletes, retries, and concurrent double-submits.
- **Minimal & Vetted Dependencies**: Prefer built-in standard-library and platform-native APIs (`fetch`, `Intl`, `crypto`, OS UI primitives) over third-party packages for trivial helpers; install only essential, actively maintained dependencies with shallow transitive trees to prevent mobile binary bloat (`.apk`/`.aab`/`.ipa`) and supply-chain CVEs.

## C. Cybersecurity Anti-Slop — Kill Security Theater (Phase 3)

Ban checkbox claims (*"follow OWASP"*, *"encrypt data"*, *"use JWT"*). Every security control must specify **enforcement point + prevented failure mode + negative test**:
- **AuthN & Sessions**: Never store JWTs or refresh tokens in web `localStorage` (XSS theft); keep short-lived web access tokens **in memory only** paired with `HttpOnly; Secure; SameSite` refresh cookies with rotation/revocation and explicit CSRF protection.
- **AuthZ & Mass Assignment**: Never rely solely on route middleware; enforce object-level ownership (BOLA/IDOR) and `tenant_id`/RLS at the data-access layer, plus strict field allowlists (never spread raw request bodies into ORM writes).
- **Input, SSRF & File Uploads**: Treat client validation as UX only; validate strict schemas server-side. On any server-side URL fetch/webhook, block private/reserved/multicast IPv4 (`0.0.0.0/8`, `127.0.0.0/8`, `10.0.0.0/8`, `100.64.0.0/10`, `169.254.0.0/16`, `172.16.0.0/12`, `192.168.0.0/16`, `224.0.0.0/4`) and IPv6 (`::/128`, `::1`, `fc00::/7`, `fe80::/10`, `ff00::/8`, IPv4-mapped `::ffff:0:0/96`), **re-validate every redirect hop**, and **connect directly to the validated resolved IP** (prevents DNS rebinding). Verify upload magic bytes, strip EXIF/metadata, and serve uploads from a separate non-cookie domain.
- **Crypto, Secrets & Log Redaction**: Use standard primitives only (Argon2id/scrypt/bcrypt for passwords, CSPRNG tokens, constant-time HMAC compare). Explicitly list fields redacted from logs/traces/Sentry (`Authorization`, cookies, tokens, PII, payment data) and audit client bundles (`NEXT_PUBLIC_*`/`VITE_*`) so secrets never ship to browsers.

## D. Engineering & QA Anti-Slop (Phase 4)

- **No Tautological Tests**: Avoid over-mocking internal collaborators until tests only prove mocks return mocked values; test real SQL, migrations, and invariants.
- **Mandatory Negative Security & Abuse Tests**: Explicitly specify automated tests for unauthenticated calls (`401`), cross-user IDOR (`403`/`404`), cross-tenant reads/writes, mass-assignment extra fields, malformed payloads (`422`), duplicate/replay submits, and rate-limit triggers (`429`).
- **Mandatory Failure-Mode Tests**: Test downstream timeouts, partial failures, outbox retries/DLQs, and idempotent replays.

## E. Phase 6 Anti-Slop Audit Gate (6 Pass/Fail Checks)

Verify during Phase 6's Consistency Audit (mark `Pass` or `Fixed` in `09-implementation-roadmap.md` or `02-roadmap-and-ops.md` for Tier 1):
1. **Zero Ungrounded Fabrications**: Unverified library/quota/compliance facts are verified or tagged `[ASSUMPTION]`.
2. **Zero Hollow Buzzwords**: Every performance, reliability, and security claim binds `mechanism -> numeric bound -> test`.
3. **Right-Sized Topology**: No unprompted microservices/distributed complexity without an explicit `ADR-*`, and lean, actively maintained dependencies (no redundant SDK/package bloat).
4. **Zero Security Theater**: AuthN storage, data-layer IDOR/RLS, field allowlists, SSRF IP/DNS blocks, and log redaction are concrete.
5. **Negative & Failure Tests Present**: QA strategy includes abuse, isolation, replay, and dependency-timeout tests.
6. **Zero UI Slop *(if UI in scope)***: Committed design direction, honest charts, mobile/touch hygiene, and worst-case Break-UI coverage are present.
