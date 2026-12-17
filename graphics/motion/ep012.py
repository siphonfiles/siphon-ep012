"""Siphon Files ep. 012 — montage. Beats come from ep012_full.timeline.json (written by sound/ep012/ep012_mix.py).

Every beat has one or more shots; each shot is a separate drawing and lasts at most 5 s.
Captions (burned subtitles) follow the voice of each beat; the year badge sits top-left on every story shot.

usage: python3 ep012.py ep012_full.timeline.json none out.mp4 [--from A --to B] | --still t png ... | --list | --check
"""
import json
import math
import sys

import engine
import kit02
import scenes_ep012 as S

kit02.SCREEN_SCALE = engine.SCALE
GOLD = S.GOLD


def L(**kw):
    return (S.living, kw)


def P(ui, **kw):
    return (S.phone_shot, dict(ui=ui, **kw))


def X(fn, **kw):
    return (fn, kw)


def CL(who="claire", x=1130, **kw):
    d = dict(who=who, x=x, facing=-1, act="talk", mouth="talk", talk=1.0)
    d.update(kw)
    return d


def SEAT2(who="joan", **kw):
    d = dict(who=who, x=1240, seat=True, facing=-1, act="talk", mouth="talk", talk=1.0)
    d.update(kw)
    return d


NIGHT_PHONE = dict(mode="night", act="phone", glow=True)
FLAT = (1500, 1450)

