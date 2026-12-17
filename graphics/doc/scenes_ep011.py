"""Scene templates for ep. 011 (Elizabeth Holmes, explained). Thomas on screen in 9 clips.

The episode's symbol is the drop of blood: promised -> measured -> on the record (episodes/011-visual-plan.md).
No real faces, no real logos: company names appear only as plain text in our own type.

drop_hero       one red drop falls onto a slide; ripples; a caption
tests_grid      ~300 small cells (the menu of tests); only 12 light up (key scene)
tube_compare    venous tubes (millilitres) vs one finger drop (microlitres), drawn to scale
edison_box      a small grey analyser; mode 'null': a busy progress ring, output 0 tests (key scene)
sample_detour   the visitor's sample tube leaves the Edison and goes to a hidden third-party machine
report_logos    a study page; three plain text badges appear; a stamp: ADDED BY HOLMES (key scene)
cash_runway     $15M of cash bars burning down at up to $2M a week
money_gap       promised profit $230M vs real income ~$1.9M, bars to scale (key scene)
verdict_board   GUILTY x4 (investors) / ACQUITTED (patients)
sentence_bar    135 -> 123 months, with release and halfway-house dates
film_vs_record  two frames: THE FILM (a portrait) / THE RECORD (the evidence); the record column fills (key scene)
whistle_line    a chain of people: reporter <- source; grandfather on the board looks away
"""
import math

from engine import (text_width, W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, source_tag, rrect)
from scenes_ep009 import _label, _fit, _src, _back, paper_label


