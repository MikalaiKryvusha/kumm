"""A small compiler of Oblivion scripts, the subset our own mods need. compile_script(text, refs) gives the fields of a SCPT record.

What the game stores, read from its own records: a statement is an opcode and a length, two bytes each, then its data. An expression is text in
reverse Polish order, a blank before every part. A block knows its length in bytes, an if the number of statements to its next branch.
Every opcode below stands for a function whose bytes were seen in Oblivion.esm. test_obscript.py compiles the scripts of the game and compares.
A function, a block or a word that is not in the tables stops the compiler, nothing is guessed."""
import re
import struct

BLOCKS = {"gamemode": (0x00, b""), "onload": (0x15, b""), "ondeath": (0x0A, bytes(2)), "onhit": (0x08, bytes(2))}
# A block that may name somebody, «OnHit player», stores the count of these names behind its length, 0 without one.
# name: (opcode, parameters), a parameter is «ref», «actorvalue», «int» or «float»
FUNCTIONS = {
    "getdistance": (0x1001, ("ref",)), "getlos": (0x101B, ("ref",)), "getdetectionlevel": (0x10B4, ("ref",)),
    "getactorvalue": (0x100E, ("actorvalue",)), "getbaseactorvalue": (0x1115, ("actorvalue",)),
    "modactorvalue": (0x1010, ("actorvalue", "float")), "setactorvalue": (0x100F, ("actorvalue", "float")),
    "getdead": (0x102E, ()), "isincombat": (0x1121, ()), "isrunning": (0x111F, ()), "issneaking": (0x111E, ()),
    "forceflee": (0x10F5, ()), "getrandompercent": (0x104D, ()), "getdisabled": (0x1023, ()), "getstage": (0x103A, ("ref",)),
    "startcombat": (0x1016, ("ref",)), "stopcombat": (0x1017, ()), "moddisposition": (0x1053, ("ref", "int")),
}
# A command without any parameter has the length 0. ForceFlee may name a cell and a thing, it stores the count of them, 0 without one.
PLAIN = {"stopcombat"}
SHORT = {"getav": "getactorvalue", "modav": "modactorvalue", "setav": "setactorvalue", "getbaseav": "getbaseactorvalue"}
VALUES = {"strength": 0, "intelligence": 1, "willpower": 2, "agility": 3, "speed": 4, "endurance": 5, "personality": 6, "luck": 7, "magicka": 9, "fatigue": 10,
          "health": 8, "aggression": 33, "confidence": 34, "energy": 35, "responsibility": 36}
RANK = {"||": 1, "&&": 2, "==": 3, "!=": 3, ">": 3, "<": 3, ">=": 3, "<=": 3, "+": 4, "-": 4, "*": 5, "/": 5}
TOKEN = re.compile(r'\s*(\|\||&&|==|!=|>=|<=|[()+\-*/<>.,]|"[^"]*"|[A-Za-z_][A-Za-z0-9_]*|\d+\.?\d*|\.\d+)')


class ScriptError(ValueError):
    """The line is outside of what this compiler knows."""


def need(ok, words):
    if not ok:
        raise ScriptError(words)


def tokens(line):
    at, out = 0, []
    line = line.rstrip()
    while at < len(line):
        m = TOKEN.match(line, at)
        need(m, f"unknown sign in «{line.strip()}»")
        out.append(m[1])
        at = m.end()
    return out


