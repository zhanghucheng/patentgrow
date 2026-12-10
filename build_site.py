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
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
VERSION = CONFIG["version"]

DMG_ARM64 = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-macOS-arm64.dmg"
DMG_X64 = f"https://github.com/zhanghucheng/patentgrow/releases/download/v{VERSION}/PatentGrow-{VERSION}-macOS-x64.dmg"
WIN_EXE = f"https://github.com/zhanghucheng/patentgrow/releases/tag/v{VERSION}"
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
        <a href="./solve-intelligence-rowan-specifio-alternative.html">Solve Intelligence Alternative</a>
        <a href="./patsnap-orbit-prior-art-search-alternative.html">PatSnap Alternative</a>
        <a href="./uspto-provisional-patent-application-software-developers.html">USPTO Provisional Guide</a>
        <a href="./prior-art-claim-chart-feature-matrix-generator.html">Prior-Art Matrix</a>
        <a href="./invention-disclosure-template-docx-generator.html">DOCX Disclosure Generator</a>
        <a href="./patent-drawing-generator-drawio-svg.html">Draw.io Patent Figures</a>
        <a href="./zhuanli-jiaodishu-ai-shengcheng.html">专利技术交底书AI</a>
        <a href="./gaoxiao-zhuanjingtexin-zhuanli-wajue-gongju.html">专精特新/高校专利挖掘</a>
        <a href="./chatgpt-claude-patent-drafting-confidentiality-risks.html">ChatGPT Patent Privacy Risks</a>
        <a href="./powerpatent-ip-com-patent-disclosure-alternative.html">PowerPatent Alternative</a>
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
    """Render the approved editorial landing page from its maintained template."""
    schema = {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": "PatentGrow", "softwareVersion": VERSION,
        "operatingSystem": "macOS 11+, Windows 10/11",
        "applicationCategory": "DeveloperApplication",
        "description": "Local-first invention mining, prior-art research and patent disclosure drafting.",
        "url": SITE_URL, "downloadUrl": DMG_ARM64,
        "offers": [
            {"@type": "Offer", "name": "Free Edition", "price": "0", "priceCurrency": "USD"},
            {"@type": "Offer", "name": "Pro Monthly", "price": "19", "priceCurrency": "USD", "url": CREEM_MONTHLY},
            {"@type": "Offer", "name": "Pro Annual", "price": "149", "priceCurrency": "USD", "url": CREEM_ANNUAL},
        ],
    }
    page = (ROOT / "templates" / "home.html").read_text(encoding="utf-8")
    for key, value in {
        "VERSION": VERSION, "WIN_URL": RELEASES_URL,
        "CREEM_MONTHLY": CREEM_MONTHLY, "CREEM_ANNUAL": CREEM_ANNUAL,
        "SCHEMA": json.dumps(schema, ensure_ascii=False),
    }.items():
        page = page.replace("{{" + key + "}}", value)
    return page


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
        "title": f"100% Air-Gapped Local Ollama Patent Disclosure & R&D Mining Client — PatentGrow v{VERSION}",
        "h1": "Mine Inventions & Draft Disclosures with Local Ollama — Zero Bytes Leave Your Workstation.",
        "desc": f"Defense, semiconductor, biotech, and deep-tech teams cannot send R&D specs to cloud LLM APIs. Run PatentGrow v{VERSION} with local Ollama (Qwen 2.5, DeepSeek-R1, Llama) on macOS & Windows.",
        "pain": f"Strict IP confidentiality and export-control policies forbid uploading pre-filing algorithms, hardware schematics, or lab logs to external cloud APIs. PatentGrow v{VERSION} includes a built-in no-auth Ollama preset (`http://127.0.0.1:11434/v1`) so your entire R&D-to-disclosure pipeline stays on localhost.",
        "shot": "./assets/projects.png",
        "faqs": [
            (f"How do I enable local Ollama in PatentGrow v{VERSION}?", "Open PatentGrow → Settings (top right) → Add Model → choose 'Ollama (Local Air-Gapped)' from the provider dropdown and click Save. No API key is required."),
            ("Can I switch between local Ollama for sensitive repos and DeepSeek/Claude for public prior-art analysis?", "Yes. PatentGrow preserves multiple independent model connections in your local configuration list so you can switch per task in two clicks."),
        ],
    },
    {
        "slug": "solve-intelligence-rowan-specifio-alternative",
        "title": f"Best Local-First Solve Intelligence, Rowan Patents & Specifio Alternative ($19/mo) — PatentGrow v{VERSION}",
        "h1": "Replace $450/Seat Cloud Patent AI With a Local-First R&D Disclosure Workbench.",
        "desc": f"Compare Solve Intelligence, Rowan Patents, Edge, and Specifio vs PatentGrow v{VERSION}: keep unpublished source code on localhost, run keyless prior-art checks, and export 7-chapter DOCX disclosures + Draw.io figures for $0 Free or $19/mo Pro.",
        "pain": "Cloud patent drafting suites like Solve Intelligence, Rowan Patents, Edge, and Specifio target law firms at $350–$650/seat/month with annual contracts and require uploading pre-filing engineering files to remote servers. PatentGrow runs natively on macOS and Windows with read-only SHA-256 local evidence vaults, air-gapped Ollama or direct BYOK APIs, and $19/mo ($149/yr) self-serve licensing.",
        "shot": "./assets/disclosure.png",
        "faqs": [
            ("How is PatentGrow different from Solve Intelligence or Rowan Patents?", "Solve Intelligence and Rowan are cloud prosecution suites priced for outside law firms ($4,000–$7,500/yr). PatentGrow is built for R&D teams, CTOs, and in-house IP engineers to mine local repositories read-only, audit novelty against Google Patents without paid search keys, and hand outside counsel a clean 7-chapter DOCX + editable Draw.io figures."),
            ("Do I need to book a sales demo or sign an annual enterprise contract?", "Zero sales calls. Download the Free Community Edition (.dmg / .exe / Homebrew) immediately, or unlock unlimited local R&D vaults and watermark-free exports anytime via self-serve Creem checkout ($19/mo or $149/yr)."),
        ],
    },
    {
        "slug": "uspto-provisional-patent-application-software-developers",
        "title": f"USPTO Provisional Patent & Software Invention Disclosure Workbench for Founders & CTOs — PatentGrow v{VERSION}",
        "h1": "Turn Your Startup's Git Repo Into an Attorney-Ready USPTO Provisional Disclosure Before Launch.",
        "desc": f"Shipping an AI, robotics, or systems startup? Use PatentGrow v{VERSION} on macOS & Windows to mine patentable mechanisms from Rust/Python/TS/C++ code, verify prior art, and export 7-section DOCX disclosures + black-and-white figures.",
        "pain": "Founders often publish papers, ship open-source releases, or pitch demo day before securing a priority filing date because drafting an invention disclosure takes weeks. Point PatentGrow at your local repo: its Rust scanner hashes source evidence, isolates claimable system flows (101–106), flags unmeasured bounds as [TBD] instead of hallucinating, and exports structured Word specs + SVG/Draw.io figures in under an hour.",
        "shot": "./assets/figures.png",
        "faqs": [
            ("Can I attach PatentGrow's DOCX and SVG/Draw.io figures to a USPTO provisional preparation package?", "Yes. PatentGrow generates structured 7-section technical disclosures (Field, Background without prior-art admissions, Summary, Brief Description of Drawings, Detailed Embodiments with reference numerals, and Empirical Effects) plus crisp black-and-white line drawings ready for your patent attorney or provisional filing review."),
            ("Does PatentGrow modify or upload my private startup repository?", "Never. The Rust evidence engine opens your project folder strictly read-only, stores SHA-256 snapshots on your local disk, and supports 100% offline Ollama inference."),
        ],
    },
    {
        "slug": "prior-art-claim-chart-feature-matrix-generator",
        "title": f"Keyless Google Patents Prior-Art Search & Technical Feature Comparison Matrix Tool — PatentGrow v{VERSION}",
        "h1": "Build Verified Prior-Art Feature Comparison Matrices Before Paying $5,000 in Legal Fees.",
        "desc": f"Run structured multi-query Google Patents & public patent retrieval, inspect full-text claims, and generate side-by-side feature comparison matrices locally with PatentGrow v{VERSION}.",
        "pain": "Submitting an unvetted invention idea to outside patent counsel often burns thousands of dollars only to hit an obvious prior-art blocker. PatentGrow decomposes your candidate invention into discrete technical features, runs keyless multi-channel patent retrieval, verifies full patent texts, and builds an honest X-vs-Ours comparison matrix with CSV & DOCX export.",
        "shot": "./assets/inventions.png",
        "faqs": [
            ("Does PatentGrow invent fake patent numbers in the comparison matrix?", "No. PatentGrow strictly separates verified retrieved publications from unverified search leads, logs any blocked network channels transparently, and strips prior-art publication numbers from your formal Background Art section to avoid prosecution estoppel."),
            ("Can I export the prior-art matrix for internal IP committee review?", "Yes — export structured CSV tables, Markdown audit trails, and DOCX reports directly from your local workspace."),
        ],
    },
    {
        "slug": "gaoxiao-zhuanjingtexin-zhuanli-wajue-gongju",
        "title": f"专精特新企业与高校课题组本地专利挖掘及七章交底书生成软件（支持离线 Ollama / DeepSeek）— PatentGrow v{VERSION}",
        "h1": "代码与实验数据零上云：专为专精特新研发团队、涉密院所与高校实验室打造的本地专利工程台。",
        "desc": "不把未公开算法、硬件原理图或课题实验表发往外部 SaaS。PatentGrow 桌面客户端支持本机断网 Ollama 与自有 DeepSeek/千问/GLM 密钥，从代码仓一键挖掘高价值发明点并直出国知局七章标准 Word 交底书与黑白附图。",
        "pain": "专精特新申报、高企复审与高校结题往往面临密集发明专利指标，但一线研发博士与工程师既没时间手写几千字交底书，又严禁将涉密源码上传云端专利网站。PatentGrow 采用 Tauri 2 + Rust 本机只读扫描架构，支持物理断网连接本机 Ollama 大模型，自动完成发明点拆分、360/Google Patents 查新比对、宋体/黑体标准七章 `.docx` 交底书生成与可编辑 `.drawio` / `.svg` 附图绘制。",
        "shot": "./assets/projects.png",
        "faqs": [
            ("实验室或涉密内网完全断网时可以使用吗？", "完全支持。在客户端右上角模型设置中选择内置的「Ollama (本机离线)」预设，即可通过 127.0.0.1:11434 调用本机部署的 Qwen 2.5、DeepSeek-R1 等开源模型，实现零外网字节传输的发明点挖掘与交底书撰写；同时企业年度版兼容离线 Ed25519 设备授权码。"),
            ("团队有多名研发人员与多个课题仓库，如何购买授权？", "免费社区版支持单活跃项目全流程体验；升级 PatentGrow Pro 年度版（$149/年，折合每月仅 $12.4，支持支付宝/信用卡通过 Creem 自动结账秒发激活码）即可解锁无限本地研发仓库、多设备团队激活与 100% 纯净无水印 Word/Draw.io 导出。"),
        ],
    },
    {
        "slug": "chatgpt-claude-patent-drafting-confidentiality-risks",
        "title": f"Why Pasting Unpublished Code Into ChatGPT/Claude Risks Patent Novelty — Local Ollama Alternative (PatentGrow v{VERSION})",
        "h1": "Don't Risk Public Disclosure or IP Leakage by Pasting Unpublished Inventions Into Cloud Chatbots.",
        "desc": f"Understand the novelty & confidentiality risks of cloud LLMs for pre-filing invention disclosures, and how PatentGrow v{VERSION} runs 100% locally with Ollama + Rust SHA-256 evidence hashing.",
        "pain": "Many engineers copy unpublished algorithms, system architectures, or experimental benchmarks into consumer ChatGPT/Claude web chats to draft patent disclosures — risking corporate IP policy violations, third-party retention, and hallucinated prior-art citations. PatentGrow keeps your source files strictly local with read-only Rust scanning and built-in localhost Ollama support.",
        "shot": "./assets/projects.png",
        "faqs": [
            ("Can pasting an unpublished invention into a public AI chatbot hurt patentability?", "Using consumer cloud chat tools without zero-retention enterprise agreements can violate corporate NDA/IP policies and create confidentiality disputes before your priority filing date. Running a local desktop client with Ollama (`127.0.0.1:11434`) ensures zero bytes of unpublished R&D data leave your machine."),
            ("Does PatentGrow still give me structured 7-chapter DOCX disclosures and patent figures offline?", "Yes. PatentGrow v0.6.0 orchestrates 17 specialized patent skills over local Ollama or your own zero-retention API endpoint, exporting attorney-ready 7-chapter OOXML `.docx` files and editable `.drawio` / `.svg` black-and-white drawings."),
        ],
    },
    {
        "slug": "powerpatent-ip-com-patent-disclosure-alternative",
        "title": f"Local-First PowerPatent & IP.com Invention Disclosure Alternative ($0 Free / $19/mo) — PatentGrow v{VERSION}",
        "h1": "Attorney-Ready Invention Disclosures & Prior-Art Matrices Without $5,000/yr Enterprise Portals.",
        "desc": f"Compare PowerPatent & IP.com vs PatentGrow v{VERSION}: mine inventions straight from local Git repos, run keyless Google Patents prior-art checks, and export 7-chapter DOCX + Draw.io figures for $19/mo or $149/yr.",
        "pain": "Legacy IP portals like PowerPatent and IP.com lock R&D teams into cloud web forms, manual copy-pasting from engineering repos, and sales-gated enterprise contracts. PatentGrow reads your local code & design docs read-only, links every technical feature to SHA-256 evidence, and delivers clean Word disclosures and editable vector figures in minutes.",
        "shot": "./assets/disclosure.png",
        "faqs": [
            ("How does PatentGrow compare to PowerPatent or IP.com for engineering teams?", "Instead of asking engineers to fill out blank web questionnaires, PatentGrow scans local repositories and technical specs read-only, runs keyless multi-channel prior-art searches, and outputs clean 7-chapter DOCX disclosures + Draw.io/SVG drawings ready for outside patent counsel."),
            ("What does PatentGrow Pro ($19/mo or $149/yr) include?", "Pro unlocks unlimited local R&D project vaults, 100% watermark-free attorney-ready DOCX and Draw.io/SVG exports, and instant self-serve multi-device activation via Creem."),
        ],
    },
    {
        "slug": "software-patent-alice-101-eligibility-checklist-ai",
        "title": f"Software Patent 35 U.S.C. § 101 (Alice) Technical Improvement Disclosure Builder — PatentGrow v{VERSION}",
        "h1": "Ground Software Patents in Concrete Technical Improvements to Survive Alice § 101 Scrutiny.",
        "desc": f"Avoid abstract-idea § 101 rejections: PatentGrow v{VERSION} scans your local Git commits & architecture read-only to document concrete system-level improvements, memory/latency mechanisms, and 7-chapter DOCX disclosures.",
        "pain": "Software patent drafts written from high-level business pitches routinely fail 35 U.S.C. § 101 (Alice) because they lack specific computer-functioning improvements, data-structure mechanics, and technical effect evidence. PatentGrow inspects your actual local codebase read-only (with offline Ollama or BYOK) so every embodiment cites verifiable system steps, architectural constraints, and [TBD] benchmark slots.",
        "shot": "./assets/inventions.png",
        "faqs": [
            ("How does PatentGrow help engineers address 35 U.S.C. § 101 (Alice) before hiring patent counsel?", "PatentGrow extracts concrete algorithmic state transitions, memory/caching architectures, protocol bindings, and error-handling flows directly from your local repository so your patent attorney receives technical-improvement evidence instead of generic abstract-idea prose."),
            ("Does PatentGrow fabricate benchmark percentages or latency gains?", "Never. PatentGrow explicitly marks unmeasured metrics as [TBD] and separates verified SHA-256 repository evidence from draft text so you never submit hallucinated numbers to counsel."),
        ],
    },
    {
        "slug": "innography-derwent-lens-prior-art-alternative",
        "title": f"Local-First Innography, Derwent Innovation & Lens.org Prior-Art Matrix Alternative — PatentGrow v{VERSION}",
        "h1": "Keyless Prior-Art Screening & Technical Feature Matrices Without $12,000/yr Enterprise Seats.",
        "desc": f"Compare Clarivate Derwent Innovation, Innography & Lens.org vs PatentGrow v{VERSION}: decompose local R&D inventions into discrete features, run keyless Google Patents & CNIPA retrieval, and export verified CSV/DOCX matrices.",
        "pain": "Enterprise patent analytics suites like Derwent Innovation and Innography cost $10,000–$25,000+/year per seat, while manual searches in Google Patents or Lens.org still leave engineers copying claims into spreadsheets for days. PatentGrow automates feature decomposition, keyless multi-query patent retrieval, and side-by-side X-vs-Ours comparison matrices right on your desktop.",
        "shot": "./assets/projects.png",
        "faqs": [
            ("Does PatentGrow require paid Derwent, PatSnap, or SerpAPI keys for prior-art search?", "No. PatentGrow includes keyless multi-channel Google Patents and public CNIPA retrieval out of the box, verifying full-text publications before adding them to your feature comparison matrix."),
            ("Can I export the prior-art matrix and technical disclosure together for outside counsel?", "Yes — PatentGrow packages your verified prior-art feature matrix (CSV/Markdown), 7-chapter OOXML .docx disclosure, and editable .drawio/.svg figures into a clean attorney handoff bundle."),
        ],
    },
]


