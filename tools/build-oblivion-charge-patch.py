#!/usr/bin/env python3
"""Double the effective charges of the selected Oblivion weapon records."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import struct
import zlib


RECORD = struct.Struct("<4sIIII")
SUBRECORD = struct.Struct("<4sH")
GROUP = struct.Struct("<4sI4sII")
OUTPUT_NAME = "KOMP_ChargeX2.esp"
COMPRESSED = 0x40000
DELETED = 0x20
REF_TAGS = {b"ENAM", b"SCRI"}
INLINE_TAGS = {b"EDID", b"FULL", b"MODL", b"MODB", b"MODT", b"ICON", b"ANAM", b"DATA"}


@dataclass(frozen=True)
class Weapon:
    flags: int
    revision: int
    fields: tuple


def fields(data):
    position = 0
    while position < len(data):
        tag, size = SUBRECORD.unpack_from(data, position)
        position += SUBRECORD.size
        if tag == b"XXXX":
            if size != 4:
                raise ValueError("Invalid extended subrecord length")
            size, = struct.unpack_from("<I", data, position)
            position += 4
            tag, _ = SUBRECORD.unpack_from(data, position)
            position += SUBRECORD.size
        end = position + size
        if end > len(data):
            raise ValueError(f"Truncated {tag!r} subrecord")
        yield tag, bytes(data[position:end])
        position = end


def resolve(form_id, masters, owner):
    index = form_id >> 24
    # Remastered official plugins can use a local slot above their declared master count.
    master = masters[index] if index < len(masters) else owner
    return master, form_id & 0xFFFFFF


def read_weapons(path, selected=None):
    data = memoryview(path.read_bytes())
    signature, size, _, _, _ = RECORD.unpack_from(data)
    if signature != b"TES4":
        raise ValueError(f"Not an Oblivion plugin: {path.name}")
    pos = RECORD.size + size
    masters = tuple(value.rstrip(b"\0").decode("ascii").casefold()
                    for tag, value in fields(data[RECORD.size:pos]) if tag == b"MAST")
    owner = path.name.casefold()
    result = {}
    limits = [len(data)]
    while pos < len(data):
        while len(limits) > 1 and pos == limits[-1]:
            limits.pop()
        start = pos
        if start + RECORD.size > limits[-1]:
            raise ValueError(f"Truncated record header in {path.name}")
        tag, size, flags, form, revision = RECORD.unpack_from(data, pos)
        pos += RECORD.size
        if tag == b"GRUP":
            end = start + size
            if end < pos or end > limits[-1]:
                raise ValueError(f"Invalid group length in {path.name}")
            limits.append(end)
            continue
        end = pos + size
        if end > limits[-1]:
            raise ValueError(f"Truncated record in {path.name}")
        if tag == b"WEAP":
            if len(limits) == 1:
                raise ValueError(f"Weapon record outside a group in {path.name}")
            key = resolve(form, masters, owner)
            if selected is None or key in selected:
                if key in result:
                    raise ValueError(f"Repeated weapon {key} in {path.name}")
                body = zlib.decompress(data[pos + 4:end]) if flags & COMPRESSED else data[pos:end]
                resolved = []
                for field, value in fields(body):
                    if field in REF_TAGS:
                        reference, = struct.unpack("<I", value)
                        if reference >> 24 > len(masters):
                            raise ValueError(f"Unknown reference index in {path.name}: {key}")
                        value = resolve(reference, masters, owner) if reference else None
                    resolved.append((field, value))
                result[key] = Weapon(flags & ~COMPRESSED, revision, tuple(resolved))
        pos = end
    return result


def subrecord(tag, value):
    return SUBRECORD.pack(tag, len(value)) + value


def record(tag, flags, form, revision, body):
    return RECORD.pack(tag, len(body), flags, form, revision) + body


def charge(weapon):
    values = [value for tag, value in weapon.fields if tag == b"ANAM"]
    if len(values) != 1:
        raise ValueError("A selected weapon must have one ANAM charge field")
    return struct.unpack("<H", values[0])[0]


def build(data_dir, sources):
    coverage = set()
    for source in sources:
        ids = read_weapons(source).keys()
        if not ids or coverage.intersection(ids) or any(owner == source.name.casefold() for owner, _ in ids):
            raise ValueError(f"Expected a distinct set of weapon overrides in {source.name}")
        coverage.update(ids)

    excluded = {source.name.casefold() for source in sources} | {OUTPUT_NAME.casefold()}
    names = [name.strip() for name in (data_dir / "Plugins.txt").read_text(encoding="utf-8-sig").splitlines()
             if name.strip() and not name.lstrip().startswith("#") and name.strip().casefold() not in excluded]
    active = {name.casefold(): name for name in names}
    if len(active) != len(names) or any(Path(name).name != name for name in names):
        raise ValueError("Unexpected plugin names in Plugins.txt")
    winners = {}
    for name in names:
        winners.update(read_weapons(data_dir / name, coverage))
    if winners.keys() != coverage:
        raise ValueError(f"The active stack does not resolve {len(coverage - winners.keys())} selected weapons")

    modified = {}
    for key, weapon in winners.items():
        if weapon.flags & DELETED or any(tag not in INLINE_TAGS | REF_TAGS for tag, _ in weapon.fields):
            raise ValueError(f"Unexpected effective weapon schema: {key}")
        initial = charge(weapon)
        target = min(initial * 2, 0xFFFF)
        if target != initial:
            modified[key] = Weapon(weapon.flags, weapon.revision, tuple(
                (tag, struct.pack("<H", target) if tag == b"ANAM" else value) for tag, value in weapon.fields
            ))

    required = {key[0] for key in modified}
    required.update(value[0] for weapon in modified.values() for tag, value in weapon.fields if tag in REF_TAGS and value)
    if not required <= active.keys() or not modified:
        raise ValueError("The patch needs active masters and at least one changed charge")
    masters = [name for name in active if name in required]
    indexes = {name: index for index, name in enumerate(masters)}

    def encode_form(key):
        return (indexes[key[0]] << 24) | key[1]

    entries = []
    for key in sorted(modified, key=encode_form):
        weapon = modified[key]
        body = b"".join(subrecord(tag, struct.pack("<I", encode_form(value) if value else 0)
                                  if tag in REF_TAGS else value) for tag, value in weapon.fields)
        entries.append(record(b"WEAP", weapon.flags, encode_form(key), weapon.revision, body))
    group = b"".join(entries)
    header = subrecord(b"HEDR", struct.pack("<fII", 1.0, len(entries) + 1, 0x800))
    header += subrecord(b"CNAM", b"\0")
    header += b"".join(subrecord(b"MAST", active[name].encode("ascii") + b"\0") + subrecord(b"DATA", bytes(8))
                       for name in masters)
    return record(b"TES4", 0, 0, 0, header) + GROUP.pack(b"GRUP", GROUP.size + len(group), b"WEAP", 0, 0) + group, modified, len(coverage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game_data", type=Path, help="directory containing Plugins.txt and the active plugins")
    parser.add_argument("output", type=Path, help=f"new {OUTPUT_NAME} path outside the game")
    parser.add_argument("sources", nargs=2, type=Path, metavar="X2_PLUGIN")
    args = parser.parse_args()
    try:
        if args.output.name != OUTPUT_NAME:
            raise ValueError(f"Use the canonical output name {OUTPUT_NAME} to avoid doubling an existing patch")
        protected = args.game_data.resolve()
        game_suffix = ("oblivionremastered", "content", "dev", "obvdata", "data")
        if tuple(part.casefold() for part in protected.parts[-5:]) == game_suffix:
            protected = protected.parents[4]
        if args.output.resolve().is_relative_to(protected):
            raise ValueError("Build the patch outside the game installation or fixture data directory")
        if args.output.exists():
            raise ValueError(f"Output already exists: {args.output}")
        payload, expected, covered = build(args.game_data, args.sources)
        with args.output.open("xb") as stream:
            try:
                stream.write(payload)
                stream.flush()
            except BaseException:
                stream.close()
                args.output.unlink()
                raise
        try:
            if read_weapons(args.output) != expected:
                raise ValueError("Generated weapon records differ from the selected charge-only changes")
        except BaseException:
            args.output.unlink()
            raise
    except (OSError, ValueError, struct.error, zlib.error, KeyError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {covered} covered weapons, {len(expected)} changed and {covered - len(expected)} unchanged.")


if __name__ == "__main__":
    main()
