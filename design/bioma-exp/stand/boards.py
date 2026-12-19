import json, os, glob
from PIL import Image, ImageDraw, ImageFont
P='/tmp/claude-0/s/458711524809/scratchpad'; E=P+'/stand/exp'; O=P+'/exp_boards'; os.makedirs(O,exist_ok=True)
F=P+'/stand/home/.local/share/fonts/'
fb=ImageFont.truetype(F+'GolosText[wght].ttf',30); fs=ImageFont.truetype(F+'GolosText[wght].ttf',18)
for st in sorted(glob.glob(P+'/pack/styles/[12][0-9]-*.json')):
    n=os.path.basename(st)[:-5]; num=int(n[:2])
    if num<15: continue
    s=json.load(open(st)); b=s['bioma']; t=b['theme']
    th=('matugen '+t['matugen']['scheme'].replace('scheme-','')+(' light' if t['matugen']['variant']=='light' else '')+f" idx{t['matugen']['source_color_index']}") if t['source']=='matugen' else 'палитра '+t['palette']
    im=Image.new('RGB',(1366,1000),(14,18,14)); d=ImageDraw.Draw(im)
    im.paste(Image.open(f'{E}/{num}-desk.png').convert('RGB'),(0,0))
    im.paste(Image.open(f'{E}/{num}-cell.png').convert('RGB').resize((410,230)),(940,756))
    d.text((24,786),f"{num}. {s['name']}",font=fb,fill=(225,235,220))
    a=b['appearance']; c=b['cell']
    lines=[f"Шрифты: {b['fonts']['expressive']} + {b['fonts']['technical']}",f"Цвет: {th}",
           f"Скругление {a['radius']}%, зазор {a['gap']}, стекло {c['opacity']} / blur {c['blurStrength']}",
           "Виджеты: "+', '.join(o['type'] for o in b['organisms'])+(' (compact)' if b['organisms'][0].get('size') else '')]
    for i,l in enumerate(lines): d.text((24,836+i*30),l,font=fs,fill=(170,190,165))
    im.save(f'{O}/{n}.jpg',quality=88)
print(sorted(os.listdir(O)))
