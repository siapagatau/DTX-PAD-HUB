#!/usr/bin/env python3
"""Membuat kit contoh (4 pad: PNG transparan + latar + suara sintetis).
Butuh: pip install pillow numpy"""
import json, os, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
from pack_kit import pack

NAME = "Contoh Kit 4 Pad"
ROOT = os.path.join("tools", "sumber-kit", NAME)
SR = 48000
rng = np.random.default_rng(7)

def write_wav(path, data):
    data = np.clip(data, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((data * 32767).astype("<i2").tobytes())

def env(n, decay):
    return np.exp(-np.arange(n) / (SR * decay))

def kick():
    n = int(SR * 0.5); t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.12) * 0.95

def snare():
    n = int(SR * 0.35); t = np.arange(n) / SR
    return (rng.uniform(-1, 1, n) * env(n, 0.07) * 0.7 + np.sin(2 * np.pi * 190 * t) * env(n, 0.05) * 0.5) * 0.9

def hat():
    n = int(SR * 0.12)
    x = rng.uniform(-1, 1, n)
    x = x - np.concatenate([[0], x[:-1]])
    return x * env(n, 0.02) * 0.6

def tom():
    n = int(SR * 0.45); t = np.arange(n) / SR
    f = 110 + 60 * np.exp(-t * 18)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.16) * 0.9

def pad_png(path, color, ring):
    s = 512
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((8, 8, s - 8, s - 8), fill=ring)
    d.ellipse((34, 34, s - 34, s - 34), fill=color)
    hl = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(hl).ellipse((90, 70, s - 150, s // 2 - 10), fill=(255, 255, 255, 55))
    img = Image.alpha_composite(img, hl.filter(ImageFilter.GaussianBlur(18)))
    img.save(path)

def background(path):
    w, h = 1600, 727
    y = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
    x = np.ones((h, 1)) * np.linspace(0, 1, w)[None, :]
    arr = np.stack([20 + 30 * x, 22 + 40 * (1 - y), 40 + 70 * y], axis=-1).astype("uint8")
    Image.fromarray(arr, "RGB").save(path, quality=88)

os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
os.makedirs(os.path.join(ROOT, "sounds"), exist_ok=True)
background(os.path.join(ROOT, "images", "bg.jpg"))
specs = [
    (1, "kick", kick, (200, 60, 60, 255), (90, 20, 20, 255), 0.30, 0.60, 0.46, True),
    (2, "snare", snare, (230, 230, 235, 255), (110, 110, 120, 255), 0.50, 0.48, 0.42, False),
    (3, "hihat", hat, (235, 190, 60, 255), (120, 90, 20, 255), 0.72, 0.30, 0.33, False),
    (4, "tom", tom, (70, 140, 210, 255), (25, 55, 100, 255), 0.78, 0.68, 0.30, False),
]
pads = []
for pid, nm, fn, col, ring, cx, cy, size, bass in specs:
    pad_png(os.path.join(ROOT, "images", f"{nm}.png"), col, ring)
    write_wav(os.path.join(ROOT, "sounds", f"pad{pid}.wav"), fn())
    pads.append({"id": pid, "cx": cx, "cy": cy, "size": size, "image": f"{nm}.png",
                 "sound": f"pad{pid}.wav", "volume": 1.0, "tune": 0.0, "loop": False,
                 "choke": True, "bass": bass})
kit = {"format": "dtx-kit", "version": 1, "id": "contoh", "name": NAME, "author": "DTX",
       "aspect": 2.2, "background": "bg.jpg", "bgOpacity": 1.0, "padOpacity": 1.0, "pads": pads}
with open(os.path.join(ROOT, "kit.json"), "w", encoding="utf-8") as f:
    json.dump(kit, f, indent=2, ensure_ascii=False)
pack(ROOT, os.path.join("kit", NAME + ".kitdtxkdg"))

prev = Image.open(os.path.join(ROOT, "images", "bg.jpg")).convert("RGBA").resize((660, 300))
for p in pads:
    im = Image.open(os.path.join(ROOT, "images", p["image"])).convert("RGBA")
    hh = int(p["size"] * 300)
    im = im.resize((hh, hh))
    prev.alpha_composite(im, (int(p["cx"] * 660 - hh / 2), int(p["cy"] * 300 - hh / 2)))
prev.convert("RGB").save(os.path.join("kit", NAME + ".png"))
