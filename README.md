# 🛡️ PatentGrow v0.6.0 — Local-First R&D Invention Disclosure & Prior-Art Workbench

Turn local source code, engineering specs, and lab reports into structured **patentable invention candidates (`PAT-*`)**, **keyless Google Patents & prior-art comparison matrices**, **attorney-ready 7-chapter `.docx` technical disclosures**, and **editable offline `.drawio` / `.svg` patent figures** — without uploading unpublished trade secrets to $300+/mo cloud legal SaaS.

- **Website (EN / 中文)**: [https://patentgrow.meloza.app](https://patentgrow.meloza.app)
- **Zero-Install Live Web Workbench**: [https://patentgrow.meloza.app/web-demo/index.html](https://patentgrow.meloza.app/web-demo/index.html)

## Install PatentGrow v0.6.0 (macOS & Windows)

- **Homebrew Cask (macOS 11.0+)**:
  ```bash
  brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow
  brew install --cask patentgrow
  ```
- **macOS Apple Silicon (`.dmg`)**: [PatentGrow-0.6.0-macOS-arm64.dmg](https://github.com/zhanghucheng/patentgrow/releases/download/v0.6.0/PatentGrow-0.6.0-macOS-arm64.dmg)
- **macOS Intel (`.dmg`)**: [PatentGrow-0.6.0-macOS-x64.dmg](https://github.com/zhanghucheng/patentgrow/releases/download/v0.6.0/PatentGrow-0.6.0-macOS-x64.dmg)
- **Windows x64 Installer (`.exe`, Windows 10/11)**: [Windows x64 release downloads](https://github.com/zhanghucheng/patentgrow/releases/tag/v0.6.0)

## Open-Source CLI Helper: R&D Patentability & Evidence Auditor

Want a quick zero-dependency terminal check before opening the full desktop client? Run [`examples/audit_patent_readiness.mjs`](examples/audit_patent_readiness.mjs) (MIT licensed, zero network calls) on any local repo:

```bash
node examples/audit_patent_readiness.mjs /path/to/your/repo
```

## What's New in v0.6.0
- **Open-Box Free Community Edition**: Zero activation gate on launch — explore the interactive Demo Vault, run 1 active local R&D project, execute prior-art searches, and export DOCX disclosures + SVG figures immediately.
- **Bilingual Global Workbench (`EN / 中文`)**: Instant language toggle in the desktop client and website for global R&D teams and Chinese patent workflows alike.
- **Air-Gapped Ollama + Global Model Presets**: Built-in 1-click presets for **Ollama (`localhost:11434`, zero API key, 100% offline)**, **OpenAI (`gpt-4.1`)**, **Anthropic (`claude-sonnet-4`)**, **OpenRouter**, **DeepSeek**, **Zhipu GLM**, **Kimi**, and **Alibaba Qwen**.
- **24/7 Self-Serve Pro Licensing**: Instant `PGPRO1` multi-device key issuance via Creem ($19/mo or $149/yr) alongside full backward compatibility with enterprise `PG1.` Ed25519 offline device licenses.

## Desktop Workbench Preview

[Explore the bilingual interactive workbench illustration](https://patentgrow.meloza.app/#workbench) or [try the live web demo](https://patentgrow.meloza.app/web-demo/).

## High-Intent Patent Engineering & Comparison Guides
- [Git commits to invention evidence (EN / 中文)](https://patentgrow.meloza.app/git-invention-evidence-guide.html)
- [Local-First Solve Intelligence, Rowan Patents & Specifio Alternative ($19/mo vs $450+/mo)](https://patentgrow.meloza.app/solve-intelligence-rowan-specifio-alternative.html)
- [USPTO Provisional Patent & Software Invention Disclosure Workbench for Founders & CTOs](https://patentgrow.meloza.app/uspto-provisional-patent-application-software-developers.html)
- [Keyless Google Patents Prior-Art Search & Technical Feature Comparison Matrix Tool](https://patentgrow.meloza.app/prior-art-claim-chart-feature-matrix-generator.html)
- [100% Air-Gapped Local Ollama Patent Disclosure & R&D Mining Client](https://patentgrow.meloza.app/ollama-airgapped-patent-copilot.html)
- [Lightweight Local-First PatSnap & Questel Orbit Alternative for R&D Teams](https://patentgrow.meloza.app/patsnap-orbit-prior-art-search-alternative.html)
- [Invention Disclosure Form (IDF) & 7-Chapter DOCX Generator from Source Code](https://patentgrow.meloza.app/invention-disclosure-template-docx-generator.html)
- [Offline AI Patent Drawing & Block Diagram Generator (Draw.io + SVG)](https://patentgrow.meloza.app/patent-drawing-generator-drawio-svg.html)
- [专精特新企业与高校课题组本地专利挖掘及七章交底书生成软件](https://patentgrow.meloza.app/gaoxiao-zhuanjingtexin-zhuanli-wajue-gongju.html)
- [专利技术交底书 AI 自动生成与本地代码挖掘软件（七章标准 Word 导出）](https://patentgrow.meloza.app/zhuanli-jiaodishu-ai-shengcheng.html)
