cask "patentgrow" do
  arch arm: "arm64", intel: "x64"

  version "0.6.0"
  sha256 arm: "3c6d0705b3813ca44a8dee1c9a6af095d03097695c7479775e71da88e123866b", intel: "00c5cdede2ea1951ac67a88e252d7d76d9255ae2a6ca7462060409ef00f21056"

  url "https://github.com/zhanghucheng/patentgrow/releases/download/v#{version}/PatentGrow-#{version}-macOS-#{arch}.dmg"
  name "PatentGrow"
  desc "Local-first R&D invention mining, prior-art search & 7-chapter DOCX disclosure workbench"
  homepage "https://patentgrow.meloza.app/"

  depends_on macos: ">= :big_sur"

  app "PatentGrow.app"

  zap trash: [
    "~/Library/Application Support/com.patentgrow.desktop",
    "~/Library/Preferences/com.patentgrow.desktop.plist",
    "~/.patentgrow",
  ]
end
