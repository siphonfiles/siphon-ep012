"""Ep. 010 'The Wrong Number' - scenes, part 1 (teaser, title, acts 1-3). Every scene keeps moving.
Signature: fn(ctx, t, d, **p); t = seconds since the scene started, d = its duration."""
import math
import random

import cairo

from toon import *  # noqa: F401,F403
import toon as T

BEN = Puppet("ben", 1)
GRACE = Puppet("grace", 2)
WORKER = Puppet("worker", 3)
GUARD = Puppet("guard", 4)
DAUGHTER = Puppet("daughter", 5)

GOLF = "Hi David! Are we still on for golf on Saturday?"
GOLF_TXT = "Hi David! Are we still on for golf on Saturday?"


def living_room(ctx, t, night=True):
    wallpaper(ctx, t, hx("3B2F6B") if night else hx("FFE3B3"), hx("4A3D80") if night else hx("FFD08A"))
    window(ctx, 1380, 150, 360, 300, t, night)
    floor(ctx, 860, hx("B5651D") if night else hx("E9A46A"))
    for k in range(9):
        ctx.move_to(-400 + k * 320, 860)
        ctx.line_to(-480 + k * 320, 1100)
    rgb(ctx, INK, 0.15)
    ctx.set_line_width(4)
    ctx.stroke()


def coffee_table(ctx, x, y, w=420):
    rrect(ctx, x - w / 2, y - 40, w, 40, 14)
    fill_line(ctx, hx("8D5A3B"))
    for sx in (-1, 1):
        ctx.rectangle(x + sx * (w / 2 - 50) - 12, y, 24, 90)
        fill_line(ctx, hx("6B4226"), 4)


# ---------------------------------------------------------------- teaser
def t_buzz(ctx, t, d):
    """t1: a dark living room, a phone buzzing on the coffee table"""
    camera(ctx, t, d, 1.0, 1.25, 960, 700)
    living_room(ctx, t)
    lamp(ctx, 300, 860, t, 0.8)
    sofa(ctx, 900, 840, 0.9, hx("E85D75"))
    coffee_table(ctx, 960, 980)
    buzz = 1.0 if (t % 1.6) < 0.9 else 0.0
    phone(ctx, 960, 930, 0.16, t, chat_screen([(0, "in", "Unknown number")], t, "+1 (555) 0192", GREY, False), -80, buzz=buzz)
    caption(ctx, "A text from a number you don't know", t, 0.4, 160, 44, INK, YELLOW)


def t_message(ctx, t, d):
    """t2: the message itself, big"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("5E3BA8"), hx("FF7EB6"))
    confetti(ctx, t, 30, 11, (WHITE,), fall=60)
    phone(ctx, 960, 560, 1.55, t, chat_screen([(0.2, "in", GOLF_TXT)], t, "+1 (555) 0192", GREY, False), 2 * math.sin(t))


def t_reply(ctx, t, d):
    """t3: Ben answers politely"""
    camera(ctx, t, d, 1.05, 1.0, 960, 560)
    living_room(ctx, t)
    sofa(ctx, 960, 900, 1.0, hx("E85D75"))
    tr = Track([(0, dict(rh=(70, -40), lh=(-30, 150), look=(0.6, 0.4), mouth="smile", mouth_open=0.1, brow=0)),
                (d * 0.5, dict(rh=(80, -50), look=(0.7, 0.5), mouth="smile", mouth_open=0.3, brow=-0.3))],
               x=820, ground=880, scale=0.95, legs=0)
    msgs = [(0, "in", GOLF_TXT), (d * 0.55, "out", "Sorry, I think you've got the wrong number!")]
    BEN.draw(ctx, tr.at(t), t, {"r": lambda c: phone(c, 40, -30, 0.32, t, chat_screen(msgs, t, "+1 (555) 0192", GREY, False), 0)})
    phone(ctx, 1450, 520, 0.8, t, chat_screen(msgs, t, "+1 (555) 0192", GREY, False), 4)


def t_flight(ctx, t, d):
    """t4: the polite reply flies across the world to a far-away building"""
    camera(ctx, t, d, 1.0, 1.1)
    sky(ctx, hx("0B3C5D"), hx("328CC1"))
    stars(ctx, t, 50, 2, 500)
    # globe band
    ctx.arc(960, 1500, 1100, 0, 2 * math.pi)
    fill_line(ctx, hx("2EC4B6"))
    rnd = random.Random(4)
    for k in range(9):
        a = math.pi * 1.05 + k * 0.11 + t * 0.03
        ellipse(ctx, 960 + 1060 * math.cos(a), 1500 + 1060 * math.sin(a), 90, 40)
        rgb(ctx, hx("7BD389"))
        ctx.fill()
    house(ctx, 300, 560, 0.6, t, lit=1.0)
    # the far building glowing red
    ctx.save()
    gl = 0.5 + 0.5 * math.sin(t * 4)
    g = cairo.RadialGradient(1620, 460, 10, 1620, 460, 260)
    g.add_color_stop_rgba(0, 1, 0.2, 0.3, 0.5 * gl)
    g.add_color_stop_rgba(1, 1, 0.2, 0.3, 0)
    ctx.set_source(g)
    ctx.arc(1620, 460, 260, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()
    dorm(ctx, 1500, 600, 260, 220, t, hx("8E8BA8"), 7)
    u = ease(t / (d * 0.85))
    x = 330 + (1560 - 330) * u
    y = 420 - 260 * math.sin(math.pi * u)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.4 + 0.8 * u)
    rrect(ctx, -110, -34, 220, 68, 22)
    fill_line(ctx, hx("C8F7C5"), 5)
    text(ctx, "Wrong number!", 0, 10, 28)
    ctx.restore()
    for k in range(12):   # dotted trail
        uu = u - k * 0.025
        if uu <= 0:
            break
        ctx.arc(330 + 1230 * uu, 420 - 260 * math.sin(math.pi * uu), 6, 0, 2 * math.pi)
        rgb(ctx, WHITE, 0.8 - k * 0.06)
        ctx.fill()


def t_billions(ctx, t, d):
    """t5: $7.2 billion reported lost (FBI IC3 2025)"""
    camera(ctx, t, d, 1.0, 1.08)
    sky(ctx, hx("FFD23F"), hx("FF9F1C"))
    rnd = random.Random(9)
    for k in range(90):   # coins raining into a pile
        x = rnd.uniform(200, 1720)
        y0 = rnd.uniform(-900, -50)
        y = min(980 - rnd.uniform(0, 260) * min(1, t / d * 1.4), y0 + 900 * t * rnd.uniform(0.8, 1.4))
        coin(ctx, x, y, rnd.uniform(26, 44), t, t * rnd.uniform(2, 6) + k)
    big_number(ctx, 960, 470, t, 0.2, 7.2, lambda v: f"${v:.1f} BILLION", 170, RED)
    text(ctx, "lost to crypto investment scams in 2025", 960, 570, 48, INK, ramp(t, 0.8, 0.5))
    source(ctx, "FBI IC3 · 2025 Internet Crime Report")


def t_prisoner(ctx, t, d):
    """t6: the sender, in a room with barred windows"""
    camera(ctx, t, d, 1.15, 1.0, 960, 560)
    wallpaper(ctx, t, hx("2A2745"), hx("343058"))
    for k in range(3):   # barred windows
        x = 260 + k * 600
        rrect(ctx, x, 140, 240, 200, 10)
        fill_line(ctx, hx("12102A"))
        for b in range(5):
            ctx.move_to(x + 30 + b * 45, 140)
            ctx.line_to(x + 30 + b * 45, 340)
        rgb(ctx, hx("9A97B8"))
        ctx.set_line_width(8)
        ctx.stroke()
    floor(ctx, 860, hx("3D3A5C"))
    rrect(ctx, 520, 700, 880, 50, 10)
    fill_line(ctx, hx("6B5B95"))
    tr = Track([(0, dict(rh=(40, -10), lh=(-40, -10), look=(0, 0.7), mouth="frown", brow=-0.8)),
                (d * 0.6, dict(look=(0.8, 0.1), brow=-1.0))], x=960, ground=860, scale=0.85, legs=0)
    WORKER.draw(ctx, tr.at(t), t)
    glow = 0.6 + 0.4 * math.sin(t * 5)
    g = cairo.RadialGradient(960, 640, 10, 960, 640, 300)
    g.add_color_stop_rgba(0, 0.6, 0.9, 1, 0.35 * glow)
    g.add_color_stop_rgba(1, 0.6, 0.9, 1, 0)
    ctx.set_source(g)
    ctx.paint()
    phone(ctx, 960, 690, 0.14, t, chat_screen([(0, "out", GOLF_TXT)], t, "Target #48", RED, False), -86)
    caption(ctx, "...not free to leave", t, d * 0.45, 1000, 44, WHITE, RED)


def title_card(ctx, t, d):
    """title: THE WRONG NUMBER"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FF5D73"), hx("8338EC"))
    confetti(ctx, t, 50, 21, (YELLOW, WHITE, MINT), fall=90)
    k = pop(t, 0.2, 0.5)
    ctx.save()
    ctx.translate(960, 470)
    ctx.rotate(math.radians(-3 + 1.2 * math.sin(t * 1.6)))
    ctx.scale(k, k)
    text(ctx, "THE WRONG", 0, -40, 150, YELLOW, 1, "center", True, 22, INK)
    text(ctx, "NUMBER", 0, 120, 190, WHITE, 1, "center", True, 24, INK)
    ctx.restore()
    phone(ctx, 1580, 760, 0.42, t, chat_screen([(0, "in", "Hi David!")], t, "Unknown", GREY, False), 12, buzz=1.0)
    text(ctx, "SIPHON FILES", 960, 930, 44, WHITE, ramp(t, 0.8, 0.5), "center", True, 8, INK)