SHOTS = {
    # ---------------------------------------------------------------- opening (2026)
    "o1": [L(mode="night", cam="door", act="phone", glow=True, slump=0.15)],
    "o2": [L(mode="night", cam="chair", act="idle", slump=0.2, decor=("phone_arm",)),
           P("zero", hand=False)],
    "o3": [L(mode="night", cam="room", act="idle", mouth="sad", slump=0.2), X(S.ex_ghost)],
    "o4": [X(S.ex_years_phone)],
    "o5": [X(S.title_card)],
    "o6": [X(S.black_card, lines=["A composite story.", "Every step follows scams", "reported to the FBI and the FTC."],
             size=54)],
    "o7": [X(S.ex_timeline), X(S.ex_lens)],
    # ---------------------------------------------------------------- 2019
    "a1": [L(mode="day", cam="room", mouth="sad", others=[CL()])],
    "a2": [L(mode="dusk", cam="window", look=(1, 0), mouth="sad", cardigan=True),
           L(mode="dusk", cam="chair", mouth="sad", brow="up", look=(1, -0.2))],
    "a3": [L(mode="day", cam="wide", mouth="flat", others=[SEAT2()])],
    "a4": [P("sms", msgs=[("in", "Hi Linda! Still on for Sunday?", 0.6)]),
           L(cam="chair", hour=21.5, mouth="flat", brow="up", **NIGHT_PHONE)],
    "a5": [P("sms", msgs=[("in", "Hi Linda! Still on for Sunday?", 0.0), ("out", "Wrong number, dear.", 0.4),
                          ("in", "So sorry! You sound lovely though. I'm Daniel.", 1.6)]),
           L(cam="face", hour=22, mouth="smile", **NIGHT_PHONE)],
    "a6": [L(cam="room", hour=1.2, mouth="smile", **NIGHT_PHONE),
           P("lock", time="1:14", note=("Daniel", "Can't sleep either? :)"))],
    "a7": [X(S.ex_fbi_def), L(cam="wide", hour=1.5, mouth="smile", **NIGHT_PHONE)],
    "a8": [X(S.ex_moves_app), P("chat", msgs=[("in", "Let's talk here instead. It's more private.", 0.4)])],
    "a9": [X(S.ex_married), X(S.ex_never_app)],
    # ---------------------------------------------------------------- 2020
    "b1": [L(mode="day", cam="wide", act="phone", glow=True, mouth="smile", others=[SEAT2(act="talk")])],
    "b2": [L(mode="day", cam="chair", act="phone", mouth="talk", talk=1.0)],
    "b3": [L(mode="day", cam="room", act="phone", mouth="flat", others=[CL(x=1150)])],
    "b4": [P("call"), P("chat", msgs=[("in", "Camera's broken. Bad signal out here on the rig.", 0.4)])],
    "b5": [P("photo", msgs=[("in", "Two more months on the rig, then I'm yours.", 0.8)]),
           L(cam="face", hour=23, mouth="smile", **NIGHT_PHONE)],
    "b6": [L(mode="night", hour=19, cam="room", decor=("xmas",), act="phone", glow=True, mouth="smile")],
    "b6b": [P("family", bg="day")],
    "b6c": [L(mode="night", hour=19, cam="chair", decor=("xmas",), act="phone", mouth="smile", glow=True),
            L(mode="night", hour=19, cam="face", decor=("xmas", "buzz"), act="phone", mouth="flat", glow=True)],
    "b7": [X(S.ex_rig), L(mode="dusk", cam="window", act="phone", glow=True, mouth="smile")],
    "b8": [X(S.ex_ftc_cover), L(mode="dusk", cam="face", act="phone", glow=True, mouth="smile", brow="up")],
    "b9": [X(S.ex_first_sign), P("call", note="Call declined")],
    "b10": [X(S.ex_mornings)],
    "b11": [X(S.ex_long_term), L(mode="day", hour=7, cam="room", decor=("tea",), act="phone", mouth="smile"),
            L(mode="night", hour=23.5, cam="chair", act="phone", glow=True, mouth="smile", decor=("tea",))],
    # ---------------------------------------------------------------- 2021
    "c1": [L(mode="day", cam="wide", mouth="grin", others=[CL(x=1110, act="hold", baby=(1095, 640))])],
    "c2": [L(mode="day", cam="chair", ruth_baby=True, mouth="smile", decor=("buzz",)),
           L(mode="day", cam="face", ruth_baby=True, mouth="flat", look=(0.6, 0.6), decor=("buzz",))],
    "c3": [P("chat", msgs=[("in", "My uncle runs a trading app.", 0.3), ("in", "I made forty percent this month.", 1.2)]),
           L(cam="chair", mouth="oh", brow="up", **NIGHT_PHONE)],
    "c4": [P("chat", msgs=[("in", "Want me to show you?", 0.3), ("in", "Start with a thousand.", 1.0)], typing=True),
           L(cam="face", mouth="flat", brow="up", **NIGHT_PHONE)],
    "c5": [P("vault", balance=(1000.0, 1412.0)), L(cam="room", mouth="grin", **NIGHT_PHONE)],
    "c6": [L(mode="day", cam="wide", act="phone", glow=True, mouth="flat",
             others=[SEAT2(brow="down")])],
    "c6b": [P("incoming", name="Claire", note="on speaker", bg="day", outgoing=True)],
    "c7": [X(S.ex_insiders), P("vault", balance=(1412.0, 8640.0), label="Portfolio")],
    "c8": [X(S.ex_crypto), L(cam="wide", hour=0.5, mouth="smile", **NIGHT_PHONE)],
    "c9": [X(S.ex_only_screen)],
    "c10": [X(S.ex_number, value="$8.6 BILLION", sub="lost to investment fraud in 2025",
              sub2="the costliest crime the FBI tracked", icon="coins"),
            L(cam="face", hour=1, mouth="grin", **NIGHT_PHONE)],
    # ---------------------------------------------------------------- 2022
    "d1": [X(S.bank_scene, year=2022), X(S.bank_scene, year=2022, close=True)],
    "d2": [X(S.bank_scene, year=2022, close=True, speaker="ruth")],
    "d3": [L(mode="day", cam="wide", act="phone", glow=True, mouth="flat",
             others=[dict(who="leo3", walk=(1560, 1110), act="walk", mouth="smile", wd=2.0)])],
    "d4": [P("vault", balance=186000.0, extra=("Loan available", "Borrow up to $50,000", S.GOLD)),
           L(cam="chair", mouth="oh", **NIGHT_PHONE)],
    "d5": [P("chat", msgs=[("in", "We're so close, my love.", 0.3), ("in", "Our house by the sea.", 1.1)]),
           L(mode="dusk", cam="window", act="phone", glow=True, mouth="smile")],
    "d6": [L(mode="day", cam="door", act="phone", glow=True, door_open=0.8,
             others=[CL(x=330, facing=1, brow="down")])],
    "d6b": [L(mode="day", cam="wide", decor=("cake",), act="phone", glow=True, mouth="flat",
              others=[CL(x=1340, facing=-1), dict(who="leo3", x=1180, facing=-1, mouth="smile")])],
    "d6c": [L(mode="day", cam="chair", decor=("cake",), act="phone", glow=True, mouth="smile"),
            L(mode="day", cam=(1170, 640, 2.4), decor=("cake",), act="phone", glow=True)],
    "d7": [X(S.ex_loan), P("vault", balance=(186000.0, 236000.0), label="Balance + loan")],
    "d8": [X(S.ex_wallets), X(S.ex_picture)],
    "d9": [X(S.ex_bank_q), X(S.bank_scene, year=2022, speaker="none")],
    # ---------------------------------------------------------------- 2023
    "e1": [L(mode="day", cam="room", act="phone", mouth="flat", others=[CL(x=1120, brow="down", act="point")]),
           L(mode="day", cam="chair", act="phone", mouth="grit", brow="down")],
    "e2": [L(mode="day", cam="face", act="phone", glow=True, mouth="flat", brow="down", look=(-1, 0.4)),
           P("chat", msgs=[("in", "They don't want you to be happy.", 0.3), ("in", "Only I see you.", 1.2)])],
    "e3": [L(mode="day", cam="wide", act="phone", mouth="flat", others=[CL("joan", x=1140, brow="down")])],
    "e4": [L(mode="day", cam="face", act="phone", mouth="talk", talk=1.0, brow="down")],
    "e5": [L(mode="day", cam="wide", act="phone", mouth="flat", door_open=0.7,
             others=[dict(who="joan", walk=(1140, 230), act="walk", mouth="sad", wd=2.2)]),
           L(mode="dusk", cam="room", act="phone", glow=True, mouth="flat", door_open=0.0)],
    "e6": [P("incoming", name="Claire", note="Missed call (5)", missed=True)],
    "e6b": [L(mode="night", hour=20, cam="room", act="idle", mouth="sad", decor=("buzz",))],
    "e7": [X(S.ex_enemy)],
    "e8": [X(S.ex_design), X(S.ex_threat)],
    "e9": [X(S.ex_ftc_advice)],
    "e10": [X(S.ex_number, value="23,000+", sub="romance scam complaints to the FBI, 2025", icon="people",
              col=S.CORAL, seed=14),
            L(cam="wide", hour=2, mouth="flat", **NIGHT_PHONE)],
    # ---------------------------------------------------------------- 2024
    "f1": [P("chat", msgs=[("in", "Last step, my love.", 0.3),
                           ("in", "Pay the release fee and the two million is yours.", 1.0),
                           ("in", "Then I come home.", 2.2)]),
           L(mode="dusk", cam="face", act="phone", glow=True, mouth="oh", brow="up")],
    "f2": [L(mode="day", cam="wide", decor=("sold", "boxes"), act="phone", mouth="flat"),
           L(mode="day", cam="window", decor=("sold", "boxes"), act="phone", mouth="flat")],
    "f3": [P("vault", balance=480000.0, extra=("Withdrawal pending", "Pay 20% tax first: $96,000", S.CORAL)),
           L(cam="chair", decor=("boxes",), mouth="oh", brow="up", **NIGHT_PHONE)],
    "f4": [L(mode="night", hour=20, cam="room", decor=("boxes", "buzz"), act="idle", mouth="flat")],
    "f4b": [P("incoming", name="Joan", note="Voicemail", missed=True,
              face=(S.hexc("D9A77F"), S.hexc("EDEBE6"), False))],
    "f4c": [L(mode="day", cam="chair", decor=("boxes", "papers"), act="read", mouth="flat"),
            L(mode="day", cam="face", decor=("boxes", "papers"), act="read", mouth="sad", brow="up")],
    "f5": [L(mode="day", cam="wide", decor=("boxes",), second_chair=False, act="idle", mouth="sad",
             others=[dict(who="mover1", walk=(1100, 300), act="walk", wd=2.4, sc=S.SC, carry=130),
                     dict(who="mover2", walk=(1360, 560), act="walk", wd=2.4, sc=S.SC)]),
           L(mode="dusk", cam="wide", decor=("boxes", "bare"), second_chair=False, act="idle", mouth="sad")],
    "f6": [X(S.ex_fees), P("notice", title="Withdrawal blocked", body="Pay the release fee first.")],
    "f7": [X(S.ex_vanish)],
    "f8": [X(S.ex_house), L(mode="dusk", cam="room", decor=("bare", "sold"), second_chair=False, act="idle",
                             mouth="sad")],
    # ---------------------------------------------------------------- 2025 (the rented flat)
    "g1": [L(mode="day", cam="wide", decor=("card67",), act="idle", mouth="flat"),
           L(mode="day", cam=(600, 640, 2.6), decor=("card67",), act="idle", mouth="flat")],
    "g2": [P("notice", title="Message not delivered", body="This account no longer exists.", col=S.GREY),
           L(mode="rain", cam="face", act="phone", glow=True, mouth="oh", brow="up")],
    "g3": [L(mode="rain", cam="window", act="phone", glow=True, mouth="sad"),
           L(mode="rain", cam="chair", act="phone", glow=True, mouth="sad", slump=0.2)],
    "g4": [P("sms", msgs=[("in", "Funds Recovery Unit: we can get your money back. Small fee.", 0.4)]),
           L(mode="rain", cam="face", act="phone", glow=True, mouth="flat", brow="up")],
    "g5": [L(mode="rain", cam="room", act="phone", glow=True, mouth="flat", decor=("buzz",))],
    "g5b": [L(mode="rain", cam="chair", act="idle", mouth="sad", decor=("kidcard",))],
    "g6": [X(S.ex_second_wave), P("sms", msgs=[("in", "Recovery approved. Release fee: $4,800.", 0.4)]),
           L(mode="night", hour=23, cam="wide", act="phone", glow=True, mouth="sad", slump=0.2)],
    "g7": [X(S.ex_number, value="1,000,000+", sub="complaints to the FBI's IC3 in 2025", icon="people",
             col=S.SKYB, seed=15),
           L(mode="night", hour=0.5, cam="room", act="phone", glow=True, mouth="flat", slump=0.25)],
    "g8": [X(S.ex_number, value="$7.5 BILLION", sub="lost by people over 60 in 2025", sub2="about $38,500 each",
             icon="coins", col=S.CORAL, seed=16),
           L(mode="night", hour=1, cam="face", act="phone", glow=True, mouth="sad", slump=0.25)],
    # ---------------------------------------------------------------- 2026
    "h1": [L(mode="day", cam="door", act="phone", mouth="oh", door_open=0.9, others=[CL(x=300, facing=1)])],
    "h2": [L(mode="day", cam="wide", act="phone", mouth="flat",
             others=[CL(x=420, facing=1, act="idle", mouth="smile", talk=0.0),
                     dict(who="leo5", walk=(470, 1010), act="walk", mouth="smile", wd=2.2)]),
           L(mode="day", cam="chair", act="phone", mouth="oh",
             others=[dict(who="leo5", x=1010, facing=-1, act="reach", mouth="smile")])],
    "h3": [L(mode="day", cam="face", act="idle", mouth="talk", talk=1.0, brow="up")],
    "h4": [L(mode="day", cam="room", act="idle", mouth="sad",
             others=[CL(x=1150), dict(who="leo5", x=1020, facing=-1, act="idle", mouth="smile")])],
    "h5": [L(mode="day", cam="chair", act="idle", mouth="smile",
             others=[dict(who="leo5", x=1010, facing=-1, act="reach", mouth="grin")]),
           L(mode="sun", cam="wide", act="idle", mouth="smile",
             others=[CL(x=1180, act="idle", mouth="smile", talk=0.0),
                     dict(who="leo5", x=1020, facing=-1, act="reach", mouth="grin")])],
    "h6": [P("zero", hand=False, bg="day"), P("dark", hand=False, bg="day")],
    "h7": [X(S.black_card, lines=["In 2025, Americans reported losing"], size=64),
           X(S.black_card, lines=["$929,287,469", "to romance scams."], size=88, hi=S.hexc("FF8A8A"),
             src="Source: FBI IC3 2025 Annual Report")],
    "h8": [X(S.black_card, lines=["$584 million of it", "was lost by people over 60."], size=72,
             hi=S.hexc("FF8A8A"), src="Source: FBI IC3 2025 Annual Report")],
    "h9": [X(S.ex_thousands)],
    "h10": [X(S.ex_stop), L(mode="sun", cam="room", act="idle", mouth="grin",
                            others=[CL(x=1180, act="idle", mouth="smile", talk=0.0),
                                    dict(who="leo5", x=1020, facing=-1, act="wave", mouth="grin")])],
    "h10b": [X(S.ex_report), L(mode="sun", cam="wide", act="idle", mouth="smile", ruth=True,
                               others=[CL(x=1230, act="idle", mouth="grin", talk=0.0),
                                       dict(who="leo5", x=1040, facing=-1, act="idle", mouth="grin")])],
    "h11": [X(S.logo_card)],
    "h12": [X(S.end_screen, variant=v) for v in range(5)],
}

