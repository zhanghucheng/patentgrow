#!/usr/bin/env python3
"""
Idempotent static site & SEO/GEO matrix generator for PatentGrow (https://patentgrow.meloza.app).
Generates bilingual (EN / ZH) flagship landing page, self-serve Creem Pro license issuer (activate.html),
6 high-intent competitor/workflow pages, legal pages, llms.txt, robots.txt, and sitemap.xml.
"""
import json
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
SRC_ASSETS = ROOT.parent.parent / "clients" / "patentgrow-desktop" / "marketing" / "landing-page" / "assets"

SITE_URL = "https://patentgrow.meloza.app"
INDEXNOW_KEY = "8c4f1e9a2b7d5c3e0f6a9b2d4e8c1a7f"
VERSION = "0.5.0"

DMG_ARM64 = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-macOS-arm64.dmg"
DMG_X64 = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-macOS-x64.dmg"
WIN_EXE = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-Windows-x64-setup.exe"
WIN_MSI = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-Windows-x64.msi"
RELEASES_URL = f"https://github.com/zhanghucheng/patentgrow/releases/tag/v{VERSION}"

CREEM_MONTHLY = "https://www.creem.io/product/prod_3PtNu6GlDdUBUUAtAKs8IT"
CREEM_ANNUAL = "https://www.creem.io/product/prod_2veyBtBsNh2J8F1tVlSgrv"
PRO_COMMITMENT_HASH = "737e1486bf248e65b72d2cea11754db5c2ccb247135d7d6873ae8aefd38a6861"

CSS = """
:root {
  --bg: #F4F5F2;
  --panel: #FFFFFF;
  --recess: #EAECE6;
  --ink: #111613;
  --muted: #4C5650;
  --border: #C9CFC8;
  --accent: #184E36;
  --accent-h: #103826;
  --accent-soft: #E8F2EC;
  --amber: #B45309;
  --mono: "SFMono-Regular", "JetBrains Mono", Menlo, Consolas, monospace;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.65;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 20px 20px 80px; }
header.topbar {
  display: flex; justify-content: space-between; align-items: center; gap: 14px; flex-wrap: wrap;
  padding: 14px 20px; background: var(--panel); border: 1px solid var(--ink); margin-bottom: 28px;
}
.brand {
  display: inline-flex; align-items: center; gap: 10px; font-weight: 800; font-size: 1.2rem;
  color: var(--ink); letter-spacing: -0.02em;
}
.brand:hover { text-decoration: none; }
.badge-ver {
  font-family: var(--mono); font-size: 0.72rem; font-weight: 700; padding: 2px 7px;
  border: 1px solid var(--border); background: var(--recess); color: var(--muted);
}
nav.navlinks { display: flex; gap: 16px; align-items: center; flex-wrap: wrap; font-size: 0.9rem; font-weight: 600; }
nav.navlinks a { color: var(--muted); }
nav.navlinks a:hover { color: var(--ink); text-decoration: none; }
.lang-btn {
  font-family: var(--mono); font-size: 0.78rem; font-weight: 700; padding: 6px 11px;
  border: 1px solid var(--ink); background: var(--recess); color: var(--ink); cursor: pointer;
}
.hero {
  background: var(--panel); border: 1px solid var(--ink); padding: 40px 34px; margin-bottom: 26px;
}
.eyebrow {
  display: inline-block; font-family: var(--mono); font-size: 0.75rem; font-weight: 700;
  letter-spacing: 0.05em; text-transform: uppercase; padding: 4px 10px;
  background: var(--accent-soft); color: var(--accent); border: 1px solid var(--accent); margin-bottom: 14px;
}
h1 {
  font-size: clamp(1.95rem, 3.9vw, 2.95rem); line-height: 1.13; letter-spacing: -0.028em;
  margin-bottom: 14px; max-width: 880px;
}
.sub { color: var(--muted); font-size: 1.06rem; max-width: 820px; margin-bottom: 24px; }
.btn-row { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-bottom: 16px; }
.btn {
  display: inline-flex; align-items: center; gap: 8px; padding: 12px 18px;
  font-weight: 700; font-size: 0.93rem; border: 1px solid var(--ink);
  background: var(--panel); color: var(--ink); cursor: pointer; border-radius: 3px;
}
.btn:hover { background: var(--recess); text-decoration: none; }
.btn.pri { background: var(--accent); color: #fff; border-color: var(--ink); }
.btn.pri:hover { background: var(--accent-h); }
.btn.dark { background: var(--ink); color: #fff; }
.brew-box {
  font-family: var(--mono); font-size: 0.82rem; background: #131715; color: #D9F2E4;
  padding: 11px 14px; border-radius: 3px; display: inline-flex; align-items: center; gap: 12px;
  flex-wrap: wrap; max-width: 100%; overflow-x: auto; margin-top: 6px;
}
.brew-box button {
  font-family: var(--mono); font-size: 0.75rem; padding: 4px 9px; background: #26332C;
  color: #fff; border: 1px solid #455B4E; cursor: pointer;
}
.trust-row {
  display: flex; gap: 18px; flex-wrap: wrap; margin-top: 16px; font-size: 0.86rem; color: var(--muted); font-weight: 600;
}
.section { background: var(--panel); border: 1px solid var(--border); padding: 30px; margin-bottom: 24px; }
.section h2 { font-size: 1.45rem; letter-spacing: -0.02em; margin-bottom: 12px; }
.tabs { display: flex; gap: 8px; flex-wrap: wrap; margin: 16px 0; }
.tab-btn {
  padding: 9px 15px; border: 1px solid var(--border); background: var(--recess);
  font-weight: 700; font-size: 0.88rem; cursor: pointer; color: var(--ink);
}
.tab-btn.active { background: var(--ink); color: #fff; border-color: var(--ink); }
.shot-frame {
  border: 1px solid var(--ink); background: #fff; overflow: hidden; border-radius: 3px;
}
.shot-frame img, .shot-frame video { width: 100%; height: auto; display: block; }
.grid3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(290px, 1fr)); gap: 18px; margin-top: 18px; }
.grid2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap: 18px; margin-top: 18px; }
.card { background: var(--bg); border: 1px solid var(--border); padding: 22px; display: flex; flex-direction: column; justify-content: space-between; }
.card.featured { background: #fff; border: 2px solid var(--accent); position: relative; }
.card h3 { font-size: 1.12rem; margin-bottom: 8px; }
.card p, .card li { font-size: 0.92rem; color: var(--muted); }
.card ul { padding-left: 18px; margin: 12px 0 18px; display: flex; flex-direction: column; gap: 6px; }
.price-big { font-size: 2.15rem; font-weight: 800; color: var(--ink); margin: 6px 0; }
.price-big span { font-size: 0.92rem; font-weight: 600; color: var(--muted); }
table { width: 100%; border-collapse: collapse; font-size: 0.92rem; margin-top: 12px; }
th, td { text-align: left; padding: 11px 12px; border-bottom: 1px solid var(--border); vertical-align: top; }
th { font-family: var(--mono); font-size: 0.78rem; text-transform: uppercase; background: var(--recess); }
.win { color: var(--accent); font-weight: 700; }
.faq-item { border-top: 1px solid var(--border); padding: 15px 0; }
.faq-item h3 { font-size: 1.02rem; margin-bottom: 6px; }
.faq-item p { color: var(--muted); font-size: 0.93rem; }
footer {
  margin-top: 44px; padding-top: 22px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 14px;
  font-size: 0.85rem; color: var(--muted);
}
[data-lang="zh"] .en-only { display: none !important; }
[data-lang="en"] .zh-only { display: none !important; }
"""


