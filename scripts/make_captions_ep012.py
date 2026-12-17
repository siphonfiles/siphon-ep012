"""English captions (SRT) for ep. 012, same chunks and timing as the burned-in captions (graphics/motion/ep012.py).
Usage: python3 scripts/make_captions_ep012.py -> episodes/publish/012-captions-en.srt"""
import json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "graphics/motion"))
os.environ.setdefault("SIPHON_SCALE", "1")
import ep012
tl = json.load(open(os.path.join(ROOT, "graphics/motion/ep012_full.timeline.json")))
cues = []
for b in tl["beats"]:
    if b["kind"] in ("vo", "cast") and b.get("vend"):
        cs = ep012.chunks(b["text"]); tot = sum(len(c) for c in cs); t0 = b["vstart"]; span = b["vend"] - b["vstart"]
        for c in cs:
            dt = span * len(c) / tot; cues.append((t0, t0 + dt, c)); t0 += dt
def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
with open(os.path.join(ROOT, "episodes/publish/012-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
