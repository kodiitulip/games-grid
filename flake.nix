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
        { pkgs, ... }:
        {
          devShells.default = pkgs.mkShell rec {
            nativeBuildInputs = with pkgs; [
              patchelf
              uv
              python314
              zlib
            ];
            env.LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath nativeBuildInputs;
          };
        };
    };
}
