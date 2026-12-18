"""Ep. 012 documentary scenes (romance scam): phone chats, the fake trading app, year cards, the final figures.
Every chat and app here is invented (Chatly, VaultEdge); each screen carries the ILLUSTRATIVE tag.
Each function takes v (a layout variant) so no design repeats in the episode.
"""
import math
import random

import cairo

from engine import (W, H, AMBER, INK, GREY, DIM, RED, GREEN, BG, HEAD, MONO, SERIF,
                    rgba, text, rrect, fade_io, prog, ease_out, ease_in_out, wrap, clamp, text_width)

BLUE = (0.36, 0.56, 0.98)
SCREEN = (0.075, 0.07, 0.085)
BUBBLE_IN = (0.18, 0.16, 0.20)
TAG = "ILLUSTRATIVE"
import os as _os
_IMGD = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "illustrations", "ep012", "img")
_PHOTOS = {}


def _photo(name):
    """A generated (fictional) photo shown on the phone, cached as a cairo surface; None if missing."""
    if name not in _PHOTOS:
        f = _os.path.join(_IMGD, name + ".png")
        _PHOTOS[name] = cairo.ImageSurface.create_from_png(f) if _os.path.exists(f) else None
    return _PHOTOS[name]


def _draw_photo(ctx, name, x, y, w, h, a, radius=24, circle=False):
    s = _photo(name)
    if s is None:
        return False
    sw, sh = s.get_width(), s.get_height()
    k = max(w / sw, h / sh)
    ctx.save()
    if circle:
        ctx.arc(x + w / 2, y + h / 2, w / 2, 0, 2 * math.pi)
    else:
        rrect(ctx, x, y, w, h, radius)
    ctx.clip()
    ctx.translate(x + (w - sw * k) / 2, y + (h - sh * k) / 2)
    ctx.scale(k, k)
    ctx.set_source_surface(s, 0, 0)
    ctx.paint_with_alpha(a)
    ctx.restore()
    return True

# phone position / tilt / backdrop per variant: (centre x, tilt degrees, glow side)
_PHONE = [(W / 2, 0.0, 0), (640, -3.0, 1), (1280, 3.0, -1), (W / 2, 2.0, 1), (700, 0.0, -1), (1220, -2.0, 1),
          (W / 2, -2.5, -1), (820, 2.5, 1), (1100, -1.5, -1), (W / 2, 1.0, 1), (600, 1.5, 1), (1320, -1.0, -1),
          (900, -3.5, 1), (1020, 3.5, -1), (760, 0.5, 1), (1160, 0.5, -1), (W / 2, -1.0, 1), (680, 2.0, -1),
          (1240, -2.5, 1), (980, 1.8, -1)]
PW, PH = 560, 1000


def _bokeh(ctx, a, seed, side):
    rnd = random.Random(seed)
    for _ in range(18):
        x = rnd.uniform(0, W)
        y = rnd.uniform(0, H)
        r = rnd.uniform(30, 120)
        warm = rnd.random() < 0.5
        c = AMBER if warm else BLUE
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, c[0], c[1], c[2], 0.07 * a)
        g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
        ctx.set_source(g)
        ctx.paint()
    x = W / 2 + side * 520
    g = cairo.RadialGradient(x, H / 2, 40, x, H / 2, 900)
    g.add_color_stop_rgba(0, BLUE[0], BLUE[1], BLUE[2], 0.10 * a)
    g.add_color_stop_rgba(1, BLUE[0], BLUE[1], BLUE[2], 0)
    ctx.set_source(g)
    ctx.paint()


