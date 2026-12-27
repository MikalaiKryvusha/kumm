"""The bars of the title theme and of the orchestral take, into bars.json. Two beats make a bar, a beat is a dotted quarter.

  beats.py          finds the beats of the theme by dynamic programming (Ellis 2007), aligns the take with the theme by its harmony (DTW over chroma), writes bars.json
The check at the end are the eight cuts of film 3: each stood on the same phrase in both recordings, plan 94.
[TESTED: 27 December 2026 · the eight phrases at most 0.16 s off, the strike of the orchestra at 42.620 s, 42.625 in film 3 · needs no game]
"""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

THEME = "D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Music/Special/tes4title.mp3"
TAKE = "F:/ai_sandbox/KUMM_TEMP/film3/films/third/YouTube-Orchestra/Krinik_Oblivion_040_Orchestra_4K_RU.mp4"
OUT = Path(__file__).with_name("bars.json")
RATE, HOP, SIZE = 22050, 256, 4096
BEAT, BARS = 60 / 57, 33
PAIRS = [(157 / 24, 6.16), (310 / 24, 11.72), (408 / 24, 15.20), (504 / 24, 18.84), (624 / 24, 23.36), (1023 / 24, 38.24), (1225 / 24, 46.00), (1426 / 24, 53.64)]


def sound(name):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", name, "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def spectrum(wave):
    wave = np.pad(wave, SIZE // 2)
    rows = np.lib.stride_tricks.sliding_window_view(wave, SIZE)[::HOP]
    return np.abs(np.fft.rfft(rows * np.hanning(SIZE).astype(np.float32), axis=1)).astype(np.float32)


def onsets(power):
    """How much louder each band gets from one frame to the next, against its neighbourhood."""
    edges = np.unique(np.geomspace(3, power.shape[1] - 1, 41).astype(int))
    bands = np.log1p(100 * np.add.reduceat(power, edges[:-1], axis=1))
    rise = np.maximum(0, np.diff(bands, axis=0, prepend=bands[:1])).sum(1)
    wide = int(1.5 * RATE / HOP)
    local = np.convolve(rise, np.ones(wide) / wide, "same")
    rise = np.maximum(0, rise - local)
    soft = np.hanning(9)
    rise = np.convolve(rise, soft / soft.sum(), "same")
    spread = np.sqrt(np.convolve(rise ** 2, np.ones(4 * wide) / (4 * wide), "same"))
    return rise / (spread + 1e-6)


def beats(rise, period, tight=300):
    """The row of beats with the best sum of onsets and an even pace."""
    step = period * RATE / HOP
    lags = np.arange(int(step * .6), int(step * 1.6))
    cost = -tight * np.log(lags / step) ** 2
    score, back = rise.copy(), np.full(len(rise), -1)
    for i in range(lags[-1], len(rise)):
        prior = score[i - lags] + cost
        best = int(prior.argmax())
        score[i], back[i] = rise[i] + prior[best], i - lags[best]
    i = len(rise) - int(step) + int(score[-int(step):].argmax())
    row = []
    while i >= 0:
        row.append(i)
        i = back[i]
    return np.array(row[::-1]) * HOP / RATE


def chroma(power, every):
    """Twelve notes, one row every `every` seconds, each of length one."""
    f = np.arange(power.shape[1]) * RATE / SIZE
    good = (f > 60) & (f < 2500)
    note = np.round(12 * np.log2(f[good] / 440)).astype(int) % 12
    table = np.zeros((good.sum(), 12), np.float32)
    table[np.arange(good.sum()), note] = 1
    rows = np.log1p(power[:, good]) @ table
    n = max(1, round(every * RATE / HOP))
    rows = rows[: len(rows) // n * n].reshape(-1, n, 12).mean(1)
    rows -= rows.mean(1, keepdims=True)
    return rows / (np.linalg.norm(rows, axis=1, keepdims=True) + 1e-6), n * HOP / RATE


def warp(a, b, step, slope=.35):
    """The way through both recordings. Free at the end, the start is common. A frame alone in one of them costs a little."""
    far = 1 - a @ b.T
    n, m = far.shape
    total = np.full((n + 1, m + 1), np.inf)
    total[0, 0] = 0
    for i in range(1, n + 1):
        low, high = max(1, int(i * .75) - 20), min(m, int(i * 1.15) + 20)
        for j in range(low, high + 1):
            total[i, j] = far[i - 1, j - 1] + min(total[i - 1, j - 1], total[i - 1, j] + slope * .2, total[i, j - 1] + slope * .2)
    i, j, way = n, int(total[n, 1:].argmin()) + 1, []
    while i > 0 and j > 0:
        way.append((i - .5, j - .5))
        i, j = min(((i - 1, j - 1), (i - 1, j), (i, j - 1)), key=lambda p: total[p])
    way = np.array(way[::-1]) * step
    return lambda t: np.interp(t, way[:, 0], way[:, 1])


theme, take = spectrum(sound(THEME)), spectrum(sound(TAKE))
strong, live = onsets(theme), onsets(take)
row = beats(strong, BEAT)
at = lambda rise, t: rise[max(0, round(t * RATE / HOP) - 4): round(t * RATE / HOP) + 5].max()  # noqa: E731
first = max((0, 1), key=lambda k: sum(at(strong, t) for t in row[k::2] if t < 70))
starts = row[first::2]
known = 1023 / 24                  # film 3 cut to Kvatch on the first beat of the orchestra
shift = int(np.abs(starts - known).argmin())
gap = np.diff(row[row < 72])
print(f"theme: beats {len(row)}, beat {np.median(gap):.3f} s, {gap.min():.3f} to {gap.max():.3f}; the strike of film 3 at {known:.3f}, nearest bar {starts[shift]:.3f}")
bars = starts[shift - 20: shift + BARS - 19] if shift >= 20 else np.concatenate([starts[0] - 2 * BEAT * np.arange(20 - shift, 0, -1), starts[: shift + BARS - 19]])
limit = 75
a, step = chroma(theme[: int(limit * RATE / HOP)], .1)
b, _ = chroma(take, .1)
to_live = warp(a, b, step)
errors = [float(to_live(x) - y) for x, y in PAIRS]
print("the eight known phrases, seconds off:", " ".join(f"{e:+.2f}" for e in errors))
played = []
for t in to_live(bars):              # the nearest strong onset within an eighth note
    i, reach = round(t * RATE / HOP), int(.17 * RATE / HOP)
    part = live[max(0, i - reach): i + reach + 1] * np.hanning(2 * reach + 3)[1:-1][: len(live[max(0, i - reach): i + reach + 1])]
    played.append(float((max(0, i - reach) + part.argmax()) * HOP / RATE) if part.size and part.max() > .3 else float(t))
print("bar  theme   live")
for n, (x, y) in enumerate(zip(bars, played), 1):
    print(f"{n:3d} {x:7.3f} {y:7.3f}")
assert len(bars) == BARS + 1 and all(1.7 < d < 2.6 for d in np.diff(bars)), np.diff(bars)
assert all(1.3 < d < 2.8 for d in np.diff(played)), np.diff(played)
if max(abs(e) for e in errors) > .5:
    sys.exit("the take is not aligned, bars.json is not written")
OUT.write_text(json.dumps({"theme": {"file": THEME, "bars": [round(float(x), 3) for x in bars]}, "live": {"file": TAKE, "bars": [round(x, 3) for x in played]}}, indent=1), "utf-8")
print("written", OUT.name)
