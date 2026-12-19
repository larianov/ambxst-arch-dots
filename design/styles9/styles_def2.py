"""9 целостных стилей, выделенных из 1827 дотов. Цвета — одна палитра matugen."""
from styles import form, P, JBM, a

SOFT = "0 12px 30px rgba(0,0,0,.45)"
PSH = "0 4px 14px rgba(0,0,0,.35)"
RUBIK = "Rubik:wght@400;500;600;700"
GRAD = f"linear-gradient(135deg,{P['primary']},{P['tertiary']})"

STYLES = [
    form(id="island", name="Остров",
         note="Идея: нет бара. Вся оболочка — один островок сверху по центру, он раскрывается под музыку, уведомления, громкость. Больше ничего: экран целиком отдан окнам.\n"
              "Где встречается: фирменный стиль Ambxst; похожий островок есть у dux-shell и caelestia. Редкий в целом (десятки дотов), зато самый узнаваемый.\n"
              "Ambxst: ✓ его родная форма (notch), бар спрятан.",
         bar="notch", bar_h=40, notch_w=460, ws="dots", island_media=True, r_small=11, r_panel=18, r_win=16, gap=12,
         panel_bw=1, panel_shadow=PSH, win_bw=0, ring=2, win_shadow=SOFT, no_notif=True),
    form(id="material", name="Material You оболочка",
         note="Идея: готовая «оболочка-приложение». Парящий бар, крупные скругления, окна без рамок, справа выезжает центр управления: переключатели, слайдеры, плеер, уведомления.\n"
              "Где встречается: 378 дотов — noctalia, caelestia, DankMaterialShell, end-4 и Quickshell + matugen. Самая быстрорастущая группа.\n"
              "Ambxst: ✓ это его же класс (дашборд, панели).",
         bar="float", bar_h=44, bar_margin=6, r_small=12, ws_radius=99, r_panel=20, r_win=18, gap=12, panel_bw=0, panel_shadow=PSH, win_bw=0, ring=2, cc=True),
    form(id="rice", name="Классический Hyprland-райс",
         note="Идея: прозрачный бар, модули — отдельные «таблетки». Окна со скруглением, градиентная рамка из двух акцентов, тени.\n"
              "Где встречается: 152 дота с баром-таблетками, 117 с градиентной рамкой. JaKooLit, Panacea, ML4W — главные представители.\n"
              "Ambxst: ✓ бар без подложки + niri active-gradient + тени.",
         bar="blocks", bar_h=40, bar_margin=6, r_small=10, ws_radius=10, r_panel=12, r_win=10, gap=10, panel_bw=1, panel_shadow=PSH,
         win_bw=2, ring=0, win_gradient=GRAD, win_shadow=SOFT),
    form(id="minimal", name="Минималистичный тайлинг",
         note="Идея: ничего лишнего. Прямые углы, тонкая рамка у всех окон, окна почти вплотную, сплошная полоса бара, моноширинный шрифт везде. Никаких теней и прозрачности.\n"
              "Где встречается: 78 дотов по конфигам; среди популярных (300+ звёзд) квадратные углы у каждого четвёртого. yami, Unit-3, linuxmobile.\n"
              "Ambxst: ✓ roundness 0, рамка niri 1 px. ~ бар Ambxst выше (44 px), чем обычно в этом стиле.",
         bar="full", bar_h=40, ws="bracket", r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=4, panel_bw=1, win_bw=1, ring=0,
         fonts=[JBM], ui_font="'JetBrains Mono', monospace"),
    form(id="glass", name="Стекло",
         note="Идея: окна полупрозрачные, за ними размытые обои; бар тоже полупрозрачный. Рабочий стол «просвечивает» через всё.\n"
              "Где встречается: 215 дотов (размытие + полупрозрачность). Exo, Nyxuri, dux-shell.\n"
              "Ambxst: ✓ окна — niri opacity + background-effect blur. ~ панели Ambxst можно сделать полупрозрачными, но без размытия. Нагрузка на Vega 8 — проверю.",
         bar="float", bar_h=44, bar_margin=6, r_small=12, ws_radius=12, r_panel=16, r_win=14, gap=10, panel_bw=1, panel_shadow=PSH,
         win_bw=0, ring=2, inactive_alpha=0.72, glass_all=True, bar_bg=P["surface_container"] + "c0"),
    form(id="cozy", name="Мягкий, уютный",
         note="Идея: всё круглое и пухлое. Бар из полностью круглых пилюль, очень крупные скругления окон, просторные отступы, округлый шрифт, мягкие тени.\n"
              "Где встречается: 77 дотов со скруглением больше 16 px, в основном маленькие репозитории (там такие углы в 2,5 раза чаще).\n"
              "Ambxst: ✓ roundness 24, бар без подложки, niri radius 22.",
         bar="pills", bar_h=40, bar_margin=8, r_small=99, ws_radius=99, r_panel=99, r_win=24, gap=16, panel_bw=0, panel_shadow=SOFT,
         win_bw=0, ring=3, win_shadow=SOFT, fonts=[RUBIK, JBM], ui_font="Rubik, sans-serif"),
    form(id="widgets", name="Виджеты на рабочем столе",
         note="Идея: рабочий стол — это приборная панель. Карточки-бенто: большие часы, календарь, погода, загрузка системы, плеер. Окна занимают только часть экрана.\n"
              "Где встречается: 172 дота на eww/AGS, на скриншотах — Panacea, glyph-rice, iNiR, Trendorin, dhrruvsharma.\n"
              "Ambxst: ✗ своих виджетов на рабочем столе нет (только иконки). Возможно только через свой QML-мод — отдельная работа.",
         bar="float", bar_h=44, bar_margin=6, r_small=12, ws_radius=12, r_panel=18, r_win=16, gap=12, panel_bw=1, panel_shadow=PSH,
         win_bw=0, ring=2, layout="widgets", no_notif=True),
    form(id="barnotch", name="Полоса + островок",
         note="Идея: обычная полоса сверху, а в её центре — выступающий островок с часами, который раскрывается под музыку и уведомления. Так выглядит Ambxst из коробки.\n"
              "Где встречается: Ambxst, dux-shell; островок-«чёлка» — тренд Quickshell-оболочек.\n"
              "Ambxst: ✓ настройки по умолчанию (bar + notch).",
         bar="barnotch", bar_h=44, bar_margin=6, notch_w=280, r_small=11, ws_radius=11, r_panel=14, r_win=12, gap=10, panel_bw=1, panel_shadow=PSH, win_bw=0, ring=2),
    form(id="frame", name="Рамка экрана",
         note="Идея: экран взят в сплошную рамку цвета поверхности со скруглёнными внутренними углами; бар — утолщённый верхний край этой рамки. Окна лежат «внутри экрана».\n"
              "Где встречается: SekaiPop, Ambxst (frame), caelestia.\n"
              "Ambxst: ✓ frameEnabled + containBar.",
         bar="frame", bar_h=40, frame_t=8, frame_r=18, r_small=10, ws_radius=10, r_panel=14, r_win=12, gap=10, win_bw=0, ring=2),
    form(id="zen", name="Дзен: бар спрятан",
         note="Идея: на экране только окна. Бар и островок выезжают, когда подводишь курсор к верхнему краю; в покое видна лишь тонкая полоска-подсказка.\n"
              "Где встречается: минималистичные niri-доты с автоскрытием (serpantinum, hakuspace), фокус-режимы оболочек.\n"
              "Ambxst: ✓ hoverToReveal.",
         bar="hidden", outline_col=P["outline"], r_small=12, ws_radius=12, r_panel=16, r_win=14, gap=8, win_bw=0, ring=2, no_notif=True),
    form(id="neon", name="Неон",
         note="Идея: тёмный, острый, светящийся. Прямые углы, активное окно светится цветом акцента, тонкие светящиеся линии панелей, технический шрифт.\n"
              "Где встречается: киберпанк-доты (Cybersnake, CyberArch, HyprNova).\n"
              "Ambxst: ✓ свечение окна — тень niri цвета primary без смещения. ~ свечение панелей Ambxst ограничено.",
         bar="full", bar_h=40, ws="bracket", r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=12, panel_bw=1, panel_border=P["primary"], win_bw=1,
         win_inactive=P["outline_variant"], ring=0, active_shadow=f"0 0 22px {a(P['primary'], '88')}", pop_shadow=f"0 0 0 1px {P['primary']}, 0 0 16px {a(P['primary'], '55')}",
         fonts=["Exo+2:wght@500;600;700", JBM], ui_font="'Exo 2', sans-serif"),
    form(id="brutal", name="Брутализм",
         note="Идея: толстые чёрные контуры, смещённые тени без размытия, плоские заливки — элементы как наклеенные стикеры.\n"
              "Где встречается: Bruteon и необрутализм в веб-дизайне.\n"
              "Ambxst: ✓ толстая рамка поверхностей. ✓ жёсткая тень окна (niri shadow softness 0 + offset). ~ жёсткие тени панелей Ambxst — проверю.",
         bar="blocks", bar_h=40, bar_margin=8, r_small=6, ws_radius=6, r_panel=8, r_win=8, gap=16, panel_bw=3, win_bw=3, ring=0,
         panel_border=P["on_surface"], win_active=P["on_surface"], win_inactive=P["on_surface"],
         panel_shadow=f"4px 4px 0 {P['primary']}", win_shadow=f"6px 6px 0 {P['primary']}",
         fonts=["Golos+Text:wght@500;600;700", "PT+Mono"], ui_font="'Golos Text', sans-serif", mono_font="'PT Mono', monospace"),
    form(id="dots", name="Точечный растр",
         note="Идея: монохромная техно-эстетика в духе Nothing OS: точечный растр на поверхностях, точки вместо номеров рабочих столов, моноширинный текст капсом, минимум акцента.\n"
              "Где встречается: glyph-rice, Trendorin.\n"
              "Ambxst: ✓ halftone — родной стиль поверхностей Ambxst. ~ на 768p точки могут рябить — проверю.",
         bar="float", bar_h=44, bar_margin=6, ws="dots", r_small=8, ws_radius=8, r_panel=12, r_win=12, gap=12, panel_bw=1, win_bw=1, ring=0,
         win_active=P["on_surface_variant"], pattern=f"radial-gradient({a(P['on_surface'], '30')} 1px, transparent 1.3px)", pattern_size="5px 5px",
         clock_ls="2px", fonts=[JBM], ui_font="'JetBrains Mono', monospace"),
    form(id="tui", name="Терминальный (TUI)",
         note="Идея: оболочка выглядит как программа в терминале: моноширинный шрифт, тонкие линии-разделители, текстовые индикаторы «cpu 12% │ mem 3.1G» вместо иконок.\n"
              "Где встречается: доты, выросшие из i3/tmux (nickjj, linux-retroism в тёмном режиме).\n"
              "Ambxst: ✓ моно-шрифт, углы 0. ✗ текстовые индикаторы вместо иконок — нужен мод.",
         bar="tui", bar_h=30, ws="bracket", r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=6, win_bw=1, panel_bw=1, ring=0,
         fonts=[JBM], ui_font="'JetBrains Mono', monospace"),
    form(id="segments", name="Сегменты-стрелки",
         note="Идея: бар из цветных сегментов со стрелочными краями (как powerline в терминале), окна вплотную.\n"
              "Где встречается: старая школа waybar/polybar, до сих пор популярна в маленьких дотах.\n"
              "Ambxst: ✗ стрелочные края — только мод.",
         bar="segments", bar_h=28, r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=0, gap_in=2, win_bw=1, ring=0,
         seg_colors=[(P["primary"], P["on_primary"]), (P["surface_container_highest"], P["on_surface"]), (P["surface_container_high"], P["on_surface"]), (P["secondary_container"], P["on_secondary_container"]), (P["primary"], P["on_primary"])],
         ws_active_bg=P["on_primary"], ws_active_fg=P["primary"], bar_muted=P["on_primary"]),
    form(id="retro", name="Ретро-скосы",
         note="Идея: интерфейс конца 90-х: объёмные скосы у кнопок и окон, заголовки окон с кнопками, полоса сверху.\n"
              "Где встречается: linux-retroism.\n"
              "Ambxst: ✗ скосы и заголовки окон — большой мод (niri не рисует заголовки).",
         bar="float", bar_h=36, bar_margin=0, r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=10, bevel=True, ring=0,
         win_titlebar={"bg": P["primary_container"], "bg_off": P["surface_container_highest"], "fg": P["on_primary_container"], "title": "kitty — ~/dots", "title2": "Файлы — Обои"},
         fonts=["PT+Sans:wght@400;700", "PT+Mono"], ui_font="'PT Sans', sans-serif", mono_font="'PT Mono', monospace"),
]
INTRO = ("16 стилей, все с панелью сверху и без дока. Первые 7 выделены по конфигам 1827 дотов (там есть цифры), остальные 9 — по скриншотам и Ambxst; у редких стилей это прямо указано. "
         "Цвета везде одинаковые: палитра matugen от одних обоев. Под каждым: идея, где встречается, умеет ли Ambxst (✓ / ~ / ✗). Стили можно смешивать.")