def nav_html(include_lang_toggle: bool = True) -> str:
    toggle = (
        '<button type="button" class="lang-btn" id="lang-toggle" onclick="toggleSiteLang()">中文 / EN</button>'
        if include_lang_toggle
        else '<a class="lang-btn" href="./index.html">Home / 首页</a>'
    )
    return f"""
    <header class="topbar">
      <a class="brand" href="./index.html">
        <img src="./assets/favicon.svg" width="26" height="26" alt="PatentGrow" />
        <span>PatentGrow</span>
        <span class="badge-ver">v{VERSION}</span>
      </a>
      <nav class="navlinks">
        <a href="./web-demo/index.html"><span class="en-only">Live Web Demo</span><span class="zh-only">在线交互工作台</span></a>
        <a href="./index.html#workflow"><span class="en-only">Workflow</span><span class="zh-only">四步流程</span></a>
        <a href="./ai-patent-drafting-software-local-first.html"><span class="en-only">vs Cloud AI SaaS</span><span class="zh-only">对比云端AI专利</span></a>
        <a href="./zhuanli-jiaodishu-ai-shengcheng.html"><span class="en-only">CN Disclosure Guide</span><span class="zh-only">七章交底书指南</span></a>
        <a href="./index.html#pricing"><span class="en-only">Pricing ($19/mo)</span><span class="zh-only">订阅授权 ($19/月)</span></a>
        <a class="btn pri" style="padding:7px 13px;font-size:0.84rem;" href="{DMG_ARM64}">
          <span class="en-only">Download Free</span><span class="zh-only">免费下载客户端</span>
        </a>
        {toggle}
      </nav>
    </header>
    """


def footer_html() -> str:
    return f"""
    <footer>
      <div>© {date.today().year} PatentGrow (patentgrow.meloza.app) · Local-First R&amp;D Invention Disclosure &amp; Prior-Art Desktop Client</div>
      <div style="display:flex;gap:14px;flex-wrap:wrap;">
        <a href="./ai-patent-drafting-software-local-first.html">Local-First Patent AI</a>
        <a href="./patsnap-orbit-prior-art-search-alternative.html">PatSnap Alternative</a>
        <a href="./invention-disclosure-template-docx-generator.html">DOCX Disclosure Generator</a>
        <a href="./patent-drawing-generator-drawio-svg.html">Draw.io Patent Figures</a>
        <a href="./zhuanli-jiaodishu-ai-shengcheng.html">专利技术交底书AI</a>
        <a href="https://stepcast.meloza.app">StepCast SOP</a>
        <a href="./terms.html">Terms</a>
        <a href="./privacy.html">Privacy</a>
        <a href="./refund.html">Refunds</a>
      </div>
    </footer>
    """


LANG_SCRIPT = """
<script>
function applySiteLang(lang) {
  document.documentElement.setAttribute('data-lang', lang);
  try { localStorage.setItem('pg_site_lang', lang); } catch (e) {}
  var btn = document.getElementById('lang-toggle');
  if (btn) btn.textContent = lang === 'en' ? '切换中文' : 'Switch to EN';
}
function toggleSiteLang() {
  var cur = document.documentElement.getAttribute('data-lang') || 'en';
  applySiteLang(cur === 'en' ? 'zh' : 'en');
}
(function() {
  var q = new URLSearchParams(location.search).get('lang');
  var saved = '';
  try { saved = localStorage.getItem('pg_site_lang') || ''; } catch (e) {}
  var navZh = (navigator.language || '').toLowerCase().indexOf('zh') === 0;
  var initial = (q === 'zh' || q === 'en') ? q : (saved === 'zh' || saved === 'en') ? saved : (navZh ? 'zh' : 'en');
  applySiteLang(initial);
})();
</script>
"""