# ---------------------------------------------------------------- act 1
def a_meet(ctx, t, d):
    """a1: meet Ben (he walks in and waves); 'not a real person' sticker"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, SKY, hx("D8F1FF"))
    clouds(ctx, t, 5, 3)
    hills(ctx, t, 760, hx("7BD389"))
    floor(ctx, 900, hx("A3E4B0"))
    x = 300 + 660 * eout(t / (d * 0.55))
    tr = Track([(0, dict(walk=1, mouth="smile", mouth_open=0.3)), (d * 0.55, dict(walk=0, wave=0, rh=(38, 150))),
                (d * 0.6, dict(wave=1, rh=(90, -140), mouth="smile", mouth_open=0.7)), (d, dict(wave=1))],
               x=x, ground=900, scale=0.95)
    BEN.draw(ctx, tr.at(t), t)
    caption(ctx, "Meet Ben", t, 0.3, 160, 64, INK, YELLOW)
    if t > d * 0.55:
        stamp(ctx, 1480, 420, 0.8, t, d * 0.55, "NOT A REAL PERSON", PURPLE, 8)


def a_built(ctx, t, d):
    """a2: Ben is built from victims' stories: report pages fly in and assemble him"""
    camera(ctx, t, d, 1.05, 1.0)
    wallpaper(ctx, t, hx("E3F2FD"), hx("C5E1F5"))
    rnd = random.Random(12)
    labels = ["FBI report", "FinCEN alert", "victim #1", "victim #2", "court file", "victim #3"]
    u = ease(t / (d * 0.7))
    for k in range(18):
        a0 = rnd.uniform(0, 2 * math.pi)
        r0 = rnd.uniform(700, 1000)
        x0, y0 = 960 + r0 * math.cos(a0), 520 + r0 * math.sin(a0)
        x1, y1 = 960 + rnd.uniform(-160, 160), 560 + rnd.uniform(-300, 200)
        x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rnd.uniform(-0.6, 0.6) * (1 - u) + 0.1 * math.sin(t * 2 + k))
        a = 1 - ramp(t, d * 0.62, 0.3)
        rrect(ctx, -90, -110, 180, 220, 10)
        fill_line(ctx, WHITE, 4, a)
        text(ctx, labels[k % 6], 0, -60, 22, RED, a)
        for ln in range(4):
            ctx.rectangle(-60, -30 + ln * 30, 120, 8)
        rgb(ctx, GREY, 0.6 * a)
        ctx.fill()
        ctx.restore()
    k = pop(t, d * 0.62, 0.5)
    if k > 0:
        ctx.save()
        ctx.translate(960, 900)
        ctx.scale(k, k)
        ctx.translate(-960, -900)
        BEN.draw(ctx, dict(x=960, ground=900, scale=0.95, mouth="smile", mouth_open=0.4, rh=(70, -60), lh=(-38, 150)), t)
        ctx.restore()
    caption(ctx, "Built from what victims told investigators", t, d * 0.3, 1010, 42, INK, MINT)


