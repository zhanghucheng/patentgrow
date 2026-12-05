cask "patentgrow" do
  arch arm: "arm64", intel: "x64"

  version "0.5.0"
  on_arm do
    sha256 "72e32d44a172aac7d60f89bf55bd727b11cfdbb98f4e6d48e17c2c4f58e81b35"
  end
  on_intel do
    sha256 :no_check
  end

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
