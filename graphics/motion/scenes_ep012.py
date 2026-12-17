"""Siphon Files ep. 012 — "The Man Who Never Existed". Scenes.

Format (owner, 17 Dec 2026): life passes her by. Same woman, same armchair, fixed camera, the year in the
top-left corner, one short family line per shot, piano that gets sadder, a whoosh on every year jump.
Composite story; every step follows scams reported to the FBI (IC3) and the FTC.
Thomas narrates off-screen between the years; the cutaways for his lines are explainers, never his face.

Drawing kit: kit02 (full faces with mouths, ground-locked walks), posture (people sit ON furniture,
big readable numbers). No real brands: the chat app is "Chatly", the trading app "VaultEdge" (invented).
"""
import math
import random

import cairo
from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out, wrap, text_width
from kit27 import hexc, mix, line, circle, ellipse, fillstroke, outline, noise1, pop, TAU
import kit02
from kit02 import (INK, CREAM, WHITE, NIGHT, NIGHT2, DUSK, PLUM, AMBER, GOLD, CORAL, ROSE, MINT, TEAL, SKYB,
                   BLUE, GREY, PAPER, WOOD, WOOD2, BRICK, Char, walk, glowc, grad, stars, moon, bubble, coin,
                   bill_note, card, heart, face_icon, phone, screen_clip, stamp, bokeh, vignette)
from posture import fig, big, seat_h, register_seat

FLOOR = 880
CAMS = {"wide": (960, 560, 1.08), "room": (1010, 620, 1.32), "chair": (930, 650, 1.85),
        "face": (905, 575, 3.0), "window": (1300, 560, 1.6), "door": (520, 600, 1.45)}
RX = 880            # Ruth's armchair (seat centre)
SC = 0.62           # adult scale in the wide shot

# ------------------------------------------------------------------ people
def ruth_char(year):
    body = {2019: hexc("34303F"), 2020: hexc("9C8AC4"), 2021: hexc("9C8AC4"), 2022: hexc("C97B8E"),
            2023: hexc("7D7A8E"), 2024: hexc("8A6E5A"), 2025: hexc("6B7280"), 2026: hexc("9C8AC4")}[year]
    hair = mix(hexc("A8A09A"), hexc("F1EFEA"), clamp((year - 2019) / 6))
    return Char("woman", seed=6, skin=hexc("EAC6A0"), hair_style="granny", hair=hair, wrinkles=True,
                glasses=year >= 2021, body=body, pants=mix(body, INK, 0.45), h=0.92)


CLAIRE = Char("woman", seed=1, skin=hexc("F1C9A5"), hair_style="bob", hair=hexc("6B3E26"),
              body=hexc("E76F6F"), pants=hexc("3A3560"))
JOAN = Char("woman", seed=3, skin=hexc("D9A77F"), hair_style="granny", hair=hexc("EDEBE6"), wrinkles=True,
            body=hexc("4FAF8A"), pants=hexc("2E4A3F"), h=0.9)
BANKER = Char("banker", seed=2, skin=hexc("B07A55"))
MOVER1 = Char("man", seed=4, skin=hexc("8A5A3C"), body=hexc("4D7CFE"), hair_style="short")
MOVER2 = Char("man", seed=7, skin=hexc("F1C9A5"), body=hexc("4D7CFE"), hair_style="side", hair=hexc("C0392B"))
LEO3 = Char("man", seed=8, skin=hexc("F1C9A5"), body=hexc("FFD166"), hair_style="short", hair=hexc("8A5A3C"),
            pants=hexc("4D7CFE"), h=0.62)
LEO5 = Char("man", seed=8, skin=hexc("F1C9A5"), body=hexc("6EC1FF"), hair_style="short", hair=hexc("8A5A3C"),
            pants=hexc("33415C"), h=0.70)

SPEAKER_COL = {"thomas": WHITE, "claire": hexc("FFB3A7"), "joan": hexc("9DF0C8"), "ruth": hexc("FFD98A"),
               "banker": hexc("A9D8FF")}

WALL = {2019: hexc("5E6B8C"), 2020: hexc("6C6A9A"), 2021: hexc("6A7D9A"), 2022: hexc("74618F"),
        2023: hexc("4E5672"), 2024: hexc("5C5568"), 2025: hexc("7A7468"), 2026: hexc("8C8276")}
AGE = {2019: 61, 2020: 62, 2021: 63, 2022: 64, 2023: 65, 2024: 66, 2025: 67, 2026: 68}


# ------------------------------------------------------------------ furniture
def armchair(ctx, ch, x, col, sc=SC, worn=0.0):
    """Ruth's armchair; its cushion top is exactly at her seated hip height."""
    sh = seat_h(ch, sc) - 6
    back = sh + 150 * sc / 0.62
    w = 250 * sc / 0.62
    x0 = x - w / 2 - 6
    rrect(ctx, x0 + 8, FLOOR - back, w - 16, back - 30, 40)
    fillstroke(ctx, mix(col, INK, 0.18), 7)
    if worn > 0:
        for k in range(3):
            line(ctx, [(x0 + 40 + k * 50, FLOOR - back + 40), (x0 + 60 + k * 50, FLOOR - back + 70)], 4, INK, 0.2 * worn)
    for lx in (x0 + 26, x0 + w - 44):
        rrect(ctx, lx, FLOOR - 26, 18, 26, 5)
        fillstroke(ctx, WOOD2, 5)
    rrect(ctx, x0 + 10, FLOOR - sh, w - 20, sh - 22, 18)
    fillstroke(ctx, col, 7)
    register_seat(ctx, x0, x0 + w, FLOOR - sh)
    for ax in (x0 - 20, x0 + w - 30):
        rrect(ctx, ax, FLOOR - sh - 46, 50, sh + 20, 20)
        fillstroke(ctx, col, 7)
    return FLOOR - sh - 46     # armrest top


def side_table(ctx, t, x, lamp=True, lamp_on=True, photo=False, cup=False):
    rrect(ctx, x - 70, FLOOR - 250, 140, 22, 8)
    fillstroke(ctx, WOOD, 6)
    for lx in (x - 56, x + 40):
        rrect(ctx, lx, FLOOR - 230, 16, 230, 4)
        fillstroke(ctx, WOOD2, 5)
    if lamp:
        fl = 1.0 if not lamp_on else 0.85 + 0.15 * (0.6 + 0.4 * math.sin(t * 7.3) * math.sin(t * 2.1))
        if lamp_on:
            glowc(ctx, x, FLOOR - 400, 330, AMBER, 0.42 * fl)
        line(ctx, [(x, FLOOR - 250), (x, FLOOR - 360)], 8, INK)
        ctx.new_path()
        ctx.move_to(x - 62, FLOOR - 350)
        ctx.line_to(x + 62, FLOOR - 350)
        ctx.line_to(x + 40, FLOOR - 440)
        ctx.line_to(x - 40, FLOOR - 440)
        ctx.close_path()
        fillstroke(ctx, mix(AMBER, WHITE, 0.3) if lamp_on else mix(AMBER, GREY, 0.6), 6)
    if photo:
        frame(ctx, x + 44, FLOOR - 282, 0.34, -0.06)
    if cup:
        rrect(ctx, x - 52, FLOOR - 282, 30, 32, 6)
        fillstroke(ctx, WHITE, 4)
        steam(ctx, t, x - 37, FLOOR - 292, 0.5)


def steam(ctx, t, x, y, s=1.0):
    for k in range(2):
        ctx.new_path()
        for j in range(12):
            yy = y - j * 6 * s
            xx = x + k * 10 * s + 5 * s * math.sin(t * 3 + j * 0.6 + k)
            (ctx.move_to if j == 0 else ctx.line_to)(xx, yy)
        rgba(ctx, WHITE, 0.45)
        ctx.set_line_width(3)
        ctx.stroke()