def a_life(ctx, t, d):
    """a3: Ben's life: his hardware shop, the kids' photo, Biscuit the dog, the sofa evenings"""
    camera(ctx, t, d, 1.0, 1.08, 960, 560, -60)
    sky(ctx, hx("8ED1FC"), hx("E0F4FF"))
    clouds(ctx, t, 4, 8, 60, 220)
    city(ctx, t, 780, False, 5, (hx("FFB4A2"), hx("B5EAD7"), hx("C7CEEA"), hx("FFDAC1")))
    floor(ctx, 930, hx("CFCFCF"))
    shop(ctx, 640, 930, t)
    tr = Track([(0, dict(rh=(60, 60), mouth="smile", mouth_open=0.35, look=(0.6, 0))),
                (d * 0.5, dict(rh=(90, -40), look=(1, 0.2), mouth="smile", mouth_open=0.6))],
               x=1180, ground=930, scale=0.85)
    BEN.draw(ctx, tr.at(t), t)
    dx = 1500 + 120 * math.sin(t * 1.6)
    dog(ctx, dx, 930, 0.7, t, face=math.tanh(4 * math.cos(t * 1.6)))   # always faces where it trots
    # framed photo of the two kids
    ctx.save()
    ctx.translate(1600, 300)
    ctx.rotate(0.06 * math.sin(t))
    rrect(ctx, -150, -110, 300, 220, 12)
    fill_line(ctx, GOLD)
    rrect(ctx, -126, -86, 252, 172, 8)
    rgb(ctx, SKY)
    ctx.fill()
    for k, c in enumerate((PINK, ORANGE)):
        ctx.arc(-50 + k * 100, -10, 34, 0, 2 * math.pi)
        fill_line(ctx, hx("F2A86A"), 4)
        rrect(ctx, -80 + k * 100, 26, 60, 60, 18)
        fill_line(ctx, c, 4)
    ctx.restore()
    text(ctx, "Biscuit", dx + 60, 760 + 8 * math.sin(t * 3), 36, INK, 1, "center", True, 8, WHITE)


def a_tuesday(ctx, t, d):
    """a4: a Tuesday; calendar pages flip, the phone buzzes"""
    camera(ctx, t, d, 1.0, 1.1)
    sky(ctx, hx("FFC2D1"), hx("FFE5EC"))
    days = ["SAT", "SUN", "MON", "TUESDAY"]
    k = min(3, int(t / (d * 0.5 / 3)))
    ctx.save()
    ctx.translate(700, 520)
    ctx.rotate(-0.04)
    rrect(ctx, -260, -300, 520, 600, 30)
    fill_line(ctx, WHITE)
    rrect(ctx, -260, -300, 520, 140, 30)
    fill_line(ctx, RED)
    text(ctx, "WEEK 1", 0, -210, 54, WHITE)
    flip = (t / (d * 0.5 / 3)) % 1 if k < 3 else 1.0
    ctx.save()
    ctx.scale(1, 1 if k == 3 else max(0.05, 1 - flip))
    text(ctx, days[k], 0, 90, 120 if k == 3 else 140, INK)
    ctx.restore()
    ctx.restore()
    phone(ctx, 1350, 560, 0.75, t, chat_screen([(0, "in", GOLF_TXT), (0, "out", "Sorry, wrong number!")], t, "+1 (555) 0192", GREY, False),
          6, buzz=1.0 if t > d * 0.55 else 0.0)


def a_grace_hello(ctx, t, d):
    """a5: Grace answers - warm, apologetic"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FF9AC1"), hx("FFE0EC"))
    for k in range(14):   # floating hearts
        x = (k * 157 + 40 * math.sin(t + k)) % 1920
        y = 1100 - ((t * 90 + k * 83) % 1300)
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1.2, 1.2)
        ctx.move_to(0, 12)
        ctx.curve_to(-30, -12, -12, -34, 0, -18)
        ctx.curve_to(12, -34, 30, -12, 0, 12)
        rgb(ctx, WHITE, 0.55)
        ctx.fill()
        ctx.restore()
    msgs = [(0.2, "in", "Oh, I'm so sorry!"), (d * 0.3, "in", "My name's Grace."),
            (d * 0.55, "in", "Can I say, you seem really kind :)")]
    phone(ctx, 560, 560, 0.85, t, chat_screen(msgs, t), -4)
    tr = Track([(0, dict(mouth="smile", mouth_open=0.4, talk=0.0, wave=0)), (d * 0.3, dict(wave=1, rh=(100, -120), talk=1.0)),
                (d * 0.75, dict(wave=0, rh=(40, 150), talk=0.5))], x=1360, ground=960, scale=0.9)
    GRACE.draw(ctx, tr.at(t), t)
    caption(ctx, "Grace", t, 0.4, 170, 60, WHITE, PINK)


def a_grace_photos(ctx, t, d):
    """a6: Grace's feed: lunch, morning run, sunset over a harbour"""
    camera(ctx, t, d, 1.0, 1.06, 960, 540, 40)
    sky(ctx, hx("A0E7E5"), hx("FBE7C6"))

    def polaroid(x, y, ang, t0, draw_fn, label):
        k = pop(t, t0, 0.45)
        if k <= 1e-3:
            return
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(ang + 0.03 * math.sin(t * 2 + x))
        ctx.scale(k, k)
        rrect(ctx, -230, -260, 460, 540, 10)
        fill_line(ctx, WHITE)
        ctx.save()
        rrect(ctx, -200, -230, 400, 400, 6)
        ctx.clip()
        ctx.translate(-200, -230)
        draw_fn(ctx)
        ctx.restore()
        text(ctx, label, 0, 230, 34, INK)
        ctx.restore()

    def lunch(c):
        rgb(c, hx("FFE8D6"))
        c.paint()
        ellipse(c, 200, 220, 160, 120)
        fill_line(c, WHITE)
        for k, col in enumerate((MINT, CORAL, YELLOW, GREEN)):
            ellipse(c, 140 + k * 40, 200 + 18 * math.sin(k), 40, 30)
            fill_line(c, col, 4)
        c.move_to(330, 60 + 6 * math.sin(t * 3))   # steam
        c.curve_to(300, 40, 350, 20, 320, 0)
        rgb(c, GREY, 0.6)
        c.set_line_width(6)
        c.stroke()

    def run(c):
        rgb(c, hx("BDE0FE"))
        c.paint()
        sun(c, 300, 90, 40, t)
        for k in range(2):
            ctx_y = 290 + k * 40
            rrect(c, 80 + k * 110, ctx_y - 40 + 8 * math.sin(t * 6 + k * 3), 130, 60, 26)
            fill_line(c, (PINK, BLUE)[k], 5)

    def harbour(c):
        g = cairo.LinearGradient(0, 0, 0, 400)
        g.add_color_stop_rgb(0, *hx("FF7E5F"))
        g.add_color_stop_rgb(1, *hx("FEB47B"))
        c.set_source(g)
        c.paint()
        c.arc(200, 250, 70, 0, 2 * math.pi)
        rgb(c, YELLOW)
        c.fill()
        c.rectangle(0, 260, 400, 140)
        rgb(c, hx("3A86FF"))
        c.fill()
        for k in range(5):
            c.move_to(40 + k * 80 + 20 * math.sin(t * 2 + k), 300 + k * 18)
            c.line_to(80 + k * 80 + 20 * math.sin(t * 2 + k), 300 + k * 18)
        rgb(c, WHITE, 0.8)
        c.set_line_width(5)
        c.stroke()
        c.move_to(260 + 10 * math.sin(t), 250)   # sailboat
        c.line_to(300 + 10 * math.sin(t), 170)
        c.line_to(320 + 10 * math.sin(t), 250)
        c.close_path()
        fill_line(c, WHITE, 4)

    polaroid(430, 520, -0.12, 0.2, lunch, "lunch")
    polaroid(960, 500, 0.05, d * 0.3, run, "morning run")
    polaroid(1490, 520, 0.13, d * 0.6, harbour, "harbour sunset")
    caption(ctx, "Wine importer. Loves running.", t, d * 0.15, 1020, 40, INK, YELLOW)


