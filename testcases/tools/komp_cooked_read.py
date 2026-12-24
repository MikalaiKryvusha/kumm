# The plain properties of a cooked asset of the game, read without UAssetGUI, which one seat at a time may use. Reads files only.
# Usage: komp_cooked_read.py <file.uasset> [<class name>] ...        the .uexp lies beside it, both come from `retoc to-legacy`
#        komp_cooked_read.py fields <struct or class> ...            what the mapping knows about a type, with its parents
# The names of the fields come from the mapping the game itself has written, MAP below. An export is read as its class says, a field on its default is not in the file.
# GAP: a class or a struct that writes itself in C++ (a mesh, a texture, a script of Niagara) ends the reading of its export with the word STOP, what stands before it holds.
import struct
import sys
from pathlib import Path
from typing import Any

MAP = Path("D:/work/ai_sandbox/KUMM/.work/native199/Mappings_run51.usmap")
TYPES = ["Byte", "Bool", "Int", "Float", "Object", "Name", "Delegate", "Double", "Array", "Struct", "Str", "Text", "Interface", "MulticastDelegate", "WeakObject", "LazyObject",
         "AssetObject", "SoftObject", "UInt64", "UInt32", "UInt16", "Int64", "Int16", "Int8", "Map", "Set", "Enum", "FieldPath", "Optional"]
PLAIN = {"Int": "<i", "Float": "<f", "Double": "<d", "UInt64": "<Q", "UInt32": "<I", "UInt16": "<H", "Int64": "<q", "Int16": "<h", "Int8": "<b"}
# Structs that write their numbers bare, without the header of fields.
BARE = {"Vector": "<3d", "Rotator": "<3d", "Quat": "<4d", "Vector2D": "<2d", "Vector4": "<4d", "LinearColor": "<4f", "Color": "<4B", "Guid": "<4I", "IntPoint": "<2i", "Vector3f": "<3f", "Box": "<6dB"}


class Reader:
    def __init__(self, data, at=0):
        self.data, self.at = data, at

    def get(self, form) -> Any:
        value = struct.unpack_from(form, self.data, self.at)
        self.at += struct.calcsize(form)
        return value[0] if len(value) == 1 else value


def mapping(path=MAP):
    r = Reader(path.read_bytes())
    if r.get("<H") != 0x30C4:
        raise ValueError("no mapping")
    version = r.get("<B")
    if version >= 1 and r.get("<i"):
        raise ValueError("a mapping with versions is not known here")
    if r.get("<B"):
        raise ValueError("a packed mapping is not known here")
    r.get("<II")
    names = []
    for _ in range(r.get("<I")):
        size = r.get("<H" if version >= 2 else "<B")
        names.append(r.data[r.at:r.at + size].decode("utf8", "replace"))
        r.at += size

    def name():
        n = r.get("<I")
        return None if n == 0xFFFFFFFF else names[n]

    def kind():
        t = r.get("<B")
        t = TYPES[t] if t < len(TYPES) else "Unknown"
        if t == "Enum":
            inner = kind()
            return t, inner, name()
        if t == "Struct":
            return t, name()
        if t in ("Array", "Set", "Optional"):
            return t, kind()
        if t == "Map":
            key = kind()
            return t, key, kind()
        return (t,)

    enums, types = {}, {}
    for _ in range(r.get("<I")):
        key, count = name(), r.get("<H" if version >= 3 else "<B")
        if version >= 4:
            enums[key] = {}
            for _ in range(count):
                value = r.get("<Q")
                enums[key][value] = name()
        else:
            enums[key] = {i: name() for i in range(count)}
    for _ in range(r.get("<I")):
        key, parent, _, count = name(), name(), r.get("<H"), r.get("<H")
        fields = []
        for _ in range(count):
            index, dim, field = r.get("<H"), r.get("<B"), name()
            what = kind()
            fields += [(index + i, field if dim == 1 else f"{field}[{i}]", what) for i in range(dim)]
        types[key] = parent, fields
    return enums, types


ENUMS, KNOWN = mapping()


def fields(kind):
    """All fields of a type by their number, those of the parents behind its own, as the engine counts them."""
    found, base = {}, 0
    while kind in KNOWN:
        parent, own = KNOWN[kind]
        found.update({base + i: (name, what) for i, name, what in own})
        base += max((i for i, _, _ in own), default=-1) + 1
        kind = parent
    return found


