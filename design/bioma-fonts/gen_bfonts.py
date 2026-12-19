"""Bioma: одна доска (пустой стол), восемь пар шрифтов. fonts.expressive + fonts.technical."""
import json, os, sys, datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "green2"))
import bioma_fonts as bf
from green2 import BIOMA

LOCAL = os.environ.get("LOCAL") == "1"
WALLS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("WALLS","walls2.json"))))
ROOT = sys.argv[1]
PROJ = os.path.join(ROOT, "project")
W, H = 1366, 768


def wall_src(k):
    return ("file:///tmp/claude-0/s/458711524809/scratchpad/green2/walls/" + k + ".jpg") if LOCAL else WALLS[k]


# (id, название, expressive, technical, css-семейства, заметка)
PAIRS = [
    ("orig", "Как в Bioma: IBM Plex Serif + Orbitron", "IBM Plex Serif", "Orbitron", "IBM+Plex+Serif:wght@400;500;600&family=Orbitron:wght@500;600;700",
     "Родная пара. Плюсы: сразу узнаётся, засечки делают «человеческий» текст тёплым, Orbitron — «приборный».\nМинусы: в Orbitron нет кириллицы — русские имена сетей, файлов и раскладки уйдут в запасной шрифт; Orbitron широкий и громкий, на 1366×768 быстро съедает место."),
    ("exo", "Golos Text + Exo 2", "Golos Text", "Exo 2", "Golos+Text:wght@400;500;600&family=Exo+2:wght@500;600;700",
     "Ближе всего к духу оригинала, но с кириллицей в обоих голосах. Exo 2 — тот же «научно-фантастический» тон, только уже и спокойнее Orbitron. Golos Text — ровный гротеск, хорошо читается мелким."),
    ("unbounded", "Manrope + Unbounded", "Manrope", "Unbounded", "Manrope:wght@400;500;600;700&family=Unbounded:wght@500;600;700",
     "Современная пара. Unbounded — широкий и округлый, цифры крупные и мягкие; Manrope — лёгкий гротеск. Минус: Unbounded тоже широкий, длинные подписи надо держать короткими."),
    ("tektur", "Onest + Tektur", "Onest", "Tektur", "Onest:wght@400;500;600&family=Tektur:wght@500;600;700",
     "Техно с острыми срезами: Tektur похож на шрифт приборной панели, но уже Orbitron и с кириллицей. Onest — нейтральный, не спорит с ним."),
    ("jura", "Literata + Jura", "Literata", "Jura", "Literata:wght@400;500;600&family=Jura:wght@500;600;700",
     "Самая лёгкая и воздушная пара: Jura — тонкий технический, Literata — книжные засечки. Сохраняет идею «засечки для человека», но мягче Plex. Минус: Jura тонкий — на тёмном стекле мелкие подписи слабее."),
    ("martian", "Geologica + Martian Mono", "Geologica", "Martian Mono", "Geologica:wght@400;500;600&family=Martian+Mono:wght@400;500;600",
     "«Приборная доска»: все цифры моноширинные и не прыгают при обновлении, Martian Mono узнаваемый и с кириллицей. Geologica — плотный современный гротеск."),
    ("soft", "Nunito + Comfortaa", "Nunito", "Comfortaa", "Nunito:wght@400;600;700&family=Comfortaa:wght@500;600;700",
     "Органичная, мягкая пара — под «живую» идею Bioma: круглые цифры Comfortaa, дружелюбный Nunito. Минус: теряется «научный» контраст двух голосов."),
    ("garamond", "Cormorant Garamond + IBM Plex Mono", "Cormorant Garamond", "IBM Plex Mono", "Cormorant+Garamond:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500;600",
     "Контрастная, «журнальная»: изящный Garamond для времени и названий, строгий Plex Mono для цифр. Минус: Garamond мелким кеглем бледнеет — подходит, только если не уменьшать масштаб."),
]


def main():
    os.makedirs(PROJ, exist_ok=True)
    B = BIOMA
    boards, order, notes = {}, [], {}
    cols, gapx, note_h, row_gap = 4, 80, 300, 160
    for i, (pid, name, ex, te, css, note) in enumerate(PAIRS, 1):
        bf.HUMAN = f"'{ex}', serif" if "Serif" in ex or ex in ("Literata", "Cormorant Garamond") else f"'{ex}', sans-serif"
        bf.MACHINE = f"'{te}', monospace" if "Mono" in te else f"'{te}', sans-serif"
        bf.FONTS = f'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family={css.replace("&", "&amp;")}&amp;display=swap" rel="stylesheet">'
        html = bf.page(f"{i:02d} · Bioma — {name}", bf.membrane(B) + bf.organisms(B) + bf.notif(B), wall_src("bioma"), B)
        fn = "Main.dc.html" if i == 1 else f"F{i:02d}-{pid}.dc.html"
        open(os.path.join(PROJ, fn), "w").write(html)
        c, r = (i - 1) % cols, (i - 1) // cols
        x, y = c * (W + gapx), r * (H + 40 + note_h + row_gap)
        boards[fn] = {"x": x, "y": y, "w": W, "h": H, "title": f"{i}. {name}"}
        order.append(fn)
        notes[f"n{i:02d}"] = {"x": x, "y": y + H + 40, "w": W, "text": note, "size": "m", "fill": "teal" if i == 1 else "gray"}
    rows = (len(PAIRS) + cols - 1) // cols
    side_x = cols * (W + gapx) + 120
    notes["title"] = {"x": 0, "y": -420, "text": "Bioma: шрифты, возможности и недостатки", "kind": "title1", "maxW": cols * W + (cols - 1) * gapx}
    notes["pros"] = {"x": side_x, "y": 0, "w": 900, "size": "l", "fill": "green", "text": PROS}
    notes["cons"] = {"x": side_x, "y": 1400, "w": 900, "size": "l", "fill": "orange", "text": CONS}
    doc = {"v": 3, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
           "title": "Bioma: шрифты и возможности", "launch": {"view": "canvas"}, "pages": [],
           "boards": boards, "order": order, "notes": notes, "designSystems": []}
    json.dump(doc, open(os.path.join(PROJ, "canvas.json"), "w"), ensure_ascii=False)
    print(len(order), "boards")


PROS = ""
CONS = ""
if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bioma_notes.json")):
    _n = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bioma_notes.json")))
    PROS, CONS = _n["pros"], _n["cons"]

if __name__ == "__main__":
    main()
