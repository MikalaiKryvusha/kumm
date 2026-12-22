"""270. Undo an unfinished birth with the engine's own calls, then be born again.

Replaces 267. The game's SetTemporary and deleting destructor run on isolated
memory beside a living neighbor of the same species. The ledger of the stand
decides what was released: every block of the undone actor exactly once, no
byte of the neighbor or of a personal base. Nothing here touches a live game.
"""
from collections import Counter
from hashlib import file_digest
from pathlib import Path
from threading import Timer
import struct
import subprocess
import sys

import pefile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"actor265"))
from paired import Pair, members_if_any
from readers import run
from ownership import (EXE, DIGEST, BUCKETS, INSERT, FORMS, ROOT, CLEAN, STACK, STOP, require,
                       UC_HOOK_CODE, UC_X86_REG_RAX, UC_X86_REG_RCX, UC_X86_REG_RDX,
                       UC_X86_REG_RSP, UC_X86_REG_RIP)
from actors import ALLOC, CREATURE
from numbers import CURSOR
from repeat import add
from values import verify_layout
from level_read import AFTER_CLEAR
from wide import ACTOR_RETURN, SET, UC_X86_REG_XMM2
from unicorn import UC_HOOK_MEM_WRITE

SET_TEMPORARY, DELETE, BODY = 0x6612830, 0x666C790, 0x330
LOCK, UNLOCK = 0x4ED3C50, 0x4ED3FD0
# The queue that loads models. The stand has none, it only sees who is asked for.
FORGET_MODEL = 0x67E6AA0
# The TES main object knows its thread. The stand has one thread, number 1.
MAIN, MAIN_POINTER, THREAD_ID, THREAD_ID_IMPORT = 0x23800, 0x941F740, 0x10100, 0x6D96C40
DEAD = 0xDD
EXECUTE, WRITE = 0x20000000, 0x80000000


