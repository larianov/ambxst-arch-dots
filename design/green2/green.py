"""Зелёные концепты: обои, цвета и форма оболочки подчинены одной теме."""
import random
from styles import form

JBM = "JetBrains+Mono:wght@400;700"
INTER = "Inter:wght@400;500;600;700"


def layers(items):
    return "".join(f'<div style="position: absolute; inset: 0; background: {c}; clip-path: polygon({pts})"></div>' for c, pts in items)


def pines(base_y, amp, n, seed, jitter=0.0):
    rnd = random.Random(seed); pts = [f"0% 100%", f"0% {base_y}%"]
    step = 100 / n
    for i in range(n):
        x0 = i * step
        top = base_y - amp * (0.6 + 0.4 * rnd.random())
        pts += [f"{x0 + step * 0.5:.2f}% {top:.1f}%", f"{x0 + step:.2f}% {base_y + jitter * rnd.random():.1f}%"]
    pts += ["100% 100%"]
    return ", ".join(pts)


def pal(bg, surf, surf2, fg, muted, acc, acc2, on_acc, line, win=None, light=False, **kw):
    win = win or bg
    d = dict(bar_bg=surf, bar_fg=fg, bar_muted=muted, pop_bg=surf2, pop_fg=fg, pop_muted=muted,
             win_bg=win, win_fg=fg, win_muted=muted, term_fg=fg, term_muted=muted,
             accent=acc, accent2=acc2, on_accent=on_acc, win_active=acc, win_inactive=line, panel_border=line,
             field_bg=surf2, divider=line, sel_bg=acc + "33", sel_fg=fg, side_bg=surf,
             ws_active_bg=acc, ws_active_fg=on_acc, muted_tile=surf2, dock_glyph=on_acc, dock_tiles=[acc] * 6,
             swatches=[surf2, "#c0583f", acc, acc2, "#d9b44a", "#5f8f7a", muted, fg],
             thumbs=[f"linear-gradient(135deg,{acc},{bg})", f"linear-gradient(135deg,{acc2},{surf2})", f"linear-gradient(135deg,{muted},{bg})"],
             bevel_hi=fg, bevel_lo=bg)
    d.update(kw)
    return d


def g(id_, name, note, palette, **kw):
    d = dict(palette); d.update(kw)
    return form(id=id_, name=name, note=note, **d)


SH = "0 10px 30px rgba(0,0,0,.45)"

