import os, re, json, sys, glob, collections
base = sys.argv[1]; out = sys.argv[2]
def num(s):
    if s is None: return None
    m = re.match(r'\s*(-?\d+(?:\.\d+)?)', s); return float(m.group(1)) if m else None
def first(p, t, f=re.M):
    m = re.search(p, t, f); return m.group(1).strip() if m else None
def block(name, t):
    m = re.search(r'(?m)^\s*' + name + r'\s*\{', t)
    if not m: return None
    i = m.end(); depth = 1; j = i
    while j < len(t) and depth:
        depth += {'{': 1, '}': -1}.get(t[j], 0); j += 1
    return t[i:j-1]
res = {}
for tree in sorted(glob.glob(base + '/*.tree')):
    key = os.path.basename(tree)[:-5]; d = os.path.join(base, key)
    names = open(tree, errors='ignore').read().lower()
    r = {'tree': {}}
    T = r['tree']
    for k, p in {
        'waybar': r'(^|/)waybar/', 'ags': r'(^|/)ags/', 'eww': r'(^|/)eww/', 'quickshell': r'(^|/)quickshell/|shell\.qml', 'ironbar': r'(^|/)ironbar/',
        'hyprpanel': r'hyprpanel', 'noctalia': r'noctalia', 'caelestia': r'caelestia', 'dms': r'dankmaterialshell|/dms/', 'ambxst': r'ambxst', 'end4': r'illogical-impulse',
        'rofi': r'(^|/)rofi/', 'wofi': r'(^|/)wofi/', 'fuzzel': r'(^|/)fuzzel/', 'walker': r'(^|/)walker/', 'anyrun': r'(^|/)anyrun/', 'tofi': r'(^|/)tofi/', 'vicinae': r'vicinae',
        'mako': r'(^|/)mako/', 'dunst': r'(^|/)dunst/', 'swaync': r'(^|/)swaync/', 'fnott': r'fnott',
        'kitty': r'(^|/)kitty/', 'alacritty': r'(^|/)alacritty/', 'foot': r'(^|/)foot/', 'wezterm': r'wezterm', 'ghostty': r'(^|/)ghostty/',
        'hyprlock': r'hyprlock', 'swaylock': r'swaylock', 'gtklock': r'gtklock',
        'matugen': r'matugen', 'pywal': r'(^|/)wal/|pywal', 'wallust': r'wallust',
        'catppuccin': r'catppuccin|mocha|macchiato', 'gruvbox': r'gruvbox', 'nord': r'(^|[/_-])nord', 'rosepine': r'rose-?pine', 'tokyonight': r'tokyo-?night', 'everforest': r'everforest', 'kanagawa': r'kanagawa', 'dracula': r'dracula',
        'fastfetch': r'fastfetch', 'neofetch': r'neofetch', 'yazi': r'(^|/)yazi/', 'thunar': r'thunar', 'nautilus': r'nautilus', 'btop': r'(^|/)btop/', 'cava': r'(^|/)cava/', 'spicetify': r'spicetify', 'starship': r'starship', 'swww': r'swww', 'hyprpaper': r'hyprpaper', 'swaybg': r'swaybg', 'wlogout': r'wlogout', 'nix': r'flake\.nix', 'qt5ct': r'qt[56]ct|kvantum', 'nwg-look': r'nwg-look|gtk-3\.0/settings',
    }.items():
        if re.search(p, names, re.M): T[k] = 1
    files = [f for f in glob.glob(d + '/**/*', recursive=True) if os.path.isfile(f)]
    rd = lambda f: open(f, errors='ignore').read()
    hyp = '\n'.join(rd(f) for f in files if f.endswith('.conf') and ('/hypr' in f.lower()))
    nir = '\n'.join(rd(f) for f in files if f.endswith('.kdl') and 'zellij' not in f.lower())
    wbc = '\n'.join(rd(f) for f in files if '/waybar/' in f.lower() and not f.endswith('.css'))
    wbs = '\n'.join(rd(f) for f in files if '/waybar/' in f.lower() and f.endswith('.css'))
    hyp = re.sub(r'#.*', '', hyp); nir = re.sub(r'//.*', '', nir); nir = re.sub(r'/-[a-z-]+\s*\{[^{}]*\}', '', nir)
    if re.search(r'gaps_in|rounding|border_size', hyp):
        h = {}
        for k in ['gaps_in', 'gaps_out', 'border_size', 'rounding', 'layout', 'active_opacity', 'inactive_opacity', 'rounding_power']:
            v = first(rf'^\s*{k}\s*=\s*([^\n]+)', hyp); h[k] = v
        bl = block('blur', hyp); h['blur'] = first(r'enabled\s*=\s*(\w+)', bl) if bl else None
        sh = block('shadow', hyp); h['shadow'] = first(r'enabled\s*=\s*(\w+)', sh) if sh else first(r'drop_shadow\s*=\s*(\w+)', hyp)
        h['anim_disabled'] = bool(re.search(r'animations\s*\{[^}]*enabled\s*=\s*(no|false|0)', hyp, re.S))
        h['grad_border'] = bool(re.search(r'col\.active_border\s*=\s*[^\n]*rgba?\([^\n]*rgba?\(|col\.active_border\s*=\s*\S+\s+\S+\s+\d+deg', hyp))
        r['hypr'] = h
    if re.search(r'layout\s*\{|focus-ring|spawn-at-startup', nir):
        lay = block('layout', nir) or ''
        fr = block('focus-ring', lay) or ''; bo = block('border', lay) or ''; sh = block('shadow', lay) or ''
        n = {'gaps': first(r'^\s*gaps\s+([\d.]+)', lay),
             'focus_ring': 'off' if re.search(r'^\s*off\b', fr, re.M) or not fr else (first(r'width\s+([\d.]+)', fr) or 'on'),
             'border': 'on' if bo and re.search(r'^\s*on\b', bo, re.M) else ('off' if not bo or re.search(r'^\s*off\b', bo, re.M) else (first(r'width\s+([\d.]+)', bo) and 'on')),
             'border_w': first(r'width\s+([\d.]+)', bo) if bo else None,
             'ring_w': first(r'width\s+([\d.]+)', fr) if fr else None,
             'radius': first(r'geometry-corner-radius\s+([\d.]+)', nir),
             'shadow': bool(sh and re.search(r'^\s*on\b', sh, re.M)),
             'blur': bool(re.search(r'background-effect|blur\s+true|xray', nir)),
             'struts': bool(block('struts', lay)), 'center': first(r'center-focused-column\s+"(\w+)"', lay),
             'prefer_no_csd': bool(re.search(r'^\s*prefer-no-csd', nir, re.M)), 'grad': bool(re.search(r'active-gradient', nir)),
             'tab_ind': bool(block('tab-indicator', lay)), 'col_width': first(r'default-column-width\s*\{\s*proportion\s+([\d.]+)', lay),
             'opacity': bool(re.search(r'^\s*opacity\s+0\.\d', nir, re.M)), 'anim_off': bool(re.search(r'animations\s*\{\s*off', nir))}
        r['niri'] = n
    if wbc.strip():
        w = {'position': first(r'"position"\s*:\s*"(\w+)"', wbc) or 'top', 'height': num(first(r'"height"\s*:\s*(\d+)', wbc)),
             'margin': first(r'"margin(?:-top|-left)?"\s*:\s*"?([\d ]+)', wbc)}
        w['radius'] = [num(x) for x in re.findall(r'border-radius\s*:\s*([\d.]+)px', wbs)][:40]
        w['window_radius'] = num(first(r'window#waybar\s*\{[^}]*border-radius\s*:\s*([\d.]+)', wbs, re.S))
        w['transparent_bg'] = bool(re.search(r'window#waybar\s*\{[^}]*background(?:-color)?\s*:\s*(transparent|rgba\([^)]*,\s*0(\.0)?\))', wbs, re.S))
        r['waybar'] = w
    res[key] = r
json.dump(res, open(out, 'w'))
print(len(res), sum('hypr' in v for v in res.values()), sum('niri' in v for v in res.values()), sum('waybar' in v for v in res.values()))