NO_BADGE = {"o4", "o5", "o6", "h7", "h8", "h9", "h11", "h12"}
MAXSHOT = 5.0


WRITTEN = [("thirty-four years", "34 years"), ("Forty percent? Ruth, nothing pays forty percent.", "40%? Ruth, nothing pays 40%."),
           ("Eight point six billion dollars", "$8.6 billion"), ("twenty-three thousand complaints", "23,000 complaints"),
           ("for thirty years", "for 30 years"), ("over sixty reported losing more than seven and a half billion dollars",
            "over 60 reported losing more than $7.5 billion"), ("thirty-eight thousand five hundred dollars", "$38,500"),
           ("I C three dot gov", "ic3.gov")]


def written(textv):
    for a, b in WRITTEN:
        textv = textv.replace(a, b)
    return textv


def chunks(textv):
    """Caption chunks: whole sentences, split further at commas when long."""
    import re
    textv = written(textv)
    parts = [p.strip() for p in re.split(r"(?<!Mrs\.)(?<!Mr\.)(?<=[.!?])\s+", textv) if p.strip()]
    out = []
    for p in parts:
        if len(p) > 62 and "," in p:
            bits = [b.strip() for b in p.split(",")]
            cur = ""
            for b in bits:
                nxt = (cur + ", " + b) if cur else b
                if len(nxt) > 62 and cur:
                    out.append(cur + ",")
                    cur = b
                else:
                    cur = nxt
            out.append(cur)
        else:
            out.append(p)
    return out