def _phone_open(ctx, t, d, v):
    """Draw the phone body and set the transform so (0,0)-(PW,PH) is the screen. Returns alpha."""
    a = fade_io(t, d, 0.3, 0.3)
    cx, tilt, side = _PHONE[v % len(_PHONE)]
    _bokeh(ctx, a, 1200 + v, side)
    rise = (1 - ease_out(prog(t, 0, 0.6))) * 40
    ctx.save()
    ctx.translate(cx, H / 2 + 30 + rise)
    ctx.rotate(math.radians(tilt + 0.4 * math.sin(t * 0.7)))
    ctx.translate(-PW / 2, -PH / 2)
    # shadow + body
    rgba(ctx, (0, 0, 0), 0.45 * a)
    rrect(ctx, 14, 22, PW, PH, 60)
    ctx.fill()
    rgba(ctx, (0.12, 0.11, 0.13), a)
    rrect(ctx, -16, -16, PW + 32, PH + 32, 70)
    ctx.fill()
    rgba(ctx, SCREEN, a)
    rrect(ctx, 0, 0, PW, PH, 54)
    ctx.fill()
    rgba(ctx, (0, 0, 0), a)
    rrect(ctx, PW / 2 - 70, 14, 140, 34, 17)
    ctx.fill()
    return a


def _phone_close(ctx, a):
    rgba(ctx, GREY, a * 0.8)
    text(ctx, TAG, PW / 2, PH - 26, GREY, a * 0.8, align="center", face=MONO, size=18, bold=False, tracking=4)
    ctx.restore()


def _header(ctx, a, name, sub=None, initial=None, col=AMBER):
    rgba(ctx, (0.11, 0.10, 0.12), a)
    ctx.rectangle(0, 60, PW, 110)
    ctx.fill()
    if not (name == "Daniel" and _draw_photo(ctx, "daniel_profile_sq", 38, 83, 64, 64, a, circle=True)):
        rgba(ctx, col, a)
        ctx.arc(70, 115, 32, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, initial or name[:1], 70, 128, BG, a, align="center", size=34)
    text(ctx, name, 120, 112, INK, a, size=40)
    if sub:
        text(ctx, sub, 120, 150, GREY, a, face=MONO, size=22, bold=False)


def _bubble(ctx, y, msg, mine, a, q, size=36, col=None):
    lines = wrap(ctx, msg, 410, HEAD, size, False)
    lh = size * 1.3
    bw = max(text_width(ctx, ln, HEAD, size, False) for ln in lines) + 44
    bh = len(lines) * lh + 30
    bx = PW - 26 - bw if mine else 26
    dy = (1 - q) * 18
    rgba(ctx, col or (AMBER if mine else BUBBLE_IN), a * q)
    rrect(ctx, bx, y + dy, bw, bh, 22)
    ctx.fill()
    for i, ln in enumerate(lines):
        text(ctx, ln, bx + 22, y + dy + 15 + (i + 0.8) * lh, BG if mine else INK, a * q, size=size, bold=False)
    return bh


def _typing(ctx, y, a, t):
    rgba(ctx, BUBBLE_IN, a)
    rrect(ctx, 26, y, 96, 50, 22)
    ctx.fill()
    for k in range(3):
        b = 0.4 + 0.6 * abs(math.sin(t * 5 + k * 0.8))
        rgba(ctx, GREY, a * b)
        ctx.arc(52 + k * 22, y + 25, 6, 0, 2 * math.pi)
        ctx.fill()


def phone_chat(ctx, t, d, messages, name="Daniel", sub="Chatly · online", initial=None, v=0, stamp=None,
               red_last=False):
    """A chat on an invented app. messages: [(at, mine, text)]; an incoming message shows a typing bubble first."""
    a = _phone_open(ctx, t, d, v)
    _header(ctx, a, name, sub, initial)
    if stamp:
        text(ctx, stamp, PW / 2, 214, GREY, a, align="center", face=MONO, size=20, bold=False, tracking=3)
    y = 250
    for i, (at, mine, msg) in enumerate(messages):
        if not mine and at - 0.7 < t < at:
            _typing(ctx, y, a, t)
        q = ease_out(prog(t, at, 0.35))
        if q <= 0:
            break
        col = RED if (red_last and i == len(messages) - 1) else None
        y += _bubble(ctx, y, msg, mine, a, q, col=col) + 22
    _phone_close(ctx, a)


def _chart(ctx, x, y, w, h, a, q, up=True, col=None, seed=3):
    rnd = random.Random(seed)
    pts = []
    v = 0.15
    n = 40
    for i in range(n):
        v += (0.022 if up else -0.02) + rnd.uniform(-0.03, 0.03)
        pts.append(clamp(v, 0.02, 0.98))
    m = max(1, int(n * q))
    rgba(ctx, col or GREEN, a)
    ctx.set_line_width(4)
    for i in range(m):
        px = x + w * i / (n - 1)
        py = y + h - h * pts[i]
        ctx.line_to(px, py) if i else ctx.move_to(px, py)
    ctx.stroke()


