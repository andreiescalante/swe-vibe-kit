# Phase 2: System, Network, Data Architecture & Domain Math

**Output files:**
- `docs/swe/02-system-and-data-architecture.md`
- `docs/swe/03-domain-logic-and-math.md`
- `docs/swe/adrs/ADR-NNN-<slug>.md` (use the ADR template in `./templates-index.md`)

---

## Part A: `02-system-and-data-architecture.md`

### 1. System Architecture Diagrams (C4 Style in Mermaid)
Provide at minimum:
- **C4 Context Diagram** (`flowchart TB`): Users, external systems (auth, payments, email, AI, storage), and the system boundary.
- **C4 Container Diagram** (`flowchart TB`): Web/mobile clients, API gateway/BFF, backend services/workers, primary DB, cache, object storage, message queue.
- **Critical Sequence Diagrams** (`sequenceDiagram`): Auth flow and core business transaction end-to-end.

### 2. Tech Stack, Frameworks & ADRs
- Table of chosen layers: `Layer | Choice | Version/Runtime | Rationale | ADR Link`.
- Cover frontend, mobile (native vs. cross-platform), backend/API, database, cache, queue, search, storage, and third-party SDKs.
- Write an **ADR** (`docs/swe/adrs/ADR-001-...md`) for every major architectural decision (e.g., monolith vs. microservices, SQL vs. NoSQL, native vs. React Native/Flutter, sync vs. async processing).

### 3. Networking & Infrastructure Topology
- DNS, TLS/HTTPS termination, CDN & edge caching, load balancing, reverse proxy / API gateway, VPC/private subnets for databases.
- Communication protocols per link: REST/JSON, GraphQL, gRPC, WebSockets/SSE, webhooks.
- CORS policy, timeout budgets, connection pooling, and payload size limits.

### 4. API Contracts & Integration Design
- API style & versioning strategy (`/api/v1/...`, deprecation window).
- Auth headers, cursor vs. offset pagination, filtering/sorting conventions.
- **Idempotency** (`Idempotency-Key` for mutating/payment endpoints), **Rate Limiting** headers, and standardized error response envelope (e.g., RFC 9457 Problem Details or consistent `{ error: { code, message, details, requestId } }`).
- Summary table of core endpoints/RPCs mapped to `FR-*` IDs.

### 5. Data Architecture & Data Integration
- **Operational vs. Analytical Split**: OLTP database vs. OLAP/analytics warehouse or event stream.
- **Data Integration**: Third-party API ingestion, webhook verification & deduplication, ETL/ELT pipelines, schema mapping, sync cadence.
- **Async Processing & Resilience**: Background workers, message queues/event buses, retry with exponential backoff + jitter, **Dead-Letter Queues (DLQ)**, circuit breakers.

### 6. Database Design & Entity-Relationship Diagram (ERD)
- Complete Mermaid `erDiagram` showing entities, cardinalities, PKs, and FKs.
- Table/collection dictionary: columns/fields, types, nullability, constraints, default values, and **indexes** (aligned to query patterns).
- Caching layer (Redis/CDN): key naming, TTLs, and cache invalidation rules (write-through, cache-aside, event-driven busting).
- Partitioning, soft-delete vs. hard-delete, and audit trail columns (`created_at`, `updated_at`, `created_by`, etc.).

### 7. Zero-Downtime Migrations & Data Lifecycle
- **Schema Migration Strategy**: Expand-and-contract pattern so deployments remain backward-compatible with both old and new app versions; forward + rollback scripts.
- **Data Retention & Archival**: Hot/warm/cold tiers, TTLs for logs/tokens, backup frequency & point-in-time recovery (PITR).

---

## Part B: `03-domain-logic-and-math.md`

*(Scale proportionally: if the system is primarily CRUD, keep sections concise and mark advanced math subsections `N/A — pure CRUD domain`.)*

### 1. Core Business Rules & Invariants
- Explicit domain rules and invariants that must **never** be violated (e.g., double-entry ledger balance = 0, inventory cannot go negative, single active subscription per tenant).
- Concurrency & race-condition controls (optimistic locking/version numbers, database transactions/isolation levels, distributed locks).

### 2. State Machines & Workflow Transitions
- Mermaid `stateDiagram-v2` for every stateful entity (e.g., Order, Job, Subscription, Verification, Ticket).
- Transition table: `Current State | Event | Guard Condition | Next State | Side Effects | Invalid Transitions`.

### 3. Formal Logic & Discrete Mathematics
- **Propositional / Boolean Logic**: Formal decision tables or truth tables for complex eligibility, pricing, feature flags, and RBAC/ABAC permission predicates.
- **Set Theory & Relations**: Set operations for permissions/scopes, partial orders/DAGs for dependency resolution or task scheduling, equivalence classes for deduplication.
- **Graph Theory & Automata**: Shortest-path, topological sort, cycle detection, tree traversal, or finite state automata used by the domain.
- **Combinatorics & Hashing**: Collision math for IDs/tokens/short-codes, pagination stability, sharding hash rings.

### 4. Applied Math, Algorithms & Quantitative Models
- **Financial / High-Precision Arithmetic**: Integer minor units (cents) or fixed-point `Decimal` (never IEEE-754 floats for money), rounding modes (half-even/half-up).
- **Algorithms & Complexity**: Exact algorithm specifications with worst-case and average Big-O time/space bounds.
- **Probability, Statistics & Optimization**: Scoring, ranking, recommendation, forecasting, A/B testing math, rate-limiter token bucket/sliding window formulas.
- **ML / AI Model Design (if applicable)**: Inputs/features, training/evaluation data split, offline & online metrics, fallback heuristics when model confidence is low or service is unavailable.

---

## Tier Tailoring & Exit Checklist

- **Tier 1**: Context + Container diagram, clean ERD, core API list, 1–2 key ADRs, concise business rules/state machine.
- **Tier 2**: Full networking, API contracts, async/cache design, expand-and-contract migrations, complete ERD, formal logic/math for non-trivial domains.
- **Tier 3**: Multi-region/HA topology, sharding/partitioning, OLTP/OLAP CDC pipelines, formal invariants & quantitative model validation.

**Phase 2 Exit Checklist:**
- [ ] C4 diagrams, `erDiagram`, and `stateDiagram-v2` are valid Mermaid and match PRD scope.
- [ ] Every `FR` is backed by API/data structures and business rules.
- [ ] Major tech choices have ADRs explaining trade-offs and rejected alternatives.
- [ ] Migrations, caching, async retries/DLQs, and concurrency invariants are explicitly specified.
