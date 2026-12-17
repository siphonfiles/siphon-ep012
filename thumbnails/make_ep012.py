"""Thumbnail ep. 012 (un singur thumbnail): Ruth noaptea cu telefonul, fața lui „Daniel" se destramă în pixeli."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("SIPHON_SCALE", "1")
import cairo
import scenes_ep012 as S
from engine import W, H, rgba, text, rrect
from kit27 import hexc, TAU

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surf)
ctx.save()
ctx.translate(380, 40)
S.living(ctx, 2.0, 4.0, year=2022, mode="night", act="phone", mouth="smile", glow=True,
         cam=(930, 600, 2.25), second_chair=False)
ctx.restore()
# darken left for text
g = cairo.LinearGradient(0, 0, W * 0.62, 0)
g.add_color_stop_rgba(0, 0.03, 0.03, 0.06, 0.96)
g.add_color_stop_rgba(0.75, 0.03, 0.03, 0.06, 0.85)
g.add_color_stop_rgba(1, 0.03, 0.03, 0.06, 0.0)
ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
# "Daniel" face dissolving
rnd = random.Random(7)
cx, cy, R = 960, 330, 175
ctx.save(); ctx.rectangle(0, 0, cx + R * 0.25, H); ctx.clip(); ctx.translate(cx, cy)
S.face_icon(ctx, 0, 0, R, hexc("E0B48C"), hexc("3A2A20"), 1, seed=5)
ctx.restore()
for k in range(260):
    a = rnd.uniform(-1.4, 1.4)
    r = rnd.uniform(0.0, 1.0) ** 1.3
    x = cx + R * 0.25 + r * 420 * math.cos(a) * 0.8 + 10
    y = cy + (R * 0.9 if r < 0.08 else r * 360) * math.sin(a) * 0.8 - 40 * r
    s = 30 * (1.1 - r)
    rrect(ctx, x, y, s, s, 3)
    rgba(ctx, hexc("E0B48C") if rnd.random() < 0.6 else hexc("3A2A20"), 1 - r * 0.8)
    ctx.fill()
# cut-out: erase right part of face into black squares
text(ctx, "HE NEVER", 90, 640, hexc("FFFFFF"), face="Bebas Neue", size=230)
text(ctx, "EXISTED.", 90, 880, hexc("FF4A4A"), face="Bebas Neue", size=230)
surf.write_to_png(sys.argv[1] if len(sys.argv) > 1 else "thumb.png")
