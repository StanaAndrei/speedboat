# Speedboat Design System: Hydrofoil HyperGrid

The **Hydrofoil HyperGrid** design system defines the aesthetic, sensory, and functional identity for the Speedboat distributed volunteer computing platform across both the **Browser Web Worker** client (`internal/orchestrator/web`) and the **Wails Desktop Agent** (`gui/frontend`).

---

## 1. Design Philosophy & Thematic Identity

Speedboat decouples scientific orchestrators from untrusted volunteer worker nodes. Unlike traditional volunteer platforms designed as utilitarian 2000s desktop utilities, Speedboat's identity reflects **extreme speed, fluid dynamics, and aerospace-grade telemetry**:

- **The Supersonic Hydrofoil:** The visual metaphor of a high-speed hydrofoil vessel cutting through turbulent waters into calm, ultra-fast laminar flow.
- **Cockpit Telemetry:** Every panel, card, and indicator is designed like high-precision avionics and telemetry instrumentation—clean, readable at a glance, and alive with real-time computational flow.
- **Gamified Volunteerism:** Volunteers are not just running background daemons; they are *piloting nodes* in a planetary hypergrid. Live compute credits, pilot rank progression, and hardware telemetry dials create retention and visual reward.
- **Zero Friction, Marine & Racing Telemetry:** Deep abyssal marine-slate (`#06131c` / `#071620`) layered with ocean-slate panels (`#0c202e` / `#10293b`), translucent cyan-tinted borders (`rgba(56, 189, 248, 0.16)`), electric cyan (`#00d2ff` / `#22d3ee`) wake lines, crisp white (`#f8fafc`) headings without multi-color gradients, and sharp racing orange (`#ff5a1f` / `#f97316`) primary CTAs and active telemetry highlights—aligned with the Speedboat app icon (`speedboat-icon.jpeg`).

---

## 2. Design Tokens & Color Palette

### Core Color Palette

| Token | Hex / Value | Role / Usage |
| :--- | :--- | :--- |
| `--bg-hull` | `#06131c` | Deep abyssal marine-slate canvas background |
| `--bg-abyss` | `#071620` | Secondary abyssal marine-slate background |
| `--bg-surface` | `#0c202e` | Ocean-slate surface background (controls, inputs) |
| `--bg-surface-elevated` | `#10293b` | Elevated ocean-slate container & hover surface |
| `--card-bg` | `rgba(12, 32, 46, 0.82)` | Translucent ocean-slate card backdrop |
| `--card-border` | `rgba(56, 189, 248, 0.16)` | Default panel border with subtle cyan tint |
| `--card-border-hover`| `rgba(0, 210, 255, 0.45)` | Focused/hovered card border glow |
| `--racing-orange` | `#ff5a1f` | Primary CTA button fill (`#06131c` dark text for WCAG AA/AAA contrast), active indicators |
| `--racing-orange-hover`| `#f97316` | Hovered racing orange CTA & high-contrast telemetry accent |
| `--racing-orange-glow` | `rgba(255, 90, 31, 0.28)` | Radiant aura around primary racing orange CTAs |
| `--wake-cyan` | `#00d2ff` | Secondary accent, live telemetry, NATS data flow, wake lines |
| `--wake-cyan-bright` | `#22d3ee` | High-contrast cyan telemetry numbers and icon strokes |
| `--wake-cyan-glow` | `rgba(0, 210, 255, 0.24)` | Subtle cyan glow effects around wake connectors and badges |
| `--quantum-emerald` | `#10b981` | Success state, consensus verified, node idle/ready |
| `--emerald-glow` | `rgba(16, 185, 129, 0.3)` | Pulse glow for verified status |
| `--solar-amber` | `#f59e0b` | Connecting state, warnings, throttle indicators |
| `--warp-coral` | `#f43f5e` | Danger, errors, disconnect actions |
| `--text-primary` | `#f8fafc` | Crisp white high-contrast headers & values (no multi-color gradients) |
| `--text-secondary` | `#94a3b8` | Cool slate-gray for body copy & secondary descriptions |
| `--text-muted` | `#64748b` | Muted telemetry timestamps, captions, labels |
| `--terminal-bg` | `rgba(5, 16, 24, 0.94)` | High-contrast marine-slate console background |

