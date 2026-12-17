"""Episode 010 'The Wrong Number' (pig butchering), cut to the sound timeline from sound/ep010/ep010_mix.py.
Vivid 2D puppet animation drawn in code (toon.py + scenes_pb1/2). Thomas's voice only, never on screen.
Every line gets its own scene; nothing is used twice; every scene moves on every frame.

Usage:
  SIPHON_THEME=ep010pb python3 ep010.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import toon  # noqa: E402
import scenes_pb1 as A  # noqa: E402
import scenes_pb2 as B  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
toon.FONT = os.environ.get("SIPHON_HEAD", "Fredoka")

# line id -> scene (a few scenes cover two consecutive lines)
LINES = [
    ("t1", A.t_buzz), ("t2", A.t_message), ("t3", A.t_reply), ("t4", A.t_flight), ("t5", A.t_billions),
    ("t6", A.t_prisoner), ("TITLE", A.title_card),
    ("CH1", 1), ("a1", A.a_meet), ("a2", A.a_built), ("a3", A.a_life), ("a4", A.a_tuesday), ("a5", A.a_grace_hello),
    ("a6", A.a_grace_photos), ("a7", A.a_no_money), ("a8", A.a_listens), ("a9", A.a_mornings), ("a10", A.a_fatten),
    ("a11", A.a_pigs),
    ("CH2", 2), ("b1", A.b_uncle), ("b2", A.b_new_car), ("b3", A.b_screenshot), ("b4", A.b_could_i),
    ("b5", A.b_careful), ("b6", A.b_link), ("b7", A.b_platform), ("b8", A.b_deposit), ("b9", A.b_profit),
    ("b10", A.b_withdraw_ok), ("b11", None), ("b12", A.b_proof),
    ("CH3", 3), ("c1", A.c_more), ("c2", A.c_climb), ("c3", A.c_event), ("c4", A.c_savings), ("c5", A.c_secret),
    ("c6", A.c_million), ("c7", A.c_vip), ("c8", A.c_not_real), ("c9", A.c_typing), ("c10", A.c_money_path),
    ("CH4", 4), ("d1", B.d_withdraw), ("d2", B.d_tax), ("d3", B.d_scale), ("d4", B.d_borrow), ("d5", B.d_frozen),
    ("d6", B.d_grace_help), ("d7", B.d_last), ("d8", B.d_gone), ("d9", B.d_broke), ("d10", B.d_recovery),
    ("d11", B.d_fbi_warn),
    ("CH5", 5), ("e1", B.e_who), ("e2", B.e_skip), ("e3", B.e_mask), ("e4", B.e_job_ad), ("e5", B.e_compound),
    ("e6", B.e_passport), ("e7", B.e_manual), ("e8", B.e_hundreds), ("e9", B.e_never_heard), ("e10", B.e_both),
    ("CH6", 6), ("f1", B.f_indictment), ("f2", B.f_group), ("f3", B.f_behind), ("f4", B.f_phone_farm),
    ("f5", B.f_thirty), ("f6", B.f_btc), ("f7", B.f_record), ("f8", B.f_arrest), ("f9", B.f_bank),
    ("f10", B.f_alleged),
    ("CH7", 7), ("g1", B.g_multiply), ("g2", B.g_complaints), ("g3", B.g_iceberg), ("g4", B.g_un),
    ("g5", B.g_launder), ("g6", B.g_calls), ("g7", B.g_unaware),
    ("CH8", 8), ("h1", B.h_intro), ("h2", B.h_warm), ("h3", B.h_video), ("h4", B.h_store), ("h5", B.h_up),
    ("h6", B.h_fee), ("h7", B.h_compare), ("h8", B.h_report),
    ("END", None), ("k1", B.k_room), ("k2", B.k_typing), ("k3", B.k_same), ("k4", B.k_you), ("k5", B.k_dont),
    ("k6", B.k_end),
]


def build(tl):
    ev = tl["events"]
    v = {e["id"]: e["t"] for e in ev if e["kind"] == "voice"}
    cards = [e["t"] for e in ev if e["kind"] == "card"]
    total = tl["total"]
    assert len(cards) == 10, f"expected 10 cards (title, 8 chapters, ending), got {len(cards)}"
    start = {"TITLE": cards[0], "END": cards[9]}
    for n in range(1, 9):
        start[f"CH{n}"] = cards[n]
    marks = []   # (time, scene fn or chapter number or None = continue previous)
    for key, fn in LINES:
        t0 = 0.0 if key == "t1" else (start[key] if key in start else v[key])
        marks.append((t0, key, fn))
    T = []
    for i, (t0, key, fn) in enumerate(marks):
        t1 = marks[i + 1][0] if i + 1 < len(marks) else total
        if fn is None:          # extend the previous scene over this line / card
            a, _, f, p = T[-1]
            T[-1] = (a, t1, f, p)
            continue
        if isinstance(fn, int):
            T.append((t0, t1, B.chapter, {"n": fn}))
        else:
            T.append((t0, t1, fn, {}))
    check(T, total)
    return T, total


def check(T, total):
    bad = [(round(a, 2), round(b, 2), fn.__name__) for a, b, fn, p in T if b - a < 1.0]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T, T[1:]):
        if abs(a2 - b1) > 0.01:
            raise SystemExit(f"GAP/OVERLAP: {f1.__name__} ends {b1:.2f}, {f2.__name__} starts {a2:.2f}")
    names = [fn.__name__ + str(p.get("n", "")) for a, b, fn, p in T]
    dup = sorted({n for n in names if names.count(n) > 1})
    if dup:
        raise SystemExit(f"REPEAT: {dup}")
    if abs(T[-1][1] - total) > 0.01:
        raise SystemExit("timeline does not reach the end")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:5.1f}  {fn.__name__} {p or ''}")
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