def build_seo_page(p: dict) -> str:
    canonical = f"{SITE_URL}/{p['slug']}.html"
    sw_ld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "PatentGrow",
        "softwareVersion": VERSION,
        "operatingSystem": "macOS 11+, Windows 10/11",
        "applicationCategory": "DeveloperApplication",
        "url": canonical,
        "downloadUrl": DMG_ARM64,
        "offers": [
            {"@type": "Offer", "name": "PatentGrow Community Free", "price": "0", "priceCurrency": "USD"},
            {"@type": "Offer", "name": "PatentGrow Pro Monthly", "price": "19.00", "priceCurrency": "USD", "url": CREEM_MONTHLY},
            {"@type": "Offer", "name": "PatentGrow Pro Annual", "price": "149.00", "priceCurrency": "USD", "url": CREEM_ANNUAL},
        ],
    }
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
  <link rel="canonical" href="{canonical}" />
  <link rel="icon" type="image/svg+xml" href="./assets/favicon.svg" />
  <meta property="og:title" content="{p["title"]}" />
  <meta property="og:description" content="{p["desc"]}" />
  <meta property="og:url" content="{canonical}" />

  <script type="application/ld+json">{json.dumps(sw_ld, ensure_ascii=False)}</script>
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
      <div class="brew-box">
        <span>brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow &amp;&amp; brew install --cask patentgrow</span>
      </div>
    </section>

    <section class="section">
      <h2>Side-by-Side: Cloud Patent SaaS vs PatentGrow v{VERSION}</h2>
      <div style="overflow-x:auto;">
        <table>
          <thead>
            <tr><th>Dimension</th><th>Cloud Legal AI SaaS ($350–$650/mo)</th><th>PatentGrow v{VERSION} Desktop</th></tr>
          </thead>
          <tbody>
            <tr><td><strong>Unpublished Code Privacy</strong></td><td>Uploads source &amp; specs to vendor cloud</td><td class="win">Read-only local Rust SHA-256 vault + Air-Gapped Ollama</td></tr>
            <tr><td><strong>Prior-Art Verification</strong></td><td>Paid database add-ons or hallucinated citations</td><td class="win">Keyless Google Patents &amp; CNIPA channels + verified matrix</td></tr>
            <tr><td><strong>Disclosure &amp; Figure Handoff</strong></td><td>Locked web editor or unformatted Markdown</td><td class="win">Clean 7-chapter OOXML .docx + offline .drawio &amp; .svg figures</td></tr>
            <tr><td><strong>Pricing &amp; Seat Model</strong></td><td>$4,200–$10,000+/yr sales-gated contracts</td><td class="win">$0 Free Edition · $19/mo or $149/yr instant self-serve Pro</td></tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="section">
      <h2>Explore the Interactive Workbench</h2>
      <p>Follow the evidence-to-disclosure workflow through an interactive illustration with sample data. Switch between English and Chinese on the main page.</p>
      <div class="btn-row"><a class="btn pri" href="./index.html#workbench">Explore the illustrated workflow</a><a class="btn" href="./git-invention-evidence-guide.html">Read the Git evidence guide</a></div>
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

    (DOCS / "git-invention-evidence-guide.html").write_text((ROOT / "templates" / "git-evidence-guide.html").read_text(encoding="utf-8"), encoding="utf-8")
    (DOCS / "patent-counsel-handoff-zip-claim-scope-audit.html").write_text((ROOT / "templates" / "counsel-handoff-guide.html").read_text(encoding="utf-8"), encoding="utf-8")

    indexed_urls = [
        f"{SITE_URL}/",
        f"{SITE_URL}/web-demo/index.html",
        f"{SITE_URL}/git-invention-evidence-guide.html",
        f"{SITE_URL}/patent-counsel-handoff-zip-claim-scope-audit.html",
        *[f'{SITE_URL}/{p["slug"]}.html' for p in SEO_PAGES],
    ]
    exclude_html = {"index.html", "activate.html", "privacy.html", "terms.html", "refund.html"}
    for extra in sorted(DOCS.glob("*.html")):
        if extra.name in exclude_html:
            continue
        url = f"{SITE_URL}/{extra.name}"
        if url not in indexed_urls:
            indexed_urls.append(url)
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

