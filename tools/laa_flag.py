# laa_flag.py — set or clear the Large Address Aware flag of a 32-bit PE and recompute its checksum (what "4GB Patch" does).
# A 32-bit exe with the flag gets 4 GB of address space on 64-bit Windows instead of 2 GB; the flag counts only on the exe that starts the process.
# Why: Vivisector and Far Cry 3 crashed at the 2 GB ceiling at 4K (EXP-0622; the ceiling read by tools/minidump_triage.py).
#
#   python -I tools/laa_flag.py show  <exe> [<exe> ...]   flag, checksum valid or not, signature present or not
#   python -I tools/laa_flag.py set   <exe> [<exe> ...]   back up the exe first
#   python -I tools/laa_flag.py clear <exe> [<exe> ...]   gives back the original bytes when the stored checksum was valid before `set`
#
# Writing the flag breaks an embedded Authenticode signature (the tool says so); Windows still runs such an exe, an anti-tamper check may not.
# [TESTED: 2026-12-05 · SysWOW64 notepad.exe copy: computed checksum = stored; set → clear byte-identical; a mistyped mode, a non-PE file, a
#  missing path refused; applied to VIVISECTOR.EXE and farcry3_d3d11.exe / farcry3.exe · testcases/reports/2026-12-05_vivisector-fc3-crashes.md]
# Trigger: run by hand; one read and at most one atomic write per file.
import array
import os
import struct
import sys

IMAGE_FILE_LARGE_ADDRESS_AWARE = 0x0020
IMAGE_FILE_DLL = 0x2000
MACHINE_I386 = 0x14C
PE32_MAGIC = 0x10B
CHECKSUM_IN_OPTIONAL = 64          # CheckSum offset inside the optional header
SECURITY_DIR_IN_OPTIONAL = 96 + 4 * 8  # data directory 4 (certificate table) of a PE32 optional header
MIN_OPTIONAL_SIZE = SECURITY_DIR_IN_OPTIONAL + 8
MODES = ('show', 'set', 'clear')


def pe_checksum(data, checksum_off):
    """The PE checksum (imagehlp CheckSumMappedFile): 16-bit ones'-complement sum of the file with the CheckSum field zeroed, plus the length."""
    buf = bytearray(data)
    buf[checksum_off:checksum_off + 4] = b'\0\0\0\0'
    if len(buf) % 2:
        buf.append(0)
    words = array.array('H')
    words.frombytes(bytes(buf))
    if sys.byteorder != 'little':
        words.byteswap()
    total = sum(words)
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (total + len(data)) & 0xFFFFFFFF


def parse(data):
    """Offsets of the fields we touch, or a reason why the file is not a 32-bit x86 PE we may edit."""
    if len(data) < 0x40 or data[:2] != b'MZ':
        return None, 'not an MZ executable'
    pe = struct.unpack_from('<I', data, 0x3C)[0]
    if pe + 24 > len(data) or data[pe:pe + 4] != b'PE\0\0':
        return None, 'no PE header'
    machine, _, _, _, _, opt_size, chars = struct.unpack_from('<HHIIIHH', data, pe + 4)
    if machine != MACHINE_I386:
        return None, 'not a 32-bit x86 image (machine %#x)' % machine
    opt = pe + 24
    if opt_size < MIN_OPTIONAL_SIZE or opt + opt_size > len(data):
        return None, 'optional header too small (%d bytes)' % opt_size
    if struct.unpack_from('<H', data, opt)[0] != PE32_MAGIC:
        return None, 'not a PE32 optional header'
    return {
        'chars_off': pe + 22,
        'chars': chars,
        'sum_off': opt + CHECKSUM_IN_OPTIONAL,
        'signed': struct.unpack_from('<I', data, opt + SECURITY_DIR_IN_OPTIONAL + 4)[0] > 0,
    }, None


def handle(mode, path):
    try:
        data = open(path, 'rb').read()
    except OSError as e:
        print('%s: cannot read (%s)' % (path, e))
        return False
    info, why = parse(data)
    if not info:
        print('%s: refused, %s' % (path, why))
        return False
    chars, sum_off = info['chars'], info['sum_off']
    stored = struct.unpack_from('<I', data, sum_off)[0]
    computed = pe_checksum(data, sum_off)
    sum_state = 'none' if stored == 0 else ('valid' if stored == computed else 'INVALID (stored %#x, computed %#x)' % (stored, computed))
    has_laa = bool(chars & IMAGE_FILE_LARGE_ADDRESS_AWARE)
    if mode == 'show':
        print('%s: LAA=%s checksum=%s signed=%s%s' % (path, has_laa, sum_state, info['signed'],
                                                      ' (a DLL: the flag has no effect)' if chars & IMAGE_FILE_DLL else ''))
        return True
    new = chars | IMAGE_FILE_LARGE_ADDRESS_AWARE if mode == 'set' else chars & ~IMAGE_FILE_LARGE_ADDRESS_AWARE
    if new == chars:
        print('%s: already %s' % (path, 'set' if mode == 'set' else 'clear'))
        return True
    if chars & IMAGE_FILE_DLL:
        print('%s: warning, a DLL — the flag counts only on the exe that starts the process' % path)
    if stored and stored != computed:
        print('%s: warning, the stored checksum was already invalid; `clear` will not give back the original bytes' % path)
    out = bytearray(data)
    struct.pack_into('<H', out, info['chars_off'], new)
    if stored:
        struct.pack_into('<I', out, sum_off, pe_checksum(bytes(out), sum_off))
    tmp = path + '.laa_tmp'
    try:
        with open(tmp, 'wb') as f:
            f.write(out)
        os.replace(tmp, path)
    except OSError as e:
        # A running game holds its exe open: no stray temp file is left in the game folder, the batch goes on.
        if os.path.exists(tmp):
            os.remove(tmp)
        print('%s: not written (%s) — is the program running?' % (path, e))
        return False
    print('%s: LAA %s, characteristics %#06x -> %#06x, checksum %#x -> %#x%s' % (
        path, mode, chars, new, stored, struct.unpack_from('<I', out, sum_off)[0],
        '; the embedded signature no longer matches' if info['signed'] else ''))
    return True


def main(argv):
    if len(argv) < 2 or argv[0] not in MODES:
        print('usage: laa_flag.py show|set|clear <exe> [<exe> ...]')
        return 2
    ok = [handle(argv[0], p) for p in argv[1:]]
    return 0 if all(ok) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
