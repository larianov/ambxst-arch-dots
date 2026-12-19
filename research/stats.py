import json, re, collections, statistics as st, sys
R = json.load(open(sys.argv[1]))
def num(s):
    if s is None: return None
    if isinstance(s,(int,float)): return float(s)
    m = re.match(r'\s*(-?\d+(?:\.\d+)?)', str(s)); return float(m.group(1)) if m else None
dots = {k:v for k,v in R.items() if 'hypr' in v or 'niri' in v or any(x in v['tree'] for x in ['waybar','ags','eww','quickshell','hyprpanel','ironbar'])}
print('dots total', len(dots))
def hist(vals, bins):
    c = collections.Counter()
    for x in vals:
        for lo,hi,name in bins:
            if lo <= x <= hi: c[name]+=1; break
    return [(n, c[n], round(100*c[n]/max(1,len(vals)))) for _,_,n in bins]
H=[v['hypr'] for v in dots.values() if 'hypr' in v]; N=[v['niri'] for v in dots.values() if 'niri' in v]; W=[v['waybar'] for v in dots.values() if 'waybar' in v]
def gaps_out(s):
    if s is None: return None
    xs=[float(x) for x in re.findall(r'\d+(?:\.\d+)?', s.split(',')[0] if ',' in s else s)]
    return xs[0] if xs else None
rb=[(0,0,'0'),(1,5,'1-5'),(6,9,'6-9'),(10,12,'10-12'),(13,16,'13-16'),(17,24,'17-24'),(25,999,'25+')]
gb=[(0,0,'0'),(1,3,'1-3'),(4,6,'4-6'),(7,10,'7-10'),(11,16,'11-16'),(17,24,'17-24'),(25,999,'25+')]
x=[num(h['rounding']) for h in H if num(h['rounding']) is not None]; print('HYPR rounding n',len(x),'median',st.median(x),hist(x,rb))
x=[num(h['gaps_in']) for h in H if num(h['gaps_in']) is not None]; print('HYPR gaps_in n',len(x),'median',st.median(x),hist(x,gb))
x=[gaps_out(h['gaps_out']) for h in H if gaps_out(h['gaps_out']) is not None]; print('HYPR gaps_out n',len(x),'median',st.median(x),hist(x,gb))
x=[num(h['border_size']) for h in H if num(h['border_size']) is not None]; print('HYPR border n',len(x),'median',st.median(x),collections.Counter(int(i) for i in x).most_common(6))
for k in ['blur','shadow']:
    c=collections.Counter(('on' if str(h[k]).lower() in ('true','yes','1','on') else 'off') for h in H if h[k] is not None); print('HYPR',k,dict(c))
x=[num(h['inactive_opacity']) for h in H if num(h['inactive_opacity']) is not None]; print('HYPR inactive<1',sum(i<1 for i in x),'/',len(x))
print('HYPR layout',collections.Counter((h['layout'] or '').split()[0] if h['layout'] else None for h in H).most_common(4))
print('HYPR gradient border',sum(h['grad_border'] for h in H),'/',len(H),' anim off',sum(h['anim_disabled'] for h in H))
x=[num(n['radius']) for n in N if num(n['radius']) is not None]; print('NIRI radius n',len(x),'of',len(N),'median',st.median(x) if x else '-',hist(x,rb))
x=[num(n['gaps']) for n in N if num(n['gaps']) is not None]; print('NIRI gaps n',len(x),'median',st.median(x),hist(x,gb))
print('NIRI ring', collections.Counter('off' if n['focus_ring']=='off' else 'on' for n in N), 'ring_w', collections.Counter(n['ring_w'] for n in N if n['focus_ring']!='off').most_common(5))
print('NIRI border', collections.Counter(n['border'] for n in N), 'bw', collections.Counter(n['border_w'] for n in N if n['border']=='on').most_common(5))
for k in ['shadow','blur','struts','prefer_no_csd','grad','tab_ind','opacity','anim_off']: print('NIRI',k,sum(bool(n[k]) for n in N),'/',len(N))
print('NIRI center',collections.Counter(n['center'] for n in N).most_common(4),'colw',collections.Counter(n['col_width'] for n in N).most_common(5))
print('WAYBAR pos',collections.Counter(w['position'] for w in W).most_common(), 'n',len(W))
x=[w['height'] for w in W if w['height']]; print('WAYBAR height median',st.median(x),hist(x,[(0,24,'<=24'),(25,30,'25-30'),(31,36,'31-36'),(37,46,'37-46'),(47,999,'47+')]))
print('WAYBAR margin(floating)',sum(bool(w['margin'] and any(int(t)>0 for t in w['margin'].split())) for w in W),'/',len(W),' transparent bg',sum(w['transparent_bg'] for w in W))
mr=[st.median(w['radius']) for w in W if w['radius']]; print('WAYBAR module radius median-of-medians',st.median(mr),hist(mr,rb))
T=collections.Counter(); 
for v in dots.values(): T.update(v['tree'].keys())
print('TREE', T.most_common())
# by star band
