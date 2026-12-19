import json, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def org(*items, size=None):
    out = []
    for t, c, r in items:
        e = {"type": t, "col": c, "row": r, "monitor": "primary", "id": f"{t}-{c}-{r}"}
        if size: e["size"] = size
        out.append(e)
    return out
def mat(scheme="tonal-spot", idx=0, variant="dark"):
    return {"source": "matugen", "matugen": {"variant": variant, "scheme": "scheme-" + scheme, "source_color_index": idx}}
def man(p): return {"source": "manual", "palette": p}
pal = {
 "mist":   ["#1C2220", "#D9DFDA", "#8FB59A", "#B7C4A0"],
 "mossy":  ["#171C13", "#DCE3C8", "#9BBF6A", "#C9A55C"],
 "jade":   ["#041312", "#CFF5EA", "#2EE6B0", "#A0E870"],
}
S = [
 # n, slug, name, wall, theme, fonts(expr, tech), radius, gap, opacity, blur, organisms, fx
 (15,"mistwood","Туманный лес","mistwood.jpg",man("mist"),("Lora","Jost"),40,24,0.55,8,org(("clock",0,0)),{}),
 (16,"hills","Холмы","hills.jpg",mat("tonal-spot"),("Commissioner","Jost"),100,32,0.6,8,org(("clock",0,0),("calendar",0,1)),{}),
 (17,"moonsea","Лунное море","moonsea.jpg",mat("expressive"),("Philosopher","Exo 2"),80,24,0.6,7,org(("clock",4,0),("cytoplasm",4,1)),{"inner_light":True}),
 (18,"fern","Папоротник","fern.jpg",mat("tonal-spot"),("Rubik","Martian Mono"),20,16,0.82,4,org(("clock",0,0),("vitals",2,0),("plankton",4,0),("calendar",0,1),("note",2,1),("rings",4,1),size="compact"),{}),
 (19,"moss","Мох","moss.jpg",man("mossy"),("Alegreya Sans","Fira Code"),60,20,0.7,6,org(("clock",0,0),("adipose",0,1)),{}),
 (20,"greenmist","Зелёная дымка","greenmist.jpg",mat("tonal-spot",0,"light"),("Spectral","Commissioner"),70,28,0.7,6,org(("clock",2,1)),{}),
 (21,"bamboo2","Ночной бамбук","bamboo2.jpg",mat("content"),("Sofia Sans Condensed","JetBrains Mono"),0,12,0.88,3,org(("clock",0,0),("vitals",2,0),("plankton",4,0)),{}),
 (22,"mirror","Зеркало","mirror.jpg",mat("vibrant"),("Manrope","Unbounded"),100,32,0.45,10,org(("clock",0,0),("plankton",0,1)),{}),
 (23,"stairs","Лестница","stairs.jpg",mat("fidelity"),("Literata","Jost"),50,20,0.65,6,org(("clock",0,0),("note",0,1)),{}),
 (24,"valley","Долина","valley.jpg",mat("neutral"),("IBM Plex Serif","IBM Plex Mono"),30,20,0.75,5,org(("clock",4,0),("cytoplasm",4,1)),{}),
 (25,"glow","Нефритовый туман","glow.jpg",man("jade"),("Geologica","Tektur"),30,16,0.6,8,org(("clock",0,0),("plankton",0,1),("adipose",0,2)),{"mycelium":True,"inner_light":True}),
 (26,"lotus","Лотос","lotus.jpg",mat("tonal-spot",1),("Noto Serif","Nunito"),70,28,0.62,7,org(("clock",4,0),("calendar",4,1)),{}),
]
os.makedirs(f"{P}/palettes", exist_ok=True)
for k, (bg, tx, pr, se) in pal.items():
    json.dump({"name": k, "background": bg, "text": tx, "primary": pr, "secondary": se}, open(f"{P}/palettes/{k}.json", "w"), indent=2)
for n, slug, name, wall, theme, (fe, ft), rad, gap, op, bl, orgs, fx in S:
    ap = {"edge": 12, "radius": rad, "gap": gap, "inner_light": False, "mycelium": False}
    ap.update(fx)
    st = {"name": name, "wallpaper": wall, "bioma": {"theme": theme,
          "fonts": {"expressive": fe, "technical": ft, "mono": "JetBrains Mono"},
          "appearance": ap, "cell": {"opacity": op, "blur": True, "blurStrength": bl}, "organisms": orgs}}
    json.dump(st, open(f"{P}/styles/{n:02d}-{slug}.json", "w"), ensure_ascii=False, indent=2)
print("ok")
