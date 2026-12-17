"""Thumbnail ep. 012 (documentary version, Siphon Files): one thumbnail, no A/B.

Ruth from behind, the phone glowing with Daniel's chat; text "HE NEVER / EXISTED." on the dark wall.
Source: illustrations/ep012/img/c5_glow_on_hair.jpg (Z-Image, no faces, chat drawn on CPU).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = os.path.join(os.path.dirname(__file__), "..")
SRC = os.path.join(ROOT, "illustrations/ep012/img/c5_glow_on_hair.jpg")
FONT = os.path.join(ROOT, "fonts/BebasNeue-Regular.ttf")
OUT = os.path.join(ROOT, "thumbnails/ep012doc")
W, H = 1280, 720

img = Image.open(SRC).convert("RGB")
iw, ih = img.size
# zoom and push the subject (phone + head) to the left third
z = 1.18
cw, ch = iw / z, ih / z
x0 = iw - cw
y0 = 0.02 * ih
img = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.08)

# darken the right side for the text
grad = Image.new("L", (W, 1))
for x in range(W):
    t = max(0.0, min(1.0, (x - 560) / 260))
    grad.putpixel((x, 0), int(205 * t))
grad = grad.resize((W, H))
img = Image.composite(Image.new("RGB", (W, H), (8, 6, 14)), img, grad)

d = ImageDraw.Draw(img)
f = ImageFont.truetype(FONT, 172)


def shadow_text(xy, s, fill):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 6, xy[1] + 8), s, font=f, fill=(0, 0, 0, 220))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    img.paste(sh, (0, 0), sh)
    ImageDraw.Draw(img).text(xy, s, font=f, fill=fill)


def right_x(s):
    return W - 56 - d.textlength(s, font=f)


shadow_text((right_x("HE NEVER"), 170), "HE NEVER", (246, 242, 236))
shadow_text((right_x("EXISTED."), 345), "EXISTED.", (235, 52, 52))

os.makedirs(OUT, exist_ok=True)
img.save(os.path.join(OUT, "ep012doc_thumbnail_FINAL.jpg"), quality=92)
img.resize((320, 180), Image.LANCZOS).save(os.path.join(OUT, "ep012doc_thumbnail_phone_check.jpg"), quality=90)
print("ok")
