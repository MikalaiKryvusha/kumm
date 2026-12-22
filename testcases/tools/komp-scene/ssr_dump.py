"""Ask the diagnostic build of KrinikOblivionSSRFix for one frame and describe it.

Usage from KUMM: python -B -X utf8 testcases/tools/komp-scene/ssr_dump.py <pid> <new label path without extension> [depth|trace|both]
depth: scene depth, marked depth, marked stencil and the depth given to the water ray.
trace: hit distance and radiance written by the water trace, available with and without marked models.
"""
import ctypes
import os
import struct
import subprocess as sp
import sys
import time
from pathlib import Path

import numpy as np

PLUGINS = Path('D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Binaries/Win64/OBSE/Plugins')
MARKER = 243


def ask(name, source, target):
    if target.exists():
        raise ValueError(f'{target} exists')
    source.unlink(missing_ok=True)
    kernel = ctypes.windll.kernel32
    kernel.OpenEventW.restype = ctypes.c_void_p
    event = kernel.OpenEventW(2, False, name)
    if not event:
        raise RuntimeError(f'{name} is missing. Is the diagnostic build loaded and has it seen water?')
    kernel.SetEvent(ctypes.c_void_p(event))
    kernel.CloseHandle(ctypes.c_void_p(event))
    size = -1
    for _ in range(80):
        time.sleep(.1)
        if source.exists():
            now = source.stat().st_size
            if now and now == size:
                os.replace(source, target)
                return target
            size = now
    raise RuntimeError('no answer. A depth request needs a marked model on screen')


def picture(values, path):
    raw = np.clip(values * 255, 0, 255).astype(np.uint8)
    h, w = raw.shape
    sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{w}x{h}', '-i', '-', '-vf', 'scale=1280:-1',
            '-c:v', 'libwebp', '-quality', '90', str(path)], input=raw.tobytes(), check=True)


def depth(path):
    blob = path.read_bytes()
    w, h = struct.unpack_from('<2I', blob)
    a = np.frombuffer(blob, '<f4', offset=8).reshape(h, w, 4)
    scene, marked, stencil, out = (a[..., i] for i in range(4))
    ours = stencil == MARKER
    removed = scene != out
    values, counts = np.unique(stencil, return_counts=True)
    print(f'{w}x{h} stencil values', dict(zip(values.astype(int).tolist(), counts.tolist())))
    print('marked pixels', int(ours.sum()), 'removed', int(removed.sum()), 'marked but kept', int((ours & ~removed).sum()))
    if ours.any():
        ratio = marked[ours] / np.maximum(scene[ours], 1e-9)
        print('marked depth / scene depth percentiles 0 1 50 99 100', np.percentile(ratio, [0, 1, 50, 99, 100]).round(5).tolist())
        print('marked depth range', float(marked[ours].min()), float(marked[ours].max()), 'scene there', float(scene[ours].min()), float(scene[ours].max()))
    picture(np.sqrt(np.clip(out * 8, 0, 1)), path.with_suffix('.after.webp'))
    picture(np.sqrt(np.clip(scene * 8, 0, 1)), path.with_suffix('.before.webp'))


def small_float(bits, mantissa):
    exponent = bits >> mantissa
    fraction = (bits & ((1 << mantissa) - 1)) / (1 << mantissa)
    return np.where(exponent == 0, fraction * 2.0 ** -14, (1 + fraction) * 2.0 ** (exponent.astype(np.float32) - 15))


def trace(path):
    blob = path.read_bytes()
    at = 0
    for name in ('hit', 'radiance'):
        w, h, pitch, kind = struct.unpack_from('<4I', blob, at)
        at += 16
        raw = np.frombuffer(blob, np.uint8, pitch * h, at).reshape(h, pitch)
        at += pitch * h
        print(name, f'{w}x{h} format {kind}')
        if kind == 42:                      # R32_UINT. The low 15 bits hold a half float distance, the next bit a hit
            v = raw[:, :w * 4].copy().view('<u4')
            flags, n = np.unique(v >> 15, return_counts=True)
            print('  upper bits', dict(zip(flags.tolist()[:12], n.tolist()[:12])))
            picture(((v >> 15) & 1).astype(np.float32), path.with_suffix('.hit.webp'))
        elif kind == 26:                    # R11G11B10_FLOAT
            v = raw[:, :w * 4].copy().view('<u4')
            red = small_float(v & 0x7ff, 6)
            print('  radiance above zero', int((red > 0).sum()), 'median', float(np.median(red[red > 0])) if (red > 0).any() else 0)
            picture(np.sqrt(np.clip(red / max(float(np.percentile(red, 99)), 1e-6), 0, 1)), path.with_suffix('.radiance.webp'))
        elif kind == 10:                    # R16G16B16A16_FLOAT
            red = raw[:, :w * 8].copy().view('<f2').reshape(h, w, 4)[..., 0].astype(np.float32)
            print('  radiance above zero', int((red > 0).sum()))
            picture(np.sqrt(np.clip(red / max(float(np.percentile(red, 99)), 1e-6), 0, 1)), path.with_suffix('.radiance.webp'))


if __name__ == '__main__':
    pid, label = int(sys.argv[1]), Path(sys.argv[2])
    what = sys.argv[3] if len(sys.argv) > 3 else 'both'
    label.parent.mkdir(parents=True, exist_ok=True)
    if what in ('depth', 'both'):
        depth(ask(f'Local\\KrinikOblivionSSRFix.{pid}', PLUGINS / 'KrinikOblivionSSRFix.bin', label.with_suffix('.depth')))
    if what in ('trace', 'both'):
        trace(ask(f'Local\\KrinikOblivionSSRFix.trace.{pid}', PLUGINS / 'KrinikOblivionSSRFix.trace.bin', label.with_suffix('.trace')))
