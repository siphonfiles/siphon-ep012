"""Posture + readable-text helpers (from Whyforia, 13 Dec 2026): people sit ON furniture, typists on the keys.

Use these in every new episode instead of placing seated figures by hand:
  sit_on_bed / lie_in_bed / seat_chair / at_laptop / sofa_for / stool  -> people sit ON furniture,
  lie in bed with head on the pillow, type with hands on the keys.
  big() -> numbers and big words in a light fill with a thick dark contour (readable on any background).
  register_seat() + SEATS -> scripts/audit_frames.py checks "FLOAT" (seated with nothing under the hip)
  and "HANDS" (person at a laptop not typing).
Import after kit02:  from posture import *   (then also: import kit02; kit02.big = big)
"""
import math
import cairo
from engine import W, H, rgba, text, rrect, clamp
from kit02 import (INK, CREAM, WHITE, GREY, GOLD, CORAL, SKYB, WOOD, WOOD2, Char, laptop, chair)
from kit27 import hexc, mix, line, circle, ellipse, fillstroke, outline, pop, TAU


def fig(ch, ctx, t, x, y, sc=1.0, facing=1, action="idle", **kw):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    ch.draw(ctx, t, 0, 0, facing, action, **kw)
    ctx.restore()


# ------------------------------------------------------------------ readable big text (owner, 13 Dec 2026)
# Big numbers and words: a light (or saturated) fill with a thick dark contour and a soft shadow, so they read
# on any background. Dark fills are swapped for cream automatically.
from engine import font as _font


