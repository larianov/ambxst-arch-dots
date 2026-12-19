#!/bin/bash
# Usage: run-session.sh <home_dir>  — starts niri (nested in weston host-0) inside a dbus session.
SP=/tmp/claude-0/s/458711524809/scratchpad
. $SP/stand/env.sh
export HOME=$1
export PATH=$(dirname $AMBXST):$(dirname $FOOT):$(dirname $GRIM):$PATH
export WAYLAND_DISPLAY=host-0
export LANG=C.UTF-8
export XDG_CONFIG_HOME=$HOME/.config XDG_CACHE_HOME=$HOME/.cache XDG_DATA_HOME=$HOME/.local/share XDG_STATE_HOME=$HOME/.local/state
export XDG_DATA_DIRS=$HOME/.local/share:$(echo $ICONPKGS | tr " " "\n" | sed "s|$|/share|" | paste -sd:)
export QS_ICON_THEME=Papirus-Dark
exec dbus-run-session -- $NIRI -c $HOME/.config/niri/config.kdl
