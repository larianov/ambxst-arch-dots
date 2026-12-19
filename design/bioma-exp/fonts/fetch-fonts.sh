#!/bin/sh
# Ставит шрифты стилей Bioma (25 семейств с кириллицей) в ~/.local/share/fonts/bioma-styles
# из репозитория google/fonts на закреплённом коммите. Повторный запуск пропускает скачанное.
set -e
here=$(dirname "$(readlink -f "$0")")
commit=ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9
dst=${1:-$HOME/.local/share/fonts/bioma-styles}
mkdir -p "$dst"
grep -v '^#' "$here/files.txt" | while read -r f; do
  [ -n "$f" ] || continue
  out="$dst/$(basename "$f")"
  [ -s "$out" ] && continue
  url="https://raw.githubusercontent.com/google/fonts/$commit/$(printf %s "$f" | sed 's/\[/%5B/g; s/\]/%5D/g; s/,/%2C/g')"
  curl -fsSL --retry 3 -o "$out" "$url" && echo "готово $(basename "$f")"
done
fc-cache -f "$dst" >/dev/null
echo "шрифты в $dst; Bioma подхватит их после перезапуска"