class Compiler:
    def __init__(self, refs, numbers=None, order=()):
        """refs: name -> form of everything outside the script. numbers: variable -> index, when a record has them already.
        order: forms that stand in front of the list of references, a compiled record may keep them in another order."""
        self.known = {k.lower(): v for k, v in refs.items()}
        self.numbers = numbers or {}
        self.variables, self.used, self.code = {}, list(order), []
        self.things = set()     # names that are no globals, in small letters
        self.loose = False      # an author closed more branches than he opened, the game runs such a script and the editor compiled it
        self.tilde = False      # «-1» as «1 ~», the Construction Set Extender writes it so

    def reference(self, name):
        form = self.known.get(name.lower())
        need(form is not None, "unknown thing " + name)
        if form not in self.used:
            self.used.append(form)
        return self.used.index(form) + 1

    def call(self, words):
        """(opcode, packed parameters) of a function, its words are taken from the front."""
        name = words.pop(0).lower()
        name = SHORT.get(name, name)
        need(name in FUNCTIONS, "unknown function " + name)
        opcode, kinds = FUNCTIONS[name]
        data = struct.pack("<H", len(kinds)) if kinds else b""
        for kind in kinds:
            if words and words[0] == ",":
                words.pop(0)
            need(words, f"{name}: a parameter is missing")
            word = words.pop(0)
            if kind == "ref":
                data += b"r" + struct.pack("<H", self.reference(word))
            elif kind == "actorvalue":
                need(word.lower() in VALUES, "unknown value " + word)
                data += struct.pack("<H", VALUES[word.lower()])
            elif word.lower() in self.variables:
                data += self.variable(word)
            else:
                sign = -1 if word == "-" else 1
                word = words.pop(0) if word == "-" else word
                # setav and modav take whole numbers or a variable. The Construction Set refuses a fraction there, «Unknown variable '5.5'».
                need("." not in word, f"{name}: {word} is a fraction, the Construction Set takes a whole number or a variable here")
                data += b"n" + struct.pack("<i", sign * int(word))
        return opcode, data

    def variable(self, name):
        kind, number = self.variables[name.lower()]
        return kind + struct.pack("<H", number)

    def expression(self, words):
        """The parts in reverse Polish order. A sign in front of a number belongs to the number."""
        out, stack, value = [], [], False
        words = list(words)
        while words:
            word = words[0]
            low = word.lower()
            if word == "(":
                stack.append(words.pop(0))
                value = False
            elif word == ")":
                words.pop(0)
                while stack and stack[-1] != "(":
                    out.append(stack.pop().encode())
                need(stack, "a bracket is missing")
                stack.pop()
                value = True
            elif word == "-" and not value:
                words.pop(0)
                need(words and re.fullmatch(r"\d+\.?\d*|\.\d+", words[0]), "a sign needs a number")
                number = words.pop(0).encode()
                out += [number, b"~"] if self.tilde else [b"-" + number]     # two ways of two editors, both stand in plugins the game runs
                value = True
            elif word in RANK:
                words.pop(0)
                while stack and stack[-1] != "(" and RANK[stack[-1]] >= RANK[word]:
                    out.append(stack.pop().encode())
                stack.append(word)
                value = False
            else:
                need(not value, f"two values in a row before «{word}»")
                value = True
                if re.fullmatch(r"\d+\.?\d*|\.\d+", word):
                    out.append(words.pop(0).encode())
                elif low in self.variables:
                    out.append(self.variable(words.pop(0)))
                elif len(words) > 2 and words[1] == "." and low in self.known:
                    owner = self.reference(words.pop(0))
                    words.pop(0)
                    opcode, data = self.call(words)
                    out.append(b"r" + struct.pack("<H", owner) + b"X" + struct.pack("<HH", opcode, len(data)) + data)
                elif SHORT.get(low, low) in FUNCTIONS:
                    opcode, data = self.call(words)
                    out.append(b"X" + struct.pack("<HH", opcode, len(data)) + data)
                else:
                    # A thing or a person is «Z», seen in MS40PotionEffect of the game, «GetSelf == RonaHassildorRef». A global is «G».
                    out.append((b"Z" if low in self.things else b"G") + struct.pack("<H", self.reference(words.pop(0))))
        while stack:
            need(stack[-1] != "(", "a bracket is missing")
            out.append(stack.pop().encode())
        need(out, "an empty expression")
        return b"".join(b" " + part for part in out)

    def emit(self, opcode, data=b""):
        self.code.append([opcode, data])
        return len(self.code) - 1

    def patch(self, start, count):
        # An owner and the call for it are one statement in this count, seen in 18AE7F of the game.
        count -= sum(opcode == 0x1C for opcode, _ in self.code[start + 1:])
        self.code[start][1] = struct.pack("<H", count) + self.code[start][1][2:]

    def run(self, text):
        block, branches = None, []
        for number, raw in enumerate(text.replace("\r", "").split("\n"), 1):
            words = tokens(raw.split(";")[0])
            if not words:
                continue
            try:
                block = self.line(words, block, branches)
            except (ScriptError, IndexError) as why:
                raise ScriptError(f"line {number}: {why}") from None
        need(block is None and not branches, "a block or an if is not closed")
        return b"".join(map(self.packed, self.code))

    @staticmethod
    def packed(statement):
        opcode, data = statement
        return struct.pack("<HH", opcode, data) if opcode == 0x1C else struct.pack("<HH", opcode, len(data)) + data

    def line(self, words, block, branches):
        head = words[0].lower()
        if head in ("scn", "scriptname"):
            self.name = words[1]
            self.emit(0x1D)
        elif head in ("float", "short", "long", "int", "ref") and block is None:
            low = words[1].lower()
            need(low not in self.variables, "twice declared " + low)
            index = self.numbers.get(low, len(self.variables) + 1)
            self.variables[low] = ({"float": b"f", "short": b"s", "long": b"s", "int": b"s", "ref": b"r"}[head], index)
            need(head != "ref", "variables of the kind ref are not supported")
        elif head == "begin":
            need(block is None and len(words) in (2, 3) and words[1].lower() in BLOCKS, "unknown block")
            number, tail = BLOCKS[words[1].lower()]
            if len(words) == 3:     # «begin OnHit Player», the count 1 and the number of the reference
                need(tail == bytes(2), "this block names nobody")
                tail = struct.pack("<HcH", 1, b"r", self.reference(words[2]))
            return self.emit(0x10, struct.pack("<HI", number, 0) + tail)
        elif head == "end":
            need(block is not None and not branches, "end without its begin")
            self.emit(0x11)
            size = sum(len(self.packed(s)) for s in self.code[block + 1:])
            self.code[block][1] = self.code[block][1][:2] + struct.pack("<I", size) + self.code[block][1][6:]
            return None
        elif block is None:
            raise ScriptError("a statement outside of a block")
        elif head == "set":
            need(words[2].lower() == "to" and words[1].lower() in self.variables, "set needs a variable of the script")
            value = self.expression(words[3:])
            self.emit(0x15, self.variable(words[1]) + struct.pack("<H", len(value)) + value)
        elif head in ("if", "elseif"):
            value = self.expression(words[1:])
            if head == "elseif" and (branches or not self.loose):
                self.patch(branches[-1], len(self.code) - branches[-1] - 1)
                branches.pop()
            branches.append(self.emit(0x16 if head == "if" else 0x18, struct.pack("<HH", 0, len(value)) + value))
        elif head == "else":
            self.patch(branches[-1], len(self.code) - branches[-1] - 1)
            branches[-1] = self.emit(0x17, bytes(2))
        elif head == "endif":
            if branches or not self.loose:
                self.patch(branches[-1], len(self.code) - branches[-1] - 1)
                branches.pop()
            self.emit(0x19)
        elif head == "return":
            self.emit(0x1E)
        else:
            owner = None
            if len(words) > 2 and words[1] == ".":
                owner = self.reference(words.pop(0))
                words.pop(0)
            plain = words[0].lower() in PLAIN
            opcode, data = self.call(words)
            need(not words, "words are left over")
            if owner is not None:
                self.code.append([0x1C, owner])     # no length here, the number of the reference stands in its place
            self.emit(opcode, data or (b"" if plain else bytes(2)))
        return block


def compile_script(text, refs, numbers=None, order=()):
    """(SCHR, SCDA, SCTX, [(index, kind, name)], [form of every reference in its order])"""
    c = Compiler(refs, numbers, order)
    code = c.run(text)
    rows = sorted((index, kind, name) for name, (kind, index) in c.variables.items())
    header = struct.pack("<5I", 0, len(c.used), len(code), len(rows), 0)
    return header, code, text.encode("cp1252"), rows, c.used
