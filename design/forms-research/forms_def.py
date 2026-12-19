"""Формы по исследованию 1827 дотов. Одна база (статистическая медиана, приведённая к
возможностям Ambxst), каждый ряд меняет ровно одну ось. Цвета — палитра matugen."""
from styles import form, P, INTER, JBM

SOFT = "0 10px 28px rgba(0,0,0,.45)"
PANEL_SH = "0 4px 14px rgba(0,0,0,.35)"

# База: бар Ambxst сверху, «плавающий» с его фиксированным отступом 4 px и высотой 44 px,
# roundness 11 (медиана niri), окна r 11, зазор 10, кольцо фокуса 2 px, без рамок, без теней.
BASE = dict(bar="float", bar_h=44, bar_margin=4, r_small=11, ws_radius=11, r_panel=11, r_win=11, gap=10,
            panel_bw=1, panel_shadow=PANEL_SH, win_bw=0, ring=2, win_shadow="none")


def v(id_, name, note, **kw):
    d = dict(BASE); d.update(kw)
    return form(id=id_, name=name, note=note, **d)


def radius(r):
    return dict(r_small=min(r, 11) if r < 99 else 99, ws_radius=r, r_panel=r, r_win=r)


AMB_OK = "Ambxst/niri: ✓"
ROWS = [
    ("A · Где бар",
     "waybar в 430 дотах: сверху 88%, снизу 9%, слева 2%. Вертикальный бар чаще встречается в Quickshell-оболочках (koeqaife, 43PR, glyph-rice, SekaiPop). "
     "На 768 px по высоте вертикальный бар экономит 52 px высоты.",
     [v("top", "сверху · база", "База. 88% дотов.\n" + AMB_OK + " bar.position = top."),
      v("bottom", "снизу", "9% дотов.\n" + AMB_OK + " bar.position = bottom.", bar="floatbottom"),
      v("left", "слева", "2% waybar, чаще в Quickshell-оболочках. Освобождает высоту.\n" + AMB_OK + " bar.position = left.", bar="left", bar_w=48, bar_margin=4, ws="dots")]),
    ("B · Подложка бара",
     "Прозрачный фон бара с модулями-блоками — 41% waybar-дотов. Бар с отступом от краёв — 33%. Сплошная полоса — остальные. "
     "Островок по центру — фирменный элемент Ambxst, в niri-дотах встречается редко.",
     [v("floatbar", "полоса с отступом · база", "База. Так Ambxst рисует бар по умолчанию: отступ 4 px, рамка 1 px, тень.\n" + AMB_OK),
      v("fullbar", "во всю ширину", "Сплошная полоса без отступов, срастается с краем экрана.\nAmbxst: ~ через frameEnabled + containBar (полоса становится частью рамки экрана толщиной 1–2 px).", bar="full", bar_h=40, panel_bw=0),
      v("blocks", "прозрачная, модули блоками", "41% дотов. Фон бара прозрачный, каждая группа модулей — отдельный блок.\n" + AMB_OK + " srBarBg.opacity = 0, блоки берут roundness.", bar="blocks", bar_h=40, bar_margin=4, panel_bw=1),
      v("notch", "только островок", "Один островок сверху по центру, бар скрыт.\nAmbxst: ~ notch есть всегда; бар прячется через hoverToReveal (появляется при наведении на край).", bar="notch", bar_h=40, notch_w=460, ws="dots", panel_bw=1)]),
    ("C · Скругление",
     "Одна ручка для всего: roundness Ambxst (бар, меню, уведомления) и радиус окон niri. Распределение niri (166 дотов): 0 — 9%, 1–5 — 11%, 6–9 — 19%, "
     "10–12 — 31%, 13–16 — 14%, 17–24 — 14%. Hyprland (484): 0 — 13%, 10–12 — 29%. Популярные доты (300+ звёзд) квадратные в 25% случаев, маленькие — в 10%.",
     [v("r0", "0 px", "Прямые углы. 9–13% дотов, у популярных — 25%.\n" + AMB_OK, **radius(0)),
      v("r6", "6 px", "Лёгкое скругление. ~19% niri-дотов.\n" + AMB_OK, **radius(6)),
      v("r11", "11 px · база", "Медиана niri. Самая частая корзина 10–12 px (30%).\n" + AMB_OK, **radius(11)),
      v("r16", "16 px", "13–16 px — 14%.\n" + AMB_OK, **radius(16)),
      v("r22", "22 px", "17–24 px — 14%, чаще у маленьких дотов.\n" + AMB_OK, **radius(22))]),
    ("D · Зазоры между окнами",
     "niri (153 дота): 4–6 px — 18%, 7–10 — 27%, 11–16 — 35%. Hyprland: между окнами чаще всего 8–12 px (gaps_in 4–6 — 57%), от краёв — 10 px.",
     [v("g4", "4 px", "Плотно. 18% niri-дотов. Больше места на 14\".\n" + AMB_OK + " niri layout.gaps.", gap=4),
      v("g10", "10 px · база", "Медиана niri и Hyprland.\n" + AMB_OK, gap=10),
      v("g16", "16 px", "Самая частая корзина niri (35%): Panacea, dhrruvsharma, linkfrg, Nyxuri.\n" + AMB_OK, gap=16)]),
    ("E · Как выделено активное окно",
     "niri (244): обычная рамка выключена у 62%, кольцо фокуса включено у 55% (чаще 2 и 4 px), всё выключено — 45%. "
     "Hyprland (420): рамка 2 px — 45%. Градиентная рамка: Hyprland 30%, niri 18%.",
     [v("ring", "кольцо 2 px · база", "Кольцо только у активного окна, неактивные без обводки.\n" + AMB_OK + " niri focus-ring width 2."),
      v("border", "рамка на всех окнах", "Рамка 2 px у всех окон: активная — акцентом, неактивные — приглушённым цветом. Типично для Hyprland.\n" + AMB_OK + " niri border width 2.", ring=0, win_bw=2),
      v("grad", "градиентная рамка", "Активное окно — градиент двух акцентов matugen. 30% Hyprland, 18% niri.\n" + AMB_OK + " niri active-gradient.", ring=0, win_bw=2,
        win_gradient=f"linear-gradient(135deg,{P['primary']},{P['tertiary']})"),
      v("none", "без выделения", "Ни рамки, ни кольца: активное окно отличается только содержимым. 45% niri-дотов.\n" + AMB_OK, ring=0)]),
    ("F · Глубина",
     "Тени: Hyprland 76% из указавших, niri 22%. Неактивные окна полупрозрачные: Hyprland 53%, niri 34%. Размытие за окнами: Hyprland 87%, niri 32% "
     "(niri 26.04 умеет background-effect). Размытие за панелями Ambxst на niri невозможно.",
     [v("flat", "плоско · база", "Без теней и прозрачности.\n" + AMB_OK),
      v("shadow", "мягкие тени", "Тень под каждым окном.\n" + AMB_OK + " niri layout.shadow on.", win_shadow=SOFT),
      v("glass", "неактивные прозрачные + размытие", "Неактивные окна 85% непрозрачности, за ними размытые обои.\n" + AMB_OK + " niri window-rule opacity + background-effect blur. Нагрузка на Vega 8 — проверю.", inactive_alpha=0.85)]),
]
STYLES = [s for _, _, items in ROWS for s in items]
INTRO = ("Источник: 3240 репозиториев из поиска GitHub (все диапазоны звёзд, от 2 до 16 000), 1827 из них — доты; параметры взяты из 509 конфигов Hyprland, 244 niri, 430 waybar. "
         "База — статистическая медиана, приведённая к тому, что умеет Ambxst (бар 44 px с отступом 4 px — это его фиксированная геометрия; медиана waybar — 32 px). "
         "Каждый ряд меняет одну ось, остальное как в базе. Цвета не выбираются: везде одна палитра matugen от одних обоев. Выбери вариант в каждом ряду.")
