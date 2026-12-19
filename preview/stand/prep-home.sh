#!/bin/bash
# Prepare a stand HOME: fonts, icon/cursor themes, GTK theme, niri entry config.
SP=/tmp/claude-0/s/458711524809/scratchpad
. $SP/stand/env.sh
H=$1
mkdir -p $H/.local/share/fonts $H/.local/share/icons $H/.local/share/themes $H/.config/niri $H/.config/kitty
for p in $FONTPKGS; do ln -sfn $p/share/fonts $H/.local/share/fonts/$(basename $p); done
for p in $ICONPKGS; do for d in $p/share/icons/*; do ln -sfn $d $H/.local/share/icons/$(basename $d); done; done
for d in $ADWGTK/share/themes/*; do ln -sfn $d $H/.local/share/themes/$(basename $d); done
cat > $H/.config/niri/config.kdl <<'KDL'
// Ambxst
include "~/.local/share/ambxst/niri.kdl"

// OVERRIDES
include "overrides.kdl"
KDL
touch $H/.config/niri/overrides.kdl
