"""How a breath ends: the light it adds to its part of the picture, frame by frame. puff_curve.py VIDEO X Y W H [OUT.webp]

The darkest course of each pixel over the whole take is the still ground, the rest above it is breath (and single snowflakes, cut by a median).
"""
import subprocess as sp
import sys

import numpy as np

video, x, y, w, h = sys.argv[1], *map(int, sys.argv[2:6])
raw = sp.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", video, "-vf", f"crop={w}:{h}:{x}:{y},scale={w//4}:{h//4}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, "u1").reshape(-1, h//4, w//4).astype("f4")
ground = np.percentile(a, 8, axis=0)
light = np.clip(a-ground, 0, None).mean((1, 2))
light = np.array([np.median(light[max(0, i-1):i+2]) for i in range(len(light))])
fall = light[:-1]-light[1:]
print("frames", len(light), "breath light: lowest", light.min().round(2), "highest", light.max().round(2))
drops = [i for i in np.argsort(-fall)[:40]]
kept = []
for i in drops:
    if all(abs(i-j) > 60 for j in kept):
        kept.append(int(i))
for i in sorted(kept[:6]):
    print(f"frame {i:4} ({i/60:5.2f} s) falls {light[i]:.2f} -> {light[i+1]:.2f} -> {light[min(i+4, len(light)-1)]:.2f}, {100*fall[i]/max(light.max(), 1e-3):.0f} % of the highest in one frame")
print("course, every 12 frames:", " ".join(f"{v:.1f}" for v in light[::12]))
