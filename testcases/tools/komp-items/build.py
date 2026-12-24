"""Build the probe KompItems and check its places on a private copy of the game file, without the game. Plan 184, step 2.

Usage: python -X utf8 build.py <game exe> <output folder>
Writes KompItems.dll. The check loads a second build with a test entry: connected on the known file, refused with one altered
byte at each of its places, and then not a byte of the copy has changed.
"""
import ctypes as ct
from pathlib import Path
import subprocess
import sys

import pefile

HERE = Path(__file__).resolve().parent
PLACES = (0x657928e, 0x6589cf9, 0x6627092, 0x662d719, 0x67dda01, 0x6616af5)


def compile_(out, name, option=''):
    where = 'C:/Program Files (x86)/Microsoft Visual Studio/Installer/vswhere.exe'
    vs = subprocess.check_output([where, '-latest', '-products', '*', '-requires', 'Microsoft.VisualStudio.Component.VC.Tools.x86.x64',
                                  '-property', 'installationPath'], text=True).strip()
    batch = out / f'{name}.cmd'
    batch.write_text(f'@call "{Path(vs) / "VC/Auxiliary/Build/vcvars64.bat"}" >nul || exit /b 1\n'
                     f'cl /nologo /std:c++20 /utf-8 /EHsc /O2 /MT /LD /W4 /WX {option} /Fo{name}.obj /Fe:{name}.dll '
                     f'"{HERE / "probe.cpp"}" /link /Brepro\n', 'ascii')
    subprocess.run(['cmd.exe', '/d', '/c', str(batch)], cwd=out, check=True)
    for ending in ('.cmd', '.obj', '.lib', '.exp'):
        (out / (name + ending)).unlink(missing_ok=True)
    return out / f'{name}.dll'


def main():
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    dll, fixture = compile_(out, 'KompItems'), compile_(out, 'fixture', '/DKOMP_FIXTURE')
    pe = pefile.PE(sys.argv[1], fast_load=True)
    size = pe.OPTIONAL_HEADER.SizeOfImage
    k = ct.WinDLL('kernel32')
    k.VirtualAlloc.restype, k.VirtualAlloc.argtypes = ct.c_void_p, [ct.c_void_p, ct.c_size_t, ct.c_uint, ct.c_uint]
    image = k.VirtualAlloc(None, size, 0x3000, 0x40)
    pages = {p & ~0xfff: pe.get_data(p & ~0xfff, 0x2000) for p in PLACES}

    def fresh():
        for page, data in pages.items():
            ct.memmove(image + page, data, len(data))

    def seen():
        return [ct.string_at(image + page, len(data)) for page, data in pages.items()]

    test = ct.CDLL(str(fixture)).testInstall
    test.argtypes, test.restype = [ct.c_void_p, ct.c_size_t], ct.c_uint
    for place in PLACES:
        fresh()
        ct.memmove(image + place, b'\x90', 1)
        before = seen()
        assert test(image, size) == place and seen() == before, hex(place)
    fresh()
    before = seen()
    assert test(image, size) == 0
    changed = sum(a != b for x, y in zip(before, seen()) for a, b in zip(x, y))
    assert 0 < changed <= 4 * len(PLACES) * 2, changed
    print(f'{dll.name} {dll.stat().st_size} bytes, connected, {len(PLACES)} altered files refused without a change')


main()
