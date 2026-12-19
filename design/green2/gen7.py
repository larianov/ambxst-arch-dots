#!/usr/bin/env python3
"""Generate 20 desktop style mockups (1366x768) as Design canvas artboards."""
import json, os, sys, datetime
from green2 import STYLES, INTRO, BIOMA
from bioma import bioma_boards
LOCAL = os.environ.get("LOCAL") == "1"
WALLS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "walls2.json")))

def wall_src(k):
    return ("file:///tmp/claude-0/s/458711524809/scratchpad/green2/walls/" + k + ".jpg") if LOCAL else WALLS[k]


W, H = 1366, 768
ROOT = sys.argv[1]
PROJ = os.path.join(ROOT, "project")

# ---------- icons (stroke, currentColor) ----------
def svg(body, s=16, sw=1.8):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

I_WIFI = '<path d="M2 9a15 15 0 0 1 20 0"></path><path d="M5 12.5a10 10 0 0 1 14 0"></path><path d="M8.5 16a5 5 0 0 1 7 0"></path><circle cx="12" cy="19.5" r="1"></circle>'
I_VOL = '<path d="M4 9h4l5-4v14l-5-4H4z"></path><path d="M16.5 8.5a5 5 0 0 1 0 7"></path><path d="M19 6a8.5 8.5 0 0 1 0 12"></path>'
I_BT = '<path d="M7 7l10 10-5 4V3l5 4L7 17"></path>'
I_BAT = '<rect x="2" y="7" width="18" height="10" rx="2"></rect><path d="M22 11v2"></path><rect x="4" y="9" width="11" height="6" rx="1" fill="currentColor" stroke="none"></rect>'
I_SEARCH = '<circle cx="11" cy="11" r="6"></circle><path d="M20 20l-4.5-4.5"></path>'
I_GRID = '<rect x="4" y="4" width="6" height="6" rx="1"></rect><rect x="14" y="4" width="6" height="6" rx="1"></rect><rect x="4" y="14" width="6" height="6" rx="1"></rect><rect x="14" y="14" width="6" height="6" rx="1"></rect>'
I_FOLDER = '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>'
I_LEFT = '<path d="M15 6l-6 6 6 6"></path>'
I_RIGHT = '<path d="M9 6l6 6-6 6"></path>'
I_BELL = '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"></path><path d="M10 20a2 2 0 0 0 4 0"></path>'
I_DL = '<path d="M12 4v11"></path><path d="M7 10l5 5 5-5"></path><path d="M5 20h14"></path>'
I_TRI = '<path d="M12 3L21 20H3z"></path><path d="M12 10l4 7H8z"></path>'


def tray(s, gap=10, size=15):
    c = s["muted_on_bar"] if s.get("muted_on_bar") else s["bar_fg"]
    items = [svg(I_BT, size), svg(I_WIFI, size), svg(I_VOL, size),
             f'<span style="display: inline-flex; align-items: center; gap: 4px">{svg(I_BAT, size + 2)}<span>78%</span></span>']
    inner = "".join(items)
    return f'<div style="display: flex; align-items: center; gap: {gap}px; color: {c}">{inner}</div>'


