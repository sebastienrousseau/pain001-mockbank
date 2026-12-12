# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
{
  description = "pain001-mockbank: synthetic SFTP payment acknowledgements";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
      forAllSystems = nixpkgs.lib.genAttrs systems;
    in {
      packages = forAllSystems (system:
        let
          pkgs = import nixpkgs { inherit system; };
        in {
          default = pkgs.python312Packages.buildPythonApplication {
            pname = "pain001-mockbank";
            version = "0.0.98";
            pyproject = true;
            src = ./../..;
            build-system = [ pkgs.python312Packages.poetry-core ];
            dependencies = with pkgs.python312Packages; [
              asyncssh
              defusedxml
              pyyaml
            ];
          };
        });
    };
}
