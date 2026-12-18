let
  nixpkgs = builtins.fetchTarball "https://channels.nixos.org/nixos-unstable/nixexprs.tar.xz";
  pkgs = import nixpkgs { config.allowUnfree = true; };
  lib = pkgs.lib;
  src = /tmp/claude-0/s/458711524809/scratchpad/src;
  axctlDrv = pkgs.buildGoLatestModule {
    pname = "axctl"; version = "0.0.21";
    src = src + "/axctl"; subPackages = [ "." ];
    vendorHash = "sha256-aF1l/9CL2hV2ZLn7OGKoWLC3r/+KU/41/4DXTlEgVSc=";
  };
  axctl = { packages.x86_64-linux.default = axctlDrv; };
  self = src + "/Ambxst";
  version = "1.4.2";
in {
  ambxst = import ./pkgs { inherit pkgs lib self axctl version; system = "x86_64-linux"; };
  inherit (pkgs) niri xwayland-satellite grim wayland-utils foot cage weston mesa kitty nautilus adw-gtk3 inter jetbrains-mono ibm-plex papirus-icon-theme bibata-cursors;
  iosevka = pkgs.iosevka-bin;
}
