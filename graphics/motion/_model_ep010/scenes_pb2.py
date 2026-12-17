"""Ep. 010 'The Wrong Number' - scenes, part 2 (acts 4-8 and the ending)."""
import math
import random

import cairo

from toon import *  # noqa: F401,F403
from scenes_pb1 import BEN, GRACE, WORKER, GUARD, GOLF_TXT, living_room


def popup(ctx, x, y, w, h, t, t0, title, body, col=RED):
    k = pop(t, t0, 0.4)
    if k <= 1e-3:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -w / 2 + 10, -h / 2 + 10, w, h, 26)
    rgb(ctx, INK, 0.85)
    ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 26)
    fill_line(ctx, WHITE)
    rrect(ctx, -w / 2, -h / 2, w, 80, 26)
    fill_line(ctx, col)
    text(ctx, title, 0, -h / 2 + 56, 40, WHITE)
    for i, ln in enumerate(wrap(ctx, body, w - 80, 36, False)):
        text(ctx, ln, 0, -h / 2 + 140 + i * 46, 36, INK, 1, "center", False)
    ctx.restore()


# ---------------------------------------------------------------- act 4
def d_withdraw(ctx, t, d):
    """d1: week thirteen - Ben wants to take some profit out; finger on WITHDRAW"""
    camera(ctx, t, d, 1.0, 1.12, 960, 600)
    wallpaper(ctx, t, hx("FFF1E6"), hx("FDE2E4"))
    laptop(ctx, 960, 960, 1.35, t, trade_screen(t, lambda tt: 1200000, vip=1.0))
    k = 1 + 0.06 * math.sin(t * 6)
    ctx.save()
    ctx.translate(960, 760)
    ctx.scale(k, k)
    rrect(ctx, -230, -55, 460, 110, 40)
    fill_line(ctx, MINT)
    text(ctx, "WITHDRAW", 0, 20, 58, WHITE, 1, "center", True, 8, INK)
    ctx.restore()
    hy = 1150 - 300 * ramp(t, 0.3, d * 0.5)
    ctx.save()  # a big cartoon hand coming in to press
    ctx.translate(1060, hy)
    ellipse(ctx, 0, 0, 90, 110)
    fill_line(ctx, hx("F2A86A"))
    rrect(ctx, -26, -190, 52, 170, 26)
    fill_line(ctx, hx("F2A86A"))
    ctx.restore()
    caption(ctx, "Week thirteen", t, 0.2, 120, 46, WHITE, PURPLE)


def d_tax(ctx, t, d):
    """d2: 'withdrawals above a certain size need a 20% tax, paid upfront'"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFB3C1"), hx("FF8FAB"))
    laptop(ctx, 960, 1000, 1.4, t, trade_screen(t, lambda tt: 1200000))
    popup(ctx, 960, 470, 860, 380, t, 0.3, "WITHDRAWAL BLOCKED", "Withdrawals above $50,000 require a 20% tax, paid upfront.")
    text(ctx, "20%", 1520, 250, 150, RED, pop(t, d * 0.5, 0.4), "center", True, 16, WHITE)


def d_scale(ctx, t, d):
    """d3: $1.2 million on the screen vs $240,000 to unlock it - a seesaw that tips"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("BDE0FE"), hx("A2D2FF"))
    floor(ctx, 920, hx("CDB4DB"))
    tip = math.radians(-12 * ease(t / (d * 0.6)) + 1.5 * math.sin(t * 2))
    ctx.move_to(960, 920)
    ctx.line_to(900, 760)
    ctx.line_to(1020, 760)
    ctx.close_path()
    fill_line(ctx, DARK)
    ctx.save()
    ctx.translate(960, 750)
    ctx.rotate(tip)
    rrect(ctx, -640, -20, 1280, 40, 20)
    fill_line(ctx, hx("8D5A3B"))
    ctx.save()
    ctx.translate(-480, -20)
    rrect(ctx, -200, -220, 400, 220, 30)
    fill_line(ctx, MINT)
    text(ctx, "$1,200,000", 0, -130, 58, INK)
    text(ctx, "on the screen", 0, -60, 34, INK)
    ctx.restore()
    ctx.save()
    ctx.translate(480, -20)
    rrect(ctx, -170, -150, 340, 150, 30)
    fill_line(ctx, CORAL)
    text(ctx, "$240,000", 0, -80, 54, WHITE)
    text(ctx, "to unlock it", 0, -30, 30, WHITE)
    ctx.restore()
    ctx.restore()
    caption(ctx, "...starts to feel reasonable", t, d * 0.55, 160, 46, INK, YELLOW)


def d_borrow(ctx, t, d):
    """d4: he borrows it, he pays"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("E9EDC9"), hx("CCD5AE"))
    floor(ctx, 920, hx("D4A373"))
    ctx.save()  # loan papers being signed
    ctx.translate(560, 560)
    ctx.rotate(-0.06)
    rrect(ctx, -220, -280, 440, 560, 14)
    fill_line(ctx, WHITE)
    text(ctx, "LOAN AGREEMENT", 0, -200, 40, INK)
    for i in range(6):
        ctx.rectangle(-170, -140 + i * 50, 340, 10)
    rgb(ctx, GREY, 0.6)
    ctx.fill()
    s = ramp(t, 0.3, d * 0.4)
    ctx.move_to(-150, 200)
    for i in range(int(40 * s)):
        ctx.line_to(-150 + i * 7, 200 + 18 * math.sin(i * 0.9))
    rgb(ctx, BLUE)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.restore()
    for k in range(10):
        u = clamp((t - d * 0.45 - k * 0.08) / (d * 0.4))
        if 0 < u < 1:
            bill(ctx, 800 + 700 * u, 600 - 240 * math.sin(math.pi * u), 0.55, u * 6)
    laptop(ctx, 1500, 880, 0.6, t, trade_screen(t, lambda tt: 1200000))
    text(ctx, "PAID: $240,000", 1500, 300, 64, RED, pop(t, d * 0.75, 0.4), "center", True, 10, WHITE)


def d_frozen(ctx, t, d):
    """d5: then the account is frozen - 'verification fee'"""
    camera(ctx, t, d, 1.04, 1.0)
    sky(ctx, hx("A8DADC"), hx("E0FBFC"))
    for k in range(40):   # snowflakes
        rnd = random.Random(k)
        x = (rnd.uniform(0, 1920) + 20 * math.sin(t + k)) % 1920
        y = (rnd.uniform(0, 1080) + 70 * t) % 1080
        ctx.arc(x, y, rnd.uniform(3, 7), 0, 2 * math.pi)
        rgb(ctx, WHITE, 0.9)
        ctx.fill()
    laptop(ctx, 700, 960, 1.15, t, trade_screen(t, lambda tt: 1200000, frozen=True))
    msgs = [(d * 0.3, "in", "Suspicious activity detected."), (d * 0.55, "in", "A verification fee of $85,000 will release your account.")]
    phone(ctx, 1500, 540, 0.8, t, chat_screen(msgs, t, "Support", TEAL), 4)


def d_grace_help(ctx, t, d):
    """d6: Grace is worried about him; she'll help pay part of the fee"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFC6FF"), hx("FFADAD"))
    msgs = [(0.2, "in", "Oh no, I'm so worried about you"), (d * 0.4, "in", "I'll help pay part of the fee, ok?")]
    phone(ctx, 560, 560, 0.85, t, chat_screen(msgs, t), -4)
    tr = Track([(0, dict(mouth="frown", brow=-0.9, lh=(-20, -60), rh=(20, -60), talk=0)),
                (d * 0.4, dict(mouth="smile", mouth_open=0.4, talk=0.8, brow=-0.4, rh=(110, 0)))],
               x=1380, ground=960, scale=0.9)
    GRACE.draw(ctx, tr.at(t), t)


def d_last(ctx, t, d):
    """d7: that's the last thing she ever says - the chat goes grey"""
    camera(ctx, t, d, 1.0, 1.1)
    u = ramp(t, d * 0.2, d * 0.6)
    sky(ctx, mix(hx("FFC6FF"), hx("6C757D"), u), mix(hx("FFADAD"), hx("343A40"), u))
    msgs = [(0, "in", "I'll help pay part of the fee, ok?")]
    phone(ctx, 960, 560, 1.1, t, chat_screen(msgs, t, "Grace", mix(PINK, GREY, u)), 0)
    text(ctx, "last seen: never", 960, 1010, 46, WHITE, ramp(t, d * 0.6, 0.4), "center", True, 8, INK)