def _drop(ctx, cx, cy, r, col=RED, a=1.0):
    """A teardrop with its point up, centre of the round part at (cx, cy)."""
    ctx.save()
    ctx.new_path()
    ctx.move_to(cx, cy - r * 2.2)
    ctx.curve_to(cx + r * 0.4, cy - r * 1.3, cx + r, cy - r * 0.6, cx + r, cy)
    ctx.arc(cx, cy, r, 0, math.pi)
    ctx.curve_to(cx - r, cy - r * 0.6, cx - r * 0.4, cy - r * 1.3, cx, cy - r * 2.2)
    ctx.close_path()
    rgba(ctx, col, a)
    ctx.fill_preserve()
    ctx.set_line_width(2)
    rgba(ctx, (1, 1, 1), a * 0.15)
    ctx.stroke()
    rgba(ctx, (1, 1, 1), a * 0.35)
    ctx.new_path()
    ctx.arc(cx - r * 0.35, cy - r * 0.25, r * 0.18, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def drop_hero(ctx, t, d, kicker=None, caption=None, source=None):
    a = fade_io(t, d)
    q = ease_in_out(prog(t, 0.1, 0.9))
    y = 180 + q * 360
    if q < 1:
        _drop(ctx, W / 2, y, 34, a=a)
    else:
        rgba(ctx, RED, a)
        ctx.new_path()
        ctx.save()
        ctx.translate(W / 2, 560)
        ctx.scale(1.6, 0.45)
        ctx.arc(0, 0, 40, 0, 2 * math.pi)
        ctx.restore()
        ctx.fill()
        for k in range(3):
            rq = prog(t, 1.0 + k * 0.35, 1.4)
            if 0 < rq < 1:
                ctx.save()
                ctx.translate(W / 2, 560)
                ctx.scale(1.0, 0.28)
                ctx.new_path()
                ctx.arc(0, 0, 60 + 300 * rq, 0, 2 * math.pi)
                ctx.restore()
                ctx.set_line_width(2)
                rgba(ctx, AMBER, a * (1 - rq) * 0.6)
                ctx.stroke()
    rgba(ctx, INK, a * 0.18)
    ctx.rectangle(W / 2 - 360, 580, 720, 6)
    ctx.fill()
    if kicker:
        _label(ctx, kicker, W / 2, 200, a * ease_out(prog(t, 0.3, 0.4)), GREY, 26, "center")
    if caption:
        text(ctx, caption, W / 2, 780, INK, a * ease_out(prog(t, 1.0, 0.5)), align="center", face=HEAD, size=64)
    _src(ctx, source, a)


def tests_grid(ctx, t, d, n=300, lit=12, lit_at=1.2, caption="TESTS · LIT = RUN ON THE EDISON", big=None,
               source=None, v=0):
    """A wall of n small cells; after lit_at only `lit` of them light up red. v=1: a tighter, taller wall."""
    a = fade_io(t, d)
    cols = 25 if v == 0 else 20
    rows = math.ceil(n / cols)
    cell = 34 if v == 0 else 30
    gap = 8 if v == 0 else 10
    gw = cols * cell + (cols - 1) * gap
    x0 = (W - gw) / 2 if v == 0 else 150
    y0 = 230 if v == 0 else 190
    pick = sorted({(i * 97 + 13) % n for i in range(lit)})
    q_lit = ease_out(prog(t, lit_at, 0.8))
    for i in range(n):
        cx, cy = x0 + (i % cols) * (cell + gap), y0 + (i // cols) * (cell + gap)
        qi = ease_out(prog(t, 0.05 + (i % cols) * 0.012 + (i // cols) * 0.02, 0.3))
        dim_after = 1 - 0.55 * q_lit
        rgba(ctx, INK, a * qi * 0.22 * dim_after)
        rrect(ctx, cx, cy, cell, cell, 5)
        ctx.fill()
        if i in pick and q_lit > 0:
            k = pick.index(i)
            qk = _back(prog(t, lit_at + k * 0.06, 0.35))
            rgba(ctx, RED, a * clamp(qk))
            s = cell * clamp(qk, 0, 1.1)
            rrect(ctx, cx + (cell - s) / 2, cy + (cell - s) / 2, s, s, 5)
            ctx.fill()
    if v == 0:
        _label(ctx, caption, W / 2, y0 + rows * (cell + gap) + 50, a, GREY, 24, "center")
        if big:
            text(ctx, big, W / 2, 175, AMBER, a * q_lit, align="center", face=MONO, size=64)
    else:
        bx = x0 + gw + 120
        text(ctx, f"{n}", bx, 420, INK, a, face=MONO, size=150)
        _label(ctx, "TESTS WORKED ON", bx, 470, a, GREY, 24)
        text(ctx, f"{lit}", bx, 720, RED, a * q_lit, face=MONO, size=150)
        _label(ctx, "EVER RAN ON THE EDISON", bx, 770, a * q_lit, GREY, 24)
    _src(ctx, source, a)


def _tube(ctx, x, y, w, h, fill, a):
    rgba(ctx, INK, a * 0.5)
    ctx.set_line_width(3)
    rrect(ctx, x, y, w, h, w / 2)
    ctx.stroke()
    fh = h * fill
    rgba(ctx, RED, a * 0.9)
    ctx.save()
    rrect(ctx, x, y, w, h, w / 2)
    ctx.clip()
    ctx.rectangle(x, y + h - fh, w, fh)
    ctx.fill()
    ctx.restore()
    rgba(ctx, GREY, a)
    ctx.rectangle(x - 6, y - 26, w + 12, 30)
    ctx.fill()


def tube_compare(ctx, t, d, left="A VEIN · A FEW TUBES", right="A FINGER · A FEW DROPS", source=None):
    a = fade_io(t, d)
    for k in range(3):
        q = ease_out(prog(t, 0.2 + k * 0.3, 0.8))
        _tube(ctx, 300 + k * 140, 300, 90, 420, 0.85 * q, a)
    _label(ctx, left, 510, 820, a, GREY, 24, "center")
    text(ctx, "MILLILITRES", 510, 900, INK, a, align="center", face=MONO, size=40)
    q2 = ease_out(prog(t, 1.4, 0.6))
    if q2 > 0:
        _drop(ctx, 1380, 640, 16, a=a * q2)
        rgba(ctx, AMBER, a * q2 * 0.6)
        ctx.set_line_width(2)
        ctx.new_path()
        ctx.arc(1380, 640, 120, 0, 2 * math.pi)
        ctx.stroke()
        _label(ctx, right, 1380, 820, a * q2, GREY, 24, "center")
        text(ctx, "MICROLITRES", 1380, 900, AMBER, a * q2, align="center", face=MONO, size=40)
    rgba(ctx, INK, a * 0.15)
    ctx.rectangle(W / 2 - 1, 260, 2, 620)
    ctx.fill()
    _src(ctx, source, a)


def edison_box(ctx, t, d, mode="name", label="THE EDISON", sub=None, source=None):
    """A small grey analyser drawn flat. mode='name': it slides in, name plate. mode='null': a busy spinning ring
    on its screen while the result counter stays at 0."""
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.1, 0.7))
    cx, cy = W / 2 - (0 if mode == "name" else 300), 560 + (1 - q) * 60
    w, h = 460, 520
    rgba(ctx, (0.78, 0.81, 0.82), a * q)
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, 28)
    ctx.fill()
    rgba(ctx, (0.55, 0.59, 0.61), a * q)
    rrect(ctx, cx - w / 2 + 40, cy + 60, w - 80, 120, 14)
    ctx.fill()
    rgba(ctx, (0.05, 0.09, 0.10), a * q)
    rrect(ctx, cx - w / 2 + 50, cy - h / 2 + 50, w - 100, 230, 16)
    ctx.fill()
    sx, sy = cx, cy - h / 2 + 165
    if mode == "null":
        ang = t * 5.5
        ctx.set_line_width(10)
        rgba(ctx, AMBER, a)
        ctx.new_path()
        ctx.arc(sx, sy, 58, ang, ang + 4.2)
        ctx.stroke()
        _label(ctx, "RUNNING", sx, sy + 105, a * (0.6 + 0.4 * math.sin(t * 6)), AMBER, 20, "center")
        rx = W / 2 + 280
        _label(ctx, "TESTS ACTUALLY RUN", rx, 380, a, GREY, 24, "center")
        text(ctx, "0", rx, 620, RED, a * ease_out(prog(t, 0.9, 0.4)), align="center", face=MONO, size=240)
        text(ctx, "NULL PROTOCOL", rx, 760, INK, a * ease_out(prog(t, 1.3, 0.4)), align="center", face=HEAD,
             size=58)
    else:
        _drop(ctx, sx, sy + 10, 22, a=a * q)
        text(ctx, label, cx, cy + h / 2 + 120, INK, a * ease_out(prog(t, 0.6, 0.5)), align="center", face=HEAD,
             size=84)
        if sub:
            _label(ctx, sub, cx, cy + h / 2 + 175, a * ease_out(prog(t, 0.9, 0.5)), GREY, 24, "center")
    _src(ctx, source, a)


def sample_detour(ctx, t, d, source=None):
    a = fade_io(t, d)
    xa, xb, y = 420, 1500, 540
    for x, name, col in ((xa, "THE EDISON", INK), (xb, "ANOTHER COMPANY'S MACHINE", GREY)):
        rgba(ctx, col, a * 0.25)
        rrect(ctx, x - 160, y - 150, 320, 300, 22)
        ctx.fill()
        _label(ctx, name, x, y + 220, a, col, 22, "center")
    qd = ease_out(prog(t, 1.0, 0.6))
    rgba(ctx, BG, a * qd * 0.85)
    rrect(ctx, xb - 175, y - 165, 350, 330, 22)
    ctx.fill()
    _label(ctx, "OUT OF SIGHT", xb, y + 8, a * qd, RED, 26, "center")
    p = ease_in_out(prog(t, 0.5, 1.8))
    px = xa + (xb - xa) * p
    py = y - 260 - math.sin(p * math.pi) * 120
    rgba(ctx, AMBER, a * 0.5)
    ctx.set_dash([10, 12])
    ctx.set_line_width(3)
    ctx.new_path()
    ctx.move_to(xa, y - 260)
    for k in range(1, 41):
        pk = k / 40 * p
        ctx.line_to(xa + (xb - xa) * pk, y - 260 - math.sin(pk * math.pi) * 120)
    ctx.stroke()
    ctx.set_dash([])
    _tube(ctx, px - 18, py - 60, 36, 120, 0.7, a)
    _label(ctx, "THE VISITOR'S SAMPLE", px, py - 110, a, AMBER, 20, "center")
    _src(ctx, source, a)


def report_logos(ctx, t, d, names=("PFIZER", "GLAXOSMITHKLINE", "SCHERING-PLOUGH"), stamp="ADDED BY HOLMES",
                 stamp_at=2.5, source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.1, 0.6))
    px, py, pw, ph = W / 2 - 360, 150 + (1 - q) * 40, 720, 800
    rgba(ctx, (0.93, 0.95, 0.95), a * q)
    ctx.rectangle(px, py, pw, ph)
    ctx.fill()
    for k, nm in enumerate(names):
        qk = _back(prog(t, 0.5 + k * 0.35, 0.35))
        bx = px + 60 + k * 210
        rgba(ctx, (0.2, 0.3, 0.34), a * clamp(qk))
        ctx.set_line_width(2)
        ctx.rectangle(bx, py + 50, 190, 70)
        ctx.stroke()
        sz = _fit(ctx, nm, MONO, 18, 170, False)
        text(ctx, nm, bx + 95, py + 92, (0.15, 0.22, 0.25), a * clamp(qk), align="center", face=MONO, size=sz,
             bold=False)
    text(ctx, "VALIDATION REPORT", px + 60, py + 210, (0.1, 0.14, 0.16), a * q, face=HEAD, size=44)
    for k in range(12):
        lw = pw - 120 - (k % 3) * 90
        rgba(ctx, (0.6, 0.65, 0.67), a * q)
        ctx.rectangle(px + 60, py + 270 + k * 38, lw, 12)
        ctx.fill()
    qs = _back(prog(t, stamp_at, 0.35))
    if qs > 0:
        paper_label(ctx, px + pw / 2 + 40, py + 560, 560, 96, stamp, a * clamp(qs), col=RED, ink=(1, 1, 1),
                    rot=-0.09)
    _src(ctx, source, a)


def cash_runway(ctx, t, d, start=15, per_week=2, source=None):
    a = fade_io(t, d)
    _label(ctx, "CASH LEFT · LATE 2013", 200, 230, a, GREY, 26)
    weeks = clamp((t - 0.8) / max(0.5, d - 1.4)) * (start / per_week)
    left = max(0.0, start - per_week * weeks)
    for k in range(start):
        on = k < left
        rgba(ctx, AMBER if on else DIM, a)
        ctx.rectangle(200 + k * 100, 380, 84, 300)
        ctx.fill()
    text(ctx, f"${left:,.0f}M", 200, 860, AMBER if left > 4 else RED, a, face=MONO, size=120)
    _label(ctx, f"BURNING UP TO ${per_week}M A WEEK", 200, 930, a, GREY, 24)
    text(ctx, f"WEEK {int(weeks)}", W - 200, 860, INK, a, align="right", face=MONO, size=70)
    _src(ctx, source, a)


def money_gap(ctx, t, d, top=230.0, bottom=1.9, source=None):
    """The promise and the record to scale: the second bar is a sliver."""
    a = fade_io(t, d)
    full = W - 520
    q1 = ease_out(prog(t, 0.2, 1.0))
    q2 = ease_out(prog(t, 1.5, 0.6))
    _label(ctx, "PROJECTED PROFIT · 2015 · SHOWN TO AN INVESTOR", 260, 330, a, GREY, 24)
    rgba(ctx, RED, a)
    ctx.rectangle(260, 360, full * q1, 140)
    ctx.fill()
    text(ctx, f"${top * q1:,.0f}M", 260 + full * q1 - 20, 455, (1, 1, 1), a * q1, align="right", face=MONO, size=72)
    _label(ctx, "INCOME REPORTED TO THE TAX OFFICE · 2015", 260, 640, a * q2, GREY, 24)
    rgba(ctx, AMBER, a * q2)
    ctx.rectangle(260, 670, max(3, full * bottom / top), 140)
    ctx.fill()
    text(ctx, f"≈ ${bottom:.1f}M", 300 + full * bottom / top, 765, AMBER, a * q2, face=MONO, size=72)
    _src(ctx, source, a)


def verdict_board(ctx, t, d, source=None):
    a = fade_io(t, d)
    _label(ctx, "JANUARY 2022 · THE JURY", W / 2, 220, a, GREY, 26, "center")
    for k in range(4):
        q = _back(prog(t, 0.4 + k * 0.3, 0.3))
        paper_label(ctx, 330 + k * 260, 460, 220, 120, "GUILTY", a * clamp(q), col=RED, ink=(1, 1, 1),
                    rot=(-0.05, 0.03, -0.02, 0.05)[k])
    _label(ctx, "FOUR COUNTS · DEFRAUDING INVESTORS", 720, 600, a * ease_out(prog(t, 1.6, 0.4)), INK, 24,
           "center")
    q = ease_out(prog(t, 2.2, 0.5))
    rgba(ctx, DIM, a * q)
    ctx.rectangle(1300, 380, 420, 260)
    ctx.fill()
    text(ctx, "ACQUITTED", 1510, 520, AMBER, a * q, align="center", face=HEAD, size=64)
    _label(ctx, "THE PATIENT CHARGES", 1510, 590, a * q, GREY, 22, "center")
    _src(ctx, source, a)


def sentence_bar(ctx, t, d, before=135, after=123, cut_at=1.2, rows=(), source=None):
    """A months bar that loses a year; dated rows tick in under it."""
    a = fade_io(t, d)
    unit = (W - 400) / before
    qc = ease_out(prog(t, cut_at, 0.8))
    cur = before - (before - after) * qc
    rgba(ctx, INK, a * 0.9)
    ctx.rectangle(200, 330, unit * cur, 90)
    ctx.fill()
    rgba(ctx, RED, a * qc * 0.6)
    ctx.rectangle(200 + unit * after, 330, unit * (before - after) * qc, 90)
    ctx.set_line_width(3)
    ctx.stroke()
    text(ctx, f"{cur:,.0f} MONTHS", 200, 300, INK, a, face=MONO, size=56)
    _label(ctx, "MINUS 12 MONTHS · MARCH 2026", W - 200, 470, a * qc, RED, 22, "right")
    for k, (when, what) in enumerate(rows):
        q = ease_out(prog(t, cut_at + 1.0 + k * 0.5, 0.4))
        y = 620 + k * 110
        text(ctx, when, 200, y, AMBER, a * q, face=MONO, size=46)
        text(ctx, what, 720, y, INK, a * q, face=HEAD, size=46)
    _src(ctx, source, a)


def film_vs_record(ctx, t, d, left=("THE FILM", ("A mother", "A family", "Her belief")),
                   right=("THE RECORD", ("12 of ~300 tests", "The null protocol", "The added logos")), at=1.2,
                   source=None):
    a = fade_io(t, d)
    for i, (title, items) in enumerate((left, right)):
        x = 140 if i == 0 else W / 2 + 60
        q = ease_out(prog(t, 0.15 if i == 0 else at, 0.5))
        rgba(ctx, DIM if i == 0 else (0.10, 0.20, 0.22), a * q)
        ctx.rectangle(x, 200, W / 2 - 200, 700)
        ctx.fill()
        if i == 0:   # a film frame: sprocket holes
            for k in range(9):
                rgba(ctx, BG, a * q)
                ctx.rectangle(x + 16, 230 + k * 74, 26, 40)
                ctx.rectangle(x + W / 2 - 242, 230 + k * 74, 26, 40)
                ctx.fill()
        text(ctx, title, x + 80, 300, AMBER if i else GREY, a * q, face=HEAD, size=58)
        for k, it in enumerate(items):
            qk = ease_out(prog(t, (0.5 if i == 0 else at + 0.4) + k * 0.4, 0.4))
            text(ctx, it, x + 80, 440 + k * 120, INK, a * qk, face=SERIF if i == 0 else HEAD, size=52,
                 bold=bool(i))
    _src(ctx, source, a)


def whistle_line(ctx, t, d, source=None):
    """THE WALL STREET JOURNAL <- TYLER SHULTZ (a young employee) ... GEORGE SHULTZ (on her board) looks away."""
    a = fade_io(t, d)
    nodes = [(360, "A REPORTER", "WALL STREET JOURNAL"), (960, "TYLER SHULTZ", "A YOUNG EMPLOYEE"),
             (1560, "GEORGE SHULTZ", "HIS GRANDFATHER · ON HER BOARD")]
    for k, (x, name, sub) in enumerate(nodes):
        q = ease_out(prog(t, 0.2 + k * 0.6, 0.5))
        rgba(ctx, INK if k < 2 else GREY, a * q)
        ctx.new_path()
        ctx.arc(x, 430, 60, 0, 2 * math.pi)
        ctx.fill()
        ctx.rectangle(x - 80, 510, 160, 130)
        ctx.fill()
        text(ctx, name, x, 730, INK, a * q, align="center", face=HEAD, size=44)
        _label(ctx, sub, x, 780, a * q, GREY, 20, "center")
    q = ease_out(prog(t, 0.9, 0.5))
    rgba(ctx, AMBER, a * q)
    ctx.set_line_width(4)
    ctx.new_path()
    ctx.move_to(880, 470)
    ctx.line_to(450, 470)
    ctx.stroke()
    _label(ctx, "TALKS", 665, 450, a * q, AMBER, 20, "center")
    q = ease_out(prog(t, 1.6, 0.5))
    rgba(ctx, RED, a * q)
    ctx.set_dash([10, 10])
    ctx.new_path()
    ctx.move_to(1040, 470)
    ctx.line_to(1480, 470)
    ctx.stroke()
    ctx.set_dash([])
    _label(ctx, "THE TESTS DON'T WORK", 1260, 450, a * q, RED, 20, "center")
    _src(ctx, source, a)


def two_doors(ctx, t, d, left=("WATCH", "THE FILM"), right=("READ", "THE RECORD"), source=None):
    """Two tall doorways of light; the right one (the record) opens wider."""
    a = fade_io(t, d)
    for i, (verb, what) in enumerate((left, right)):
        x = W / 2 - 380 if i == 0 else W / 2 + 380
        q = ease_out(prog(t, 0.2 + i * 0.7, 0.8))
        w = 260 + (120 * q if i else 0)
        rgba(ctx, AMBER if i else GREY, a * (0.10 + 0.18 * q))
        ctx.rectangle(x - w / 2, 220, w, 560)
        ctx.fill()
        rgba(ctx, AMBER if i else GREY, a * q)
        ctx.set_line_width(4)
        ctx.rectangle(x - w / 2, 220, w, 560)
        ctx.stroke()
        _label(ctx, verb, x, 860, a * q, GREY, 26, "center")
        text(ctx, what, x, 940, INK if i else GREY, a * q, align="center", face=HEAD, size=60)
    _src(ctx, source, a)
