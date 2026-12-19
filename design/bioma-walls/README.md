# Bioma: обои и цветокор (настоящие скриншоты)

Холст, страница «Обои и цветокор»: https://claude.ai/artifact/GpRvFC9jR5nSNMmxdZ5vPh

- Bioma 1.0.0-beta.103 на Genoma 0.1.42, niri 26.04, 1366×768, шрифты Golos Text + Exo 2.
- `theme.source = "matugen"`: Bioma сама запускает matugen при смене обоев (`~/.config/bioma/wallpaper.json`).
- `palettes/` — палитры (фон, текст, primary, secondary) для 14 обоев и 6 схем matugen на «Болоте».
- `sheets/` — сводные листы: 14 рабочих столов, 14 панелей темы, схемы, было/стало.
- `stand/` — как снято. Важно: в niri нужно подключить `bioma.kdl` из Bioma
  (`place-within-backdrop` для `bioma-backdrop`), иначе размытая подложка overview ложится поверх обоев.

Находка: листва, лесная тропа, болото и дракон дают голубой акцент при `source_color_index = 0`.
`theme.matugen.source_color_index` 1 (или 2 для дракона) возвращает зелёный.