def app_screen(ctx, t, d, kind, v=0, value=None, sub=None):
    """VaultEdge, the invented trading app. kind: balance | loan | withdraw | zero."""
    a = _phone_open(ctx, t, d, v)
    rgba(ctx, (0.10, 0.12, 0.11), a)
    ctx.rectangle(0, 60, PW, 90)
    ctx.fill()
    text(ctx, "VaultEdge", 36, 118, GREEN, a, size=36)
    text(ctx, "INVEST", PW - 36, 118, GREY, a, align="right", face=MONO, size=20, bold=False, tracking=3)
    q = ease_out(prog(t, 0.2, 1.4))
    if kind in ("balance", "loan"):
        text(ctx, "ACCOUNT BALANCE", 40, 230, GREY, a, face=MONO, size=20, bold=False, tracking=3)
        val = value * (0.6 + 0.4 * q)
        text(ctx, f"${val:,.0f}", 40, 310, INK, a, face=MONO, size=62)
        text(ctx, sub or "+40.2% this month", 40, 356, GREEN, a, face=MONO, size=24, bold=False)
        _chart(ctx, 40, 400, PW - 80, 260, a, q, True, seed=v + 3)
        if kind == "loan":
            p = ease_out(prog(t, 1.4, 0.5))
            rgba(ctx, AMBER, a * p)
            rrect(ctx, 30, 720 + (1 - p) * 30, PW - 60, 190, 26)
            ctx.fill()
            text(ctx, "LOAN AVAILABLE", 60, 780 + (1 - p) * 30, BG, a * p, face=MONO, size=22, tracking=3)
            text(ctx, "$50,000", 60, 850 + (1 - p) * 30, BG, a * p, face=MONO, size=56)
            text(ctx, "Invest more today", 60, 892 + (1 - p) * 30, BG, a * p, size=24, bold=False)
    elif kind == "withdraw":
        text(ctx, "WITHDRAW", 40, 230, GREY, a, face=MONO, size=20, bold=False, tracking=3)
        text(ctx, "$2,000,000", 40, 310, INK, a, face=MONO, size=62)
        p = ease_out(prog(t, 1.0, 0.4))
        rgba(ctx, (0.2, 0.08, 0.09), a * p)
        rrect(ctx, 30, 380, PW - 60, 420, 26)
        ctx.fill()
        rgba(ctx, RED, a * p)
        ctx.set_line_width(3)
        rrect(ctx, 30, 380, PW - 60, 420, 26)
        ctx.stroke()
        text(ctx, "WITHDRAWAL PENDING", PW / 2, 450, RED, a * p, align="center", face=MONO, size=26, tracking=3)
        for i, ln in enumerate(("Pay 20% tax first", "to release your funds:")):
            text(ctx, ln, PW / 2, 520 + i * 44, INK, a * p, align="center", size=30, bold=False)
        text(ctx, "$96,000", PW / 2, 680, INK, a * ease_out(prog(t, 1.6, 0.4)), align="center", face=MONO, size=72)
        text(ctx, "Pay now", PW / 2, 760, GREY, a * p, align="center", face=MONO, size=22, bold=False)
    else:   # zero
        text(ctx, "ACCOUNT BALANCE", PW / 2, 360, GREY, a, align="center", face=MONO, size=22, bold=False, tracking=3)
        start = value or 0
        val = start * (1 - ease_in_out(prog(t, 0.3, 1.4)))
        text(ctx, f"${val:,.2f}", PW / 2, 480, RED if val < 1 else INK, a, align="center", face=MONO, size=72)
        _chart(ctx, 40, 560, PW - 80, 200, a * 0.6, 1.0, False, col=RED, seed=v + 9)
        dark = prog(t, d - 1.4, 1.0) if sub == "dark" else 0
        if dark:
            rgba(ctx, (0, 0, 0), a * dark * 0.95)
            rrect(ctx, 0, 0, PW, PH, 54)
            ctx.fill()
    _phone_close(ctx, a)


