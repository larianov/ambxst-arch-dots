# Source to talk to the running nested niri session.
SP=/tmp/claude-0/s/458711524809/scratchpad
. $SP/stand/env.sh
export NIRI_SOCKET=$(ls $SP/xdg/niri.*.sock | head -1)
export WAYLAND_DISPLAY=wayland-1 HOME=${STAND_HOME:-$SP/home} LANG=C.UTF-8
export XDG_CONFIG_HOME=$HOME/.config XDG_CACHE_HOME=$HOME/.cache XDG_DATA_HOME=$HOME/.local/share XDG_STATE_HOME=$HOME/.local/state
export PATH=$(dirname $AMBXST):$(dirname $FOOT):$(dirname $GRIM):$(dirname $NIRI):$PATH
export DBUS_SESSION_BUS_ADDRESS=$(cat $SP/xdg/dbus-addr 2>/dev/null)
shot() { grim "$SP/shots/$1.png"; }
