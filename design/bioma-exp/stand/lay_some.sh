#!/bin/bash
S=/tmp/claude-0/s/458711524809/scratchpad/stand; cd $S; tag=$1; shift
bs(){ HOME=$S/home BIOMA_STYLE_WALLPAPERS=$S/home/Pictures/Wallpapers/bioma-styles python3 $S/bioma-style "$@"; }
for p in "$@"; do l=${p%:*}; st=${p#*:}; bs layout $l >/dev/null; bs $st; sleep 40; ./shot.sh lay/$tag-$l.png; done
bs layout style