def a_no_money(ctx, t, d):
    """a7: weeks pass and Grace never mentions money"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("C1FBA4"), hx("7BF1A8"))
    for w in range(4):
        k = pop(t, 0.2 + w * d * 0.15, 0.4)
        ctx.save()
        ctx.translate(330 + w * 420, 420)
        ctx.scale(k, k)
        rrect(ctx, -150, -150, 300, 300, 24)
        fill_line(ctx, WHITE)
        text(ctx, f"WEEK {w + 1}", 0, -70, 40, PURPLE)
        rrect(ctx, -70, -10, 140, 90, 24)
        fill_line(ctx, PINK, 5)
        ctx.move_to(-40, 76)
        ctx.line_to(-60, 110)
        ctx.line_to(-10, 80)
        fill_line(ctx, PINK, 5)
        ctx.restore()
    k = pop(t, d * 0.7, 0.4)
    ctx.save()
    ctx.translate(960, 800)
    ctx.scale(k, k)
    coin(ctx, 0, 0, 110, t, 0, GOLD, "$")
    ctx.move_to(-150, -150)
    ctx.line_to(150, 150)
    rgb(ctx, RED)
    ctx.set_line_width(26)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ctx.restore()
    text(ctx, "Not once.", 1300, 830, 70, RED, pop(t, d * 0.75, 0.3), "left", True, 10, WHITE)


def a_listens(ctx, t, d):
    """a8: she listens, asks about his day, laughs at his jokes, always replies within a minute"""
    camera(ctx, t, d, 1.0, 1.06)
    living_room(ctx, t, night=False)
    sofa(ctx, 760, 900, 0.95, hx("4CC9F0"))
    tr = Track([(0, dict(rh=(70, -40), mouth="smile", mouth_open=0.6, look=(0.6, 0.3))),
                (d * 0.4, dict(mouth="smile", mouth_open=1.0, lean=-6, brow=-0.3)),
                (d * 0.8, dict(mouth="smile", mouth_open=0.5, lean=0))], x=700, ground=880, scale=0.95, legs=0)
    BEN.draw(ctx, tr.at(t), t, {"r": lambda c: phone(c, 40, -30, 0.3, t, None, 0)})
    msgs = [(0.1, "in", "How was the shop today?"), (d * 0.25, "out", "Sold a lawnmower to a man who already owns two."),
            (d * 0.45, "in", "Hahaha, you're so funny"), (d * 0.68, "in", "Tell me more about your day")]
    phone(ctx, 1420, 520, 0.85, t, chat_screen(msgs, t), 5)
    rrect(ctx, 1240, 900, 360, 70, 20)
    fill_line(ctx, YELLOW, 4)
    text(ctx, f"reply in 0:{int(20 + 30 * ((t * 0.7) % 1)):02d}", 1420, 948, 36, INK)


def a_mornings(ctx, t, d):
    """a8 (cont.) good morning every single morning: the sun rises and sets, messages stack"""
    cyc = (t / max(d / 3, 0.1)) % 1
    day = 0.5 - 0.5 * math.cos(cyc * 2 * math.pi)
    top = mix(hx("1D2B64"), hx("7CC6FE"), day)
    bot = mix(hx("6A4C93"), hx("FFE5B4"), day)
    camera(ctx, t, d, 1.0, 1.04)
    sky(ctx, top, bot)
    stars(ctx, t, 40, 6, 600) if day < 0.4 else None
    sun(ctx, 960 + 700 * math.cos(math.pi * (1 - cyc)), 900 - 650 * math.sin(math.pi * cyc), 70, t)
    hills(ctx, t, 820, mix(hx("2B4F3A"), hx("6BCB77"), day))
    n = int(t / (d / 6)) + 1
    for k in range(min(n, 6)):
        ctx.save()
        ctx.translate(560 + (k % 3) * 400, 330 + (k // 3) * 220)
        kk = pop(t, k * d / 6, 0.3)
        ctx.scale(kk, kk)
        rrect(ctx, -170, -55, 340, 110, 26)
        fill_line(ctx, WHITE, 5)
        text(ctx, "Good morning!", 0, 14, 36, INK)
        text(ctx, f"day {k * 3 + 12}", 0, 80, 26, WHITE, 1, "center", True, 6, INK)
        ctx.restore()


def a_fatten(ctx, t, d):
    """a9: 'fattening the pig' - a piggy bank grows as it is fed"""
    camera(ctx, t, d, 1.0, 1.07)
    sky(ctx, hx("FFE066"), hx("FFC6FF"))
    grow = 0.7 + 0.5 * ease(t / d)
    ctx.save()
    ctx.translate(960, 640)
    ctx.scale(grow, grow * (1 + 0.03 * math.sin(t * 5)))
    ellipse(ctx, 0, 0, 300, 220)
    fill_line(ctx, hx("FF9EBB"))
    ellipse(ctx, 270, 0, 70, 80)
    fill_line(ctx, hx("FF85A2"))
    for sx in (-14, 14):
        ellipse(ctx, 275 + sx, 0, 10, 18)
        rgb(ctx, INK)
        ctx.fill()
    ctx.arc(150, -80, 18, 0, 2 * math.pi)
    rgb(ctx, INK)
    ctx.fill()
    ctx.move_to(60, -200)
    ctx.line_to(110, -290)
    ctx.line_to(170, -180)
    ctx.close_path()
    fill_line(ctx, hx("FF85A2"))
    for lx in (-170, -60, 60, 170):
        rrect(ctx, lx - 30, 170, 60, 90, 16)
        fill_line(ctx, hx("FF85A2"))
    rrect(ctx, -60, -228, 120, 22, 10)
    rgb(ctx, INK)
    ctx.fill()
    ctx.restore()
    for k in range(4):   # coins / hearts dropping in
        u = (t * 0.9 + k / 4) % 1
        if k % 2:
            coin(ctx, 960, 60 + 380 * u, 40, t, t * 6 + k)
        else:
            ctx.save()
            ctx.translate(960 + 20 * math.sin(k), 60 + 380 * u)
            ctx.scale(2, 2)
            ctx.move_to(0, 12)
            ctx.curve_to(-30, -12, -12, -34, 0, -18)
            ctx.curve_to(12, -34, 30, -12, 0, 12)
            fill_line(ctx, RED, 2)
            ctx.restore()
    caption(ctx, "\"Fattening the pig\"", t, 0.3, 160, 70, WHITE, RED)
    source(ctx, "FinCEN Alert FIN-2023-Alert005")


def a_pigs(ctx, t, d):
    """a10: what they call their victims - Ben's face on a file stamped PIG"""
    camera(ctx, t, d, 1.08, 1.0)
    wallpaper(ctx, t, hx("FDE2E4"), hx("FAD2E1"))
    for k in range(5):
        ctx.save()
        ctx.translate(220 + k * 370, 520 + 40 * math.sin(k * 2.1))
        ctx.rotate((k - 2) * 0.06 + 0.02 * math.sin(t * 2 + k))
        rrect(ctx, -150, -200, 300, 400, 14)
        fill_line(ctx, hx("F6E7CB"))
        ctx.arc(0, -70, 70, 0, 2 * math.pi)
        fill_line(ctx, (hx("F2A86A"), hx("D9A27A"), hx("F7C9A3"), hx("C98E68"), hx("F2A86A"))[k], 5)
        for sx in (-24, 24):
            ctx.arc(sx, -80, 9, 0, 2 * math.pi)
            rgb(ctx, INK)
            ctx.fill()
        text(ctx, f"TARGET #{40 + k * 7}", 0, 80, 28, INK)
        ctx.restore()
        stamp(ctx, 220 + k * 370, 600, 0.55, t, 0.3 + k * d * 0.12, "PIG", RED, -18 + k * 7)