def workspaces(s, vertical=False):
    kind = s.get("ws", "num")
    acc, fg, mut = s["ws_active_bg"], s["ws_active_fg"], s["bar_muted"]
    out = []
    for i in range(1, 6):
        on = i == 2
        if kind == "leaf":
            sz = 18 if on else 14
            out.append(f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true" style="fill: {acc if on else 'none'}; stroke: {acc if on else mut}; stroke-width: 2; stroke-linejoin: round"><path d="M4 20C4 10 10 4 20 4c0 10-6 16-16 16z"></path><path d="M4 20L13 11" style="stroke: {fg if on else mut}"></path></svg>')
            continue
        if kind == "bamboo":
            hh = 22 if on else 16
            out.append(f'<div style="width: 7px; height: {hh}px; border-radius: 3px; background: linear-gradient(180deg, transparent 0 46%, {s["bar_bg"]} 46% 54%, transparent 54%), {acc if on else mut}; opacity: {1 if on else .7}"></div>')
            continue
        if kind == "cells":
            d_ = 16 if on else 12
            out.append(f'<div style="width: {d_}px; height: {d_}px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid {acc if on else mut}; background: {"radial-gradient(circle at 50% 50%, " + fg + " 0 2.5px, " + acc + " 3px)" if on else "transparent"}"></div>')
            continue
        if kind == "dots":
            w_, h_ = (8, 22) if vertical and on else ((22, 8) if on else (8, 8))
            out.append(f'<div style="width: {w_}px; height: {h_}px; border-radius: 99px; background: {acc if on else mut}"></div>')
        elif kind == "squares":
            out.append(f'<div style="width: 10px; height: 10px; background: {acc if on else "transparent"}; border: 2px solid {acc if on else mut}"></div>')
        elif kind == "bracket":
            txt = f"[{i}]" if on else f" {i} "
            out.append(f'<span style="color: {acc if on else mut}; white-space: pre">{txt}</span>')
        else:
            r = s.get("ws_radius", s["r_small"])
            out.append(f'<div style="min-width: 22px; height: 22px; padding: 0 4px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border-radius: {r}px; font-size: 12px; font-weight: 600; background: {acc if on else "transparent"}; color: {fg if on else mut}">{i}</div>')
    d = "column" if vertical else "row"
    g = 8 if kind in ("dots", "squares", "leaf", "bamboo", "cells") else 4
    return f'<div style="display: flex; flex-direction: {d}; align-items: center; gap: {g}px">{"".join(out)}</div>'


def panel_bg(s, which="bar"):
    bg = s["bar_bg"] if which == "bar" else s["pop_bg"]
    pat = s.get("pattern")
    if pat:
        return f"background-color: {bg}; background-image: {pat}; background-size: {s.get('pattern_size', '6px 6px')}"
    return f"background: {bg}"


def panel_border(s):
    bw = s.get("panel_bw", 0)
    if s.get("bevel"):
        return f"border: 2px solid; border-color: {s['bevel_hi']} {s['bevel_lo']} {s['bevel_lo']} {s['bevel_hi']}"
    return f"border: {bw}px solid {s['panel_border']}" if bw else "border: none"


def clock(s, big=False):
    fs = 14 if not big else 15
    return f'<div style="font-weight: {s.get("clock_weight", 600)}; font-size: {fs}px; letter-spacing: {s.get("clock_ls", "0")}; color: {s["bar_fg"]}">{s.get("clock_text", "14:32")}</div>'


def bar(s):
    v = s["bar"]
    bh = s.get("bar_h", 34)
    font = f"font-family: {s['ui_font']}; font-size: 13px"
    sh = s.get("panel_shadow", "none")
    pr = s["r_panel"]
    title = f'<div style="color: {s["bar_muted"]}; font-size: 13px; white-space: nowrap">{s.get("title_text", "kitty — ~/dots")}</div>'
    if v in ("full", "float", "tui", "segments"):
        m = s.get("bar_margin", 0) if v == "float" else 0
        radius = pr if v == "float" else 0
        bord = panel_border(s) if v != "full" else (f"border-bottom: {s.get('panel_bw', 0)}px solid {s['panel_border']}" if s.get("panel_bw") else "")
        if v == "segments":
            segs = []
            cols = s["seg_colors"]
            labels = [workspaces(s), f'<span>{s.get("title_text", "kitty — ~/dots")}</span>']
            for i, lab in enumerate(labels):
                bgc, fgc = cols[i]
                segs.append(f'<div style="height: 100%; display: flex; align-items: center; padding: 0 22px 0 14px; margin-right: -10px; background: {bgc}; color: {fgc}; clip-path: polygon(0 0, calc(100% - 12px) 0, 100% 50%, calc(100% - 12px) 100%, 0 100%); position: relative; z-index: {5 - i}">{lab}</div>')
            rsegs = []
            rlabs = [tray(dict(s, muted_on_bar=cols[3][1]), 9, 14), f'<span>Пт 18 дек</span>', f'<span style="font-weight: 700">{s.get("clock_text", "14:32")}</span>']
            for i, lab in enumerate(rlabs):
                bgc, fgc = cols[2 + i] if 2 + i < len(cols) else cols[-1]
                rsegs.append(f'<div style="height: 100%; display: flex; align-items: center; padding: 0 14px 0 22px; margin-left: -10px; background: {bgc}; color: {fgc}; clip-path: polygon(12px 0, 100% 0, 100% 100%, 12px 100%, 0 50%); position: relative; z-index: {i + 1}">{lab}</div>')
            inner = f'<div style="display: flex; height: 100%">{"".join(segs)}</div><div style="display: flex; height: 100%">{"".join(rsegs)}</div>'
            return f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; {panel_bg(s)}; display: flex; justify-content: space-between; align-items: stretch; {font}; color: {s["bar_fg"]}">{inner}</div>'
        if v == "tui":
            line = s["panel_border"]
            left = f'<div style="display: flex; align-items: center; gap: 10px">{workspaces(s)}<span style="color: {line}">│</span>{title}</div>'
            right = f'<div style="display: flex; align-items: center; gap: 10px; color: {s["bar_fg"]}"><span>cpu 12%</span><span style="color: {line}">│</span><span>mem 3.1G</span><span style="color: {line}">│</span><span>wlan ▂▄▆</span><span style="color: {line}">│</span><span>bat 78%</span><span style="color: {line}">│</span><span style="color: {s["accent"]}">{s.get("clock_text", "14:32")}</span></div>'
            return f'<div style="position: absolute; left: 6px; top: 6px; right: 6px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; border: 1px solid {line}; display: flex; justify-content: space-between; align-items: center; padding: 0 12px; {font}; color: {s["bar_fg"]}">{left}{right}</div>'
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        center = clock(s)
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_muted"]}; font-size: 13px">Пт 18 дек</div></div>'
        return (f'<div style="position: absolute; left: {m}px; top: {m}px; right: {m}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {bord}; border-radius: {radius}px; box-shadow: {sh}; '
                f'display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 0 14px; {font}; color: {s["bar_fg"]}">'
                f'<div style="justify-self: start">{left}</div>{center}<div style="justify-self: end">{right}</div></div>')
    if v == "pills":
        m = s.get("bar_margin", 8)
        pill = lambda inner, pad="0 14px": (f'<div style="height: {bh}px; box-sizing: border-box; display: flex; align-items: center; gap: 12px; padding: {pad}; {panel_bg(s)}; {panel_border(s)}; border-radius: {pr}px; box-shadow: {sh}">{inner}</div>')
        left = f'<div style="display: flex; gap: 8px">{pill(svg(I_GRID, 16), "0 10px")}{pill(workspaces(s), "0 8px")}</div>'
        center = pill(f'{clock(s)}<span style="color: {s["bar_muted"]}">Пт 18 дек</span>')
        right = pill(tray(s))
        return (f'<div style="position: absolute; left: {m}px; top: {m}px; right: {m}px; display: flex; justify-content: space-between; align-items: center; {font}; color: {s["bar_fg"]}">'
                f'{left}{center}{right}</div>')
    if v == "notch":
        nw = s.get("notch_w", 420)
        left_x = (W - nw) // 2
        r = pr
        inner = (f'<div style="display: flex; align-items: center; gap: 12px">{workspaces(s)}</div>'
                 f'{clock(s, True)}'
                 f'<div style="display: flex; align-items: center; gap: 10px">{tray(s, 8, 14)}</div>')
        return (f'<div style="position: absolute; left: {left_x}px; top: 0; width: {nw}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-top: none; '
                f'border-radius: 0 0 {r}px {r}px; box-shadow: {sh}; display: flex; justify-content: space-between; align-items: center; padding: 0 18px; {font}; color: {s["bar_fg"]}">{inner}</div>')
    if v == "left":
        bw_ = s.get("bar_w", 48)
        m = s.get("bar_margin", 0)
        radius = pr if m else 0
        c1, c2 = s.get("clock_text", "14:32").split(":")
        top = f'<div style="display: flex; flex-direction: column; align-items: center; gap: 16px"><div style="color: {s["accent"]}">{svg(I_GRID, 18)}</div>{workspaces(s, True)}</div>'
        mid = f'<div style="display: flex; flex-direction: column; align-items: center; line-height: 1.05; font-weight: 700; font-size: 17px; color: {s["bar_fg"]}"><span>{c1}</span><span>{c2}</span></div>'
        icons = [svg(I_WIFI, 16), svg(I_VOL, 16), svg(I_BAT, 18)]
        bot = f'<div style="display: flex; flex-direction: column; align-items: center; gap: 14px; color: {s["bar_fg"]}">{"".join(icons)}<span style="font-size: 11px">78%</span></div>'
        return (f'<div style="position: absolute; left: {m}px; top: {m}px; bottom: {m}px; width: {bw_}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-radius: {radius}px; box-shadow: {sh}; '
                f'display: flex; flex-direction: column; justify-content: space-between; align-items: center; padding: 14px 0; {font}">{top}{mid}{bot}</div>')
    if v == "mac":
        menus = "".join(f'<span style="color: {s["bar_fg"]}; {"font-weight: 700" if i == 0 else ""}">{t}</span>' for i, t in enumerate(["kitty", "Файл", "Правка", "Вид", "Окно"]))
        left = f'<div style="display: flex; align-items: center; gap: 18px"><span style="color: {s["accent"]}">{svg(I_TRI, 15)}</span>{menus}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 16px">{tray(s, 12, 14)}<span style="color: {s["bar_fg"]}">Пт 18 дек  {s.get("clock_text", "14:32")}</span></div>'
        top = (f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; border-bottom: 1px solid {s["panel_border"]}; '
               f'display: flex; justify-content: space-between; align-items: center; padding: 0 14px; {font}; white-space: pre">{left}{right}</div>')
        return top + dock(s)
    if v == "bottom":
        start = (f'<div style="height: 26px; padding: 0 10px; display: flex; align-items: center; gap: 6px; font-weight: 700; color: {s["bar_fg"]}; '
                 f'border: 2px solid; border-color: {s["bevel_hi"]} {s["bevel_lo"]} {s["bevel_lo"]} {s["bevel_hi"]}">{svg(I_TRI, 14)}Пуск</div>')
        task = lambda t, on: (f'<div style="height: 26px; width: 150px; padding: 0 8px; box-sizing: border-box; display: flex; align-items: center; color: {s["bar_fg"]}; font-weight: {700 if on else 400}; '
                              f'background: {s["pop_bg"] if on else "transparent"}; border: 2px solid; border-color: {(s["bevel_lo"] + " " + s["bevel_hi"] + " " + s["bevel_hi"] + " " + s["bevel_lo"]) if on else (s["bevel_hi"] + " " + s["bevel_lo"] + " " + s["bevel_lo"] + " " + s["bevel_hi"])}">{t}</div>')
        tasks = task("kitty — ~/dots", True) + task("Файлы — Обои", False)
        right = (f'<div style="height: 26px; padding: 0 10px; display: flex; align-items: center; gap: 10px; color: {s["bar_fg"]}; border: 2px solid; '
                 f'border-color: {s["bevel_lo"]} {s["bevel_hi"]} {s["bevel_hi"]} {s["bevel_lo"]}">{tray(s, 8, 13)}<span>{s.get("clock_text", "14:32")}</span></div>')
        return (f'<div style="position: absolute; left: 0; bottom: 0; right: 0; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; border-top: 2px solid {s["bevel_hi"]}; '
                f'display: flex; justify-content: space-between; align-items: center; padding: 0 4px; {font}">'
                f'<div style="display: flex; gap: 6px">{start}{tasks}</div>{right}</div>')

    if v == "fullbottom":
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_fg"]}; font-weight: 600">{s.get("clock_text", "14:32")}</div></div>'
        return (f'<div style="position: absolute; left: 0; bottom: 0; right: 0; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; border-top: {s.get("panel_bw", 0)}px solid {s["panel_border"]}; '
                f'display: flex; justify-content: space-between; align-items: center; padding: 0 14px; {font}">{left}{right}</div>')
    if v == "bottomfloat":
        m = s.get("bar_margin", 10)
        inner = (f'{workspaces(s)}<span style="width: 1px; height: 18px; background: {s["panel_border"]}"></span>{clock(s)}'
                 f'<span style="color: {s["bar_muted"]}">Пт 18 дек</span><span style="width: 1px; height: 18px; background: {s["panel_border"]}"></span>{tray(s, 10, 14)}')
        bw_ = 560
        return (f'<div style="position: absolute; left: {(W - bw_) // 2}px; bottom: {m}px; width: {bw_}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-radius: {pr}px; box-shadow: {sh}; '
                f'display: flex; justify-content: center; align-items: center; gap: 14px; {font}; color: {s["bar_fg"]}">{inner}</div>')
    if v == "blocks":
        return bar(dict(s, bar="pills"))
    if v == "floatbottom":
        m = s.get("bar_margin", 4)
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_muted"]}; font-size: 13px">Пт 18 дек</div></div>'
        return (f'<div style="position: absolute; left: {m}px; bottom: {m}px; right: {m}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-radius: {pr}px; box-shadow: {sh}; '
                f'display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 0 14px; {font}; color: {s["bar_fg"]}">'
                f'<div style="justify-self: start">{left}</div>{clock(s)}<div style="justify-self: end">{right}</div></div>')
    if v == "notchdock":
        return bar(dict(s, bar="notch")) + dock(s)
    if v == "barnotch":
        nw = s.get("notch_w", 300); nh = bh + 12
        base = bar(dict(s, bar="float", clock_text=""))
        r = s["r_panel"]
        notch = (f'<div style="position: absolute; left: {(W - nw) // 2}px; top: 0; width: {nw}px; height: {nh}px; box-sizing: border-box; background: {s["pop_bg"]}; {panel_border(s)}; border-top: none; '
                 f'border-radius: 0 0 {r + 4}px {r + 4}px; box-shadow: {sh}; display: flex; align-items: center; justify-content: center; gap: 12px; {font}; color: {s["bar_fg"]}">'
                 f'<div style="font-weight: 700; font-size: 15px">14:32</div><span style="color: {s["bar_muted"]}">david@e495</span></div>')
        return base + notch
    if v == "hidden":
        return (f'<div style="position: absolute; left: {(W - 160) // 2}px; top: 4px; width: 160px; height: 4px; border-radius: 4px; background: {s["outline_col"]}"></div>')
    if v in ("fused", "drawer"):
        col = s["bar_bg"]; c = 16
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_muted"]}; font-size: 13px">Пт 18 дек</div></div>'
        out = (f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; box-sizing: border-box; background: {col}; display: flex; justify-content: space-between; align-items: center; padding: 0 14px; {font}; color: {s["bar_fg"]}">'
               f'{left}{"" if v == "fused" else clock(s)}{right}</div>')
        if v == "fused":
            tw, th = 300, bh + 18; tx = (W - tw) // 2; r = s["r_panel"]
            out += (f'<div style="position: absolute; left: {tx}px; top: 0; width: {tw}px; height: {th}px; background: {col}; border-radius: 0 0 {r}px {r}px; display: flex; align-items: center; justify-content: center; gap: 12px; padding-top: 6px; box-sizing: border-box; {font}; color: {s["bar_fg"]}">'
                    f'<div style="font-weight: 700; font-size: 16px">14:32</div><span style="color: {s["bar_muted"]}">david@e495</span></div>')
            out += f'<div style="position: absolute; left: {tx - c}px; top: {bh}px; width: {c}px; height: {c}px; background: radial-gradient(circle at 0 100%, transparent {c - 0.5}px, {col} {c}px)"></div>'
            out += f'<div style="position: absolute; left: {tx + tw}px; top: {bh}px; width: {c}px; height: {c}px; background: radial-gradient(circle at 100% 100%, transparent {c - 0.5}px, {col} {c}px)"></div>'
        return out
    if v == "ears":
        col = s["bar_bg"]; c = 18; r = s["r_panel"]; lw, rw = 470, 330
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="font-weight: 600">14:32</div></div>'
        out = (f'<div style="position: absolute; left: 0; top: 0; width: {lw}px; height: {bh}px; box-sizing: border-box; background: {col}; border-radius: 0 0 {r}px 0; display: flex; align-items: center; padding: 0 16px; {font}; color: {s["bar_fg"]}">{left}</div>'
               f'<div style="position: absolute; right: 0; top: 0; width: {rw}px; height: {bh}px; box-sizing: border-box; background: {col}; border-radius: 0 0 0 {r}px; display: flex; align-items: center; justify-content: flex-end; padding: 0 16px; {font}; color: {s["bar_fg"]}">{right}</div>')
        for x, y, at in [(lw, 0, "100% 100%"), (0, bh, "100% 100%"), (W - rw - c, 0, "0 100%"), (W - c, bh, "0 100%")]:
            out += f'<div style="position: absolute; left: {x}px; top: {y}px; width: {c}px; height: {c}px; background: radial-gradient(circle at {at}, transparent {c - 0.5}px, {col} {c}px)"></div>'
        return out
    if v == "capsule":
        m = s.get("bar_margin", 6); cw = 620
        inner = (f'{workspaces(s)}<span style="width: 1px; height: 18px; background: {s["panel_border"]}"></span>{clock(s)}'
                 f'<span style="color: {s["bar_muted"]}">Пт 18 дек</span><span style="width: 1px; height: 18px; background: {s["panel_border"]}"></span>{tray(s, 10, 14)}')
        return (f'<div style="position: absolute; left: {(W - cw) // 2}px; top: {m}px; width: {cw}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-radius: {pr}px; box-shadow: {sh}; '
                f'display: flex; justify-content: center; align-items: center; gap: 14px; {font}; color: {s["bar_fg"]}">{inner}</div>')
    if v == "split":
        m = s.get("bar_margin", 6); bw_ = (W - 2 * m - 160) // 2
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<span style="color: {s["bar_muted"]}">Пт 18 дек</span><div style="font-weight: 600">14:32</div></div>'
        box = lambda x, inner, jc: (f'<div style="position: absolute; left: {x}px; top: {m}px; width: {bw_}px; height: {bh}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; border-radius: {pr}px; '
                                    f'display: flex; align-items: center; justify-content: {jc}; padding: 0 14px; {font}; color: {s["bar_fg"]}">{inner}</div>')
        return box(m, left, "flex-start") + box(W - m - bw_, right, "flex-end")
    if v == "nobg":
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_fg"]}; font-size: 13px">Пт 18 дек</div></div>'
        return (f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; box-sizing: border-box; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 0 18px; {font}; color: {s["bar_fg"]}; text-shadow: 0 1px 3px rgba(0,0,0,.6)">'
                f'<div style="justify-self: start">{left}</div>{clock(s)}<div style="justify-self: end">{right}</div></div>')
    if v == "tabs":
        r = s["r_panel"]
        tabs = "".join(f'<div style="height: {bh - 8}px; padding: 0 18px; display: flex; align-items: center; gap: 8px; border-radius: {r}px {r}px 0 0; background: {s["win_bg"] if i == 1 else "transparent"}; color: {s["bar_fg"] if i == 1 else s["bar_muted"]}; font-size: 13px; font-weight: {600 if i == 1 else 400}">'
                       f'<span style="color: {s["accent"] if i == 1 else s["bar_muted"]}">{i + 1}</span>{t}</div>' for i, t in enumerate(["веб", "код", "файлы", "музыка"]))
        right = f'<div style="display: flex; align-items: center; gap: 14px; padding-bottom: 4px">{tray(s)}<div style="font-weight: 600">14:32</div></div>'
        return (f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; box-sizing: border-box; background: {s["bar_bg"]}; display: flex; justify-content: space-between; align-items: flex-end; padding: 0 14px; {font}; color: {s["bar_fg"]}">'
                f'<div style="display: flex; gap: 2px">{tabs}</div>{right}</div>')
    if v == "stripdock":
        return bar(dict(s, bar="full")) + dock(s)
    if v == "frame":
        ft = s.get("frame_t", 8)
        fr = s.get("frame_r", 18)
        frame = (f'<div style="position: absolute; left: {ft}px; top: {bh}px; right: {ft}px; bottom: {ft}px; border-radius: {fr}px; box-shadow: 0 0 0 60px {s["bar_bg"]}"></div>')
        left = f'<div style="display: flex; align-items: center; gap: 14px">{workspaces(s)}{title}</div>'
        right = f'<div style="display: flex; align-items: center; gap: 14px">{tray(s)}<div style="color: {s["bar_muted"]}; font-size: 13px">Пт 18 дек</div></div>'
        top = (f'<div style="position: absolute; left: 0; top: 0; right: 0; height: {bh}px; box-sizing: border-box; display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; padding: 0 16px; {font}; color: {s["bar_fg"]}">'
               f'<div style="justify-self: start">{left}</div>{clock(s)}<div style="justify-self: end">{right}</div></div>')
        return frame + top
    raise ValueError(v)


def dock(s):
    n = 6
    sz = 40
    items = []
    cols = s.get("dock_tiles", [s["accent"], s["accent2"], s["muted_tile"], s["accent"], s["accent2"], s["muted_tile"]])
    glyphs = [I_GRID, I_FOLDER, I_SEARCH, I_BELL, I_DL, I_TRI]
    for i in range(n):
        items.append(f'<div style="width: {sz}px; height: {sz}px; border-radius: {s.get("dock_tile_r", 12)}px; background: {cols[i]}; color: {s["dock_glyph"]}; display: flex; align-items: center; justify-content: center">{svg(glyphs[i], 20)}</div>')
    dw = n * sz + (n - 1) * 10 + 24
    return (f'<div style="position: absolute; left: {(W - dw) // 2}px; bottom: 8px; width: {dw}px; height: {sz + 20}px; box-sizing: border-box; {panel_bg(s)}; {panel_border(s)}; '
            f'border-radius: {s["r_panel"]}px; box-shadow: {s.get("panel_shadow", "none")}; display: flex; align-items: center; justify-content: center; gap: 10px">{"".join(items)}</div>')


def insets(s):
    v = s["bar"]
    bh = s.get("bar_h", 34)
    g = s["gap"]
    m = s.get("bar_margin", 0)
    t, l, b = g, g, g
    if v in ("full", "segments", "mac"):
        t = bh + g
    if v in ("float", "pills", "blocks"):
        t = m + bh + g
    if v == "floatbottom":
        b = m + bh + g
    if v == "tui":
        t = 6 + bh + g
    if v == "notch":
        t = bh + g
    if v == "left":
        l = m + s.get("bar_w", 48) + g
    if v == "mac":
        b = 70 + g
    if v == "bottom" or v == "fullbottom":
        b = bh + g
    if v == "bottomfloat":
        b = s.get("bar_margin", 10) + bh + g
    if v == "barnotch":
        t = m + bh + g
    if v in ("fused", "drawer", "ears", "nobg", "tabs"):
        t = bh + g
    if v == "fused":
        t = bh + 18 + g
    if v in ("capsule", "split"):
        t = m + bh + g
    if v == "hidden":
        t = 14
    if v in ("notchdock", "stripdock"):
        t = bh + g
        b = 70 + g
    if v == "frame":
        t = bh + g
        l = s.get("frame_t", 8) + g
        b = s.get("frame_t", 8) + g
    return t, l, b


def win_style(s, active):
    bw = s["win_bw"]
    col = s["win_active"] if active else s["win_inactive"]
    if s.get("bevel"):
        bord = f"border: 2px solid; border-color: {s['bevel_hi']} {s['bevel_lo']} {s['bevel_lo']} {s['bevel_hi']}"
    elif s.get("win_gradient") and active:
        bord = f"border: {bw}px solid transparent; background-clip: padding-box"
    else:
        bord = f"border: {bw}px solid {col}" if bw else "border: none"
    shadows = []
    if s.get("active_shadow") and active:
        shadows.append(s["active_shadow"])
    if s.get("ring") and active:
        shadows.append(f"0 0 0 {s['ring']}px {s['win_active']}")
    if s.get("win_shadow", "none") != "none":
        shadows.append(s["win_shadow"])
    return f"{bord}; border-radius: {s['r_win']}px; box-shadow: {', '.join(shadows) or 'none'}"


def wrap_gradient(s, x, y, w, h, inner_html, active):
    """Windows with gradient border: outer gradient div + inner content."""
    bw = s["win_bw"]
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; padding: {bw}px; border-radius: {s["r_win"] + bw}px; background: {s["win_gradient"]}; box-shadow: {s.get("win_shadow", "none")}">'
            f'<div style="width: 100%; height: 100%; box-sizing: border-box; border-radius: {s["r_win"]}px; overflow: hidden; background: {s["win_bg"]}">{inner_html}</div></div>')


