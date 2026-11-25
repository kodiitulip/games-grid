{
  description = "Python development Shell";

  inputs = {
    nixpkgs.url = "nixpkgs/nixos-unstable";
    flake-parts = {
      url = "github:hercules-ci/flake-parts";
      inputs.nixpkgs-lib.follows = "nixpkgs";
    };
  };

  outputs =
    inputs:
    inputs.flake-parts.lib.mkFlake { inherit inputs; } {
      systems = [ "x86_64-linux" ];
      perSystem =
        { pkgs, system, ... }:
        let
          libs = with pkgs; [
            uv
            python314
            zlib
          ];
        in
        {
          devShells.default = pkgs.mkShell {
            nativeBuildInputs = with pkgs; [ pkg-config ] ++ libs;
            env.LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath libs;
          };
        };
    };
}