### Atmospheric & Blueprint Grid Background
```css
body {
  background-color: var(--bg-hull);
  background-image:
    radial-gradient(ellipse 90% 55% at 50% -10%, rgba(0, 210, 255, 0.09), transparent),
    radial-gradient(ellipse 70% 50% at 100% 100%, rgba(16, 41, 59, 0.4), transparent),
    linear-gradient(rgba(56, 189, 248, 0.025) 1px, transparent 1px),
    linear-gradient(90deg, rgba(56, 189, 248, 0.025) 1px, transparent 1px);
  background-size: 100% 100%, 100% 100%, 40px 40px, 40px 40px;
}
```

Hero and architecture visualizer sections layer a faint technical coordinate grid (`32px`/`24px` minor lines and `160px` major lines at low cyan opacity) to evoke marine telemetry charts.

---

## 3. Typography & Numerical Precision

- **Font Family:**
  - Primary UI: `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, system-ui, sans-serif`
  - Telemetry & Terminal: `ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace`
- **Numerical Formatting:** All telemetry counters, task totals, and latency metrics enforce `font-variant-numeric: tabular-nums` to eliminate jitter during rapid live updates.
- **Micro-Labels:** `.stat-title`, `.telemetry-tag`, and section labels use `text-transform: uppercase`, `letter-spacing: 0.08em`, and bold weights (`600–700`) at `0.72rem–0.78rem` for a cockpit readout feel.

---

## 4. Visual Components

### A. Hydrofoil Speedboat Emblem
The navbar and footer embed a minimal geometric vector mark inspired by the Speedboat app icon:
- A sleek planing speedboat hull in crisp white (`#f8fafc`) over marine-slate (`#0c202e`).
- A sharp racing orange (`#ff5a1f`) hull stripe.
- Twin curved electric cyan (`#00d2ff` / `#22d3ee`) hydrodynamic wake lines.

```html
<svg class="brand-logo" viewBox="0 0 36 36" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M4 27C10 27 16 25 22 21" stroke="#00D2FF" stroke-width="1.6" stroke-linecap="round" opacity="0.9"/>
  <path d="M6 31C13 31 20 28 28 23" stroke="#22D3EE" stroke-width="1.2" stroke-linecap="round" opacity="0.5"/>
  <path d="M7 22L13 13H24L32 18L26 23H9L7 22Z" fill="#0C202E" stroke="#F8FAFC" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M10 19.5H25.5" stroke="#FF5A1F" stroke-width="2" stroke-linecap="round"/>
  <path d="M15 13L18 9.5H23.5L25 13" stroke="#00D2FF" stroke-width="1.4" stroke-linejoin="round"/>
</svg>
```

### B. Engineering Schematic & Vector Iconography
- **Key Innovations Bento Grid:** Uses uniform `1.5px`-stroke SVG line icons (Lucide-style) styled in `#22d3ee` or `#f8fafc` inside sharp `6px`-radius containers—avoiding system emojis.
- **Modular Multi-Tier Schematic:** Architecture node boxes (`Master Orchestrator`, `Primary Worker`, `Secondary Worker`) use sharper corner radii (`6px`–`8px`), monospace metadata headers (`NODE_01 // ORCHESTRATOR`, `NODE_02 // NATIVE_WORKER`, `NODE_03 // WASM_WORKER`), left status rails, and directional NATS Fabric data-flow lines.

### C. Telemetry Cards (`.stat-card`)
- Built with marine-slate glassmorphism:
  - `backdrop-filter: blur(14px)`
  - Border: `1px solid var(--card-border)`
  - Inset highlight: `box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.06)`
- Hover transition: Translates `translateY(-2px)` with expanded cyan shadow `0 12px 32px rgba(0, 210, 255, 0.12)`.

### D. Live Telemetry Pulse & Status Badges
Status indicators use an animated multi-ring radar pulse:
- **Active / Primary Live:** Racing orange (`#ff5a1f`) pulse with expanding ripple waves (`animation: ripple 1.8s infinite cubic-bezier(0, 0.2, 0.8, 1)`).
- **Idle / Ready:** Quantum emerald solid dot with soft aura.
- **Connecting:** Solar amber pulsing dot.
- **Paused:** Muted slate dot.

