#!/usr/bin/env python3
"""Скачивает обои стилей Bioma из исходных репозиториев и режет их в 1920×1080.

    python3 fetch-walls.py [папка]     по умолчанию ~/Pictures/Wallpapers/bioma-styles

Источники и коммиты закреплены в sources.json рядом со скриптом; у каждого файла
проверяется sha256, так что получаются ровно те картинки, что на скриншотах.
Нужен Pillow (pacman -S python-pillow). Уже скачанные обои пропускаются.
"""
import hashlib, io, json, os, sys, urllib.request
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/Pictures/Wallpapers/bioma-styles")
os.makedirs(out, exist_ok=True)
bad = 0
for e in json.load(open(os.path.join(here, "sources.json"))):
    dst = os.path.join(out, e["name"] + ".jpg")
    if os.path.exists(dst):
        print("есть   ", e["name"]); continue
    url = f"https://raw.githubusercontent.com/{e['repo']}/{e['commit']}/{urllib.request.quote(e['path'])}"
    try:
        data = urllib.request.urlopen(url, timeout=120).read()
    except Exception as err:
        print("ОШИБКА ", e["name"], url, err); bad += 1; continue
    if hashlib.sha256(data).hexdigest() != e["sha256"]:
        print("ОШИБКА ", e["name"], "sha256 не совпал"); bad += 1; continue
    im = Image.open(io.BytesIO(data)).convert("RGB")
    r = max(1920 / im.width, 1080 / im.height)  # заполнить кадр, лишнее обрезать по центру
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - 1920) // 2, (im.height - 1080) // 2
    im.crop((x, y, x + 1920, y + 1080)).save(dst, quality=90)
    print("готово ", e["name"])
sys.exit(1 if bad else 0)