class Asset:
    def __init__(self, path):
        raw = path.read_bytes()
        r = Reader(raw)
        if r.get("<I") != 0x9E2A83C1:
            raise ValueError(f"{path}: no asset")
        r.at += 5 * 4                       # versions
        for _ in range(r.get("<i")):
            r.at += 20
        header = r.get("<i")
        size = r.get("<i")
        r.at += size
        r.get("<I")
        count, at = r.get("<ii")
        self.names = []
        n = Reader(raw, at)
        for _ in range(count):
            size = n.get("<i")
            text = raw[n.at:n.at + size - 1].decode("utf8", "replace") if size > 0 else raw[n.at:n.at - 2 * size - 2].decode("utf-16-le")
            n.at += (size if size > 0 else -2 * size) + 4
            self.names.append(text)
        r.at += 4 * 4                       # soft object paths, texts to be gathered
        exports, eat, imports, iat = r.get("<iiii")
        self.imports, self.exports = [], []
        n = Reader(raw, iat)
        for _ in range(imports):
            _, klass = self.name(n), self.name(n)
            outer, title = n.get("<i"), self.name(n)
            n.at += 4                       # is it optional; a cooked asset has no name of a package here
            self.imports.append((klass, title, outer))
        n = Reader(raw, eat)
        for _ in range(exports):
            klass = n.get("<4i")[0]
            title = self.name(n)
            n.at += 4                       # flags
            length, place = n.get("<qq")
            n.at += 8 * 4 + 5 * 4           # flags of the export, then its five numbers of dependencies
            self.exports.append((klass, title, place - header, length))
        self.body = path.with_suffix(".uexp").read_bytes()

    def name(self, r):
        i, number = r.get("<ii")
        text = self.names[i] if 0 <= i < len(self.names) else f"?{i}"
        return text + (f"_{number - 1}" if number else "")

    def object(self, i):
        if i < 0:
            return self.imports[-i - 1][1]
        return self.exports[i - 1][1] if i else None

    def value(self, r, what):
        t = what[0]
        if t in PLAIN:
            v = r.get(PLAIN[t])
            return round(v, 5) if isinstance(v, float) else v
        if t == "Bool":
            return bool(r.get("<B"))
        if t == "Byte":
            return r.get("<B")
        if t == "Enum":
            v = self.value(r, what[1])
            return ENUMS.get(what[2], {}).get(v, v)
        if t == "Name":
            return self.name(r)
        if t in ("Object", "WeakObject", "Interface", "LazyObject"):
            return self.object(r.get("<i"))
        if t in ("SoftObject", "AssetObject"):
            return self.name(r), self.name(r), self.value(r, ("Str",))
        if t == "Str":
            size = r.get("<i")
            raw = r.data[r.at:r.at + (size if size >= 0 else -2 * size)]
            r.at += len(raw)
            return raw.decode("utf8" if size >= 0 else "utf-16-le", "replace").rstrip("\0")
        if t == "Text":
            r.get("<I")
            history = r.get("<b")
            if history == -1:
                return self.value(r, ("Str",)) if r.get("<i") else ""
            if history == 0:                # namespace, key, source
                return tuple(self.value(r, ("Str",)) for _ in range(3))
            if history == 11:               # an entry of a table of texts
                return self.name(r), self.value(r, ("Str",))
            raise NotImplementedError(f"a text of the kind {history}")
        if t == "Array":
            return [self.value(r, what[1]) for _ in range(r.get("<i"))]
        if t == "Set":
            r.get("<i")
            return [self.value(r, what[1]) for _ in range(r.get("<i"))]
        if t == "Map":
            r.get("<i")
            return [(self.value(r, what[1]), self.value(r, what[2])) for _ in range(r.get("<i"))]
        if t == "Struct":
            if what[1] in BARE:
                return r.get(BARE[what[1]])
            return self.read(r, what[1])
        raise NotImplementedError(f"{what}")

    def read(self, r, kind):
        """The header says which fields follow and which of them are zero, UE FUnversionedHeader."""
        known, parts, at, zeroes = fields(kind), [], 0, 0
        if not known:
            raise NotImplementedError(kind)
        while True:
            word = r.get("<H")
            at += word & 0x7F
            count = word >> 9
            parts.append((at, count, bool(word & 0x80)))
            zeroes += count if word & 0x80 else 0
            at += count
            if word & 0x100:
                break
        mask = 0
        if zeroes:
            size = 1 if zeroes <= 8 else 2 if zeroes <= 16 else 4 * ((zeroes + 31) // 32)
            mask = int.from_bytes(r.data[r.at:r.at + size], "little")
            r.at += size
        out, bit = {}, 0
        for start, count, some in parts:
            for i in range(start, start + count):
                name, what = known.get(i, (f"#{i}", None))
                if some:
                    bit += 1
                    if mask >> (bit - 1) & 1:
                        out[name] = 0
                        continue
                if what is None:
                    raise NotImplementedError(f"field {i} of {kind}")
                try:
                    out[name] = self.value(r, what)
                except (NotImplementedError, struct.error) as err:
                    out[name] = f"STOP {err}"
                    raise Stopped(out) from err
                except Stopped as inner:
                    out[name] = inner.args[0]
                    raise Stopped(out) from inner
        return out


class Stopped(Exception):
    pass


def show(value, depth=0):
    pad = "  " * depth
    if isinstance(value, dict):
        for key, v in value.items():
            if isinstance(v, (dict, list)) and v:
                print(f"{pad}{key}:")
                show(v, depth + 1)
            else:
                print(f"{pad}{key} = {v}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            if isinstance(v, (dict, list)):
                print(f"{pad}[{i}]")
                show(v, depth + 1)
            else:
                print(f"{pad}[{i}] {v}")


def exports(path, only=()):
    """(class, name, fields, whole) of every export, or of the classes asked for."""
    asset = Asset(Path(path))
    for klass, title, place, length in asset.exports:
        kind = asset.object(klass)
        if only and kind not in only:
            continue
        try:
            yield kind, title, asset.read(Reader(asset.body, place), kind), True
        except Stopped as err:
            yield kind, title, err.args[0], False
        except (NotImplementedError, struct.error, IndexError) as err:
            yield kind, title, {"STOP": repr(err)}, False


if __name__ == "__main__":
    if sys.argv[1] == "fields":
        for kind in sys.argv[2:]:
            print("==", kind, "parent", KNOWN.get(kind, ("NOT KNOWN",))[0])
            for i, (name, what) in sorted(fields(kind).items()):
                print(f"  {i} {name} {what}")
    else:
        for kind, title, found, whole in exports(sys.argv[1], sys.argv[2:]):
            print(f"== {kind} {title}{'' if whole else '   NOT READ TO ITS END'}")
            show(found, 1)