def video_call(ctx, t, d, v=0):
    """A video call where the other side's camera never turns on."""
    a = _phone_open(ctx, t, d, v)
    rgba(ctx, (0.02, 0.02, 0.03), a)
    rrect(ctx, 0, 0, PW, PH, 54)
    ctx.fill()
    text(ctx, "Daniel", PW / 2, 200, INK, a, align="center", size=40)
    text(ctx, "camera off", PW / 2, 244, GREY, a, align="center", face=MONO, size=22, bold=False, tracking=3)
    if not _draw_photo(ctx, "daniel_profile_sq", PW / 2 - 120, 320, 240, 240, a * 0.85, circle=True):
        for r in range(120, 0, -12):
            rgba(ctx, GREY, a * 0.05)
            ctx.arc(PW / 2, 440, r, 0, 2 * math.pi)
            ctx.fill()
    rgba(ctx, GREY, a * 0.6)
    ctx.set_line_width(5)
    ctx.move_to(PW / 2 - 60, 380)
    ctx.line_to(PW / 2 + 60, 500)
    ctx.stroke()
    q = ease_out(prog(t, 1.0, 0.4))
    _bubble(ctx, 640, "Camera's broken. Bad signal out here on the rig.", False, a, q)
    rgba(ctx, RED, a)
    ctx.arc(PW / 2, PH - 120, 40, 0, 2 * math.pi)
    ctx.fill()
    _phone_close(ctx, a)


def photo_message(ctx, t, d, v=0):
    """A chat photo: the generated (fictional) Daniel on an oil rig, with the promise under it."""
    a = _phone_open(ctx, t, d, v)
    _header(ctx, a, "Daniel", "Chatly · online")
    q = ease_out(prog(t, 0.3, 0.5))
    x0, y0, w, h = 40, 220, PW - 80, 420
    if not _draw_photo(ctx, "daniel_rig_photo_4x3", x0, y0, w, h, a * q):
        rgba(ctx, (0.3, 0.3, 0.35), a * q)
        rrect(ctx, x0, y0, w, h, 24)
        ctx.fill()
    _bubble(ctx, 680, "Two more months on the rig, then I'm yours.", False, a, ease_out(prog(t, 1.4, 0.4)))
    _phone_close(ctx, a)


def notice_screen(ctx, t, d, title, lines, v=0, col=None, sender=None):
    """A system notice on the phone (message not delivered / a 'recovery' offer)."""
    a = _phone_open(ctx, t, d, v)
    if sender:
        _header(ctx, a, sender, "new message", initial="!", col=col or BLUE)
    q = ease_out(prog(t, 0.4, 0.5))
    c = col or GREY
    y0 = 330
    rgba(ctx, (0.13, 0.12, 0.14), a * q)
    rrect(ctx, 30, y0, PW - 60, 380, 28)
    ctx.fill()
    rgba(ctx, c, a * q)
    ctx.set_line_width(3)
    rrect(ctx, 30, y0, PW - 60, 380, 28)
    ctx.stroke()
    for i, ln in enumerate(wrap(ctx, title, PW - 120, MONO, 26)):
        text(ctx, ln, PW / 2, y0 + 70 + i * 38, c, a * q, align="center", face=MONO, size=26, tracking=2)
    yy = y0 + 170
    for ln in lines:
        for s in wrap(ctx, ln, PW - 120, HEAD, 30, False):
            text(ctx, s, PW / 2, yy, INK, a * q, align="center", size=30, bold=False)
            yy += 44
    _phone_close(ctx, a)


def missed_calls(ctx, t, d, n=11, who="Claire", v=0):
    """A lock screen filling with missed calls."""
    a = _phone_open(ctx, t, d, v)
    text(ctx, "9:47", PW / 2, 220, INK, a, align="center", face=MONO, size=96)
    for i in range(n):
        q = ease_out(prog(t, 0.2 + i * 0.22, 0.25))
        if q <= 0:
            break
        y = 300 + i * 56
        if y > PH - 120:
            break
        rgba(ctx, (0.16, 0.14, 0.17), a * q)
        rrect(ctx, 30, y, PW - 60, 46, 16)
        ctx.fill()
        text(ctx, f"Missed call · {who}", 56, y + 32, INK, a * q, size=24, bold=False)
    _phone_close(ctx, a)


