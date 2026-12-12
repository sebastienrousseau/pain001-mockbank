# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT

class Pain001Mockbank < Formula
  include Language::Python::Virtualenv

  desc "Synthetic SFTP payment acknowledgements for pain001 integration tests"
  homepage "https://github.com/sebastienrousseau/pain001-mockbank"
  url "https://github.com/sebastienrousseau/pain001-mockbank/archive/refs/tags/v0.0.98.tar.gz"
  version "0.0.98"
  license any_of: ["Apache-2.0", "MIT"]

  depends_on "python@3.12"

  def install
    virtualenv_install_with_resources
    system Formula["python@3.12"].opt_bin/"python3", "scripts/generate_cli_assets.py"
    man1.install "build/man/pain001-mockbank.1"
    bash_completion.install "build/completions/pain001-mockbank.bash" => "pain001-mockbank"
    zsh_completion.install "build/completions/pain001-mockbank.zsh" => "_pain001-mockbank"
    fish_completion.install "build/completions/pain001-mockbank.fish"
  end

  test do
    assert_match "pain001-mockbank", shell_output("#{bin}/pain001-mockbank --help")
  end
end