def d_gone(ctx, t, d):
    """d8: week fourteen - the app stops loading, the number is disconnected, the picture is gone"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("343A40"), hx("6C757D"))

    def loading(c, w, h):
        rgb(c, hx("0F1630"))
        c.paint()
        for k in range(8):
            a = k / 8 * 2 * math.pi + t * 4
            c.arc(w / 2 + 70 * math.cos(a), h / 2 + 70 * math.sin(a), 14, 0, 2 * math.pi)
            rgb(c, WHITE, (k + 1) / 8)
            c.fill()
        text(c, "Unable to connect", w / 2, h - 60, 30, GREY)
    laptop(ctx, 520, 880, 0.75, t, loading)

    def disc(c, w, h):
        rgb(c, hx("F8F9FA"))
        c.paint()
        text(c, "Calling Grace...", w / 2, 160, 30, INK)
        text(c, "This number is", w / 2, 300, 30, RED)
        text(c, "not in service", w / 2, 340, 30, RED)
        c.arc(w / 2, 450, 44, 0, 2 * math.pi)
        rgb(c, RED)
        c.fill()
    phone(ctx, 1150, 560, 0.55, t, disc, 3)
    a = 1 - ramp(t, d * 0.4, d * 0.4)   # the profile picture fades away
    ctx.save()
    ctx.translate(1600, 520)
    rrect(ctx, -170, -170, 340, 340, 170)
    fill_line(ctx, hx("FFE0EC"), 6, a)
    GRACE.draw(ctx, dict(x=0, ground=210, scale=0.55, mouth="smile", mouth_open=0.3, legs=0), t) if a > 0.05 else None
    ctx.restore()
    caption(ctx, "Week fourteen", t, 0.2, 120, 46, WHITE, PURPLE)


def d_broke(ctx, t, d):
    """d9: Ben has lost everything he sent, and much of what he borrowed"""
    camera(ctx, t, d, 1.0, 1.07)
    living_room(ctx, t, night=True)
    ctx.save()  # rain cloud over Ben
    ctx.translate(820, 260)
    cloud(ctx, -120, 0, 1.5, hx("6C757D"))
    for k in range(14):
        x = -120 + (k * 23) % 300
        y = 60 + ((t * 600 + k * 70) % 500)
        ctx.move_to(x, y)
        ctx.line_to(x - 6, y + 26)
    rgb(ctx, hx("74C0FC"))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    tr = Track([(0, dict(mouth="wobble", brow=-1, look=(0, 0.8), lh=(-60, 40), rh=(60, 40), eye_open=0.8, head_tilt=-8))],
               x=820, ground=900, scale=0.9)
    BEN.draw(ctx, tr.at(t), t)
    ctx.save()  # broken piggy bank
    ctx.translate(1350, 860)
    for sx, rot in ((-1, -0.4), (1, 0.4)):
        ctx.save()
        ctx.translate(sx * (40 + 6 * math.sin(t * 2)), 0)
        ctx.rotate(rot)
        ctx.arc(0, 0, 120, math.pi * (0.5 if sx > 0 else 1.5), math.pi * (1.5 if sx > 0 else 2.5))
        ctx.close_path()
        fill_line(ctx, hx("FF9EBB"))
        ctx.restore()
    ctx.restore()
    text(ctx, "$0", 1350, 600, 120, RED, pop(t, d * 0.4, 0.4), "center", True, 14, WHITE)


def d_recovery(ctx, t, d):
    """d10: weeks later - a 'recovery' company offers to get the crypto back, for a fee"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFD166"), hx("EF476F"))
    msgs = [(0.3, "in", "We recover stolen crypto. 98% success rate!"),
            (d * 0.35, "in", "Our fee: just $9,500 upfront.")]
    phone(ctx, 600, 560, 0.85, t, chat_screen(msgs, t, "CryptoRecovery Pros", BLUE), -4, buzz=1.0 if t < 0.8 else 0)
    k = pop(t, d * 0.5, 0.4)   # a fishing hook dangling a coin
    ctx.save()
    ctx.translate(1400, 0)
    ctx.move_to(0, 0)
    ctx.line_to(20 * math.sin(t * 2), 600 * k)
    rgb(ctx, INK)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.translate(20 * math.sin(t * 2), 600 * k)
    ctx.arc(0, 50, 50, 0, math.pi)
    ctx.set_line_width(12)
    ctx.stroke()
    coin(ctx, -40, 110, 50, t, t * 3)
    ctx.restore()
    caption(ctx, "A few weeks later...", t, 0.1, 120, 44, INK, YELLOW)


def d_fbi_warn(ctx, t, d):
    """d11: the FBI warns about recovery scams - one more way to take whatever is left"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("1D3557"), hx("457B9D"))
    k = pop(t, 0.2, 0.5)
    ctx.save()
    ctx.translate(960, 480)
    ctx.scale(k, k)
    ctx.rotate(0.04 * math.sin(t * 2))
    ctx.move_to(0, -300)
    ctx.line_to(320, 260)
    ctx.line_to(-320, 260)
    ctx.close_path()
    fill_line(ctx, YELLOW, 10)
    text(ctx, "!", 0, 170, 280, INK)
    ctx.restore()
    rrect(ctx, 460, 820, 1000, 120, 30)
    fill_line(ctx, WHITE)
    text(ctx, "RECOVERY SCAMS", 960, 900, 70, RED)
    source(ctx, "FBI IC3 · 2025 Internet Crime Report")


# ---------------------------------------------------------------- act 5
def e_who(ctx, t, d):
    """e1: so who was Grace? (the profile behind a question mark)"""
    camera(ctx, t, d, 1.08, 1.0)
    sky(ctx, hx("7209B7"), hx("3A0CA3"))
    stars(ctx, t, 50, 12)
    GRACE.draw(ctx, dict(x=960, ground=1000, scale=1.0, mouth="smile", mouth_open=0.3, look=(0, 0)), t)
    text(ctx, "?", 1440 + 10 * math.sin(t * 3), 450, 300, YELLOW, pop(t, 0.3, 0.4), "center", True, 18, INK)
    text(ctx, "?", 480 + 10 * math.sin(t * 3 + 1), 520, 200, PINK, pop(t, 0.5, 0.4), "center", True, 14, INK)


def e_skip(ctx, t, d):
    """e2: the part most videos skip - a curtain pulls back"""
    camera(ctx, t, d, 1.0, 1.05)
    wallpaper(ctx, t, hx("2B2D42"), hx("343650"))
    text(ctx, "THE PART MOST VIDEOS SKIP", 960, 560, 80, YELLOW, ramp(t, d * 0.3, 0.4), "center", True, 12, INK)
    u = ramp(t, 0.2, d * 0.7)
    for side in (-1, 1):
        ctx.save()
        x = 960 + side * (480 + 700 * u)
        ctx.translate(x, 0)
        ctx.rectangle(-480, -100, 960, 1300)
        rgb(ctx, hx("C1121F"))
        ctx.fill()
        for k in range(8):
            ctx.move_to(-480 + k * 120 + 20 * math.sin(t * 2 + k), -100)
            ctx.line_to(-480 + k * 120 + 20 * math.sin(t * 2 + k + 1), 1200)
        rgb(ctx, hx("780000"))
        ctx.set_line_width(14)
        ctx.stroke()
        ctx.restore()


def e_mask(ctx, t, d):
    """e3: Grace was a script - a character on a stick, played in shifts by different people"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("F1C0E8"), hx("CFBAF0"))
    floor(ctx, 930, hx("A3C4F3"))
    shift = int(t / (d / 3)) % 3
    cols = [("worker", hx("0FA3B1")), ("worker", hx("FF9F1C")), ("worker", hx("8338EC"))]
    p = Puppet("worker", 10 + shift, top=["0FA3B1", "FF9F1C", "8338EC"][shift], hair=["short", "bob", "short"][shift],
               hair_col=["1B1A2E", "3D2C2E", "7A3E1D"][shift], glasses=shift != 1)
    p.draw(ctx, dict(x=760, ground=930, scale=0.85, mouth="flat", brow=-0.5, rh=(70, -170), look=(0.5, -0.4)), t)
    hxp, hyp = 760 + (92 + 70) * 0.85, 930 + (-188 - 170 - 138) * 0.85
    ctx.move_to(hxp, hyp)
    ctx.line_to(hxp + 120, hyp - 220)
    rgb(ctx, hx("8D5A3B"))
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.save()   # the 'Grace' cutout on a stick
    ctx.translate(hxp + 150, hyp - 200)
    ctx.rotate(0.08 * math.sin(t * 2))
    rrect(ctx, -170, -230, 340, 380, 30)
    fill_line(ctx, WHITE)
    GRACE.draw(ctx, dict(x=0, ground=200, scale=0.62, mouth="smile", mouth_open=0.45, legs=0), t)
    ctx.restore()
    rrect(ctx, 1400, 160, 380, 130, 26)
    fill_line(ctx, INK)
    text(ctx, f"SHIFT {shift + 1}", 1590, 245, 64, YELLOW)
    caption(ctx, "A character, played in shifts", t, 0.3, 1010, 44, INK, YELLOW)