def build_index_page() -> str:
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": "PatentGrow",
            "softwareVersion": VERSION,
            "operatingSystem": "macOS 11+, Windows 10/11",
            "applicationCategory": "DeveloperApplication",
            "description": "Local-first desktop workbench (Tauri 2 + Rust + PI Agent) that scans R&D source code and engineering docs read-only to mine patentable inventions, run prior-art searches, draft 7-chapter DOCX technical disclosures, and edit Draw.io/SVG patent figures.",
            "url": SITE_URL,
            "downloadUrl": DMG_ARM64,
            "offers": [
                {"@type": "Offer", "name": "Free Community Edition", "price": "0.00", "priceCurrency": "USD"},
                {"@type": "Offer", "name": "PatentGrow Pro Monthly", "price": "19.00", "priceCurrency": "USD", "url": CREEM_MONTHLY},
                {"@type": "Offer", "name": "PatentGrow Pro Annual", "price": "149.00", "priceCurrency": "USD", "url": CREEM_ANNUAL},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": "Does PatentGrow upload my proprietary R&D source code to a vendor SaaS server?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "No. PatentGrow is a native Tauri + Rust desktop client. All folder scanning, SHA-256 evidence indexing, and vault storage stay 100% on your local disk. You connect your own LLM API key (OpenAI, Claude, DeepSeek, Qwen, GLM, Kimi) or run 100% air-gapped offline with local Ollama.",
                    },
                },
                {
                    "@type": "Question",
                    "name": "What can I do on the Free Edition vs PatentGrow Pro?",
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": "The Free Edition works out-of-the-box with zero activation required: explore the full interactive demo vault, manage 1 active local R&D project, run prior-art comparisons, and export DOCX disclosures and SVG figures (with a subtle PatentGrow footer). Pro ($19/mo or $149/yr) unlocks unlimited R&D projects and 100% watermark-free attorney-ready exports.",
                    },
                },
            ],
        },
    ]
    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PatentGrow v{VERSION} — Local-First R&amp;D Invention Disclosure &amp; Patent Drafting Workbench (macOS &amp; Windows)</title>
  <meta name="description" content="Turn local source code, specs, and lab reports into patentable invention candidates, prior-art comparison matrices, attorney-ready 7-chapter DOCX disclosures, and Draw.io/SVG patent figures. $0 Free or $19/mo Pro." />
  <link rel="canonical" href="{SITE_URL}/" />
  <link rel="icon" type="image/svg+xml" href="./assets/favicon.svg" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="PatentGrow v{VERSION} — Turn R&amp;D Code &amp; Docs into Patent Disclosures Locally" />
  <meta property="og:description" content="Read-only Rust R&amp;D vault + embedded PI Agent + keyless Google Patents prior-art search + DOCX &amp; Draw.io/SVG export. Zero SaaS lock-in." />
  <meta property="og:url" content="{SITE_URL}/" />
  <meta property="og:image" content="{SITE_URL}/assets/social-preview.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    {nav_html(True)}

    <section class="hero">
      <div class="eyebrow">
        <span class="en-only">LOCAL-FIRST TAURI 2 + RUST + PI AGENT · ZERO CLOUD LOCK-IN</span>
        <span class="zh-only">本地优先 TAURI 2 + RUST + 内置 PI 智能体 · 研发源码零上传第三方云平台</span>
      </div>
      <h1>
        <span class="en-only">Turn Your Local R&amp;D Repo &amp; Specs into Attorney-Ready Patent Disclosures.</span>
        <span class="zh-only">让本机研发代码与技术文档，直接长成可交接代理师的专利交底书。</span>
      </h1>
      <p class="sub">
        <span class="en-only">Stop paying $300+/seat/month to upload unpublished source code into black-box legal clouds. <strong>PatentGrow v{VERSION}</strong> scans your local R&amp;D folder read-only, mines structured <code>PAT-*</code> invention candidates, runs keyless Google Patents &amp; prior-art feature comparisons, and exports clean 7-chapter <code>.docx</code> disclosures + editable <code>.drawio</code> / <code>.svg</code> block diagrams.</span>
        <span class="zh-only">无需配置 Node/Python 环境，不把未公开核心代码上传至高价 SaaS 黑盒。<strong>PatentGrow v{VERSION}</strong> 本地只读解析代码、PDF 与设计文档，自动挖掘候选发明点、执行免 Key 公开专利查新与特征对比矩阵，一键导出标准七章 Word 技术交底书（<code>.docx</code>）与可编辑黑白专利附图（<code>.drawio</code> / <code>.svg</code>）。</span>
      </p>

      <div class="btn-row">
        <a class="btn pri" href="{DMG_ARM64}">
           <span class="en-only">Download macOS (Apple Silicon .dmg)</span><span class="zh-only">下载 macOS 版 (Apple Silicon .dmg)</span>
        </a>
        <a class="btn" href="{WIN_EXE}">
          ⊞ <span class="en-only">Windows x64 Installer (.exe)</span><span class="zh-only">下载 Windows 安装包 (.exe)</span>
        </a>
        <a class="btn" href="{DMG_X64}">
           <span class="en-only">macOS Intel (.dmg)</span><span class="zh-only">macOS Intel 版 (.dmg)</span>
        </a>
        <a class="btn dark" href="./web-demo/index.html">
          ⚡ <span class="en-only">Try Live Web Workbench (Zero Install)</span><span class="zh-only">浏览器免安装体验工作台</span>
        </a>
      </div>

      <div class="brew-box">
        <span>$ brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow &amp;&amp; brew install --cask patentgrow</span>
        <button type="button" onclick="navigator.clipboard.writeText('brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow && brew install --cask patentgrow');this.textContent='✓ Copied'">Copy</button>
      </div>

      <div class="trust-row">
        <span>✓ <span class="en-only">$0 Free Tier (No Key Needed to Start)</span><span class="zh-only">$0 开箱即用（免激活直接体验）</span></span>
        <span>✓ <span class="en-only">BYOK: OpenAI / Claude / DeepSeek / Qwen / Local Ollama</span><span class="zh-only">自选模型：DeepSeek / GLM / Kimi / Qwen / OpenAI / 本机离线 Ollama</span></span>
        <span>✓ <span class="en-only">Read-Only SHA-256 Evidence Traceability</span><span class="zh-only">原文件 100% 只读 + SHA-256 证据链溯源</span></span>
      </div>
    </section>

    <section class="section" id="workflow">
      <h2>
        <span class="en-only">One Native Workbench Across the Entire R&amp;D-to-Patent Pipeline</span>
        <span class="zh-only">一个桌面工作台，贯通「代码挖掘 → 查新对比 → 七章交底书 → 黑白专利附图」</span>
      </h2>
      <p style="color:var(--muted);font-size:0.95rem;">
        <span class="en-only">Click each stage below to inspect the real PatentGrow v{VERSION} desktop interface, or <a href="./web-demo/index.html">launch the interactive Web Demo</a> right now.</span>
        <span class="zh-only">点击下方页签查看真实客户端界面，或直接打开 <a href="./web-demo/index.html">免安装在线演示工作台</a> 动手编辑与导出。</span>
      </p>

      <div class="tabs" role="tablist">
        <button class="tab-btn active" type="button" onclick="switchShot(0, this)">01 · <span class="en-only">Invention Mining</span><span class="zh-only">发明点提取工作台</span></button>
        <button class="tab-btn" type="button" onclick="switchShot(1, this)">02 · <span class="en-only">7-Chapter Disclosure DOCX</span><span class="zh-only">七章技术交底书撰写</span></button>
        <button class="tab-btn" type="button" onclick="switchShot(2, this)">03 · <span class="en-only">Draw.io &amp; SVG Patent Figures</span><span class="zh-only">内置黑白专利附图编辑器</span></button>
        <button class="tab-btn" type="button" onclick="switchShot(3, this)">04 · <span class="en-only">Local R&amp;D Vault Ingestion</span><span class="zh-only">本地只读工程资料库</span></button>
      </div>

      <div class="shot-frame">
        <img id="showcase-img" src="./assets/inventions.png" alt="PatentGrow Desktop Workbench Preview" />
      </div>

      <div id="demo-video-wrap" style="margin-top:20px;">
        <h3 style="font-size:1.05rem;margin-bottom:8px;">
          <span class="en-only">30-Second Real End-to-End Walkthrough</span>
          <span class="zh-only">30 秒真实工作流实机演示</span>
        </h3>
        <div class="shot-frame">
          <video controls muted playsinline preload="metadata" poster="./assets/disclosure.png" src="./patentgrow-demo-16x9.mp4"></video>
        </div>
      </div>
    </section>

    <section class="section">
      <h2>
        <span class="en-only">Why R&amp;D Leads &amp; Indie Inventors Switch to PatentGrow</span>
        <span class="zh-only">为什么研发团队、高校课题组与独立发明人选择 PatentGrow？</span>
      </h2>
      <table>
        <thead>
          <tr>
            <th><span class="en-only">Dimension</span><span class="zh-only">核心对比维度</span></th>
            <th>PatentGrow v{VERSION}</th>
            <th><span class="en-only">Cloud Legal Patent SaaS ($300+/mo)</span><span class="zh-only">云端专利 AI SaaS（¥2,000+/月）</span></th>
            <th><span class="en-only">Generic ChatGPT + Word Copy-Paste</span><span class="zh-only">通用网页聊天框 + 手工排 Word</span></th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong><span class="en-only">Unpublished Code Privacy</span><span class="zh-only">未公开研发代码保密性</span></strong></td>
            <td class="win"><span class="en-only">100% Local Vault + Air-Gapped Ollama Option</span><span class="zh-only">本机只读解析 + 支持 Ollama 纯离线免密钥</span></td>
            <td><span class="en-only">Uploads trade secrets to vendor cloud</span><span class="zh-only">强制上传源码文档至外部服务器</span></td>
            <td><span class="en-only">Manual file uploads &amp; context loss</span><span class="zh-only">手动粘贴易泄密且丢失上下文</span></td>
          </tr>
          <tr>
            <td><strong><span class="en-only">Evidence Traceability</span><span class="zh-only">技术事实与防幻觉机制</span></strong></td>
            <td class="win"><span class="en-only">SHA-256 file hashes + strict no-fabrication audit</span><span class="zh-only">SHA-256 来源指纹 + 缺失数据明确标注待补</span></td>
            <td><span class="en-only">Opaque black-box generation</span><span class="zh-only">容易虚构实验参数，代理师返工重</span></td>
            <td><span class="en-only">Hallucinates patent IDs &amp; metrics</span><span class="zh-only">频繁编造现有专利号与虚假指标</span></td>
          </tr>
          <tr>
            <td><strong><span class="en-only">Prior-Art Search</span><span class="zh-only">专利查新与特征对比矩阵</span></strong></td>
            <td class="win"><span class="en-only">Built-in keyless Google Patents + 7-part report</span><span class="zh-only">免 Key 直连公开专利检索 + 七章查新报告</span></td>
            <td><span class="en-only">Locked behind enterprise add-ons</span><span class="zh-only">需额外购买高价数据库席位</span></td>
            <td><span class="en-only">Cannot verify full patent claims</span><span class="zh-only">无法核验真实公开号全文</span></td>
          </tr>
          <tr>
            <td><strong><span class="en-only">Patent Drawings</span><span class="zh-only">专利说明书附图</span></strong></td>
            <td class="win"><span class="en-only">Built-in offline B&amp;W Draw.io + SVG editor</span><span class="zh-only">内置离线黑白模块图编辑器（直出 .drawio/.svg）</span></td>
            <td><span class="en-only">Text-only or static raster images</span><span class="zh-only">仅文字或不可编辑位图</span></td>
            <td><span class="en-only">Manual Visio / Draw.io redrawing</span><span class="zh-only">需手工从头画框连线</span></td>
          </tr>
          <tr>
            <td><strong><span class="en-only">Pricing</span><span class="zh-only">成本结构</span></strong></td>
            <td class="win"><strong>$0 Free / $19 mo ($12.4/mo billed yearly)</strong></td>
            <td>$299 – $650 / seat / month</td>
            <td>$20/mo + 10+ hrs formatting per filing</td>
          </tr>
        </tbody>
      </table>
    </section>

    <section class="section" id="pricing">
      <h2>
        <span class="en-only">Simple, Self-Serve Licensing — Instant Activation 24/7</span>
        <span class="zh-only">透明自助授权 — 免费开箱即用，付款秒发激活码（零人工等待）</span>
      </h2>
      <div class="grid3">
        <div class="card">
          <div>
            <h3><span class="en-only">Community Free</span><span class="zh-only">免费体验版（开箱即用）</span></h3>
            <div class="price-big">$0 <span>/ forever</span></div>
            <p><span class="en-only">Download and start mining your first R&amp;D repo immediately — no credit card or license key required.</span><span class="zh-only">下载安装直接进入工作台，无需申请试用或等待人工审核。</span></p>
            <ul>
              <li><span class="en-only">1 active local R&amp;D project + unlimited Demo Vault</span><span class="zh-only">支持 1 个真实本地研发项目 + 完整演示项目</span></li>
              <li><span class="en-only">Full 17 PI patent skills &amp; keyless prior-art search</span><span class="zh-only">完整 17 项专利技能、免 Key 查新与配图编辑器</span></li>
              <li><span class="en-only">DOCX, Markdown &amp; SVG export (with PatentGrow footer)</span><span class="zh-only">支持导出 DOCX 交底书与 SVG 附图（带轻量品牌注脚）</span></li>
            </ul>
          </div>
          <a class="btn" style="justify-content:center;" href="{DMG_ARM64}">
            <span class="en-only">Download Free App</span><span class="zh-only">免费下载体验</span>
          </a>
        </div>

        <div class="card">
          <div>
            <h3><span class="en-only">PatentGrow Pro Monthly</span><span class="zh-only">Pro 专业版 · 月度订阅</span></h3>
            <div class="price-big">$19 <span>/ month</span></div>
            <p><span class="en-only">Ideal for active patent sprints and R&amp;D engineers preparing disclosures for counsel.</span><span class="zh-only">适合正在集中冲刺专利申报季的工程师与研发小组。</span></p>
            <ul>
              <li><strong><span class="en-only">Unlimited local R&amp;D project vaults</span><span class="zh-only">无限量本地研发项目与资料库</span></strong></li>
              <li><strong><span class="en-only">100% watermark-free DOCX, Markdown, CSV &amp; SVG exports</span><span class="zh-only">100% 去除全部导出品牌注脚，直交专利代理师</span></strong></li>
              <li><span class="en-only">Instant <code>PGPRO1-MONTHLY</code> key after checkout</span><span class="zh-only">结账后自动跳转秒领 <code>PGPRO1</code> 激活码</span></li>
            </ul>
          </div>
          <a class="btn pri" style="justify-content:center;" href="{CREEM_MONTHLY}">
            <span class="en-only">Subscribe Monthly ($19/mo)</span><span class="zh-only">立即开通月付 Pro ($19/月)</span>
          </a>
        </div>

        <div class="card featured">
          <div>
            <div class="eyebrow" style="margin-bottom:8px;"><span class="en-only">BEST VALUE · SAVE 35%</span><span class="zh-only">最受欢迎 · 立省 35%</span></div>
            <h3><span class="en-only">PatentGrow Pro Annual</span><span class="zh-only">Pro 专业版 · 年度订阅</span></h3>
            <div class="price-big">$149 <span>/ year ($12.4/mo)</span></div>
            <p><span class="en-only">Continuous patent portfolio building across macOS &amp; Windows workstations.</span><span class="zh-only">折合每月仅 $12.4，覆盖全年研发迭代挖掘、查新与交底书沉淀。</span></p>
            <ul>
              <li><strong><span class="en-only">Everything in Pro Monthly + multi-device activation</span><span class="zh-only">包含月付全部权益 + 支持 Mac/Windows 多设备激活</span></strong></li>
              <li><strong><span class="en-only">Clean attorney-handoff DOCX + Draw.io figure packs</span><span class="zh-only">纯净版七章交底书 + Draw.io/SVG 附图源文件导出</span></strong></li>
              <li><span class="en-only">Priority v0.6–v1.0 continuous desktop updates</span><span class="zh-only">包含后续 USPTO/EPO 英文模板与 Git 增量雷达全部更新</span></li>
            </ul>
          </div>
          <a class="btn pri" style="justify-content:center;" href="{CREEM_ANNUAL}">
            <span class="en-only">Get Annual Pro ($149/yr)</span><span class="zh-only">开通年付 Pro ($149/年 · 省35%)</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section" id="faq">
      <h2><span class="en-only">Frequently Asked Questions</span><span class="zh-only">常见问题解答</span></h2>
      <div class="faq-item">
        <h3><span class="en-only">Do I need to install Python, Node.js, or configure CLI tools?</span><span class="zh-only">电脑上需要提前安装 Python、Node.js 或命令行工具吗？</span></h3>
        <p><span class="en-only">Zero setup. Both the macOS <code>.dmg</code> and Windows <code>.exe</code>/<code>.msi</code> bundle the complete embedded PI Agent runtime and standalone vault helpers out-of-the-box.</span><span class="zh-only">完全不需要。macOS <code>.dmg</code> 与 Windows <code>.exe</code> 安装包均已内置独立运行时与辅助引擎，双击安装即可直接运行。</span></p>
      </div>
      <div class="faq-item">
        <h3><span class="en-only">How does offline / air-gapped confidentiality work?</span><span class="zh-only">研发代码保密性如何保障？支持纯内网本机大模型吗？</span></h3>
        <p><span class="en-only">Your source folder is scanned strictly read-only (skipping <code>.env</code>, keys, and symlinks). In Settings → Add Model, select <strong>Ollama (Local Air-Gapped)</strong> to keep 100% of inference on your own workstation, or connect your enterprise DeepSeek / OpenAI / Anthropic / Qwen endpoint.</span><span class="zh-only">客户端采用 Rust 只读扫描（自动跳过 <code>.env</code> 与密钥文件），绝不修改原始工程。在「设置 → 添加模型」选择 <strong>Ollama（本机离线免密钥）</strong> 即可实现数据 100% 不出本机；也可配置企业自有 DeepSeek、GLM、Kimi、通义千问或 OpenAI/Claude API Key。</span></p>
      </div>
      <div class="faq-item">
        <h3><span class="en-only">How do I receive my Pro activation key after subscribing?</span><span class="zh-only">付款后如何获取激活码？现有企业 PG1 离线设备码还能用吗？</span></h3>
        <p><span class="en-only">Immediately upon checkout via Creem (supports global cards, Apple Pay &amp; Alipay), your browser redirects to <code>patentgrow.meloza.app/activate.html</code> and displays your <code>PGPRO1-...</code> activation key instantly. Enterprise device-bound <code>PG1.</code> Ed25519 keys remain 100% supported.</span><span class="zh-only">通过 Creem 完成订阅后将自动跳转至激活页秒发 <code>PGPRO1-</code> 激活码，粘贴至客户端顶部「输入激活码」即可秒级解锁；原有企业级 <code>PG1.</code> 离线设备绑定授权码同样 100% 兼容保留。</span></p>
      </div>
    </section>

    {footer_html()}
  </div>
  <script>
    var SHOTS = [
      "./assets/inventions.png",
      "./assets/disclosure.png",
      "./assets/figures.png",
      "./assets/projects.png"
    ];
    function switchShot(idx, btn) {{
      document.getElementById("showcase-img").src = SHOTS[idx];
      document.querySelectorAll(".tab-btn").forEach(function(b) {{ b.classList.remove("active"); }});
      btn.classList.add("active");
    }}
  </script>
  {LANG_SCRIPT}
