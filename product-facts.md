# PatentGrow · Verified Product Facts (`product-facts.md`)

> Verified Date: 2026-12-05
> Source of Truth: `/Users/zhanghucheng/Documents/盈利/clients/patentgrow-desktop` (`v0.6.0`), `https://github.com/zhanghucheng/patentgrow`, Creem Production Catalog, and Cloudflare DNS (`patentgrow.meloza.app`).

## 1. Product Identity & Release Status
- **Product Name**: PatentGrow
- **Latest Desktop Client Version**: `v0.6.0` (Tauri 2 + Rust native desktop client + embedded local vault runtime)
- **Supported Desktop Platforms**:
  - macOS Apple Silicon (`PatentGrow-0.6.0-macOS-arm64.dmg`)
  - macOS Intel (`PatentGrow-0.6.0-macOS-x64.dmg`)
  - Windows x64 (`PatentGrow-0.6.0-Windows-x64-setup.exe` & `PatentGrow-0.6.0-Windows-x64.msi`)
  - Homebrew Cask: `brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow && brew install --cask patentgrow`
  - Browser Interactive Preview: `https://patentgrow.meloza.app/web-demo/`
- **Language & Internationalization**:
  - Strictly **English (`en`) by default** across both website and desktop client, with 1-click live `EN / 中文` switching.

## 2. Core Capabilities & Dual-Jurisdiction Standards
1. **Read-Only Local R&D Evidence Vault**:
   - Indexes local R&D folders (`.rs`, `.py`, `.ts`, `.cpp`, `.go`, `.md`, `.docx`, `.pdf`, `.csv`) in 100% read-only mode with SHA-256 file fingerprints; never modifies original engineering files.
2. **Source-Grounded Invention Mining**:
   - Extracts candidate inventions (`PAT-YYYY-NNNN`) with linked source excerpts, distinguishing technical features, and explicit `[TBD]` / `【待补充】` markers rather than fabricating unbuilt parameters.
3. **Live Prior-Art Search & Feature Comparison**:
   - Works out-of-the-box with key-free public channels (Google Patents, DuckDuckGo, 360 CN Patent Index + Jina Reader fallback) and optional local-key APIs (Tavily, SerpApi, Bocha).
   - Direct registry handoff to **Google Patents**, **USPTO Public Search**, **EPO Espacenet**, **WIPO PATENTSCOPE** (international mode) and **CNIPA Publication / PSS** (Chinese mode).
4. **Dual-Standard 7-Section Invention Disclosure & Separate Internal Trace**:
   - **International (`en`)**: Exports USPTO / EPO / WIPO 7-section `Invention Disclosure Document (.docx)` (Title, Technical Field, Background Art, Summary, Detailed Embodiments, Brief Description of Drawings, Technical Effects).
   - **Domestic (`zh`)**: Exports CNIPA-compliant 7-chapter Songti/Heiti OOXML `技术交底书 (.docx)`.
   - Keeps internal SHA-256 source traceability & inventor Q&A in a separate Markdown trace file (`85_证据审计/`) so counsel receives a clean disclosure.
5. **Native Monochrome Patent Figures Editor**:
   - Built-in local vector canvas generating and editing black-and-white rectangular block diagrams & orthogonal flowcharts, exporting native `.drawio` XML and `.svg`.
6. **Global & Air-Gapped LLM Support (BYOK)**:
   - Built-in presets for **OpenAI (`gpt-4.1`)**, **Anthropic (`claude-sonnet-4`)**, **OpenRouter**, **DeepSeek**, **Zhipu GLM**, **Moonshot Kimi**, **Alibaba Qwen**, and **100% offline air-gapped local Ollama (`http://127.0.0.1:11434/v1`)**.

## 3. Commercial Model & Verified Checkout Links
- **Free Edition ($0)**: Instant open-box launch, 1 active local R&D project + unlimited Interactive Demo Vault, full workflow access, exports carry a subtle PatentGrow Free Edition footer note.
- **PatentGrow Pro Monthly ($19/mo)**: Unlimited local R&D projects, clean watermark-free DOCX / SVG / Draw.io / CSV exports, instant `PGPRO1-...` self-serve activation key via Creem (`https://www.creem.io/product/prod_3PtNu6GlDdUBUUAtAKs8IT`).
- **PatentGrow Pro Annual ($149/yr, save 35%)**: Multi-device `PGPRO1-...` key for R&D leads & IP teams via Creem (`https://www.creem.io/product/prod_2veyBtBsNh2J8F1tVlSgrv`), plus compatibility with offline Ed25519 `PG1.` enterprise device licenses.
