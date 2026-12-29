"""Exercise the pose reader on a retained pair of real stand outputs.

The run report lists the original positive pairs. Mutations act on a copy
only. A stale center, missing actor or detached pelvis must never pass.
"""
import json
from pathlib import Path
import sys
import tempfile

import komp_rumare_joints as joints


def check(asset, before, after):
    """Use the command path, including the identity and interval checks."""
    original = sys.argv
    try:
        sys.argv = [original[0], str(asset), str(before), str(after)]
        return joints.main()
    except ValueError:
        return 2
    finally:
        sys.argv = original


def run(asset, before, after):
    if check(asset, before, after) != 0:
        raise ValueError("A confirmed intact pair is required")
    source = json.loads(after.read_text(encoding="utf-8-sig"))
    fields = source.split("|")
    with tempfile.TemporaryDirectory(dir=Path.cwd() / ".work/tmp") as tmp:
        from shutil import copy2
        a, b = Path(tmp) / "first.out", Path(tmp) / "second.out"
        copy2(before, a)
        copy2(after.with_suffix(".intent"), b.with_suffix(".intent"))

        def expect(text, code):
            b.write_text(json.dumps(text), encoding="utf-8")
            actual = check(asset, a, b)
            if actual != code:
                raise AssertionError((code, actual))

        def change(slot, index, shift):
            out = fields.copy()
            pos = 8 + joints.SLOTS.index(slot)
            values = out[pos].split(",")
            values[index] = str(int(values[index]) + shift)
            out[pos] = ",".join(values)
            return "|".join(out)

        expect("OK HOLD no actor", 2)
        expect("|".join(fields[:-1]), 2)
        switched = fields.copy()
        switched[4] = "1:2:3:4:5"
        expect("|".join(switched), 2)
        expect(change(0, 2, 8100), 1)  # d14 class: pelvis moves, three upper spans remain normal.
        expect(change(0, 6, 9000), 1)  # Same origins, incorrect orientation.
        expect(change(8, 9, 18000), 1)  # Stale center relative to the neck.
        expect(change(39, 1, -1), 1)
        expect(source, 0)
    print("PASS original, three invalid inputs, four damaged poses and clean retry")


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
