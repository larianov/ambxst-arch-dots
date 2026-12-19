#!/bin/sh
. /tmp/claude-0/s/458711524809/scratchpad/stand/env.sh
rm -f /tmp/claude-0/s/458711524809/scratchpad/stand/run/wl-weston* /tmp/claude-0/s/458711524809/scratchpad/stand/run/wayland-1* /tmp/claude-0/s/458711524809/scratchpad/stand/run/niri.*.sock
setsid /nix/store/blrr72f91jyd18sjlnyq6nd3n4j4p2ff-weston-16.0.0/bin/weston --backend=headless --renderer=pixman --shell=kiosk --width=1366 --height=768 --socket=wl-weston > /tmp/claude-0/s/458711524809/scratchpad/stand/weston.log 2>&1 &
sleep 3
WAYLAND_DISPLAY=wl-weston setsid /nix/store/14r84zq1acng909mx5rymwarxhs1n6xm-niri-26.04/bin/niri -c /tmp/claude-0/s/458711524809/scratchpad/stand/cfg/niri.kdl > /tmp/claude-0/s/458711524809/scratchpad/stand/niri.log 2>&1 &
sleep 6