> PatentGrow v{VERSION} is a local-first desktop R&D invention mining, keyless prior-art search, 7-chapter DOCX technical disclosure, and offline Draw.io/SVG patent figure workbench for macOS (.dmg) and Windows (.exe), built with Tauri 2, Rust, and embedded PI Agent.

## Downloads & Zero-Install Demo
- **Official Website (EN / 中文)**: {SITE_URL}/
- **Zero-Install Interactive Web Workbench**: {SITE_URL}/web-demo/index.html
- **macOS Apple Silicon (.dmg)**: {DMG_ARM64}
- **macOS Intel (.dmg)**: {DMG_X64}
- **Windows x64 Installer (.exe)**: {WIN_EXE}
- **Homebrew Cask**: `brew tap zhanghucheng/patentgrow https://github.com/zhanghucheng/patentgrow && brew install --cask patentgrow`
- **Public Distribution & CLI Repo**: https://github.com/zhanghucheng/patentgrow

## Pricing & Self-Serve Pro Plans (Creem Merchant of Record)
- **Community Free ($0)**: 1 active local R&D project + Demo Vault + full 17 PI patent skills + watermarked DOCX/SVG exports.
- **PatentGrow Pro Monthly ($19/mo)**: {CREEM_MONTHLY}
- **PatentGrow Pro Annual ($149/yr — Save 35%)**: {CREEM_ANNUAL}

