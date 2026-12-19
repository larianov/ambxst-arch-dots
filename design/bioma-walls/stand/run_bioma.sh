#!/bin/sh
pkill -f "ext/Genoma/target"; sleep 1
. /tmp/claude-0/s/458711524809/scratchpad/stand/env.sh; export NIRI_SOCKET=$(ls /tmp/claude-0/s/458711524809/scratchpad/stand/run/niri.*.sock|head -1)
PATH=/tmp/claude-0/s/458711524809/scratchpad/stand/stubs:$PATH HOME=/tmp/claude-0/s/458711524809/scratchpad/stand/home XDG_CONFIG_HOME=/tmp/claude-0/s/458711524809/scratchpad/stand/home/.config WAYLAND_DISPLAY=wayland-1 GENOMA_BIN=/tmp/claude-0/s/458711524809/scratchpad/stand/genoma-wrap RUST_LOG=error setsid /tmp/claude-0/s/458711524809/scratchpad/ext/Bioma/scripts/genoma > /tmp/claude-0/s/458711524809/scratchpad/stand/bioma.log 2>&1 &
