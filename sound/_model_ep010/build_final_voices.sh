#!/bin/sh
# Ep. 010 "The Wrong Number" final voice set: ep010pb-p1 + p2 (91 lines) + retakes chosen after ASR on two models
# (faster-whisper medium.en and large-v3):
#   b4 <- b4_s4 (v1 added a stray "so"; s2/s3/s5 babbled after the line)
#   d6 <- d6_s5 (v1 was voiced before the LanguageTool fix "worried for" -> "worried about"; s5 keeps the "?")
#   f2 kept: large-v3 hears "an airline" right; medium.en's "and airline" is a mishearing (same on every retake)
# Usage: sh build_final_voices.sh <out_dir>   (run from the repo, needs origin/voice-tests fetched)
set -e
OUT=$1; mkdir -p "$OUT" /tmp/_vt
for d in ep010pb-p1 ep010pb-p2 ep010pb-fix1; do git archive origin/voice-tests lines/$d | tar -x -C /tmp/_vt; done
cp /tmp/_vt/lines/ep010pb-p1/*.wav /tmp/_vt/lines/ep010pb-p2/*.wav "$OUT"/
cp /tmp/_vt/lines/ep010pb-fix1/b4_s4.wav "$OUT"/b4.wav
cp /tmp/_vt/lines/ep010pb-fix1/d6_s5.wav "$OUT"/d6.wav
