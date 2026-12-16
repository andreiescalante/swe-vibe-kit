# Add-On: UI/UX Craft, Modern Web/Mobile Ergonomics & Anti-Slop

Load this guide in **Phase 1** (and reference its checklists in **Phases 4 & 6**) whenever the project includes a **Web or Mobile UI**. Skip for headless API/CLI/library projects.

> **Self-Contained Rule**: This guide stands alone—never assume third-party skills or MCP servers are installed. If browser, design, or accessibility inspection tools exist in the workspace, use them for real visual verification.

---

## 1. Visual Direction & AI-Slop Hard Ban List

Reject default "AI-generated" UI fingerprints before writing wireframes or tokens:
- **Banned Visuals & Emoji Chrome**: Unmotivated purple/indigo-to-cyan gradients, neon glows on pitch-black `#000000`, glassmorphism stacked over busy backgrounds, generic Inter/Roboto-only flat card grids *(unless mandated by an existing corporate/enterprise design system or native OS fonts like SF Pro / Roboto)*, decorative 3-column icon-in-circle bento filler, meaningless pulsing status dots, fake vanity stats/testimonials, and **raw Unicode emojis (`🚀`, `✨`, `🔥`, `✅`) used as UI icons, nav items, buttons, bullets, section headers, or empty states** (allow emojis only inside user-generated content/reactions).
- **Icons & Brand Logos**:
  - **One Cohesive Vector Icon System**: Commit to a single SVG/platform family (e.g., Lucide, Phosphor, Heroicons, SF Symbols on iOS, Material Symbols on Android) with consistent stroke weight, optical sizing (`16/20/24px`), `currentColor` inheritance, and a11y (`aria-hidden="true"` decorative; `aria-label` when icon-only)—never mix mismatched icon packs.
  - **Proper Logos & Brand Marks**: Use crisp vector SVGs (or platform-native app icons) with defined clear space, light/dark polarity variants, and full `favicon`/`apple-touch-icon`/app-icon assets—never use an emoji as a logo, stretch raster PNGs, or distort third-party partner marks.
- **Banned Copy**: Empty marketing clichés (*"Supercharge"*, *"Revolutionize"*, *"Seamless"*, *"Elevate"*, *"Next-Gen"*). Write concrete, domain-specific labels and actions.
- **Committed Visual Direction**: Define in Phase 1:
  - **Palette**: 1 dominant surface neutral, 1 crisp ink/border ramp, 1 restrained functional accent + semantic status tokens (never rainbow accents).
  - **Typography**: Deliberate heading/body/mono pairing with clear hierarchy and `font-variant-numeric: tabular-nums` for numbers, KPIs, prices, and tables.
  - **Rhythm & Focus**: Strict `4px`/`8px` spacing scale, one primary action per view, and 1–2 signature product moments instead of noisy decoration everywhere.

## 2. Modern Web & Mobile Platform Craft (No Obsolete Hacks)

- **Web Overlays & Layouts**: Prefer semantic `<dialog>` (`showModal()`) and the Popover API (`popover`, `::backdrop`) over custom `z-index` divs; use CSS Container Queries (`@container`), `dvh`/`svh` instead of `100vh`, `color-mix()`, and `light-dark()`. *(Mark Web CSS rules `N/A` for native mobile-only apps.)*
- **Mobile Native Equivalents**: Use platform-native sheets/modals, safe-area layout views, and 60/120fps native/Reanimated driver transitions.
- **Motion & Asset Discipline**: Animate composite-only properties (`transform`, `opacity`) and honor `prefers-reduced-motion`; set explicit `width`/`height` on media (zero CLS), `fetchpriority="high"` on the LCP hero, and `loading="lazy"` below the fold.

## 3. Native-Feeling Mobile Web & App Ergonomics

- **Touch vs. Hover Hygiene**: Wrap `:hover` styles in `@media (hover: hover) and (pointer: fine)` so touch taps never leave sticky hover states; set `touch-action: manipulation` to eliminate 300ms tap delays.
- **Inputs & Safe Areas**: Keep mobile web input font sizes `>= 16px` (prevents iOS Safari auto-zoom); respect `env(safe-area-inset-*)` for notches/home indicators; enforce `overscroll-behavior: contain` inside drawers/sheets/modals.
- **Targets & Gestures**: Minimum `44x44pt` (iOS) / `48x48dp` (Android/Web) hit targets; support interruptible gesture/sheet physics; avoid decorative motion on high-frequency keyboard or power-user actions.

## 4. Honest Dashboards, Data Viz & Micro-Polish

- **Honest KPIs & Charts**: Always label units, timeframes, and baselines; never truncate bar/area Y-axes to exaggerate deltas; use `tabular-nums` for live metrics; prefer scannable tables or sparklines over rainbow/3D pie charts; specify explicit zero, stale, and loading states.
- **Purposeful Micro-Polish**: Subtle press feedback (`scale(0.97–0.98)`), origin-aware popovers, and crisp UI transitions (`150–250ms` ease-out; exits faster than enters).

## 5. Worst-Case UI Stress Test ("Break-UI" Spec & QA Gate)

Every `P0` screen must document how layout and components survive worst-case data:
- **Text Extremes**: 60-character unbreakable strings/emails (`min-width: 0`, `overflow-wrap: anywhere`, or single-line truncation + full tooltip), 1-character names, non-Latin/CJK/emoji, and RTL text.
- **Count & Value Extremes**: `0` items, `1` item, `10,000` items (pagination/virtualization), `$99,999,999.99` numbers, missing avatars/images (clean initials/fallback).
- **Viewport Extremes**: `320px`/`375px` mobile widths without horizontal overflow, plus keyboard-only focus visibility.

## 6. Tier Tailoring & Visual Review Checklist

- **Tier 1**: Committed palette/typography, hard-ban check, native `<dialog>`, mobile `>= 16px` inputs / `dvh`, and basic Break-UI truncation/empty states.
- **Tier 2 / 3**: Full modern CSS/a11y craft, honest chart rules, micro-polish specs, full worst-case Break-UI test fixtures, and real-browser viewport checks.

**UI Craft & Anti-Slop Checklist:**
- [ ] Committed domain palette, typography (`tabular-nums`), single vector icon/logo system, and zero emoji UI chrome, banned AI-slop visuals, or cliché copy.
- [ ] Web UI uses native `<dialog>`/Popover, `dvh`, `@container` (or Mobile Native sheets/safe-area views), plus reduced-motion transitions.
- [ ] Touch/hover gated (`hover: hover`), `>= 16px` inputs, safe-area insets, and `>= 44x44pt` / `48x48dp` tap targets.
- [ ] Dashboards/charts label units/baselines with zero truncated bar axes or unlabeled metrics.
- [ ] Every P0 screen survives worst-case Break-UI data (`320px`, 60-char unbreakable strings, 0 and 10k items) and passes a real browser/device review.