def build(tl):
    T = []
    caps = []
    badges = []
    for i, b in enumerate(tl["beats"]):
        a, e = (0.0 if i == 0 else b["start"]), b["end"]
        if b["kind"] == "year":
            T.append((a, e, S.year_card, dict(year=b["year"], title=b.get("title", ""))))
            continue
        shots = SHOTS[b["id"]]
        n = len(shots)
        for j, (fn, kw) in enumerate(shots):
            s0 = a + (e - a) * j / n
            s1 = a + (e - a) * (j + 1) / n
            kw = dict(kw)
            if fn in (S.living, S.phone_shot) and "year" not in kw:
                kw["year"] = b["year"]
            if fn is S.living and kw.get("mouth") == "talk" and b["kind"] == "cast" and b.get("voice") == "ruth":
                kw["talk"] = 1.0
            T.append((s0, s1, fn, kw))
        if b["id"] not in NO_BADGE:
            badges.append((a, e, S.badge, dict(year=b["year"])))
        if b["kind"] in ("vo", "cast") and b.get("vend"):
            who = "thomas" if b["kind"] == "vo" else b["voice"]
            cs = chunks(b["text"])
            tot = sum(len(c) for c in cs)
            t0 = b["vstart"]
            span = b["vend"] - b["vstart"]
            for c in cs:
                dt = span * len(c) / tot
                caps.append((t0, t0 + dt, S.caption, dict(text_s=c, who=who)))
                t0 += dt
    return T + badges + caps, tl["total"]