class World(Pair):
    """Two births of 266, an allocation ledger and pages read in on demand."""

    def __init__(self, image, rows):
        self.image = image
        self.owner_of = {}
        self.paged = {}
        self.undoing = False
        self.released = Counter()
        self.locks = 0
        super().__init__(image, rows)
        require(self.pointer(0x8624380+4*8) == 0, "stand already carries the destructor")
        self.complete_tables()
        for site in (LOCK, UNLOCK):
            self.page(site & ~4095)
            self.vm.hook_add(UC_HOOK_CODE, self.lock, begin=site, end=site)
        self.page(FORGET_MODEL & ~4095)
        self.vm.hook_add(UC_HOOK_CODE, self.forget_model, begin=FORGET_MODEL, end=FORGET_MODEL)
        self.forgotten = []
        self.page(MAIN_POINTER & ~4095)
        self.page(THREAD_ID_IMPORT & ~4095)
        self.vm.mem_write(MAIN_POINTER, struct.pack("<Q", MAIN))
        self.vm.mem_write(MAIN+0x18, struct.pack("<I", 1))
        self.vm.mem_write(THREAD_ID_IMPORT, struct.pack("<Q", THREAD_ID))
        self.vm.hook_add(UC_HOOK_CODE, self.thread, begin=THREAD_ID, end=THREAD_ID)
        # A write into anything the undone life does not own is a defect.
        self.foreign = []
        self.vm.hook_add(UC_HOOK_MEM_WRITE, self.watch, begin=0x11000, end=0x4FFFF)

    # -- memory of the executable -------------------------------------------
    def section(self, address):
        return next((s for s in self.image.sections
                     if s.VirtualAddress <= address < s.VirtualAddress+max(s.Misc_VirtualSize, 1)), None)

    def content(self, page):
        section = self.section(page)
        data = bytearray(self.image.get_data(page, 4096).ljust(4096, b"\0"))
        if not section.Characteristics & EXECUTE:
            base, size = self.image.OPTIONAL_HEADER.ImageBase, self.image.OPTIONAL_HEADER.SizeOfImage
            for at in range(0, 4096, 8):
                value, = struct.unpack_from("<Q", data, at)
                if base <= value < base+size:
                    struct.pack_into("<Q", data, at, value-base)
        return bytes(data)

    def page(self, page):
        if not any(a <= page <= b for a, b, _ in self.vm.mem_regions()):
            self.vm.mem_map(page, 4096)
            self.vm.mem_write(page, self.content(page))

    def complete_tables(self):
        """The older stands wrote single slots. Fill the rest of read-only pages."""
        for first, last, _ in list(self.vm.mem_regions()):
            for page in range(first, last, 4096):
                section = self.section(page)
                if not section or section.Characteristics & (EXECUTE | WRITE):
                    continue
                here, there = bytes(self.vm.mem_read(page, 4096)), self.content(page)
                raw = self.image.get_data(page, 4096).ljust(4096, bytes(1))
                for at in range(0, 4096, 8):
                    # Empty, already relocated, or the page as it lies in the file.
                    a = here[at:at+8]
                    require(not any(a) or a in (there[at:at+8], raw[at:at+8]),
                            ("stand table differs", hex(page+at)))
                self.vm.mem_write(page, there)

    def invalid(self, vm, access, address, size, value, data):
        page = address & ~4095
        section = self.section(address)
        if not self.undoing or not section:
            return super().invalid(vm, access, address, size, value, data)
        self.page(page)
        self.paged[page] = (section.Name.rstrip(b"\0").decode(), vm.reg_read(UC_X86_REG_RIP))
        return True

    # -- services -----------------------------------------------------------
    def finish(self, vm):
        rsp = vm.reg_read(UC_X86_REG_RSP)
        vm.reg_write(UC_X86_REG_RSP, rsp+8)
        vm.reg_write(UC_X86_REG_RIP, self.pointer(rsp))

    def lock(self, vm, pc, size, data):
        self.locks += 1 if pc == LOCK else -1
        require(0 <= self.locks <= 8, "unbalanced lock")
        self.finish(vm)

    def thread(self, vm, pc, size, data):
        vm.reg_write(UC_X86_REG_RAX, 1)
        self.finish(vm)

    def forget_model(self, vm, pc, size, data):
        self.forgotten.append(vm.reg_read(UC_X86_REG_RDX))
        self.finish(vm)

    def external(self, vm, pc, size, data):
        if pc == ALLOC:
            require(not self.undoing, "allocation while undoing")
            self.owner_of[self.heap] = self.actor
        super().external(vm, pc, size, data)

    def free(self, vm, pc, size, data):
        if not self.undoing:
            return super().free(vm, pc, size, data)
        ptr, length = vm.reg_read(UC_X86_REG_RCX), vm.reg_read(UC_X86_REG_RDX)
        if ptr == self.actor:
            require(length == BODY and not self.released[ptr], ("body release", hex(length)))
        else:
            require(self.allocations.get(ptr) == length and self.owner_of[ptr] == self.actor,
                    ("foreign, repeated or resized release", hex(ptr), length))
            del self.allocations[ptr]
        self.released[ptr] += 1
        vm.mem_write(ptr, bytes([DEAD])*length)
        self.finish(vm)

    def watch(self, vm, access, address, size, value, data):
        if not self.undoing or 0x14000 <= address < 0x30000:
            return  # map nodes, stack, thread and handler of the stand
        own = [(self.actor, BODY)]+[(p, n) for p, n in self.allocations.items()
                                    if self.owner_of[p] == self.actor]
        if not any(p <= address and address+size <= p+n for p, n in own):
            self.foreign.append((hex(address), hex(vm.reg_read(UC_X86_REG_RIP))))

    # -- lives --------------------------------------------------------------
    def owned(self, i):
        return {p: n for p, n in self.allocations.items() if self.owner_of[p] == self.bodies[i]}

    def picture(self, i):
        """Every byte that belongs to one life: body, base and its blocks."""
        blocks = {self.bodies[i]: BODY, self.bases[i]: 0x200, **self.owned(i)}
        return {p: bytes(self.vm.mem_read(p, n)) for p, n in blocks.items()}

    def native(self, routine, *args):
        vm = self.vm
        vm.mem_write(STACK, struct.pack("<Q", STOP))
        for reg, value in zip((UC_X86_REG_RSP, UC_X86_REG_RCX, UC_X86_REG_RDX), (STACK, *args)):
            vm.reg_write(reg, value)
        vm.ctl_flush_tb()
        vm.emu_start(routine, STOP, count=200000)
        require(vm.reg_read(UC_X86_REG_RIP) == STOP and vm.reg_read(UC_X86_REG_RSP) == STACK+8,
                ("incomplete call", hex(routine), hex(vm.reg_read(UC_X86_REG_RIP))))
        return vm.reg_read(UC_X86_REG_RAX)

    def undo(self, i):
        self.select(i)
        self.released.clear()
        self.foreign.clear()
        self.forgotten.clear()
        before = self.owned(i)
        base = bytes(self.vm.mem_read(self.bases[i], 0x200))
        self.undoing = True
        try:
            self.native(SET_TEMPORARY, self.actor)
            require(self.number(self.actor+12) & 0x4000 and not self.lookup(self.form_key),
                    "temporary form still public")
            self.native(DELETE, self.actor, 1)
        finally:
            self.undoing = False
        require(self.released == Counter([self.actor, *before]), ("not every block once", self.released, before))
        require(set(self.forgotten) <= {self.actor}, ("another model forgotten", self.forgotten))
        require(not self.owned(i) and not self.locks, "leak or open lock")
        require(not self.foreign, ("write outside the undone life", self.foreign[:4]))
        require(bytes(self.vm.mem_read(self.bases[i], 0x200)) == base, "personal base touched")
        return len(before)

    def mapped(self, key):
        node = self.pointer(BUCKETS+(key % 7)*8)
        while node:
            if self.number(node+8) == key:
                return self.pointer(node+16)
            node = self.pointer(node)
        return 0

    def finish_reference(self):
        """256 expected an empty world. Here only the new life must be unknown to it."""
        vm = self.vm
        vm.emu_start(AFTER_CLEAR, ACTOR_RETURN, count=1500)
        registers = vm.context_save()
        # No guest call here: it would run over the stack of the suspended constructor.
        hidden = self.actor not in members_if_any(self) and not self.mapped(self.form_key)
        require(vm.reg_read(UC_X86_REG_RIP) == ACTOR_RETURN and hidden and self.pointer(self.actor+0x138) and
                self.pointer(self.actor+0x50) == self.template, "private state")
        scratch = 0x1A008
        for key, amount in self.changes:
            vm.mem_write(scratch, struct.pack("<Q", STOP))
            for reg, value in ((UC_X86_REG_RSP, scratch), (UC_X86_REG_RCX, self.actor+0x200),
                               (UC_X86_REG_RDX, key),
                               (UC_X86_REG_XMM2, int.from_bytes(struct.pack("<f", amount), "little"))):
                vm.reg_write(reg, value)
            vm.emu_start(SET, STOP, count=1500)
            require(vm.reg_read(UC_X86_REG_RIP) == STOP and vm.reg_read(UC_X86_REG_RSP) == scratch+8,
                    "setter completion")
            self.writes += 1
        vm.context_restore(registers)
        vm.emu_start(ACTOR_RETURN, STOP, count=1500)

    def bear(self, i, dirty):
        """The same constructor path again in reused memory, beside the neighbor."""
        self.select(i)
        self.vm.mem_write(self.actor, bytes([DEAD if dirty else 0])*BODY)
        # 244 compares what the constructor finds in the 32 bytes it clears itself.
        self.vm.mem_write(self.actor+0x50, bytes(32))
        self.keys[i] = self.number(CURSOR)
        self.select(i)
        species, flags, level, _, plan = self.rows[i]
        for seen in (self.deferred, self.first_clear, self.head, self.first_map, self.visible):
            seen.clear()
        self.changes = plan[1]
        self.writes = 0
        self.defer = True
        require(self.put(plan[0]), "input")
        self.vm.ctl_flush_tb()
        require(self.construct(CREATURE, species, flags, level), "constructor")
        require(self.writes == len(self.changes) and not self.first_map, "early registration")
        self.defer = False