## Core Guides & Comparisons
- [Git commits to invention evidence]({SITE_URL}/git-invention-evidence-guide.html): Bilingual evidence-first engineering review guide.
- [Patent counsel handoff ZIP & claim scope audit]({SITE_URL}/patent-counsel-handoff-zip-claim-scope-audit.html): Bilingual guide to auditing design-around risks and packaging clean counsel handoff ZIPs.
{seo_bullets}

## Sister Meloza Products
- [StepCast](https://stepcast.meloza.app): 1-Click Auto-Zoom Interactive SOP, Poster PNG, Offline GIF89a, WebM & Dev Bug-Repro Client ($0 Free / $29 Lifetime or $9/mo Pro).
- [MarginKit](https://marginkit.meloza.app): SaaS Payment Fee & LLM API Margin Calculators.
- [MCPKit](https://mcpkit.meloza.app): Visual MCP Server Config & AI Security Guardrails.
- [Meloza Studio](https://studio.meloza.app): 24-Hour Productized Landing Page, Prototype & MCP Delivery.
""",
        encoding="utf-8",
    )
    # Preserve the established aggregate visitor beacon on every generated HTML page.
    beacon = (ROOT / "templates" / "analytics.html").read_text(encoding="utf-8").strip()
    for page in DOCS.glob("*.html"):
        html = page.read_text(encoding="utf-8")
        if 'data-meloza-analytics="patentgrow"' not in html and "</body>" in html:
            page.write_text(html.replace("</body>", beacon + "\n</body>"), encoding="utf-8")
    print(json.dumps({"ok": True, "indexedUrls": len(indexed_urls)}))


if __name__ == "__main__":
    main()