def frame(ctx, x, y, s=1.0, rot=0.0, faded=0.0):
    """The wedding photo: young Ruth and her husband."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -80, -100, 160, 200, 10)
    fillstroke(ctx, GOLD, 8)
    rrect(ctx, -62, -82, 124, 164, 6)
    rgba(ctx, mix(hexc("D7E8F2"), GREY, faded))
    ctx.fill()
    face_icon(ctx, -24, -8, 26, hexc("EAC6A0"), hexc("6B3E26"), 1, seed=1, long_hair=True)
    face_icon(ctx, 26, -14, 27, hexc("F1C9A5"), hexc("2A2A33"), 1, seed=2)
    rrect(ctx, -46, 26, 40, 52, 8)
    rgba(ctx, WHITE)
    ctx.fill()
    rrect(ctx, 6, 22, 42, 56, 8)
    rgba(ctx, hexc("34303F"))
    ctx.fill()
    ctx.restore()


def wall_clock(ctx, t, x, y, hour, r=52):
    circle(ctx, x, y, r)
    fillstroke(ctx, WHITE, 7)
    for k in range(12):
        a = k * TAU / 12
        line(ctx, [(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78),
                   (x + math.sin(a) * r * 0.9, y - math.cos(a) * r * 0.9)], 3, INK)
    hh = hour + t / 600.0
    ah = (hh % 12) / 12 * TAU
    am = (hh % 1) * TAU + t * 0.1
    line(ctx, [(x, y), (x + math.sin(ah) * r * 0.5, y - math.cos(ah) * r * 0.5)], 6, INK)
    line(ctx, [(x, y), (x + math.sin(am) * r * 0.75, y - math.cos(am) * r * 0.75)], 4, INK)
    circle(ctx, x, y, 5)
    rgba(ctx, CORAL)
    ctx.fill()


def rain(ctx, t, x0, y0, w, h, n=40, a=0.5):
    rnd = random.Random(4)
    for k in range(n):
        x = x0 + rnd.uniform(0, w)
        sp = rnd.uniform(500, 800)
        y = y0 + (rnd.uniform(0, h) + t * sp) % h
        line(ctx, [(x, y), (x - 6, y + 26)], 3, hexc("CFE3F5"), a)


def window(ctx, t, x, y, w, h, mode, year, extra=None):
    """mode: day, dusk, night, xmas, brick, brick_rain, sold."""
    rrect(ctx, x, y, w, h, 14)
    ctx.save()
    ctx.clip()
    if mode in ("brick", "brick_rain"):
        rgba(ctx, hexc("9A5544"))
        ctx.paint()
        for r in range(0, h + 40, 36):
            off = 0 if (r // 36) % 2 else 40
            for c in range(-80, w + 80, 80):
                rrect(ctx, x + c + off + 3, y + r + 3, 74, 30, 4)
                rgba(ctx, hexc("B4664F"))
                ctx.fill()
        rgba(ctx, NIGHT, 0.25 if mode == "brick" else 0.4)
        ctx.paint()
        if mode == "brick_rain":
            rain(ctx, t, x, y, w, h, 60, 0.55)
    else:
        if mode in ("night", "xmas"):
            grad(ctx, NIGHT, NIGHT2, y, y + h)
            stars(ctx, t, 26, 9, y + h * 0.8, 0.8)
            moon(ctx, t, x + w * 0.7, y + 90, 32)
        elif mode == "dusk":
            grad(ctx, hexc("F29E6B"), hexc("6C5B9E"), y, y + h)
        else:
            grad(ctx, hexc("9FD3F2"), hexc("FFF1D6"), y, y + h)
            for k in range(2):
                cx = x + (k * 220 + t * 10) % (w + 200) - 100
                for dx, rr in ((0, 34), (40, 44), (82, 32)):
                    circle(ctx, cx + dx, y + 90 + k * 50, rr)
                    rgba(ctx, WHITE, 0.9)
                    ctx.fill()
        # a tree and a fence outside (the house's garden)
        rgba(ctx, hexc("4F7A55") if mode != "night" else hexc("2D3E3A"))
        circle(ctx, x + 90, y + h - 70, 80)
        ctx.fill()
        rgba(ctx, hexc("3F6B4F") if mode != "night" else hexc("22302E"))
        ctx.rectangle(x, y + h - 40, w, 40)
        ctx.fill()
        if mode == "sold":
            pass
    if mode == "xmas":
        for k in range(9):
            on = (int(t * 3) + k) % 3 != 0
            circle(ctx, x + 20 + k * (w - 40) / 8, y + 22 + 10 * math.sin(k), 9)
            fillstroke(ctx, (CORAL, GOLD, MINT)[k % 3] if on else GREY, 3)
    if extra == "sold":
        # a sign planted in the garden
        sx, sy = x + w * 0.62, y + h - 60
        line(ctx, [(sx, sy + 60), (sx, sy - 40)], 9, WOOD2)
        rrect(ctx, sx - 90, sy - 120, 180, 86, 8)
        fillstroke(ctx, WHITE, 6)
        text(ctx, "SOLD", sx, sy - 58, CORAL, align="center", face="Bebas Neue", size=66, bold=False)
    ctx.restore()
    rrect(ctx, x, y, w, h, 14)
    outline(ctx, 10)
    ctx.stroke()
    line(ctx, [(x + w / 2, y), (x + w / 2, y + h)], 8, INK)
    line(ctx, [(x, y + h * 0.48), (x + w, y + h * 0.48)], 8, INK)
    rrect(ctx, x - 22, y + h - 4, w + 44, 24, 8)
    fillstroke(ctx, mix(WALL[year], WHITE, 0.35), 6)


def door(ctx, x, open_k=0.0):
    rrect(ctx, x - 100, FLOOR - 470, 200, 470, 8)
    fillstroke(ctx, hexc("2A2638"), 8)
    ctx.save()
    ctx.translate(x - 100, FLOOR - 470)
    ctx.scale(1 - 0.85 * open_k, 1)
    rrect(ctx, 0, 0, 200, 470, 8)
    fillstroke(ctx, WOOD, 8)
    rrect(ctx, 26, 30, 148, 170, 8)
    outline(ctx, 5, 0.4)
    ctx.stroke()
    rrect(ctx, 26, 240, 148, 190, 8)
    outline(ctx, 5, 0.4)
    ctx.stroke()
    circle(ctx, 172, 260, 10)
    fillstroke(ctx, GOLD, 4)
    ctx.restore()


def box(ctx, x, y, w=150, h=110, word=None):
    rrect(ctx, x - w / 2, y - h, w, h, 6)
    fillstroke(ctx, hexc("C9A06B"), 6)
    line(ctx, [(x - w / 2, y - h + 24), (x + w / 2, y - h + 24)], 4, INK, 0.5)
    if word:
        text(ctx, word, x, y - h / 2 + 14, INK, a=0.7, align="center", face="Bebas Neue", size=34, bold=False)


def xmas_tree(ctx, t, x):
    for k, (w, y) in enumerate(((150, FLOOR - 60), (120, FLOOR - 150), (90, FLOOR - 230))):
        ctx.new_path()
        ctx.move_to(x - w, y)
        ctx.line_to(x + w, y)
        ctx.line_to(x, y - 140)
        ctx.close_path()
        fillstroke(ctx, hexc("3F8F5F"), 7)
    rrect(ctx, x - 22, FLOOR - 60, 44, 60, 6)
    fillstroke(ctx, WOOD2, 6)
    rnd = random.Random(3)
    for k in range(10):
        bx, by = x + rnd.uniform(-90, 90), FLOOR - rnd.uniform(90, 330)
        if abs(bx - x) < (FLOOR - 40 - by) * 0.55:
            on = 0.6 + 0.4 * math.sin(t * 3 + k)
            circle(ctx, bx, by, 11)
            fillstroke(ctx, (CORAL, GOLD, SKYB)[k % 3], 3, on)
    ctx.new_path()
    for k in range(10):
        a = k * TAU / 10 - math.pi / 2
        rr = 26 if k % 2 == 0 else 11
        (ctx.move_to if k == 0 else ctx.line_to)(x + rr * math.cos(a), FLOOR - 370 + rr * math.sin(a))
    ctx.close_path()
    fillstroke(ctx, GOLD, 4)


def cake(ctx, t, x, y, s=1.0, burn=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ellipse(ctx, 0, 0, 120, 22)
    fillstroke(ctx, WHITE, 6)
    rrect(ctx, -95, -90, 190, 90, 12)
    fillstroke(ctx, ROSE, 7)
    rrect(ctx, -95, -96, 190, 26, 12)
    fillstroke(ctx, CREAM, 5)
    for k in range(6):
        cx = -70 + k * 28
        ch = 50 * (1 - 0.8 * burn)
        rrect(ctx, cx - 5, -96 - ch, 10, ch, 3)
        fillstroke(ctx, (SKYB, GOLD, MINT)[k % 3], 3)
        fl = 0.8 + 0.2 * math.sin(t * 12 + k * 1.7)
        glowc(ctx, cx, -106 - ch, 30, AMBER, 0.5 * fl)
        ellipse(ctx, cx, -106 - ch, 6, 11 * fl)
        rgba(ctx, GOLD)
        ctx.fill()
    ctx.restore()


def baby(ctx, t, x, y, s=1.0):
    """A baby in a blanket, held in arms."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.25)
    ellipse(ctx, 0, 0, 70, 40)
    fillstroke(ctx, hexc("BFE3FF"), 6)
    circle(ctx, 52, -8, 28)
    fillstroke(ctx, hexc("F1C9A5"), 5)
    for ex in (44, 60):
        line(ctx, [(ex - 4, -12), (ex + 4, -12)], 3, INK)
    ctx.new_path()
    ctx.arc(52, 0, 6, 0.2, math.pi - 0.2)
    outline(ctx, 3)
    ctx.stroke()
    ctx.restore()


