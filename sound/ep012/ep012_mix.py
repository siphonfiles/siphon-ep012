"""Ep. 012 mix: voices in beat order, a sad piano that changes with the years, small sound effects.

usage: python3 ep012_mix.py <vo_dir> <cast_dir> <out.wav>
writes graphics/motion/ep012_full.timeline.json (beats with slot + voice times, "total").
The piano follows the years and goes quiet under every voice (ducking). Master: ffmpeg loudnorm later.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from sting_design import SR, lowpass, highpass  # noqa: E402
from heist_design import room  # noqa: E402
from heist_tracks import piano_note  # noqa: E402

rng = np.random.default_rng(12)

GAP_CAST = 0.42     # after a family line (v2: a real conversation, no dead air)
GAP_VO = 0.34        # between Thomas lines
GAP_SWITCH = 0.5     # scene <-> narration
PRE_YEAR = 0.35      # breath before a year card
DOOR_IDS = {"o1", "o1b", "h1"}
PING_IDS = {"a4d", "a5d", "b4d", "b5d", "b10d", "c3", "c4", "d5", "e2", "f1"}
# v2 (owner, 18 Dec 2026): the piano is only in a few moments, not under the whole video
MUSIC_CUES = [("open", "o1", "o6"), (2020, "c1", "c3"), (2022, "d6b", "d7"), (2024, "f4c", "f6"),
              (2025, "g3", "g6"), (2026, "h1", "h7"), ("end", "h9", None)]   # heard through the door / at the door
VOICEMAIL = {"e6"}


def load(path):
    x, sr = sf.read(path, always_2d=True)
    x = x.mean(axis=1)
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g)
    # trim silence at both ends (keep a short tail)
    a = np.abs(x)
    thr = max(1e-4, a.max() * 0.02)
    idx = np.where(a > thr)[0]
    if len(idx):
        s0 = max(0, idx[0] - int(0.03 * SR))
        s1 = min(len(x), idx[-1] + int(0.12 * SR))
        x = x[s0:s1]
    # equal loudness for every line (RMS of the voiced part, about -20 dBFS)
    v = x[np.abs(x) > thr]
    rms = np.sqrt(np.mean(v ** 2)) if len(v) else 1e-3
    x = x * (0.1 / max(rms, 1e-4))
    fade = int(0.01 * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x


def band(x, lo, hi):
    sos = butter(4, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x)


def find(dirpath, bid):
    for ext in (".wav", ".flac"):
        p = os.path.join(dirpath, bid + ext)
        if os.path.exists(p):
            return p
    return None


# ------------------------------------------------------------------ sound effects
def whoosh(dur=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    lo = lowpass(noise, 900)
    hi = highpass(lowpass(noise, 5000), 1500)
    k = t / dur
    env = np.sin(np.pi * k) ** 2
    x = (lo * (1 - k) + hi * k) * env
    return x / np.abs(x).max() * 0.22


def ping():
    t = np.arange(int(0.6 * SR)) / SR
    x = (np.sin(2 * np.pi * 1318 * t) + 0.6 * np.sin(2 * np.pi * 1975 * t)) * np.exp(-t * 9)
    x[int(0.09 * SR):] += 0.7 * np.sin(2 * np.pi * 1975 * t[: len(t) - int(0.09 * SR)]) * np.exp(-t[: len(t) - int(0.09 * SR)] * 10)
    return x * 0.06


def knock(n=3):
    out = np.zeros(int(1.2 * SR))
    t = np.arange(int(0.16 * SR)) / SR
    k = (np.sin(2 * np.pi * 110 * t) + 0.5 * lowpass(rng.normal(0, 1, len(t)), 600)) * np.exp(-t * 38)
    for i in range(n):
        s = int(i * 0.28 * SR)
        out[s:s + len(k)] += k * 0.5
    return out


def door_close():
    t = np.arange(int(0.7 * SR)) / SR
    thud = (np.sin(2 * np.pi * 70 * t) + 0.6 * lowpass(rng.normal(0, 1, len(t)), 400)) * np.exp(-t * 12)
    click = highpass(rng.normal(0, 1, len(t)), 2000) * np.exp(-t * 120) * 0.3
    return (thud * 0.45 + click)


def buzz(dur=1.6):
    t = np.arange(int(dur * SR)) / SR
    on = ((t % 0.5) < 0.32).astype(float)
    x = np.sign(np.sin(2 * np.pi * 165 * t)) * on
    return lowpass(x, 900) * 0.05


def rain_bed(dur):
    n = int(dur * SR)
    x = highpass(lowpass(rng.normal(0, 1, n), 7000), 900)
    drops = np.zeros(n)
    for s in rng.integers(0, n - 2000, int(dur * 14)):
        tt = np.arange(800) / SR
        drops[s:s + 800] += np.sin(2 * np.pi * rng.uniform(2500, 4500) * tt) * np.exp(-tt * 300) * rng.uniform(0.2, 1)
    return x * 0.012 + drops * 0.01


def tick_clock(dur):
    n = int(dur * SR)
    out = np.zeros(n)
    t = np.arange(int(0.03 * SR)) / SR
    tk = highpass(rng.normal(0, 1, len(t)), 2500) * np.exp(-t * 200) * 0.03
    for s in range(0, n - len(tk), SR):
        out[s:s + len(tk)] += tk
    return out


# ------------------------------------------------------------------ the piano
CH = {
    "Am": [45, 57, 60, 64], "F": [41, 57, 60, 65], "C": [48, 55, 60, 64], "G": [43, 55, 59, 62],
    "Dm": [38, 57, 62, 65], "E": [40, 56, 59, 64], "Bb": [46, 58, 62, 65], "Gm": [43, 58, 62, 67],
    "A": [45, 57, 61, 64], "Em": [40, 55, 59, 64], "Fmaj7": [41, 57, 60, 64],
}
# (progression, density 0..1, bpm, gain, high melody notes or None)
YEAR_MUSIC = {
    "open": (["Am", "F"], 0.25, 56, 0.8, None),
    2019: (["Am", "F", "C", "G"], 0.55, 60, 1.0, [76, 74, 72, 71]),
    2020: (["C", "G", "Am", "F"], 0.75, 64, 1.0, [76, 79, 77, 76]),
    2021: (["F", "C", "G", "Am"], 0.8, 66, 1.0, [77, 79, 79, 76]),
    2022: (["Am", "F", "Dm", "E"], 0.6, 60, 0.95, [72, 72, 74, 71]),
    2023: (["Dm", "Bb", "Gm", "A"], 0.45, 56, 0.9, [74, 70, 70, 69]),
    2024: (["Am", "E", "Am", "E"], 0.3, 52, 0.85, None),
    2025: (["Am", "Dm", "Am", "E"], 0.15, 48, 0.8, None),
    2026: (["C", "F", "Am", "G"], 0.5, 56, 0.9, [72, 72, 69, 71]),
    "end": (["F", "C", "G", "Am"], 0.45, 56, 0.85, None),
}


def piano_section(dur, key, seed):
    prog, dens, bpm, gain, mel = YEAR_MUSIC[key]
    r = np.random.default_rng(seed)
    beat = 60 / bpm
    bar = 4 * beat
    n = int((dur + 4) * SR)
    out = np.zeros(n)

    def put(m, t0, vel, ln=3.6):
        s = int(t0 * SR)
        x = piano_note(m, ln, vel)
        e = min(n, s + len(x))
        if s < n:
            out[s:e] += x[: e - s]

    nb = int(np.ceil(dur / bar))
    for b in range(nb):
        c = CH[prog[b % len(prog)]]
        t0 = b * bar
        put(c[0], t0, 0.5, 4.5)
        put(c[0] + 12, t0 + 0.02, 0.18, 4.0)
        for k, tone in enumerate(c[1:]):
            if r.random() < dens or k == 0:
                put(tone, t0 + (k + 1) * beat * (0.92 if dens < 0.4 else 1.0), 0.22 + 0.08 * r.random())
        if mel and r.random() < dens:
            put(mel[b % len(mel)], t0 + 2 * beat + 0.03, 0.2, 3.0)
    out = room(out, 2.4, 0.38, seed)
    return out[: int(dur * SR)] * gain


# ------------------------------------------------------------------ build
def main():
    vo_dir, cast_dir, out_wav = sys.argv[1], sys.argv[2], sys.argv[3]
    beats = json.load(open(os.path.join(HERE, "ep012_beats.json")))
    year = 2026
    seq = []
    t = 1.6
    prev_kind = None
    for b in beats:
        k = b["kind"]
        if k == "year":
            year = int(b["id"][1:])
        if k == "year":
            t += PRE_YEAR
        elif prev_kind and ((prev_kind == "vo") != (k == "vo")):
            t += GAP_SWITCH - GAP_CAST
        clip = None
        if k in ("vo", "cast"):
            p = find(vo_dir if k == "vo" else cast_dir, b["id"])
            if p is None:
                raise SystemExit("missing voice " + b["id"])
            clip = load(p)
            ctl = b.get("ctl") or {}
            if b["id"] in DOOR_IDS:
                clip = lowpass(clip, 1700) * 1.15
            elif ctl.get("room.clean", 0) <= -3 or b["id"] in VOICEMAIL:
                clip = band(clip, 320, 3400) * 1.25
            dur = len(clip) / SR
        elif k == "card" and b["id"] == "h12":
            dur = 20.0
        elif k == "year":
            dur = 1.8
        elif k == "silent":
            dur = float(b.get("dur", 2.0)) + 1.0     # room to breathe: the silence is the story here
        else:
            dur = float(b.get("dur", 2.0))
        lead = 0.35 if b["id"] in ("o1",) or b["id"] in PING_IDS else 0.0
        seq.append(dict(b, year=year if b["id"][0] != "o" else 2026, start=t, vstart=t + lead,
                        vend=t + lead + dur if clip is not None else None, clip=clip, dur=dur + lead))
        t += dur + lead
        t += {"vo": GAP_VO, "cast": GAP_CAST}.get(k, 0.25 if k == "silent" else 0.15)
        prev_kind = k
    total = t + 0.2
    n = int((total + 1) * SR)
    voice = np.zeros(n)
    sfx = np.zeros(n)
    music = np.zeros(n)

    def put(buf, x, t0, g=1.0):
        s = int(t0 * SR)
        if s < 0:
            x, s = x[-s:], 0
        e = min(len(buf), s + len(x))
        if e > s:
            buf[s:e] += x[: e - s] * g

    for i, b in enumerate(seq):
        b["end"] = seq[i + 1]["start"] if i + 1 < len(seq) else total
        if b["clip"] is not None:
            put(voice, b["clip"], b["vstart"])
        bid = b["id"]
        if b["kind"] == "year":
            put(sfx, whoosh(1.0), b["start"] - 0.35)
        if bid in ("o1", "h1"):
            put(sfx, knock(3), b["start"] - 0.95)
        if bid in PING_IDS:
            put(sfx, ping(), b["start"])
        if bid in ("g2", "g4"):
            put(sfx, ping(), b["start"] + 0.05)
        if bid == "b6c":
            put(sfx, ping(), b["start"] + 1.6)
        if bid == "c2":
            put(sfx, buzz(1.6), b["start"] + 0.4)
        if bid == "e5":
            put(sfx, door_close(), b["start"] + 1.6)
        if bid == "h5":
            put(sfx, door_close() * 0.25, b["start"] + 0.8)

    # rain only where it is on screen (g3 rain on the window, g5 phone in the rain), with fades
    r0 = next(b["start"] for b in seq if b["id"] == "g3")
    r1 = next(b["start"] for b in seq if b["id"] == "g5b")
    rb = rain_bed(r1 - r0)
    f = int(0.8 * SR)
    rb[:f] *= np.linspace(0, 1, f)
    rb[-f:] *= np.linspace(1, 0, f)
    put(sfx, rb, r0)

    # music: only the cues in MUSIC_CUES
    st = {b["id"]: b["start"] for b in seq}
    for j, (key, b0, b1) in enumerate(MUSIC_CUES):
        s0 = st[b0] - 0.3
        s1 = st[b1] if b1 else total
        x = piano_section(s1 - s0 + 1.5, key, 30 + j)
        fi, fo = int(1.5 * SR), int(2.5 * SR)
        x[:fi] *= np.linspace(0, 1, fi)
        x[-fo:] *= np.linspace(1, 0, fo)
        if key == "end":
            tail = int(5 * SR)
            x[-tail:] *= np.linspace(1, 0, tail) ** 2
        put(music, x, s0)
    # ducking: the piano steps back under every voice
    env = np.abs(voice)
    win = int(0.25 * SR)
    env = np.convolve(env, np.ones(win) / win, mode="same")
    talking = np.clip(env / 0.02, 0, 1)
    sm = int(0.35 * SR)
    talking = np.convolve(talking, np.ones(sm) / sm, mode="same")
    gain = 10 ** ((-24 - 9 * talking) / 20) / 10 ** (-24 / 20) * 0.22
    music *= gain
    mix = voice + sfx + music
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(out_wav, mix[: int(total * SR)], SR, subtype="PCM_24")

    tl = {"total": round(total, 3), "beats": []}
    for b in seq:
        tl["beats"].append({k: (round(v, 3) if isinstance(v, float) else v) for k, v in b.items()
                            if k not in ("clip", "seed", "ctl")})
        tl["beats"][-1]["phone"] = bool((b.get("ctl") or {}).get("room.clean", 0) <= -3 and b["id"] not in DOOR_IDS)
    with open(os.path.join(ROOT, "graphics", "motion", "ep012_full.timeline.json"), "w") as f:
        json.dump(tl, f, indent=1)
    print("total %.1f s (%d:%04.1f)" % (total, total // 60, total % 60))


if __name__ == "__main__":
    main()
