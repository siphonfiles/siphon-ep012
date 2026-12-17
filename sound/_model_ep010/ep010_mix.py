"""Ep. 010 'The Wrong Number' (pig butchering) sound plan. Thomas's voice only; vivid 2D animation.
Teaser with bass hits; curious_pluck (bright marimba) while the friendship and the app look wonderful (acts 1-3),
spy_wire when it turns (act 4-6), memory_piano for the close. Every stop is a slow fade (house rule).
Usage: python3 sound/ep010/ep010_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)"""
import json, os, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

EM.MUSIC_DB["bed"] = -17
V = lambda i, p=0.45: [("voice", i), ("pause", p)]
H = lambda i, p=0.8: [("voice", i), ("hit",), ("pause", p)]
SEC = 1.0
FADE = ("music", "fade:3.5", -2.2)


def chapter(track, lvl="bed", card=1.8):
    return [("card", card), ("track", track), ("level", lvl), ("music", "full@2.5")]


def run(prefix, n, last_pause=SEC, hits=(), pauses=None):
    out = []
    for k in range(1, n + 1):
        i = f"{prefix}{k}"
        p = (pauses or {}).get(i, last_pause if k == n else 0.45)
        out += H(i, p) if i in hits else V(i, p)
    return out


P = []
# TEASER
P += [("level", "teaser"), ("track", "spy_wire"), ("music", "full@1.5"), ("pause", 1.0)]
P += V("t1", .6) + V("t2", .7) + V("t3", .7) + H("t4", .8) + H("t5", .8) + V("t6", .4)
P += [("music", "fade:2.5")] + [("pause", .8), ("drop",), ("card", 3.6)]           # title card
# ACT 1 - the friend (bright)
P += chapter("curious_pluck") + run("a", 11, SEC, hits=("a11",), pauses={"a1": .5, "a7": .35})
# ACT 2 - the app
P += chapter("curious_pluck") + run("b", 12, SEC, hits=("b10",), pauses={"b5": .35})
# ACT 3 - the climb (the turn starts at c8)
P += chapter("curious_pluck") + run("c", 7, .5) + [FADE] + V("c8", .6) + V("c9", .5) + H("c10", SEC)
# ACT 4 - the butchering (darker)
P += chapter("spy_wire", "narration") + run("d", 11, SEC, hits=("d7", "d9"), pauses={"d6": .35})
# ACT 5 - who was typing
P += chapter("spy_wire", "narration") + run("e", 10, SEC, hits=("e10",))
# ACT 6 - the prince
P += chapter("spy_wire", "narration") + run("f", 10, SEC, hits=("f6",))
# ACT 7 - the scale
P += chapter("curious_pluck") + run("g", 7, SEC, hits=("g7",))
# ACT 8 - the tells
P += chapter("curious_pluck") + run("h", 8, SEC, pauses={"h1": .6})
# ENDING
P += [("music", "fade:2.0"), ("pause", .6), ("card", 1.2), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("k1", .7) + V("k2", .8) + V("k3", .9) + V("k4", .8) + V("k5", 1.0) + V("k6", 1.0) \
    + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
