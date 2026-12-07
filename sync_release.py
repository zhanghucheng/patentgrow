#!/usr/bin/env python3
"""Sync public distribution metadata only after all three release assets exist.

Usage: python3 sync_release.py v0.7.0 [--apply]
Default is read-only. Never publishes missing or partial releases.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = "zhanghucheng/patentgrow"


def ready_assets(tag):
    release = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/releases/tags/{tag}"], text=True))
    if release["draft"] or release["prerelease"]:
        raise ValueError("Release is not a published stable version")
    version = tag[1:]
    required = {arch: f"PatentGrow-{version}-macOS-{arch}.dmg" for arch in ("arm64", "x64")}
    required["win"] = f"PatentGrow-{version}-Windows-x64-setup.exe"
    assets = {a["name"]: a for a in release["assets"]}
    result = {}
    for platform, name in required.items():
        a = assets.get(name, {})
        digest = a.get("digest") or ""
        if a.get("state") != "uploaded" or a.get("size", 0) <= 0 or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest):
            raise ValueError(f"Release asset not ready: {name}")
        result[platform] = digest.split(":")[1]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", args.tag):
        parser.error("Use a stable version tag, e.g. v0.7.0")
    cfg_path = ROOT / "config.json"
    cfg = json.loads(cfg_path.read_text())
    version = args.tag[1:]
    if tuple(map(int, version.split("."))) < tuple(map(int, cfg["version"].split("."))):
        parser.error("Refusing to roll website version backwards")
    try:
        assets = ready_assets(args.tag)
    except (subprocess.CalledProcessError, ValueError) as error:
        print(f"Release not ready: {error}", file=sys.stderr)
        return 2
    print(json.dumps({"ready": True, "tag": args.tag, "platforms": list(assets), "apply": args.apply}))
    if not args.apply:
        return 0

    old = cfg["version"]
    cask = ROOT / "Casks" / "patentgrow.rb"
    cask_text = re.sub(r'version "[\d.]+"', f'version "{version}"', cask.read_text())
    cask_text = re.sub(r"(?m)^  sha256[^\n]*", f'  sha256 arm: "{assets["arm64"]}", intel: "{assets["x64"]}"', cask_text)
    readme = ROOT / "README.md"
    readme_text = readme.read_text()
    if old != version:
        # Only update the current version labels/downloads; historical changelog headings remain intact.
        first, sep, rest = readme_text.partition("## What's New")
        readme_text = first.replace(old, version) + sep + rest
        if version == "0.7.0" and "## What's New in v0.7.0" not in readme_text:
            readme_text = readme_text.replace("## What's New", "## What's New in v0.7.0\n- **Git Innovation Radar**: compare local committed revisions, inspect changed-file statistics and export a Markdown review report (Git required). No AI calls or source upload.\n\n## What's New", 1)
    cfg["version"] = version
    cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    cask.write_text(cask_text)
    readme.write_text(readme_text)
    subprocess.run([sys.executable, "-B", str(ROOT / "build_site.py")], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