# ---------------------------------------------------------------- cards
_AGE = {2019: 61, 2020: 62, 2021: 63, 2022: 64, 2023: 65, 2024: 66, 2025: 67, 2026: 68}


def year_card(ctx, t, d, year, title, prev=None, v=0):
    """The year rolls over from the last one; her age and the chapter word under it."""
    a = fade_io(t, d, 0.2, 0.3)
    q = ease_in_out(prog(t, 0.1, 0.7))
    y = H / 2 + 60
    font_sz = 260
    if prev:
        text(ctx, str(prev), W / 2, y - q * 160, GREY, a * (1 - q), align="center", face=MONO, size=font_sz)
    text(ctx, str(year), W / 2, y + (1 - q) * 160, INK, a * q, align="center", face=MONO, size=font_sz)
    p = ease_out(prog(t, 0.7, 0.5))
    rgba(ctx, AMBER, a * p)
    ctx.rectangle(W / 2 - 60, y + 60, 120, 3)
    ctx.fill()
    text(ctx, title, W / 2, y + 140, AMBER, a * p, align="center", size=56, tracking=10)
    text(ctx, f"RUTH · {_AGE[year]}", W / 2, y + 200, GREY, a * p, align="center", face=MONO, size=26,
         bold=False, tracking=6)


def badge(ctx, t, d, year):
    """Small year badge over the story pictures (outside the camera move)."""
    a = fade_io(t, d, 0.25, 0.25)
    rgba(ctx, (0, 0, 0), 0.45 * a)
    rrect(ctx, 64, 52, 250, 112, 14)
    ctx.fill()
    text(ctx, str(year), 92, 112, INK, a, face=MONO, size=48)
    text(ctx, f"RUTH · {_AGE[year]}", 92, 146, AMBER, a, face=MONO, size=26, bold=False, tracking=3)


def title_ep(ctx, t, d):
    a = fade_io(t, d, 0.6, 0.4)
    p = ease_out(prog(t, 0.2, 1.2))
    text(ctx, "SIPHON FILES", W / 2, 400, GREY, a * p, align="center", face=MONO, size=26, bold=False, tracking=10)
    text(ctx, "THE MAN WHO", W / 2, 540, INK, a * p, align="center", size=120, tracking=6)
    text(ctx, "NEVER EXISTED", W / 2, 680, AMBER, a * ease_out(prog(t, 0.8, 1.0)), align="center", size=120,
         tracking=6)


def composite_note(ctx, t, d):
    a = fade_io(t, d, 0.4, 0.4)
    rgba(ctx, (0, 0, 0))
    ctx.paint()
    for i, ln in enumerate(("A composite story.", "Every step follows scams", "reported to the FBI and the FTC.")):
        q = ease_out(prog(t, 0.2 + i * 0.5, 0.5))
        text(ctx, ln, W / 2, 470 + i * 86, INK if i == 0 else GREY, a * q, align="center", face=SERIF, size=58,
             italic=i == 0, bold=False)


def figure_card(ctx, t, d, value, lead, tail, source, v=0, count_for=2.2):
    """Black card: a large exact figure counting up, a line before and after."""
    a = fade_io(t, d, 0.4, 0.4)
    rgba(ctx, (0, 0, 0))
    ctx.paint()
    q = ease_out(prog(t, 0.3, count_for))
    s = f"${value * q:,.0f}"
    yc = H / 2 + (0 if v == 0 else -40)
    text(ctx, lead, W / 2, yc - 150, GREY, a, align="center", face=SERIF, size=46, italic=True, bold=False)
    text(ctx, s, W / 2, yc + 40, RED if v == 0 else AMBER, a, align="center", face=MONO, size=150 if v == 0 else 170)
    p = ease_out(prog(t, count_for, 0.6))
    text(ctx, tail, W / 2, yc + 150, INK, a * p, align="center", face=SERIF, size=46, italic=True, bold=False)
    text(ctx, source, W / 2, H - 90, GREY, a * p, align="center", face=MONO, size=22, bold=False, tracking=4)


