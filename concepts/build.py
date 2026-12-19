#!/usr/bin/env python3
"""Build Ambxst presets + niri overrides for each concept.

Each concept is a delta over Ambxst's own defaults (dumped to defaults.json),
so every value used here is a real, supported config key.

Usage: build.py <defaults.json> <out_dir>
"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent


def deep_merge(base, delta):
    out = copy.deepcopy(base)
    for k, v in delta.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict) and not k.startswith("sr"):
            out[k] = deep_merge(out[k], v)
        elif isinstance(v, dict) and isinstance(out.get(k), dict):
            # style-rect entries: shallow merge so partial overrides keep the rest
            merged = copy.deepcopy(out[k])
            merged.update(v)
            out[k] = merged
        else:
            out[k] = copy.deepcopy(v)
    return out


def halftone(dot, bg, dmax=2.0, start=0.0, end=1.0):
    return {
        "gradientType": "halftone",
        "halftoneDotColor": dot,
        "halftoneBackgroundColor": bg,
        "halftoneDotMin": 0.0,
        "halftoneDotMax": dmax,
        "halftoneStart": start,
        "halftoneEnd": end,
    }


# Shared niri overrides for every concept (written below the Ambxst include).
NIRI_BASE = """
prefer-no-csd
hotkey-overlay { skip-at-startup; }
screenshot-path "~/Pictures/Screenshots/%Y-%m-%d_%H-%M-%S.png"
"""

CONCEPTS = {
    # A: dense, flat, opaque. Max content on a small screen.
    "monolith": {
        "title": "Монолит",
        "scheme": "scheme-neutral",
        "ambxst": {
            "theme": {
                "roundness": 4,
                "font": "Inter",
                "fontSize": 13,
                "monoFont": "JetBrains Mono",
                "monoFontSize": 13,
                "oledMode": True,
                "enableCorners": False,
                "animDuration": 180,
                "shadowOpacity": 0.0,
                "srBarBg": {"opacity": 1.0, "gradient": [["background", 0.0]]},
                "srPopup": {"border": ["outline", 1]},
                "srPane": {"border": ["surfaceBright", 1]},
            },
            "bar": {"position": "top", "containBar": True, "pillStyle": "squished",
                     "launcherIconSize": 18},
            "notch": {"noMediaDisplay": "custom", "customText": ""},
            "dock": {"enabled": False},
            "compositor": {"borderSize": 1, "rounding": 4, "gapsIn": 6,
                            "activeBorderColor": ["primary"], "inactiveBorderColor": ["surfaceBright"],
                            "shadowEnabled": False, "blurEnabled": False},
            "workspaces": {"showAppIcons": False, "showNumbers": True, "alwaysShowNumbers": True},
        },
        "niri": """
layout {
    struts { left 0; right 0; top 0; bottom 0; }
    default-column-width { proportion 0.5; }
}
animations { slowdown 0.7; }
""",
        "terminal_opacity": 1.0,
    },
    # B: Ambxst-native soft islands; glass only where niri can blur (app windows).
    "island": {
        "title": "Остров",
        "scheme": "scheme-tonal-spot",
        "ambxst": {
            "theme": {
                "roundness": 18,
                "font": "Inter",
                "fontSize": 14,
                "monoFont": "JetBrains Mono",
                "monoFontSize": 13,
                "enableCorners": True,
                "animDuration": 320,
                "shadowOpacity": 0.45,
                "shadowBlur": 1,
                "srBarBg": {"opacity": 0.0},
            },
            "bar": {"position": "top", "containBar": False, "pillStyle": "default"},
            "notch": {"noMediaDisplay": "userHost"},
            "dock": {"enabled": True, "position": "bottom", "pinnedOnStartup": False,
                     "hoverToReveal": True, "iconSize": 26, "height": 52},
            "compositor": {"borderSize": 2, "rounding": 16, "gapsIn": 10,
                            "activeBorderColor": ["primary"], "inactiveBorderColor": ["surface"],
                            "shadowEnabled": True},
            "workspaces": {"showAppIcons": True},
        },
        "niri": """
layout {
    struts { left 6; right 6; top 0; bottom 6; }
    shadow { on; softness 24; spread 2; offset x=0 y=6; color "#00000066"; }
    default-column-width { proportion 0.5; }
}
blur { passes 3; offset 3.0; noise 0.03; saturation 1.4; }
window-rule {
    match app-id="^(kitty|foot)$"
    background-effect { blur true; }
}
""",
        "terminal_opacity": 0.82,
    },
    # C: print/halftone, vertical bar to save the 768px height, framed screen.
    "print": {
        "title": "Печать",
        "scheme": "scheme-fidelity",
        "ambxst": {
            "theme": {
                "roundness": 10,
                "font": "IBM Plex Sans",
                "fontSize": 14,
                "monoFont": "IBM Plex Mono",
                "monoFontSize": 14,
                "enableCorners": True,
                "animDuration": 260,
                "shadowOpacity": 0.0,
                "srBg": halftone("surface", "background", 1.6),
                "srPane": halftone("surfaceBright", "surface", 1.4),
                "srBarBg": dict(halftone("surface", "background", 1.2), opacity=1.0),
                "srPopup": {"border": ["primary", 2]},
            },
            "bar": {"position": "left", "containBar": True, "pillStyle": "squished",
                     "frameEnabled": True, "frameThickness": 6},
            "notch": {"position": "top", "noMediaDisplay": "userHost"},
            "dock": {"enabled": False},
            "compositor": {"borderSize": 3, "rounding": 10, "gapsIn": 8,
                            "activeBorderColor": ["primary"], "inactiveBorderColor": ["surfaceVariant"],
                            "shadowEnabled": False},
            "workspaces": {"showAppIcons": True},
        },
        "niri": """
layout {
    struts { left 0; right 4; top 4; bottom 4; }
    default-column-width { proportion 0.5; }
}
""",
        "terminal_opacity": 1.0,
    },
}


def build(defaults_path, out):
    defaults = json.loads(Path(defaults_path).read_text())
    out = Path(out)
    for cid, c in CONCEPTS.items():
        preset_dir = out / cid / "preset"
        preset_dir.mkdir(parents=True, exist_ok=True)
        for domain in ["bar", "compositor", "desktop", "dock", "lockscreen", "notch",
                       "overview", "performance", "theme", "workspaces"]:
            data = deep_merge(defaults[domain], c["ambxst"].get(domain, {}))
            (preset_dir / f"{domain}.json").write_text(json.dumps(data, indent=4))
        (preset_dir / "info.json").write_text(json.dumps({"author": "ambxst-arch-dots"}, indent=2))
        (out / cid / "niri-overrides.kdl").write_text(NIRI_BASE.strip() + "\n\n" + c["niri"].strip() + "\n")
        (out / cid / "meta.json").write_text(json.dumps(
            {"title": c["title"], "scheme": c["scheme"], "terminal_opacity": c["terminal_opacity"]},
            ensure_ascii=False, indent=2))
    print("built", ", ".join(CONCEPTS))


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