def _lum(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def big(ctx, t, s, x, y, size=220, col=WHITE, at=0.0, align="center", a=1.0, ink=None):
    if t < at:
        return
    if _lum(col) < 0.42:
        col = CREAM
    k = pop(t, at, 0.4)
    lw = max(9.0, size * 0.085)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    _font(ctx, "Bebas Neue", size, False, False)
    w = ctx.text_extents(s).x_advance
    x0 = -w / 2 if align == "center" else -w if align == "right" else 0
    for dx, dy, c, al, extra in ((lw * 0.35, lw * 0.55, INK, 0.35 * a, lw), (0, 0, INK, a, lw), (0, 0, col, a, 0)):
        ctx.new_path()
        ctx.move_to(x0 + dx, dy)
        ctx.text_path(s)
        rgba(ctx, c, al)
        if extra:
            ctx.set_line_width(extra * 2)
            ctx.set_line_join(1)
            ctx.stroke_preserve()
        ctx.fill()
    ctx.restore()


import kit02 as _kit02
_kit02.big = big


def outlined(ctx, s, x, y, size=90, col=WHITE, a=1.0, face="Bebas Neue"):
    """A title in a light colour with a dark contour (for light text on light or busy backgrounds)."""
    big(ctx, 1.0, s, x, y, size, col, 0.0, "center", a)


# ------------------------------------------------------------------ posture helpers (owner, 13 Dec 2026)
SEATS = []      # seat surfaces drawn this frame (device coords), checked by scripts/audit_frames.py ("FLOAT")


def register_seat(ctx, x0, x1, y):
    a = ctx.user_to_device(x0, y)
    b = ctx.user_to_device(x1, y)
    SEATS.append((min(a[0], b[0]), max(a[0], b[0]), (a[1] + b[1]) / 2))

# Seated people sit ON something drawn in the frame; people in bed lie down; typists have hands on the keys.
def _s(ch, sc=1.0):
    return ch.scale * ch.L["h"] * 1.45 * sc


def seat_h(ch, sc=1.0):
    """Height of a seated figure's hip above the floor its feet stand on (kit02 seated geometry)."""
    return 84 * _s(ch, sc)


def hands_at(ch, x, y, sc=1.0, facing=1, seated=True):
    """World position of the 'type' hands (front hand) for a figure drawn with fig(ch, ctx, t, x, y, sc, facing)."""
    s = _s(ch, sc)
    top = -150 - 210
    sh = (8, top + 30)
    e = (sh[0] + math.sin(1.0) * 68, sh[1] + math.cos(1.0) * 68)
    h = (e[0] + math.sin(1.8) * 68 * 0.95, e[1] + math.cos(1.8) * 68 * 0.95)
    return x + facing * s * h[0], y + s * (h[1] + (66 if seated else 0))


def tall_bed(ctx, x, floor_y, w, col, seat, foot=True):
    """A bed whose mattress top is `seat` px above the floor, headboard on the left at x."""
    top = floor_y - seat
    for lx in (x + 12, x + w - 34):
        rrect(ctx, lx, top + 30, 22, floor_y - top - 26, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, x, top + 24, w, 34, 8)
    fillstroke(ctx, WOOD, 6)
    rrect(ctx, x, top, w, 46, 16)
    fillstroke(ctx, col, 7)
    register_seat(ctx, x, x + w, top)
    rrect(ctx, x - 22, top - 160, 42, floor_y - top + 160, 12)
    fillstroke(ctx, WOOD, 7)
    if foot:
        rrect(ctx, x + w - 18, top - 40, 34, floor_y - top + 40, 10)
        fillstroke(ctx, WOOD, 7)
    return top


def sit_on_bed(ctx, t, ch, x, floor_y, w, col, sc=1.0, at=0.78, **kw):
    """Bed (headboard left) with `ch` sitting on the foot end, thighs on the mattress, feet on the floor."""
    seat = seat_h(ch, sc) - 6
    tall_bed(ctx, x, floor_y, w, col, seat, foot=False)
    rrect(ctx, x + 14, floor_y - seat - 48, 140, 52, 20)
    fillstroke(ctx, WHITE, 6)
    hx = x + w * at
    fig(ch, ctx, t, hx, floor_y, sc, 1, kw.pop("action", "idle"), seat=True, **kw)
    return hx


def lie_in_bed(ctx, t, ch, x, floor_y, w, col, sc=1.0, blanket=None, action="phone", tilt=0.10, **kw):
    """Bed seen from the side (headboard left). `ch` lies on his back on the mattress, head and shoulders
    propped on pillows, blanket over the legs and feet, phone held up over the face: how a real person
    lies in bed on the phone (owner, 13 Dec 2026)."""
    s = _s(ch, sc)
    seat = 110 * sc
    top = tall_bed(ctx, x, floor_y, w, col, seat)
    fx = x + w - 70                   # feet near the foot end
    L = 412 * s                       # feet to head centre along the body
    hx = fx - L * math.cos(tilt)      # head centre
    hy = top - 42 * s + 28 - L * math.sin(tilt)
    # pillows: a wedge from the mattress up under the shoulders and head
    rrect(ctx, x + 6, top - 70, hx - x + 150, 74, 30)
    fillstroke(ctx, hexc("E3E9F4"), 6)
    rrect(ctx, x + 14, hy + 30, hx - x + 70, top - hy - 60, 28)
    fillstroke(ctx, WHITE, 6)
    ctx.save()
    ctx.translate(fx, top - 42 * s + 30)
    ctx.rotate(-math.pi / 2 + tilt)
    ctx.scale(sc, sc)
    ch.draw(ctx, t, 0, 0, 1, action, **kw)
    ctx.restore()
    # blanket from the hips to past the feet, covering the toes
    bcol = blanket or mix(col, WHITE, 0.25)
    hip = 150 * s
    ctx.new_path()
    ctx.move_to(fx - hip - 40, top + 8)
    ctx.curve_to(fx - hip - 50, top - 80 * s, fx - 60, top - 100 * s, fx + 30, top - 96 * s)
    ctx.curve_to(fx + 60, top - 90 * s, fx + 60, top - 20, fx + 56, top + 44)
    ctx.line_to(fx - hip - 40, top + 44)
    ctx.close_path()
    fillstroke(ctx, bcol, 7)
    for k in range(3):
        xx = fx - hip + 30 + k * hip * 0.4
        line(ctx, [(xx, top - 50 * s), (xx + 24, top + 20)], 4, INK, 0.25)
    return top


def seat_chair(ctx, ch, x, floor_y, sc=1.0, facing=1, col=WOOD2):
    """A chair scaled so its seat is exactly under the hip of `ch` seated at (x, floor_y)."""
    k = (seat_h(ch, sc) - 4) / 96.0
    ctx.save()
    ctx.translate(x - facing * 6 * k, floor_y)
    ctx.scale(k, k)
    chair(ctx, 0, 0, facing, col)
    register_seat(ctx, -60, 60, -96)
    ctx.restore()


def at_laptop(ctx, t, ch, x, floor_y, sc=1.0, facing=1, screen=hexc("DDE8FF"), mouth="flat", look=None,
              desk=hexc("EAD7B5"), **kw):
    """`ch` on a chair at a desk, both hands on the laptop keyboard, typing (owner, 13 Dec 2026)."""
    seat_chair(ctx, ch, x, floor_y, sc, facing)
    hx, hy = hands_at(ch, x, floor_y, sc, facing, True)
    ls = 1.15 * sc
    top = hy + 10 * ls                       # keyboard under the fingers
    tx = hx + facing * 70 * ls               # laptop centre: hands on the near half of the keys
    # desk: top surface at the laptop base, legs to the floor
    w = 520 * sc
    dx = tx + facing * 60 * sc
    for lx in (dx - w / 2 + 30, dx + w / 2 - 50):
        rrect(ctx, lx, top, 20, floor_y - top, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, dx - w / 2, top, w, 26, 10)
    fillstroke(ctx, desk, 7)
    laptop(ctx, t, tx, top, ls, -facing, screen=screen)
    fig(ch, ctx, t, x, floor_y, sc, facing, "type", seat=True, mouth=mouth, look=look or (facing * 0.6, 0.4), **kw)
    # keys light up under the fingers
    for k in range(4):
        on = (int(t * 9) + k) % 4 == 0
        rrect(ctx, tx - facing * (50 - 26 * k) * ls - 8, top - 10 * ls, 16, 6, 2)
        rgba(ctx, SKYB if on else GREY, 0.9)
        ctx.fill()
    return tx, top


def sofa_for(ctx, ch, x, floor_y, w, col, sc=1.0):
    """A sofa whose seat cushion top is exactly at the seated hip height of `ch` (scale sc)."""
    sh = seat_h(ch, sc) - 6
    back = sh + 110
    rrect(ctx, x, floor_y - back, w, back - 40, 30)
    fillstroke(ctx, mix(col, INK, 0.15), 7)
    for lx in (x + 30, x + w - 52):
        rrect(ctx, lx, floor_y - 30, 22, 30, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, x + 14, floor_y - sh, w - 28, sh - 24, 20)
    fillstroke(ctx, col, 7)
    register_seat(ctx, x, x + w, floor_y - sh)
    rrect(ctx, x - 26, floor_y - sh - 36, 60, sh + 6, 22)
    fillstroke(ctx, col, 7)
    rrect(ctx, x + w - 34, floor_y - sh - 36, 60, sh + 6, 22)
    fillstroke(ctx, col, 7)


def name_tag(ctx, s, x, y, col=WHITE, size=40):
    w = 30 + size * 0.62 * len(s)
    rrect(ctx, x - w / 2, y - size * 0.9, w, size * 1.25, 12)
    fillstroke(ctx, col, 5)
    text(ctx, s, x, y, INK, align="center", face="Bebas Neue", size=size, bold=False)


def stool(ctx, ch, x, floor_y, sc=1.0):
    """A bar stool whose seat is right under the hip of `ch` seated at (x, floor_y); drawn before the figure."""
    top = floor_y - seat_h(ch, sc) + 10
    line(ctx, [(x, top + 10), (x, floor_y - 6)], 12, INK)
    line(ctx, [(x - 40, top + (floor_y - top) * 0.6), (x + 40, top + (floor_y - top) * 0.6)], 8, INK)
    ellipse(ctx, x, floor_y - 4, 52, 10)
    fillstroke(ctx, GREY, 5)
    ellipse(ctx, x, top, 62, 16)
    fillstroke(ctx, CORAL, 6)
    register_seat(ctx, x - 62, x + 62, top)