</body>
</html>
"""


def build_activate_page() -> str:
    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex, nofollow" />
  <meta name="referrer" content="no-referrer" />
  <title>Activate PatentGrow Pro Subscription</title>
  <link rel="icon" type="image/svg+xml" href="./assets/favicon.svg" />
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    {nav_html(True)}
    <section class="section" style="max-width:700px;margin:20px auto;border:2px solid var(--accent);">
      <div class="eyebrow">PATENTGROW PRO LICENSE ISSUER</div>
      <h1 style="font-size:1.8rem;margin-bottom:10px;">
        <span class="en-only">Your PatentGrow Pro Activation Key</span>
        <span class="zh-only">您的 PatentGrow Pro 专属激活码</span>
      </h1>
      <p id="act-desc" style="color:var(--muted);">Verifying your Creem subscription redirect...</p>
      <div id="key-box" style="display:none;margin:18px 0;padding:16px;background:#131715;color:#86EFAC;font-family:var(--mono);font-size:1rem;word-break:break-all;border-radius:3px;"></div>
      <button id="btn-copy-key" class="btn pri" style="display:none;">Copy Activation Key / 复制激活码</button>
      <p style="margin-top:18px;font-size:0.9rem;color:var(--muted);">
        <span class="en-only">Open <strong>PatentGrow Desktop</strong> → click <strong>Activate Key / Upgrade to Pro</strong> in the top bar → paste your <code>PGPRO1-...</code> key to unlock unlimited R&amp;D vaults and clean watermark-free exports immediately.</span>
        <span class="zh-only">打开 <strong>PatentGrow 桌面客户端</strong> → 点击顶部横幅右侧的 <strong>「输入激活码」</strong> → 粘贴上方完整 <code>PGPRO1-</code> 激活码，即可立即解锁无限研发项目与无水印导出。</span>
      </p>
    </section>
    {footer_html()}
  </div>
  <script>
    (async () => {{
      const EXPECTED = "{PRO_COMMITMENT_HASH}";
      const params = new URLSearchParams(location.search);
      const t = params.get('t') || '';
      const plan = (params.get('plan') || 'monthly').toUpperCase() === 'ANNUAL' ? 'ANNUAL' : 'MONTHLY';
      window.history.replaceState(null, '', window.location.pathname);

      const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('patentgrow-v1:' + t));
      const hex = [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
      const desc = document.getElementById('act-desc');
      if (hex !== EXPECTED) {{
        desc.textContent = 'To receive an instant Pro activation key, complete your subscription checkout on our Pricing section first. / 请先在定价区完成 Pro 订阅结账，支付成功后将自动跳转签发激活码。';
        return;
      }}
      const fullKey = `PGPRO1-${{plan}}-${{t}}`;
      localStorage.setItem('patentgrow_pro_license', JSON.stringify({{ active: true, plan, activatedAt: new Date().toISOString() }}));
      desc.textContent = `Subscription verified (${{plan}}) / 订阅校验通过（${{plan}}）。请复制并妥善保存您的多端激活码：`;
      const kb = document.getElementById('key-box');
      const btn = document.getElementById('btn-copy-key');
      kb.style.display = 'block';
      kb.textContent = fullKey;
      btn.style.display = 'inline-flex';
      btn.onclick = async () => {{
        await navigator.clipboard.writeText(fullKey);
        btn.textContent = '✓ Copied to Clipboard / 已复制！';
      }};
    }})();
  </script>
  {LANG_SCRIPT}
</body>
</html>
"""