def flow_steps(ctx, t, d, steps, title, source=None):
    """Boxes left to right with arrows; the last one glows (where nobody else can see)."""
    a = fade_io(t, d)
    n = len(steps)
    w, gap = 360, 110
    x0 = W / 2 - (n * w + (n - 1) * gap) / 2
    text(ctx, title, W / 2, 300, GREY, a, align="center", face=MONO, size=28, bold=False, tracking=6)
    for i, s in enumerate(steps):
        q = ease_out(prog(t, 0.3 + i * 0.7, 0.4))
        x = x0 + i * (w + gap)
        last = i == n - 1
        rgba(ctx, AMBER if last else DIM, a * q)
        rrect(ctx, x, 440, w, 200, 22)
        ctx.fill()
        for j, ln in enumerate(wrap(ctx, s, w - 50, HEAD, 42)):
            text(ctx, ln, x + w / 2, 520 + j * 52, BG if last else INK, a * q, align="center", size=42)
        if i < n - 1:
            p = ease_out(prog(t, 0.6 + i * 0.7, 0.4))
            rgba(ctx, GREY, a * p)
            ctx.set_line_width(4)
            ctx.move_to(x + w + 18, 540)
            ctx.line_to(x + w + 18 + (gap - 36) * p, 540)
            ctx.stroke()
    if source:
        text(ctx, source, W / 2, H - 90, GREY, a, align="center", face=MONO, size=22, bold=False, tracking=4)


def red_flags(ctx, t, d, title, items, source=None, v=0):
    """Numbered red flags appearing one by one."""
    a = fade_io(t, d)
    x = 260 if v == 0 else 640
    text(ctx, title, x, 280, AMBER, a, face=MONO, size=30, tracking=6)
    for i, (at, s) in enumerate(items):
        q = ease_out(prog(t, at, 0.4))
        y = 400 + i * 130
        rgba(ctx, RED, a * q)
        rrect(ctx, x, y - 52, 70, 70, 12)
        ctx.fill()
        text(ctx, str(i + 1), x + 35, y + 4, INK, a * q, align="center", face=MONO, size=40)
        text(ctx, s, x + 110 + (1 - q) * 20, y + 4, INK, a * q, size=62)
    if source:
        text(ctx, source, W - 90, H - 70, GREY, a, align="right", face=MONO, size=22, bold=False, tracking=4)


def money_drain(ctx, t, d, source=None):
    """Her account on the left; every transfer leaves for wallets they control; the screen keeps a picture."""
    a = fade_io(t, d)
    lx, rx, y = 380, 1540, 540
    rgba(ctx, DIM, a)
    rrect(ctx, lx - 200, y - 130, 400, 260, 24)
    ctx.fill()
    text(ctx, "HER SAVINGS", lx, y - 60, GREY, a, align="center", face=MONO, size=24, bold=False, tracking=4)
    left = 1 - ease_in_out(prog(t, 0.4, d - 1.2))
    text(ctx, f"${186000 * left:,.0f}", lx, y + 30, INK, a, align="center", face=MONO, size=56)
    rgba(ctx, (0.2, 0.08, 0.09), a)
    rrect(ctx, rx - 220, y - 130, 440, 260, 24)
    ctx.fill()
    text(ctx, "WALLETS THEY CONTROL", rx, y - 60, RED, a, align="center", face=MONO, size=22, tracking=4)
    text(ctx, "?", rx, y + 50, RED, a, align="center", face=MONO, size=96)
    rnd = random.Random(5)
    for k in range(14):
        st = 0.4 + k * 0.28
        u = prog(t, st, 0.9)
        if 0 < u < 1:
            x = lx + 210 + (rx - lx - 440) * ease_in_out(u)
            yy = y + rnd.uniform(-60, 60) - math.sin(u * math.pi) * 60
            rgba(ctx, AMBER, a * (1 - abs(u - 0.5)))
            ctx.arc(x, yy, 10, 0, 2 * math.pi)
            ctx.fill()
    text(ctx, "ON HER SCREEN: A PICTURE OF MONEY", W / 2, 860, GREY, a * prog(t, 2.0, 0.5), align="center",
         face=MONO, size=26, bold=False, tracking=5)
    if source:
        text(ctx, source, W - 90, H - 70, GREY, a, align="right", face=MONO, size=22, bold=False, tracking=4)