def phone_small(ctx, t, x, y, s=1.0, glow=True, rot=0.0, lit=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if glow and lit:
        glowc(ctx, 0, 0, 120, SKYB, 0.35)
    rrect(ctx, -22, -40, 44, 80, 8)
    fillstroke(ctx, INK, 4)
    rrect(ctx, -17, -34, 34, 66, 5)
    rgba(ctx, SKYB if lit else hexc("1C1B22"), 0.9 if lit else 1)
    ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ the living room
def living(ctx, t, d, year=2019, mode="day", hour=10.0, act="idle", mouth="flat", brow=None, talk=0.0,
           look=None, glow=False, prop=None, others=(), decor=(), cam=None, flat=None, lamp=None,
           second_chair=True, cardigan=False, door_open=0.0, ruth=True, chair_col=None, slump=None,
           ruth_baby=False):
    """The fixed shot: Ruth in her armchair. others = list of dicts (who, x, act, facing, mouth, talk, seat,
    walk=(x0, x1), prop). decor: 'xmas', 'boxes', 'sold', 'cake', 'tea', 'papers', 'bare' (sofa gone)."""
    flat = flat if flat is not None else year >= 2025
    ch = ruth_char(year)
    ctx.save()
    cam = CAMS.get(cam, cam) if isinstance(cam, str) else cam
    if cam:
        zx, zy, zs = cam
        k = ease_in_out(clamp(t / max(d, 0.1)))
        s = zs * (1 + 0.025 * k)
        ctx.translate(W / 2, H / 2)
        ctx.scale(s, s)
        ctx.translate(-zx, -zy)
    else:
        s = 1.12 + 0.025 * ease_in_out(clamp(t / max(d, 0.1)))
        ctx.translate(W / 2, H / 2)
        ctx.scale(s, s)
        ctx.translate(-960, -600)
    # walls and floor
    wall = WALL[year]
    ctx.rectangle(-400, -400, W + 800, FLOOR + 400)
    rgba(ctx, wall)
    ctx.fill()
    if not flat:
        for k in range(0, W + 200, 90):
            line(ctx, [(k, 0), (k, FLOOR)], 3, mix(wall, WHITE, 0.06))
    else:
        for k in range(3):
            line(ctx, [(300 + k * 520, 120 + 40 * k), (330 + k * 520, 220 + 30 * k), (310 + k * 520, 300)], 3, INK, 0.18)
    ctx.rectangle(-400, FLOOR, W + 800, H - FLOOR + 400)
    rgba(ctx, WOOD2 if not flat else hexc("7B6E62"))
    ctx.fill()
    if not flat:
        for k in range(-2, 14):
            line(ctx, [(k * 160, FLOOR), (k * 160 - 120, H + 40)], 3, INK, 0.15)
    line(ctx, [(-400, FLOOR), (W + 400, FLOOR)], 8, INK)
    # rug
    ellipse(ctx, RX + 100, FLOOR + 70, 520, 60)
    fillstroke(ctx, hexc("B4544F") if not flat else hexc("5E6B8C"), 6, 0.95)
    # window
    wmode = mode
    if flat:
        wmode = "brick_rain" if mode in ("rain", "night") or year == 2026 and mode != "sun" else "brick"
    elif "xmas" in decor:
        wmode = "xmas"
    window(ctx, t, 1360, 150, 340 if not flat else 260, 400 if not flat else 330, wmode, year,
           "sold" if "sold" in decor else None)
    # door on the left wall
    door(ctx, 170, door_open)
    # clock + photo on the wall
    wall_clock(ctx, t, 600, 230, hour)
    if not flat and "boxes" not in decor:
        frame(ctx, 790, 300, 0.85)
    # second armchair (his)
    if second_chair and not flat:
        armchair(ctx, JOAN, 1240, hexc("7A6E9E"), SC * 0.95)
        if cardigan:
            rrect(ctx, 1190, FLOOR - 160, 110, 36, 14)
            fillstroke(ctx, hexc("6B5A3E"), 5)
    if "xmas" in decor:
        xmas_tree(ctx, t, 1560)
    if "boxes" in decor or "sold" in decor and "bare" in decor:
        box(ctx, 1150, FLOOR, 170, 120, "KITCHEN")
        box(ctx, 1170, FLOOR - 120, 140, 100, "BOOKS")
        box(ctx, 1380, FLOOR, 160, 110, "PHOTOS")
    # side table + lamp
    lamp_on = lamp if lamp is not None else mode in ("night", "dusk", "xmas", "rain") or flat
    side_table(ctx, t, 610, True, lamp_on, photo=flat, cup="tea" in decor)
    if "cake" in decor:
        rrect(ctx, 1040, FLOOR - 200, 260, 20, 8)
        fillstroke(ctx, WOOD, 6)
        for lx in (1056, 1270):
            rrect(ctx, lx, FLOOR - 180, 14, 180, 4)
            fillstroke(ctx, WOOD2, 5)
        cake(ctx, t, 1170, FLOOR - 202, 0.7, burn=clamp(t / max(d, 0.1)))
    # Ruth
    if ruth:
        arm_top = armchair(ctx, ch, RX, chair_col or hexc("C9A06B"), SC, worn=(year - 2019) / 7)
        g = SKYB if glow else None
        sl = slump if slump is not None else 0.0
        if prop is None and act == "phone":
            prop = "phone"
        fig(ch, ctx, t, RX + 10, FLOOR, SC, 1, act, seat=True, mouth=mouth, brow=brow, talk=talk,
            look=look or ((0.6, 0.6) if act == "phone" else (1, 0)), glow=g, prop=prop, lean=sl)
        if glow and act == "phone":
            glowc(ctx, RX + 70, FLOOR - 270, 140, SKYB, 0.25 + 0.05 * math.sin(t * 5))
    if ruth_baby:
        baby(ctx, t, RX + 70, FLOOR - 262, 0.8)
    if ruth:
        ay = arm_top - 15
        if "phone_arm" in decor:
            lit = t < d * 0.6
            phone_small(ctx, t, RX + 112, ay, 0.8, glow=True, rot=1.5708, lit=lit)
        if "buzz" in decor:
            jig = 3 * math.sin(t * 60) * (math.sin(t * 3) > 0)
            phone_small(ctx, t, RX + 112 + jig, ay, 0.8, True, 1.5708)
    # others
    for o in others:
        who = o["who"]
        c = {"claire": CLAIRE, "joan": JOAN, "banker": BANKER, "mover1": MOVER1, "mover2": MOVER2,
             "leo3": LEO3, "leo5": LEO5}[who]
        sc = o.get("sc", SC)
        if "walk" in o:
            x0, x1 = o["walk"]
            ctx.save()
            ctx.translate(0, 0)
            k = clamp(t / max(o.get("wd", d), 0.1))
            x = x0 + (x1 - x0) * k
            if o.get("carry"):
                ctx.save()
                ctx.translate(0, -70)
                armchair(ctx, JOAN, x + o["carry"], hexc("7A6E9E"), SC * 0.95)
                ctx.restore()
            fig(c, ctx, t, x, FLOOR, sc, 1 if x1 >= x0 else -1, o.get("act", "walk"), stride=abs(x - x0) / sc,
                cycle=kit02.gait_cycle(c, abs(x1 - x0) / sc, o.get("wd", d), "walk") , mouth=o.get("mouth", "flat"),
                prop=o.get("prop"))
            ctx.restore()
        elif o.get("seat"):
            armchair_x = o["x"]
            fig(c, ctx, t, armchair_x + 10, FLOOR, sc, o.get("facing", -1), o.get("act", "idle"), seat=True,
                mouth=o.get("mouth", "flat"), brow=o.get("brow"), talk=o.get("talk", 0.0), prop=o.get("prop"),
                look=o.get("look"))
        else:
            fig(c, ctx, t, o["x"], FLOOR, sc, o.get("facing", -1), o.get("act", "idle"),
                mouth=o.get("mouth", "flat"), brow=o.get("brow"), talk=o.get("talk", 0.0), prop=o.get("prop"),
                look=o.get("look"))
        if o.get("baby"):
            bx, by = o["baby"]
            baby(ctx, t, bx, by, 0.75)
    if "papers" in decor:
        # sale papers on her knee and a pen
        ctx.save()
        ctx.translate(RX + 70, FLOOR - 250)
        ctx.rotate(-0.08)
        rrect(ctx, -60, -40, 120, 80, 4)
        fillstroke(ctx, WHITE, 5)
        for k in range(4):
            line(ctx, [(-44, -24 + k * 14), (40 - 20 * (k == 3), -24 + k * 14)], 3, GREY)
        k = clamp((t - 1.4) / 1.4)
        line(ctx, [(-20, 26), (-20 + 50 * k, 26 + 4 * math.sin(k * 20))], 4, BLUE)
        ctx.restore()
    if "mail" in decor:
        # unopened letters on the floor by the door
        for k in range(4):
            rrect(ctx, 250 + k * 36, FLOOR + 30 + (k % 2) * 12, 70, 44, 4)
            fillstroke(ctx, WHITE, 4)
    if "card67" in decor:
        ctx.save()
        ctx.translate(566, FLOOR - 280)
        ctx.rotate(0.05)
        rrect(ctx, -22, -30, 44, 60, 4)
        fillstroke(ctx, hexc("FFE1EA"), 4)
        text(ctx, "67", 0, 10, CORAL, align="center", face="Bebas Neue", size=30, bold=False)
        ctx.restore()
    if "kidcard" in decor:
        ctx.save()
        ctx.translate(RX + 80, FLOOR - 300)
        ctx.rotate(-0.1)
        rrect(ctx, -70, -54, 140, 108, 6)
        fillstroke(ctx, WHITE, 5)
        heart(ctx, -20, -4, 0.45, CORAL)
        line(ctx, [(10, -20), (50, -20)], 4, BLUE)
        line(ctx, [(10, 0), (44, 0)], 4, MINT)
        text(ctx, "GRANDMA", 0, 40, INK, align="center", face="Bebas Neue", size=26, bold=False)
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ the phone close-up
def chat_ui(ctx, t, msgs, header="Daniel", typing=False):
    """Inside screen_clip: an invented chat app ('Chatly'). msgs = [(side, text, at)]; side 'in'/'out'."""
    rgba(ctx, hexc("F4F1FB"))
    ctx.paint()
    rrect(ctx, -150, -316, 300, 92, 0)
    rgba(ctx, hexc("7A5CC9"))
    ctx.fill()
    face_icon(ctx, -100, -262, 24, hexc("E0B48C"), hexc("3A2A20"), 1, seed=5)
    text(ctx, header, -66, -256, WHITE, face="Fredoka", size=26)
    text(ctx, "Chatly · online", -66, -232, mix(WHITE, hexc("7A5CC9"), 0.3), face="Fredoka", size=15, bold=False)
    y = -200
    for side, s, at in msgs:
        if t < at:
            continue
        k = pop(t, at, 0.3)
        lines = wrap(ctx, s, 190, "Fredoka", 19, False)
        h = 22 * len(lines) + 20
        w = max(text_width(ctx, ln_, "Fredoka", 19, False) for ln_ in lines) + 30
        x = -136 if side == "in" else 136 - w
        ctx.save()
        ctx.translate(x + w / 2, y + h / 2)
        ctx.scale(k, k)
        rrect(ctx, -w / 2, -h / 2, w, h, 16)
        rgba(ctx, WHITE if side == "in" else hexc("D7CCF7"))
        ctx.fill()
        for j, ln_ in enumerate(lines):
            text(ctx, ln_, -w / 2 + 15, -h / 2 + 28 + j * 22, INK, face="Fredoka", size=19, bold=False)
        ctx.restore()
        y += h + 12
    if typing:
        for k in range(3):
            circle(ctx, -110 + k * 16, y + 20, 5)
            rgba(ctx, GREY, 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * 8 - k)))
            ctx.fill()
    rrect(ctx, -140, 250, 280, 48, 24)
    rgba(ctx, WHITE)
    ctx.fill()
    text(ctx, "Message", -116, 282, GREY, face="Fredoka", size=19, bold=False)


def sms_ui(ctx, t, msgs, number="+1 (415) 555-0137"):
    rgba(ctx, WHITE)
    ctx.paint()
    rrect(ctx, -150, -316, 300, 84, 0)
    rgba(ctx, hexc("EDEDF2"))
    ctx.fill()
    text(ctx, number, 0, -252, INK, align="center", face="Fredoka", size=20)
    text(ctx, "Unknown number", 0, -232, GREY, align="center", face="Fredoka", size=14, bold=False)
    y = -200
    for side, s, at in msgs:
        if t < at:
            continue
        k = pop(t, at, 0.3)
        lines = wrap(ctx, s, 190, "Fredoka", 20, False)
        h = 24 * len(lines) + 20
        w = max(text_width(ctx, ln_, "Fredoka", 20, False) for ln_ in lines) + 30
        x = -136 if side == "in" else 136 - w
        ctx.save()
        ctx.translate(x + w / 2, y + h / 2)
        ctx.scale(k, k)
        rrect(ctx, -w / 2, -h / 2, w, h, 18)
        rgba(ctx, hexc("E5E5EA") if side == "in" else hexc("3B82F6"))
        ctx.fill()
        for j, ln_ in enumerate(lines):
            text(ctx, ln_, -w / 2 + 15, -h / 2 + 29 + j * 24, INK if side == "in" else WHITE,
                 face="Fredoka", size=20, bold=False)
        ctx.restore()
        y += h + 12