### E. Gamification Framework
As outlined in `arch_docs/project.txt`, volunteer networks thrive on retention metrics:
1. **Compute Credits (FLOPS Ticker):**
   $$\text{Credits} = (\text{Tasks Completed} \times 100) + \left\lfloor \frac{\text{Total Compute Milliseconds}}{100} \right\rfloor$$
2. **Pilot Rank Tiers:**
   - `0–4 Tasks`: **Cadet Pilot** (Cyan Badge)
   - `5–19 Tasks`: **Hydrofoil Specialist** (Cyan Badge)
   - `20–49 Tasks`: **Supersonic Voyager** (Racing Orange Badge)
   - `50–199 Tasks`: **Quantum Fleet Commander** (Emerald Glow Badge)
   - `200+ Tasks`: **Mach-10 Grand Architect** (Amber Aura Badge)

### F. Cyber Telemetry Console (Terminal HUD)
- Header featuring:
  - Mock terminal dots with glowing cyan activity LED.
  - Interactive log level filter tabs (`ALL`, `INFO`, `WARNS`, `ERRORS`).
  - Auto-scroll lock toggle switch.
  - One-click "Copy Logs" button with animated checkmark confirmation.
  - "Clear" terminal action.
- Body with subtle CRT scanlines overlay, timestamp syntax coloring, and smooth custom scrollbars.

### G. Mode Selector (Wails App)
Interactive dual-choice selector between:
- **⚡ Lite Mode (Wazero WASM):** Zero-install, in-memory sandboxed execution.
- **🚀 Heavy Mode (Apptainer OCI):** Direct Linux user-namespace container execution with optional GPU passthrough.
Selected cards illuminate with active neon border rings and backdrop glow.

---

## 5. Micro-Interactions & Motion Design

1. **Button Ripple & Glow:** Buttons utilize smooth CSS `transform` and `box-shadow` transitions (`0.2s cubic-bezier(0.16, 1, 0.3, 1)`).
2. **Tab Switch & Filter Animation:** Filter pills feature active sliding border indicators and subtle scale changes.
3. **Accessibility (`prefers-reduced-motion`):** All pulse animations, radar sweeps, and card lifts gracefully fall back to static opacities when reduced motion is preferred by the operating system.

---

## 6. Implementation Map

| File | Component / Role |
| :--- | :--- |
| [`arch_docs/styles.md`](file:///home/stade/repos/speedboat/arch_docs/styles.md) | Central style system specification |
| [`docs/assets/css/styles.css`](file:///home/stade/repos/speedboat/docs/assets/css/styles.css) | Website Marine & Racing Telemetry stylesheet |
| [`docs/index.html`](file:///home/stade/repos/speedboat/docs/index.html) | Landing page, engineering schematic, and bento grid |
| [`docs/master.html`](file:///home/stade/repos/speedboat/docs/master.html) | Master orchestrator setup guide |
| [`docs/volunteer.html`](file:///home/stade/repos/speedboat/docs/volunteer.html) | Volunteer hub and interactive web compute portal |
| [`docs/assets/js/main.js`](file:///home/stade/repos/speedboat/docs/assets/js/main.js) | Wake canvas animation and interactive schematic controller |
| [`internal/orchestrator/web/styles.css`](file:///home/stade/repos/speedboat/internal/orchestrator/web/styles.css) | Web Worker client styles & responsive tokens |
| [`internal/orchestrator/web/index.html`](file:///home/stade/repos/speedboat/internal/orchestrator/web/index.html) | Web Worker markup, brand SVG, and telemetry layout |
| [`gui/frontend/src/style.css`](file:///home/stade/repos/speedboat/gui/frontend/src/style.css) | Wails desktop app styling, modals, and mode selectors |
| [`gui/frontend/src/App.jsx`](file:///home/stade/repos/speedboat/gui/frontend/src/App.jsx) | Preact desktop component logic, gamification & telemetry HUD |