def check(T, total):
    bad = []
    seen = {}
    shots = [x for x in T if x[2] not in (S.caption, S.badge)]
    shots.sort(key=lambda x: x[0])
    last = 0.0
    for a, e, fn, kw in shots:
        if e - a > MAXSHOT + 1e-6:
            bad.append(f"too long {e - a:.2f}s at {a:.1f} {fn.__name__}")
        if a - last > 0.02:
            bad.append(f"gap {last:.2f}-{a:.2f}")
        last = max(last, e)
        key = fn.__name__ + repr(sorted(kw.items()))
        if key in seen:
            bad.append(f"repeat at {a:.1f} and {seen[key]:.1f}: {fn.__name__}")
        seen[key] = a
    if total - last > 0.05:
        bad.append(f"gap at end {last:.2f}-{total:.2f}")
    return bad


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    bad = check(T, total)
    if "--check" in args or "--list" in args:
        if "--list" in args:
            for a, b, fn, p in T:
                if fn not in (S.caption, S.badge):
                    print(f"{a:7.2f} {b:7.2f} {b - a:5.2f}  {fn.__name__} {p or ''}"[:200])
        print("\n".join(bad) or "check OK")
        return
    if bad:
        raise SystemExit("montage check failed:\n" + "\n".join(bad))
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
