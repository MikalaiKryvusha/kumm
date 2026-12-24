"""The records of the plugins in the running game: has what a mod wrote into a weapon, a skill, a robe or a script arrived there? [TESTED: 2026-12-24 12:29 · 4135 values of 4135 · testcases/reports/2026-12-24_komp180_records.md]

  komp_records_live.py wanted                without the game: the plugins of the installed pack and how many values each has the last word on
  komp_records_live.py live [<pid or -> [<out>]]  the same values in the running game, read from outside, nothing is written and nothing is asked of the game.
                                             One row for each plugin, exit 1 when a value differs. <out> keeps every value as JSON

`komp_forms.py` finds a form by its number. Where a field lies inside a form is not written down here, it is FOUND: the one offset at which the values of the
plugins stand in nearly all forms of that kind. A field that is found nowhere, or at two places that agree equally well, is named and not judged. The values
looked for are the last word of the whole load order, the Bashed Patch included. A value belongs to the first mod that has brought it.

A number in the running game says that the game counts with it. It does not say that a player notices.
"""
from collections import defaultdict
import json
from pathlib import Path
import runpy
import struct
import sys

HERE = Path(__file__).resolve().parent
KUMM = HERE.parents[1]
sys.path.insert(0, str(HERE))
from komp_forms import Forms  # noqa: E402
from komp_settings_live import DATA, running  # noqa: E402

SPAN = 0x400                # no form of these kinds is longer
STOCK = ("oblivion.esm", "altar", "dlc", "knights.esp")
# kind: name of the value -> (field, from, format)
NUMBERS = {
    b"SKIL": {"use 1": (b"DATA", 12, "f"), "use 2": (b"DATA", 16, "f")}, b"WEAP": {"charge": (b"ANAM", 0, "H")},
    b"MISC": {"price": (b"DATA", 0, "I"), "weight": (b"DATA", 4, "f")}, b"CLOT": {"slots and flags": (b"BMDT", 0, "I")},
    b"MGEF": {"flags": (b"DATA", 0, "I"), "cost": (b"DATA", 4, "f")}, b"CONT": {"flags": (b"DATA", 0, "B")}, b"PACK": {"flags": (b"PKDT", 0, "I")},
}
LISTS = {b"NPC_": b"CNTO", b"CONT": b"CNTO"}      # things with their count
SCRIPTS = {b"SCPT": b"SCDA"}
EFFECTS = (b"ALCH", b"INGR", b"ENCH", b"SPEL")      # code, magnitude, area, duration and range of each effect, 20 bytes of the field EFIT, in the game 8 bytes into its row
WAYS = ("code", "things", "effects")                 # what is reached by a pointer


def plugins():
    """{(owner, number): [(plugin, kind, {label: value})]} in load order, and the order itself."""
    file = runpy.run_path(str(KUMM / ".work/ft_046/tools/pack050/plugin_file.py"))
    order = [x.strip() for x in (DATA / "Plugins.txt").read_text("utf-8-sig").splitlines() if x.strip() and x[0] != "#"]
    order = [x for x in order if (DATA / x).exists()]
    kinds, words = set(NUMBERS) | set(LISTS) | set(SCRIPTS) | set(EFFECTS), defaultdict(list)
    for name in order:
        raw = (DATA / name).read_bytes()
        form = file["resolver"](raw, name)
        for r in file["walk"](raw, name):
            if r.tag not in kinds:
                continue
            first, things, effects, out = {}, [], [], {}
            for tag, value, _ in file["fields"](r.body):
                first.setdefault(tag, value)
                if tag == LISTS.get(r.tag):
                    number, count = struct.unpack("<Ii", value[:8])
                    things.append((form(number), count))
                elif tag == b"EFIT" and r.tag in EFFECTS:
                    effects.append(value[:20])
            if r.tag in EFFECTS:
                out["effects"] = tuple(effects)
            for label, (tag, at, kind) in NUMBERS.get(r.tag, {}).items():
                if len(first.get(tag, b"")) >= at + struct.calcsize(kind):
                    out[label] = first[tag][at:at + struct.calcsize(kind)]
            if first.get(SCRIPTS.get(r.tag)):
                out["code"] = first[SCRIPTS[r.tag]]
            if r.tag in LISTS:
                out["things"] = tuple(sorted(things))
            words[r.form].append((name, r.tag, out))
    return words, [x.lower() for x in order]


def last_words(words):
    """Rows (plugin or None, kind, form, label, value, value of the game itself). None: the value is the game's own."""
    for form, said in words.items():
        own = [s for s in said if s[0].lower().startswith(STOCK)]
        _, kind, values = said[-1]
        for label, value in values.items():
            stock = own[-1][2].get(label) if own else None
            who = None if value == stock else next((s[0] for s in said if s[2].get(label) == value and s not in own), None)
            yield who, kind, form, label, value, stock


