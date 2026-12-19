"""9 целостных стилей, выделенных из 1827 дотов. Цвета — одна палитра matugen."""
from styles import form, P, JBM

SOFT = "0 12px 30px rgba(0,0,0,.45)"
PSH = "0 4px 14px rgba(0,0,0,.35)"
RUBIK = "Rubik:wght@400;500;600;700"
GRAD = f"linear-gradient(135deg,{P['primary']},{P['tertiary']})"

STYLES = [
    form(id="island", name="Остров",
         note="Идея: нет бара. Вся оболочка — один островок сверху по центру, он раскрывается под музыку, уведомления, громкость. Снизу док. Экран целиком отдан окнам.\n"
              "Где встречается: фирменный стиль Ambxst; похожий островок есть у dux-shell и caelestia. Редкий в целом (десятки дотов), зато самый узнаваемый.\n"
              "Ambxst: ✓ это его родная форма (notch + dock).",
         bar="notchdock", bar_h=40, notch_w=460, ws="dots", island_media=True, r_small=11, r_panel=18, r_win=16, gap=12,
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
    form(id="side", name="Боковая панель",
         note="Идея: бар вертикально слева, во всю высоту, с отступом от краёв. Вся высота экрана остаётся окнам — на 768 px это заметно.\n"
              "Где встречается: редко в waybar (9 дотов), чаще в Quickshell-оболочках: koeqaife, 43PR, glyph-rice, SekaiPop.\n"
              "Ambxst: ✓ bar.position = left.",
         bar="left", bar_w=52, bar_margin=6, ws="dots", r_small=12, ws_radius=12, r_panel=16, r_win=14, gap=10, panel_bw=1, panel_shadow=PSH,
         win_bw=0, ring=2),
    form(id="mac", name="Бар + док",
         note="Идея: раскладка как в macOS — тонкая полоса сверху (время, трей) и док с приложениями снизу.\n"
              "Где встречается: на скриншотах Ambxst, linuxmobile, iNiR, Bruteon.\n"
              "Ambxst: ✓ бар + встроенный док. ✗ глобального меню приложений нет.",
         bar="stripdock", bar_h=40, r_small=12, ws_radius=12, r_panel=18, r_win=12, gap=10, panel_bw=1, panel_shadow=PSH,
         win_bw=0, ring=2, win_shadow=SOFT),
]
INTRO = ("9 стилей выделены из 3240 репозиториев (1827 из них — доты): сгруппировал по сочетанию признаков — где и какой бар, скругление, отступы, рамки, прозрачность, "
         "какая оболочка — и сверил со скриншотами. Каждый макет — целостный стиль, а не вариация пикселей. Цвета везде одинаковые: палитра matugen от одних обоев. "
         "Под каждым: идея, сколько дотов так сделано, и умеет ли это Ambxst. Скажи, какой стиль ближе — потом можно смешивать (например, «Остров» + «Стекло»).")
