"""Две доски Bioma (AkusenArcade/Bioma): мембрана сверху из трёх тканей, организмы, раскрытая ячейка.
Значения взяты из docs/design/tokens.css: радиус панели 20, ячейка 40 px, отступ от края 12, стекло rgba(37,45,31,.72) с blur 20."""
from green import pal, g

W, H = 1366, 768
SUN = '<circle cx="12" cy="12" r="4"></circle><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"></path>'
DL = '<path d="M12 4v11"></path><path d="M7 10l5 5 5-5"></path><path d="M5 20h14"></path>'
HUMAN = "'IBM Plex Serif', serif"
MACHINE = "Orbitron, sans-serif"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:wght@400;500;600&amp;family=Orbitron:wght@500;600;700&amp;family=JetBrains+Mono:wght@400;700&amp;display=swap" rel="stylesheet">'


def glass(B, r=20, extra=""):
    return (f"background: {B['glass']}; backdrop-filter: blur(20px) saturate(1.2); -webkit-backdrop-filter: blur(20px) saturate(1.2); "
            f"border: 1px solid {B['line']}; border-radius: {r}px; box-shadow: inset 0 1px 0 rgba(136,167,114,.55), 0 14px 28px rgba(0,0,0,.45); {extra}")


def ico(path, c, s=18, sw=1.6):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" style="fill: none; stroke: {c}; stroke-width: {sw}; stroke-linecap: round; stroke-linejoin: round">{path}</svg>'


def cell(B, inner, pad="0 12px", w=None):
    ww = f"width: {w}px; justify-content: center; " if w else ""
    return (f'<div style="height: 36px; box-sizing: border-box; display: flex; align-items: center; gap: 8px; padding: {pad}; {ww}'
            f'background: {B["cell"]}; border: 1px solid {B["line"]}; border-radius: 99px; box-shadow: inset 0 1px 0 rgba(136,167,114,.5)">{inner}</div>')


def tissue(B, cells, x=None, right=None, center=False):
    pos = f"left: 50%; transform: translateX(-50%)" if center else (f"left: {x}px" if x is not None else f"right: {right}px")
    return (f'<div style="position: absolute; top: 12px; {pos}; height: 40px; box-sizing: border-box; padding: 2px; display: flex; gap: 2px; '
            f'background: {B["tissue"]}; border-radius: 99px; backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px)">{"".join(cells)}</div>')


def membrane(B):
    t, p, m = B["text"], B["primary"], B["muted"]
    ws = cell(B, ico('<rect x="5" y="5" width="14" height="5" rx="2"></rect><rect x="5" y="14" width="14" height="5" rx="2"></rect>', p, 16)
              + f'<span style="font-family: {MACHINE}; font-weight: 600; font-size: 14px; color: {t}">3</span>')
    dial = (f'<div style="width: 18px; height: 18px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid {p}; '
            f'background: conic-gradient({p} 0 62%, transparent 62%); position: relative"></div>')
    clock = cell(B, f'<span style="font-family: {HUMAN}; font-size: 16px; color: {t}">14:32</span>{dial}', "0 14px")
    shot = cell(B, ico('<path d="M4 8V5h3M17 5h3v3M20 16v3h-3M7 19H4v-3"></path><circle cx="12" cy="12" r="3"></circle>', p, 16), "0", 36)
    bars = "".join(f'<div style="width: 6px; height: {h}px; border-radius: 3px; background: {c}"></div>'
                   for h, c in [(14, "#2c3624"), (14, "#3a4a2e"), (16, "#6a8755"), (18, "#9fc463"), (18, B["primary"]), (18, B["secondary"]), (18, B["text"])])
    vitals = cell(B, f'<div style="display: flex; align-items: center; gap: 4px">{bars}</div>', "0 12px")
    net = cell(B, ico('<circle cx="12" cy="12" r="7"></circle><path d="M12 5v14M5 12h14"></path>', p, 16), "0", 36)
    av = (f'<div style="width: 36px; height: 36px; border-radius: 50%; box-sizing: border-box; border: 1px solid {B["line"]}; '
          f'background: radial-gradient(circle at 50% 40%, {B["secondary"]} 0 5px, #0d1a14 6px); display: flex; align-items: center; justify-content: center"></div>')
    return tissue(B, [ws], x=12) + tissue(B, [clock], center=True) + tissue(B, [shot, vitals, net, av], right=12)


