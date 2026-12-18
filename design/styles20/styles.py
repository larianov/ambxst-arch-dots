"""20 window/panel FORMS. Colors are not chosen here: every form uses the same
palette that matugen generated from the same wallpaper (scheme-tonal-spot, dark).
Only shape varies: bar placement, radii, gaps, borders, shadows, density, type."""
import json, os

P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "palette.json")))

INTER = "Inter:wght@400;500;600;700"
JBM = "JetBrains+Mono:wght@400;700"


def a(hexcol, alpha):
    return hexcol + alpha


def colors():
    return dict(
        bar_bg=P["surface_container"], bar_fg=P["on_surface"], bar_muted=P["on_surface_variant"],
        pop_bg=P["surface_container_high"], pop_fg=P["on_surface"], pop_muted=P["on_surface_variant"],
        win_bg=P["surface"], win_fg=P["on_surface"], win_muted=P["on_surface_variant"],
        term_fg=P["on_surface"], term_muted=P["on_surface_variant"],
        accent=P["primary"], accent2=P["tertiary"], on_accent=P["on_primary"],
        win_active=P["primary"], win_inactive=P["outline_variant"],
        panel_border=P["outline_variant"],
        field_bg=P["surface_container_high"], divider=P["outline_variant"],
        sel_bg=P["secondary_container"], sel_fg=P["on_secondary_container"],
        side_bg=P["surface_container_low"],
        ws_active_bg=P["primary"], ws_active_fg=P["on_primary"],
        muted_tile=P["surface_container_highest"], dock_glyph=P["on_primary"],
        dock_tiles=[P["primary"], P["secondary"], P["tertiary"], P["primary_container"], P["secondary_container"], P["surface_container_highest"]],
        swatches=[P["surface_container_highest"], P["error"], P["tertiary"], P["secondary"], P["primary"], P["primary_container"], P["outline"], P["on_surface"]],
        thumbs=[f"linear-gradient(135deg,{P['primary']},{P['primary_container']})",
                f"linear-gradient(135deg,{P['tertiary']},{P['surface_container_high']})",
                f"linear-gradient(135deg,{P['secondary']},{P['surface']})"],
        bevel_hi=P["outline"], bevel_lo=P["surface_container_lowest"],
    )


def form(**kw):
    d = dict(
        fonts=[INTER, JBM], ui_font="Inter, sans-serif", mono_font="'JetBrains Mono', monospace",
        bar="full", bar_h=34, ws="num", r_small=8, r_panel=14, r_win=12, gap=10, gap_in=None,
        panel_bw=0, panel_shadow="none", win_bw=2, win_shadow="none", note_fill="gray",
    )
    d.update(colors())
    d.update(kw)
    if d.get("gap_in") is None:
        d["gap_in"] = d["gap"]
    return d


SOFT = "0 10px 28px rgba(0,0,0,.45)"

