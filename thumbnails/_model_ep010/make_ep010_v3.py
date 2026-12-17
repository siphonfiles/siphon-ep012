"""Ep. 010 thumbnails v3: drawn in code with the episode's own puppets (faces visible), darker palette.
Usage: python3 thumbnails/make_ep010_v3.py -> thumbnails/ep010/v3/ep010_thumb_v3_{1..6}.png (1280x720)"""
import math, os, sys, traceback
import cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graphics", "motion"))
from toon import *  # noqa
from scenes_pb1 import BEN, GRACE, WORKER, GUARD  # noqa

OUT = os.path.join(HERE, "ep010", "v3")
MSG = "Hi David! Golf on Saturday?"
DEEP, PLUM = hx("241B4B"), hx("5B2A86")


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / 1920, 720 / 1080)
    return s, c


def big(c, lines, x, y, size, cols, align="left"):
    for i, (ln, col) in enumerate(zip(lines, cols)):
        text(c, ln, x, y + i * size * 1.02, size, col, 1, align, True, size * 0.12, INK)


def tag(c, label, x, y, w, size=76, col=RED):
    rrect(c, x, y, w, size * 1.75, 30)
    fill_line(c, col, 8)
    text(c, label, x + w / 2, y + size * 1.22, size, WHITE)


def bars(c, x0, x1, step=150, col=hx("9A97B8"), lw=22):
    k = x0
    while k <= x1:
        c.move_to(k, -20); c.line_to(k, 1100)
        k += step
    rgb(c, col); c.set_line_width(lw + 10); rgb(c, INK); c.stroke_preserve()
    rgb(c, col); c.set_line_width(lw); c.stroke()


def msg_phone(c, x, y, s, ang, head="+1 (555) 0192"):
    phone(c, x, y, s, 0.3, chat_screen([(0, "in", MSG)], 5, head, GREY, False), ang)


def big_screen(ctx, w, h):
    rgb(ctx, hx("EAF4FF")); ctx.rectangle(0, 0, w, h); ctx.fill()
    rgb(ctx, hx("9AA0B8")); ctx.rectangle(0, 0, w, 78); ctx.fill()
    text(ctx, "Unknown number", 18, 52, 30, WHITE, 1, "left", True)
    rrect(ctx, 14, 110, w - 28, 250, 30); fill_line(ctx, WHITE)
    for i, ln in enumerate(["Hi David!", "Golf on", "Saturday?"]):
        text(ctx, ln, 34, 180 + i * 70, 54, INK, 1, "left", True)


def v1():   # Ben shocked + the message, dark purple
    s, c = surface()
    sky(c, DEEP, PLUM)
    msg_phone(c, 1490, 560, 1.4, 7)
    BEN.draw(c, dict(x=1040, ground=1230, scale=1.45, mouth="o", mouth_open=1.0, brow_up=1, look=(1, -0.2), sweat=1,
                     rh=(120, -40), lh=(-110, -30)), 0.4)
    big(c, ["DON'T", "REPLY."], 70, 250, 200, [YELLOW, WHITE])
    tag(c, "$7.2B SCAM", 70, 600, 620)
    return s


def v2():   # split: Ben happy at home / worker behind bars with guard
    s, c = surface()
    c.save(); c.rectangle(-10, -10, 970, 1100); c.clip(); sky(c, hx("FFC971"), hx("FF9F68")); c.restore()
    c.save(); c.rectangle(960, -10, 970, 1100); c.clip(); sky(c, hx("1D1A3A"), hx("3A3560")); c.restore()
    BEN.draw(c, dict(x=330, ground=1180, scale=1.35, mouth="smile", mouth_open=0.7, look=(1, 0.1), rh=(120, -20)), 0.3)
    phone(c, 770, 700, 0.95, 0.3, big_screen, -8)
    GUARD.draw(c, dict(x=1720, ground=1160, scale=1.1, mouth="frown", brow=-1, look=(-1, 0.2)), 0.5)
    WORKER.draw(c, dict(x=1380, ground=1180, scale=1.35, mouth="frown", mouth_open=0.2, brow=-1, look=(-0.8, 0.3), sweat=1), 0.6)
    bars(c, 1010, 1900)
    c.move_to(960, -10); c.line_to(960, 1100); rgb(c, INK); c.set_line_width(14); c.stroke()
    text(c, "WHO'S REALLY", 960, 150, 124, WHITE, 1, "center", True, 15, INK)
    text(c, "TEXTING YOU?", 960, 285, 124, YELLOW, 1, "center", True, 15, INK)
    tag(c, "$7.2B SCAM", 660, 880, 600, 72)
    return s


