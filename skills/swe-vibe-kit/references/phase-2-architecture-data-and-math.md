# Phase 2: System, Network, Data Architecture & Domain Math

**Output files:**
- `docs/swe/02-system-and-data-architecture.md` *(Tier 1 Lean Layout: `docs/swe/01-architecture-and-security.md`)*
- `docs/swe/03-domain-logic-and-math.md` *(Tier 1: concise section inside `01-architecture-and-security.md`)*
- `docs/swe/adrs/ADR-NNN-<slug>.md` (use the ADR template in `./templates-index.md`)

---

## Part A: `02-system-and-data-architecture.md`

> **Architecture Anti-Slop**: Apply [System & Security Anti-Slop](./addon-system-and-security-anti-slop.md) Sections **A–B** to keep specs grounded (`[ASSUMPTION]` for unverified facts), avoid premature distributed complexity, eliminate ghost diagram boxes, and enforce server-authoritative rules.

### 1. System Architecture Diagrams (C4 Style in Mermaid)
Provide at minimum:
- **C4 Context Diagram** (`flowchart TB`): Users, external systems (auth, payments, email, AI, storage), and the system boundary.
- **C4 Container Diagram** (`flowchart TB`): Web/mobile/desktop clients, API gateway/BFF, backend services/workers, primary DB, cache, object storage, message queue. Group >12 nodes using `subgraph`.
- **Critical Sequence Diagrams** (`sequenceDiagram`): Auth flow and core business transaction end-to-end.

### 2. Tech Stack, Frameworks & ADRs
- Table of chosen layers: `Layer | Choice | Version/Runtime | Rationale | ADR Link`.
- **Default Golden-Path Heuristic (when user has no preference)**: Prefer boring, well-supported stacks over exotic mixes, and confirm with the user before writing schemas:
  - *Web Full-Stack*: TypeScript monorepo or full-stack framework (e.g., Next.js or React/Vite + Node/FastAPI), managed Postgres + typed ORM/query builder (Prisma/Drizzle/SQLAlchemy), managed Auth & object storage.
  - *Cross-Platform Mobile*: React Native + Expo (cloud EAS builds) or Flutter sharing the same backend API; choose native Swift/Kotlin only when deep OS/hardware APIs demand it.
- Cover frontend, mobile/desktop (native vs. cross-platform), backend/API, database, cache, queue, search, storage, AI/LLM SDKs (if applicable), and third-party SDKs.
- **Essential-Only Dependencies**: Default to stdlib/platform-native APIs; justify every non-trivial third-party package/SDK, prefer actively maintained libraries with shallow transitive trees, and avoid duplicate or unmaintained wrappers (especially for mobile builds).
- Write an **ADR** (`docs/swe/adrs/ADR-001-...md`) for every major architectural decision (e.g., monolith vs. microservices, SQL vs. NoSQL, native vs. cross-platform, sync vs. async processing).

### 3. Networking & Infrastructure Topology
- DNS, TLS/HTTPS termination, CDN & edge caching, load balancing, reverse proxy / API gateway, VPC/private subnets for databases.
- Communication protocols per link: REST/JSON, GraphQL, gRPC, WebSockets/SSE, webhooks.
- CORS policy, timeout budgets, connection pooling, and payload size limits.

### 4. API Contracts & Integration Design
- API style & versioning strategy (`/api/v1/...`, deprecation window).
- Auth headers, cursor vs. offset pagination, filtering/sorting conventions.
- **Idempotency & Rate Limiting**: `Idempotency-Key` for mutating/payment endpoints, rate-limit headers (`Retry-After`, `X-RateLimit-*`), and standardized error envelope (e.g., RFC 9457 Problem Details or `{ error: { code, message, details, requestId } }`).
- Endpoint summary table with canonical IDs: `API-ID (API-01...) | Method & Path | Linked FRs | Auth Scope | Idempotent? | Summary`.
- **Concrete P0 Schemas & Error Catalog**: For every `P0` endpoint, include exact request/response JSON schemas (or OpenAPI / TypeScript / Pydantic snippets) and an explicit error-code catalog (`400`, `401`, `403`, `404`, `409`, `422`, `429`, `500`) so frontend/mobile and backend never drift.

### 5. Data Architecture, Multi-Tenancy & Async Integration
- **Operational vs. Analytical Split**: OLTP database vs. OLAP/analytics warehouse or event stream.
- **Multi-Tenancy & Isolation Architecture** *(mark `N/A — single-tenant` if not applicable)*: Choose shared DB + `tenant_id` + Row-Level Security (RLS) vs. schema-per-tenant vs. DB-per-tenant; define per-tenant noisy-neighbor quotas and tenant offboarding/deletion propagation.
- **Async Processing & Transactional Outbox**: Background workers, message queues/event buses, **Transactional Outbox** (or CDC) so DB commits and emitted events never dual-write drift, retry with exponential backoff + jitter, **Dead-Letter Queues (DLQ)**, and circuit breakers.
- **Webhook & Third-Party Ingestion Security**: Verify cryptographic HMAC signatures, enforce timestamp replay-window tolerance (e.g., <= 5 min), and deduplicate by `event_id`.
- **Real-Time & Offline Sync Strategy** *(if collaborative/mobile-offline, else `N/A`)*: Server-authoritative vs. last-write-wins (LWW) timestamps vs. CRDTs, plus reconnect reconciliation.