def loan_spiral(ctx, t, d, source=None):
    """Savings empty -> the app offers a loan -> she invests more -> round again."""
    a = fade_io(t, d)
    cx, cy = W / 2, H / 2 + 20
    spots = [(cx, cy - 280), (cx + 520, cy + 170), (cx - 520, cy + 170)]
    labels = ("SAVINGS RUN OUT", "THE APP OFFERS A LOAN", "SHE INVESTS MORE")
    rgba(ctx, GREY, a * 0.5)
    ctx.set_line_width(3)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(1.0, 0.55)
    spin = t * 0.9
    ctx.arc(0, 0, 520, spin, spin + 4.8)
    ctx.restore()
    ctx.stroke()
    for i, (s, (x, y)) in enumerate(zip(labels, spots)):
        q = ease_out(prog(t, 0.3 + i * 0.7, 0.4))
        rgba(ctx, AMBER if i == 1 else DIM, a * q)
        rrect(ctx, x - 270, y - 70, 540, 140, 22)
        ctx.fill()
        text(ctx, s, x, y + 14, BG if i == 1 else INK, a * q, align="center", size=46)
    if source:
        text(ctx, source, W - 90, H - 70, GREY, a, align="right", face=MONO, size=22, bold=False, tracking=4)


def fee_stairs(ctx, t, d, source=None):
    """Each fee is one more step; the money at the top never comes down."""
    a = fade_io(t, d)
    steps = ("RELEASE FEE", "TAX · 20%", "ANOTHER FEE", "?")
    for i, s in enumerate(steps):
        q = ease_out(prog(t, 0.3 + i * 0.7, 0.4))
        x = 300 + i * 340
        y = 820 - i * 150
        rgba(ctx, RED if i == 3 else DIM, a * q)
        ctx.rectangle(x, y, 320, 820 - y + 140)
        ctx.fill()
        text(ctx, s, x + 160, y + 60, INK, a * q, align="center", face=MONO, size=28, tracking=3)
    text(ctx, "YOUR MONEY", 1640, 200, AMBER, a, align="right", face=MONO, size=30, tracking=6)
    if source:
        text(ctx, source, W - 90, H - 70, GREY, a, align="right", face=MONO, size=22, bold=False, tracking=4)


def balance_frozen(ctx, t, d, source=None):
    """The balance stays put while fee after fee is paid; then the account is gone."""
    a = fade_io(t, d)
    text(ctx, "$2,000,000", W / 2, 470, INK, a * (1 - prog(t, d - 1.6, 0.8)), align="center", face=MONO, size=150)
    for i, s in enumerate(("FEE PAID", "TAX PAID", "FEE PAID")):
        q = ease_out(prog(t, 0.3 + i * 0.6, 0.3))
        text(ctx, s, 560 + i * 400, 640, GREY, a * q, align="center", face=MONO, size=30, tracking=4)
    text(ctx, "ACCOUNT CLOSED", W / 2, 470, RED, a * ease_out(prog(t, d - 1.2, 0.5)), align="center", face=MONO,
         size=96, tracking=6)
    if source:
        text(ctx, source, W - 90, H - 70, GREY, a, align="right", face=MONO, size=22, bold=False, tracking=4)


def report_card(ctx, t, d):
    """Where to report: ic3.gov, and tell someone."""
    a = fade_io(t, d)
    p = ease_out(prog(t, 0.3, 0.6))
    text(ctx, "IF IT HAPPENED TO YOU OR SOMEONE YOU LOVE", W / 2, 360, GREY, a, align="center", face=MONO, size=28,
         bold=False, tracking=6)
    text(ctx, "ic3.gov", W / 2, 560, AMBER, a * p, align="center", face=MONO, size=170)
    text(ctx, "Report it. Then tell someone.", W / 2, 700, INK, a * ease_out(prog(t, 1.4, 0.6)), align="center",
         face=SERIF, size=54, italic=True, bold=False)