def ring(B, pct, col, label, val, sub):
    deg = int(pct * 3.6)
    return (f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px">'
            f'<div style="width: 46px; height: 46px; border-radius: 50%; background: conic-gradient({col} 0 {deg}deg, #2c3624 {deg}deg); display: flex; align-items: center; justify-content: center">'
            f'<div style="width: 36px; height: 36px; border-radius: 50%; background: {B["bg"]}; display: flex; align-items: center; justify-content: center">'
            f'<div style="width: 12px; height: 12px; border-radius: 50%; background: {col}"></div></div></div>'
            f'<div style="font-family: {MACHINE}; font-size: 11px; letter-spacing: .08em; color: {B["text"]}">{label}</div>'
            f'<div style="font-family: {MACHINE}; font-size: 13px; color: {col}">{val}</div>'
            f'<div style="font-family: {MACHINE}; font-size: 10px; color: {B["faint"]}">{sub}</div></div>')


def organisms(B):
    U, G, X0, Y0 = 128, 16, 103, 72
    t, p, sc, m, f = B["text"], B["primary"], B["secondary"], B["muted"], B["faint"]

    def box(c, r, w, h, inner, pad=16):
        x, y = X0 + c * (U + G), Y0 + r * (U + G)
        return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w * U + (w - 1) * G}px; height: {h * U + (h - 1) * G}px; box-sizing: border-box; padding: {pad}px; overflow: hidden; {glass(B)}">{inner}</div>')
    out = []
    out.append(box(0, 0, 2, 1, f'<div style="height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px">'
                   f'<div style="display: flex; align-items: center; gap: 12px"><span style="font-family: {HUMAN}; font-size: 46px; line-height: 1; color: {p}">14:32</span>'
                   f'<div style="width: 26px; height: 26px; border-radius: 50%; box-sizing: border-box; border: 2px solid {p}; background: conic-gradient({p} 0 62%, transparent 62%)"></div></div>'
                   f'<span style="font-family: {HUMAN}; font-size: 14px; color: {m}">Пятница, 18 декабря</span></div>'))
    arc = (f'<div style="position: relative; height: 56px; margin-top: 8px">'
           f'<div style="position: absolute; left: 10%; right: 10%; bottom: 8px; height: 90px; border-radius: 50% 50% 0 0; border: 1.5px solid {B["line"]}; border-bottom: none; box-sizing: border-box"></div>'
           f'<div style="position: absolute; left: 0; right: 0; bottom: 8px; height: 1px; background: {B["line"]}"></div>'
           f'<div style="position: absolute; left: 34%; bottom: 44px; width: 12px; height: 12px; border-radius: 50%; background: {B["active"]}; box-shadow: 0 0 14px {B["active"]}"></div></div>')
    out.append(box(2, 0, 2, 1, f'<div style="display: flex; justify-content: space-between"><span style="font-family: {HUMAN}; font-size: 14px; color: {t}">Москва</span>'
                   f'<span style="font-family: {MACHINE}; font-size: 11px; color: {m}">СВЕТА ЕЩЁ <span style="color: {B["active"]}">2 Ч 14 М</span></span></div>{arc}'
                   f'<div style="display: flex; justify-content: space-between; font-family: {MACHINE}; font-size: 10px; color: {f}"><span>08:58</span><span>16:00</span></div>'))
    rings = "".join(f'<div style="position: absolute; left: 50%; top: 50%; width: {d}px; height: {d * 0.9}px; transform: translate(-50%,-50%) rotate({rot}deg); border-radius: 48% 52% 50% 46%; border: 1.2px solid {B["line"] if i else B["active"]}"></div>'
                    for i, (d, rot) in enumerate([(210, 8), (168, -6), (128, 12), (88, -4), (50, 10)]))
    out.append(box(4, 0, 2, 2, f'<div style="position: relative; height: 196px">{rings}<div style="position: absolute; left: 50%; top: 50%; width: 5px; height: 5px; border-radius: 50%; background: {B["active"]}; transform: translate(-50%,-50%)"></div></div>'
                   f'<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-family: {HUMAN}; font-size: 14px; color: {t}">e495</span>'
                   f'<span style="font-family: {MACHINE}; font-size: 10px; color: {m}">ВРЕМЯ СЕССИИ <span style="color: {p}">3 Ч 12 М</span></span></div>'))
    items = [("Палитра Bioma на всём столе", True), ("niri: окна в стекле", True), ("Организмы на пустом столе", True), ("Собрать доты", False), ("Проверить на 1366×768", False)]
    li = "".join(f'<div style="display: flex; align-items: center; gap: 10px; font-family: {HUMAN}; font-size: 13px; color: {t}">'
                 f'<span style="width: 10px; height: 10px; border-radius: 50%; box-sizing: border-box; {"background: " + B["active"] if d else "border: 1.5px solid " + sc}"></span>{txt}</div>' for txt, d in items)
    out.append(box(6, 0, 2, 2, f'<div style="display: flex; justify-content: space-between; margin-bottom: 12px"><span style="font-family: {HUMAN}; font-weight: 600; font-size: 14px; color: {t}">Заметка</span>'
                   f'<span style="font-family: {MACHINE}; font-size: 10px; color: {f}">ТОЛЬКО ЧТО</span></div>'
                   f'<div style="display: flex; flex-direction: column; gap: 9px">{li}</div>'
                   f'<div style="margin-top: 14px; padding-left: 10px; border-left: 1px solid {B["line"]}; font-family: {HUMAN}; font-style: italic; font-size: 12px; color: {m}">Машина — организм. Bioma показывает её жизненные знаки.</div>'))
    days = "".join(f'<span style="text-align: center; font-family: {MACHINE}; font-size: 10px; color: {f}">{d}</span>' for d in "ПВСЧПСВ")
    nums = ""
    for i in range(35):
        n = i - 0 + 1
        txt = str(n) if 1 <= n <= 31 else ""
        on = n == 18
        nums += (f'<span style="height: 22px; display: flex; align-items: center; justify-content: center; font-family: {MACHINE}; font-size: 11px; '
                 f'color: {B["bg"] if on else (t if txt else f)}; {"background: " + B["active"] + "; border-radius: 50%; width: 22px; justify-self: center" if on else ""}">{txt}</span>')
    out.append(box(0, 1, 2, 2, f'<div style="display: flex; align-items: baseline; gap: 8px; margin-bottom: 10px"><span style="font-family: {HUMAN}; font-size: 17px; color: {t}">Декабрь</span>'
                   f'<span style="font-family: {MACHINE}; font-size: 11px; color: {f}">2026</span></div>'
                   f'<div style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); row-gap: 4px">{days}{nums}</div>', 14))
    out.append(box(2, 1, 2, 1, f'<div style="height: 100%; display: flex; justify-content: space-around; align-items: center">'
                   + ring(B, 12, B["calm"], "CPU", "12%", "2.1 ГГЦ") + ring(B, 46, B["active"], "RAM", "46%", "7.1 / 15.6") + ring(B, 23, B["calm"], "GPU", "23%", "VEGA 8") + '</div>', 8))
    blobs = "".join(f'<div style="position: absolute; left: {x}px; bottom: {y}px; width: {w}px; height: {h}px; border-radius: 48% 52% 44% 56%; background: {sc}; opacity: .85"></div>'
                    for x, y, w, h in [(8, 0, 46, 30), (40, 4, 38, 24), (70, 0, 30, 20)])
    out.append(box(2, 2, 1, 1, f'<div style="font-family: {MACHINE}; font-size: 10px; color: {t}">CPU<br><span style="font-size: 15px; color: {sc}">52°</span></div>'
                   f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 40px">{blobs}</div>', 12))
    out.append(box(3, 2, 1, 1, f'<div style="font-family: {MACHINE}; font-size: 10px; color: {t}">ВХ <span style="color: {B["active"]}">1 КБ/С</span><br>ИСХ <span style="color: {B["active"]}">503 Б/С</span></div>'
                   f'<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 30px; background: linear-gradient(180deg,{B["active"]},#b5861c)"></div>'
                   f'<div style="position: absolute; left: 52px; top: 52px; width: 10px; height: 10px; border-radius: 50%; background: {B["active"]}"></div>', 12))
    out.append(box(0, 3, 2, 1, f'<div style="font-family: {HUMAN}; font-size: 14px; color: {t}">Москва</div>'
                   f'<div style="display: flex; align-items: center; gap: 12px; margin-top: 8px">{ico(SUN, B["active"], 30)}'
                   f'<span style="font-family: {MACHINE}; font-size: 30px; color: {B["active"]}">−4°</span>'
                   f'<span style="font-family: {HUMAN}; font-size: 13px; color: {m}">Ясно<br>−2° · −9°</span></div>'))
    bub = "".join(f'<div style="position: absolute; left: {x}px; top: {y}px; width: {d}px; height: {d}px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #8fe3c9, {sc} 60%, #2a7d69); display: flex; align-items: center; justify-content: center; '
                  f'font-family: {MACHINE}; font-size: 9px; color: {B["bg"]}; text-align: center; line-height: 1.2">{lab}</div>'
                  for x, y, d, lab in [(40, 30, 92, "FIREFOX<br>1.7 ГБ"), (120, 74, 70, "NIRI<br>310 МБ"), (60, 120, 58, "KITTY<br>96 МБ"), (170, 20, 48, "BIOMA<br>140")])
    out.append(box(4, 2, 2, 2, f'<div style="position: relative; height: 210px">{bub}</div>'
                   f'<div style="font-family: {MACHINE}; font-size: 10px; color: {m}">ЦИТОПЛАЗМА · ПАМЯТЬ 7.1 ГБ</div>'))
    wave = "".join(f'<div style="width: 3px; height: {h}px; border-radius: 2px; background: {B["active"] if 8 < i < 30 else B["line"]}"></div>'
                   for i, h in enumerate([4, 6, 4, 8, 5, 4, 10, 6, 14, 20, 12, 26, 18, 30, 22, 16, 28, 12, 20, 26, 14, 30, 18, 10, 22, 16, 8, 14, 10, 6, 4, 6, 4, 5, 4, 3]))
    out.append(box(6, 2, 2, 2, f'<div style="height: 120px; margin: -16px -16px 14px; background: linear-gradient(160deg,#6ee7a6,#3fbfa0 55%,#1d4a3c); display: flex; align-items: center; justify-content: center; gap: 2px">{wave}</div>'
                   f'<div style="font-family: {HUMAN}; font-weight: 600; font-size: 17px; color: {t}">Ночной город</div>'
                   f'<div style="font-family: {HUMAN}; font-size: 13px; color: {m}">Synth Collective</div>'
                   f'<div style="margin-top: 16px; height: 2px; background: {B["line"]}; position: relative"><div style="position: absolute; left: 0; top: 0; width: 54%; height: 2px; background: {B["active"]}"></div>'
                   f'<div style="position: absolute; left: 54%; top: -4px; width: 10px; height: 10px; border-radius: 50%; background: {B["active"]}"></div></div>'
                   f'<div style="display: flex; justify-content: space-between; margin-top: 8px; font-family: {MACHINE}; font-size: 10px; color: {f}"><span>2:14</span><span>4:02</span></div>'))
    out.append(box(2, 3, 2, 1, f'<div style="height: 100%; display: flex; justify-content: space-around; align-items: center">'
                   + "".join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px"><div style="width: 50px; height: 50px; border-radius: 50%; border: 1.2px solid {B["line"]}; display: flex; align-items: center; justify-content: center">'
                             f'<div style="width: {d}px; height: {d}px; border-radius: 50%; background: {sc}"></div></div>'
                             f'<span style="font-family: {HUMAN}; font-size: 12px; color: {t}">{n}</span><span style="font-family: {MACHINE}; font-size: 10px; color: {f}"><span style="color: {B["calm"]}">{pc}</span> · 512 ГБ</span></div>'
                             for n, pc, d in [("Система", "44%", 26), ("Дом", "31%", 22)]) + '</div>', 8))
    return "".join(out)


def page(title, body, bg_src, B):
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
a{{color:{B["primary"]}}}a:hover{{color:{B["secondary"]}}}
</style>
</helmet>
<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; font-family: {HUMAN}; color: {B["text"]}">
<img src="{bg_src}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


def vitals_open(B):
    t, p, m, f = B["text"], B["primary"], B["muted"], B["faint"]
    x, y, w = W - 12 - 430, 64, 430
    thread = (f'<div style="position: absolute; left: {W - 230}px; top: 52px; width: 1.3px; height: 12px; background: {B["line"]}"></div>'
              f'<div style="position: absolute; left: {W - 231.5}px; top: 50px; width: 4px; height: 4px; border-radius: 50%; background: {B["node"]}"></div>')
    rows = "".join(f'<div style="display: flex; justify-content: space-between; font-family: {HUMAN}; font-size: 12px; color: {t}"><span>{n}</span><span style="font-family: {MACHINE}; font-size: 10px; color: {m}">{v}</span></div>'
                   for n, v in [("firefox", "8.1% · 1.7 ГБ"), ("niri", "2.4% · 310 МБ"), ("kitty", "0.9% · 96 МБ"), ("bioma", "0.6% · 140 МБ")])
    return thread + (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; box-sizing: border-box; padding: 18px; {glass(B)}">'
                     f'<div style="display: flex; justify-content: space-around; margin-bottom: 16px">'
                     + ring(B, 12, B["calm"], "CPU", "12%", "2.1 ГГЦ") + ring(B, 46, B["active"], "RAM", "46%", "7.1 / 15.6") + ring(B, 23, B["calm"], "GPU", "23%", "VEGA 8")
                     + f'</div><div style="background: rgba(16,19,13,.8); border-radius: 10px; padding: 12px 14px; display: flex; flex-direction: column; gap: 8px">{rows}</div>'
                     f'<div style="margin-top: 12px; font-family: {MACHINE}; font-size: 10px; color: {f}; text-align: center">БАТАРЕЯ 78% · ОСТАЛОСЬ 3 Ч 40 М</div></div>')


def notif(B):
    return (f'<div style="position: absolute; left: 12px; top: 64px; width: 300px; box-sizing: border-box; padding: 14px 16px; display: flex; gap: 12px; align-items: center; {glass(B)}">'
            f'<div style="width: 34px; height: 34px; border-radius: 50%; flex: none; background: {B["secondary"]}; display: flex; align-items: center; justify-content: center">'
            f'{ico(DL, B["bg"], 18, 2)}</div>'
            f'<div><div style="font-family: {HUMAN}; font-weight: 600; font-size: 13px">Загрузка завершена</div>'
            f'<div style="font-family: {MACHINE}; font-size: 10px; color: {B["muted"]}; margin-top: 3px">AMBXST-ARCH-DOTS · 18 МБ</div></div></div>')


def bioma_boards(B, wall_src, gen):
    src = wall_src("bioma")
    a = page("14 · Bioma — пустой стол", membrane(B) + organisms(B), src, B)
    s = g("bioma", "Bioma", "", pal(B["bg"], B["elev"], B["cell"], B["text"], "#a9b8a0", B["primary"], B["secondary"], B["bg"], B["line"], win="rgba(18,22,15,.78)"),
          blur=20, r_win=20, r_small=10, ws_radius=10, r_panel=20, gap=12, win_bw=1, ring=0, win_active=B["primary"], win_inactive=B["line"],
          active_shadow="0 0 0 1px #b9de6b, 0 14px 28px rgba(0,0,0,.45)", win_shadow="0 14px 28px rgba(0,0,0,.45)", term_bg="rgba(16,19,13,.82)",
          ui_font=HUMAN, fonts=[])
    top, l = 64, 12
    wa, wb = 520, 420
    wins = (gen.window(s, l + 0, top, wa, H - top - 12, gen.terminal(s), True, s["term_bg"])
            + gen.window(s, l + wa + 12, top, wb, H - top - 12, gen.files(s, wb), False))
    b = page("15 · Bioma — работа", wins + membrane(B) + vitals_open(B), src, B)
    na = ("Bioma — другая оболочка (Quickshell, niri). Бара нет: у верхнего края три отдельные «ткани» — рабочий стол, часы, системные значки. В покое ячейки — только значки, без цифр.\n"
          "На пустом рабочем столе живут «организмы»: часы, световой день, календарь, кольца роста (время сессии), заметка, жизненные знаки, цитоплазма (память пузырями), медиа, погода, диски.\n"
          "Палитра — родная тёмная Bioma (#12160F, лайм #B9DE6B, бирюза #3FBFA0), шрифты IBM Plex Serif и Orbitron, обои — её собственный лес.")
    nb = ("Bioma за работой: окна niri в стекле Bioma (радиус 20, размытие 20). Ячейка «жизненные знаки» раскрыта — она вырастает из своего места на мембране и связана с ним нитью.\n"
          "Уведомления приходят у левого края. Анимации кодируют живые значения: кольцо заполняется на величину нагрузки.\n"
          "Ставится вместо Ambxst, не вместе с ним; цвета тоже может брать из matugen.")
    return [("B14-bioma-desktop.dc.html", a, "14. Bioma — пустой стол", na), ("B15-bioma-work.dc.html", b, "15. Bioma — работа", nb)]