def window(s, x, y, w, h, inner, active, bg=None):
    if s.get("win_gradient") and active:
        return wrap_gradient(dict(s, win_bg=bg or s["win_bg"]), x, y, w, h, inner, active)
    extra = ""
    if s.get("win_titlebar"):
        tb = s["win_titlebar"]
        extra = (f'<div style="height: 26px; display: flex; align-items: center; justify-content: space-between; padding: 0 8px; background: {tb["bg"] if active else tb["bg_off"]}; color: {tb["fg"]}; font-weight: 700; font-size: 12px; font-family: {s["ui_font"]}">'
                 f'<span>{tb["title"] if active else tb["title2"]}</span><span style="display: flex; gap: 3px">' +
                 "".join(f'<span style="width: 16px; height: 14px; background: {s["pop_bg"]}; border: 2px solid; border-color: {s["bevel_hi"]} {s["bevel_lo"]} {s["bevel_lo"]} {s["bevel_hi"]}; box-sizing: border-box"></span>' for _ in range(3)) +
                 '</span></div>')
    if s.get("inactive_alpha") and (not active or s.get("glass_all")):
        return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; border-radius: {s["r_win"]}px; overflow: hidden; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px)">'
                f'<div style="width: 100%; height: 100%; box-sizing: border-box; overflow: hidden; opacity: {s["inactive_alpha"]}; background: {bg or s["win_bg"]}; {win_style(s, active)}; display: flex; flex-direction: column">'
                f'<div style="flex: 1 1 auto; min-height: 0; position: relative">{inner}</div></div></div>')
    blur = f"backdrop-filter: blur({s['blur']}px) saturate(1.3); -webkit-backdrop-filter: blur({s['blur']}px) saturate(1.3); " if s.get("blur") else ""
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; {blur}background: {bg or s["win_bg"]}; {win_style(s, active)}; display: flex; flex-direction: column">'
            f'{extra}<div style="flex: 1 1 auto; min-height: 0; position: relative">{inner}</div></div>')


