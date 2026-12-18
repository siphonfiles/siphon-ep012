"""English captions (SRT) for ep. 012 (documentary version): one cue per sentence (long sentences split
at a comma), timed by character share inside each spoken line.
Usage: python3 scripts/make_captions_ep012.py -> episodes/publish/012-captions-en.srt"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tl = json.load(open(os.path.join(ROOT, "graphics/doc/ep012_full.timeline.json")))
MAXC = 80

SHOW = [("Thirty-four years", "34 years"), ("thirty-four years", "34 years"), ("forty percent", "40 percent"),
        ("Forty percent", "40 percent"), ("fourteen minutes past one in the morning", "1:14 in the morning"),
        ("one thousand, four hundred and twelve dollars", "$1,412"), ("Eight point six billion dollars", "$8.6 billion"),
        ("one hundred and eighty-six thousand dollars", "$186,000"), ("twenty-three thousand", "23,000"),
        ("two million", "2 million"), ("twenty percent", "20 percent"), ("Ninety-six thousand dollars", "$96,000"),
        ("thirty years", "30 years"), ("sixty-seventh", "67th"), ("seven and a half billion dollars", "$7.5 billion"),
        ("thirty-eight thousand five hundred dollars", "$38,500"), ("nine hundred and twenty-nine million dollars", "$929 million"),
        ("Five hundred and eighty-four million", "$584 million"), ("over sixty", "over 60"), ("I C three dot gov", "ic3.gov"),
        ("a million complaints", "a million complaints"), ("seven years", "seven years")]

def chunks(text):
    for a, b in SHOW:
        text = text.replace(a, b)
    text = text.replace("Mrs. ", "Mrs\u00a0")
    out = []
    for s in re.split(r"(?<=[.?!])\s+", text.strip()):
        while len(s) > MAXC:
            cut = [m.end() for m in re.finditer(r",\s", s) if 20 < m.end() < len(s) - 10]
            if not cut:
                break
            k = min(cut, key=lambda c: abs(c - len(s) / 2))
            out.append(s[:k].strip()); s = s[k:].strip()
        out.append(s)
    out = [c.replace("\u00a0", ". ") for c in out if c]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= 48:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged

cues = []
for b in tl["beats"]:
    if b["kind"] in ("vo", "cast") and b.get("vend"):
        cs = chunks(b["text"]); tot = sum(len(c) for c in cs); t0 = b["vstart"]; span = b["vend"] - b["vstart"]
        for c in cs:
            dt = span * len(c) / tot; cues.append((t0, t0 + dt, c)); t0 += dt

def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

with open(os.path.join(ROOT, "episodes/publish/012-captions-en.srt"), "w") as f:
    for i, (a, e, c) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(e)}\n{c}\n\n")
print(len(cues), "cues")