# ---------------------------------------------------------------- act 2
def b_uncle(ctx, t, d):
    """b1: week five - her uncle the 'market analyst'"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("B9FBC0"), hx("98F5E1"))
    msgs = [(0.2, "in", "My uncle is a market analyst"), (d * 0.45, "in", "He has a little system")]
    phone(ctx, 480, 560, 0.8, t, chat_screen(msgs, t), -5)
    ctx.save()   # the uncle: a dark silhouette with a question mark (nobody knows who he is)
    ctx.translate(1350, 560 + 6 * math.sin(t * 2))
    ellipse(ctx, 0, -140, 110, 110)
    rgb(ctx, DARK)
    ctx.fill()
    rrect(ctx, -170, -30, 340, 330, 90)
    ctx.fill()
    text(ctx, "?", 0, -100, 150, YELLOW)
    ctx.restore()
    rrect(ctx, 1080, 200, 540, 90, 24)
    fill_line(ctx, WHITE)
    text(ctx, "\"market analyst\"", 1350, 262, 46, INK)
    caption(ctx, "Week five", t, 0.2, 990, 46, WHITE, PURPLE)


def b_new_car(ctx, t, d):
    """b2: the system 'paid for her new car'"""
    sky(ctx, hx("74C0FC"), hx("D0EBFF"))
    clouds(ctx, t, 5, 13, 60, 300, 60)
    hills(ctx, t, 720, hx("8CE99A"), 30, 600, 0, 80)
    floor(ctx, 860, hx("ADB5BD"))
    for k in range(12):
        x = (k * 200 - t * 600) % 2400 - 240
        rrect(ctx, x, 950, 110, 18, 8)
        rgb(ctx, WHITE)
        ctx.fill()
    x = -400 + (1920 + 800) * ease(t / d)
    car(ctx, x, 920, 1.3, t, PINK, 1.2)
    ctx.save()  # big bow on the roof
    ctx.translate(x + 30, 920 - 285 * 1.3 / 1.3 * 0.95)
    for sx in (-1, 1):
        ctx.move_to(0, 0)
        ctx.curve_to(sx * 80, -70, sx * 110, 30, 0, 0)
        fill_line(ctx, YELLOW, 4)
    ctx.restore()
    caption(ctx, "\"It paid for my new car!\"", t, 0.3, 180, 56, INK, YELLOW)


def b_screenshot(ctx, t, d):
    """b3: she doesn't push - she just sends a screenshot of her profits"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("E0C3FC"), hx("C2E9FB"))
    u = eout((t - 0.2) / (d * 0.45))
    x = -300 + (1150 + 300) * u
    ctx.save()
    ctx.translate(x, 500)
    ctx.rotate(0.3 * (1 - u))
    rrect(ctx, -200, -260, 400, 520, 18)
    fill_line(ctx, hx("0F1630"))
    text(ctx, "+ $41,300", 0, -150, 64, MINT)
    ctx.move_to(-160, 150)
    for i in range(21):
        ctx.line_to(-160 + i * 16, 150 - i * 12 - 18 * math.sin(i * 1.3 + t * 2))
    rgb(ctx, MINT)
    ctx.set_line_width(7)
    ctx.stroke()
    text(ctx, "profit this month", 0, 230, 28, WHITE)
    ctx.restore()
    tr = Track([(0, dict(look=(0.8, 0), eye_open=1.0, mouth="smile", mouth_open=0.2)),
                (d * 0.5, dict(look=(1, -0.1), eye_open=1.35, mouth="o", mouth_open=0.7, brow_up=1))],
               x=520, ground=980, scale=0.95)
    BEN.draw(ctx, tr.at(t), t)


def b_could_i(ctx, t, d):
    """b4: 'Could I try it?' - Ben asks the question himself"""
    camera(ctx, t, d, 1.12, 1.0, 960, 500)
    sky(ctx, hx("FFD6A5"), hx("FDFFB6"))
    sun(ctx, 1600, 220, 80, t)
    floor(ctx, 920, hx("CAFFBF"))
    tr = Track([(0, dict(rh=(60, -20), mouth="smile", mouth_open=0.5, look=(0.4, -0.3), brow_up=0.5)),
                (d * 0.5, dict(lean=4, rh=(80, -40)))], x=760, ground=920, scale=1.0)
    BEN.draw(ctx, tr.at(t), t, {"r": lambda c: phone(c, 40, -30, 0.3, t, None, 0)})
    k = pop(t, 0.3, 0.45)
    ctx.save()
    ctx.translate(1300, 380)
    ctx.scale(k, k)
    ctx.rotate(0.03 * math.sin(t * 3))
    rrect(ctx, -260, -100, 520, 200, 50)
    fill_line(ctx, WHITE)
    ctx.move_to(-120, 90)
    ctx.line_to(-220, 170)
    ctx.line_to(-50, 98)
    fill_line(ctx, WHITE)
    text(ctx, "Could I try it?", 0, 22, 62, INK)
    ctx.restore()