def terminal(s):
    mono = s["mono_font"]
    fg, mut, acc, acc2 = s["term_fg"], s["term_muted"], s.get("term_accent", s["accent"]), s.get("term_accent2", s["accent2"])
    rows = [("OS", "Arch Linux x86_64"), ("Host", "ThinkPad E495"), ("WM", "niri 26.04"),
            ("Shell", "Ambxst 1.4.2"), ("CPU", "Ryzen 5 3500U"), ("GPU", "Radeon Vega 8"), ("Memory", "3.1 / 15.6 GiB")]
    info = "".join(f'<div style="display: flex; gap: 12px"><span style="width: 64px; color: {acc}; font-weight: 700">{k}</span><span style="color: {fg}">{v}</span></div>' for k, v in rows)
    sw = "".join(f'<span style="width: 22px; height: 12px; background: {c}"></span>' for c in s["swatches"])
    prompt = s.get("prompt", "❯")
    logo = f'<div style="color: {acc}; flex: 0 0 auto">{svg(I_TRI, 96, 1.2)}</div>'
    return (f'<div style="padding: 16px 18px; font-family: {mono}; font-size: 13px; line-height: 1.55; color: {fg}">'
            f'<div><span style="color: {acc2}">~</span> <span style="color: {acc}">{prompt}</span> fastfetch</div>'
            f'<div style="display: flex; gap: 22px; align-items: center; margin: 12px 0 10px">{logo}<div style="display: flex; flex-direction: column">'
            f'<div style="color: {acc}; font-weight: 700">david<span style="color: {fg}">@</span>e495</div><div style="color: {mut}">────────────────</div>{info}'
            f'<div style="display: flex; gap: 0; margin-top: 8px">{sw}</div></div></div>'
            f'<div><span style="color: {acc2}">~/dots</span> <span style="color: {mut}">on</span> <span style="color: {acc}">main</span> <span style="color: {acc}">{prompt}</span> matugen image dusk.jpg</div>'
            f'<div style="color: {mut}">✓ 14 шаблонов обновлено за 0.21 с</div>'
            f'<div><span style="color: {acc2}">~/dots</span> <span style="color: {acc}">{prompt}</span> <span style="display: inline-block; width: 8px; height: 15px; vertical-align: -3px; background: {fg}"></span></div>'
            f'</div>')


