#!/bin/bash
r=$1; d=big/c/${r/\//__}
[ -f "$d.tree" ] && exit 0
GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0 timeout 90 git clone -q --depth 1 --filter=blob:none --no-checkout "https://github.com/$r" "$d" 2>/dev/null || { rm -rf "$d"; exit 0; }
cd "$d" && git ls-tree -r --name-only HEAD > "../${r/\//__}.tree"
f=$(grep -iE '(^|/)hypr/[^ ]*\.conf$|(^|/)hyprland\.conf$|\.kdl$|(^|/)waybar/[^/]*(config|\.jsonc|style\.css)$|(^|/)(ironbar|eww|ags)/.*\.(s?css|yuck)$' "../${r/\//__}.tree" | grep -viE 'node_modules|example|/backup|/old/' | head -80)
[ -n "$f" ] && echo "$f" | tr '\n' '\0' | timeout 120 xargs -0 git checkout -q HEAD -- 2>/dev/null
rm -rf .git
