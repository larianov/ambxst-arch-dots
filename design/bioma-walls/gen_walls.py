"""Bioma: настоящие скриншоты с 14 обоями и палитрой matugen. Страница walls холста."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]; BL = json.load(open(sys.argv[2])); PAL = sys.argv[3]
os.makedirs(OUT, exist_ok=True)
NAMES = [("monstera","Монстера"),("leaves","Листва"),("path","Лесная тропа"),("swamp","Болото"),("ink","Тушь и нефрит"),("lake","Озеро"),("bamboo","Бамбук"),("bioma","Родные обои Bioma"),("dragon","Нефритовый дракон"),("cells","Клетки"),("lofi","Лоу-фай"),("street","Ночная улица"),("phosphor","Фосфор"),("cartoon","Мультяшный лес")]
BLUE = {"leaves","path","swamp","dragon"}
FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;600&amp;family=JetBrains+Mono:wght@500&amp;display=swap">'
def page(title, w, h, body):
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
{FONT}
<style>
body{{margin:0}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; background: #10140f; font-family: 'Golos Text', system-ui, sans-serif; color: #e6ece3; overflow: hidden">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
def chip(label, hexv):
    return f'<div style="display: flex; flex-direction: column; gap: 6px; width: 120px"><div style="height: 56px; border-radius: 14px; background: {hexv}; border: 1px solid rgba(255,255,255,.18)"></div><div style="font-size: 15px; color: #aab5a6">{label}</div><div style="font: 500 16px \'JetBrains Mono\', monospace">{hexv}</div></div>'
def cap(x, y, text, size=20):
    return f'<div style="position: absolute; left: {x}px; top: {y}px; padding: 8px 14px; border-radius: 10px; background: rgba(16,20,15,.85); font-size: {size}px; font-weight: 600">{text}</div>'
boards, order = {}, []
W, H, BH = 1366, 768, 1000
for i, (k, name) in enumerate(NAMES):
    p = json.load(open(f"{PAL}/{k}-palette.json"))
    warn = '<div style="font-size: 17px; color: #f2c14e">matugen увёл акцент в голубой. Исправление: source_color_index, внизу страницы.</div>' if k in BLUE else '<div style="font-size: 17px; color: #aab5a6">Схема Tonal spot, тёмная, как в Bioma по умолчанию.</div>'
    body = f'''<img src="{BL[k+'-desk']}" alt="Bioma с обоями {name}" style="position: absolute; left: 0; top: 0; width: {W}px; height: {H}px">
<div style="position: absolute; left: 0; top: {H}px; width: {W}px; height: {BH-H}px; box-sizing: border-box; padding: 24px 32px; display: flex; gap: 32px; align-items: flex-start">
<div style="display: flex; flex-direction: column; gap: 10px; width: 330px"><div style="font-size: 34px; font-weight: 600">{i+1}. {name}</div>{warn}</div>
<div style="display: flex; gap: 16px">{chip("фон", p["background"])}{chip("текст", p["text"])}{chip("primary", p["primary"])}{chip("secondary", p["secondary"])}</div>
</div>
<img src="{BL[k+'-theme']}" alt="Панель темы" style="position: absolute; right: 24px; top: {H+20}px; width: 342px; height: 192px; border-radius: 12px; border: 1px solid rgba(255,255,255,.2)">'''
    fn = f"W{i+1:02d}-{k}.dc.html"
    open(f"{OUT}/{fn}", "w").write(page(f"Bioma — {name}", W, BH, body))
    boards[fn] = {"x": (i % 4) * (W + 80), "y": (i // 4) * (BH + 160), "w": W, "h": BH, "title": f"{i+1}. {name}", "page": "walls"}
    order.append(fn)
Y2 = 4 * (BH + 160) + 380
# before/after
w4, h4 = 683, 384
fix = {"leaves": ("Листва", 1), "path": ("Лесная тропа", 1), "swamp": ("Болото", 1), "dragon": ("Нефритовый дракон", 2)}
body = ""
for j, (k, (nm, idx)) in enumerate(fix.items()):
    body += f'<img src="{BL[k+"-desk"]}" alt="{nm}, было" style="position: absolute; left: {j*w4}px; top: 0; width: {w4}px; height: {h4}px">'
    body += f'<img src="{BL[k+"-fix"]}" alt="{nm}, стало" style="position: absolute; left: {j*w4}px; top: {h4}px; width: {w4}px; height: {h4}px">'
    body += cap(j*w4+16, h4-58, f"{nm}: было, индекс 0", 18) + cap(j*w4+16, 2*h4-58, f"стало: source_color_index {idx}", 18)
fn = "X1-fix.dc.html"; open(f"{OUT}/{fn}", "w").write(page("Голубой → зелёный", 4*w4, 2*h4, body))
boards[fn] = {"x": 0, "y": Y2, "w": 4*w4, "h": 2*h4, "title": "Голубой → зелёный одной настройкой", "page": "walls"}; order.append(fn)
# schemes
sch = [("tonal-spot","Tonal spot (по умолчанию)"),("content","Content (= Fidelity)"),("expressive","Expressive"),("rainbow","Rainbow"),("neutral","Neutral"),("fidelity","Fidelity")]
body = ""
for j, (s, nm) in enumerate(sch):
    x, y = (j % 3) * w4, (j // 3) * h4
    body += f'<img src="{BL["swamp-scheme-"+s]}" alt="{nm}" style="position: absolute; left: {x}px; top: {y}px; width: {w4}px; height: {h4}px">' + cap(x+16, y+h4-58, nm, 18)
fn = "X2-schemes.dc.html"; open(f"{OUT}/{fn}", "w").write(page("Схемы matugen на одних обоях", 3*w4, 2*h4, body))
boards[fn] = {"x": 4*w4+80, "y": Y2, "w": 3*w4, "h": 2*h4, "title": "Одни обои, 6 схем matugen", "page": "walls"}; order.append(fn)
Y3 = Y2 + 2*h4 + 200
body = f'<img src="{BL["ink-light-desk"]}" alt="Светлая тема" style="position: absolute; left: 0; top: 0; width: {W}px; height: {H}px"><img src="{BL["ink-light-theme"]}" alt="Светлая тема, панель" style="position: absolute; left: {W}px; top: 0; width: {W}px; height: {H}px">'
fn = "X3-light.dc.html"; open(f"{OUT}/{fn}", "w").write(page("Светлый вариант", 2*W, H, body))
boards[fn] = {"x": 0, "y": Y3, "w": 2*W, "h": H, "title": "Светлый вариант: Тушь и нефрит, variant light", "page": "walls"}; order.append(fn)
body = ""
for j, k in enumerate(fix):
    body += f'<img src="{BL[k+"-lock"]}" alt="Экран блокировки" style="position: absolute; left: {j*w4}px; top: 0; width: {w4}px; height: {h4}px">'
fn = "X4-lock.dc.html"; open(f"{OUT}/{fn}", "w").write(page("Экран блокировки", 4*w4, h4, body))
boards[fn] = {"x": 2*W+80, "y": Y3, "w": 4*w4, "h": h4, "title": "Экран блокировки Bioma берёт те же обои и палитру", "page": "walls"}; order.append(fn)
json.dump({"boards": boards, "order": order, "Y2": Y2, "Y3": Y3}, open(f"{OUT}/layout.json", "w"), ensure_ascii=False)
print(len(order), "boards")