def files(s, w):
    fg, mut, acc = s["win_fg"], s["win_muted"], s["accent"]
    r = s["r_small"]
    side_items = ["Домашняя", "Документы", "Загрузки", "Изображения", "Музыка", "Видео"]
    side = "".join(
        f'<div style="height: 30px; display: flex; align-items: center; gap: 8px; padding: 0 10px; border-radius: {r}px; '
        f'background: {s["sel_bg"] if t == "Изображения" else "transparent"}; color: {s["sel_fg"] if t == "Изображения" else fg}">{svg(I_FOLDER, 15)}<span>{t}</span></div>'
        for t in side_items)
    names = ["Закаты", "Лес", "Город", "Горы", "Абстракция", "Минимал"]
    tiles = "".join(
        f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px"><div style="color: {acc}">{svg(I_FOLDER, 46, 1.3)}</div><span style="color: {fg}; font-size: 12px">{n}</span></div>'
        for n in names)
    thumbs = "".join(
        f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="height: 62px; border-radius: {r}px; background: {g}"></div><span style="color: {mut}; font-size: 12px">{n}</span></div>'
        for g, n in zip(s["thumbs"], ["dusk.jpg", "forest.jpg", "grid.png"]))
    hb = s.get("header_bg", "transparent")
    head = (f'<div style="height: 44px; flex: 0 0 auto; display: flex; align-items: center; gap: 10px; padding: 0 12px; background: {hb}; border-bottom: 1px solid {s["divider"]}; color: {fg}">'
            f'{svg(I_LEFT, 16)}{svg(I_RIGHT, 16)}'
            f'<div style="flex: 1 1 auto; height: 28px; display: flex; align-items: center; padding: 0 10px; border-radius: {r}px; background: {s["field_bg"]}; color: {fg}; font-size: 13px">Домашняя  /  Изображения  /  <b style="margin-left: 4px">Обои</b></div>'
            f'{svg(I_SEARCH, 16)}</div>')
    body = (f'<div style="flex: 1 1 auto; display: flex; min-height: 0">'
            f'<div style="width: 150px; flex: 0 0 auto; padding: 10px 8px; display: flex; flex-direction: column; gap: 2px; background: {s.get("side_bg", "transparent")}; border-right: 1px solid {s["divider"]}; font-size: 13px">{side}</div>'
            f'<div style="flex: 1 1 auto; padding: 16px; display: flex; flex-direction: column; gap: 16px">'
            f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px 8px">{tiles}</div>'
            f'<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">{thumbs}</div></div></div>')
    return f'<div style="height: 100%; display: flex; flex-direction: column; font-family: {s["ui_font"]}; white-space: pre">{head}{body}</div>'


