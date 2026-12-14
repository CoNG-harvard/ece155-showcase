#!/usr/bin/env python3
"""Social preview image (1200x630) for the showcase: title band over a mosaic of all project screenshots."""
import glob, pathlib
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path(__file__).resolve().parent / "shots"
out = pathlib.Path(__file__).resolve().parent.parent / "img" / "og.jpg"
W, H = 1200, 630
CRIMSON = (164, 16, 52)
img = Image.new("RGB", (W, H), CRIMSON)
d = ImageDraw.Draw(img)

thumbs = sorted(p for p in glob.glob(str(root / "team*.jpg")))
cols, rows = 5, 2
tw, th = W // cols, 150
top = H - rows * th
for i, p in enumerate(thumbs[: cols * rows]):
    t = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
    img.paste(t, ((i % cols) * tw, top + (i // cols) * th))
# thin separators
for c in range(1, cols):
    d.line([(c * tw, top), (c * tw, H)], fill=(255, 255, 255), width=2)
d.line([(0, top + th), (W, top + th)], fill=(255, 255, 255), width=2)
d.rectangle([0, top - 6, W, top], fill=(110, 8, 33))

serif = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf", 70)
try:
    serif.set_variation_by_name("SemiBold")
except Exception:
    pass
eyebrow = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 21)
body = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 26)

x = 56
d.text((x, 50), "HARVARD SEAS  ·  STUDENT PROJECT SHOWCASE  ·  FALL 2026", font=eyebrow, fill=(255, 225, 228))
d.text((x, 92), "ECE 155 Systems and Control", font=serif, fill="white")
d.text((x, 196), "Feedback-control systems built from scratch, on real hardware, under $120", font=body, fill=(255, 240, 242))

img.save(out, quality=88)
print("saved", out, len(thumbs), "thumbs")
