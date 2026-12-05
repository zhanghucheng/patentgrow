# 🛡️ PatentGrow v0.5.0 — Local-First R&D Invention Disclosure & Prior-Art Workbench

Turn local source code, engineering specs, and lab reports into structured **patentable invention candidates (`PAT-*`)**, **keyless Google Patents & prior-art comparison matrices**, **attorney-ready 7-chapter `.docx` technical disclosures**, and **editable offline `.drawio` / `.svg` patent figures** — without uploading unpublished trade secrets to $300+/mo cloud legal SaaS.

- **Website (EN / 中文)**: [https://patentgrow.meloza.app](https://patentgrow.meloza.app)
- **Zero-Install Live Web Workbench**: [https://patentgrow.meloza.app/web-demo/index.html](https://patentgrow.meloza.app/web-demo/index.html)

## Install PatentGrow v0.5.0 (macOS & Windows)

- **Homebrew Cask (macOS 11.0+)**:
  ```bash
  brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow
  brew install --cask patentgrow
  ```
- **macOS Apple Silicon (`.dmg`)**: [PatentGrow-0.5.0-macOS-arm64.dmg](https://github.com/zhanghucheng/patentgrow/releases/download/v0.5.0/PatentGrow-0.5.0-macOS-arm64.dmg)
- **macOS Intel (`.dmg`)**: [PatentGrow-0.5.0-macOS-x64.dmg](https://github.com/zhanghucheng/patentgrow/releases/download/v0.5.0/PatentGrow-0.5.0-macOS-x64.dmg)
- **Windows x64 Installer (`.exe`, Windows 10/11)**: [PatentGrow-0.5.0-Windows-x64-setup.exe](https://github.com/zhanghucheng/patentgrow/releases/download/v0.5.0/PatentGrow-0.5.0-Windows-x64-setup.exe)
- **Windows x64 MSI (`.msi`)**: [PatentGrow-0.5.0-Windows-x64.msi](https://github.com/zhanghucheng/patentgrow/releases/download/v0.5.0/PatentGrow-0.5.0-Windows-x64.msi)

## Open-Source CLI Helper: R&D Patentability & Evidence Auditor

Want a quick zero-dependency terminal check before opening the full desktop client? Run [`examples/audit_patent_readiness.mjs`](examples/audit_patent_readiness.mjs) (MIT licensed, zero network calls) on any local repo:

```bash
node examples/audit_patent_readiness.mjs /path/to/your/repo
```

## What's New in v0.5.0
- **Open-Box Free Community Edition**: Zero activation gate on launch — explore the interactive Demo Vault, run 1 active local R&D project, execute prior-art searches, and export DOCX disclosures + SVG figures immediately.
- **Bilingual Global Workbench (`EN / 中文`)**: Instant language toggle in the desktop client and website for global R&D teams and Chinese patent workflows alike.
- **Air-Gapped Ollama + Global Model Presets**: Built-in 1-click presets for **Ollama (`localhost:11434`, zero API key, 100% offline)**, **OpenAI (`gpt-4.1`)**, **Anthropic (`claude-sonnet-4`)**, **OpenRouter**, **DeepSeek**, **Zhipu GLM**, **Kimi**, and **Alibaba Qwen**.
- **24/7 Self-Serve Pro Licensing**: Instant `PGPRO1` multi-device key issuance via Creem ($19/mo or $149/yr) alongside full backward compatibility with enterprise `PG1.` Ed25519 offline device licenses.

## Desktop Workbench Preview

![PatentGrow v0.5.0 Live Demo](docs/assets/demo-v0.5.0.gif)

![PatentGrow Invention Mining Workbench](docs/assets/inventions.png)

![PatentGrow 7-Chapter Disclosure Editor](docs/assets/disclosure.png)

![PatentGrow Offline Draw.io & SVG Patent Figure Editor](docs/assets/figures.png)
