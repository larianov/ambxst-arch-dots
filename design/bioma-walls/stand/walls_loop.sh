#!/bin/sh
S=/tmp/claude-0/s/458711524809/scratchpad/stand; cd $S
setw(){ echo "{\"path\": \"$S/home/Pictures/Wallpapers/$1.jpg\"}" > home/.config/bioma/wallpaper.json; }
python3 setcfg.py scheme-tonal-spot dark; setw monstera; ./run_bioma.sh; sleep 40
for w in monstera leaves path swamp ink lake bamboo bioma dragon cells lofi street phosphor cartoon; do
  setw $w; sleep 14; ./shot.sh walls_out/$w-desk.png
  ./ipc.sh cell toggle theme >/dev/null; sleep 6; ./shot.sh walls_out/$w-theme.png; ./ipc.sh cell toggle theme >/dev/null; sleep 2
  cp home/.config/bioma/generated/palette.json walls_out/$w-palette.json; echo $w
done
setw swamp
for sc in scheme-tonal-spot scheme-content scheme-expressive scheme-fidelity scheme-rainbow scheme-neutral; do
  python3 setcfg.py $sc dark; sleep 14; ./shot.sh walls_out/swamp-$sc.png; cp home/.config/bioma/generated/palette.json walls_out/swamp-$sc.json; echo $sc
done
setw ink; python3 setcfg.py scheme-tonal-spot light; sleep 14; ./shot.sh walls_out/ink-light-desk.png; ./ipc.sh cell toggle theme >/dev/null; sleep 6; ./shot.sh walls_out/ink-light-theme.png; echo DONE