def b_careful(ctx, t, d):
    """b5: 'only with money you're comfortable losing' - the scammer who tells you to be careful"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("FFC8DD"), hx("BDE0FE"))
    msgs = [(0.2, "in", "Of course!"), (d * 0.25, "in", "But only with money you're comfortable losing.")]
    phone(ctx, 520, 560, 0.85, t, chat_screen(msgs, t), -3)
    k = pop(t, d * 0.55, 0.5)
    ctx.save()
    ctx.translate(1380, 520)
    ctx.scale(k, k)
    ctx.move_to(0, -260)
    ctx.curve_to(150, -230, 220, -200, 220, -200)
    ctx.curve_to(220, 40, 130, 190, 0, 260)
    ctx.curve_to(-130, 190, -220, 40, -220, -200)
    ctx.curve_to(-220, -200, -150, -230, 0, -260)
    fill_line(ctx, MINT)
    text(ctx, "SAFE?", 0, 30, 90, WHITE, 1, "center", True, 10, INK)
    ctx.restore()
    text(ctx, "...feels safe", 1380, 900, 52, INK, ramp(t, d * 0.7, 0.4))


def b_link(ctx, t, d):
    """b6: not an app store - a link to a website"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("A9DEF9"), hx("E4C1F9"))
    k = pop(t, 0.2, 0.4)
    ctx.save()
    ctx.translate(560, 520)
    ctx.scale(k, k)
    rrect(ctx, -220, -220, 440, 440, 90)
    fill_line(ctx, BLUE)
    text(ctx, "APP", 0, -20, 90, WHITE)
    text(ctx, "STORE", 0, 80, 70, WHITE)
    ctx.restore()
    if t > d * 0.35:
        ctx.move_to(350, 310)
        ctx.line_to(770, 730)
        ctx.move_to(770, 310)
        ctx.line_to(350, 730)
        rgb(ctx, RED)
        ctx.set_line_width(34 * ramp(t, d * 0.35, 0.2))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    k2 = pop(t, d * 0.45, 0.4)
    ctx.save()
    ctx.translate(1350, 520)
    ctx.scale(k2, k2)
    rrect(ctx, -380, -90, 760, 180, 40)
    fill_line(ctx, WHITE)
    text(ctx, "cryptopro-plus.vip", 0, 20, 52, BLUE)
    ctx.restore()
    caption(ctx, "A link, not an app store", t, d * 0.5, 960, 46, INK, YELLOW)


def b_platform(ctx, t, d):
    """b7: a website that looks exactly like a real trading platform - charts, support chat, logo, licence no."""
    camera(ctx, t, d, 1.0, 1.08, 960, 520)
    wallpaper(ctx, t, hx("FEF9EF"), hx("FFE7C2"))
    laptop(ctx, 960, 900, 1.25, t, trade_screen(t, lambda tt: 0.0, rising=True))
    marks = [(560, 280, "charts", d * 0.15), (1380, 280, "support chat", d * 0.35),
             (560, 720, "logo", d * 0.55), (1380, 720, "licence no.", d * 0.7)]
    for x, y, s, t0 in marks:
        k = pop(t, t0, 0.35)
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(k, k)
        rrect(ctx, -170, -40, 340, 80, 22)
        fill_line(ctx, YELLOW, 4)
        text(ctx, s, 0, 14, 34, INK)
        ctx.restore()
    stamp(ctx, 960, 520, 0.9, t, d * 0.85, "FAKE", RED, -10)


def b_deposit(ctx, t, d):
    """b8: Ben starts small - $1,000"""
    camera(ctx, t, d, 1.0, 1.05)
    living_room(ctx, t, night=False)
    laptop(ctx, 1250, 880, 0.9, t, trade_screen(t, lambda tt: 1000 * ramp(tt, d * 0.6, 0.6)))
    for k in range(10):
        u = clamp((t - 0.3 - k * 0.12) / (d * 0.45))
        if 0 < u < 1:
            x = 600 + (1240 - 600) * u
            y = 700 - 300 * math.sin(math.pi * u)
            bill(ctx, x, y, 0.6, u * 4)
    tr = Track([(0, dict(rh=(110, 20), mouth="smile", mouth_open=0.3, look=(1, 0.2)))], x=520, ground=930, scale=0.85)
    BEN.draw(ctx, tr.at(t), t)
    text(ctx, "$1,000", 900, 300, 100, MINT, pop(t, 0.2, 0.4), "center", True, 14, INK)


def b_profit(ctx, t, d):
    """b9: three days later, +$140"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("D8F3DC"), hx("B7E4C7"))
    for k in range(3):
        kk = pop(t, k * d * 0.15, 0.35)
        ctx.save()
        ctx.translate(320, 260 + k * 220)
        ctx.scale(kk, kk)
        rrect(ctx, -130, -80, 260, 160, 20)
        fill_line(ctx, WHITE)
        text(ctx, f"DAY {k + 1}", 0, 18, 56, PURPLE)
        ctx.restore()
    laptop(ctx, 1150, 900, 1.05, t, trade_screen(t, lambda tt: 1000 + 140 * ramp(tt, d * 0.35, d * 0.4)))
    text(ctx, "+$140", 1150, 260, 120, hx("2D6A4F"), pop(t, d * 0.65, 0.4), "center", True, 14, WHITE)


def b_withdraw_ok(ctx, t, d):
    """b10: the withdrawal goes through - real money back in his real bank account"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("90E0EF"), hx("CAF0F8"))
    clouds(ctx, t, 4, 17)
    floor(ctx, 920, hx("B7E4C7"))
    laptop(ctx, 420, 880, 0.7, t, trade_screen(t, lambda tt: 1140))
    ctx.save()  # bank
    ctx.translate(1500, 920)
    ctx.move_to(-260, -360)
    ctx.line_to(0, -480)
    ctx.line_to(260, -360)
    ctx.close_path()
    fill_line(ctx, hx("E9ECEF"))
    for k in range(5):
        ctx.rectangle(-210 + k * 100, -350, 40, 300)
        fill_line(ctx, WHITE, 5)
    rrect(ctx, -280, -50, 560, 50, 6)
    fill_line(ctx, hx("CED4DA"))
    text(ctx, "YOUR BANK", 0, -390, 34, INK)
    ctx.restore()
    for k in range(8):
        u = clamp((t - 0.2 - k * 0.1) / (d * 0.5))
        if 0 < u < 1:
            bill(ctx, 500 + 1000 * u, 600 - 250 * math.sin(math.pi * u), 0.55, -u * 3)
    tr = Track([(0, dict(y=0, mouth="smile", mouth_open=0.4)), (d * 0.55, dict(y=-120, mouth="smile", mouth_open=1.0,
                lh=(-80, -150), rh=(80, -150), squash=1.05)), (d * 0.75, dict(y=0, squash=0.92)), (d, dict(y=0, squash=1.0))],
               x=960, ground=920, scale=0.8)
    BEN.draw(ctx, tr.at(t), t)
    stamp(ctx, 1500, 330, 0.7, t, d * 0.55, "$1,140 RECEIVED", hx("2D6A4F"), 6)