class Reader:
    """What stands at an offset of a form, for the three sorts of values."""

    def __init__(self, pid, order):
        self.forms, self.index = Forms(pid), {name: i for i, name in enumerate(order)}

    def number(self, form):
        owner, low = form
        return self.index[owner] << 24 | low if owner in self.index else None

    def bytes(self, at, size):
        try:
            return self.forms.read(at, size)
        except OSError:
            return b""

    def body(self, form):
        """(address, bytes) of a form, read as far as its block goes, or None when the game does not have it."""
        number = self.number(form)
        at = self.forms.form(number) if number is not None else 0
        return next(((at, raw) for size in (SPAN, 0x200, 0x100, 0x80) if (raw := self.bytes(at, size))), None) if at else None

    def same(self, label, found, offset, wanted):
        at, raw = found
        if label == "code":
            where = struct.unpack_from("<Q", raw, offset)[0] if offset + 8 <= len(raw) else 0
            return where > 0x10000 and self.bytes(where, len(wanted)) == wanted
        if label == "effects":
            seen, (row, link) = [], struct.unpack_from("<QQ", raw, offset) if offset + 16 <= len(raw) else (0, 0)
            while row and len(seen) <= len(wanted):
                seen.append(self.bytes(row + 8, 20))
                row, link = struct.unpack("<QQ", self.bytes(link, 16).ljust(16, bytes(1))) if link else (0, 0)
            return tuple(seen) == tuple(wanted)
        if label == "things":
            try:
                there, want = sorted(self.forms.rows(at + offset, 0, 8)), sorted((n, c) for f, c in wanted if (n := self.number(f)) is not None)
                return there in (want, sorted(set(want)))       # a second row of the same thing is not taken, seen with 01605F and his torch
            except OSError:
                return False
        return raw[offset:offset + len(wanted)] == wanted


def place(reader, label, rows):
    """(offset, share of the forms that agree, the next best share) learnt from up to 300 forms whose value says something."""
    hits = defaultdict(int)
    step = 8 if label in WAYS else len(rows[0][1]) if rows else 1
    for found, wanted in rows:
        for offset in range(0x18, min(len(found[1]), 0x240) - step + 1, step):
            hits[offset] += reader.same(label, found, offset, wanted)
    best = sorted(((n, at) for at, n in hits.items()), key=lambda x: (-x[0], x[1]))[:2]
    return (best[0][1], best[0][0] / len(rows), best[1][0] / len(rows)) if rows and best[0][0] else (None, 0, 0)


def show(kind, label, value):
    if value is None:
        return None
    if label == "effects":
        return ", ".join("{} {} for {} s".format(e[:4].decode("cp1251"), *(struct.unpack_from("<I", e, at)[0] for at in (4, 12))) for e in value)
    if label in WAYS:
        return f"{len(value)} {'bytes' if label == 'code' else 'things'}"
    number = struct.unpack("<" + NUMBERS[kind][label][2], value)[0]
    return round(number, 4) if isinstance(number, float) else number


def judge(reader, words):
    """[(plugin, kind, form, label, wanted, stock, True, False or None)], None when the place of the field was not found."""
    groups, out, bodies = defaultdict(list), [], {}
    for row in last_words(words):
        groups[row[1], row[3]].append(row)
    for (kind, label), rows in sorted(groups.items()):
        for r in rows:
            if r[2] not in bodies:
                bodies[r[2]] = reader.body(r[2])
        here = [r for r in rows if bodies[r[2]] and r[4] and any(r[4])]
        # The place is learnt from the records no mod has touched, so that a mod whose values never arrive cannot hide the place.
        learn = [r for r in here if r[0] is None]
        learn = learn if len(learn) >= 8 else here
        learn = learn[::max(1, len(learn) // (60 if label in ("things", "effects") else 300))]
        offset, share, rival = place(reader, label, [(bodies[r[2]], r[4]) for r in learn])
        if share and rival >= share:
            # One small number, a flag, stands at many places. The forms with a nought there tell them apart.
            more = [r for r in rows if bodies[r[2]] and not any(r[4]) and (r[0] is None or not learn)]
            learn += more[::max(1, len(more) // 300)]
            offset, share, rival = place(reader, label, [(bodies[r[2]], r[4]) for r in learn])
        known = offset is not None and share >= .9 and rival < share
        gone = sum(not bodies[r[2]] for r in rows)
        print("PLACE", kind.decode(), label, f"offset {offset or 0:x}, {share:.0%} of {len(learn)} forms agree, the next best {rival:.0%}", "" if known else "NOT KNOWN", f"· {gone} of {len(rows)} forms are not in the game" if gone else "", flush=True)
        for r in rows:
            if r[0]:
                found = bodies[r[2]]
                out.append((*r, False if not found else reader.same(label, found, offset, r[4]) if known else None))
    return out


def main(step, *rest):
    words, order = plugins()
    if step == "wanted":
        counts = defaultdict(int)
        for who, kind, _, label, _, _ in last_words(words):
            if who:
                counts[who, kind.decode(), label] += 1
        for key, n in sorted(counts.items()):
            print(n, *key)
        return 0
    rows, groups = judge(Reader(int(rest[0]) if rest and rest[0].isdigit() else running(), order), words), defaultdict(list)
    for r in rows:
        groups[r[0], r[1], r[3]].append(r)
    for (who, kind, label), some in sorted(groups.items(), key=lambda x: (x[0][0].lower(), x[0][1:])):
        good, bad, unknown = (sum(r[6] is v for r in some) for v in (True, False, None))
        example = next((r for r in some if r[6]), some[0])
        wrong = [f"{r[2][1]:06X} of {r[2][0]}" for r in some if r[6] is False][:4]
        print("PASS" if good == len(some) else "FAIL" if bad else "OPEN", who, "·", kind.decode(), label, f"{good} of {len(some)} in the game, for example {example[2][1]:06X}: {show(kind, label, example[5])} -> {show(kind, label, example[4])}",
              f"· not as wanted: {bad} {wrong}" if bad else "", f"· not judged: {unknown}" if unknown else "", flush=True)
    if len(rest) > 1:
        Path(rest[1]).write_text(json.dumps([(r[0], r[1].decode(), f"{r[2][0]}:{r[2][1]:06X}", r[3], show(r[1], r[3], r[4]), show(r[1], r[3], r[5]), r[6]) for r in rows], indent=0), "utf-8")
    return int(any(r[6] is False for r in rows))


if __name__ == "__main__":
    if sys.argv[1:2] not in (["wanted"], ["live"]):
        raise SystemExit(__doc__)
    raise SystemExit(main(*sys.argv[1:]))