def peek(s):
    fg, mut = s["win_fg"], s["win_muted"]
    lines = "".join(f'<div style="height: 9px; width: {w}%; border-radius: 4px; background: {s["divider"]}"></div>' for w in (70, 90, 55, 80, 40, 85, 60))
    return (f'<div style="padding: 16px; display: flex; flex-direction: column; gap: 12px; font-family: {s["ui_font"]}">'
            f'<div style="font-weight: 700; color: {fg}; font-size: 14px">Заметки</div>{lines}</div>')


def notification(s, top):
    r = s["r_panel"]
    x = W - 16 - 330
    if s["bar"] in ("pills", "float", "blocks", "floatbottom"):
        x = W - s.get("bar_margin", 8) - 330
    fg, mut = s["pop_fg"], s["pop_muted"]
    return (f'<div style="position: absolute; left: {x}px; top: {top}px; width: 330px; box-sizing: border-box; padding: 12px 14px; {panel_bg(s, "pop")}; {panel_border(s)}; border-radius: {r}px; '
            f'box-shadow: {s.get("pop_shadow", s.get("panel_shadow", "none"))}; display: flex; gap: 12px; align-items: flex-start; font-family: {s["ui_font"]}">'
            f'<div style="width: 36px; height: 36px; flex: 0 0 auto; border-radius: {max(s["r_small"], 0)}px; background: {s["accent"]}; color: {s["on_accent"]}; display: flex; align-items: center; justify-content: center">{svg(I_DL, 18)}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><div style="color: {fg}; font-weight: 700; font-size: 13px">Загрузка завершена</div>'
            f'<div style="color: {mut}; font-size: 12px">ambxst-arch-dots.tar.gz · 18 МБ</div></div></div>')


I_PLAY = '<path d="M8 5v14l11-7z" fill="currentColor" stroke="none"></path>'
I_PREV = '<path d="M6 5v14"></path><path d="M18 5L9 12l9 7z" fill="currentColor"></path>'
I_NEXT = '<path d="M18 5v14"></path><path d="M6 5l9 7-9 7z" fill="currentColor"></path>'
I_MOON = '<path d="M20 14A8 8 0 0 1 10 4a8 8 0 1 0 10 10z"></path>'
I_SUN = '<circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"></path>'


