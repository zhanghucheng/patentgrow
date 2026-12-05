#!/usr/bin/env node
/**
 * PatentGrow Open-Source CLI Helper: Local R&D Patentability & Evidence Readiness Auditor
 * Zero dependencies (Node.js 18+ / Bun). Read-only local scan — zero network calls.
 *
 * Usage:
 *   node examples/audit_patent_readiness.mjs <path-to-rd-folder> [--json]
 *
 * Full Desktop Workbench (macOS & Windows): https://patentgrow.meloza.app
 */
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const IGNORED_DIRS = new Set([
  ".git",
  "node_modules",
  "target",
  "dist",
  "build",
  "vendor",
  "coverage",
  ".next",
  "__pycache__",
  ".venv",
]);

const CODE_EXTS = new Set([
  ".rs", ".py", ".go", ".ts", ".tsx", ".js", ".cpp", ".c", ".h", ".java", ".swift",
]);
const DOC_EXTS = new Set([".md", ".txt", ".csv", ".json", ".yaml", ".yml"]);

const SIGNAL_PATTERNS = [
  { label: "Scheduling / Queue / Buffer", re: /\b(queue|ring|buffer|scheduler|batch|pipeline|lockfree|mutex)\b|双缓冲|调度|队列|流水线/i },
  { label: "State Machine / Consensus / Sync", re: /\b(state_machine|fsm|sync|clock|epoch|checkpoint|retry|fallback)\b|状态机|时钟同步|容错|断点续传/i },
  { label: "Caching / Compression / Indexing", re: /\b(cache|lru|hash|digest|index|dedup|delta|compress)\b|缓存|指纹|增量索引|去重/i },
  { label: "AI Agent / Tool Routing / Guardrail", re: /\b(agent|prompt|tool_call|rerank|embedding|sandbox|policy)\b|智能体|工具调用|安全边界|检索策略/i },
  { label: "Benchmark / Quantitative Metric", re: /\b(latency|throughput|p95|p99|benchmark|ms|mbps|accuracy)\b|延迟|吞吐|耗时|准确率|实验对比/i },
];

function scanDir(rootDir, files = []) {
  for (const ent of fs.readdirSync(rootDir, { withFileTypes: true })) {
    if (ent.name.startsWith(".") || IGNORED_DIRS.has(ent.name)) continue;
    const full = path.join(rootDir, ent.name);
    if (ent.isSymbolicLink()) continue;
    if (ent.isDirectory()) {
      if (files.length < 500) scanDir(full, files);
    } else if (ent.isFile()) {
      const ext = path.extname(ent.name).toLowerCase();
      if (!CODE_EXTS.has(ext) && !DOC_EXTS.has(ext)) continue;
      const stat = fs.statSync(full);
      if (stat.size > 4 * 1024 * 1024 || stat.size === 0) continue;
      files.push({ full, ext, size: stat.size });
      if (files.length >= 500) break;
    }
  }
  return files;
}

const args = process.argv.slice(2);
const asJson = args.includes("--json");
const targetArg = args.find((a) => !a.startsWith("-")) || ".";
const root = path.resolve(targetArg);

if (!fs.existsSync(root) || !fs.statSync(root).isDirectory()) {
  console.error(`Error: directory not found: ${root}`);
  process.exit(2);
}

const files = scanDir(root);
const signalHits = new Map(SIGNAL_PATTERNS.map((s) => [s.label, []]));
let codeCount = 0;
let docCount = 0;

for (const f of files) {
  if (CODE_EXTS.has(f.ext)) codeCount++;
  else docCount++;
  let content = "";
  try {
    content = fs.readFileSync(f.full, "utf8").slice(0, 24000);
  } catch {
    continue;
  }
  const rel = path.relative(root, f.full).replace(/\\/g, "/");
  const sha = crypto.createHash("sha256").update(content).digest("hex").slice(0, 12);
  for (const sig of SIGNAL_PATTERNS) {
    if (sig.re.test(content)) {
      const arr = signalHits.get(sig.label);
      if (arr.length < 6) arr.push({ file: rel, sha });
    }
  }
}

const hasBenchmarks = (signalHits.get("Benchmark / Quantitative Metric") || []).length > 0;
const readinessScore = Math.min(
  100,
  codeCount * 4 +
    docCount * 5 +
    [...signalHits.values()].filter((v) => v.length > 0).length * 14 +
    (hasBenchmarks ? 15 : 0)
);

const report = {
  scannedRoot: root,
  totalFilesScanned: files.length,
  codeFiles: codeCount,
  docFiles: docCount,
  readinessScore,
  signals: Object.fromEntries(signalHits),
  missingForDisclosure: [
    ...(docCount === 0 ? ["Add design notes or architecture READMEs to anchor Background & Technical Problem chapters."] : []),
    ...(!hasBenchmarks ? ["Add quantitative latency/memory/accuracy test logs to strengthen Chapter 7 (Technical Effects)."] : []),
  ],
  nextStep: "Open this folder in PatentGrow Desktop (https://patentgrow.meloza.app) to extract PAT candidates, run prior-art comparison, and export a 7-chapter DOCX disclosure.",
};

if (asJson) {
  console.log(JSON.stringify(report, null, 2));
} else {
  console.log(`# PatentGrow R&D Disclosure Readiness Audit`);
  console.log(`- **Folder**: \`${report.scannedRoot}\``);
  console.log(`- **Files Scanned (Read-Only)**: ${report.totalFilesScanned} (${report.codeFiles} code, ${report.docFiles} docs)`);
  console.log(`- **Patent Evidence Readiness Score**: **${report.readinessScore}/100**\n`);
  console.log(`## Detected Technical Mechanism Signals`);
  for (const [label, hits] of signalHits.entries()) {
    console.log(`- **${label}**: ${hits.length ? hits.map((h) => `\`${h.file}\` (${h.sha})`).join(", ") : "_none detected_"}`);
  }
  if (report.missingForDisclosure.length) {
    console.log(`\n## Recommended Evidence Additions Before Filing`);
    for (const m of report.missingForDisclosure) console.log(`- [ ] ${m}`);
  }
  console.log(`\n> Turn this repo into a 7-chapter DOCX Invention Disclosure & Draw.io Patent Figures locally with **PatentGrow**: https://patentgrow.meloza.app`);
}