STYLES = [
    g("taiga", "Тайга",
      "Тема: ночная хвойная тайга — ярусы ёлок уходят в туман.\nФорма → тема: «рамка экрана». Лес обступает экран со всех сторон, окна — поляна внутри; бар — верхняя кромка леса. Строгие небольшие скругления, без украшательств.\nAmbxst: ✓ frameEnabled + containBar, niri radius 10.",
      pal("#0c1712", "#13241b", "#1b3226", "#dbe8d8", "#93ab95", "#8fc27a", "#c9a86a", "#0c1712", "#2a4434"),
      bar="frame", bar_h=40, frame_t=10, frame_r=16, r_small=8, ws_radius=8, r_panel=12, r_win=10, gap=10, win_bw=0, ring=2,
      wall="background: linear-gradient(180deg,#0b1a17 0%,#1d3a33 38%,#5d7d6c 58%,#22382d 72%,#0a120e 100%)",
      wall_extra=layers([("#1c3428", pines(62, 22, 34, 1)), ("#132519", pines(74, 26, 26, 2)), ("#0a140e", pines(88, 30, 18, 3))])),
    g("swamp", "Болото",
      "Тема: тёмная вода, ряска, кочки, туман над торфом.\nФорма → тема: «кочки». У бара нет подложки — три отдельных скруглённых островка, как кочки на воде; окна тоже мягко скруглены, между ними широкая «вода».\nAmbxst: ✓ бар без подложки (srBarBg прозрачный), roundness 16.",
      pal("#141a10", "#1f2817", "#2a351f", "#e2e6cf", "#a3aa86", "#a9c04a", "#5fa39a", "#141a10", "#3a4629"),
      bar="blocks", bar_h=40, bar_margin=8, r_small=14, ws_radius=14, r_panel=18, r_win=16, gap=16, panel_bw=1, win_bw=0, ring=2, win_shadow=SH,
      wall="background: linear-gradient(180deg,#2c3a2a 0%,#56664a 34%,#2b3a2b 52%,#121a12 100%)",
      wall_extra=('<div style="position: absolute; left: 0; right: 0; top: 54%; bottom: 0; background-image: radial-gradient(#9fb04a 1.4px, transparent 1.6px), radial-gradient(#6f8a36 1px, transparent 1.2px); background-size: 23px 17px, 31px 23px; opacity: .55"></div>'
                  + "".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border-radius: 50%; background: radial-gradient(ellipse at 50% 30%, #4e5f30, #1d2614 70%)"></div>' for x, y, w, h in [(120, 520, 260, 70), (640, 600, 340, 90), (1080, 500, 220, 60), (380, 680, 300, 80)]))),
    g("moss", "Мох",
      "Тема: макро-снимок мха и лишайника — мягко, влажно, бархатно.\nФорма → тема: «круглые пилюли». Всё пухлое и округлое, как подушки мха: бар из пилюль, рабочие столы — кружки, окна со скруглением 22 px, округлый шрифт.\nAmbxst: ✓ roundness 24, pillStyle, niri radius 22.",
      pal("#1b2416", "#26331e", "#314027", "#eef0dc", "#b2b994", "#c5d67a", "#e0b467", "#1b2416", "#3c4c30"),
      bar="pills", bar_h=40, bar_margin=8, r_small=99, ws_radius=99, r_panel=99, r_win=22, gap=14, panel_bw=0, win_bw=0, ring=3, win_shadow=SH,
      fonts=["Comfortaa:wght@500;700", JBM], ui_font="Comfortaa, sans-serif",
      wall="background: radial-gradient(circle at 20% 30%, #6d8a3c 0, transparent 30%), radial-gradient(circle at 70% 60%, #4f6e2e 0, transparent 35%), radial-gradient(circle at 85% 20%, #8aa04c 0, transparent 22%), radial-gradient(circle at 40% 85%, #3a5426 0, transparent 30%), #22301a",
      wall_extra='<div style="position: absolute; inset: 0; background-image: radial-gradient(rgba(214,230,140,.18) 1.2px, transparent 1.5px); background-size: 7px 7px"></div>'),
    g("jungle", "Джунгли",
      "Тема: тропические листья — сочно, густо, ярко-изумрудно.\nФорма → тема: «шторка из бара». Как лист, который разворачивается: центр управления выдвигается из самой полосы одной поверхностью; крупные скругления, смелый акцент.\nAmbxst: ✓ дашборд/панели, enableCorners, roundness 18.",
      pal("#06261c", "#0b3326", "#114233", "#e3f5e8", "#9cc8ad", "#6fe08a", "#f0c94a", "#04261a", "#1d5a45"),
      bar="drawer", bar_h=40, cc=True, cc_attached=True, r_small=14, ws_radius=14, r_panel=20, r_win=18, gap=12, panel_bw=0, win_bw=0, ring=2,
      fonts=["Rubik:wght@400;500;600;700", JBM], ui_font="Rubik, sans-serif",
      wall="background: radial-gradient(circle at 60% 40%, #0f5a3c 0, #062419 70%)",
      wall_extra="".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border-radius: 0 100% 0 100%; transform: rotate({r}deg); background: linear-gradient(135deg,{c1},{c2})"></div>'
                         for x, y, w, h, r, c1, c2 in [(-80, 380, 520, 260, -25, "#1f8a55", "#0b4a2f"), (900, -60, 560, 280, 35, "#22995f", "#0d5236"), (1000, 470, 480, 240, -40, "#156e45", "#08371f"), (300, -120, 420, 220, 15, "#178050", "#0a4229"), (560, 520, 380, 200, 20, "#2aa868", "#0e5b39")])),
    g("fireflies", "Светлячки",
      "Тема: ночной лес, почти чёрный, между стволами светятся светлячки.\nФорма → тема: «островок». Бара нет — один маленький светящийся островок у верхнего края, как светлячок; раскрывается под музыку и уведомления. Активное окно мягко светится.\nAmbxst: ✓ notch, бар скрыт; ✓ свечение окна тенью niri.",
      pal("#050c08", "#0c1811", "#13241a", "#dfeadf", "#8ea592", "#d6f06a", "#f2c76b", "#0a1405", "#1f3326"),
      bar="notch", bar_h=38, notch_w=440, ws="dots", island_media=True, r_small=12, ws_radius=12, r_panel=18, r_win=14, gap=12, panel_bw=1, win_bw=0, ring=0,
      active_shadow="0 0 26px rgba(214,240,106,.35)", no_notif=True,
      wall="background: linear-gradient(180deg,#07120c 0%,#0c1d14 60%,#050a07 100%)",
      wall_extra="".join(f'<div style="position: absolute; left: {x}px; top: 0; bottom: 0; width: {w}px; background: #030805"></div>' for x, w in [(90, 38), (340, 22), (610, 46), (930, 28), (1190, 40)])
                 + "".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: 5px; height: 5px; border-radius: 50%; background: #e4ff7a; box-shadow: 0 0 12px 4px rgba(214,240,106,.55)"></div>' for x, y in [(200, 300), (470, 520), (760, 260), (1060, 610), (1260, 380), (150, 650), (880, 450), (560, 140)])),
    g("herbarium", "Гербарий",
      "Тема: полевой дневник ботаника — бумага, тушь, засушенные листья, этикетки.\nФорма → тема: «линии вместо заливок». Светлая тема: всё нарисовано тонким контуром тушью, бар — этикетка-полоса, текст с засечками, углы почти прямые.\nAmbxst: ✓ светлая тема, рамки 1 px, roundness 2. ~ шрифт с засечками в панели — проверю читаемость.",
      pal("#efe9d8", "#e6dfca", "#ddd5bd", "#22301f", "#5c6650", "#2f5a35", "#a4532d", "#efe9d8", "#8e9478", light=True),
      bar="full", bar_h=38, panel_bw=1, r_small=2, ws_radius=2, r_panel=2, r_win=2, gap=12, win_bw=1, ring=0, ws="squares",
      fonts=["PT+Serif:wght@400;700", "PT+Mono"], ui_font="'PT Serif', serif", mono_font="'PT Mono', monospace",
      wall="background-color: #e9e2cf; background-image: repeating-linear-gradient(0deg, rgba(60,80,50,.08) 0 1px, transparent 1px 28px)",
      wall_extra="".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border: 1.5px solid #3f6a43; border-radius: 0 100% 0 100%; transform: rotate({r}deg)"></div>' for x, y, w, h, r in [(980, 420, 220, 110, -30), (1080, 560, 160, 80, 20), (140, 560, 200, 100, 40)])),
    g("phosphor", "Фосфорный терминал",
      "Тема: зелёный люминофор старого монитора, строки развёртки.\nФорма → тема: «терминал». Оболочка как программа в терминале: моноширинный шрифт, линии-рамки, текстовые индикаторы, никаких скруглений.\nAmbxst: ✓ моно-шрифт, углы 0, рамки. ✗ текстовые индикаторы вместо иконок — мод.",
      pal("#030a05", "#06120a", "#0a1a0f", "#7dff9a", "#3fae5c", "#7dff9a", "#d7ff7a", "#031006", "#1b5a2c"),
      bar="tui", bar_h=30, ws="bracket", r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=6, win_bw=1, panel_bw=1, ring=0,
      fonts=[JBM], ui_font="'JetBrains Mono', monospace",
      wall="background: radial-gradient(ellipse at 50% 50%, #0b2413 0, #020604 85%)",
      wall_extra='<div style="position: absolute; inset: 0; background: repeating-linear-gradient(0deg, rgba(125,255,154,.05) 0 1px, transparent 1px 3px)"></div>'),
    g("jade", "Нефрит",
      "Тема: полированный нефрит — гладкий камень с глубиной и мягким бликом.\nФорма → тема: «одна капсула». Цельная гладкая капсула по центру сверху, как отшлифованный камень; окна с аккуратным средним скруглением, ничего лишнего по краям.\nAmbxst: ~ бар без подложки с группами в центре — проверю; roundness 99.",
      pal("#0d2622", "#14342e", "#1b433b", "#e0f2ec", "#9cc4b8", "#7fd6bd", "#d9c48a", "#062019", "#2b5a50"),
      bar="capsule", bar_h=40, bar_margin=8, r_small=12, ws_radius=99, r_panel=99, r_win=14, gap=12, panel_bw=1, win_bw=0, ring=2,
      wall="background: radial-gradient(ellipse at 30% 25%, #4fa892 0, transparent 35%), radial-gradient(ellipse at 70% 80%, #1f6b5c 0, transparent 45%), linear-gradient(160deg,#16463d,#0a201c)",
      wall_extra='<div style="position: absolute; left: 180px; top: 90px; width: 600px; height: 200px; border-radius: 50%; background: radial-gradient(ellipse, rgba(255,255,255,.14), transparent 70%); transform: rotate(-12deg)"></div>'),
    g("fog", "Сосновый туман",
      "Тема: утренний туман в бледно-зелёном сосняке, всё приглушено.\nФорма → тема: «парящая полоса». Лёгкая тонкая полоса отделена от краёв, как туман над лесом; светлая приглушённая тема, тонкие рамки, много воздуха.\nAmbxst: ✓ поведение по умолчанию без рамки, светлая тема.",
      pal("#e4eae1", "#d8e0d4", "#cbd5c6", "#223026", "#56665a", "#3f7a55", "#8a6d3b", "#f2f6ef", "#a7b5a5", light=True, win="#eef2eb"),
      bar="float", bar_h=40, bar_margin=8, r_small=10, ws_radius=10, r_panel=14, r_win=12, gap=14, panel_bw=1, win_bw=1, ring=0,
      wall="background: linear-gradient(180deg,#eef2ec 0%,#cfd9cc 50%,#b8c6b6 100%)",
      wall_extra=layers([("#a9b9a6", pines(60, 14, 40, 7)), ("#8fa38d", pines(72, 18, 30, 8)), ("#6f866f", pines(86, 22, 20, 9))])),
    g("olive", "Хаки",
      "Тема: полевое снаряжение — олива, хаки, трафаретные надписи, камуфляж.\nФорма → тема: «контуры и жёсткие тени». Угловато и прочно: толстые контуры, смещённые тени без размытия, трафаретный шрифт капсом.\nAmbxst: ✓ толстые рамки поверхностей, ✓ жёсткая тень окна (niri). ~ тени панелей — проверю.",
      pal("#2a2d1c", "#3a3f26", "#474d2f", "#ece7cf", "#b6b18c", "#d6c35a", "#c2703a", "#22240f", "#11130a"),
      bar="blocks", bar_h=40, bar_margin=8, r_small=2, ws_radius=2, r_panel=3, r_win=3, gap=16, panel_bw=3, win_bw=3, ring=0,
      win_active="#11130a", win_inactive="#11130a", panel_shadow="4px 4px 0 #11130a", win_shadow="6px 6px 0 #11130a",
      fonts=["Russo+One", JBM], ui_font="'Russo One', sans-serif",
      wall="background: radial-gradient(ellipse at 20% 30%, #5b6136 0 18%, transparent 19%), radial-gradient(ellipse at 70% 20%, #7a7448 0 14%, transparent 15%), radial-gradient(ellipse at 55% 70%, #3d4224 0 22%, transparent 23%), radial-gradient(ellipse at 85% 75%, #6a6a3c 0 16%, transparent 17%), radial-gradient(ellipse at 30% 85%, #24271a 0 15%, transparent 16%), #4e5530"),
    g("roots", "Корни мангров",
      "Тема: мангровые заросли — корни сплетаются у кромки тёмной воды.\nФорма → тема: «угловые ушки». Бар растёт из двух верхних углов экрана, как корни из берегов, центр верха пустой — видно «небо» обоев; вогнутые скругления на стыках.\nAmbxst: ~ screen corners есть, разрыв бара посередине — проверю.",
      pal("#0b1a18", "#122624", "#19332f", "#d9ebe4", "#8fb0a6", "#5fd0a8", "#d8b46a", "#062018", "#24433d"),
      bar="ears", bar_h=38, r_small=10, ws_radius=10, r_panel=16, r_win=14, gap=12, panel_bw=0, win_bw=0, ring=2,
      wall="background: linear-gradient(180deg,#1c3b36 0%,#2e5a50 45%,#0c1b18 62%,#081210 100%)",
      wall_extra="".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {w}px; border-radius: 50%; border: {t}px solid #06100e; clip-path: inset(0 0 50% 0)"></div>' for x, y, w, t in [(60, 380, 300, 14), (260, 420, 260, 10), (700, 400, 340, 16), (980, 430, 280, 12), (1150, 390, 260, 10), (480, 450, 220, 9)])),
]
INTRO = ("11 концептов в зелёном: лес, болото, мох, джунгли, ночь, бумага, терминал, камень, туман, хаки, мангры. В каждом обои, цвета и форма оболочки подчинены одной теме: "
         "островок, полоса, кочки или рамка выбраны потому, что так выглядит сама тема. Панель везде сверху, дока нет. "
         "Цвета тут подобраны под обои вручную; в настоящей системе их выдаст matugen из таких же обоев — оттенки будут близкими. Под каждым: тема, почему такая форма, умеет ли Ambxst.")
