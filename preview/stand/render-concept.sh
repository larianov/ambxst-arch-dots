#!/bin/bash
# render-concept.sh <concept_dir> <wallpaper> <out_prefix>
# Assumes the nested niri session with Ambxst is running on HOME=$SP/home.
SP=/tmp/claude-0/s/458711524809/scratchpad
. $SP/stand/ctx.sh
C=$1; WALL=$2; OUT=$3
NAME=$(basename $C)
SCHEME=$(python3 -c "import json;print(json.load(open('$C/meta.json'))['scheme'])")
OPA=$(python3 -c "import json;print(json.load(open('$C/meta.json'))['terminal_opacity'])")
mkdir -p $HOME/.config/ambxst/presets
rm -rf "$HOME/.config/ambxst/presets/$NAME"; cp -r $C/preset "$HOME/.config/ambxst/presets/$NAME"
cp $C/niri-overrides.kdl $HOME/.config/niri/overrides.kdl
niri validate -c $HOME/.config/niri/config.kdl >/dev/null 2>&1 || { echo "niri config invalid"; niri validate -c $HOME/.config/niri/config.kdl; exit 1; }
cat > $HOME/.config/kitty/kitty.conf <<KC
include ~/.cache/ambxst/kitty.conf
font_family JetBrains Mono
font_size 10.5
background_opacity $OPA
window_padding_width 10
confirm_os_window_close 0
KC
sleep 2
ambxst preset "$NAME" >/dev/null 2>&1; sleep 4
ambxst wallpaper "$WALL" -scheme $SCHEME >/dev/null 2>&1; sleep 8
pkill -f "^/nix/store/[^ ]*/bin/kitty"; pkill -u rice; sleep 1
(setsid $KITTY -e sh -c 'printf "\033[1m%s\033[0m\n" "ambxst-arch-dots"; for i in 0 1 2 3 4 5 6 7; do printf "\033[3${i}m■■ \033[9${i}m■■ "; done; echo; ls --color=always /nix/store | head -14; exec sh' >/dev/null 2>&1 &)
sleep 3
chmod o+x /tmp/claude-0 $SP/xdg; chmod 777 $SP/xdg/wayland-1
mkdir -p /tmp/rice-xdg && chown rice /tmp/rice-xdg && chmod 700 /tmp/rice-xdg
mkdir -p /home/rice/.config && rm -rf /home/rice/.config/gtk-3.0 /home/rice/.config/gtk-4.0 && cp -r $HOME/.config/gtk-3.0 $HOME/.config/gtk-4.0 /home/rice/.config/ 2>/dev/null; chown -R rice /home/rice
mkdir -p /home/rice/Documents /home/rice/Pictures /home/rice/Music /home/rice/Downloads /home/rice/Projects; chown -R rice /home/rice
(setsid su rice -s /bin/bash -c "HOME=/home/rice ADW_DEBUG_COLOR_SCHEME=prefer-dark XDG_RUNTIME_DIR=/tmp/rice-xdg WAYLAND_DISPLAY=$SP/xdg/wayland-1 GTK_THEME=${GTK_THEME_NAME:-adw-gtk3-dark} GTK_A11Y=none XDG_DATA_DIRS=$ADWGTK/share:$(echo $ICONPKGS | tr ' ' '\n' | sed 's|$|/share|' | paste -sd:) dbus-run-session $NAUTILUS /home/rice" >/dev/null 2>&1 &)
sleep 6
$WTYPE -k Return 2>/dev/null; sleep 1
niri msg action focus-column-first >/dev/null 2>&1; sleep 1
grim "$OUT-desk.png"
ambxst run dashboard; sleep 3; grim "$OUT-dash.png"; ambxst run dashboard; sleep 2
ambxst run launcher; sleep 3; grim "$OUT-launch.png"; ambxst run launcher; sleep 2
