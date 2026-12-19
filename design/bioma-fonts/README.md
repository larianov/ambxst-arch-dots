# Bioma: шрифты, возможности и недостатки

Холст: https://claude.ai/artifact/GpRvFC9jR5nSNMmxdZ5vPh

- `gen_bfonts.py` + `bioma_fonts.py` — 8 макетов Bioma с разными парами шрифтов
  (`fonts.expressive` + `fonts.technical`). Запуск: `WALLS=walls_bf.json python3 gen_bfonts.py <out>`.
  Берёт `green.py`/`green2.py`/`styles.py` из `../green2`.
- `bioma_notes.json` — текст стикеров «возможности» и «недостатки».
- `real/` — настоящие скриншоты Bioma 1.0.0-beta.103 на Genoma 0.1.42 внутри niri 26.04,
  1366×768, программный рендер (llvmpipe): 4 пары шрифтов, рабочий стол и настройки.
- `stand/` — как это снято: weston headless → niri (winit) → Bioma; `mk.py` пишет
  `~/.config/bioma/override.json` (шрифты, раскладка организмов, пропуск мастера).

Шрифт в Bioma задаётся так (override.json):

```json
{"fonts": {"expressive": "Golos Text", "technical": "Exo 2", "mono": "JetBrains Mono"}}
```
