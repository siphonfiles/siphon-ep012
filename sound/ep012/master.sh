#!/bin/bash
# Master ep. 012: mix -> compresor -> limitator supraesantionat (4x) -> AAC stereo (-14 LUFS, TP < -1.5)
set -e
python3 sound/ep012/ep012_mix.py "$1" "$2" /tmp/ep012_mix.wav
ffmpeg -y -loglevel error -i /tmp/ep012_mix.wav -af "acompressor=threshold=-26dB:ratio=3:attack=8:release=150:knee=4:makeup=1" /tmp/ep012_comp.wav
python3 sound/ep012/limiter.py /tmp/ep012_comp.wav /tmp/ep012_lim.wav 18.3
ffmpeg -y -loglevel error -i /tmp/ep012_lim.wav -ac 2 -c:a aac -b:a 256k "${3:-ep012_audio.m4a}"