def e_job_ad(ctx, t, d):
    """e4: a job ad - customer service, good salary, flights paid"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("CAFFBF"), hx("9BF6FF"))
    k = pop(t, 0.2, 0.5)
    ctx.save()
    ctx.translate(1180, 500)
    ctx.scale(k, k)
    ctx.rotate(-0.03)
    rrect(ctx, -420, -330, 840, 660, 30)
    fill_line(ctx, WHITE)
    rrect(ctx, -420, -330, 840, 130, 30)
    fill_line(ctx, BLUE)
    text(ctx, "WE'RE HIRING!", 0, -245, 66, WHITE)
    for i, (s, col) in enumerate((("Customer service", INK), ("Good salary", hx("2D6A4F")), ("Flights paid", PURPLE))):
        kk = pop(t, 0.5 + i * d * 0.15, 0.3)
        ctx.save()
        ctx.translate(-300, -90 + i * 140)
        ctx.scale(kk, kk)
        ctx.arc(0, 0, 32, 0, 2 * math.pi)
        fill_line(ctx, MINT, 4)
        text(ctx, s, 70, 18, 56, col, 1, "left")
        ctx.restore()
    rrect(ctx, -160, 230, 320, 80, 30)
    fill_line(ctx, YELLOW)
    text(ctx, "APPLY NOW", 0, 285, 44, INK)
    ctx.restore()
    tr = Track([(0, dict(mouth="smile", mouth_open=0.5, look=(1, -0.2), rh=(90, -40), brow_up=0.5))],
               x=400, ground=980, scale=0.85)
    WORKER.draw(ctx, tr.at(t), t)


def e_compound(ctx, t, d):
    """e5: Cambodia, Myanmar or Laos - driven to a compound: high walls, barbed wire, guards"""
    camera(ctx, t, d, 1.0, 1.08, 960, 600)
    sky(ctx, hx("F4A261"), hx("E76F51"))
    sun(ctx, 1600, 260, 90, t, hx("FFD166"))
    hills(ctx, t, 640, hx("2A9D8F"), 50, 700)
    for x in (180, 1750):
        palm(ctx, x, 860, 0.9, t)
    dorm(ctx, 620, 860, 720, 330, t)
    tower(ctx, 1500, 860, t)
    floor(ctx, 860, hx("BC6C25"))
    wall(ctx, -400, 2320, 980, 200, t)
    x = -300 + 900 * ease(t / (d * 0.6))   # the van arriving
    car(ctx, x, 1060, 0.9, t, hx("F8F9FA"), 1.0 - ramp(t, d * 0.55, 0.3))
    for g, gx in enumerate((1180, 1340)):
        GUARD.draw(ctx, dict(x=gx, ground=860, scale=0.42, brow=1, mouth="flat", look=(-0.6, 0.2)), t + g)
    caption(ctx, "Cambodia  ·  Myanmar  ·  Laos", t, 0.3, 120, 46, WHITE, INK)


def e_passport(ctx, t, d):
    """e6: passport taken, a growing 'debt for the flight', a daily target"""
    camera(ctx, t, d, 1.0, 1.05)
    wallpaper(ctx, t, hx("3D405B"), hx("4A4E69"))
    floor(ctx, 900, hx("2B2D42"))
    u = ramp(t, 0.2, d * 0.35)
    GUARD.draw(ctx, dict(x=1300, ground=900, scale=0.85, brow=1, mouth="flat", lh=(-160 * u, 60 - 60 * u), look=(-0.8, 0)), t)
    WORKER.draw(ctx, dict(x=560, ground=900, scale=0.85, brow=-1, mouth="frown", rh=(150 * (1 - u), 60), look=(0.8, 0)), t)
    passport(ctx, 560 + 240 + (1300 - 140 - 800) * u, 640, 0.6, 0.3 * math.sin(t * 2))
    debt = 2000 + 8000 * ramp(t, d * 0.3, d * 0.6)
    rrect(ctx, 120, 120, 520, 160, 24)
    fill_line(ctx, WHITE)
    text(ctx, "FLIGHT DEBT", 380, 180, 36, INK)
    text(ctx, f"${debt:,.0f}", 380, 250, 60, RED)
    rrect(ctx, 1280, 120, 520, 160, 24)
    fill_line(ctx, YELLOW)
    text(ctx, "TODAY'S TARGET", 1540, 180, 36, INK)
    text(ctx, f"{int(3 + 7 * ramp(t, d * 0.4, d * 0.5))} victims", 1540, 250, 56, INK)


def e_manual(ctx, t, d):
    """e7: a manual on the desk - day one, day ten, day thirty. Ben's story was written in advance."""
    camera(ctx, t, d, 1.0, 1.06)
    wallpaper(ctx, t, hx("DEE2FF"), hx("CBD2FF"))
    hl = min(2, int(t / (d * 0.22)))
    manual(ctx, 960, 540, 1.15, t, ("DAY 1   Wrong number", "DAY 10  Mention the uncle", "DAY 30  The special event"), hl)
    if t > d * 0.75:
        stamp(ctx, 1500, 860, 0.7, t, d * 0.75, "WRITTEN BEFORE BEN REPLIED", PURPLE, -6)