def vault_ui(ctx, t, balance, label="Balance", rise=True, extra=None, at=0.6, crash=False):
    """Inside screen_clip: the invented trading app 'VaultEdge'."""
    rgba(ctx, hexc("0F1A2B"))
    ctx.paint()
    text(ctx, "VaultEdge", -128, -262, hexc("3DDC97"), face="Fredoka", size=28)
    text(ctx, "PRO TRADING", -128, -238, GREY, face="Fredoka", size=13, bold=False)
    text(ctx, label, -128, -186, GREY, face="Fredoka", size=17, bold=False)
    k = ease_out(clamp((t - at) / 1.6))
    if isinstance(balance, tuple):
        v = balance[0] + (balance[1] - balance[0]) * k
    else:
        v = balance
    text(ctx, f"${v:,.2f}" if v < 10000 else f"${v:,.0f}", -128, -138, WHITE, face="Fredoka", size=38)
    # chart
    pts = []
    rnd = random.Random(7)
    n = 28
    for i in range(n):
        u = i / (n - 1)
        if u > k + 0.02:
            break
        yv = (u ** 1.4 if rise else 1 - u) * 160 + rnd.uniform(-10, 10)
        if crash:
            yv = 160 - 160 * u
        pts.append((-128 + u * 256, 60 - yv))
    if len(pts) > 1:
        line(ctx, pts, 5, hexc("3DDC97") if not crash else CORAL)
        circle(ctx, pts[-1][0], pts[-1][1], 7)
        rgba(ctx, hexc("3DDC97") if not crash else CORAL)
        ctx.fill()
    for gy in (-100, -40, 20, 80):
        line(ctx, [(-128, gy), (128, gy)], 1.5, WHITE, 0.08)
    if rise and not crash:
        text(ctx, f"+{40 * k:.1f}%", 128, -138, hexc("3DDC97"), align="right", face="Fredoka", size=22)
    if extra:
        title, body, col = extra
        if t > at + 0.8:
            kk = pop(t, at + 0.8, 0.35)
            ctx.save()
            ctx.translate(0, 180)
            ctx.scale(kk, kk)
            rrect(ctx, -130, -70, 260, 140, 18)
            rgba(ctx, col)
            ctx.fill()
            text(ctx, title, 0, -26, WHITE, align="center", face="Fredoka", size=22)
            for j, ln_ in enumerate(wrap(ctx, body, 230, "Fredoka", 17, False)):
                text(ctx, ln_, 0, 4 + j * 22, WHITE, align="center", face="Fredoka", size=17, bold=False)
            ctx.restore()
    rrect(ctx, -130, 260, 120, 40, 20)
    rgba(ctx, hexc("3DDC97"))
    ctx.fill()
    text(ctx, "Deposit", -70, 287, hexc("0F1A2B"), align="center", face="Fredoka", size=18)
    rrect(ctx, 10, 260, 120, 40, 20)
    rgba(ctx, hexc("2A3A55"))
    ctx.fill()
    text(ctx, "Withdraw", 70, 287, WHITE, align="center", face="Fredoka", size=18)


def call_ui(ctx, t, name="Daniel", note="Camera unavailable"):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"), -316, 316)
    circle(ctx, 0, -110, 70)
    fillstroke(ctx, hexc("4B4580"), 4)
    text(ctx, "?", 0, -88, WHITE, a=0.7, align="center", face="Fredoka", size=70)
    text(ctx, name, 0, 10, WHITE, align="center", face="Fredoka", size=32)
    text(ctx, "Video call · " + note, 0, 44, GREY, align="center", face="Fredoka", size=15, bold=False)
    k = 0.5 + 0.5 * math.sin(t * 4)
    for j in range(3):
        circle(ctx, 0, -110, 80 + 18 * j + 10 * k)
        outline(ctx, 2, 0.25 / (j + 1), WHITE)
        ctx.stroke()
    circle(ctx, 0, 240, 34)
    rgba(ctx, CORAL)
    ctx.fill()


def incoming_ui(ctx, t, name="Claire", note="incoming call", face=None, missed=False, outgoing=False):
    grad(ctx, hexc("3B3560"), hexc("1A1730"), -316, 316)
    text(ctx, name, 0, -150, WHITE, align="center", face="Fredoka", size=40)
    text(ctx, note, 0, -112, GREY, align="center", face="Fredoka", size=18, bold=False)
    skin, hair, lh = face or (hexc("F1C9A5"), hexc("6B3E26"), False)
    face_icon(ctx, 0, -10, 70, skin, hair, 1, seed=3, long_hair=lh)
    if not missed:
        for j in range(3):
            u = (t * 0.7 + j / 3) % 1
            circle(ctx, 0, -10, 80 + 60 * u)
            outline(ctx, 3, 0.5 * (1 - u), WHITE)
            ctx.stroke()
    if outgoing:
        circle(ctx, 0, 230, 34)
        rgba(ctx, CORAL)
        ctx.fill()
    elif missed:
        rrect(ctx, -120, 190, 240, 70, 20)
        rgba(ctx, WHITE, 0.15)
        ctx.fill()
        text(ctx, "Voicemail", 0, 234, WHITE, align="center", face="Fredoka", size=22)
    else:
        circle(ctx, -80, 230, 34)
        rgba(ctx, CORAL)
        ctx.fill()
        circle(ctx, 80, 230, 34)
        rgba(ctx, MINT)
        ctx.fill()


def family_ui(ctx, t):
    """Claire on a video call, holding up an ultrasound picture."""
    grad(ctx, hexc("FFE9C7"), hexc("F2C98A"), -316, 316)
    face_icon(ctx, -10, -60, 110, hexc("F1C9A5"), hexc("6B3E26"), 1, seed=4)
    k = pop(t, 0.5, 0.35)
    ctx.save()
    ctx.translate(60, 140)
    ctx.scale(k, k)
    ctx.rotate(0.08)
    rrect(ctx, -80, -60, 160, 120, 8)
    fillstroke(ctx, INK, 4)
    ellipse(ctx, 0, 0, 50, 34)
    outline(ctx, 3, 0.8, WHITE)
    ctx.stroke()
    ctx.restore()
    rrect(ctx, -140, -300, 110, 150, 14)
    fillstroke(ctx, hexc("9C8AC4"), 3)
    text(ctx, "IT'S A BOY!", 0, 270, CORAL, align="center", face="Fredoka", size=30)


def photo_ui(ctx, t):
    """A photo 'Daniel' sent: a man in a hard hat at sea (an invented face)."""
    rgba(ctx, hexc("F4F1FB"))
    ctx.paint()
    rrect(ctx, -150, -316, 300, 70, 0)
    rgba(ctx, hexc("7A5CC9"))
    ctx.fill()
    text(ctx, "Daniel", 0, -270, WHITE, align="center", face="Fredoka", size=24)
    rrect(ctx, -130, -230, 260, 300, 18)
    ctx.save()
    ctx.clip()
    grad(ctx, hexc("8FC7EA"), hexc("2F6E99"), -230, 70)
    rgba(ctx, hexc("2F5D80"))
    ctx.rectangle(-130, -20, 260, 100)
    ctx.fill()
    # the rig
    for lx in (60, 110):
        line(ctx, [(lx, 70), (lx, -120)], 6, INK)
    rrect(ctx, 40, -140, 90, 30, 4)
    fillstroke(ctx, hexc("E0A866"), 4)
    # the man
    rrect(ctx, -70, -20, 100, 100, 20)
    fillstroke(ctx, hexc("F28C28"), 5)
    circle(ctx, -20, -70, 40)
    fillstroke(ctx, hexc("E0B48C"), 5)
    ctx.new_path()
    ctx.arc(-20, -84, 46, math.pi, TAU)
    ctx.close_path()
    fillstroke(ctx, GOLD, 5)
    for ex in (-34, -8):
        circle(ctx, ex, -70, 4)
        rgba(ctx, INK)
        ctx.fill()
    ctx.new_path()
    ctx.arc(-21, -58, 12, 0.3, math.pi - 0.3)
    outline(ctx, 3)
    ctx.stroke()
    ctx.restore()
    rrect(ctx, -130, -230, 260, 300, 18)
    outline(ctx, 4)
    ctx.stroke()


def notice_ui(ctx, t, title, body, col):
    rgba(ctx, hexc("F4F1FB"))
    ctx.paint()
    k = pop(t, 0.4, 0.35)
    ctx.save()
    ctx.scale(k, k)
    rrect(ctx, -130, -120, 260, 240, 22)
    fillstroke(ctx, WHITE, 5)
    circle(ctx, 0, -66, 30)
    rgba(ctx, col)
    ctx.fill()
    text(ctx, "!", 0, -52, WHITE, align="center", face="Fredoka", size=40)
    text(ctx, title, 0, -6, INK, align="center", face="Fredoka", size=21)
    for j, ln_ in enumerate(wrap(ctx, body, 220, "Fredoka", 17, False)):
        text(ctx, ln_, 0, 24 + j * 22, GREY, align="center", face="Fredoka", size=17, bold=False)
    ctx.restore()


def lock_ui(ctx, t, time_s="1:14", note=None):
    grad(ctx, hexc("2E2A5C"), hexc("0F1A2B"), -316, 316)
    text(ctx, time_s, 0, -150, WHITE, align="center", face="Fredoka", size=72)
    text(ctx, "Tuesday", 0, -110, GREY, align="center", face="Fredoka", size=18, bold=False)
    if note:
        k = pop(t, 0.5, 0.35)
        ctx.save()
        ctx.translate(0, 0)
        ctx.scale(k, k)
        rrect(ctx, -136, -40, 272, 96, 20)
        rgba(ctx, WHITE, 0.92)
        ctx.fill()
        text(ctx, note[0], -116, -6, INK, face="Fredoka", size=19)
        text(ctx, note[1], -116, 22, GREY, face="Fredoka", size=17, bold=False)
        ctx.restore()


