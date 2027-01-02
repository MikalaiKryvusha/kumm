"""TES4 script extensions for gates and the daily raid quest.

[TESTED: 2026-12-30 · editor comparison, d22 quest and d23 portal · testcases/reports/2026-12-30_coord51.md]

Use the common compiler's expression parser, block assembly and diagnostics.
Load its command registry privately so importing this module never changes
the set of inputs accepted by other builders.
"""
import runpy
from pathlib import Path
from struct import pack

core = runpy.run_path(str(Path(__file__).with_name("obscript.py")))
need = core["need"]
ScriptError = core["ScriptError"]
core["BLOCKS"]["onactivate"] = (2, bytes(2))
core["FUNCTIONS"].update({
    "getdestroyed": (0x10CB, ()), "setdestroyed": (0x10CC, ("int",)),
    "getself": (0x10CE, ()), "getparentref": (0x1113, ()),
    "getsecondspassed": (0x100C, ()), "isactionref": (0x1069, ("ref",)),
    "isanimplaying": (0x1128, ()), "getiscurrentweather": (0x1095, ("ref",)),
    "enable": (0x1021, ()), "disable": (0x1022, ()), "moveto": (0x109E, ("ref",)),
    "enablelinkedpathpoints": (0x112A, ()), "disablelinkedpathpoints": (0x112B, ()),
    "forcecloseobliviongate": (0x1165, ()), "activate": (0x100D, ()),
    "setweather": (0x1104, ("ref", "int")), "forceweather": (0x112D, ("ref", "int")),
    "releaseweatheroverride": (0x1158, ()), "placeatme": (0x1025, ("ref",)),
    "playgroup": (0x1013, ("group", "int")),
    "getbuttonpressed": (0x101F, ()), "playsound": (0x1026, ("ref",)), "getlevel": (0x1050, ()), "getpcfame": (0x10F9, ()),
    "getfactionrank": (0x1049, ("ref",)), "getitemcount": (0x102F, ("ref",)), "additem": (0x1002, ("ref", "int")),
    "removeitem": (0x1052, ("ref", "int")), "setstage": (0x1039, ("ref", "int")), "resurrect": (0x108C, ("int",)), "isridinghorse": (0x1147, ()),
})
core["VALUES"].update(alteration=20, conjuration=21, destruction=22, illusion=23, mysticism=24, restoration=25, speechcraft=32)
GROUPS = {"specialidle": 2, "forward": 3, "equip": 17}
NO_ARGUMENT = {"enable", "disable", "enablelinkedpathpoints", "disablelinkedpathpoints",
               "releaseweatheroverride"}


