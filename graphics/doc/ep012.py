"""Episode 012 (documentary): "The Man Who Never Existed" - a composite romance-then-investment scam, 2019-2026.
Thomas only as the narrating voice, never on screen. The family speaks over photoreal stills (generated, fictional people, faces visible),
the scammer's chat and the fake app are drawn in code (ILLUSTRATIVE), the FBI/FTC facts are cards with sources.
No subtitles in the picture; the captions are separate SRT files.

Usage:
  python3 ep012.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
Guards: check_unique, check_no_flash, check_max_scene (<= 5 s, except the end card).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep009 as N  # noqa: E402
import scenes_ep012 as R  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep012", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0

OUTSIDE = {"b4_oil_rig_night", "d5_house_by_sea", "d9_bank_door_night", "e8_single_lamp", "f8b_house_moving_van",
           "g6_second_wave"}
FOG = {"b4_oil_rig_night": dict(floor=0.55, speed=25, haze=0.12, density=0.3),
       "g6_second_wave": dict(floor=0.6, speed=28, haze=0.12, density=0.3),
       "d5_house_by_sea": dict(floor=0.6, speed=22, haze=0.10, density=0.25)}
_D = os.path.join(ROOT, "illustrations", "ep012")
LIGHTS = {}
if os.path.exists(os.path.join(_D, "lights.json")):
    LIGHTS = {k: tuple(v) for k, v in json.load(open(os.path.join(_D, "lights.json"))).items()}
REJECTED = set()
if os.path.exists(os.path.join(_D, "rejected.json")):
    REJECTED = set(json.load(open(os.path.join(_D, "rejected.json"))))
SUBS = {}           # a rejected picture -> the one used in its place
if os.path.exists(os.path.join(_D, "subs.json")):
    SUBS = json.load(open(os.path.join(_D, "subs.json")))


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in FOG:
        q["fog"] = FOG[name]
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def with_badge(fn, year):
    def g(ctx, t, d, **p):
        fn(ctx, t, d, **p)
        R.badge(ctx, t, d, year)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


# ---------------- the cut ----------------
def build(tl):
    beats = tl["beats"]
    total = tl["total"]
    st = {b["id"]: b["start"] for b in beats}
    order = [b["id"] for b in beats]
    T = []
    year = [None]
    cnt = {"chat": 0, "app": 0}

    def span(k):
        i = order.index(k)
        return st[k], (st[order[i + 1]] if i + 1 < len(order) else total)

    def P(fn, **p):
        return (fn, p)

    def IL(name, move="in", fallback=None, **p):
        name = SUBS.get(name, name)
        if _have(name):
            fn = S.illus if year[0] is None else with_badge(S.illus, year[0])
            return (fn, il_params(name, move, **p))
        return (S.statement, dict(line=fallback or p.get("statement") or p.get("kicker") or name, color=S.GREY))

    def ST(line, color=None, v=0):
        return (E.statement_v, dict(v=v, line=line, color=color or S.INK))

    def CHAT(msgs, **p):
        cnt["chat"] += 1
        return (R.phone_chat, dict(messages=msgs, v=cnt["chat"], **p))

    def APP(kind, **p):
        cnt["app"] += 1
        return (R.app_screen, dict(kind=kind, v=cnt["app"], **p))

    def L(k, *shots, cuts=None, start=None):
        a, b = span(k)
        if start is not None:
            a = start
        n = len(shots)
        fr = cuts or [i / n for i in range(1, n)]
        edges = [a] + [a + f * (b - a) for f in fr] + [b]
        for (fn, p), x0, x1 in zip(shots, edges, edges[1:]):
            T.append((x0, x1, fn, p))

    def YEAR(y, title, prev):
        year[0] = None
        L(f"y{y}", P(R.year_card, year=y, title=title, prev=prev, v=y))
        year[0] = y

    # ---------------- COLD OPEN (2026) ----------------
    T.append((0.0, st["o1"], blank, {}))
    L("o1", IL("o1_flat_night", "in", kicker="2026"))
    L("o1b", IL("o1b_door_knock", "in", kicker="CLAIRE"))
    L("o2", IL("o2_phone_armrest_glow", "in"), APP("zero", value=1412.0, sub="dark"), cuts=[0.5])
    L("o3", IL("o3_chair_dark", "in", statement="She never chose to give her money away."),
        IL("o3_table_for_two", "in", statement="A man asked her to."))
    L("o4", IL("o4_phone_in_hands", "in", kicker="SEVEN YEARS", statement="One phone."))
    L("o5", P(R.title_ep))
    L("o6", P(R.composite_note), IL("o7_case_files", "in", kicker="FBI · FTC", statement="Every step is real."))
    L("o7", P(N.episode_map, rows=[("THE MESSAGE", "HOW IT FOUND HER"), ("THE MONEY", "WHERE IT REALLY WENT"),
                                    ("THE END", "WHAT THE FBI SAYS")], ticks=[0.8, 1.8, 2.8],
              title="YEAR BY YEAR"),
        ST("Year by year.", S.AMBER, v=6))

    # ---------------- 2019 ----------------
    YEAR(2019, "THE MESSAGE", None)
    L("a1", IL("a1_doorway_daughter", "in", kicker="CLAIRE · HER DAUGHTER"))
    L("a1r", IL("a1r_ruth_fine", "in", kicker="RUTH · 61"))
    L("a2", IL("a2_two_cups", "in"), IL("a2_empty_second_chair", "in", kicker="WIDOWED"), cuts=[0.5])
    L("a3", IL("a3_friend_tea", "in", kicker="JOAN · HER FRIEND"))
    L("a3r", IL("a3r_ruth_maybe", "in"))
    L("a4", IL("a4_phone_face_down", "in", kicker="TUESDAY NIGHT"))
    L("a4d", CHAT([(0.4, False, "Hi Linda! Still on for Sunday?")], name="Unknown", sub="+1 · new number",
                  initial="?", stamp="TUESDAY 9:12 PM"))
    L("a5", IL("a5_glasses_and_phone", "in"))
    L("a5d", CHAT([(0.1, True, "Wrong number, dear."), (0.4, False, "So sorry! You sound lovely, though."),
                   (2.2, False, "I'm Daniel.")], name="Unknown", sub="+1 · new number", initial="?"),
        IL("a5d_ruth_smiles_phone", "in"), cuts=[0.55])
    L("a6", IL("a6_night_glow", "in", kicker="1:14 AM"), IL("a6b_ruth_laughing", "in"), cuts=[0.5])
    L("a7", P(E.explainer_v, v=0, name="THE FBI CALLS IT", lines=[(0.3, "A confidence"), (0.9, "or romance scam")],
              source="[S1]"),
        ST("You think it's a relationship. It's a con.", S.AMBER, v=0))
    L("a8", P(R.flow_steps, title="HOW IT STARTS", steps=["A TEXT OR A DATING APP", "A PRIVATE APP",
                                                          "NOBODY ELSE CAN SEE"], source="[S2]"),
        IL("a8_corridor_door", "in", statement="Where nobody else can see."))
    L("a9", IL("a9_wedding_rings", "in", kicker="34 YEARS MARRIED"),
        IL("a9_notification_hallway", "in", statement="The message found her."))

    # ---------------- 2020 ----------------
    YEAR(2020, "DANIEL", 2019)
    L("b1", IL("b1_friend_coat", "in", kicker="JOAN"))
    L("b2", IL("b2_phone_to_chest", "in"))
    L("b3", IL("b3_kitchen_daughter", "in", kicker="CLAIRE"))
    L("b3r", IL("b3r_ruth_defensive", "in"))
    L("b4", P(R.video_call, v=0))
    L("b4d", IL("b4d_ruth_dark_call", "in"),
        CHAT([(0.3, False, "The camera's broken, sweetheart."), (1.4, False, "The signal out here on the rig is terrible.")]),
        IL("b4_oil_rig_night", "right", kicker="WHAT HE SAID", statement="An oil rig."))
    L("b5", P(R.photo_message, v=1))
    L("b5d", IL("b5d_ruth_touches_photo", "in"), IL("b5_hard_hat", "in", statement="Two more months."), cuts=[0.55])
    L("b6", IL("b6_christmas_phone", "in", kicker="CHRISTMAS · ON VIDEO"))
    L("b6b", IL("b6b_baby_shoes", "in", kicker="A GRANDSON"))
    L("b6r", IL("b6r_ruth_joy", "in"))
    L("b6c", IL("b6c_back_to_phone", "in"),
        CHAT([(0.3, False, "Merry Christmas, my darling."), (1.2, False, "I wish I was there.")]), cuts=[0.5])
    L("b7", P(S.checklist, title="DANIEL", items=[(0.3, "Engineer on an oil rig"), (1.4, "Never on camera")]),
        IL("b8_military_boots", "in", statement="Far away. Always busy."))
    L("b8", P(N.paper_note, v=0, title="FTC · THE STORIES THEY TELL", items=[(0.3, "Working on an oil rig"),
                                                                           (1.2, "In the military"),
                                                                           (2.1, "Can't meet in person")],
              source="[S2]"),
        ST("The FTC lists that exact story.", S.AMBER, v=1))
    L("b9", P(R.red_flags, title="SIGN 1", items=[(0.3, "Never meets"), (1.2, "Never on camera")], source="[S2]"),
        IL("b9_torn_ticket", "in", statement="There's always a reason."))
    L("b10", IL("b10_morning_coffee", "in", kicker="EVERY MORNING", statement="He asked for nothing."))
    L("b10d", CHAT([(0.3, False, "Good morning, beautiful."), (1.3, False, "Did you sleep well?")], stamp="7:02 AM"))
    L("b11", P(E.quote_v, v=0, quote="A sophisticated, long-term scam.", who="FBI · IC3", source="[S1]"),
        IL("b11_hourglass", "in", statement="Trust takes time."))

    # ---------------- 2021 ----------------
    YEAR(2021, "THE INVESTMENT", 2020)
    L("c1", IL("c1_daughter_baby_door", "in", kicker="LEO"))
    L("c1r", IL("c1r_ruth_meets_leo", "in"))
    L("c2", IL("c2_grandma_baby", "in"), IL("c2b_grandma_baby", "in"), cuts=[0.55])
    L("c3", CHAT([(0.3, False, "My uncle runs a trading app."), (1.8, False, "I made forty percent this month.")]),
        IL("c3_hands_typing", "in"), cuts=[0.6])
    L("c4", CHAT([(0.3, False, "Want me to show you?"), (1.4, False, "Start with a thousand.")]),
        IL("c4_bank_card", "in"), cuts=[0.6])
    L("c4r", IL("c4r_ruth_card", "in"))
    L("c5", APP("balance", value=1412.0, sub="+41.2% this month"), IL("c5_glow_on_hair", "in"), cuts=[0.6])
    L("c6", IL("c6_friend_kitchen", "in", kicker="JOAN"))
    L("c6r", IL("c6r_ruth_shows_phone", "in"))
    L("c6b", IL("c6b_rattle", "in", kicker="LEO · FIRST WORD"))
    L("c7", P(E.explainer_v, v=1, name="PER THE FBI", lines=[(0.3, "They pose as insiders"),
                                                             (1.3, "They show profits"), (2.3, "that do not exist")],
              source="[S1]"),
        IL("c7_puppet_strings", "in", statement="This is the turn."))
    L("c8", P(E.quote_v, v=1, quote="Offer to help you get started in cryptocurrency investing.",
              who="FTC · A ROMANCE SCAMMER MAY", source="[S2]"),
        IL("c8_gold_coins", "in"))
    L("c9", ST("The numbers only exist on the screen.", S.AMBER, v=2))
    L("c10", P(N.count_up, v=0, value=8.6, prefix="$", suffix=" BILLION", caption="INVESTMENT FRAUD · 2025 · REPORTED",
               count_for=1.2, source="[S1]"),
        IL("c10_complaint_archive", "in", kicker="THE COSTLIEST CRIME THE FBI TRACKED"))

    # ---------------- 2022 ----------------
    YEAR(2022, "THE LOAN", 2021)
    L("d1", IL("d1_bank_counter", "in", kicker="HER BANK"))
    L("d2", IL("d2_form_pulled_back", "in"))
    L("d3", IL("d3_toys_floor", "in", kicker="CLAIRE"))
    L("d3r", IL("d3r_ruth_ignores_leo", "in"))
    L("d4", APP("loan", value=186000.0, sub="+38.7% this year"), ST("A loan. To invest even more.", S.AMBER, v=3),
        cuts=[0.62])
    L("d5", CHAT([(0.3, False, "We're so close, my love."), (1.5, False, "Our house by the sea.")]),
        IL("d5_house_by_sea", "right"), cuts=[0.55])
    L("d6", IL("d6_empty_sunday_chair", "in", kicker="THREE SUNDAYS"))
    L("d6b", IL("d6b_birthday_cake", "in", kicker="HER BIRTHDAY"))
    L("d6c", IL("d6c2_ruth_phone_cake", "in"), IL("d6c_candles_down", "in"), cuts=[0.55])
    L("d7", P(R.loan_spiral, source="[S1]"), IL("d7_statements_drawer", "in", kicker="THE FBI DESCRIBES THIS MOVE"))
    L("d8", P(R.money_drain, source="[S1]"), IL("d8_empty_frame", "in", statement="A picture, not money."))
    L("d9", IL("d9_bank_door_night", "in", kicker="THE BANK ASKED", statement="The right question."),
        ST("She was already on the other side of it.", S.GREY, v=4))

    # ---------------- 2023 ----------------
    YEAR(2023, "THE WALL", 2022)
    L("e1", IL("e1_daughter_photos", "in", kicker="CLAIRE"),
        ST("A stolen photo.", S.INK, v=5))
    L("e1r", IL("e1r_ruth_snatches", "in"))
    L("e2", IL("e2_phone_to_chest_away", "in"),
        CHAT([(0.3, False, "They don't want you to be happy, Ruth."), (1.4, False, "Only I see you.")]), cuts=[0.4])
    L("e3", IL("e3_friend_coat_phone", "in", kicker="JOAN"))
    L("e4", IL("e4_hand_on_door", "in"))
    L("e5", IL("e5_door_closing_sofa", "in"))
    L("e6", P(R.missed_calls, v=2, n=9))
    L("e6b", IL("e6b_party_balloons", "in", kicker="LEO'S PARTY"))
    L("e7", IL("e7_silhouettes_glass", "in", statement="The people who love her sound like the enemy."))
    L("e8", ST("That isn't weakness. It's the design.", S.AMBER, v=0),
        IL("e8_single_lamp", "in", statement="One voice, every morning."))
    L("e9", P(E.explainer_v, v=2, name="THE FTC'S ADVICE", lines=[(0.3, "Talk to someone you trust")],
              source="[S2]"))
    L("e10", P(N.count_up, v=1, value=23000, prefix="", suffix="+", caption="ROMANCE SCAM COMPLAINTS · 2025 · FBI",
               count_for=1.4, source="[S1]"),
        IL("e10_complaint_pile", "in"))

    # ---------------- 2024 ----------------
    YEAR(2024, "THE FEE", 2023)
    L("f1", CHAT([(0.3, False, "Last step, my love."), (1.4, False, "Pay the release fee and the two million is yours."),
                  (3.0, False, "Then I come home.")]),
        IL("f1b_ruth_hopeful", "in"), IL("f1_packed_suitcase", "in"), cuts=[0.45, 0.75])
    L("f2", IL("f2_boxes_around_chair", "in", kicker="SOLD"))
    L("f3", APP("withdraw"), IL("f3_calculator_bills", "in"), cuts=[0.62])
    L("f4", IL("f4_toy_car_window", "in", kicker="CLAIRE"))
    L("f4b", IL("f4b_answering_machine", "in", kicker="JOAN · STILL CALLING"))
    L("f4c", IL("f4c_signing_papers", "in"), IL("e6_phone_vibrating", "in"), cuts=[0.55])
    L("f5", IL("f5_movers_sofa", "in"), IL("f5b_chair_alone", "in"))
    L("f6", P(R.fee_stairs, source="[S1]"),
        IL("f6_vault_door", "in", kicker="PER THE FBI", statement="Taxes and fees first."))
    L("f7", P(R.balance_frozen, source="[S1]"))
    L("f8", IL("f8_keys_on_counter", "in", kicker="30 YEARS IN THAT HOUSE"),
        IL("f8b_house_moving_van", "left", statement="The fee came out of the sale."))

    # ---------------- 2025 ----------------
    YEAR(2025, "THE SILENCE", 2024)
    L("g1", IL("g1_rented_flat", "in", kicker="A RENTED FLAT"), IL("g1b_card_on_table", "in", kicker="HAPPY 67TH"))
    L("g2", P(R.notice_screen, v=3, title="MESSAGE NOT DELIVERED",
              lines=["This account no longer exists."], col=S.GREY),
        IL("g2_dark_phone", "in"), cuts=[0.6])
    L("g3", IL("g3b_ruth_window_rain", "in"))
    L("g4", P(R.notice_screen, v=4, title="FUNDS RECOVERY UNIT",
              lines=["We can get your money back.", "Small fee."], col=R.BLUE, sender="Recovery Unit"),
        IL("g4_lifebuoy", "in"), cuts=[0.6])
    L("g5", IL("g5_phone_rain", "in", kicker="CLAIRE"))
    L("g5r", IL("g5r_ruth_ashamed", "in"))
    L("g5b", IL("g5b_child_drawing", "in", kicker="FROM LEO"))
    L("g6", IL("g6_second_wave", "in", kicker="THE SECOND WAVE"),
        P(R.red_flags, v=1, title="PER THE FBI", items=[(0.3, "Fake recovery services"), (1.3, "One more fee")],
          source="[S1]"))
    L("g7", P(N.count_up, v=3, value=1000000, prefix="", suffix="+", caption="COMPLAINTS · TO THE FBI'S IC3 · 2025",
              count_for=1.4, source="[S1]"),
        IL("g7_server_corridor", "in"))
    L("g8", P(E.big_number_v, v=0, value=7.5, prefix="$", suffix="B+", decimals=1, caption="LOST BY PEOPLE OVER 60 · 2025",
              count_for=1.0, source="[S1]"),
        P(N.count_up, v=2, value=38500, prefix="$", suffix="", caption="ON AVERAGE · EACH · ABOUT", count_for=1.0,
          source="[S1]"))

    # ---------------- 2026 ----------------
    YEAR(2026, "HOME", 2025)
    L("h1", IL("h1_family_doorway", "in", kicker="CLAIRE"))
    L("h2", IL("h2_boy_armrest", "in", kicker="LEO · 5"))
    L("h3", IL("h3_head_bowed", "in"))
    L("h4", IL("h4_daughter_hug", "in"))
    L("h4r", IL("h4r_ruth_sobbing", "in"))
    L("h4c", IL("h4c_family_embrace", "in"))
    L("h5", IL("h5_phone_face_down", "in"), IL("h5b_hands_holding", "in"))
    L("h6", APP("zero", value=0.0))
    year[0] = None
    L("h7", P(R.figure_card, value=929287469, lead="In 2025, Americans reported losing", tail="to romance scams.",
              source="FBI · IC3 · 2025 [S1]", v=0, count_for=2.0),
        ST("And those are only the losses that were reported.", S.GREY, v=1), cuts=[0.55])
    L("h8", P(R.figure_card, value=584000000, lead="Of that,", tail="was lost by people over 60.",
              source="FBI · IC3 · 2025 [S1]", v=1, count_for=1.6))
    L("h9", IL("h9_many_armchairs", "in", statement="She's thousands of them."))
    L("h10", ST("Someone you've never met is teaching you to invest?", S.INK, v=3),
        IL("h10_two_hands_phone", "in", statement="Stop. Call someone you have met."))
    L("h10b", P(R.report_card), IL("h10b_open_door", "in"))
    end_at = min(total, st["h12"] + 1.0)
    L("h11", IL("h11_chair_morning", "in"), start=None)
    T[-1] = (T[-1][0], end_at, T[-1][2], T[-1][3])
    T.append((end_at, total, S.end_card, {}))

    T.sort(key=lambda x: x[0])
    T[:] = _fill_gaps(T, total)
    check_unique(T)
    check_no_flash(T, total)
    check_max_scene(T, total)
    return T, total


def _fill_gaps(T, total):
    out = []
    for i, (a, b, fn, p) in enumerate(T):
        if i + 1 < len(T):
            na = T[i + 1][0]
            if b < na - 0.02 and na - b < 1.5:
                b = na
            elif b > na:
                b = na
        out.append((a, b, fn, p))
    return [x for x in out if x[1] - x[0] > 0.02]


def check_unique(T):
    T0 = [(a, b, getattr(fn, "base", fn), p) for a, b, fn, p in T]
    free = (S.statement, E.statement_v, blank, S.illus)
    designs = [(fn.__name__, p.get("v"), p.get("mode")) for a, b, fn, p in T0 if fn not in free]
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    names = [p["name"] for a, b, fn, p in T0 if fn is S.illus]
    dn = sorted({n for n in names if names.count(n) > 1})
    lines = [p["line"] for a, b, fn, p in T0 if fn is E.statement_v]
    dl = sorted({n for n in lines if lines.count(n) > 1 and n.strip()})
    if dd or dn or dl:
        raise SystemExit(f"REPEAT: designs {dd} pictures {dn} lines {dl}")


def check_no_flash(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a < 1.0 and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T, T[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {getattr(f1, '__name__', '?')} {a1:.2f}-{b1:.2f} / {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f}")


def check_max_scene(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a > MAX_SHOT + 1e-3 and fn is not S.end_card]
    if bad:
        raise SystemExit(f"TOO LONG (> {MAX_SHOT} s): {bad}")
    if T[0][0] > 0.05 or T[-1][1] < total - 0.05:
        raise SystemExit("timeline does not cover the whole episode")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:4.1f}  {getattr(fn, '__name__', '?'):16s} "
                  f"{p.get('name') or p.get('line') or p.get('title') or p.get('kind') or ''}")
        print(len(T), "shots ·", f"{total:.1f}s")
        return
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