def ask(worker, *args):
    print(*args, file=worker.stdin, flush=True)
    reply = worker.stdout.readline().strip()
    require(reply, "registration process stopped")
    return reply


class Link:
    """The adapter of one attempt. Its body record is cleared before the call."""

    def __init__(self, worker, world, slot, number=1):
        self.worker, self.world, self.i = worker, world, slot
        self.key, self.actor = world.keys[slot], world.bodies[slot]
        self.owner = (71, slot+1, number, self.key)
        self.binding = self.owner
        self.body = "Y"
        require(ask(worker, "start", *self.owner) == "started", "begin")

    def snapshot(self):
        w = self.world
        if self.body != "Y":
            return (*self.owner, self.body, "?", "?")
        if w.number(self.actor+16) != self.binding[3] or w.pointer(self.actor+0x50) != w.bases[self.i]:
            return (*self.binding, "X", "?", "?")
        forms = w.lookup(self.key)
        count = members_if_any(w).count(self.actor)
        return (*self.binding, "Y", "N" if not forms else "Y" if forms == self.actor else "X",
                "N" if not count else "Y" if count == 1 else "X")

    def advance(self, expected, *, cancel=False, settled=True, suppress=False):
        w, neighbor = self.world, 1-self.i
        kept, before = w.picture(neighbor), self.snapshot()
        reply = ask(self.worker, "see", *before, int(settled), int(cancel))
        require(reply == expected, (reply, expected, before))
        if not suppress and reply in ("insert", "add", "destroy"):
            require(self.snapshot() == before and before[:4] == self.owner, "ownership changed")
            w.verify(self.i)
            if reply == "insert":
                w.call(INSERT, FORMS, self.key, self.actor)
            elif reply == "add":
                add(w, self.actor)
            else:
                self.body = "N"
                w.undo(self.i)
        if reply == "registered":
            require(before[-2:] == ("Y", "Y"), "registration mismatch")
        # An added process node links to the neighbor's node, never into it.
        require(w.picture(neighbor) == kept, "neighbor changed")
        w.verify(neighbor)
        require(w.lookup(w.keys[neighbor]) == w.bodies[neighbor] and
                members_if_any(w).count(w.bodies[neighbor]) == 1, "neighbor registration")


