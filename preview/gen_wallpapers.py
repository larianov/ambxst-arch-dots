#!/usr/bin/env python3
"""Generate license-free procedural test wallpapers (1920x1080).

They cover the cases matugen must survive: dark warm, dark cool, light,
monochrome and oversaturated images.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

W, H = 1920, 1080
rng = np.random.default_rng(7)


def lerp(a, b, t):
    return a + (b - a) * t


def vertical_gradient(stops):
    """stops: list of (pos, (r, g, b))."""
    y = np.linspace(0, 1, H)[:, None]
    out = np.zeros((H, 1, 3))
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        mask = (y >= p0) & (y <= p1)
        t = np.clip((y - p0) / max(p1 - p0, 1e-6), 0, 1)
        col = lerp(np.array(c0, float), np.array(c1, float), t[..., None])
        out = np.where(mask[..., None], col, out)
    return np.repeat(out, W, axis=1)


def hills(img, base_y, amp, freq, color, phase):
    x = np.arange(W)
    ridge = base_y + amp * np.sin(x / W * freq * 2 * np.pi + phase) \
        + amp * 0.35 * np.sin(x / W * freq * 5.3 * np.pi + phase * 2)
    yy = np.arange(H)[:, None]
    mask = yy > ridge[None, :]
    img[mask] = color
    return img


def grain(img, strength=6):
    noise = rng.normal(0, strength, img.shape)
    return np.clip(img + noise, 0, 255)


def save(arr, path, blur=0):
    im = Image.fromarray(arr.astype(np.uint8))
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    im.save(path)


def dusk():
    img = vertical_gradient([(0, (40, 26, 58)), (0.55, (196, 98, 82)), (1, (250, 186, 120))])
    for i, (y, a, c) in enumerate([(640, 40, (92, 44, 70)), (760, 55, (58, 28, 52)), (900, 35, (30, 16, 34))]):
        img = hills(img, y, a, 1.3 + i * 0.4, c, i * 1.7)
    return grain(img)


def forest():
    img = vertical_gradient([(0, (14, 28, 30)), (1, (36, 70, 62))])
    for i in range(6):
        img = hills(img, 420 + i * 110, 60 - i * 6, 2 + i, (20 + i * 4, 52 + i * 9, 46 + i * 6), i * 0.9)
    return grain(img, 5)


def paper():
    img = vertical_gradient([(0, (238, 232, 220)), (1, (226, 216, 198))])
    img = hills(img, 760, 30, 1.1, (196, 176, 150), 0.4)
    img = hills(img, 860, 24, 1.7, (170, 146, 120), 2.1)
    return grain(img, 4)


def mono():
    img = vertical_gradient([(0, (30, 30, 30)), (1, (92, 92, 92))])
    for i in range(4):
        g = 50 + i * 14
        img = hills(img, 500 + i * 140, 70, 1.5 + i * 0.5, (g, g, g), i * 2.2)
    return grain(img, 5)


def neon():
    y, x = np.mgrid[0:H, 0:W] / np.array([H, W])[:, None, None]
    r = 255 * (0.5 + 0.5 * np.sin(6 * x + 1))
    g = 255 * (0.5 + 0.5 * np.sin(5 * y + 3))
    b = 255 * (0.5 + 0.5 * np.sin(4 * (x + y)))
    return np.stack([r, g, b], -1)


def ocean():
    img = vertical_gradient([(0, (8, 20, 48)), (0.6, (22, 66, 120)), (1, (70, 150, 190))])
    for i in range(5):
        img = hills(img, 560 + i * 100, 25, 3 + i, (10 + i * 6, 40 + i * 14, 80 + i * 18), i * 1.3)
    return grain(img, 4)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "wallpapers")
    out.mkdir(parents=True, exist_ok=True)
    save(dusk(), out / "dusk.png", blur=1)
    save(forest(), out / "forest.png", blur=1)
    save(paper(), out / "paper.png", blur=1)
    save(mono(), out / "mono.png", blur=1)
    save(neon(), out / "neon.png", blur=2)
    save(ocean(), out / "ocean.png", blur=1)
    print("written to", out)
