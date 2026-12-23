"""The comparison of komp_order043.py on two real saves and on second saves broken on purpose: test_order043.py <old save> <new save>"""
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit("test_order043", 1)[0])
import komp_order043 as o  # noqa: E402

old, new = sys.argv[1:3]
things, named = o.read(new)
kind, flags, data = things[o.CHEST]
real = o.read
first, second = data[6:26], data[26:46]


def with_new(changed, names=named):
    o.read = lambda path: (changed, names) if path == "broken" else real(path)
    try:
        return o.compare(old, "broken")
    finally:
        o.read = real


def chest(body):
    return {**things, o.CHEST: (kind, flags, body)}


assert o.compare(old, new), "the two real saves"
head = data[:6]
broken = {
    "one thing of the chest is gone": chest(head[:4] + b"\x01\x00" + first),
    "one thing became the other": chest(head + first + first),
    "two pieces in place of one": chest(head + first[:4] + b"\x02\x00\x00\x00" + first[8:] + second),
    "the whole chest is gone": {k: v for k, v in things.items() if k != o.CHEST},
    "a thing of the rings is gone": {k: v for k, v in things.items() if k[0] != "unlimitedringsredux.esp"},
    "a chest without contents": chest(head[:4] + b"\x00\x00"),
}
for what, changed in broken.items():
    assert not with_new(changed), "not noticed: " + what
    print("caught:", what)
# The numbers point at the forms of another plugin, as they would when the game did not follow the names.
assert not with_new(things, lambda i: named(i) and ("another.esp", named(i)[1])), "not noticed: forms of another plugin"
print("caught: forms of another plugin")
print("PASSED")