def v3():   # Grace (the fake persona) in front, worker behind bars behind her
    s, c = surface()
    sky(c, hx("1D1A3A"), hx("3A3560"))
    WORKER.draw(c, dict(x=1500, ground=1150, scale=1.3, mouth="frown", brow=-1, look=(-0.7, 0.2), sweat=1), 0.6)
    bars(c, 1150, 1900, 140)
    c.save(); c.rectangle(-10, -10, 1090, 1100); c.clip(); sky(c, hx("FF8FB8"), hx("FFC2D1")); c.restore()
    c.move_to(1080, -10); c.line_to(1080, 1100); rgb(c, INK); c.set_line_width(14); c.stroke()
    GRACE.draw(c, dict(x=800, ground=1200, scale=1.45, mouth="smile", mouth_open=0.6, look=(-0.3, 0), wave=1, rh=(120, -130)), 0.3)
    big(c, ["\"GRACE\"", "ISN'T REAL."], 60, 210, 150, [WHITE, YELLOW])
    tag(c, "PIG BUTCHERING", 60, 860, 760, 70)
    return s


def v4():   # giant Ben face, close
    s, c = surface()
    sky(c, hx("3A1C71"), hx("D76D77"))
    BEN.draw(c, dict(x=1380, ground=1750, scale=2.7, mouth="o", mouth_open=1.0, brow_up=1, look=(-1, 0.3), sweat=1), 0.4)
    msg_phone(c, 560, 700, 1.05, -9)
    big(c, ["DON'T REPLY."], 60, 170, 170, [YELLOW])
    tag(c, "$7.2B SCAM", 60, 860, 600, 72)
    return s


def v5():   # the fake fortune
    s, c = surface()
    sky(c, DEEP, hx("0F4C5C"))
    laptop(c, 1330, 900, 1.3, 2.0, trade_screen(2.0, lambda tt: 1200000, vip=1.0))
    BEN.draw(c, dict(x=560, ground=1230, scale=1.45, mouth="smile", mouth_open=1.0, brow_up=1, look=(1, 0),
                     rh=(130, -150), lh=(-130, -150)), 0.3)
    stamp(c, 1330, 560, 1.7, 5.0, 0.0, "FAKE", RED, -12)
    text(c, "HE THOUGHT HE WAS RICH.", 960, 140, 112, YELLOW, 1, "center", True, 14, INK)
    tag(c, "$7.2B SCAM", 660, 900, 600, 68)
    return s


def v6():   # Ben vs the worker, phone between them
    s, c = surface()
    sky(c, DEEP, PLUM)
    WORKER.draw(c, dict(x=1560, ground=1210, scale=1.4, mouth="frown", brow=-1, look=(-1, 0.1), sweat=1), 0.6)
    bars(c, 1240, 1900, 130)
    BEN.draw(c, dict(x=330, ground=1210, scale=1.4, mouth="o", mouth_open=0.9, brow_up=1, look=(1, 0), sweat=1), 0.4)
    msg_phone(c, 930, 640, 1.05, 3)
    text(c, "DON'T REPLY.", 960, 170, 170, YELLOW, 1, "center", True, 20, INK)
    tag(c, "$7.2B SCAM", 660, 900, 600, 68)
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, fn in enumerate((v1, v2, v3, v4, v5, v6), 1):
        try:
            fn().write_to_png(os.path.join(OUT, f"ep010_thumb_v3_{i}.png"))
            print("ok", i)
        except Exception:
            print("FAIL", i); traceback.print_exc()
    try:
        from PIL import Image
        Image.open(os.path.join(OUT, "ep010_thumb_v3_2.png")).convert("RGB").save(
            os.path.join(HERE, "ep010", "ep010_thumbnail_FINAL.jpg"), quality=93)
        print("FINAL ok")
    except Exception:
        traceback.print_exc()
