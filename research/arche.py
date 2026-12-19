import json,re,collections,sys
R=json.load(open('big/res.json'))
def num(s):
    m=re.match(r'\s*(-?\d+(?:\.\d+)?)',str(s)) if s is not None else None; return float(m.group(1)) if m else None
def on(x): return str(x).lower() in ('true','yes','1','on')
rows=[]
for k,v in R.items():
    h=v.get('hypr'); n=v.get('niri'); w=v.get('waybar'); t=v['tree']
    if not (h or n): continue
    r = num(h['rounding']) if h else num(n['radius'])
    if h:
        go=h['gaps_out']; g=(num(h['gaps_in']) or 0)*2
        acc='grad' if h['grad_border'] else ('border' if (num(h['border_size']) or 0)>=1 else 'none')
        glass = on(h['blur']) and (num(h['inactive_opacity']) or 1)<1
        shadow=on(h['shadow'])
    else:
        g=num(n['gaps']); acc='grad' if n['grad'] else ('border' if n['border']=='on' else ('ring' if n['focus_ring']!='off' else 'none'))
        glass=n['blur'] or n['opacity']; shadow=n['shadow']
    if w:
        bar=w['position']+('-blocks' if w['transparent_bg'] else ('-float' if w['margin'] and any(int(x)>0 for x in w['margin'].split()) else '-strip'))
    else:
        sh=[s for s in ['noctalia','caelestia','dms','end4','ambxst','hyprpanel','ags','eww','quickshell'] if s in t]
        bar='shell:'+sh[0] if sh else '?'
    R_='square' if r is not None and r<=3 else 'soft' if r is not None and r<=9 else 'round' if r is not None and r<=16 else 'bubbly' if r is not None else '?'
    G='tight' if g is not None and g<=6 else 'mid' if g is not None and g<=14 else 'airy' if g is not None else '?'
    D='glass' if glass else 'shadow' if shadow else 'flat'
    rows.append(dict(k=k,bar=bar,R=R_,G=G,acc=acc,D=D))
print(len(rows))
for key in ['bar','R','G','acc','D']:
    print(key,collections.Counter(x[key] for x in rows).most_common(10))
C=collections.Counter((x['R'],x['G'],x['acc'],x['D']) for x in rows if '?' not in (x['R'],x['G']))
print('\nTOP combos (radius,gaps,accent,depth):')
for c,nn in C.most_common(25): print(nn,c)
json.dump(rows,open('big/arche.json','w'))
