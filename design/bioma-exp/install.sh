#!/bin/sh
# Ставит пакет стилей Bioma: стили, палитры, раскладки, bioma-style, сочетания niri,
# обои и шрифты. Саму Bioma ставить отдельно: paru -S bioma-shell genoma
# Не трогает чужие настройки в override.json: bioma-style вписывает туда только свои ключи.
set -e
here=$(dirname "$(readlink -f "$0")")
cfg=${XDG_CONFIG_HOME:-$HOME/.config}
mkdir -p "$cfg/bioma/styles" "$cfg/bioma/palettes" "$cfg/bioma/layouts" "$HOME/.local/bin" "$cfg/niri"
cp "$here"/styles/*.json "$cfg/bioma/styles/"
cp "$here"/palettes/*.json "$cfg/bioma/palettes/"
cp "$here"/layouts/*.json "$cfg/bioma/layouts/"
install -m755 "$here/bin/bioma-style" "$HOME/.local/bin/bioma-style"
cp "$here/niri/bioma-styles.kdl" "$cfg/niri/bioma-styles.kdl"
python3 "$here/wallpapers/fetch-walls.py"
sh "$here/fonts/fetch-fonts.sh"
grep -q 'bioma-styles.kdl' "$cfg/niri/config.kdl" 2>/dev/null || echo 'Добавь в ~/.config/niri/config.kdl строку: include "bioma-styles.kdl"'
echo 'Готово. Перезапусти Bioma (шрифты) и выбери стиль: bioma-style 1'