def card(s, inner, extra=""):
    return (f'<div style="box-sizing: border-box; padding: 16px; {panel_bg(s, "pop")}; {panel_border(s)}; border-radius: {s["r_panel"]}px; box-shadow: {s.get("panel_shadow", "none")}; {extra}">{inner}</div>')


def slider(s, icon, pct):
    r = min(s["r_panel"], 99)
    return (f'<div style="height: 36px; border-radius: {r}px; background: {s["field_bg"]}; position: relative; overflow: hidden">'
            f'<div style="position: absolute; left: 0; top: 0; bottom: 0; width: {pct}%; background: {s["accent"]}; border-radius: {r}px"></div>'
            f'<div style="position: absolute; left: 12px; top: 10px; color: {s["on_accent"]}">{svg(icon, 16)}</div></div>')


def media(s, compact=False):
    fg, mut = s["pop_fg"], s["pop_muted"]
    art = f'<div style="width: {48 if compact else 64}px; height: {48 if compact else 64}px; flex: 0 0 auto; border-radius: {max(s["r_small"], 0)}px; background: {s["thumbs"][0]}"></div>'
    ctl = f'<div style="display: flex; gap: 14px; align-items: center; color: {fg}">{svg(I_PREV, 16)}<div style="width: 34px; height: 34px; border-radius: 99px; background: {s["accent"]}; color: {s["on_accent"]}; display: flex; align-items: center; justify-content: center">{svg(I_PLAY, 16)}</div>{svg(I_NEXT, 16)}</div>'
    return (f'<div style="display: flex; gap: 14px; align-items: center">{art}<div style="flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; gap: 3px">'
            f'<div style="color: {fg}; font-weight: 700; font-size: 13px">Ночной город</div><div style="color: {mut}; font-size: 12px">Synth Collective · 2:14 / 4:02</div>'
            f'<div style="height: 4px; border-radius: 4px; background: {s["field_bg"]}; margin-top: 4px"><div style="width: 55%; height: 4px; border-radius: 4px; background: {s["accent"]}"></div></div></div>{ctl}</div>')


def control_center(s, top):
    m = s.get("bar_margin", 8) or 8
    x = W - m - 360
    fg, mut = s["pop_fg"], s["pop_muted"]
    rr = s["r_small"]
    tog = lambda ic, t, on: (f'<div style="height: 52px; box-sizing: border-box; border-radius: {s["r_panel"]}px; padding: 0 14px; display: flex; align-items: center; gap: 10px; '
                             f'background: {s["accent"] if on else s["field_bg"]}; color: {s["on_accent"] if on else fg}; font-size: 13px; font-weight: 600">{svg(ic, 16)}{t}</div>')
    toggles = (f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">'
               f'{tog(I_WIFI, "Wi-Fi", True)}{tog(I_BT, "Bluetooth", True)}{tog(I_MOON, "Не беспокоить", False)}{tog(I_SUN, "Ночной свет", False)}</div>')
    head = (f'<div style="display: flex; align-items: center; gap: 12px"><div style="width: 40px; height: 40px; border-radius: 99px; background: {s["thumbs"][1]}"></div>'
            f'<div style="flex: 1 1 auto"><div style="color: {fg}; font-weight: 700; font-size: 14px">david</div><div style="color: {mut}; font-size: 12px">работает 3 ч 12 мин</div></div>'
            f'<div style="color: {fg}">{svg(I_BAT, 18)}</div></div>')
    notif = (f'<div style="display: flex; flex-direction: column; gap: 8px">' + "".join(
        f'<div style="padding: 10px 12px; border-radius: {rr}px; background: {s["field_bg"]}"><div style="color: {fg}; font-weight: 600; font-size: 13px">{a}</div><div style="color: {mut}; font-size: 12px">{b}</div></div>'
        for a, b in [("Загрузка завершена", "ambxst-arch-dots.tar.gz · 18 МБ"), ("Обновления", "pacman: 12 пакетов")]) + '</div>')
    inner = f'<div style="display: flex; flex-direction: column; gap: 14px">{head}{toggles}{slider(s, I_VOL, 64)}{slider(s, I_SUN, 80)}<div style="padding: 12px; border-radius: {s["r_panel"]}px; background: {s["field_bg"]}">{media(s, True)}</div>{notif}</div>'
    if s.get("cc_attached"):
        col = s["bar_bg"]; c = 16; bh = s.get("bar_h", 40); x = W - 360
        return (f'<div style="position: absolute; left: {x}px; top: {bh}px; width: 360px; box-sizing: border-box; padding: 16px; background: {col}; border-radius: 0 0 0 {s["r_panel"]}px">{inner}</div>'
                f'<div style="position: absolute; left: {x - c}px; top: {bh}px; width: {c}px; height: {c}px; background: radial-gradient(circle at 0 100%, transparent {c - 0.5}px, {col} {c}px)"></div>')
    return f'<div style="position: absolute; left: {x}px; top: {top}px; width: 360px">{card(s, inner)}</div>'


def widgets(s, l, t, wdt, h):
    fg, mut, acc = s["pop_fg"], s["pop_muted"], s["accent"]
    g = s["gap"]
    clock_c = card(s, f'<div style="font-size: 64px; font-weight: 700; line-height: 1; color: {fg}; letter-spacing: -1px">14:32</div><div style="color: {mut}; font-size: 14px; margin-top: 8px">пятница, 18 декабря</div>', "grid-column: span 2")
    days = "".join(f'<div style="height: 22px; display: flex; align-items: center; justify-content: center; border-radius: 99px; font-size: 11px; background: {acc if d == 18 else "transparent"}; color: {s["on_accent"] if d == 18 else fg}">{d}</div>' for d in range(1, 29))
    cal = card(s, f'<div style="color: {fg}; font-weight: 700; font-size: 13px; margin-bottom: 8px">Декабрь</div><div style="display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 2px">{days}</div>')
    weather = card(s, f'<div style="color: {acc}">{svg(I_SUN, 30)}</div><div style="font-size: 34px; font-weight: 700; color: {fg}; margin-top: 6px">−3°</div><div style="color: {mut}; font-size: 12px">Ясно · ощущается −7°</div>')
    bars = "".join(f'<div style="display: flex; flex-direction: column; gap: 4px"><div style="display: flex; justify-content: space-between; font-size: 12px; color: {fg}"><span>{n}</span><span style="color: {mut}">{p}%</span></div><div style="height: 6px; border-radius: 6px; background: {s["field_bg"]}"><div style="width: {p}%; height: 6px; border-radius: 6px; background: {acc}"></div></div></div>' for n, p in [("CPU", 12), ("RAM", 20), ("Диск", 46)])
    stats = card(s, f'<div style="display: flex; flex-direction: column; gap: 10px">{bars}</div>', "grid-column: span 2")
    med = card(s, media(s), "grid-column: span 2")
    return (f'<div style="position: absolute; left: {l}px; top: {t}px; width: {wdt}px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: {g}px; font-family: {s["ui_font"]}">'
            f'{clock_c}{cal}{weather}{stats}{med}</div>')