def phone_shot(ctx, t, d, year=2019, ui="chat", bg="night", hand=True, **kw):
    """The phone fills the frame, held in Ruth's hand, her room soft behind it."""
    wall = WALL[year]
    grad(ctx, mix(wall, NIGHT, 0.55 if bg == "night" else 0.2), mix(wall, INK, 0.6))
    glowc(ctx, 380, 360, 380, AMBER, 0.18 if bg == "night" else 0.1)
    rnd = random.Random(year)
    for k in range(7):
        circle(ctx, rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(60, 160))
        rgba(ctx, WHITE, 0.035)
        ctx.fill()
    k = ease_in_out(clamp(t / max(d, 0.1)))
    px, py, ps = 1060 + 14 * math.sin(t * 0.7), 560 - 10 * k, 1.38 + 0.03 * k
    rot = -0.04 + 0.01 * math.sin(t * 0.9)
    glowc(ctx, px, py, 520, SKYB, 0.22)
    if hand:
        # her hand and sleeve under the phone
        body = ruth_char(year).L["body"]
        ctx.save()
        ctx.translate(px, py + 300)
        ctx.rotate(rot)
        rrect(ctx, -240, 60, 300, 400, 60)
        fillstroke(ctx, body, 8)
        ctx.restore()
    phone(ctx, px, py, ps, rot)
    with screen_clip(ctx, px, py, ps, rot):
        if ui == "chat":
            chat_ui(ctx, t, kw["msgs"], typing=kw.get("typing", False))
        elif ui == "sms":
            sms_ui(ctx, t, kw["msgs"])
        elif ui == "vault":
            vault_ui(ctx, t, kw["balance"], kw.get("label", "Balance"), kw.get("rise", True), kw.get("extra"),
                     crash=kw.get("crash", False))
        elif ui == "call":
            call_ui(ctx, t, kw.get("name", "Daniel"), kw.get("note", "Camera unavailable"))
        elif ui == "photo":
            photo_ui(ctx, t)
            chat_ui_tail(ctx, t, kw.get("msgs", []))
        elif ui == "notice":
            notice_ui(ctx, t, kw["title"], kw["body"], kw.get("col", CORAL))
        elif ui == "lock":
            lock_ui(ctx, t, kw.get("time", "1:14"), kw.get("note"))
        elif ui == "zero":
            vault_ui(ctx, t, 0.0, "Account balance", rise=False, crash=True, at=0.2)
        elif ui == "incoming":
            incoming_ui(ctx, t, kw.get("name", "Claire"), kw.get("note", "incoming call"), kw.get("face"),
                        kw.get("missed", False), kw.get("outgoing", False))
        elif ui == "family":
            family_ui(ctx, t)
        elif ui == "dark":
            rgba(ctx, hexc("0B0A10"))
            ctx.paint()
    if hand:
        # thumb over the bottom-left corner of the phone
        skin = hexc("EAC6A0")
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rot)
        ctx.scale(ps, ps)
        ellipse(ctx, -190, 120, 44, 70)
        fillstroke(ctx, skin, 6)
        ctx.restore()
    text(ctx, "ILLUSTRATIVE · INVENTED APP", W - 60, H - 40, WHITE, a=0.45, align="right", face="Fredoka",
         size=20, bold=False)


def chat_ui_tail(ctx, t, msgs):
    y = 100
    for side, s, at in msgs:
        if t < at:
            continue
        k = pop(t, at, 0.3)
        lines = wrap(ctx, s, 220, "Fredoka", 19, False)
        h = 22 * len(lines) + 20
        w = max(text_width(ctx, ln_, "Fredoka", 19, False) for ln_ in lines) + 30
        ctx.save()
        ctx.translate(-136 + w / 2, y + h / 2)
        ctx.scale(k, k)
        rrect(ctx, -w / 2, -h / 2, w, h, 16)
        rgba(ctx, WHITE)
        ctx.fill_preserve()
        outline(ctx, 1.5, 0.15)
        ctx.stroke()
        for j, ln_ in enumerate(lines):
            text(ctx, ln_, -w / 2 + 15, -h / 2 + 28 + j * 22, INK, face="Fredoka", size=19, bold=False)
        ctx.restore()
        y += h + 10


# ------------------------------------------------------------------ cards
def black_card(ctx, t, d, lines, size=64, col=WHITE, src=None, hi=None):
    """Plain black with one or two lines (the format's ending and the title cards)."""
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    a = ease_out(clamp(t / 0.6)) * (1 - ease_in_out(clamp((t - (d - 0.35)) / 0.35)))
    y = H / 2 - (len(lines) - 1) * size * 0.65
    for j, s in enumerate(lines):
        c = hi if (hi and j == 0) else col
        text(ctx, s, W / 2, y + j * size * 1.3 + size * 0.35, c, a=a, align="center", face="Fredoka", size=size)
    if src:
        text(ctx, src, W / 2, H - 70, GREY, a=a * 0.8, align="center", face="Fredoka", size=24, bold=False)


def title_card(ctx, t, d):
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    a = ease_out(clamp(t / 0.5))
    glowc(ctx, W / 2, H / 2, 700, SKYB, 0.10 * a)
    phone_small(ctx, t, W / 2, H / 2 - 150, 2.2, glow=True)
    big(ctx, t, "THE MAN WHO", W / 2, H / 2 + 90, 120, WHITE, 0.15)
    big(ctx, t, "NEVER EXISTED", W / 2, H / 2 + 220, 140, hexc("FF8A8A"), 0.45)


def year_card(ctx, t, d, year=2019, title=""):
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    k = ease_out(clamp(t / 0.35))
    x = W / 2 + 160 * (1 - k)
    text(ctx, str(year), x, H / 2 + 60, WHITE, a=k, align="center", face="Bebas Neue", size=300, bold=False)
    a2 = ease_out(clamp((t - 0.35) / 0.4))
    text(ctx, title, W / 2, H / 2 + 160, hexc("FFD98A"), a=a2, align="center", face="Fredoka", size=54)
    text(ctx, f"RUTH, {AGE[year]}", W / 2, H / 2 - 210, GREY, a=a2, align="center", face="Fredoka", size=38)


def badge(ctx, t, d, year=2019):
    """Year in the top-left corner of every shot (screen space)."""
    ctx.save()
    rrect(ctx, 50, 40, 236, 156, 22)
    rgba(ctx, hexc("0B0A10"), 0.55)
    ctx.fill()
    text(ctx, str(year), 168, 132, WHITE, align="center", face="Bebas Neue", size=104, bold=False)
    text(ctx, f"RUTH, {AGE[year]}", 168, 176, hexc("FFD98A"), align="center", face="Fredoka", size=26)
    ctx.restore()


def caption(ctx, t, d, text_s="", who="thomas"):
    """Burned subtitle, bottom centre. Narrator in white, family in their colour with a name."""
    if not text_s:
        return
    a = ease_out(clamp(t / 0.12)) * (1 - ease_out(clamp((t - (d - 0.12)) / 0.12)))
    size = 50
    lines = wrap(ctx, text_s, 1500, "Fredoka", size, True)[:3]
    col = SPEAKER_COL.get(who, WHITE)
    y0 = H - 70 - (len(lines) - 1) * 62
    name = {"claire": "CLAIRE", "joan": "JOAN", "ruth": "RUTH", "banker": "BANK"}.get(who)
    for j, ln_ in enumerate(lines):
        y = y0 + j * 62
        w = text_width(ctx, ln_, "Fredoka", size, True)
        rrect(ctx, W / 2 - w / 2 - 22, y - 48, w + 44, 64, 16)
        rgba(ctx, hexc("0B0A10"), 0.62 * a)
        ctx.fill()
        text(ctx, ln_, W / 2, y, col, a=a, align="center", face="Fredoka", size=size)
    if name:
        w0 = text_width(ctx, lines[0], "Fredoka", size, True)
        text(ctx, name, W / 2 - w0 / 2 - 22, y0 - 62, col, a=a * 0.9, face="Fredoka", size=26)


# ------------------------------------------------------------------ explainers for Thomas's lines
def paper_bg(ctx, t, c1=hexc("232038"), c2=hexc("15131F"), seed=1):
    bokeh(ctx, t, c1, c2, seed=seed, n=12, a=0.05)


def src(ctx, s):
    text(ctx, s, W - 60, 70, GREY, a=0.9, align="right", face="Fredoka", size=24, bold=False)


def ex_fbi_def(ctx, t, d):
    """a7: the FBI's definition: you believe you're in a relationship; you're tricked into sending money."""
    paper_bg(ctx, t, seed=2)
    card(ctx, W / 2, 470, 1240, 520, PAPER)
    text(ctx, "CONFIDENCE / ROMANCE FRAUD", W / 2, 300, INK, align="center", face="Bebas Neue", size=80, bold=False)
    heart(ctx, 620, 490, 1.6 * pop(t, 0.4), CORAL)
    k = ease_out(clamp((t - 1.4) / 1.2))
    for j in range(3):
        bill_note(ctx, 760 + 300 * k + j * 60, 500 - 40 * j * k, 0.9, 0.2 * j, a=k)
    text(ctx, "you believe it's love, so you send money", W / 2, 680, INK, a=ease_out(clamp((t - 0.8) / 0.6)),
         align="center", face="Fredoka", size=44)
    src(ctx, "Source: FBI, Romance Scams (fbi.gov)")


