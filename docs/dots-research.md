# Исследование популярных дотов (формы, без цветов)

## Охват
- Найдено через поиск GitHub (по звёздам): 80 репозиториев ("niri dotfiles", "niri rice", "hyprland dotfiles", "quickshell", "niri config").
- Отобрано и склонировано (README + конфиги hypr/niri/waybar): 57.
- Скриншоты просмотрены: 45, из них информативных около 40 (JaKooLit, prasanthrangan, elifouts, Persona, ashell без полезного вида).
- Числовые параметры извлечены из конфигов: 16 репозиториев. У Quickshell-оболочек (end-4, noctalia, caelestia, koeqaife, NibrasShell) значения лежат в QML/JSON, не извлекались.
- Без скриншотов (хосты заблокированы: github user-attachments, imgur и др.): end-4, caelestia, dux-shell, ML4W, noctalia, CyberArch, Exo, Tide-island.

## Визуальные паттерны (из ~40 информативных скриншотов)
| Паттерн | Кол-во | Примеры |
|---|---|---|
| Тонкий верхний бар | 17 | Ambxst, Axenide, ArchEclipse, Cybersnake, Bruteon, Trendorin, dusky, flickowoa, hakuspace, koeqaife, linkfrg, mel-edo, nickjj, iNiR, HyprNova, vyrx, serpantinum |
| Виджеты/bento-карточки на рабочем столе | 8 | Panacea, impasto, glyph-rice, dhrruvsharma, iNiR, NibrasShell, SekaiPop, Trendorin |
| Плавающие окна, большие отступы, мягкие тени | 6 | flickowoa, Bruteon, rumda, symphony, iNiR, linuxmobile |
| Вертикальный бар слева | 5 | 43PR, glyph-rice, SekaiPop, qxb3, koeqaife |
| Material You (цвета от обоев) | 5 | koeqaife, NibrasShell, end-4, caelestia, noctalia |
| Dock снизу | 4 | Ambxst, linuxmobile, iNiR, Bruteon |
| Правая панель центра управления | 4 | linkfrg, koeqaife, mel-edo, snes19xx |
| Бар-«таблетки» группами | 2 | Bruteon, flickowoa |
| Монохром/точечный (Nothing OS) | 2 | glyph-rice, Trendorin |
| Нижний бар | 1 | nucleus |
| Рамка вокруг экрана | 1 | SekaiPop |
| Брутализм (толстые рамки) | 1 | Bruteon |
| Ретро-скосы | 1 | linux-retroism |

## Числа из конфигов (16 репозиториев)
- Скругление окон: 9 скруглённых (8–20 px, чаще 12–16: Panacea 12/14, JaKooLit 10, Exo 20, dhrruvsharma 16, dux 12, hakuspace 12, rumda 8, linkfrg 15, iNiR 16) против 5 прямых, radius 0 (yami, linux-retroism, Nyxuri, linuxmobile, Unit-3).
- Отступы niri: 16 px чаще всего (Panacea, dhrruvsharma, Nyxuri, linkfrg); iNiR 25; yami 8; Exo 5; dux 4; serpantinum 4.
- Отступы Hyprland (внутр/внешн): 4/8 (Panacea, Unit-3), 2/4, 2/5, 5/5, 5/10, 9/45.
- Рамка окна в niri: border off + focus-ring 2 px у 4 (Panacea, dhrruvsharma, dux, linkfrg), ring 1 у Exo, всё выключено у 4 (serpantinum, iNiR, Nyxuri, hakuspace), border 2 у 1 (yami).
- Hyprland border: 1–2 px (rumda 3).
- Struts в niri: 5 из 11 (Panacea, yami, dux, linkfrg, iNiR).
- Тени: включены у 5 (JaKooLit, Exo, Nyxuri, rumda, linkfrg), явно выключены у 2.
- Блюр: включён у 5 (Panacea, JaKooLit, Exo, dux, Nyxuri), явно выключен у 3 (flickowoa, rumda, Unit-3).
- Waybar: top, radius 0 (AmadeusWM, Unit-3).

---
# Расширенный проход (v2)
Поиск: 18 запросов (темы niri, hyprland-dotfiles, hyprland-rice, quickshell, unixporn и др.) × 4 диапазона звёзд (300+, 50–299, 10–49, 2–9).
Найдено 4069 уникальных репозиториев, обновлённых после 2025-06: 3240 (133 / 342 / 654 / 2111 по диапазонам). Все склонированы.
Доты (есть конфиг WM или бара): 1827. Конфиг Hyprland с параметрами: 509, niri: 244, waybar: 430.
Полная статистика: `research/stats.txt`, скрипты: `research/`.