### 6. Database Design & Entity-Relationship Diagram (ERD)
- Complete Mermaid `erDiagram` showing entities, cardinalities, PKs, and FKs. *(Forbid spaces inside attribute types—e.g., use `double_precision` or `numeric`, not `double precision`.)*
- Table/collection dictionary (or SQL DDL snippets for P0 tables): columns/fields, types, nullability, constraints, default values, and **indexes** aligned to query patterns.
- Caching layer (Redis/CDN): key naming, TTLs, and cache invalidation rules (write-through, cache-aside, event-driven busting).
- Partitioning, soft-delete vs. hard-delete, and audit trail columns (`created_at`, `updated_at`, `created_by`, etc.).

### 7. Zero-Downtime Migrations, Backfills & Data Lifecycle
- **Schema Migration Strategy**: Expand-and-contract pattern so deployments remain backward-compatible with both old and new app versions; forward + rollback scripts.
- **Data Backfill & Legacy Cutover** *(if migrating existing data, else `N/A`)*: Batched backfill throttling, dual-write or shadow-read parity checks, and reversible cutover gate.
- **Data Retention & Archival**: Hot/warm/cold tiers, TTLs for logs/tokens, backup frequency & point-in-time recovery (PITR).

---

## Part B: `03-domain-logic-and-math.md`

*(Scale proportionally: if the system is primarily CRUD, keep sections concise and mark advanced math subsections `N/A — pure CRUD domain`. Never write contrived Big-O bounds or set-theory notation for trivial CRUD/RBAC—use formal math only for genuine algorithmic, financial, scheduling, ranking, or concurrency complexity.)*

### 1. Core Business Rules & Invariants
- Explicit domain rules and invariants that must **never** be violated (e.g., double-entry ledger balance = 0, inventory cannot go negative, single active subscription per tenant).
- Concurrency & race-condition controls (optimistic locking/version numbers, database transactions/isolation levels, distributed locks).

### 2. State Machines & Workflow Transitions
- Mermaid `stateDiagram-v2` for every stateful entity (e.g., Order, Job, Subscription, Verification, Ticket).
- Transition table: `Current State | Event | Guard Condition | Next State | Side Effects | Invalid Transitions`.

### 3. Formal Logic & Discrete Mathematics
- **Propositional / Boolean Logic**: Decision/truth tables for eligibility, pricing, feature flags, and RBAC/ABAC predicates.
- **Set Theory, Graphs & Combinatorics**: Set operations for permissions/scopes, DAG topological sort/cycle detection, collision math for IDs/tokens, pagination stability, or sharding hash rings.

### 4. Applied Math, Algorithms & Quantitative Models
- **Financial / High-Precision Arithmetic**: Integer minor units (cents) or fixed-point `Decimal` (never IEEE-754 floats for money), rounding modes (half-even/half-up).
- **Algorithms & Complexity**: Exact algorithm specifications with worst-case and average Big-O time/space bounds.
- **Probability, Statistics & Optimization**: Scoring, ranking, A/B testing math, rate-limiter token bucket/sliding window formulas.
- **ML / AI Model & LLM Design** *(if applicable)*: Traditional ML inputs, splits, offline/online metrics, and fallback heuristics; for LLMs, RAG, or agents, apply [AI/LLM Add-On](./addon-ai-llm-systems.md).

---

## Open Questions & Assumptions
- Record unresolved architecture/data/domain decisions with `OQ-*` IDs (`OQ-ID | Question / Assumption | Impacted Area | Recommended Default | Owner | Status`), or `None`.

## Tier Tailoring & Exit Checklist

- **Tier 1**: Context + Container diagram, clean ERD, `API-*` table + P0 payload shapes, 1–2 key ADRs, concise business rules/state machine (in `01-architecture-and-security.md`).
- **Tier 2**: Full networking, P0 JSON/DDL schemas, outbox/webhook replay safety, tenancy isolation, expand-and-contract migrations, complete ERD, formal logic/math for non-trivial domains.
- **Tier 3**: Multi-region/HA topology, sharding/partitioning, OLTP/OLAP CDC pipelines, formal invariants & quantitative model validation.

**Phase 2 Exit Checklist:**
- [ ] C4 diagrams, `erDiagram` (no spaces in attribute types), and `stateDiagram-v2` are valid Mermaid and match PRD scope.
- [ ] Every `FR` maps to `API-*` contracts, concrete P0 schemas, DB tables/indexes, and domain invariants.
- [ ] Major tech choices have ADRs explaining trade-offs and rejected alternatives.
- [ ] Migrations, caching, outbox/DLQs, webhook replay protection, tenancy, and `OQ-*` items are specified.
