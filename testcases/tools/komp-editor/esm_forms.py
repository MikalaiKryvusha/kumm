"""EditorID → FormID lookup in the game's Oblivion.esm, for remote console commands that take a FormID (`player.addspell`,
`player.placeatme`; run 51: the TES console here ignores EditorIDs). Usage: esm_forms.py <RECORD TYPE> <regex on EditorID>
e.g. esm_forms.py CREA "^Rat"  ·  esm_forms.py SPEL "^StandardFireDamage". Read-only. [NOT-TESTED]
TES4 layout: a record header is 20 bytes (type, data size, flags, FormID, version), a group header 20 bytes (GRUP, size with header,
label, type, stamp); subrecords are type + 2-byte size; record flag 0x40000 = zlib data with a 4-byte decompressed size first.
"""
import re
import struct
import sys
import zlib
from pathlib import Path

ESM = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data/Oblivion.esm")
COMPRESSED = 0x40000


def forms(record_type):
    """{EditorID: FormID} of every record of the type."""
    data, want, out = ESM.read_bytes(), record_type.encode("ascii"), {}

    def walk(pos, end):
        while pos < end:
            typ = data[pos:pos + 4]
            size = struct.unpack_from("<I", data, pos + 4)[0]
            if typ == b"GRUP":
                walk(pos + 20, pos + size)
                pos += size
                continue
            flags, form = struct.unpack_from("<II", data, pos + 8)
            if typ == want:
                body = data[pos + 20:pos + 20 + size]
                if flags & COMPRESSED:
                    body = zlib.decompress(body[4:])
                if body[:4] == b"EDID":
                    n = struct.unpack_from("<H", body, 4)[0]
                    out[body[6:6 + n].split(bytes(1))[0].decode("latin-1")] = form
            pos += 20 + size

    walk(0, len(data))
    return out


if __name__ == "__main__":
    pattern = re.compile(sys.argv[2])
    for editor_id, form in sorted(forms(sys.argv[1]).items()):
        if pattern.search(editor_id):
            print(f"{form:08X} {editor_id}")