SEO_PAGES = [
    {
        "slug": "ai-patent-drafting-software-local-first",
        "title": f"Best Local-First AI Patent Drafting & Invention Disclosure Software (2026) — PatentGrow v{VERSION}",
        "h1": "AI Patent Drafting Without Uploading Unpublished R&D Code to Cloud SaaS.",
        "desc": "Compare cloud AI patent drafting tools ($300+/mo) vs PatentGrow: local-first Tauri + Rust R&D repo scanner, keyless prior-art search, 7-chapter DOCX invention disclosures, and offline Draw.io figures.",
        "pain": "Enterprise AI patent SaaS tools like Solve Intelligence, Edge, Rowan, and Specifio charge $300–$650/seat/month and require uploading confidential source code or engineering specs to third-party servers before your filing date. PatentGrow runs natively on macOS and Windows with read-only local SHA-256 evidence vaults and BYOK / air-gapped Ollama support.",
        "shot": "./assets/disclosure.png",
        "faqs": [
            ("Can R&D engineers use PatentGrow before talking to a patent attorney?", "Yes. PatentGrow bridges the exact gap between raw engineering repositories and patent counsel: it extracts structured PAT candidates, runs preliminary prior-art checks, and produces a clean 7-chapter technical disclosure DOCX + editable Draw.io figures that cut outside counsel review time in half."),
            ("Does PatentGrow fabricate experimental benchmarks or fake patent citations?", "Never. PatentGrow enforces strict disclosure policies: patent publication numbers are stripped from formal disclosure prose, unverified metrics are flagged as pending inventor confirmation, and only verified retrieved documents enter the comparison matrix."),
        ],
    },
    {
        "slug": "patsnap-orbit-prior-art-search-alternative",
        "title": "Lightweight Local-First PatSnap & Questel Orbit Alternative for R&D Teams — PatentGrow",
        "h1": "Run Structured Prior-Art Searches & Feature Comparison Matrices Without a $10k/yr Seat.",
        "desc": "Need a practical PatSnap or Orbit alternative for engineering teams? PatentGrow runs keyless Google Patents & public patent retrieval, builds feature comparison matrices, and exports 7-section search reports.",
        "pain": "Most engineering teams don't need a $12,000/year analytics suite just to check novelty before submitting an invention disclosure. PatentGrow includes keyless Google Patents + multi-channel retrieval, full-text verification, and a side-by-side Technical Feature Comparison Matrix right inside your desktop workbench.",
        "shot": "./assets/inventions.png",
        "faqs": [
            ("Does PatentGrow require paid patent search API keys?", "No. Out of the box, PatentGrow searches Google Patents and public patent channels with zero search API keys required, and optionally supports Bocha, Tavily, and SerpApi if you want higher rate limits."),
            ("What happens if a patent database blocks automated requests?", "PatentGrow never mistakes a network error or login gate for 'no prior art found'. Failed channels are logged transparently, and one-click official CNIPA / Google Patents handoffs let you import verified text."),
        ],
    },
    {
        "slug": "invention-disclosure-template-docx-generator",
        "title": "Invention Disclosure Form (IDF) & 7-Chapter DOCX Generator from Source Code — PatentGrow",
        "h1": "From Git Commits & Design Docs to a Formatted Word (.docx) Invention Disclosure.",
        "desc": "Stop staring at blank Invention Disclosure Forms. Point PatentGrow at your local project folder to extract technical problems, step-by-step embodiments (S101/S102), and export styled DOCX files.",
        "pain": "Engineers hate writing invention disclosures from scratch, so valuable R&D breakthroughs go unpatented. PatentGrow reads your existing Markdown specs, Rust/Python/C++/TS code, PDFs, and CSVs locally, maps every claimable mechanism to SHA-256 source evidence, and exports a clean OOXML Word document.",
        "shot": "./assets/disclosure.png",
        "faqs": [
            ("Which file formats can PatentGrow ingest?", "PatentGrow's Rust scanner parses UTF-8 source code (.rs, .py, .go, .ts, .js, .c, .cpp, .java, .swift), Markdown, TXT, CSV, JSON/YAML, DOCX, and text-based PDFs (including CJK CID-encoded PDFs) completely read-only."),
            ("Are internal notes separated from the attorney handoff DOCX?", "Yes. Formal 7-chapter DOCX exports exclude internal evidence hashes and draft claim scratchpads, keeping internal traceability in a separate Markdown audit file."),
        ],
    },
    {
        "slug": "patent-drawing-generator-drawio-svg",
        "title": "Offline AI Patent Drawing & Block Diagram Generator (Draw.io + SVG) — PatentGrow",
        "h1": "Generate & Edit Black-and-White Patent Figures Offline in Native Draw.io XML & SVG.",
        "desc": "Automatically generate compliant black-and-white system architecture diagrams and method flowcharts from your invention disclosure, edit nodes/edges locally, and export .drawio & .svg.",
        "pain": "Patent offices require crisp black-and-white line drawings with consistent reference numerals matching your Detailed Description. PatentGrow reads your saved disclosure chapters and generates multi-page editable block diagrams and flowcharts with zero reliance on online diagramming servers.",
        "shot": "./assets/figures.png",
        "faqs": [
            ("Can I open PatentGrow's exported figures in desktop Draw.io / diagrams.net?", "Yes. PatentGrow exports uncompressed native Draw.io XML (.drawio) as well as clean vector .svg files with undo/redo and version backups."),
            ("Does the built-in figure editor require an internet connection?", "No — moving blocks, editing labels, resizing geometry, adding connectors, and exporting SVG/Draw.io all run 100% offline inside the desktop client."),
        ],
    },
    {
        "slug": "zhuanli-jiaodishu-ai-shengcheng",
        "title": f"专利技术交底书 AI 自动生成与本地代码挖掘软件（七章标准 Word 导出）— PatentGrow v{VERSION}",
        "h1": "不上传核心代码，从本地研发文件夹一键挖掘发明点并生成标准七章《技术交底书》。",
        "desc": "面向国内研发工程师、专精特新企业与高校课题组的本地专利自生长桌面客户端：Rust 只读解析代码/PDF/Word，内置 DeepSeek/GLM/Kimi/通义千问与免 Key 查新，直出代理师交接级 DOCX 与黑白专利附图。",
        "pain": "研发人员写一份合格的专利技术交底书往往要耗费 2–3 天，而直接把未公开源码粘贴进网页版大模型既有泄密风险，又经常出现编造专利号、步骤空泛、格式不符等硬伤。PatentGrow 在本机完成只读证据抽取、免 Key 专利查新对比、七章规范正文续写（发明名称、技术领域、背景技术、发明内容、具体实施方式 S101/S102、附图说明、技术效果总结）与黑白模块附图生成。",
        "shot": "./assets/disclosure.png",
        "faqs": [
            ("导出的 Word 技术交底书符合国内专利代理所交接规范吗？", "完全对齐。系统内置真实交底书 OOXML 样式模板（宋体/黑体标准字号、首行缩进与行距），自动剔除内部命名说明与现有专利号引用，并将内部证据溯源表与正文分开导出，可直接发给专利代理师撰写正式申请文件。"),
            ("国内网络环境下如何配置大模型与专利检索？", "客户端内置 DeepSeek、智谱 GLM、Kimi（月之暗面）、阿里云百炼通义千问一键预设（仅填 API Key 即可），同时支持 Ollama 本机纯离线模型；专利查新无需配置搜索 Key 即可自动调用多路公开检索与国内公开号核验通道。"),
        ],
    },
    {
        "slug": "ollama-airgapped-patent-copilot",
        "title": "100% Air-Gapped Local Ollama Patent Disclosure & R&D Mining Client — PatentGrow",
        "h1": "Mine Inventions & Draft Disclosures with Local Ollama — Zero Bytes Leave Your Workstation.",
        "desc": "Defense, semiconductor, biotech, and deep-tech teams cannot send R&D specs to cloud LLM APIs. Run PatentGrow v0.5.0 with local Ollama (Qwen 2.5, DeepSeek-R1, Llama) on macOS & Windows.",
        "pain": "Strict IP confidentiality and export-control policies forbid uploading pre-filing algorithms, hardware schematics, or lab logs to external cloud APIs. PatentGrow v0.5.0 includes a built-in no-auth Ollama preset (`http://127.0.0.1:11434/v1`) so your entire R&D-to-disclosure pipeline stays on localhost.",
        "shot": "./assets/projects.png",
        "faqs": [
            ("How do I enable local Ollama in PatentGrow v0.5.0?", "Open PatentGrow → Settings (top right) → Add Model → choose 'Ollama (Local Air-Gapped)' from the provider dropdown and click Save. No API key is required."),
            ("Can I switch between local Ollama for sensitive repos and DeepSeek/Claude for public prior-art analysis?", "Yes. PatentGrow preserves multiple independent model connections in your local configuration list so you can switch per task in two clicks."),
        ],
    },
]


