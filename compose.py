#!/usr/bin/env python3
"""Compose the final 1024x1024 news front page — v4.
Per user feedback: SIX main stories (not five), each with its OWN
small illustration on top, headline and short caption below, in a
3-col x 2-row grid — plus a full-width "ALSO TODAY" round-up strip
below the grid (like v3's bottom-right panel, now a strip).
The sixth story is the one serious / hard news item the user asked
for: the first U.S. military execution since 1961 (Fort Hood).
All text is PIL-typeset (no AI-rendered text), so every headline is
spelled correctly and legible. Deterministic output."""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = "/home/hatch/workspace/makefun/news-image-20261206"
OUT = os.path.join(BASE, "entry.png")

W = H = 1024
NAVY = (13, 30, 48)
GOLD = (212, 154, 44)
PAPER = (244, 241, 232)
INK = (18, 22, 32)
BODY = (52, 58, 72)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_headline(draw, text, max_w, max_size=23):
    """Largest bold size (<= max_size) that fits max_w, else max_size."""
    for size in range(max_size, 15, -1):
        fnt = font(SANS_B, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
    return font(SANS_B, 16)

def cover(src_path, w, h):
    """Centre-crop an image to exactly w x h (cover fit)."""
    src = Image.open(src_path).convert("RGB")
    sw, sh = src.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    return src.crop((left, top, left + w, top + h))

canvas = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(canvas)

# --- Masthead ---
d.text((W // 2, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 50),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 74), "SUNDAY  •  6  DECEMBER  2026", font=font(SANS_B, 26),
       fill=GOLD, anchor="ma")
d.line([(24, 112), (1000, 112)], fill=GOLD, width=4)

# --- Grid: 3 cols x 2 rows = 6 story panels ---
# Each panel: own small illustration (314x170) on top, tag chip,
# headline (auto-fit), caption up to 3 lines.
panels = [
    ("SPACE", (16, 96, 100), "EUROPA, HERE WE COME",
     "Clipper buzzes Earth on its way to Jupiter's icy moon",
     "media-generation-europa-clipper-earth-flyby-0-9cb9645c-7419-4920-9d35-f615daebb06c.webp"),
    ("SCIENCE", (30, 90, 110), "A LIVING COMPUTER",
     "Living neurons power a greener computer at Princeton",
     "media-generation-living-neurons-computer-0-cfe1da26-5071-4b1c-9acc-d9f4bcbff89c.webp"),
    ("HEALTH", (168, 60, 110), "AI TAKES ON CANCER",
     "DeepMind's CellGemma runs a million virtual drug tests",
     "media-generation-cellgemma-cancer-ai-0-4a87bd0a-95ea-4f26-8eb9-540b75aabf14.webp"),
    ("CLIMATE", (20, 110, 80), "WIND PASSES 51 GW",
     "China's offshore wind tops half the world's total",
     "media-generation-offshore-wind-sunrise-0-d495342d-6cd2-48a7-b2ba-5117e2f29c78.webp"),
    ("SPORT", (178, 88, 10), "A SUNDAY OF COMEBACKS",
     "Barca win 4-1; Italy take a 4th Davis Cup in a row",
     "media-generation-sport-comebacks-0-7ac3620e-040e-43c3-aad3-1fc7eb2e30d5.webp"),
    ("JUSTICE", (70, 70, 84), "FIRST EXECUTION SINCE 1961",
     "Fort Hood gunman executed by firing squad in Texas",
     "media-generation-fort-hood-sober-0-4c4a285c-ae6a-4173-a1da-f912f588b61b.webp"),
]

px, py = 24, 124
pw, ph, gap = 314, 320, 16
IMG_H = 170

for i, (tag, color, head, body, img_file) in enumerate(panels):
    x = px + (i % 3) * (pw + gap)
    y = py + (i // 3) * (ph + gap)
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=10, fill=PAPER)
    # own small illustration on top
    img = cover(os.path.join(BASE, img_file), pw, IMG_H)
    canvas.paste(img, (x, y))
    d.rectangle([x, y, x + pw, y + IMG_H], outline=(200, 200, 200), width=1)
    # tag chip
    ty = y + IMG_H + 10
    tw = d.textlength(tag, font=font(SANS_B, 18)) + 18
    d.rounded_rectangle([x + 14, ty, x + 14 + tw, ty + 26], radius=6, fill=color)
    d.text((x + 23, ty + 3), tag, font=font(SANS_B, 18), fill=(255, 255, 255))
    # headline, auto-fit to panel width
    hfnt = fit_headline(d, head, pw - 28)
    d.text((x + 14, ty + 32), head, font=hfnt, fill=INK)
    # caption, up to 3 lines
    lines = wrap(d, body, font(SANS, 18), pw - 28)
    ly = ty + 62
    for ln in lines[:3]:
        d.text((x + 14, ly), ln, font=font(SANS, 18), fill=BODY)
        ly += 23

# --- Full-width ALSO TODAY strip below the grid ---
sx, sy, sw, sh = 24, 796, 976, 204
d.rounded_rectangle([sx, sy, sx + sw, sy + sh], radius=10, fill=(30, 52, 74))
d.text((sx + 20, sy + 14), "ALSO TODAY", font=font(SANS_B, 24), fill=GOLD)
d.line([(sx + 20, sy + 52), (sx + sw - 20, sy + 52)], fill=(80, 100, 125), width=2)
left_items = [
    "Henna joins UNESCO heritage list",
    "Khmer wedding celebrated in Phnom Penh",
    "ISRO restores NavIC navigation",
]
right_items = [
    "Niemann wins the Australian Open",
    "Canada take the Concacaf W title",
]
by = sy + 66
for b in left_items:
    d.text((sx + 20, by), "•  " + b, font=font(SANS, 19), fill=(230, 235, 240))
    by += 36
by = sy + 66
for b in right_items:
    d.text((sx + 500, by), "•  " + b, font=font(SANS, 19), fill=(230, 235, 240))
    by += 36
d.text((sx + 20, sy + sh - 30), "Full stories + sources: see README",
       font=font(SANS, 15), fill=(150, 160, 175))

canvas.save(OUT, format="PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", canvas.size)
