"""Cut every spoken line (Thomas + family) out of the final ep. 012 audio for an ASR check.
Usage: python3 scripts/cut_mix_lines_ep012.py <audio.m4a> <timeline.json> <out_dir>"""
import json, os, subprocess, sys
audio, tl, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
T = json.load(open(tl))
used = {}
for b in T["beats"]:
    if b["kind"] not in ("vo", "cast") or not b.get("vstart"):
        continue
    s = max(0, b["vstart"] - 0.15); d = b["vend"] - b["vstart"] + 0.3
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-t", f"{d:.3f}", "-i", audio,
                    "-ac", "1", "-ar", "16000", os.path.join(out, b["id"] + ".flac")], check=True)
    used[b["id"]] = b["text"]
print(len(used), "lines cut")
json.dump(used, open(os.path.join(out, "texts.json"), "w"), indent=1)