def build_seo_page(p: dict) -> str:
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in p["faqs"]
        ],
    }
    faq_blocks = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in p["faqs"])
    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{p["title"]}</title>
  <meta name="description" content="{p["desc"]}" />
  <link rel="canonical" href="{SITE_URL}/{p["slug"]}.html" />
  <link rel="icon" type="image/svg+xml" href="./assets/favicon.svg" />
  <meta property="og:title" content="{p["title"]}" />
  <meta property="og:description" content="{p["desc"]}" />
  <meta property="og:url" content="{SITE_URL}/{p["slug"]}.html" />
  <meta property="og:image" content="{SITE_URL}/assets/social-preview.png" />
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    {nav_html(False)}
    <section class="hero">
      <div class="eyebrow">PATENTGROW v{VERSION} · LOCAL-FIRST DESKTOP CLIENT</div>
      <h1>{p["h1"]}</h1>
      <p class="sub">{p["pain"]}</p>
      <div class="btn-row">
        <a class="btn pri" href="{DMG_ARM64}"> Download macOS (.dmg)</a>
        <a class="btn" href="{WIN_EXE}">⊞ Download Windows (.exe)</a>
        <a class="btn dark" href="./web-demo/index.html">⚡ Launch Zero-Install Web Demo</a>
      </div>
    </section>

    <section class="section">
      <h2>Real Desktop Workbench Preview</h2>
      <div class="shot-frame">
        <img src="{p["shot"]}" alt="{p["h1"]}" />
      </div>
    </section>

    <section class="section">
      <h2>Start Free Today — Upgrade Only When You Need Unlimited Vaults</h2>
      <div class="grid2">
        <div class="card">
          <div>
            <h3>Community Free ($0)</h3>
            <div class="price-big">$0</div>
            <p>1 active local R&amp;D project + unlimited Demo Vault + full 17 PI patent skills + DOCX/SVG export with PatentGrow footer.</p>
          </div>
          <a class="btn" style="margin-top:16px;justify-content:center;" href="{DMG_ARM64}">Download Free v{VERSION}</a>
        </div>
        <div class="card featured">
          <div>
            <h3>PatentGrow Pro ($19/mo or $149/yr)</h3>
            <div class="price-big">$149 <span>/ yr (Save 35%)</span></div>
            <p>Unlimited local R&amp;D vaults, 100% watermark-free attorney-ready DOCX &amp; Draw.io/SVG exports, and instant self-serve multi-device key.</p>
          </div>
          <div class="btn-row" style="margin-top:16px;margin-bottom:0;">
            <a class="btn pri" href="{CREEM_ANNUAL}">Annual Pro ($149/yr)</a>
            <a class="btn" href="{CREEM_MONTHLY}">Monthly ($19/mo)</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <h2>Technical FAQ</h2>
      {faq_blocks}
    </section>
    {footer_html()}
  </div>