where = []


def cases(worker, image, rows):
    done = 0
    for i in (0, 1):
        for name in ("before", "map", "no-insert", "no-add", "no-destroy", "lost-reply",
                     "stale", "number-reused", "again", "again-dirty", "too-late", "collision", "duplicate"):
            where[:] = [name, i]
            w = World(image, rows)
            w.transfer(1-i)
            link = Link(worker, w, i)
            blocks = len(w.owned(i))
            require(blocks >= 2, "nothing to release")
            if name == "collision":
                foreign = 0x42000
                w.vm.mem_map(foreign, 4096)
                w.form(foreign, link.key)
                w.call(INSERT, FORMS, link.key, foreign)
                link.advance("hold", cancel=True)
                require(w.lookup(link.key) == foreign and len(w.owned(i)) == blocks, "foreign owner")
                done += 1
                continue
            if name == "no-insert":
                link.advance("insert", suppress=True)
                link.advance("hold", settled=False)
            if name != "before":
                link.advance("insert")
            if name in ("too-late", "duplicate"):
                link.advance("add")
                if name == "duplicate":
                    add(w, link.actor)
                    for cancel in (False, True):
                        link.advance("hold", cancel=cancel)
                    require(members_if_any(w).count(link.actor) == 2, "masked duplicate")
                else:
                    link.advance("registered", cancel=True)
                    link.advance("registered", cancel=True)
                    require(len(w.live) == 2 and w.lookup(link.key) == link.actor, "life lost")
                    w.verify(i)
                done += 1
                continue
            if name == "stale":
                for other in ((71, i+1, 2, link.key), (71, 42, 1, link.key), (72, i+1, 1, link.key)):
                    link.binding = other
                    link.advance("hold", cancel=True)
                link.binding = link.owner
                require(w.lookup(link.key) == link.actor, "stale cancellation")
                link.advance("add")
                link.advance("registered")
                done += 1
                continue
            if name == "no-add":
                link.advance("add", suppress=True)
                link.advance("hold", settled=False, cancel=True)
            if name == "no-destroy":
                link.advance("destroy", cancel=True, suppress=True)
                link.advance("hold", settled=False)
                require(len(w.owned(i)) == blocks and w.lookup(link.key) == link.actor, "half undone")
            link.advance("destroy", cancel=True)
            if name == "lost-reply":
                link.advance("hold", settled=False)
            link.advance("destroyed")
            link.advance("destroyed", cancel=True)
            require(not w.lookup(link.key) and len(w.live) == 1 and
                    members_if_any(w) == [w.bodies[1-i]], "residue in a registry")
            if name == "number-reused":
                foreign = 0x42000
                w.vm.mem_map(foreign, 4096)
                w.form(foreign, link.key)
                w.call(INSERT, FORMS, link.key, foreign)
                link.advance("destroyed", cancel=True)
                require(w.lookup(link.key) == foreign, "removed a new owner")
            if name.startswith("again"):
                w.bear(i, name.endswith("dirty"))
                require(len(w.owned(i)) == blocks, "second birth differs")
                second = Link(worker, w, i, 2)
                for step in ("insert", "add", "registered", "registered"):
                    second.advance(step)
                require(len(w.live) == 2 and sorted(members_if_any(w)) == sorted(w.bodies), "not exactly one each")
                w.verify(i)
            done += 1
    globals_read = sorted(p for p, (s, _) in w.paged.items() if s == ".data")
    print("PASS", done, "undo and retry cases, both orders", hex(rows[0][0]), "blocks per life", blocks,
          "extra data pages", [hex(p) for p in globals_read])


