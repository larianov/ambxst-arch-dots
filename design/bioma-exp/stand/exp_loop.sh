#!/bin/bash
S=/tmp/claude-0/s/458711524809/scratchpad/stand; cd $S; mkdir -p exp
cells=(launcher clock media vitals launcher clock audio vitals system clock launcher notifications)
i=0
for n in "$@"; do
  HOME=$S/home BIOMA_STYLE_WALLPAPERS=$S/home/Pictures/Wallpapers/bioma-styles python3 $S/bioma-style $n
  sleep 40; ./shot.sh exp/$n-desk.png
  c=${cells[$((i%12))]}; ./ipc.sh cell toggle $c >/dev/null 2>&1; sleep 6; ./shot.sh exp/$n-cell.png; ./ipc.sh cell toggle $c >/dev/null 2>&1; sleep 3
  i=$((i+1))
done