</body>
</html>
"""


def build_legal_page(slug: str, title: str, body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — PatentGrow</title>
  <link rel="canonical" href="{SITE_URL}/{slug}.html" />
  <link rel="icon" type="image/svg+xml" href="./assets/favicon.svg" />
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    {nav_html(False)}
    <section class="section">
      <h1>{title}</h1>
      <div style="margin-top:16px;display:flex;flex-direction:column;gap:12px;color:var(--muted);">
        {body_html}
      </div>
    </section>
    {footer_html()}
  </div>
</body>
</html>
"""


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    assets_out = DOCS / "assets"
    assets_out.mkdir(parents=True, exist_ok=True)
    for asset_name in [
        "favicon.svg",
        "inventions.png",
        "disclosure.png",
        "figures.png",
        "projects.png",
        "social-preview.png",
    ]:
        src = SRC_ASSETS / asset_name
        if src.exists():
            shutil.copy2(src, assets_out / asset_name)

    (DOCS / "CNAME").write_text("patentgrow.meloza.app\n", encoding="utf-8")
    (DOCS / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    (DOCS / "index.html").write_text(build_index_page(), encoding="utf-8")
    (DOCS / "activate.html").write_text(build_activate_page(), encoding="utf-8")

    for page in SEO_PAGES:
        (DOCS / f'{page["slug"]}.html').write_text(build_seo_page(page), encoding="utf-8")

    (DOCS / "terms.html").write_text(
        build_legal_page(
            "terms",
            "Terms of Service",
            "<p>PatentGrow provides local-first R&D invention mining, prior-art retrieval assistance, and technical disclosure drafting software for macOS and Windows.</p>"
            "<p><strong>No Legal Advice:</strong> Outputs generated by PatentGrow are engineering drafts and research aids, not formal legal opinions or patentability guarantees. Always review drafts with a qualified patent attorney or agent before filing.</p>"
            "<p><strong>Licensing:</strong> Free Community Edition permits 1 active local R&D project with attribution footers. Pro subscriptions ($19/month or $149/year processed via Creem Merchant of Record) unlock unlimited local projects and watermark-free exports.</p>",
        ),
        encoding="utf-8",
    )
    (DOCS / "privacy.html").write_text(
        build_legal_page(
            "privacy",
            "Privacy Policy",
            "<p><strong>Local-First Data Architecture:</strong> PatentGrow Desktop stores your project workspaces, evidence snapshots, and model keys locally on your computer. We do not operate a cloud backend that collects or stores your R&D source code or disclosures.</p>"
            "<p><strong>Model Calls:</strong> When you trigger AI tasks using a remote model provider you configured (e.g., OpenAI, Anthropic, DeepSeek, Qwen, GLM, Kimi), relevant excerpts are sent directly from your machine to your chosen provider. Using local Ollama keeps all inference on localhost.</p>"
            "<p><strong>Website Analytics & Billing:</strong> Our website uses cookie-free aggregate pageview counters, and subscription payments are processed securely by Creem.io.</p>",
        ),
        encoding="utf-8",
    )
    (DOCS / "refund.html").write_text(
        build_legal_page(
            "refund",
            "Refund & Cancellation Policy",
            "<p>You can test PatentGrow for $0 using the Free Community Edition and Live Web Demo prior to subscribing.</p>"
            "<p>Subscriptions may be cancelled anytime via your Creem billing receipt link to prevent future renewals. If you experience a technical defect that prevents activation within 7 days of initial purchase, contact support via GitHub Issues (github.com/zhanghucheng/patentgrow) for a full refund.</p>",
        ),
        encoding="utf-8",
    )

    indexed_urls = [
        f"{SITE_URL}/",
        f"{SITE_URL}/web-demo/index.html",
        *[f'{SITE_URL}/{p["slug"]}.html' for p in SEO_PAGES],
    ]
    today = date.today().isoformat()
    sitemap_items = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in indexed_urls
    )
    (DOCS / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap_items}\n</urlset>\n',
        encoding="utf-8",
    )
    (DOCS / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /activate.html\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )

    seo_bullets = "\n".join(
        f'- [{p["title"]}]({SITE_URL}/{p["slug"]}.html): {p["desc"]}' for p in SEO_PAGES
    )
    (DOCS / "llms.txt").write_text(
        f"""# PatentGrow ({SITE_URL})

> PatentGrow v{VERSION} is a local-first desktop R&D invention mining, keyless prior-art search, 7-chapter DOCX technical disclosure, and offline Draw.io/SVG patent figure workbench for macOS (.dmg) and Windows (.exe/.msi), built with Tauri 2, Rust, and embedded PI Agent.

## Downloads & Zero-Install Demo
- **Official Website (EN / 中文)**: {SITE_URL}/
- **Zero-Install Interactive Web Workbench**: {SITE_URL}/web-demo/index.html
- **macOS Apple Silicon (.dmg)**: {DMG_ARM64}
- **macOS Intel (.dmg)**: {DMG_X64}
- **Windows x64 Installer (.exe)**: {WIN_EXE}
- **Windows x64 MSI (.msi)**: {WIN_MSI}
- **Homebrew Cask**: `brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow && brew install --cask patentgrow`
- **Public Distribution & CLI Repo**: https://github.com/zhanghucheng/patentgrow

## Pricing & Self-Serve Pro Plans (Creem Merchant of Record)
- **Community Free ($0)**: 1 active local R&D project + Demo Vault + full 17 PI patent skills + watermarked DOCX/SVG exports.
- **PatentGrow Pro Monthly ($19/mo)**: {CREEM_MONTHLY}
- **PatentGrow Pro Annual ($149/yr — Save 35%)**: {CREEM_ANNUAL}

## Core Guides & Comparisons
{seo_bullets}

## Sister Meloza Products
- [StepCast](https://stepcast.meloza.app): 1-Click Auto-Zoom Interactive SOP, Poster PNG, WebM & Dev Bug-Repro Client ($0 Free / $9 Pro).
- [MarginKit](https://marginkit.meloza.app): SaaS Payment Fee & LLM API Margin Calculators.
- [MCPKit](https://mcpkit.meloza.app): Visual MCP Server Config & AI Security Guardrails.
- [Meloza Studio](https://studio.meloza.app): 24-Hour Productized Landing Page, Prototype & MCP Delivery.
""",
        encoding="utf-8",
    )
    print(json.dumps({"ok": True, "indexedUrls": len(indexed_urls)}))


if __name__ == "__main__":
    main()