class GateCompiler(core["Compiler"]):
    """Keep local indices, reference indices and quest field indices separate."""

    def __init__(self, refs, numbers, order, fields, globals_):
        super().__init__(refs, numbers, order)
        self.external = {name.lower(): value for name, value in fields.items()}
        self.globals = {name.lower() for name in globals_}
        self.ref_vars = set()
        self.literals = False      # words of an author in place of a key, for a plugin whose texts stand in its scripts
        need(len(set(order)) == len(order), "duplicate reference")
        need(len(set(self.numbers.values())) == len(self.numbers), "duplicate local index")

    def reference(self, name):
        # «Player.MoveTo target»: a local reference as a parameter, its entry in the shared table is a tagged one, as for an owner.
        if name.lower() in self.ref_vars:
            self.known[name.lower()] = ("local", self.variables[name.lower()][1])
        return super().reference(name)

    def operand(self, name):
        name = name.lower()
        if name in self.globals:
            return pack("<cH", b"G", self.reference(name))
        if name in self.external:
            kind, index = self.external[name]
            need(kind in (b"s", b"f") and index > 0, "unknown quest field type")
            return pack("<cHcH", b"r", self.reference(name.split(".")[0]), kind, index)
        need(name in self.variables, "unknown assignment target " + name)
        return super().variable(name)

    def expression(self, words):
        # Fold dotted field operands into symbols for the common parser.
        folded = []
        at = 0
        while at < len(words):
            name = words[at].lower()
            if words[at+1:at+2] == ["."] and at+2 < len(words):
                field = name + "." + words[at+2].lower()
                if field in self.external:
                    folded.append(field)
                    at += 3
                    continue
            folded.append(words[at])
            at += 1
        # Only the named fields are temporary symbols. No save slots are allocated.
        symbols = self.external.keys() & set(folded)
        try:
            self.variables.update(dict.fromkeys(symbols))
            return super().expression(folded)
        finally:
            for name in symbols:
                del self.variables[name]

    def variable(self, name):
        return self.operand(name)

    def call(self, words):
        if words[0].lower() == "playgroup":
            words.pop(0)
            group = words.pop(0).lower()
            need(group in GROUPS and words and words[0] in ("0", "1"), "unsupported animation")
            return core["FUNCTIONS"]["playgroup"][0], pack("<HHci", 2, GROUPS[group], b"n", int(words.pop(0)))
        return super().call(words)

    def line(self, words, block, branches):
        name = words[0].lower()
        # Only the no-argument reset and one localized message
        # literal are supported. Neither command can be used as a value.
        if name == "reset3dstate" and block is not None:
            need(len(words) == 1, "unexpected reset argument")
            return self.emit_command(block, 0x1146)
        if name == "message" and block is not None:
            need(len(words) == 2, "expected a quoted localization key")
            key = self.said(words[1])
            return self.emit_command(block, 0x1059, pack("<HH", 1, len(key)) + key + bytes(6))
        if name == "messagebox" and block is not None:
            keys = [self.said(w) for w in words[1:] if w != ","]
            need(keys, "expected localization keys")
            said = [pack("<HH", 1, len(key)) + key for key in keys]
            return self.emit_command(block, 0x1000, said[0] + pack("<HH", 0, len(keys) - 1) + b"".join(said[1:]))
        if name == "ref" and block is None:
            need(len(words) == 2, "malformed reference")
            self.ref_vars.add(words[1].lower())
            # TES4 stores a local reference in a float slot and emits SCRV for its use.
            return super().line(["float", words[1]], block, branches)
        if name == "set" and block is not None:
            target = words[1]
            at = 2
            if words[2] == ".":
                target += "." + words[3]
                at = 4
            need(words[at].lower() == "to", "missing to")
            dest = self.operand(target)
            data = self.expression(words[at+1:])
            self.emit(0x15, dest + pack("<H", len(data)) + data)
            return block
        if name in NO_ARGUMENT and block is not None:
            need(len(words) == 1, "unexpected command argument")
            self.emit(core["FUNCTIONS"][name][0])
            return block
        if block is not None and words[1:2] == ["."]:
            need(len(words) >= 3, "missing call")
            if name in self.ref_vars:
                # Local references have a tagged entry in the shared reference table.
                self.known[name] = ("local", self.variables[name][1])
            owner = self.reference(name)
            self.code.append([0x1C, owner])
            return self.line(words[2:], block, branches)
        return super().line(words, block, branches)

    def said(self, word):
        need(word.startswith('"' if self.literals else '"LOC_SC_') and word.endswith('"') and len(word) > 2, "expected a quoted localization key")
        return word[1:-1].encode("cp1252")

    def emit_command(self, block, opcode, data=b""):
        self.emit(opcode, data)
        return block


def compile_script(text, refs, numbers=None, order=(), *, fields=None, globals_=()):
    c = GateCompiler(refs, numbers, order, fields or {}, globals_)
    bytecode = c.run(text)
    rows = sorted((i, kind, name) for name, (kind, i) in c.variables.items())
    need(len({i for i, _, _ in rows}) == len(rows), "local index collision")
    header = pack("<5I", 0, len(c.used), len(bytecode), max((i for i, _, _ in rows), default=0), 0)
    return header, bytecode, text.encode("cp1252"), rows, c.used
