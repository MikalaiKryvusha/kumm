"""Textures of one frame from the diagnostic build of KrinikOblivionSSRFix.

Usage from KUMM:
  python -B -X utf8 testcases/tools/komp-scene/ssr_dump.py take <pid> <new file.bin>
  python -B -X utf8 testcases/tools/komp-scene/ssr_dump.py show <file.bin> <folder for pictures>
  python -B -X utf8 testcases/tools/komp-scene/ssr_dump.py judge <file.bin> <file of the same view without the models> <folder>
take asks the running game, show describes the images, judge compares the hidden world with the real one.
Other tools import load(), which returns the images as numpy arrays.
"""
import ctypes
import os
import subprocess as sp
import sys
import time
from pathlib import Path

import numpy as np

PLUGINS = Path('D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OBSE/Plugins')


def take(pid, target):
    source = PLUGINS / 'KrinikOblivionSSRFix.frame.bin'
    if target.exists():
        raise ValueError(f'{target} exists')
    source.unlink(missing_ok=True)
    kernel = ctypes.windll.kernel32
    kernel.OpenEventW.restype = ctypes.c_void_p
    event = kernel.OpenEventW(2, False, f'Local\\KrinikOblivionSSRFix.frame.{pid}')
    if not event:
        raise RuntimeError('the diagnostic build is not loaded in this process')
    kernel.SetEvent(ctypes.c_void_p(event))
    kernel.CloseHandle(ctypes.c_void_p(event))
    size = -1
    for _ in range(100):
        time.sleep(.1)
        if source.exists():
            now = source.stat().st_size
            if now and now == size:
                target.parent.mkdir(parents=True, exist_ok=True)
                os.replace(source, target)
                return target
            size = now
    raise RuntimeError('no answer. The frame order may be unknown, see the log of the plugin')


def srgb(x):
    return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)


def decode(raw, form, name=""):
    if form in (39, 40, 41):                                    # one float
        return raw.view('<f4')[..., 0]
    if form in (9, 10):
        return raw.view('<f2').astype('f4')
    if form == 11:
        return raw.view('<u2').astype('f4') / 65535
    if form in (23, 24):
        v = raw.view('<u4')[..., 0]
        return np.stack([(v >> s & 1023) / 1023 for s in (0, 10, 20)] + [(v >> 30) / 3], -1).astype('f4')
    v = raw.astype('f4') / 255
    if form in (87, 88, 90, 91):
        v = v[..., [2, 1, 0, 3]]
    # The surface color of the game is a typeless texture that is read as sRGB.
    if form in (29, 91) or name == "color3" and form in (27, 90):
        v[..., :3] = srgb(v[..., :3])
    return v


def load(path):
    blob = Path(path).read_bytes()
    end = blob.index(b'\n\n') + 2
    images, at = {}, end
    for line in blob[:end].decode().split('\n'):
        if not line:
            continue
        name, w, h, pitch, form, size = line.split()
        w, h, pitch, form, size = int(w), int(h), int(pitch), int(form), int(size)
        texel = 8 if form in (9, 10, 11) else 4
        rows = np.frombuffer(blob, np.uint8, pitch * (h - 1) + w * texel, at)
        rows = np.lib.stride_tricks.as_strided(rows, (h, w, texel), (pitch, texel, 1)).copy()
        images[name] = decode(rows, form, name)
        at += size
    return images


def tone(x, exposure):
    x = np.maximum(x[..., :3] * exposure, 0)
    return (x / (1 + x)) ** (1 / 2.2)


def picture(values, path, width=1920):
    raw = np.clip(np.nan_to_num(values) * 255, 0, 255).astype(np.uint8)
    if raw.ndim == 2:
        raw = np.repeat(raw[..., None], 3, -1)
    h, w = raw.shape[:2]
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-i', '-', '-vf', f'scale={width}:-1',
            '-c:v', 'libwebp', '-quality', '92', str(path)], input=raw.tobytes(), check=True)


def exposure(color):
    return .5 / max(float(np.median(color[..., 1])), 1e-6)


def show(path, folder):
    d = load(path)
    for name, a in d.items():
        flat = a.reshape(-1, a.shape[-1]) if a.ndim == 3 else a.reshape(-1, 1)
        print(f'{name:14}', a.shape, 'min', np.round(flat.min(0), 4), 'mean', np.round(flat.mean(0, dtype='f8'), 4), 'max', np.round(flat.max(0), 4))
    folder = Path(folder)
    k = exposure(d['finished'])
    picture(tone(d['finished'], k), folder / 'finished.webp')
    if 'world' not in d:
        return
    covered = d['world'] < 1
    print('covered pixels', int(covered.sum()), f'{covered.mean():.1%}', 'of them sky', int((d['world'] == 0).sum()))
    print('depth: models nearer than the hidden world everywhere', bool((d['depth'][covered] > d['world'][covered]).all()))
    outline = covered[..., None]
    if 'previous' in d:
        picture(tone(d['previous'], k), folder / 'previous.webp')
        same = (d['previous'][~covered] == d['finished'][~covered]).all()
        print('visible pixels of the picture for the trace are untouched', bool(same))
    picture(np.where(outline, d['hidden3'][..., :3], d['color3'][..., :3]) ** (1 / 2.2), folder / 'material.webp')
    picture(np.where(outline, d['hidden1'][..., :3], d['color1'][..., :3]), folder / 'normal.webp')
    z = np.where(covered, d['world'], d['depth'])
    picture(np.clip((np.log2(np.maximum(z, 2.0 ** -16)) + 16) / 14, 0, 1), folder / 'depth.webp')


def judge(path, truth, folder):
    d, t = load(path), load(truth)
    covered = d['world'] < 1
    k = exposure(t['finished'])
    a, b = tone(d['previous'], k), tone(t['finished'], k)
    near = np.abs(np.log2(np.maximum(d['world'], 1e-6)) - np.log2(np.maximum(t['depth'], 1e-6))) < .02
    good = covered & near
    print(f'covered {int(covered.sum())}, same depth as the real world {near[covered].mean():.1%}')
    print('material, mean error in codes', np.round(np.abs(d['hidden3'][good][:, :3] ** (1 / 2.2) - t['color3'][good][:, :3] ** (1 / 2.2)).mean(0) * 255, 2))
    off = np.abs(a - b).mean(-1) * 255
    rest = ~covered
    print(f'finished color, mean error in codes: hidden {off[covered].mean():.2f}, hidden with the same depth {off[good].mean():.2f}, visible pixels between the two frames {off[rest].mean():.2f}')
    model = tone(d['finished'], k)
    print(f'for comparison, the color of the models in the same place {(np.abs(model - b).mean(-1) * 255)[covered].mean():.2f}')
    folder = Path(folder)
    picture(a, folder / 'judge_ours.webp')
    picture(b, folder / 'judge_real.webp')
    picture(np.where(covered, off / 64, 0), folder / 'judge_error.webp')


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'take':
        print(take(int(sys.argv[2]), Path(sys.argv[3])))
    elif what == 'show':
        show(sys.argv[2], sys.argv[3])
    elif what == 'judge':
        judge(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit(__doc__)
