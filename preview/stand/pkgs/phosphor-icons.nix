# Phosphor Icons font package
{ pkgs }:

pkgs.stdenvNoCC.mkDerivation rec {
  pname = "ttf-phosphor-icons";
  version = "2.1.2";

  src = /tmp/claude-0/s/458711524809/scratchpad/dl/phosphor/package;

  dontBuild = true;

  installPhase = ''
    runHook preInstall

    install -Dm644 src/*/*.ttf -t $out/share/fonts/truetype
    true

    runHook postInstall
  '';

  meta = with pkgs.lib; {
    description = "A flexible icon family for interfaces, diagrams, presentations";
    homepage = "https://phosphoricons.com";
    license = licenses.mit;
    platforms = platforms.all;
  };
}