def e_hundreds(ctx, t, d):
    """e8: hundreds of thousands of people trafficked into these compounds (UN human rights office)"""
    camera(ctx, t, d, 1.0, 1.12)
    sky(ctx, hx("FFE5EC"), hx("FFC2D1"))
    n = int(40 + 760 * ease(t / (d * 0.8)))
    rnd = random.Random(2)
    for k in range(n):
        x = 60 + (k % 40) * 46
        y = 200 + (k // 40) * 44
        c = rnd.choice((TEAL, ORANGE, PURPLE, BLUE, PINK))
        ctx.arc(x, y - 14, 10, 0, 2 * math.pi)
        rgb(ctx, hx("D9A27A"))
        ctx.fill()
        rrect(ctx, x - 12, y - 2, 24, 26, 8)
        rgb(ctx, c)
        ctx.fill()
    rrect(ctx, 360, 860, 1200, 140, 30)
    fill_line(ctx, WHITE)
    text(ctx, "hundreds of thousands of people", 960, 950, 58, INK)
    source(ctx, "UN OHCHR · 'A wicked problem' · Feb 2026")


def e_never_heard(ctx, t, d):
    """e9: nearly three quarters of survivors had never heard of these places"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("E0FBFC"), hx("C2DFE3"))
    u = ease(t / (d * 0.6))
    ctx.move_to(760, 540)
    ctx.arc(760, 540, 300, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.74 * u)
    ctx.close_path()
    fill_line(ctx, CORAL)
    ctx.move_to(760, 540)
    ctx.arc(760, 540, 300, -math.pi / 2 + 2 * math.pi * 0.74 * u, -math.pi / 2 + 2 * math.pi * u)
    ctx.close_path()
    fill_line(ctx, hx("BCE7E9"))
    text(ctx, "~3/4", 760, 570, 110, WHITE, ramp(t, d * 0.4, 0.4), "center", True, 12, INK)
    for i, s in enumerate(("had never heard of", "scam compounds", "before they were inside one")):
        text(ctx, s, 1420, 440 + i * 80, 52, INK, ramp(t, d * 0.45 + i * 0.25, 0.4))
    source(ctx, "UN OHCHR · survivor interviews · Feb 2026")


def e_both(ctx, t, d):
    """e9b: Ben was robbed by someone who was also a prisoner"""
    camera(ctx, t, d, 1.0, 1.06)
    for side, (top, bot) in ((0, (hx("3A0CA3"), hx("7209B7"))), (1, (hx("1D3557"), hx("457B9D")))):
        ctx.save()
        ctx.rectangle(side * 960, -200, 960, 1500)
        ctx.clip()
        sky(ctx, top, bot)
        ctx.restore()
    BEN.draw(ctx, dict(x=480, ground=950, scale=0.85, mouth="frown", brow=-1, look=(0.6, 0)), t)
    WORKER.draw(ctx, dict(x=1440, ground=950, scale=0.85, mouth="frown", brow=-1, look=(-0.6, 0)), t + 1)
    for side in (0, 1):
        for b in range(7):
            x = side * 960 + 120 + b * 120 + 8 * math.sin(t * 1.5 + b)
            ctx.move_to(x, 140)
            ctx.line_to(x, 960)
        rgb(ctx, hx("ADB5BD"), 0.85)
        ctx.set_line_width(14)
        ctx.stroke()
    ctx.move_to(960, 0)
    ctx.line_to(960, 1080)
    rgb(ctx, WHITE)
    ctx.set_line_width(10)
    ctx.stroke()
    text(ctx, "VICTIM", 480, 140, 70, WHITE, 1, "center", True, 10, INK)
    text(ctx, "ALSO A VICTIM", 1440, 140, 70, WHITE, 1, "center", True, 10, INK)


# ---------------------------------------------------------------- act 6
def f_indictment(ctx, t, d):
    """f1: October 2025, New York - an indictment is unsealed"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("8ECAE6"), hx("CDEFFF"))
    clouds(ctx, t, 4, 21)
    city(ctx, t, 900, False, 9, (hx("ADB5BD"), hx("CED4DA"), hx("A5A58D"), hx("B7B7A4")))
    ctx.save()  # courthouse
    ctx.translate(960, 980)
    ctx.move_to(-380, -420)
    ctx.line_to(0, -560)
    ctx.line_to(380, -420)
    ctx.close_path()
    fill_line(ctx, hx("F8F9FA"))
    for k in range(6):
        ctx.rectangle(-330 + k * 125, -410, 50, 350)
        fill_line(ctx, WHITE, 5)
    rrect(ctx, -410, -60, 820, 60, 6)
    fill_line(ctx, hx("DEE2E6"))
    text(ctx, "U.S. DISTRICT COURT", 0, -455, 30, INK)
    ctx.restore()
    u = ramp(t, d * 0.3, d * 0.5)   # the unsealed paper rolling down
    ctx.save()
    ctx.translate(1520, 200)
    rrect(ctx, -170, 0, 340, 600 * u + 40, 10)
    fill_line(ctx, WHITE)
    text(ctx, "INDICTMENT", 0, 70, 36, RED, u)
    text(ctx, "UNSEALED", 0, 120, 30, INK, u)
    ctx.restore()
    caption(ctx, "October 2025  ·  New York", t, 0.3, 120, 44, WHITE, NAVY)
    source(ctx, "U.S. DOJ · EDNY · 14 Oct 2025")


def f_group(ctx, t, d):
    """f2: Prince Group - banks, real estate, an airline, philanthropy"""
    camera(ctx, t, d, 1.0, 1.06, 960, 540, 60)
    sky(ctx, hx("FFDDD2"), hx("FFE8D6"))
    sun(ctx, 300, 200, 70, t)
    labs = [("BANK", 360, 520, NAVY), ("REAL ESTATE", 820, 680, PURPLE), ("AIRLINE", 1280, 440, BLUE), ("CHARITY", 1650, 360, PINK)]
    for i, (lab, x, h, col) in enumerate(labs):
        k = ease((t - i * d * 0.12) / 0.6) if t > i * d * 0.12 else 0
        building(ctx, x - 150, 940, 300, h * k + 1, t, col, YELLOW, 30 + i)
        if k > 0.5:
            text(ctx, lab, x, 940 - h * k - 30, 40, INK, (k - 0.5) * 2, "center", True, 8, WHITE)
    plane(ctx, 1250 + 70 * t, 150, 0.45, t)   # flies forward, never in reverse
    floor(ctx, 940, hx("CB997E"))
    caption(ctx, "One of the biggest business names in Cambodia", t, d * 0.5, 1020, 40, INK, YELLOW)


def f_behind(ctx, t, d):
    """f3: prosecutors allege: behind the towers, at least ten forced-labour scam compounds"""
    camera(ctx, t, d, 1.0, 1.08)
    sky(ctx, hx("240046"), hx("5A189A"))
    stars(ctx, t, 60, 14)
    u = ramp(t, 0.2, d * 0.5)
    ctx.save()   # towers slide aside like a curtain
    ctx.translate(-700 * u, 0)
    for i, col in enumerate((NAVY, PURPLE, BLUE, PINK)):
        building(ctx, 260 + i * 330, 1000, 280, 650, t, col, YELLOW, 40 + i, True)
    ctx.restore()
    for k in range(10):
        kk = pop(t, d * 0.4 + k * 0.12, 0.3)
        x = 700 + (k % 5) * 240
        y = 420 + (k // 5) * 300
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(kk * 0.5, kk * 0.5)
        ctx.rectangle(-150, -120, 300, 240)
        fill_line(ctx, hx("8E8BA8"))
        for b in range(5):
            ctx.move_to(-130 + b * 65, -120)
            ctx.line_to(-130 + b * 65, -150)
        rgb(ctx, INK)
        ctx.set_line_width(6)
        ctx.stroke()
        text(ctx, str(k + 1), 0, 30, 90, YELLOW)
        ctx.restore()
    caption(ctx, "At least 10 compounds (alleged)", t, d * 0.5, 1010, 44, WHITE, RED)
    source(ctx, "U.S. DOJ indictment · Chen Zhi · Oct 2025")


def f_phone_farm(ctx, t, d):
    """f4: a phone farm - racks of around 1,250 phones, each one a fake person"""
    camera(ctx, t, d, 1.15, 1.0)
    wallpaper(ctx, t, hx("212529"), hx("2B3035"))
    phone_rack(ctx, 160, 140, 26, 9, t, 3, 62)
    n = int(1250 * ease(t / (d * 0.7)))
    rrect(ctx, 560, 840, 800, 150, 30)
    fill_line(ctx, YELLOW)
    text(ctx, f"~{n:,} phones", 960, 945, 84, INK)
    source(ctx, "U.S. DOJ indictment (photo exhibit)")


def f_thirty(ctx, t, d):
    """f5: prosecutors say Chen boasted of $30 million a day"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("2D6A4F"), hx("52B788"))
    rnd = random.Random(7)
    for k in range(60):
        x = rnd.uniform(0, 1920)
        y = (rnd.uniform(-1080, 0) + t * rnd.uniform(200, 400)) % 1300 - 150
        bill(ctx, x, y, rnd.uniform(0.4, 0.8), t * rnd.uniform(-2, 2) + k)
    ctx.save()   # a clock whose hands spin fast
    ctx.translate(960, 460)
    ctx.arc(0, 0, 220, 0, 2 * math.pi)
    fill_line(ctx, WHITE, 10)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        ctx.move_to(180 * math.cos(a), 180 * math.sin(a))
        ctx.line_to(200 * math.cos(a), 200 * math.sin(a))
    rgb(ctx, INK)
    ctx.set_line_width(8)
    ctx.stroke()
    for L, sp in ((150, 6.0), (110, 0.5)):
        a = t * sp - math.pi / 2
        ctx.move_to(0, 0)
        ctx.line_to(L * math.cos(a), L * math.sin(a))
        ctx.set_line_width(14)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.restore()
    text(ctx, "$30 MILLION A DAY", 960, 840, 100, YELLOW, pop(t, d * 0.3, 0.4), "center", True, 14, INK)
    text(ctx, "according to prosecutors", 960, 920, 40, WHITE, ramp(t, d * 0.4, 0.4))


def f_btc(ctx, t, d):
    """f6: the government moved to forfeit 127,271 bitcoin - about $15 billion"""
    camera(ctx, t, d, 1.0, 1.1, 960, 600)
    sky(ctx, hx("FFB703"), hx("FB8500"))
    rnd = random.Random(4)
    hgt = ease(t / (d * 0.8))
    for k in range(260):
        r = rnd.random()
        x = 960 + (rnd.random() - 0.5) * 1500 * (1 - r * 0.8)
        y = 1060 - r * 640 * hgt
        coin(ctx, x, y, 34, t, t * 2 + k, GOLD, "B")
    v = int(127271 * eout(t / (d * 0.7)))
    text(ctx, f"{v:,} BTC", 960, 230, 130, WHITE, 1, "center", True, 16, INK)
    text(ctx, "about $15 billion", 960, 320, 56, INK, ramp(t, d * 0.4, 0.4), "center", True, 8, WHITE)
    source(ctx, "U.S. DOJ · civil forfeiture complaint · Oct 2025")


def f_record(ctx, t, d):
    """f7: the largest forfeiture action in the history of the US Justice Department"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("3A0CA3"), hx("4361EE"))
    for k in range(20):
        a = k / 20 * 2 * math.pi - t * 0.4
        ctx.move_to(960, 520)
        ctx.line_to(960 + 1500 * math.cos(a), 520 + 1500 * math.sin(a))
        ctx.line_to(960 + 1500 * math.cos(a + 0.1), 520 + 1500 * math.sin(a + 0.1))
        ctx.close_path()
        rgb(ctx, WHITE, 0.07)
        ctx.fill()
    k = pop(t, 0.2, 0.5)
    ctx.save()  # trophy
    ctx.translate(960, 560)
    ctx.scale(k, k)
    ctx.move_to(-200, -260)
    ctx.line_to(200, -260)
    ctx.curve_to(200, -20, 100, 60, 0, 60)
    ctx.curve_to(-100, 60, -200, -20, -200, -260)
    fill_line(ctx, GOLD)
    rrect(ctx, -40, 60, 80, 120, 10)
    fill_line(ctx, GOLD)
    rrect(ctx, -160, 180, 320, 70, 14)
    fill_line(ctx, hx("6B4226"))
    text(ctx, "#1", 0, -90, 130, WHITE, 1, "center", True, 12, INK)
    ctx.restore()
    caption(ctx, "Largest forfeiture in DOJ history", t, d * 0.35, 980, 50, INK, YELLOW)


def f_arrest(ctx, t, d):
    """f8: January 2026 - Cambodia arrests Chen Zhi and sends him to China (map arrow, no likeness)"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("90E0EF"), hx("ADE8F4"))
    ctx.save()   # simplified map blobs
    ctx.translate(960, 560)
    for (x, y, rx, ry, col, lab) in ((-260, -230, 520, 220, hx("FFB4A2"), "CHINA"), (120, 220, 140, 120, hx("B5EAD7"), "CAMBODIA")):
        ellipse(ctx, x, y, rx, ry)
        fill_line(ctx, col)
        text(ctx, lab, x, y + 14, 48, INK)
    u = ramp(t, d * 0.25, d * 0.5)
    x0, y0, x1, y1 = 120, 160, -200, -180
    px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 120 * math.sin(math.pi * u)
    for k in range(int(30 * u)):
        uu = k / 30
        ctx.new_sub_path()
        ctx.arc(x0 + (x1 - x0) * uu, y0 + (y1 - y0) * uu - 120 * math.sin(math.pi * uu), 5, 0, 2 * math.pi)
    rgb(ctx, INK)
    ctx.fill()
    tdx = (x1 - x0)
    tdy = (y1 - y0) - 120 * math.pi * math.cos(math.pi * u)
    plane(ctx, px, py, 0.25, t, WHITE, math.degrees(math.atan2(tdy, tdx)))   # nose follows the path's tangent
    ctx.restore()
    ctx.save()  # handcuffs icon
    ctx.translate(1600, 300)
    ctx.rotate(0.2 * math.sin(t * 2))
    for sx in (-1, 1):
        ctx.arc(sx * 60, 0, 50, 0, 2 * math.pi)
        rgb(ctx, GREY)
        ctx.set_line_width(18)
        ctx.stroke()
    ctx.move_to(-10, 0)
    ctx.line_to(10, 0)
    ctx.stroke()
    ctx.restore()
    caption(ctx, "January 2026: arrested, sent to China", t, 0.3, 1000, 44, WHITE, NAVY)
    source(ctx, "Cambodia Interior Ministry (via Reuters, AFP) · 7 Jan 2026")


def f_bank(ctx, t, d):
    """f9: Prince Bank is being liquidated by Cambodia's central bank"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("CED4DA"), hx("E9ECEF"))
    floor(ctx, 940, hx("ADB5BD"))
    ctx.save()
    ctx.translate(960, 940)
    ctx.move_to(-380, -440)
    ctx.line_to(0, -600)
    ctx.line_to(380, -440)
    ctx.close_path()
    fill_line(ctx, hx("F8F9FA"))
    for k in range(5):
        ctx.rectangle(-300 + k * 140, -430, 60, 380)
        fill_line(ctx, WHITE, 5)
    rrect(ctx, -420, -60, 840, 60, 6)
    fill_line(ctx, hx("DEE2E6"))
    text(ctx, "BANK", 0, -470, 50, INK)
    ctx.restore()
    for k, ang in enumerate((-0.18, 0.15)):
        u = ramp(t, 0.3 + k * 0.4, 0.5)
        ctx.save()
        ctx.translate(960, 560 + k * 160)
        ctx.rotate(ang)
        ctx.rectangle(-700 * u, -40, 1400 * u, 80)
        rgb(ctx, YELLOW)
        ctx.fill()
        if u > 0.6:
            for j in range(-6, 7):
                ctx.move_to(j * 110 - 20, -40)
                ctx.line_to(j * 110 + 20, 40)
            rgb(ctx, INK)
            ctx.set_line_width(18)
            ctx.stroke()
            text(ctx, "LIQUIDATION", 0, 18, 56, RED, 1, "center", True, 10, YELLOW)
        ctx.restore()
    source(ctx, "National Bank of Cambodia (via The Star) · Jan 2026")


def f_alleged(ctx, t, d):
    """f10: Prince Group denies wrongdoing; the US charges are still only allegations"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("F8EDEB"), hx("FEC5BB"))
    tip = math.radians(4 * math.sin(t * 1.2))
    ctx.save()
    ctx.translate(960, 600)
    ctx.move_to(0, -360)
    ctx.line_to(0, 280)
    rgb(ctx, INK)
    ctx.set_line_width(16)
    ctx.stroke()
    rrect(ctx, -200, 270, 400, 50, 16)
    fill_line(ctx, hx("6B4226"))
    ctx.rotate(tip)
    rrect(ctx, -420, -330, 840, 24, 12)
    fill_line(ctx, GOLD)
    for sx in (-1, 1):
        ctx.move_to(sx * 400, -320)
        ctx.line_to(sx * 330, -120)
        ctx.move_to(sx * 400, -320)
        ctx.line_to(sx * 470, -120)
        rgb(ctx, INK)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.arc(sx * 400, -120, 90, 0, math.pi)
        ctx.close_path()
        fill_line(ctx, GOLD)
    ctx.restore()
    text(ctx, "ALLEGATIONS", 960, 180, 110, INK, pop(t, 0.3, 0.4), "center", True, 12, WHITE)
    text(ctx, "Prince Group denies any wrongdoing", 960, 980, 46, INK, ramp(t, d * 0.3, 0.4), "center", True, 8, WHITE)
    caption(ctx, "As of the date this video was made", t, d * 0.55, 1050, 34, WHITE, PURPLE)


# ---------------------------------------------------------------- act 7
def g_multiply(ctx, t, d):
    """g1: Ben is one story - now multiply it"""
    camera(ctx, t, d, 1.0, 0.75)
    sky(ctx, hx("FFF3B0"), hx("E09F3E"))
    n = 1 + int(ease(t / (d * 0.8)) * 6)
    for i in range(-n, n + 1):
        for j in range(-2, 3):
            if abs(i) + abs(j) > n:
                continue
            BEN.draw(ctx, dict(x=960 + i * 230, ground=640 + j * 260, scale=0.42, mouth="frown", brow=-0.6), t + i * 0.3 + j)


def g_complaints(ctx, t, d):
    """g2: 2025 - more than 61,000 complaints, $7.2 billion gone (FBI IC3)"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("CDB4DB"), hx("FFC8DD"))
    rnd = random.Random(5)
    for k in range(int(140 * ease(t / d))):
        x = rnd.uniform(100, 1820)
        y = rnd.uniform(160, 760)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rnd.uniform(-0.3, 0.3))
        rrect(ctx, -30, -38, 60, 76, 6)
        fill_line(ctx, WHITE, 3)
        ctx.rectangle(-18, -20, 36, 5)
        ctx.rectangle(-18, -6, 36, 5)
        rgb(ctx, GREY)
        ctx.fill()
        ctx.restore()
    rrect(ctx, 260, 800, 1400, 220, 40)
    fill_line(ctx, WHITE)
    v = int(61559 * eout(t / (d * 0.6)))
    text(ctx, f"{v:,} complaints", 960, 890, 76, INK)
    text(ctx, "$7.2 BILLION lost (2025)", 960, 980, 64, RED, ramp(t, d * 0.4, 0.4))
    source(ctx, "FBI IC3 · 2025 Internet Crime Report")


def g_iceberg(ctx, t, d):
    """g3: and that's only people who reported it, in one country - an iceberg"""
    camera(ctx, t, d, 1.0, 1.08, 960, 640)
    sky(ctx, hx("A9DEF9"), hx("E0F7FF"))
    ctx.rectangle(-400, 420, 2720, 1000)
    rgb(ctx, hx("0077B6"))
    ctx.fill()
    for k in range(6):
        ctx.move_to(-400, 430 + k * 2)
        for x in range(-400, 2340, 40):
            ctx.line_to(x, 420 + 10 * math.sin(x / 80 + t * 2 + k))
    rgb(ctx, WHITE, 0.4)
    ctx.set_line_width(4)
    ctx.stroke()
    bob = 8 * math.sin(t * 1.3)
    ctx.move_to(960, 180 + bob)
    ctx.line_to(1110, 420 + bob)
    ctx.line_to(810, 420 + bob)
    ctx.close_path()
    fill_line(ctx, WHITE)
    ctx.move_to(810, 420 + bob)
    ctx.line_to(1110, 420 + bob)
    ctx.line_to(1500, 980 + bob)
    ctx.line_to(420, 980 + bob)
    ctx.close_path()
    fill_line(ctx, hx("BDE0FE"), 6, 0.85)
    text(ctx, "reported", 960, 360 + bob, 38, INK)
    text(ctx, "never reported", 960, 760 + bob, 64, NAVY, ramp(t, d * 0.4, 0.4))


def g_un(ctx, t, d):
    """g4: UNODC - $88 to $114 billion lost in a single year (East & SE Asia, Australia, NZ)"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("023E8A"), hx("0096C7"))
    stars(ctx, t, 40, 17)
    for i, (v, lab, col) in enumerate(((7.2, "US crypto investment\nfraud (FBI)", CORAL), (88.3, "UNODC low", YELLOW), (114.1, "UNODC high", ORANGE))):
        h = 7.0 * v * ease((t - i * d * 0.15) / 0.8) if t > i * d * 0.15 else 0
        x = 520 + i * 440
        rrect(ctx, x - 130, 930 - h, 260, h + 2, 20)
        fill_line(ctx, col)
        text(ctx, f"${v:g}B", x, 900 - h, 64, WHITE, 1 if h > 10 else 0, "center", True, 10, INK)
        for j, ln in enumerate(lab.split("\n")):
            text(ctx, ln, x, 990 + j * 40, 32, WHITE)
    caption(ctx, "Scams, one year (2025)", t, 0.3, 110, 44, INK, YELLOW)
    source(ctx, "UNODC regional report · Jul 2026")


def g_launder(ctx, t, d):
    """g4b: stablecoins, fresh wallets, rented bank accounts - until it looks clean (a washing machine)"""
    camera(ctx, t, d, 1.0, 1.05)
    wallpaper(ctx, t, hx("D0F4DE"), hx("A9E5BB"))
    ctx.save()
    ctx.translate(1250, 560)
    rrect(ctx, -280, -320, 560, 640, 40)
    fill_line(ctx, WHITE)
    ctx.arc(0, 40, 200, 0, 2 * math.pi)
    fill_line(ctx, hx("CED4DA"))
    ctx.save()
    ctx.arc(0, 40, 170, 0, 2 * math.pi)
    ctx.clip()
    rgb(ctx, hx("90E0EF"))
    ctx.paint()
    for k in range(7):
        a = t * 5 + k * 0.9
        bill(ctx, 90 * math.cos(a), 40 + 90 * math.sin(a), 0.45, a)
    ctx.restore()
    ctx.arc(0, 40, 170, 0, 2 * math.pi)
    rgb(ctx, INK)
    ctx.set_line_width(8)
    ctx.stroke()
    for k in range(3):
        ctx.arc(-180 + k * 60, -250, 18, 0, 2 * math.pi)
        fill_line(ctx, (RED, YELLOW, MINT)[k], 4)
    ctx.restore()
    steps = ("stablecoins", "fresh wallets", "rented bank accounts")
    for i, s in enumerate(steps):
        k = pop(t, 0.2 + i * d * 0.2, 0.35)
        ctx.save()
        ctx.translate(480, 300 + i * 200)
        ctx.scale(k, k)
        rrect(ctx, -280, -60, 560, 120, 30)
        fill_line(ctx, (MINT, PURPLE, BLUE)[i])
        text(ctx, s, 0, 20, 54, WHITE)
        ctx.restore()
    if t > d * 0.7:   # clean, sparkling bills come out
        for k in range(4):
            u = (t - d * 0.7) * 0.8 + k * 0.2
            bill(ctx, 1550 + 200 * u, 800 - 100 * u, 0.6, 0.2)
        text(ctx, "\"clean\"", 1700, 980, 64, INK, 1, "center", True, 10, WHITE)


def g_calls(ctx, t, d):
    """g5: the FBI now calls victims before the scam finishes - 3,780 last year"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("1D3557"), hx("A8DADC"))
    rnd = random.Random(31)
    for k in range(40):
        x, y = rnd.uniform(200, 1720), rnd.uniform(200, 760)
        ring = (t * 2 + k * 0.37) % 1
        ctx.arc(x, y, 14 + 40 * ring, 0, 2 * math.pi)
        rgb(ctx, YELLOW, 1 - ring)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.arc(x, y, 12, 0, 2 * math.pi)
        rgb(ctx, WHITE)
        ctx.fill()
    v = int(3780 * eout(t / (d * 0.6)))
    rrect(ctx, 460, 820, 1000, 170, 40)
    fill_line(ctx, WHITE)
    text(ctx, f"{v:,} victims called", 960, 930, 80, NAVY)
    caption(ctx, "FBI 'Operation Level Up'", t, 0.2, 110, 44, INK, YELLOW)
    source(ctx, "FBI IC3 · 2025 Internet Crime Report")


def g_unaware(ctx, t, d):
    """g6: 78% didn't know they were being scammed - they thought they were investing"""
    camera(ctx, t, d, 1.0, 1.06)
    sky(ctx, hx("FFF0F3"), hx("FFCCD5"))
    for k in range(50):
        x = 260 + (k % 10) * 150
        y = 220 + (k // 10) * 130
        on = k < 39 * ease(t / (d * 0.6)) + 0.01
        ctx.arc(x, y - 30, 22, 0, 2 * math.pi)
        rgb(ctx, CORAL if on else hx("CED4DA"))
        ctx.fill()
        rrect(ctx, x - 26, y - 6, 52, 50, 14)
        ctx.fill()
    text(ctx, "78%", 960, 960, 130, CORAL, pop(t, d * 0.5, 0.4), "center", True, 14, WHITE)
    text(ctx, "thought they were investing", 960, 1040, 44, INK, ramp(t, d * 0.6, 0.4))


# ---------------------------------------------------------------- act 8: the tells
def tell_card(ctx, t, d, n, title, icon, col):
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, mix(col, WHITE, 0.55), mix(col, WHITE, 0.8))
    k = pop(t, 0.15, 0.45)
    ctx.save()
    ctx.translate(960, 500)
    ctx.scale(k, k)
    ctx.rotate(math.radians(-2 + 1.2 * math.sin(t * 1.7)))
    rrect(ctx, -700, -330, 1400, 660, 50)
    fill_line(ctx, WHITE, 8)
    ctx.arc(-560, -210, 80, 0, 2 * math.pi)
    fill_line(ctx, col)
    text(ctx, str(n), -560, -175, 100, WHITE)
    lines = wrap(ctx, title, 1000, 62)
    for i, ln in enumerate(lines):
        text(ctx, ln, 60, -190 + i * 74, 62, INK)
    ctx.save()
    ctx.translate(0, 140)
    icon(ctx, t)
    ctx.restore()
    ctx.restore()
    caption(ctx, "RED FLAG", t, 0.5, 1000, 40, WHITE, RED, -3)


def h_intro(ctx, t, d):
    """h1: how do you spot Grace before week fourteen? (a magnifying glass sweeps a profile)"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFD6A5"), hx("FFADAD"))
    GRACE.draw(ctx, dict(x=960, ground=1000, scale=0.9, mouth="smile", mouth_open=0.3), t)
    x = 960 + 300 * math.sin(t * 1.4)
    y = 420 + 120 * math.sin(t * 2.1)
    ctx.arc(x, y, 150, 0, 2 * math.pi)
    rgb(ctx, hx("BDE0FE"), 0.35)
    ctx.fill_preserve()
    rgb(ctx, INK)
    ctx.set_line_width(18)
    ctx.stroke()
    ctx.move_to(x + 106, y + 106)
    ctx.line_to(x + 230, y + 230)
    ctx.set_line_width(30)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    caption(ctx, "How to spot Grace", t, 0.3, 120, 56, WHITE, RED)


def _icon_warm(ctx, t):
    for i, s in enumerate(("Wrong number!", "Oh, you seem so kind!")):
        rrect(ctx, -300 + i * 120, -60 + i * 90 - 60, 420, 70, 24)
        fill_line(ctx, hx("C8F7C5") if i == 0 else WHITE, 4)
        text(ctx, s, -90 + i * 120, -60 + i * 90 - 14, 30, INK)
    ctx.translate(300, 30)
    ctx.scale(1.6 + 0.1 * math.sin(t * 5), 1.6 + 0.1 * math.sin(t * 5))
    ctx.move_to(0, 12)
    ctx.curve_to(-30, -12, -12, -34, 0, -18)
    ctx.curve_to(12, -34, 30, -12, 0, 12)
    fill_line(ctx, RED, 2)


def _icon_video(ctx, t):
    rrect(ctx, -170, -100, 260, 180, 30)
    fill_line(ctx, BLUE)
    ctx.move_to(90, -20)
    ctx.line_to(200, -80)
    ctx.line_to(200, 60)
    ctx.line_to(90, 0)
    fill_line(ctx, BLUE)
    ctx.move_to(-220, -140)
    ctx.line_to(240, 120)
    rgb(ctx, RED)
    ctx.set_line_width(26)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    text(ctx, "\"my camera's broken\"", 0, 160 + 4 * math.sin(t * 3), 32, GREY)


def _icon_link(ctx, t):
    rrect(ctx, -360, -60, 720, 120, 40)
    fill_line(ctx, WHITE, 5)
    text(ctx, "cryptopro-plus.vip/login", 0, 18, 46, BLUE)
    ctx.move_to(-380 + 20 * math.sin(t * 3), 90)
    ctx.line_to(380 + 20 * math.sin(t * 3), 90)
    rgb(ctx, RED)
    ctx.set_line_width(10)
    ctx.stroke()


def _icon_up(ctx, t):
    ctx.move_to(-300, 100)
    for i in range(30):
        ctx.line_to(-300 + i * 20, 100 - i * 7 - 6 * math.sin(i + t * 4))
    rgb(ctx, MINT)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.move_to(-300, -100)
    for i in range(30):
        ctx.line_to(-300 + i * 20, -40 + 60 * math.sin(i * 0.7 + t * 2))
    rgb(ctx, GREY, 0.6)
    ctx.set_line_width(8)
    ctx.stroke()
    text(ctx, "real market", 380, -40, 30, GREY, 1, "left")
    text(ctx, "scam app", 330, -110 + 200, 30, hx("2D6A4F"), 1, "left")


def _icon_fee(ctx, t):
    ctx.save()
    ctx.translate(-160, 0)
    ctx.rotate(0.1 * math.sin(t * 2))
    rrect(ctx, -140, -100, 280, 200, 20)
    fill_line(ctx, YELLOW)
    text(ctx, "TAX", 0, -10, 60, INK)
    text(ctx, "FEE", 0, 60, 50, RED)
    ctx.restore()
    for k in range(3):
        u = (t * 0.8 + k / 3) % 1
        bill(ctx, 120 + 200 * u, -40 + 30 * k, 0.5, u * 4)


def h_warm(ctx, t, d):
    """h2: a stranger who keeps chatting after a wrong number - unusually warm"""
    tell_card(ctx, t, d, 1, "A stranger who keeps chatting after a wrong number", _icon_warm, PINK)


def h_video(ctx, t, d):
    """h3: never, ever does a live video call"""
    tell_card(ctx, t, d, 2, "Never, ever does a live video call", _icon_video, BLUE)


def h_store(ctx, t, d):
    """h4: an investment app that isn't in an official store, or a link you were sent"""
    tell_card(ctx, t, d, 3, "An app not in an official store, or a link you were sent", _icon_link, PURPLE)


def h_up(ctx, t, d):
    """h5: profits that only go up"""
    tell_card(ctx, t, d, 4, "Profits that only go up", _icon_up, MINT)


def h_fee(ctx, t, d):
    """h6: any fee or tax you must pay before you can take out your own money"""
    tell_card(ctx, t, d, 5, "A fee or tax you must pay to take out your own money", _icon_fee, RED)


def h_compare(ctx, t, d):
    """h7: a real platform takes fees from your balance - only a scam asks you to send more"""
    camera(ctx, t, d, 1.0, 1.05)
    for side, (col, lab) in enumerate(((MINT, "REAL PLATFORM"), (RED, "SCAM"))):
        ctx.save()
        ctx.rectangle(side * 960, -200, 960, 1500)
        ctx.clip()
        sky(ctx, mix(col, WHITE, 0.5), mix(col, WHITE, 0.8))
        ctx.restore()
        x = 480 + side * 960
        text(ctx, lab, x, 170, 70, WHITE, 1, "center", True, 12, INK)
        rrect(ctx, x - 260, 300, 520, 300, 30)
        fill_line(ctx, WHITE)
        text(ctx, "$10,000", x, 430, 80, INK)
        if side == 0:
            text(ctx, "- $25 fee", x, 520, 50, GREY, ramp(t, 0.5, 0.4))
            arrow(ctx, x, 640, x, 800, INK, 12, 34, ramp(t, 0.5, 0.4))
            text(ctx, "$9,975 to you", x, 880, 60, hx("2D6A4F"), ramp(t, 0.8, 0.4))
        else:
            text(ctx, "\"send $2,000 first\"", x, 520, 46, RED, ramp(t, d * 0.4, 0.4))
            u = (t * 0.8) % 1
            bill(ctx, x + 200 - 300 * u, 900 - 200 * u, 0.6, u * 3)
            arrow(ctx, x + 250, 900, x + 20, 680, RED, 12, 34, ramp(t, d * 0.4, 0.4))
    ctx.move_to(960, -100)
    ctx.line_to(960, 1200)
    rgb(ctx, WHITE)
    ctx.set_line_width(12)
    ctx.stroke()


def h_report(ctx, t, d):
    """h8: already sent money? Pay no fee; stop, keep every message, report (police / ic3.gov)"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("CAF0F8"), hx("90E0EF"))
    steps = (("STOP", RED), ("KEEP EVERY MESSAGE", BLUE), ("REPORT IT", PURPLE))
    for i, (s, col) in enumerate(steps):
        k = pop(t, 0.3 + i * d * 0.18, 0.4)
        ctx.save()
        ctx.translate(560, 280 + i * 210)
        ctx.scale(k, k)
        rrect(ctx, -420, -75, 840, 150, 40)
        fill_line(ctx, col)
        text(ctx, s, 0, 24, 66, WHITE)
        ctx.restore()
    k = pop(t, d * 0.65, 0.4)
    ctx.save()
    ctx.translate(1450, 560)
    ctx.scale(k, k)
    rrect(ctx, -300, -120, 600, 240, 40)
    fill_line(ctx, WHITE, 8)
    text(ctx, "ic3.gov", 0, 10, 100, NAVY)
    text(ctx, "or your local police", 0, 80, 34, INK)
    ctx.restore()
    caption(ctx, "Never pay a fee to get it back", t, 0.2, 1010, 46, WHITE, RED)


# ---------------------------------------------------------------- ending
def k_room(ctx, t, d):
    """k1: somewhere right now, in a room with no windows, a phone is buzzing"""
    camera(ctx, t, d, 1.0, 1.15, 960, 640)
    wallpaper(ctx, t, hx("22223B"), hx("2B2B48"))
    floor(ctx, 820, hx("4A4E69"))
    for i in range(6):   # rows of desks with glowing phones
        x = 160 + i * 300
        rrect(ctx, x, 760, 240, 30, 8)
        fill_line(ctx, hx("6D6875"), 4)
        g = 0.5 + 0.5 * math.sin(t * 3 + i)
        ctx.arc(x + 120, 740, 40 + 10 * g, 0, 2 * math.pi)
        rgb(ctx, hx("90E0EF"), 0.25 * g)
        ctx.fill()
    phone(ctx, 960, 900, 0.22, t, chat_screen([(0, "in", "New target")], t, "Target #49", RED, False), -82,
          buzz=1.0 if (t % 1.4) < 0.8 else 0.0)
    caption(ctx, "Right now", t, 0.3, 140, 50, WHITE, RED)


def k_typing(ctx, t, d):
    """k2: someone who didn't choose to be there types the same message to the next number"""
    camera(ctx, t, d, 1.0, 1.06)
    wallpaper(ctx, t, hx("22223B"), hx("2B2B48"))
    floor(ctx, 860, hx("3D405B"))
    WORKER.draw(ctx, dict(x=640, ground=860, scale=0.9, mouth="frown", brow=-0.9, rh=(70 + 10 * math.sin(t * 18), -20),
                          lh=(-40, 40), look=(0.6, 0.6), legs=0), t, {"r": lambda c: phone(c, 40, -30, 0.3, t, None, 0)})
    ctx.save()  # the list of numbers
    ctx.translate(1350, 160)
    rrect(ctx, -280, 0, 560, 760, 20)
    fill_line(ctx, WHITE)
    text(ctx, "NUMBERS", 0, 60, 44, INK)
    rnd = random.Random(3)
    cur = int(t / (d / 7))
    for i in range(10):
        y = 120 + i * 62
        num = f"+1 (555) 0{rnd.randint(100, 999)}"
        done = i < cur
        if i == cur:
            rrect(ctx, -260, y - 40, 520, 56, 12)
            rgb(ctx, YELLOW)
            ctx.fill()
        text(ctx, num, -230, y, 34, GREY if done else INK, 1, "left", False)
        if done:
            ctx.move_to(-240, y - 12)
            ctx.line_to(220, y - 12)
            rgb(ctx, RED)
            ctx.set_line_width(5)
            ctx.stroke()
    ctx.restore()


def k_same(ctx, t, d):
    """k3: 'Hi David! Are we still on for golf on Saturday?' (the same text as the start)"""
    camera(ctx, t, d, 1.0, 1.08)
    sky(ctx, hx("5E3BA8"), hx("FF7EB6"))
    phone(ctx, 960, 560, 1.55, t, chat_screen([(0.2, "in", GOLF_TXT)], t, "+1 (555) 0247", GREY, False), -2 * math.sin(t))


def k_you(ctx, t, d):
    """k4: if that text ever reaches you, you know who's on the other end (a hand holding your phone)"""
    camera(ctx, t, d, 1.05, 1.0)
    living_room(ctx, t, night=True)
    lift = 40 * ramp(t, 0, 0.6)
    skin = hx("F2A86A")
    ctx.save()   # palm and wrist under the phone
    ctx.translate(960, 1000 - lift)
    rrect(ctx, -120, 40, 240, 300, 60)
    fill_line(ctx, skin)
    ellipse(ctx, 0, 0, 230, 150)
    fill_line(ctx, skin)
    ctx.restore()
    phone(ctx, 960, 620 - lift, 0.95, t, chat_screen([(0, "in", GOLF_TXT)], t, "+1 (555) 0247", GREY, False), 0)
    ctx.save()   # fingers wrapped round the right edge, thumb on the left
    ctx.translate(960, 620 - lift)
    for i in range(4):
        rrect(ctx, 150, 40 + i * 78 + 3 * math.sin(t * 2 + i), 90, 62, 31)
        fill_line(ctx, skin)
    rrect(ctx, -235, 150, 80, 150, 40)
    fill_line(ctx, skin)
    ctx.restore()
    ctx.save()   # a faint ghost of the compound room behind the screen
    a = ramp(t, d * 0.4, d * 0.4) * 0.55
    ctx.translate(1550, 380)
    WORKER.draw(ctx, dict(x=0, ground=250, scale=0.4, mouth="frown", brow=-0.8, legs=0), t)
    ctx.restore()
    if a > 0:
        ctx.rectangle(1380, 120, 340, 300)
        rgb(ctx, hx("22223B"), 1 - a)
        ctx.fill()


def k_dont(ctx, t, d):
    """k5: you don't have to be polite - just don't reply (BLOCK)"""
    camera(ctx, t, d, 1.0, 1.05)
    sky(ctx, hx("FFADAD"), hx("FFD6A5"))

    def scr(c, w, h):
        chat_screen([(0, "in", GOLF_TXT)], t, "+1 (555) 0247", GREY, False)(c, w, h)
        k = pop(t, d * 0.35, 0.35)
        c.save()
        c.translate(w / 2, h - 110)
        c.scale(k, k)
        rrect(c, -110, -40, 220, 80, 30)
        fill_line(c, RED, 4)
        text(c, "BLOCK", 0, 16, 40, WHITE)
        c.restore()
    phone(ctx, 960, 540, 1.3, t, scr, 3 * math.sin(t))
    stamp(ctx, 960, 900, 0.9, t, d * 0.65, "DON'T REPLY", RED, -6)


def k_end(ctx, t, d):
    """k6: This is Siphon Files - end card with space for YouTube end screen elements"""
    sky(ctx, hx("8338EC"), hx("3A0CA3"))
    confetti(ctx, t, 40, 51, (YELLOW, PINK, MINT, WHITE), fall=80)
    k = pop(t, 0.2, 0.5)
    ctx.save()
    ctx.translate(960, 300)
    ctx.scale(k, k)
    text(ctx, "SIPHON FILES", 0, 0, 120, YELLOW, 1, "center", True, 16, INK)
    text(ctx, "where the money goes", 0, 80, 44, WHITE)
    ctx.restore()
    BEN.draw(ctx, dict(x=300, ground=1020, scale=0.6, wave=1, rh=(90, -140), mouth="smile", mouth_open=0.6), t)
    text(ctx, "Sources in the description", 960, 1030, 34, WHITE, ramp(t, 0.6, 0.4))


# ---------------------------------------------------------------- chapter cards (8 different designs)
CHAPTERS = [
    ("The friend", hx("FF70A6"), hx("FFD6E7")), ("The app", hx("3A86FF"), hx("CFE3FF")),
    ("The climb", hx("3DDC97"), hx("D3F8E6")), ("The butchering", hx("F0384D"), hx("FFD3D8")),
    ("Who was typing", hx("8338EC"), hx("E6D6FF")), ("The prince", hx("FFB703"), hx("FFF0C2")),
    ("The scale", hx("0FA3B1"), hx("C9F2F5")), ("The tells", hx("FB5607"), hx("FFE0CF")),
]


def chapter(ctx, t, d, n=1):
    """chapter card n (1..8): each has its own moving pattern"""
    title, col, pale = CHAPTERS[n - 1]
    camera(ctx, t, d, 1.0, 1.04)
    sky(ctx, pale, mix(pale, col, 0.35))
    rgb(ctx, col, 0.35)
    if n == 1:      # floating hearts
        for k in range(18):
            x = (k * 137 + 40 * math.sin(t + k)) % 2000 - 40
            y = 1100 - ((t * 160 + k * 97) % 1300)
            ctx.save(); ctx.translate(x, y); ctx.scale(1.6, 1.6)
            ctx.move_to(0, 12); ctx.curve_to(-30, -12, -12, -34, 0, -18); ctx.curve_to(12, -34, 30, -12, 0, 12)
            ctx.fill(); ctx.restore()
    elif n == 2:    # sliding grid of app tiles
        for i in range(-1, 12):
            for j in range(-1, 7):
                rrect(ctx, i * 180 + (t * 60) % 180, j * 180 + 30, 120, 120, 30)
                ctx.fill()
    elif n == 3:    # rising rockets of line chart
        for k in range(6):
            ctx.move_to(-50, 1000 - k * 120)
            for x in range(0, 2000, 40):
                ctx.line_to(x, 1000 - k * 120 - x * 0.25 - 30 * math.sin(x / 90 + t * 3 + k))
            ctx.set_line_width(14); ctx.stroke()
    elif n == 4:    # cracks spreading
        rnd = random.Random(4)
        for k in range(14):
            x, y = 960, 540
            ctx.move_to(x, y)
            a = rnd.uniform(0, 2 * math.pi)
            for s in range(int(10 * ramp(t, 0, d * 0.7))):
                x += 70 * math.cos(a); y += 70 * math.sin(a); a += rnd.uniform(-0.6, 0.6)
                ctx.line_to(x, y)
            ctx.set_line_width(10); ctx.stroke()
    elif n == 5:    # scrolling typed lines
        for j in range(14):
            w = 300 + (j * 211) % 900
            rrect(ctx, 120 + (j % 3) * 60, 80 + j * 80 - (t * 80) % 80, w * min(1, (t * 2 + j * 0.3) % 3), 34, 17)
            ctx.fill()
    elif n == 6:    # crown sparkles
        for k in range(30):
            a = k / 30 * 2 * math.pi + t * 0.5
            r = 380 + 120 * math.sin(t * 2 + k)
            ctx.arc(960 + r * math.cos(a) * 1.6, 540 + r * math.sin(a), 14 + 6 * math.sin(t * 4 + k), 0, 2 * math.pi)
            ctx.fill()
    elif n == 7:    # multiplying dots
        m = int(20 + 400 * ease(t / d))
        rnd = random.Random(7)
        for k in range(m):
            ctx.arc(rnd.uniform(0, 1920), rnd.uniform(0, 1080), 12, 0, 2 * math.pi)
            ctx.fill()
    else:           # flashing red flags
        for k in range(8):
            x = 140 + k * 240
            ctx.save(); ctx.translate(x, 900); ctx.rotate(0.15 * math.sin(t * 3 + k))
            ctx.rectangle(-6, -260, 12, 260); ctx.fill()
            ctx.move_to(6, -260); ctx.line_to(130, -220 + 20 * math.sin(t * 6 + k)); ctx.line_to(6, -180); ctx.fill()
            ctx.restore()
    k = pop(t, 0.05, 0.45)
    ctx.save()
    ctx.translate(960, 520)
    ctx.scale(k, k)
    ctx.rotate(math.radians(-3 + 1.5 * math.sin(t * 2)))
    ctx.arc(0, -150, 70, 0, 2 * math.pi)
    fill_line(ctx, col, 8)
    text(ctx, str(n), 0, -118, 90, WHITE)
    text(ctx, title.upper(), 0, 90, 130, WHITE, 1, "center", True, 16, INK)
    ctx.restore()