def b_proof(ctx, t, d):
    """b11: now Ben has proof - the app is real, Grace is real, the system works"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFF3B0"), hx("FFD6A5"))
    items = [("The app is real", 0.2), ("Grace is real", d * 0.32), ("The system works", d * 0.6)]
    for i, (s, t0) in enumerate(items):
        k = pop(t, t0, 0.4)
        ctx.save()
        ctx.translate(820, 300 + i * 200)
        ctx.scale(k, k)
        rrect(ctx, -420, -70, 840, 140, 36)
        fill_line(ctx, WHITE)
        ctx.arc(-330, 0, 44, 0, 2 * math.pi)
        fill_line(ctx, MINT)
        ctx.move_to(-352, 0)
        ctx.line_to(-334, 20)
        ctx.line_to(-304, -22)
        rgb(ctx, WHITE)
        ctx.set_line_width(12)
        ctx.stroke()
        text(ctx, s, 40, 22, 60, INK)
        ctx.restore()
    tr = Track([(0, dict(mouth="smile", mouth_open=0.6, rh=(90, -60), brow=-0.2))], x=1580, ground=980, scale=0.9)
    BEN.draw(ctx, tr.at(t), t)


# ---------------------------------------------------------------- act 3
def c_more(ctx, t, d):
    """c1: ten thousand, then thirty"""
    camera(ctx, t, d, 1.0, 1.08)
    sky(ctx, hx("FFADAD"), hx("FFD6A5"))
    for i, (amt, t0, x) in enumerate((("$10,000", 0.2, 600), ("$30,000", d * 0.5, 1320))):
        k = pop(t, t0, 0.4)
        h = (160 if i == 0 else 420) * ease((t - t0) / 0.8)
        for j in range(int(h // 26)):
            ellipse(ctx, x, 920 - j * 26, 150, 34)
            fill_line(ctx, GOLD, 4)
        text(ctx, amt, x, 920 - h - 80, 90, INK, k, "center", True, 12, WHITE)
    floor(ctx, 940, hx("F4A261"))


def c_climb(ctx, t, d):
    """c2: the numbers keep climbing, and only ever climb"""
    camera(ctx, t, d, 1.0, 1.1, 960, 540, 0, -40)
    sky(ctx, hx("03045E"), hx("0077B6"))
    stars(ctx, t, 60, 8)
    ctx.move_to(120, 980)
    pts = []
    for i in range(60):
        x = 120 + i * 28
        y = 980 - (i / 60) ** 1.5 * 820 * ramp(t, 0, d * 0.9) - 14 * math.sin(i * 1.1 + t * 3) * (i % 3 == 0)
        pts.append((x, y))
        ctx.line_to(x, y)
    rgb(ctx, MINT)
    ctx.set_line_width(12)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    x, y = pts[-1]
    ctx.save()  # rocket at the tip
    ctx.translate(x, y)
    ctx.rotate(-0.9)
    rrect(ctx, -30, -80, 60, 140, 30)
    fill_line(ctx, WHITE)
    ctx.arc(0, -30, 14, 0, 2 * math.pi)
    fill_line(ctx, SKY, 4)
    ctx.move_to(-20, 60)
    ctx.line_to(0, 110 + 20 * math.sin(t * 30))
    ctx.line_to(20, 60)
    fill_line(ctx, ORANGE, 4)
    ctx.restore()
    text(ctx, "only up", 1500, 400, 80, YELLOW, pop(t, d * 0.5, 0.4), "center", True, 12, INK)


def c_event(ctx, t, d):
    """c3: 'special event' - bigger deposits, bigger returns, this week only"""
    camera(ctx, t, d, 1.0, 1.04)
    sky(ctx, hx("F72585"), hx("7209B7"))
    for k in range(16):   # spinning light rays
        a = k / 16 * 2 * math.pi + t * 0.6
        ctx.move_to(960, 480)
        ctx.line_to(960 + 1600 * math.cos(a), 480 + 1600 * math.sin(a))
        ctx.line_to(960 + 1600 * math.cos(a + 0.12), 480 + 1600 * math.sin(a + 0.12))
        ctx.close_path()
        rgb(ctx, WHITE, 0.08)
        ctx.fill()
    k = 1 + 0.05 * math.sin(t * 8)
    ctx.save()
    ctx.translate(960, 420)
    ctx.scale(k, k)
    rrect(ctx, -560, -130, 1120, 260, 40)
    fill_line(ctx, YELLOW)
    text(ctx, "SPECIAL EVENT", 0, 20, 120, RED)
    text(ctx, "bigger deposits = bigger returns", 0, 95, 40, INK)
    ctx.restore()
    left = max(0, 7 * 24 * 3600 - int(t * 9000))
    rrect(ctx, 660, 700, 600, 130, 30)
    fill_line(ctx, INK)
    text(ctx, f"{left // 86400}d {left % 86400 // 3600:02d}h {left % 3600 // 60:02d}m {left % 60:02d}s", 960, 788, 64, YELLOW)
    caption(ctx, "This week only", t, d * 0.4, 990, 44, WHITE, PURPLE)


def c_savings(ctx, t, d):
    """c4: savings, then the shop money, then a loan against the house - all flowing into the app"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFE5D9"), hx("FFCAD4"))
    floor(ctx, 900, hx("D8E2DC"))
    srcs = [(300, "SAVINGS", 0.1), (760, "SHOP MONEY", d * 0.3), (1220, "HOME LOAN", d * 0.55)]
    for x, label, t0 in srcs:
        k = pop(t, t0, 0.4)
        ctx.save()
        ctx.translate(x, 700)
        ctx.scale(k, k)
        if label == "HOME LOAN":
            house(ctx, 0, 200, 0.7, t)
        else:
            rrect(ctx, -120, -60, 240, 240, 30)
            fill_line(ctx, GOLD if label == "SAVINGS" else MINT)
        text(ctx, label, 0, -120 if label == "HOME LOAN" else -90, 38, INK, 1, "center", True, 8, WHITE)
        ctx.restore()
        for j in range(6):
            u = ((t - t0 - 0.3) * 0.8 + j / 6) % 1 if t > t0 + 0.3 else 0
            if u > 0:
                bill(ctx, x + (1650 - x) * u, 650 - 260 * math.sin(math.pi * u), 0.45, u * 5)
    laptop(ctx, 1650, 800, 0.55, t, trade_screen(t, lambda tt: 41000 + 300000 * ramp(tt, 0.2, d)))


def c_secret(ctx, t, d):
    """c5: his daughter asks why he seems distracted; Ben hides the phone - 'our little secret'"""
    camera(ctx, t, d, 1.0, 1.06)
    living_room(ctx, t, night=False)
    lamp(ctx, 1700, 880, t)
    td = Track([(0, dict(mouth="o", mouth_open=0.4, look=(-0.8, -0.2), brow_up=0.6, talk=0.0)),
                (d * 0.15, dict(talk=0.9)), (d * 0.45, dict(talk=0.0, mouth="frown", brow=-0.5))],
               x=1300, ground=920, scale=0.75)
    DAUGHTER.draw(ctx, td.at(t), t)
    tb = Track([(0, dict(rh=(60, -20), look=(0, 0.5), mouth="smile", mouth_open=0.2)),
                (d * 0.4, dict(rh=(-150, 120), lean=-4, look=(0.8, -0.2), mouth="grimace", mouth_open=0.3, sweat=1.0)),
                (d, dict(sweat=1.0))], x=700, ground=920, scale=0.95)
    BEN.draw(ctx, tb.at(t), t, {"r": lambda c: phone(c, 40, -30, 0.3, t, None, 0)})
    ctx.save()   # the speech bubble
    k = pop(t, d * 0.1, 0.4)
    ctx.translate(1300, 300)
    ctx.scale(k, k)
    rrect(ctx, -250, -70, 500, 140, 40)
    fill_line(ctx, WHITE)
    text(ctx, "Dad, you OK?", 0, 18, 56, INK)
    ctx.restore()
    msgs = [(d * 0.5, "in", "Let's keep this our little secret"), (d * 0.7, "in", "until we surprise everyone!")]
    phone(ctx, 300, 420, 0.5, t, chat_screen(msgs, t), -8)