def controls(image, rows):
    """The stand must see each defect it exists for."""
    def fails(label, action):
        w = World(image, rows)
        w.transfer(1)
        w.call(INSERT, FORMS, w.keys[0], w.bodies[0])
        try:
            action(w)
        except (ValueError, InterruptedError) as error:
            print("RED", label, "->", error.args[0] if len(error.args) == 1 else error.args)
            return
        raise ValueError("defect not seen: "+label)

    def forgotten(w):
        w.call(CLEAN, w.bodies[0])
        require(not w.owned(0), "leak after withdrawing the entry only (the former step)")

    def twice(w):
        w.undo(0)
        w.undo(0)

    def late(w):
        # SetTemporary after the number went to somebody else.
        w.call(CLEAN, w.bodies[0])
        w.vm.mem_map(0x42000, 4096)
        w.form(0x42000, w.keys[0])
        w.call(INSERT, FORMS, w.keys[0], 0x42000)
        w.undo(0)
        require(w.lookup(w.keys[0]) == 0x42000, "late undo removed the new owner")

    def shared(w):
        w.owner_of = {p: (w.bodies[1] if n == 0x108 else o) for (p, o), n in
                      zip(w.owner_of.items(), (w.allocations.get(p) for p in w.owner_of))}
        w.undo(0)

    for label, action in (("forgotten", forgotten), ("twice", twice), ("late", late), ("foreign block", shared)):
        fails(label, action)


if __name__ == "__main__":
    with EXE.open("rb") as f:
        require(file_digest(f, "sha256").hexdigest() == DIGEST, "image")
    with pefile.PE(str(EXE), fast_load=True) as image:
        verify_layout(image)
        rows = run(image)
        exe = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/".work/creatures/registry.exe"
        with subprocess.Popen([str(exe), "--pipe"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
            deadline = Timer(50, proc.kill)
            deadline.start()
            try:
                controls(image, rows[:2])
                cases(proc, image, rows[:2])
                cases(proc, image, rows[-2:])
                proc.stdin.close()
                require(proc.wait(timeout=5) == 0, "registration exit")
            except Exception:
                print("FAIL in case", where)
                raise
            finally:
                deadline.cancel()
                deadline.join()
                if proc.poll() is None:
                    proc.kill()
