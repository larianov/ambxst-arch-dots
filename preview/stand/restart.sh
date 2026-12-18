#!/bin/bash
SP=/tmp/claude-0/s/458711524809/scratchpad
cd $SP
for n in kitty quickshell ambxst niri; do pkill -f "^/nix/store/[^ ]*/bin/$n( |$)"; done; pkill -f "^axctl "; pkill -f "^dbus-run-session -- /nix"; pkill -u rice; sleep 2
RES=${1:-1366x768}
pkill -f "^/nix/store/[^ ]*/bin/weston "; sleep 1; rm -f xdg/host-0*
. stand/env.sh
(WAYLAND_DISPLAY= $WESTON --backend=headless --renderer=gl --shell=kiosk --width=${RES%x*} --height=${RES#*x} --socket=host-0 --idle-time=0 > weston.log 2>&1 &)
sleep 3
rm -f xdg/niri.* xdg/wayland-1* xdg/ambxst* xdg/axctl.sock
(stand/run-session.sh $SP/home > niri.log 2>&1 &)
for i in $(seq 1 30); do sleep 2; pgrep -f quickshell >/dev/null && break; done
sleep 12
