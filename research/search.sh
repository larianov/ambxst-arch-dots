#!/bin/bash
out=big/all.tsv; : > $out
qs=("topic:niri" "topic:niri-wm" "topic:niri-dotfiles" "topic:niri-rice" "topic:hyprland-dotfiles" "topic:hyprland-rice" "topic:hyprland-config" "topic:quickshell" "topic:unixporn" "topic:rice topic:hyprland" "niri dotfiles" "niri rice" "niri config" "hyprland rice" "hyprland dotfiles" "quickshell config" "quickshell rice" "wayland rice dotfiles")
for q in "${qs[@]}"; do for st in ">=300" "50..299" "10..49" "2..9"; do for p in 1 2 3 4 5 6 7 8 9 10; do
  r=$(gh api -X GET search/repositories -f q="$q stars:$st" -f sort=stars -f per_page=100 -f page=$p --jq '.items[]|[.stargazers_count,.full_name,.pushed_at[:10],(.description//"")|tostring]|@tsv' 2>/dev/null)
  [ -z "$r" ] && break; echo "$r" >> $out; n=$(echo "$r"|wc -l); [ $n -lt 100 ] && break; sleep 2
done; sleep 2; done; done
sort -t$'\t' -k2,2 -u $out | sort -t$'\t' -k1,1nr > big/uniq.tsv; wc -l big/uniq.tsv
