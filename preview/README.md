# Стенд превью

Честный рендер niri 26.04 + Ambxst 1.4.2 без железа: niri вложен в headless weston (llvmpipe), снимки — `grim`.
Пакеты берутся из кэша nixos.org (Arch-зеркала из облачной среды недоступны); конфиги — те же, что ставятся на машину.

- `stand/default.nix` — сборка niri, Ambxst (из исходников), kitty, Nautilus, шрифтов и тем.
- `stand/restart.sh [WxH]` — поднять weston нужного разрешения и сессию niri с Ambxst.
- `stand/render-concept.sh <concept_dir> <wallpaper> <out_prefix>` — применить концепт и снять рабочий стол, дашборд, лаунчер.
- `gen_wallpapers.py` — процедурные тестовые обои (тёмные, светлые, монохром, кислотные).
- `shots/` — результаты.

Пути внутри скриптов указывают на scratchpad сессии, где стенд собирался; для повторного запуска поменяйте `SP`.
