# Phase 1: UX, HCI & Design

**Output file:** `docs/swe/01-ux-hci-and-design.md` *(Tier 1 Lean Layout: append to `docs/swe/00-prd-and-flows.md`)*

> **Headless / API / CLI / SDK Adaptation**: If the product has no GUI (pure API, CLI tool, SDK, or background service), mark visual UI subsections `N/A — headless interface` and replace Sections 1.4–1.6 with **Developer Experience (DX) & Interface Ergonomics**: command/endpoint taxonomy, flags/inputs, exit codes or error payloads, quickstart flow, help/docs discoverability, and `SCR-01 (DX)` IDs so every P0 `FR-*` still traces to a concrete surface.
> **UI/UX Anti-Slop (Web & Mobile UI)**: Whenever a Web or Mobile UI is in scope, load [UI/UX Craft & Anti-Slop](./addon-ui-ux-craft-and-anti-slop.md) to enforce a committed visual direction, modern CSS/mobile ergonomics, honest dashboards, and worst-case Break-UI checks.

## 1. Document Outline (`01-ux-hci-and-design.md`)

### 1.1 HCI Foundations & Usability Heuristics
Define how Human-Computer Interaction principles shape the product:
- **Cognitive Load & Progressive Disclosure**: Keep primary screens focused; defer secondary controls.
- **System Feedback & Visibility**: Every user action yields immediate visual/state feedback (optimistic updates, progress indicators, clear confirmation).
- **Affordances, Mental Models & Consistency**: Standard patterns for navigation, forms, destructive actions (confirmation + undo where possible), and terminology.
- **Error Prevention & Recovery**: Inline validation before submit, clear plain-language error messages stating *what happened* and *how to fix it*.

### 1.2 Information Architecture & Navigation Map
- Hierarchy of pages, tabs, modals, and deep links (or CLI subcommand/API resource tree).
- Include a Mermaid `flowchart TD` or `flowchart LR` showing navigation structure and role-based entry points.

### 1.3 End-to-End User Journeys & Workflows
Document key user flows traced to `FR-*` IDs:
- **Core Happy Paths**: Onboarding/signup, primary value workflow, billing/settings (as applicable).
- **Failure & Recovery Paths**: Expired session, payment/API failure, invalid input, permission denied, network drop mid-action.
- Include at least one Mermaid `flowchart` or `sequenceDiagram` for the primary workflow.

### 1.4 Screen / Surface Inventory & Wireframe Specifications
Table of every screen, view, or DX surface using canonical IDs (`SCR-01`, `SCR-02`, ...):
- `Screen ID (SCR-01...) | Name | Platform (Web/iOS/Android/Desktop/CLI/API) | Linked FRs | Primary Purpose | Key Components & Actions`
- For P0 screens, provide structured ASCII or section-by-section layout wireframes detailing header, primary content, secondary/action rail, and interactive states (or CLI synopsis/output examples for headless tools).

### 1.5 UI / UX, Performance & Design System Plan
- **Visual Direction & Brand Tone**: Typography scale, spacing grid (e.g., 4px/8px), elevation/borders, semantic color palette (surface, text, primary, success, warning, danger).
- **Design Tokens & Component Strategy**: Shared token naming (`--color-bg-surface`, etc.), component library choice (e.g., Tailwind + Radix/shadcn, Material 3, SwiftUI native), and light/dark mode policy.
- **Responsive & Cross-Platform Rules**: Breakpoints (mobile, tablet, desktop), touch target minimums (`>= 44x44pt` / `48x48dp`), safe-area/notch handling, keyboard shortcuts for desktop power users.
- **Core Web Vitals & Perceived Performance Budgets** *(web/client)*: Concrete targets for **LCP** (e.g., <= 2.5 s), **INP** (<= 200 ms), **CLS** (<= 0.1), and streaming TTFT feedback if AI/LLM is in scope.

### 1.6 Accessibility (a11y) Specification
Target **WCAG 2.2 AA** minimum (and **European Accessibility Act / EN 301 549** for EU-facing commercial/public products):
- Color contrast ratios (`>= 4.5:1` body text, `>= 3:1` large text/UI controls).
- Full keyboard navigation, visible focus rings, logical tab order, skip links.
- Semantic landmarks, `aria-*` attributes, screen reader announcements (`aria-live`) for dynamic toasts/errors.
- Motion sensitivity (`prefers-reduced-motion` fallbacks).

### 1.7 Internationalization & Localization (i18n / l10n)
- Text externalization strategy (no hardcoded UI strings if multi-locale is planned).
- Timezone storage (UTC in backend, localized display on client), date/number/currency formatting (`Intl`), pluralization, and RTL layout readiness (or explicit `N/A — single-locale v1` with rationale).

### 1.8 Edge-Case, Resilient & Lifecycle UI States
Every major screen/component must explicitly define behavior for:
- **Empty State** (first-time user vs. zero search results, with clear CTA)
- **Loading / Skeleton State** (avoid layout shift / CLS)
- **Partial Failure State** (one widget fails while rest of page stays usable)
- **Offline / Poor-Network State** (banner, queued mutations, retry backoff, conflict resolution for mobile/PWA)
- **Extreme Data State** (very long names, 0 items, 10,000 items, missing avatars/images)
- **Destructive Action Recovery & Notifications**: Soft-delete / undo grace period for critical deletions, and user notification preferences (opt-in defaults, quiet hours, one-click email unsubscribe).

### 1.9 Open Questions & Assumptions
- Record unresolved UX/DX decisions using `OQ-*` IDs (`OQ-ID | Question / Assumption | Impacted Area | Recommended Default | Owner | Status`), or `None`.

---

## 2. Tier Tailoring

- **Tier 1 (Solo MVP)**: Focus on Navigation Map, core User Journeys, P0 `SCR-*` Inventory (or DX table), basic design tokens, keyboard/contrast basics, and Empty/Loading/Error states.
- **Tier 2 (Production App)**: Complete all sections including WCAG 2.2 AA checklist, Web Vitals budgets, responsive & mobile touch/offline rules, and component library plan.
- **Tier 3 (Enterprise / Regulated)**: Add formal WCAG audit criteria, multi-locale/RTL specs, role-customized dashboards, and design-system governance.

## 3. Phase 1 Exit Checklist

- [ ] Every `P0` functional requirement maps to at least one `SCR-*` screen or headless DX surface and user journey.
- [ ] Failure/recovery paths and edge-case UI states (empty, loading, error, offline, destructive undo) are defined.
- [ ] Accessibility (WCAG 2.2 AA) and responsive/Web Vitals/platform ergonomics are addressed concretely.
- [ ] If Web/Mobile UI is in scope, committed anti-slop direction, honest data viz, and worst-case Break-UI coverage are defined.
- [ ] Navigation map uses valid Mermaid syntax and unresolved decisions use `OQ-*` IDs.