def c_vip(ctx, t, d):
    """c5b: customer support congratulates him - upgraded to VIP"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFD60A"), hx("FFC300"))
    confetti(ctx, t, 70, 31)
    msgs = [(0.2, "in", "Congratulations, Mr Ben!"), (d * 0.35, "in", "Your account has been upgraded to VIP.")]
    phone(ctx, 600, 560, 0.85, t, chat_screen(msgs, t, "Support", TEAL), -4)
    k = pop(t, d * 0.4, 0.5)
    ctx.save()
    ctx.translate(1330, 520)
    ctx.rotate(0.1 * math.sin(t * 2))
    ctx.scale(k, k)
    for j in range(10):
        a = -math.pi / 2 + j * math.pi / 5
        r = 260 if j % 2 == 0 else 120
        ctx.line_to(r * math.cos(a), r * math.sin(a))
    ctx.close_path()
    fill_line(ctx, GOLD)
    text(ctx, "VIP", 0, 34, 120, WHITE, 1, "center", True, 12, INK)
    ctx.restore()


def c_million(ctx, t, d):
    """c6: week twelve - the app says $1,200,000"""
    camera(ctx, t, d, 1.0, 1.08)
    sky(ctx, hx("2D6A4F"), hx("74C69D"))
    confetti(ctx, t, 40, 41, (GOLD, YELLOW, WHITE), fall=200)
    laptop(ctx, 960, 960, 1.45, t, trade_screen(t, lambda tt: 1200000 * eout(tt / (d * 0.6)), vip=1.0))
    caption(ctx, "Week twelve", t, 0.2, 120, 46, WHITE, PURPLE)


def c_not_real(ctx, t, d):
    """c7: none of those numbers were ever real"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("495057"), hx("868E96"))
    laptop(ctx, 960, 960, 1.45, t, trade_screen(t, lambda tt: 1200000))
    u = ramp(t, d * 0.3, d * 0.5)
    for k in range(30):   # the screen crumbles into pixels
        rnd = random.Random(k)
        x = 600 + rnd.uniform(0, 720)
        y0 = 450 + rnd.uniform(0, 380)
        ctx.rectangle(x, y0 + 900 * u * u * rnd.uniform(0.6, 1.4), 26, 26)
        rgb(ctx, rnd.choice((MINT, WHITE, hx("0F1630"))), 1 - u * 0.6)
        ctx.fill()
    text(ctx, "NOT REAL", 960, 200, 140, RED, pop(t, d * 0.25, 0.4), "center", True, 16, WHITE)


def c_typing(ctx, t, d):
    """c7b: no trading - just someone typing in the number that keeps Ben depositing"""
    camera(ctx, t, d, 1.0, 1.06)
    wallpaper(ctx, t, hx("2B2D42"), hx("3A3D5C"))
    floor(ctx, 860, hx("4A4E69"))
    rrect(ctx, 420, 520, 1080, 60, 10)
    fill_line(ctx, hx("6D6875"))
    tr = Track([(0, dict(rh=(60, -10), lh=(-60, -10), look=(0, 0.6), mouth="flat", brow=-0.6))],
               x=760, ground=860, scale=0.85, legs=0)
    tr2 = dict(tr.at(t))
    tr2["rh"] = (60 + 12 * math.sin(t * 20), -10)
    tr2["lh"] = (-60 + 12 * math.sin(t * 20 + 2), -10)
    WORKER.draw(ctx, tr2, t)
    rrect(ctx, 1000, 220, 560, 300, 14)
    fill_line(ctx, hx("0F1630"))
    s = typed("UPDATE balance\n SET 1,200,000\n WHERE user='Ben';", t, 0.3, 18)
    for i, ln in enumerate(s.split("\n")):
        text(ctx, ln, 1030, 290 + i * 60, 38, MINT, 1, "left", False)
    if int(t * 2) % 2:
        rrect(ctx, 1030 + 18 * len(s.split("\n")[-1]), 300 + (len(s.split("\n")) - 1) * 60, 18, 30, 2)
        rgb(ctx, MINT)
        ctx.fill()
    for lab, x, t0 in (("no trading", 300, d * 0.4), ("no uncle", 300, d * 0.55), ("no market", 300, d * 0.7)):
        k = pop(t, t0, 0.35)
        ctx.save()
        ctx.translate(x, 260 + (t0 / d - 0.4) * 900)
        ctx.scale(k, k)
        rrect(ctx, -170, -40, 340, 80, 24)
        fill_line(ctx, RED, 4)
        text(ctx, lab, 0, 14, 38, WHITE)
        ctx.restore()


def c_money_path(ctx, t, d):
    """c8: each dollar left at once - converted to a stablecoin, passed through a chain of wallets, gone"""
    camera(ctx, t, d, 1.0, 1.04, 960, 540, -80)
    sky(ctx, hx("caf0f8"), hx("90e0ef"))
    xs = [200, 560, 860, 1160, 1460, 1760]
    bill(ctx, xs[0], 540, 1.0, 0.1 * math.sin(t * 2))
    coin(ctx, xs[1], 540, 80, t, 0, MINT, "T")
    text(ctx, "stablecoin", xs[1], 660, 30, INK)
    for i, x in enumerate(xs[2:5]):
        wallet_box(ctx, x, 540, 1.0, t, (PURPLE, PINK, BLUE)[i], f"wallet {i + 1}")
    for i in range(5):
        a = ramp(t, i * d * 0.12, 0.3)
        if a > 0:
            arrow(ctx, xs[i] + 100, 540, xs[i] + 100 + (xs[i + 1] - xs[i] - 200) * a, 540, INK, 10, 26)
    u = ((t * 0.7) % 1)
    coin(ctx, xs[0] + (xs[4] - xs[0]) * u, 420 - 60 * math.sin(u * 12), 26, t, t * 8, GOLD)
    # the vanishing point
    for k in range(6):
        ctx.arc(xs[5], 540, 30 + k * 26 + 10 * math.sin(t * 4 - k), 0, 2 * math.pi)
        rgb(ctx, INK, 0.6 - k * 0.09)
        ctx.set_line_width(8)
        ctx.stroke()
    text(ctx, "GONE", xs[5], 760, 70, RED, pop(t, d * 0.7, 0.4), "center", True, 10, WHITE)