def ex_moves_app(ctx, t, d):
    """a8: the chat moves from a text message to a private app where nobody else can see it."""
    paper_bg(ctx, t, hexc("1E2A3A"), hexc("111822"), 3)
    labels = [("TEXT", hexc("3B82F6")), ("SOCIAL", hexc("E76F9A")), ("DATING APP", hexc("F4A52D"))]
    for j, (s, c) in enumerate(labels):
        y = 300 + j * 190
        rrect(ctx, 220, y - 70, 360, 140, 30)
        fillstroke(ctx, c, 7)
        text(ctx, s, 400, y + 16, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
    k = ease_in_out(clamp((t - 0.5) / 2.2))
    for j in range(3):
        y0 = 300 + j * 190
        x = 600 + (1180 - 600) * k
        y = y0 + (490 - y0) * k
        bubble(ctx, x, y - 20, 120, 64, WHITE, -1)
    rrect(ctx, 1250, 300, 440, 380, 40)
    fillstroke(ctx, hexc("7A5CC9"), 8)
    text(ctx, "PRIVATE APP", 1470, 420, WHITE, align="center", face="Bebas Neue", size=66, bold=False)
    # padlock
    ctx.new_path()
    ctx.arc(1470, 520, 44, math.pi, TAU)
    outline(ctx, 14)
    ctx.stroke()
    rrect(ctx, 1410, 520, 120, 100, 14)
    fillstroke(ctx, GOLD, 7)
    src(ctx, "Source: FBI, Romance Scams; FTC, What To Know About Romance Scams")


def ex_married(ctx, t, d):
    """a9: thirty-four years married; never on a dating app. The message found her."""
    paper_bg(ctx, t, hexc("2A2438"), hexc("16131F"), 4)
    frame(ctx, 560, 470, 2.2, -0.04)
    big(ctx, t, "34 YEARS", 1300, 440, 170, hexc("FFD98A"), 0.3)
    text(ctx, "married", 1300, 520, WHITE, a=ease_out(clamp((t - 0.7) / 0.5)), align="center", face="Fredoka", size=56)


def ex_never_app(ctx, t, d):
    """a9 b: never used a dating app. The message found her (a wrong-number text)."""
    paper_bg(ctx, t, hexc("1C2236"), hexc("0F1320"), 5)
    phone(ctx, 700, 560, 1.0, -0.05)
    with screen_clip(ctx, 700, 560, 1.0, -0.05):
        sms_ui(ctx, t, [("in", "Hi Linda! Still on for Sunday?", 0.0)])
    k = ease_out(clamp((t - 0.6) / 0.8))
    for j in range(3):
        r = 80 + j * 90 + 60 * ((t * 0.8 + j * 0.33) % 1)
        circle(ctx, 700, 560, r)
        outline(ctx, 4, 0.35 * (1 - ((t * 0.8 + j * 0.33) % 1)), SKYB)
        ctx.stroke()
    text(ctx, "WRONG NUMBER?", 1340, 470, WHITE, a=k, align="center", face="Bebas Neue", size=120, bold=False)
    text(ctx, "often the first contact", 1340, 560, GREY, a=k, align="center", face="Fredoka", size=40)
    src(ctx, "Illustrative. Source: FBI, Romance Scams")


def ex_rig(ctx, t, d):
    """b7: an engineer on an oil rig. Far away, always busy, never on camera."""
    grad(ctx, hexc("2B4C7E"), hexc("112640"))
    # sea
    for k in range(6):
        y = 700 + k * 60
        ctx.new_path()
        for i in range(0, W + 80, 40):
            yy = y + 10 * math.sin(i * 0.02 + t * 1.5 + k)
            (ctx.move_to if i == 0 else ctx.line_to)(i, yy)
        outline(ctx, 4, 0.3, hexc("8FC7EA"))
        ctx.stroke()
    # rig
    for lx in (1120, 1400):
        line(ctx, [(lx, 1000), (lx + (40 if lx < 1200 else -40), 520)], 18, INK)
    rrect(ctx, 1080, 440, 380, 90, 10)
    fillstroke(ctx, hexc("E0A866"), 8)
    line(ctx, [(1180, 440), (1240, 170), (1300, 440)], 12, INK)
    glowc(ctx, 1240, 200, 60, CORAL, 0.6 + 0.3 * math.sin(t * 4))
    k = ease_out(clamp((t - 0.4) / 0.6))
    text(ctx, "\"Engineer on an oil rig\"", 520, 360, WHITE, a=k, align="center", face="Fredoka", size=60)
    for j, s in enumerate(("far away", "always busy", "never on camera")):
        kk = ease_out(clamp((t - 1.0 - 0.5 * j) / 0.5))
        text(ctx, "· " + s, 300, 470 + j * 70, hexc("FFD98A"), a=kk, face="Fredoka", size=48)


def ex_ftc_cover(ctx, t, d):
    """b8: the FTC lists the exact cover stories."""
    paper_bg(ctx, t, hexc("2D2A40"), hexc("15131F"), 6)
    card(ctx, W / 2, 500, 1300, 560, PAPER)
    text(ctx, "FTC: WHAT ROMANCE SCAMMERS SAY", W / 2, 300, INK, align="center", face="Bebas Neue", size=74, bold=False)
    items = ["\"I'm working on an oil rig\"", "\"I'm in the military\"", "\"I can't meet you in person\""]
    for j, s in enumerate(items):
        kk = ease_out(clamp((t - 0.4 - 0.8 * j) / 0.5))
        text(ctx, s, 420, 420 + j * 100, INK, a=kk, face="Fredoka", size=52)
        if kk > 0.5:
            line(ctx, [(360, 405 + j * 100), (374, 420 + j * 100), (398, 386 + j * 100)], 8, CORAL, kk)
    src(ctx, "Source: FTC, What To Know About Romance Scams (consumer.ftc.gov)")


def ex_first_sign(ctx, t, d):
    """b9: he can never meet and never get on camera; there's always a reason."""
    paper_bg(ctx, t, hexc("3A1E2A"), hexc("1A0F15"), 7)
    phone(ctx, 640, 560, 1.0, 0.04)
    with screen_clip(ctx, 640, 560, 1.0, 0.04):
        call_ui(ctx, t)
    reasons = ["bad signal", "camera's broken", "at sea", "next month"]
    for j, s in enumerate(reasons):
        kk = pop(t, 0.3 + 0.55 * j, 0.3)
        ctx.save()
        ctx.translate(1240 + 160 * (j % 2), 300 + j * 150)
        ctx.scale(kk, kk)
        bubble(ctx, 0, 0, 380, 100, WHITE, -1)
        text(ctx, s, 0, 16, INK, align="center", face="Fredoka", size=42)
        ctx.restore()
    stamp(ctx, t, "SIGN #1", 640, 190, 2.4, CORAL, 90)


def ex_mornings(ctx, t, d):
    """b10: for months he asked for nothing; he just listened, every morning."""
    paper_bg(ctx, t, hexc("3A3348"), hexc("1E1A28"), 8)
    n = int(clamp(t / max(d - 0.6, 0.5)) * 60) + 1
    for k in range(60):
        if k >= n:
            break
        c, r = k % 12, k // 12
        x, y = 260 + c * 120, 260 + r * 120
        bubble(ctx, x, y, 96, 60, hexc("D7CCF7"), -1, lw=4)
        sun = 14
        circle(ctx, x, y - 2, sun)
        rgba(ctx, GOLD)
        ctx.fill()
    text(ctx, f"\"Good morning\" × {n}", W / 2, 920, WHITE, align="center", face="Fredoka", size=60)


def ex_long_term(ctx, t, d):
    """b11: the FBI: a sophisticated, long-term scam. Trust takes time."""
    paper_bg(ctx, t, hexc("1F2E2C"), hexc("101917"), 9)
    k = ease_in_out(clamp((t - 0.3) / 2.6))
    x0, x1 = 260, 1660
    line(ctx, [(x0, 560), (x1, 560)], 10, GREY)
    line(ctx, [(x0, 560), (x0 + (x1 - x0) * k, 560)], 14, MINT)
    for j, s in enumerate(("first message", "every morning", "\"invest with me\"")):
        xx = x0 + j * (x1 - x0) / 2
        circle(ctx, xx, 560, 22)
        fillstroke(ctx, MINT if k * 2 >= j - 0.01 else GREY, 6)
        text(ctx, s, xx, 640, WHITE, align="center", face="Fredoka", size=40)
    big(ctx, t, "LONG-TERM", W / 2, 400, 160, hexc("9DF0C8"), 0.6)
    src(ctx, "Source: FBI IC3 2025 Annual Report")


def ex_insiders(ctx, t, d):
    """c7: they pose as insiders and show profits that do not exist."""
    paper_bg(ctx, t, hexc("1A2B22"), hexc("0E1712"), 10)
    phone(ctx, 1240, 560, 1.15, -0.03)
    with screen_clip(ctx, 1240, 560, 1.15, -0.03):
        vault_ui(ctx, t, (1000, 4880), "Balance", True, at=0.3)
    k = ease_out(clamp((t - 0.5) / 0.6))
    text(ctx, "\"insider tips\"", 520, 420, hexc("9DF0C8"), a=k, align="center", face="Fredoka", size=70)
    text(ctx, "+ profits that", 520, 540, WHITE, a=k, align="center", face="Fredoka", size=56)
    text(ctx, "do not exist", 520, 620, CORAL, a=k, align="center", face="Fredoka", size=64)
    src(ctx, "Source: FBI IC3 2025 Annual Report · illustrative app")


def ex_crypto(ctx, t, d):
    """c8: the FTC: a romance scammer may offer to help you start investing in crypto."""
    paper_bg(ctx, t, hexc("2D2A40"), hexc("15131F"), 11)
    card(ctx, W / 2, 470, 1260, 440, PAPER)
    text(ctx, "FTC WARNING", W / 2, 330, CORAL, align="center", face="Bebas Neue", size=80, bold=False)
    lines = wrap(ctx, "A romance scammer may offer to help you get started investing in cryptocurrency.",
                 1100, "Fredoka", 50, True)
    for j, s in enumerate(lines):
        text(ctx, s, W / 2, 440 + j * 66, INK, a=ease_out(clamp((t - 0.3) / 0.6)), align="center", face="Fredoka", size=50)
    for j in range(5):
        coin(ctx, 300 + j * 330, 820 + 14 * math.sin(t * 2 + j), 40, spin=t * 2 + j)
    src(ctx, "Source: FTC, What To Know About Romance Scams")


def ex_only_screen(ctx, t, d):
    """c9: the numbers go up, but they only exist on the screen."""
    rgba(ctx, hexc("0F1A2B"))
    ctx.paint()
    k = ease_out(clamp(t / 2.2))
    v = 1412 + (48600 - 1412) * k
    big(ctx, t, f"${v:,.0f}", W / 2, 470, 220, hexc("3DDC97"))
    # glass pane
    rrect(ctx, 380, 220, 1160, 360, 30)
    outline(ctx, 6, 0.6, SKYB)
    ctx.stroke()
    kk = ease_out(clamp((t - 1.6) / 0.6))
    text(ctx, "only on the screen", W / 2, 700, WHITE, a=kk, align="center", face="Fredoka", size=60)


def ex_number(ctx, t, d, value="", sub="", col=GOLD, sub2="", source="Source: FBI IC3 2025 Annual Report", seed=12,
              c1=hexc("2A2438"), c2=hexc("120F1A"), icon=None):
    paper_bg(ctx, t, c1, c2, seed)
    if icon == "coins":
        for j in range(9):
            coin(ctx, 200 + j * 190, 240 + 30 * math.sin(t * 2 + j), 34, spin=t * 3 + j)
    elif icon == "people":
        for j in range(16):
            kit02.mini(ctx, 200 + j * 100, 290, 0.9, (CORAL, SKYB, MINT, GOLD)[j % 4], t=t, seed=j, mouth=-1)
    big(ctx, t, value, W / 2, 600, 230, col, 0.15)
    text(ctx, sub, W / 2, 720, WHITE, a=ease_out(clamp((t - 0.5) / 0.5)), align="center", face="Fredoka", size=54)
    if sub2:
        text(ctx, sub2, W / 2, 800, GREY, a=ease_out(clamp((t - 0.9) / 0.5)), align="center", face="Fredoka", size=40)
    src(ctx, source)


def ex_loan(ctx, t, d):
    """d7: when the savings run out, the platform offers a loan."""
    paper_bg(ctx, t, hexc("2B2232"), hexc("15101A"), 13)
    # empty piggy bank -> loan button
    ellipse(ctx, 560, 560, 220, 160)
    fillstroke(ctx, ROSE, 8)
    circle(ctx, 720, 530, 14)
    rgba(ctx, INK)
    ctx.fill()
    text(ctx, "$0", 520, 590, INK, align="center", face="Bebas Neue", size=110, bold=False)
    k = pop(t, 1.0, 0.4)
    ctx.save()
    ctx.translate(1320, 540)
    ctx.scale(k, k)
    rrect(ctx, -300, -110, 600, 220, 40)
    fillstroke(ctx, hexc("3DDC97"), 8)
    text(ctx, "LOAN AVAILABLE", 0, -10, hexc("0F1A2B"), align="center", face="Bebas Neue", size=74, bold=False)
    text(ctx, "invest even more", 0, 56, hexc("0F1A2B"), align="center", face="Fredoka", size=40)
    ctx.restore()
    src(ctx, "Source: FBI IC3 2025 Annual Report · illustrative")


def ex_wallets(ctx, t, d):
    """d8: every dollar goes to wallets the scammers control; the balance is a picture."""
    paper_bg(ctx, t, hexc("1C2236"), hexc("0E111C"), 14)
    rrect(ctx, 180, 380, 360, 300, 20)
    fillstroke(ctx, hexc("D9D2C5"), 8)
    text(ctx, "HER BANK", 360, 470, INK, align="center", face="Bebas Neue", size=64, bold=False)
    for j in range(3):
        x = 1460
        y = 300 + j * 210
        rrect(ctx, x - 180, y - 70, 360, 140, 24)
        fillstroke(ctx, hexc("3A2A3A"), 8)
        text(ctx, "WALLET", x, y + 16, CORAL, align="center", face="Bebas Neue", size=58, bold=False)
    for k in range(9):
        u = ((t * 0.6 + k / 9) % 1)
        tgt = 300 + (k % 3) * 210
        x = 560 + (1260 - 560) * u
        y = 530 + (tgt - 530) * u
        bill_note(ctx, x, y, 0.8, 0.3 * math.sin(t + k))
    text(ctx, "controlled by the scammers", 1460, 940, WHITE, align="center", face="Fredoka", size=40)


def ex_picture(ctx, t, d):
    """d8 b: the balance is a picture, not money."""
    rgba(ctx, hexc("1A1622"))
    ctx.paint()
    # a framed 'painting' of the balance
    rrect(ctx, 520, 200, 880, 520, 20)
    fillstroke(ctx, GOLD, 26)
    rrect(ctx, 560, 240, 800, 440, 8)
    rgba(ctx, hexc("0F1A2B"))
    ctx.fill()
    text(ctx, "$186,000", W / 2, 470, hexc("3DDC97"), align="center", face="Fredoka", size=130)
    k = ease_out(clamp((t - 0.8) / 0.6))
    text(ctx, "a picture, not money", W / 2, 860, WHITE, a=k, align="center", face="Fredoka", size=66)


def ex_bank_q(ctx, t, d):
    """d9: the bank's question was the right question."""
    paper_bg(ctx, t, hexc("1E2A3A"), hexc("101722"), 15)
    card(ctx, W / 2, 440, 1400, 300, WHITE)
    lines = wrap(ctx, "\"Is anyone asking you to move this money?\"", 1260, "Fredoka", 66, True)
    for j, s in enumerate(lines):
        text(ctx, s, W / 2, 420 + j * 84, INK, align="center", face="Fredoka", size=66)
    k = ease_out(clamp((t - 0.6) / 0.5))
    line(ctx, [(820, 720), (880, 790), (1000, 650)], 22, MINT, k)
    text(ctx, "the right question", W / 2, 900, WHITE, a=k, align="center", face="Fredoka", size=54)


def ex_enemy(ctx, t, d):
    """e7: the people who love her sound like the enemy."""
    paper_bg(ctx, t, hexc("3A1E2A"), hexc("170C12"), 16)
    for j, (c, x) in enumerate(((CLAIRE, 560), (JOAN, 860))):
        fig(c, ctx, t, x, 920, 1.0, 1, "talk", mouth="open", brow="sad", talk=1.0)
    # a wall of static between them and her
    for k in range(40):
        y = 200 + k * 18
        line(ctx, [(1080, y), (1140, y + 6 * math.sin(t * 9 + k))], 4, GREY, 0.5)
    fig(ruth_char(2023), ctx, t, 1460, 920, 1.0, -1, "phone", mouth="flat", brow="down", glow=SKYB, prop="phone")


def ex_design(ctx, t, d):
    """e8: not weakness, the design: one voice every morning; the family feels like a threat."""
    paper_bg(ctx, t, hexc("231F33"), hexc("110F18"), 17)
    cx, cy = 700, 540
    phone_small(ctx, t, cx, cy, 2.8)
    for j in range(7):
        a = j * TAU / 7 + t * 0.2
        r = 280 + 40 * math.sin(t * 2 + j)
        bubble(ctx, cx + r * math.cos(a), cy + r * math.sin(a) * 0.8, 150, 56, hexc("D7CCF7"), -1, lw=4)
    text(ctx, "one voice,", 1360, 470, WHITE, align="center", face="Fredoka", size=64)
    text(ctx, "every morning", 1360, 550, hexc("D7CCF7"), align="center", face="Fredoka", size=64)
    k = ease_out(clamp((t - 1.0) / 0.5))
    text(ctx, "it's the design", 1360, 690, hexc("FFD98A"), a=k, align="center", face="Fredoka", size=56)


def ex_threat(ctx, t, d):
    """e8 b: hard questions start to feel like a threat."""
    paper_bg(ctx, t, hexc("2E1A1A"), hexc("150B0B"), 18)
    for j, s in enumerate(("\"Have you met him?\"", "\"Nothing pays 40%.\"", "\"He's not real.\"")):
        kk = pop(t, 0.2 + 0.6 * j, 0.3)
        ctx.save()
        ctx.translate(560 + j * 420, 380 + (j % 2) * 140)
        ctx.scale(kk, kk)
        bubble(ctx, 0, 0, 430, 120, WHITE, -1)
        text(ctx, s, 0, 16, INK, align="center", face="Fredoka", size=40)
        ctx.restore()
    k = ease_out(clamp((t - 2.0) / 0.5))
    text(ctx, "…start to feel like a threat", W / 2, 860, CORAL, a=k, align="center", face="Fredoka", size=60)


def ex_ftc_advice(ctx, t, d):
    """e9: the FTC: talk to someone you trust."""
    grad(ctx, hexc("F7EEDC"), hexc("E9D6B4"))
    for j, c in enumerate((CLAIRE, JOAN)):
        fig(c, ctx, t, 1180 + j * 300, 930, 1.0, -1, "talk" if j == 0 else "idle", mouth="smile", talk=0.6 if j == 0 else 0)
    fig(ruth_char(2023), ctx, t, 820, 930, 1.0, 1, "idle", mouth="flat", brow="sad")
    k = ease_out(clamp((t - 0.3) / 0.5))
    text(ctx, "\"Talk to someone you trust.\"", W / 2, 170, INK, a=k, align="center", face="Fredoka", size=72)
    src(ctx, "Source: FTC, What To Know About Romance Scams")


def ex_fees(ctx, t, d):
    """f6: to take money out, they're told to pay taxes and fees first."""
    paper_bg(ctx, t, hexc("2B2232"), hexc("15101A"), 19)
    items = [("TAX", "$96,000"), ("RELEASE FEE", "$40,000"), ("ACCOUNT FEE", "$12,500"), ("VERIFY", "$8,000")]
    for j, (a_, b_) in enumerate(items):
        kk = pop(t, 0.3 + 0.55 * j, 0.3)
        y = 860 - j * 150
        ctx.save()
        ctx.translate(W / 2, y)
        ctx.scale(kk, kk)
        rrect(ctx, -380, -60, 760, 120, 20)
        fillstroke(ctx, (CORAL, GOLD, ROSE, SKYB)[j], 7)
        text(ctx, a_, -330, 20, INK, face="Bebas Neue", size=64, bold=False)
        text(ctx, b_, 330, 20, INK, align="right", face="Bebas Neue", size=64, bold=False)
        ctx.restore()
    text(ctx, "\"Pay this first.\"", W / 2, 180, WHITE, align="center", face="Fredoka", size=64)
    src(ctx, "Illustrative amounts. Source: FBI IC3 2025 Annual Report")


def ex_vanish(ctx, t, d):
    """f7: they pay; the balance never moves; then the scammers may vanish."""
    rgba(ctx, hexc("0F1A2B"))
    ctx.paint()
    a = 1 - ease_in_out(clamp((t - 1.6) / 1.4))
    text(ctx, "$2,000,000", W / 2, 480, hexc("3DDC97"), a=max(0.0, a), align="center", face="Fredoka", size=150)
    text(ctx, "Withdrawal pending…", W / 2, 580, GREY, a=max(0.0, a), align="center", face="Fredoka", size=44)
    if t > 1.6:
        for k in range(60):
            rnd = random.Random(k)
            u = clamp((t - 1.6) / 1.6)
            x = W / 2 + rnd.uniform(-560, 560) + rnd.uniform(-1, 1) * 200 * u
            y = 450 + rnd.uniform(-60, 60) - 300 * u * rnd.uniform(0.3, 1)
            circle(ctx, x, y, 6)
            rgba(ctx, hexc("3DDC97"), 1 - u)
            ctx.fill()


def ex_house(ctx, t, d):
    """f8: she sold the house she'd lived in for thirty years."""
    grad(ctx, hexc("F2B880"), hexc("8C6E9E"))
    ctx.rectangle(0, 860, W, 220)
    rgba(ctx, hexc("4F7A55"))
    ctx.fill()
    # the house
    rrect(ctx, 640, 460, 640, 400, 10)
    fillstroke(ctx, hexc("F2E3C6"), 8)
    ctx.new_path()
    ctx.move_to(600, 470)
    ctx.line_to(960, 230)
    ctx.line_to(1320, 470)
    ctx.close_path()
    fillstroke(ctx, BRICK, 8)
    rrect(ctx, 900, 660, 120, 200, 8)
    fillstroke(ctx, WOOD, 6)
    for wx in (720, 1100):
        rrect(ctx, wx, 540, 120, 100, 8)
        fillstroke(ctx, hexc("9FD3F2"), 6)
    text(ctx, "30 YEARS", 960, 400, INK, align="center", face="Bebas Neue", size=70, bold=False)
    stamp(ctx, t, "SOLD", 1460, 720, 0.8, CORAL, 120)


def ex_second_wave(ctx, t, d):
    """g6: fake recovery services promise the money back, for one more fee."""
    paper_bg(ctx, t, hexc("1E2A3A"), hexc("0F1520"), 20)
    card(ctx, 760, 480, 820, 420, WHITE)
    text(ctx, "FUNDS RECOVERY UNIT", 760, 360, BLUE, align="center", face="Bebas Neue", size=74, bold=False)
    text(ctx, "\"We can get your", 760, 460, INK, align="center", face="Fredoka", size=50)
    text(ctx, "money back.\"", 760, 524, INK, align="center", face="Fredoka", size=50)
    stamp(ctx, t, "SMALL FEE", 760, 620, 0.9, CORAL, 70, 0.04)
    k = ease_out(clamp((t - 1.6) / 0.5))
    text(ctx, "2ND WAVE", 1480, 480, CORAL, a=k, align="center", face="Bebas Neue", size=150, bold=False)
    text(ctx, "fake recovery", 1480, 560, WHITE, a=k, align="center", face="Fredoka", size=46)
    src(ctx, "Illustrative. Source: FBI IC3 2025 Annual Report")


def ex_report(ctx, t, d):
    """h10b: report it at ic3.gov, and tell someone."""
    grad(ctx, hexc("F7EEDC"), hexc("E9D6B4"))
    card(ctx, W / 2, 420, 1100, 300, WHITE)
    text(ctx, "ic3.gov", W / 2, 460, BLUE, align="center", face="Fredoka", size=150)
    k = ease_out(clamp((t - 0.6) / 0.5))
    text(ctx, "report it · tell someone", W / 2, 720, INK, a=k, align="center", face="Fredoka", size=64)
    text(ctx, "FBI Internet Crime Complaint Center", W / 2, 800, GREY, a=k, align="center", face="Fredoka", size=36)


def ex_stop(ctx, t, d):
    """h10: someone you've never met teaching you to invest: stop, and call someone you have met."""
    paper_bg(ctx, t, hexc("2A2438"), hexc("120F1A"), 21)
    phone_small(ctx, t, 620, 520, 3.2)
    k = pop(t, 0.4, 0.35)
    ctx.save()
    ctx.translate(620, 520)
    ctx.scale(k, k)
    circle(ctx, 0, 0, 200)
    outline(ctx, 26, 1.0, CORAL)
    ctx.stroke()
    line(ctx, [(-140, 140), (140, -140)], 26, CORAL)
    ctx.restore()
    text(ctx, "Never met them?", 1300, 420, WHITE, align="center", face="Fredoka", size=64)
    text(ctx, "Don't let them teach", 1300, 510, WHITE, align="center", face="Fredoka", size=54)
    text(ctx, "you to invest.", 1300, 580, WHITE, align="center", face="Fredoka", size=54)
    kk = ease_out(clamp((t - 1.2) / 0.5))
    text(ctx, "Call someone you have met.", 1300, 720, hexc("9DF0C8"), a=kk, align="center", face="Fredoka", size=54)


def ex_thousands(ctx, t, d):
    """h9: Ruth isn't one woman; she's thousands of them."""
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    n = int(clamp(t / 2.4) * 160) + 1
    rnd = random.Random(3)
    for k in range(n):
        x = 120 + (k % 20) * 88
        y = 220 + (k // 20) * 96
        glowc(ctx, x, y - 40, 40, SKYB, 0.25)
        kit02.mini(ctx, x, y, 0.7, mix(hexc("9C8AC4"), GREY, rnd.random() * 0.5), t=t, seed=k, mouth=0)


def logo_card(ctx, t, d):
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    a = ease_out(clamp(t / 0.5))
    text(ctx, "SIPHON FILES", W / 2, H / 2 + 40, WHITE, a=a, align="center", face="Bebas Neue", size=170, bold=False)
    text(ctx, "where the money went", W / 2, H / 2 + 110, GREY, a=a, align="center", face="Fredoka", size=40)


def end_screen(ctx, t, d, variant=0):
    """20 s end screen in 4 shots (each a different picture); YouTube places its cards in the empty areas."""
    if variant == 0:
        living(ctx, t, d, 2026, "sun", 17, ruth=False, others=(), flat=True, lamp=False)
    elif variant == 1:
        grad(ctx, hexc("F2B880"), hexc("8C6E9E"))
        frame(ctx, W / 2, 470, 2.4, 0.02)
    elif variant == 2:
        rgba(ctx, hexc("0B0A10"))
        ctx.paint()
        phone_small(ctx, t, W / 2, 520, 3.0, glow=False, lit=False, rot=1.57)
    elif variant == 3:
        grad(ctx, hexc("2E2A5C"), hexc("0B0A10"))
        for j in range(3):
            heart(ctx, W / 2 + (j - 1) * 160, 560 + 12 * math.sin(t * 2 + j), 0.8, (CORAL, GOLD, MINT)[j])
    else:
        rgba(ctx, hexc("0B0A10"))
        ctx.paint()
    rgba(ctx, hexc("0B0A10"), 0.55 if variant < 2 else 0.0)
    ctx.paint()
    text(ctx, "SIPHON FILES", W / 2, 150, WHITE, align="center", face="Bebas Neue", size=110, bold=False)
    text(ctx, "Sources in the description", W / 2, 990, GREY, align="center", face="Fredoka", size=34)


def bank_scene(ctx, t, d, year=2022, close=False, speaker="banker"):
    """A bank counter (invented bank). The teller asks the right question."""
    ctx.save()
    if close:
        ctx.translate(W / 2, H / 2)
        ctx.scale(1.7, 1.7)
        ctx.translate(-760, -560)
    grad(ctx, hexc("E6EEF2"), hexc("C9D6DD"))
    for k in range(6):
        rrect(ctx, 120 + k * 300, 140, 220, 300, 10)
        fillstroke(ctx, hexc("F4F8FA"), 5)
    text(ctx, "HARBOR SAVINGS", 1500, 110, hexc("34495E"), align="center", face="Bebas Neue", size=60, bold=False)
    fig(BANKER, ctx, t, 1060, 880, 0.8, -1, "talk" if speaker == "banker" else "idle", mouth="flat",
        talk=1.0 if speaker == "banker" else 0.0, brow="up")
    rrect(ctx, 820, 640, 760, 300, 16)
    fillstroke(ctx, hexc("8A6E5A"), 8)
    rrect(ctx, 800, 620, 800, 40, 12)
    fillstroke(ctx, hexc("B89A82"), 7)
    rrect(ctx, 1000, 560, 120, 60, 6)
    fillstroke(ctx, WHITE, 5)
    text(ctx, "$186,000", 1060, 598, INK, align="center", face="Fredoka", size=22)
    fig(ruth_char(year), ctx, t, 620, 960, 0.8, 1, "idle", mouth="talk" if speaker == "ruth" else "flat",
        talk=1.0 if speaker == "ruth" else 0.0, brow="down" if speaker == "ruth" else None)
    ctx.restore()


def ex_years_phone(ctx, t, d):
    """o4: seven years of her life go into one phone."""
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    phone_small(ctx, t, W / 2, 600, 4.0)
    for j, y in enumerate(range(2019, 2026)):
        u = clamp((t - 0.25 * j) / 1.4)
        a = 2 * math.pi * j / 7
        r = 640 * (1 - ease_in_out(u))
        x = W / 2 + r * math.cos(a)
        yy = 600 + r * math.sin(a) * 0.6
        text(ctx, str(y), x, yy, WHITE, a=1 - u * 0.9, align="center", face="Bebas Neue", size=90, bold=False)


def ex_timeline(ctx, t, d):
    """o7: year by year, from the first message to the last dollar."""
    paper_bg(ctx, t, hexc("231F33"), hexc("110F18"), 22)
    k = ease_in_out(clamp(t / max(d - 0.5, 0.5)))
    x0, x1 = 200, 1720
    line(ctx, [(x0, 560), (x1, 560)], 8, GREY)
    line(ctx, [(x0, 560), (x0 + (x1 - x0) * k, 560)], 12, hexc("FFD98A"))
    for j, y in enumerate(range(2019, 2027)):
        x = x0 + j * (x1 - x0) / 7
        on = k * 7 >= j - 0.01
        circle(ctx, x, 560, 18)
        fillstroke(ctx, hexc("FFD98A") if on else GREY, 5)
        text(ctx, str(y), x, 640, WHITE if on else GREY, align="center", face="Bebas Neue", size=56, bold=False)
    bubble(ctx, x0 + 10, 420, 230, 90, WHITE, -1)
    text(ctx, "\"Hi Linda!\"", x0 + 10, 436, INK, align="center", face="Fredoka", size=34)
    text(ctx, "$0.00", x1 - 20, 440, CORAL, a=ease_out(clamp((t - 1.5) / 0.5)), align="center", face="Fredoka", size=64)


def ex_lens(ctx, t, d):
    """o7 b: at every step, what the FBI says is really happening."""
    paper_bg(ctx, t, hexc("1E2A3A"), hexc("0F1520"), 23)
    phone(ctx, 720, 560, 1.0, -0.04)
    with screen_clip(ctx, 720, 560, 1.0, -0.04):
        chat_ui(ctx, t, [("in", "Good morning, beautiful.", 0.0), ("in", "Thinking of you.", 0.0)])
    k = ease_in_out(clamp((t - 0.3) / 1.6))
    gx, gy = 760 + 520 * k, 460 + 80 * math.sin(k * 3)
    circle(ctx, gx, gy, 120)
    rgba(ctx, SKYB, 0.15)
    ctx.fill_preserve()
    outline(ctx, 14)
    ctx.stroke()
    line(ctx, [(gx + 85, gy + 85), (gx + 190, gy + 190)], 26, INK)
    kk = ease_out(clamp((t - 1.6) / 0.5))
    text(ctx, "what the FBI says", 1360, 300, WHITE, a=kk, align="center", face="Fredoka", size=54)
    text(ctx, "is really happening", 1360, 370, hexc("FFD98A"), a=kk, align="center", face="Fredoka", size=54)


def ex_ghost(ctx, t, d):
    """o3 b: a man asked her to. He never existed (his photo breaks into pixels)."""
    rgba(ctx, hexc("0B0A10"))
    ctx.paint()
    u = clamp((t - 0.9) / 1.8)
    rnd = random.Random(5)
    ctx.save()
    ctx.translate(W / 2, 520)
    if u <= 0:
        face_icon(ctx, 0, 0, 190, hexc("E0B48C"), hexc("3A2A20"), 1, seed=5)
    else:
        for k in range(260):
            a = rnd.uniform(0, TAU)
            r = 190 * math.sqrt(rnd.random())
            x, y = r * math.cos(a), r * math.sin(a)
            dx, dy = rnd.uniform(-1, 1), rnd.uniform(-1.2, 0.2)
            rrect(ctx, x + dx * 500 * u, y + dy * 400 * u, 22, 22, 3)
            rgba(ctx, hexc("E0B48C") if r < 150 else hexc("3A2A20"), 1 - u)
            ctx.fill()
    ctx.restore()
    text(ctx, "\"Daniel\"", W / 2, 840, WHITE, a=1 - u * 0.5, align="center", face="Fredoka", size=60)