def island_media(s):
    nw, nh = 520, 84
    r = s["r_panel"]
    inner = media(dict(s, pop_fg=s["bar_fg"], pop_muted=s["bar_muted"]), True)
    return (f'<div style="position: absolute; left: {(W - nw) // 2}px; top: 0; width: {nw}px; height: {nh}px; box-sizing: border-box; padding: 0 22px; {panel_bg(s)}; {panel_border(s)}; border-top: none; '
            f'border-radius: 0 0 {r + 8}px {r + 8}px; box-shadow: {s.get("panel_shadow", "none")}; display: flex; align-items: center; font-family: {s["ui_font"]}">'
            f'<div style="flex: 1 1 auto">{inner}</div></div>')


def wall_html(s):
    if s.get("img"):
        return f'<img src="{wall_src(s["img"])}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {s.get("img_pos", "center")}">'
    return f'<div style="position: absolute; inset: 0; {s["wall"]}"></div>'


def board(s, idx):
    t, l, b = insets(s)
    g, gi = s["gap"], s.get("gap_in", s["gap"])
    avail_w = W - l
    h = H - t - b
    w1 = int(avail_w * 0.47) - g
    w2 = int(avail_w * 0.40)
    x1 = l
    x2 = x1 + w1 + gi
    x3 = x2 + w2 + gi
    lay = s.get("layout", "tile3")
    if lay == "widgets":
        ww = 560
        wins = widgets(s, l, t, W - l - ww - 2 * g, h) + window(s, W - g - ww, t, ww, h, terminal(s), True, s.get("term_bg"))
    elif s.get("wall") or s.get("img"):
        wa = int(avail_w * 0.37); wb = int(avail_w * 0.33)
        wins = (window(s, x1, t, wa, h, terminal(s), True, s.get("term_bg")) +
                window(s, x1 + wa + gi, t, wb, h, files(s, wb), False))
    else:
        wins = (window(s, x1, t, w1, h, terminal(s), True, s.get("term_bg")) +
                window(s, x2, t, w2, h, files(s, w2), False) +
                window(s, x3, t, 420, h, peek(s), False))
    over = ""
    if s.get("cc"):
        over += control_center(s, t)
    if s.get("island_media"):
        over += island_media(s)
    notif_top = t + 10
    if s["bar"] in ("notch", "notchdock"):
        notif_top = 12
    if s["bar"] in ("bottom", "fullbottom", "bottomfloat", "floatbottom"):
        notif_top = 16
    fonts = s["fonts"]
    font_link = f'<link href="https://fonts.googleapis.com/css2?{"&amp;".join("family=" + f for f in fonts)}&amp;display=swap" rel="stylesheet">'
    html = f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>{idx:02d} · {s["name"]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
{font_link}
<style>
body{{margin:0}}
a{{color:{s["accent"]}}}a:hover{{color:{s["accent2"]}}}
</style>
</helmet>
<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; font-family: {s["ui_font"]}; color: {s["win_fg"]}">
{wall_html(s)}
{s.get("wall_extra", "")}
{wins}
{bar(s) if not s.get("island_media") else ""}
{over}
{notification(s, notif_top) if not (s.get("cc") or s.get("no_notif")) else ""}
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
    return html


def main():
    os.makedirs(PROJ, exist_ok=True)
    cols, gapx, note_h, row_gap = 4, 80, 330, 160
    boards, order, notes = {}, [], {}
    notes["title"] = {"x": 0, "y": -1000, "text": "Зелёные стили: 13 для Ambxst + Bioma", "kind": "title1", "maxW": cols * W + (cols - 1) * gapx}
    notes["intro"] = {"x": 0, "y": -820, "w": 3 * W, "size": "l", "fill": "gray", "text": INTRO}
    for i, s in enumerate(STYLES, 1):
        fn = "Main.dc.html" if i == 1 else f"S{i:02d}-{s['id']}.dc.html"
        with open(os.path.join(PROJ, fn), "w") as f:
            f.write(board(s, i))
        c, r = (i - 1) % cols, (i - 1) // cols
        x, y = c * (W + gapx), r * (H + 40 + note_h + row_gap)
        boards[fn] = {"x": x, "y": y, "w": W, "h": H, "title": f"{i}. {s['name']}"}
        order.append(fn)
        notes[f"n{i:02d}"] = {"x": x, "y": y + H + 40, "w": W, "text": s["note"], "size": "m", "fill": "gray"}
    i = len(STYLES)
    for j, (fn, html, title, note) in enumerate(bioma_boards(BIOMA, wall_src, sys.modules[__name__]), 1):
        k = i + j
        with open(os.path.join(PROJ, fn), "w") as f:
            f.write(html)
        c, r = (k - 1) % cols, (k - 1) // cols
        x, y = c * (W + gapx), r * (H + 40 + note_h + row_gap)
        boards[fn] = {"x": x, "y": y, "w": W, "h": H, "title": title}
        order.append(fn)
        notes[f"b{j:02d}"] = {"x": x, "y": y + H + 40, "w": W, "text": note, "size": "m", "fill": "teal"}
    doc = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
           "title": "Ambxst на niri: зелёные стили + Bioma", "launch": {"view": "canvas"}, "pages": [],
           "boards": boards, "order": order, "notes": notes, "designSystems": []}
    with open(os.path.join(PROJ, "canvas.json"), "w") as f:
        json.dump(doc, f, ensure_ascii=False)
    print(len(order), "boards")


if __name__ == "__main__":
    main()