STYLES = [
    form(id="strip", name="Полоса сверху",
         note="Форма: сплошная полоса во всю ширину, окна почти без скруглений, узкие зазоры. Максимум места.\nAmbxst: ✓ всё конфигом.",
         bar="full", bar_h=32, r_small=6, r_panel=0, r_win=4, gap=6, win_bw=1),
    form(id="float", name="Парящая полоса",
         note="Форма: полоса отделена от краёв экрана и скруглена, окна со средним скруглением.\nAmbxst: ✓ всё конфигом (отступ панели, roundness).",
         bar="float", bar_h=36, bar_margin=10, r_panel=14, r_win=12, gap=12, panel_bw=1, win_shadow=SOFT, panel_shadow=SOFT),
    form(id="pills", name="Пилюли",
         note="Форма: панели нет, только отдельные круглые «пилюли». Полностью круглые края, мягкие окна.\nAmbxst: ✓ pillStyle + прозрачная подложка бара.",
         bar="pills", bar_h=36, bar_margin=10, r_small=99, ws_radius=99, r_panel=99, r_win=18, gap=12, win_shadow=SOFT, panel_shadow=SOFT,
         fonts=["Rubik:wght@400;500;600;700", JBM], ui_font="Rubik, sans-serif"),
    form(id="notch", name="Только островок",
         note="Форма: единственный элемент интерфейса — островок сверху по центру. Всё остальное — окна.\nAmbxst: ✓ notch, бар выключен. ~ трей внутри островка — проверю.",
         bar="notch", bar_h=34, notch_w=440, ws="dots", r_panel=18, r_win=16, gap=12, win_shadow=SOFT),
    form(id="frame", name="Рамка экрана",
         note="Форма: экран взят в рамку со скруглёнными внутренними углами, панель вписана в верхний край рамки.\nAmbxst: ✓ frameEnabled + frameThickness.",
         bar="frame", bar_h=36, frame_t=8, frame_r=18, r_win=12, gap=10),
    form(id="left", name="Вертикальная слева",
         note="Форма: узкая панель слева во всю высоту. Экономит высоту, которой на 768 px мало.\nAmbxst: ✓ bar position left.",
         bar="left", bar_w=48, r_panel=0, r_win=8, gap=8, ws="dots"),
    form(id="leftfloat", name="Вертикальная парящая",
         note="Форма: вертикальная панель, отделённая от краёв и скруглённая, как остров.\nAmbxst: ✓ position left + отступ.",
         bar="left", bar_w=50, bar_margin=10, r_panel=18, r_win=16, gap=12, ws="dots", panel_shadow=SOFT, win_shadow=SOFT),
    form(id="bottom", name="Полоса снизу",
         note="Форма: классическая полоса внизу экрана, сверху ничего.\nAmbxst: ✓ position bottom.",
         bar="fullbottom", bar_h=34, r_win=8, gap=8, panel_bw=1),
    form(id="bottomfloat", name="Плавающий блок снизу",
         note="Форма: компактный блок по центру снизу: рабочие столы, часы, трей. Верх экрана свободен.\nAmbxst: ~ бар снизу с containBar; точное центрирование — проверю.",
         bar="bottomfloat", bar_h=40, bar_margin=10, r_panel=20, r_win=14, gap=12, panel_bw=1, panel_shadow=SOFT, win_shadow=SOFT),
    form(id="dock", name="Полоса + док",
         note="Форма: тонкая строка сверху и док с приложениями снизу по центру.\nAmbxst: ✓ bar + dock. ✗ меню приложений в строке нет (под niri нет global menu).",
         bar="mac", bar_h=28, r_panel=18, r_win=12, gap=10, panel_bw=1, win_shadow=SOFT, panel_shadow=SOFT),
    form(id="notchdock", name="Островок + док",
         note="Форма: островок сверху и док снизу, никакой полосы.\nAmbxst: ✓ notch + dock, бар выключен.",
         bar="notchdock", bar_h=34, notch_w=440, ws="dots", r_panel=18, r_win=16, gap=12, win_shadow=SOFT, panel_shadow=SOFT),
    form(id="zerogap", name="Без зазоров",
         note="Форма: окна вплотную, разделены линией в 1 px, ноль скруглений. Самая плотная раскладка.\nAmbxst: ✓ gaps 0, roundness 0.",
         bar="full", bar_h=28, r_small=0, r_panel=0, r_win=0, gap=0, gap_in=1, win_bw=1),
    form(id="airy", name="Много воздуха",
         note="Форма: крупные зазоры, большие скругления, мягкие тени. Спокойно, но тратит место.\nAmbxst: ✓ всё конфигом; внешние отступы — struts в niri.",
         bar="float", bar_h=40, bar_margin=16, r_small=12, r_panel=22, r_win=26, gap=22, gap_in=20, win_bw=0, win_shadow="0 16px 40px rgba(0,0,0,.5)", panel_shadow=SOFT),
    form(id="segments", name="Сегменты-стрелки",
         note="Форма: панель из сегментов со стрелочными краями, окна вплотную.\nAmbxst: ✗ стрелочные края — только мод.",
         bar="segments", bar_h=26, r_small=0, r_panel=0, r_win=0, gap=0, gap_in=2, win_bw=1,
         seg_colors=[(P["primary"], P["on_primary"]), (P["surface_container_highest"], P["on_surface"]), (P["surface_container_high"], P["on_surface"]), (P["secondary_container"], P["on_secondary_container"]), (P["primary"], P["on_primary"])],
         ws_active_bg=P["on_primary"], ws_active_fg=P["primary"], bar_muted=P["on_primary"]),
    form(id="tui", name="TUI-линии",
         note="Форма: всё моноширинное, тонкие рамки-линии, текстовые индикаторы вместо иконок.\nAmbxst: ✓ моно-шрифт, углы 0. ✗ текстовые индикаторы — мод.",
         bar="tui", bar_h=30, ws="bracket", r_small=0, r_panel=0, r_win=0, gap=6, win_bw=1, panel_bw=1,
         fonts=[JBM], ui_font="'JetBrains Mono', monospace"),
    form(id="hard", name="Жёсткие тени",
         note="Форма: толстые рамки 3 px и смещённые тени без размытия — «наклеенные» элементы.\nAmbxst: ✓ рамки; ✓ жёсткая тень окна (shadow в niri). ~ жёсткая тень панелей Ambxst — проверю.",
         bar="pills", bar_h=38, bar_margin=10, r_small=6, r_panel=8, r_win=8, gap=16, panel_bw=3, win_bw=3,
         panel_border=P["on_surface"], win_active=P["on_surface"], win_inactive=P["on_surface"],
         panel_shadow=f"4px 4px 0 {P['primary']}", win_shadow=f"6px 6px 0 {P['primary']}",
         fonts=["Golos+Text:wght@500;600;700", "PT+Mono"], ui_font="'Golos Text', sans-serif", mono_font="'PT Mono', monospace"),
    form(id="halftone", name="Халфтон",
         note="Форма: точечный растр на поверхностях панелей, жирные контуры.\nAmbxst: ✓ halftone — родной стиль поверхностей. ~ на TN-экране точки могут рябить.",
         bar="float", bar_h=38, bar_margin=10, r_small=4, r_panel=6, r_win=6, gap=14, panel_bw=2, win_bw=3,
         pattern=f"radial-gradient({a(P['primary'], '40')} 1px, transparent 1.3px)", pattern_size="5px 5px"),
    form(id="glow", name="Свечение",
         note="Форма: острые углы, активное окно светится цветом акцента, тонкие светящиеся рамки панелей.\nAmbxst: ✓ свечение окна — тень niri цвета primary. ~ свечение панелей — ограничено.",
         bar="full", bar_h=34, ws="bracket", r_small=0, r_panel=0, r_win=0, gap=10, panel_bw=1, panel_border=P["primary"],
         win_shadow=f"0 0 18px {a(P['primary'], '66')}", pop_shadow=f"0 0 0 1px {P['primary']}, 0 0 16px {a(P['primary'], '55')}",
         fonts=["Exo+2:wght@500;600;700", JBM], ui_font="'Exo 2', sans-serif"),
    form(id="soft", name="Мягкий пластик",
         note="Форма: никаких рамок, только мягкие двойные тени — элементы «выдавлены» из поверхности.\nAmbxst: ✗ двойные тени — нужен мод. ✓ без рамок, скругления.",
         bar="pills", bar_h=38, bar_margin=12, r_small=12, r_panel=20, r_win=20, gap=16, win_bw=0,
         panel_shadow=f"5px 5px 12px {P['surface_container_lowest']}, -3px -3px 10px {P['surface_container_highest']}",
         win_shadow=f"8px 8px 18px {P['surface_container_lowest']}, -4px -4px 14px {P['surface_container_highest']}",
         fonts=["Nunito:wght@400;600;700;800", JBM], ui_font="Nunito, sans-serif"),
    form(id="bevel", name="Объёмные скосы",
         note="Форма: панель задач снизу, кнопки и окна со скосами, заголовки окон.\nAmbxst: ✗ скосы и заголовки — большой мод (у niri нет серверных заголовков).",
         bar="bottom", bar_h=36, r_small=0, r_panel=0, r_win=0, gap=10, bevel=True,
         win_titlebar={"bg": P["primary_container"], "bg_off": P["surface_container_highest"], "fg": P["on_primary_container"], "title": "kitty — ~/dots", "title2": "Файлы — Обои"},
         fonts=["PT+Sans:wght@400;700", "PT+Mono"], ui_font="'PT Sans', sans-serif", mono_font="'PT Mono', monospace"),
]

assert len(STYLES) == 20, len(STYLES)
