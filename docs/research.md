# Исследование: Ambxst + niri + matugen

Состояние на 2026-12-18. Источники: исходники Ambxst (`bbef2ed`, v1.4.2), axctl (v0.0.21), niri (`9f38f68`, релиз 26.04), всё проверено живым рендером (см. `preview/`).

## 1. Как Ambxst устроен

- Оболочка на Quickshell (QML) + Go-демон `ambxst`, который запускает Quickshell, `axctl` и `wl-paste`.
- **axctl** — прослойка над композитором. Ambxst пишет `~/.local/share/ambxst/axctl.toml`, axctl переводит его в `~/.local/share/ambxst/niri.kdl`.
- `ambxst install niri` дописывает в `~/.config/niri/config.kdl`:
  ```kdl
  include "~/.local/share/ambxst/niri.kdl"
  // OVERRIDES
  ```
  Всё своё пишется **ниже** include: последнее значение в niri побеждает.
- Конфиг Ambxst — JSON-файлы в `~/.config/ambxst/config/*.json` (bar, theme, compositor, dock, notch, desktop, overview, performance, prefix, system, weather, workspaces, ai, general, lockscreen). Файлы реактивные: правка на диске применяется сразу.
- Есть **пресеты** (`ambxst preset "Name"`) — наборы тех же JSON. Свой пресет = папка в `~/.config/ambxst/presets/<Name>/`.
- Есть **моды** — декларативные патчи QML-исходников с манифестом (`docs/mods/README.md` в Ambxst). Это путь для изменений, которые конфигом не достать.

## 2. Что настраивается конфигом (без патчей)

| Домен | Ключевые ручки |
|---|---|
| theme | `roundness`, `font`, `fontSize`, `monoFont`, `oledMode`, `lightMode`, `tintIcons`, `enableCorners`, `animDuration`, тени; **19 стилей поверхностей** `sr*` (Bg, Popup, Pane, Common, Focus, BarBg, Primary…): градиент из ролей matugen (linear/radial/**halftone**), рамка (цвет+толщина), прозрачность, цвет элементов |
| bar | позиция (top/bottom/left/right), `pillStyle` (default/squished), `containBar`, рамка экрана (`frameEnabled`, `frameThickness`), автоскрытие, иконка лаунчера, 12/24ч |
| notch | позиция, тема, что показывать без медиа (`userHost` / свой текст), раскрытие по наведению |
| dock | вкл/выкл, позиция, высота, размер иконок, индикаторы, автоскрытие |
| compositor | цвет активной/неактивной рамки (роль matugen или градиент), толщина рамки, скругление окон, внутренние отступы |
| workspaces | число, иконки приложений, номера (под niri — всегда динамические) |
| overview | сетка, масштаб превью |
| desktop | иконки на рабочем столе, цвет подписи |
| performance | анимации обложки, «волнистая» линия, превью окон |
| system | idle-цепочка (затемнение → блокировка → DPMS → сон), диски, язык |
| general | терминал по умолчанию (`kitty` по умолчанию) |

Встроенные генераторы цветов приложений: GTK, QtCt, Alacritty, Kitty, Foot, Ghostty, WezTerm, Discord, NvChad, Pywal.

## 3. matugen внутри Ambxst

При смене обоев Ambxst запускает matugen **дважды параллельно**:
1. со своим конфигом → `~/.cache/ambxst/colors.json` (цвета самой оболочки);
2. **без `-c`**, т.е. с пользовательским `~/.config/matugen/config.toml`.

Следствие: шаблоны для остальных приложений (niri-рамки, fuzzel, swaync, Zed, Telegram, btop…) кладём в **свой** `~/.config/matugen/config.toml` — Ambxst сам их перегенерирует при каждой смене обоев.

Схема генерации (`scheme-tonal-spot`, `scheme-content`, `scheme-fidelity`, `scheme-expressive`, `scheme-rainbow`, `scheme-fruit-salad`, `scheme-monochrome`, `scheme-neutral`) выбирается в Ambxst и хранится в `wallpapers.json`. Есть `oledMode` (чёрный фон) и `lightMode`.

## 4. niri: что реально работает под Ambxst

Проверено рендером niri 26.04 + Ambxst 1.4.2.

| Возможность | Статус |
|---|---|
| Панель, notch, док, дашборд, лаунчер, overview, OSD, блокировка | работают |
| Рамка/скругление/отступы окон из Ambxst | работают (axctl генерирует `border`, `geometry-corner-radius`, `gaps`) |
| Внешние отступы (outer gaps), прозрачность окон, блюр, тени | **axctl их не генерирует** — пишем сами в OVERRIDES (`struts`, `window-rule`, `layer-rule`, `blur {}`) |
| Блюр позади окон | niri ≥ 26.04 умеет: `background-effect { blur true }`, режим **xray** дешёвый (размывает только обои один раз) |
| Блюр позади панелей Ambxst | **не работает**: Ambxst рисует всё в одном полноэкранном слое `ambxst` и не сообщает форму через `ext-background-effect`; правило niri размыло бы весь экран. Полупрозрачные пресеты (Liquid Glass, Frutiger) под niri выглядят как «прозрачные без размытия» — см. `preview/shots/presets/Liquid_Glass-dash.jpg` |
| Раскладки dwindle/master | нет — у niri своя прокручиваемая лента колонок |
| Workspaces | только динамические |

**Вывод для дизайна:** поверхности Ambxst под niri делаем **непрозрачными** (или почти), стекло — только у окон приложений через блюр niri.

## 5. Железо: ThinkPad E495

- Ryzen 5 3500U / 7 3700U (или 3 3200U), Vega 8/10 (3) — блюр xray и анимации тянет без проблем.
- Экран 14": **1366×768 TN** или **1920×1080 IPS** — неизвестно какой. Всё проверяем в обоих. TN: низкий контраст и узкие углы — контраст текста держим выше обычного.
- Нужны: батарея, яркость (`brightnessctl`, есть в Ambxst), Wi-Fi, Bluetooth, профили питания (`power-profiles-daemon`).

## 6. Установка на Arch

Официальный установщик (`install.sh`) ставит через AUR-хелпер: `quickshell`, `matugen`, `ttf-phosphor-icons`, `ttf-league-gothic`, `adw-gtk-theme`, `gpu-screen-recorder`, `gradia` и др., затем клонирует Ambxst в `~/.local/src/ambxst`. Наш установщик будет вызывать его, а затем раскладывать наши конфиги.

## 7. Стенд превью

`preview/stand/` — воспроизводимый рендер без железа: Nix-сборка niri 26.04 + Ambxst из исходников, niri вложен в headless weston (llvmpipe), снимки через `grim`. Даёт честные скриншоты в 1366×768 и 1920×1080.
