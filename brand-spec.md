# PatentGrow · Brand & Core Asset Spec (`brand-spec.md`)

> Collected Date: 2026-12-05
> Asset Sources: Official SVGs via `svgl.app` & `simpleicons.org` (`assets/logos/*.svg`) + PatentGrow `v0.6.0` Live Interactive Vector UI Stage (Zero Static Screenshots per user requirement)
> Asset Completeness: Complete (Zero fabricated testimonials, zero fake customer logo walls, zero emoji icons)

## 🎯 Core Assets (First-Class Citizens)

### 1. PatentGrow Geometric Logomark
- **Form**: Precision architectural section-bracket `[§]` enclosing a clean orthogonal patent node-link glyph (inline vector SVG, adaptable to light and dark surfaces; strictly no emoji).

### 2. Official Platform & Model SVG Logos (`assets/logos/`)
All referenced external platforms and LLM ecosystems use verified official vector SVGs downloaded to `assets/logos/` and embedded in single-file HTML demos:
- **Apple macOS**: `assets/logos/apple.svg`
- **Microsoft Windows**: `assets/logos/windows.svg`
- **OpenAI**: `assets/logos/openai.svg`
- **Anthropic**: `assets/logos/anthropic.svg`
- **DeepSeek**: `assets/logos/deepseek.svg`
- **Ollama**: `assets/logos/ollama.svg`
- **Rust**: `assets/logos/rust.svg`
- **Tauri**: `assets/logos/tauri.svg`
- **Google Patents**: `assets/logos/google.svg`

### 3. Hero Product Asset (Live Vector Workbench — NO Static Screenshots)
- **User Hard Constraint**: *"尽量别使用截图，因为截图英文或者中文的不合适 ，同时使用 花叔 重新设计一下官网"*
- Instead of static PNG screenshots (which trap UI copy in either English or Chinese), all product visuals are **live, interactive HTML/CSS/SVG workbench components** fed by PatentGrow's real `PAT-2026-0012` data model:
  1. Interactive Source Evidence -> Feature -> Claim/Disclosure inspector with real SHA-256 hashes (`Dual_Buffer_Sync_Report.md`, `Pipeline_Core_V3.rs`, `Camera_Sync_Benchmark.csv`).
  2. Live 7-Section Disclosure Document & Prior-Art Matrix that switches seamlessly between **USPTO / EPO / WIPO (English)** and **CNIPA `技术交底书` (Chinese)** when the user toggles `EN / 中文` or clicks the jurisdiction switch.
  3. Interactive monochrome Patent Figure (`FIG. 1`) SVG schematic (`101` Unified Clock -> `102` FPGA Counter -> `106` Dual-Buffer Queue) with clickable reference numerals.

## 🎨 Design & User Preference Guardrails
- **Default English (`en`) First (`L4`)**: `<html lang="en">` on initial load regardless of browser locale, paired with an instant `EN / 中文` toggle in the top bar.
- **Minimalist Single Primary Action (`L2`)**: Hero action zone features **one primary OS-aware download CTA** (`Download for macOS` / `Download for Windows`), with secondary installers (`Windows .exe`, `macOS Intel`, `Interactive Web Demo`) presented as quiet inline text/icon links.
- **Ledger Differentiation**: Strictly avoid colliding with recent `StepCast` (`#EAE9E3` warm aluminum gray + `#C9360C` Braun orange + left fixed rail + `Bricolage Grotesque`) and `智擎启悟` (`#F8F5EE` warm rice paper). Ensure at least one direction uses an authoritative **Serif Display** (`Newsreader` + `Noto Serif SC`) to break the 4/5 sans-serif display streak in the ledger.
- **Zero AI Slop / Template Clichés**: No uppercase pill eyebrows above every `h2`, no `A · B · C` middot chains, no trailing `→` arrows in buttons, no single-word colored `h1` spans, no `01/02/03` on non-sequential cards. Body ≥ `16px` (secondary ≥ `14px`, micro ≥ `12px`), contrast ≥ `4.5:1`.
