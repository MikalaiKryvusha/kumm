"""Temporary stand files, never a pack update. [NOT-TESTED] in a live game.

The private directory and the game are on the same volume. A hard link made
with exclusive creation lets a later process prove which file it may retire.
No paths are taken from a saved receipt. Interrupted runs keep their evidence.
"""
import json
import os
from pathlib import Path
import re
import subprocess

from komp_restore import claim, digest, idle, put, require


def check_lease(who):
    p = subprocess.run(["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs", "status"],
                       capture_output=True, text=True, encoding="utf8", timeout=15)
    require(p.returncode == 3 and p.stdout.startswith("BUSY " + who + " "), "Wrong stand lease")


def run_path(root, run):
    require(re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_-]*", run), "Invalid trial name")
    path = root / run
    require(not path.is_symlink() and not path.is_junction(), "Redirected run")
    return path


class Trial:
    def __init__(self, folder, who, paths, order=None):
        self.folder = folder
        self.who = who
        self.paths = tuple(paths)
        self.order = order
        self.receipt = folder / "files.json"
        self.pending = folder / "cleanup.json"
        self.staged = folder / "staged.json"  # absent while the receipt is there: the staging broke off
        require(len(self.paths) == len({p.name.lower() for p in paths}), "Ambiguous filenames")

    def check(self, closed=True):
        check_lease(self.who)
        if closed:
            idle()
        require(not self.folder.is_symlink() and not self.folder.is_junction(), "Redirected trial")
        for path in (*self.paths, self.order):
            if path is not None:
                require(path.resolve() == path.absolute() and not path.is_symlink(), "Redirected target")

    def stage(self, contents, replacement=None):
        self.check()
        require(set(contents) == set(self.paths) and (replacement is None) == (self.order is None),
                "Incomplete trial")
        require(not any(os.path.lexists(p) for p in self.paths), "Existing plugin or log")
        self.folder.mkdir(parents=True, exist_ok=False)
        for target, body in contents.items():
            claim(self.folder / target.name, body)
        pins = {p.name: digest(self.folder / p.name) for p in self.paths if p.suffix != ".log"}
        if self.order is not None:
            claim(self.folder / "before", self.order.read_bytes())
            claim(self.folder / "after", replacement)
            pins.update({n: digest(self.folder / n) for n in ("before", "after")})
        record = dict(owner=self.who, paths=[str(p) for p in self.paths], pins=pins)
        claim(self.receipt, json.dumps(record).encode())
        self.check()
        try:
            for path in self.paths:
                path.hardlink_to(self.folder / path.name)
            if self.order is not None:
                require(digest(self.order) == pins["before"], "Load order changed before staging")
                put(replacement, self.order)
            claim(self.staged, self.receipt.read_bytes())
        except BaseException:
            # Never remove the other writer's file on a late name collision.
            self.check()
            # The load order first: it must never name a plugin that is gone.
            if self.order is not None and digest(self.order) == pins["after"]:
                put(self.folder / "before", self.order, rollback=True)
            for path in self.paths:
                if path.is_file() and path.samefile(self.folder / path.name):
                    path.unlink()
            raise

    def validate(self, closed=True, resuming=False):
        self.check(closed)
        require(self.receipt.is_file() and not self.receipt.is_symlink(), "Missing trial receipt")
        record = json.loads(self.receipt.read_bytes())
        if resuming:
            require(self.pending.is_file() and not self.pending.is_symlink()
                    and self.pending.read_bytes() == self.receipt.read_bytes(), "Unconfirmed cleanup")
        require(record["owner"] == self.who and record["paths"] == [str(p) for p in self.paths],
                "Different trial")
        pins = record["pins"]
        # A process that died while staging leaves some files out, and either load order.
        partial = resuming or not os.path.lexists(self.staged)
        for path in self.paths:
            stage = self.folder / path.name
            if partial and not os.path.lexists(path):
                continue
            require(not stage.is_symlink() and path.is_file() and path.samefile(stage),
                    "Unowned or replaced file " + path.name)
            if path.suffix != ".log":
                require(digest(stage) == pins[path.name], "Changed trial file " + path.name)
        if self.order is not None:
            allowed = (pins["before"], pins["after"]) if partial else (pins["after"],)
            require(all(digest(self.folder / n) == pins[n] for n in ("before", "after"))
                    and digest(self.order) in allowed, "Changed load order or backup")

    def ready(self):
        """Everything is in. No game starts with half a stand."""
        require(self.staged.is_file() and not self.staged.is_symlink() and
                not os.path.lexists(self.pending) and self.receipt.is_file()
                and self.staged.read_bytes() == self.receipt.read_bytes(),
                "The staging broke off, take it back first")
        self.validate()

    def retire(self, logs=None):
        retry = self.pending.exists()
        self.validate(resuming=retry)
        if logs is not None and not retry:
            logs.mkdir(exist_ok=True, parents=True)
            for path in self.paths:
                if path.suffix == ".log" and os.path.lexists(path):
                    dest = logs / path.name
                    if not dest.exists():
                        claim(dest, path.read_bytes())
                    require(not dest.is_symlink() and digest(dest) == digest(path), "Log collision")
        if not retry:
            self.validate()
            claim(self.pending, self.receipt.read_bytes())
        if self.order is not None and digest(self.order) != digest(self.folder / "before"):
            # A put that failed can leave its folder with the fixed name behind. The way back takes a name of its own.
            put(self.folder / "before", self.order, rollback=True)
        for path in self.paths:
            if not os.path.lexists(path) and (retry or not os.path.lexists(self.staged)):
                continue
            require(not path.is_symlink() and path.samefile(self.folder / path.name), "Replaced during cleanup")
            path.unlink()
        self.receipt.rename(self.folder / "retired.json")


def plugins(root, run, who, directory, names):
    path = run_path(root, run)
    targets = [directory / (name + suffix) for name in names for suffix in (".dll", ".log")]
    return Trial(path.with_name(run + ".plugins"), who, targets)


def start_plugins(session, root, run, who, directory, names, folders, saves):
    trial = plugins(root, run, who, directory, names)
    path = run_path(root, run)
    require(not path.exists(), "Used run name")
    contents = {}
    for name, folder in zip(names, folders, strict=True):
        dll = directory / (name + ".dll")
        contents[dll] = (Path(folder) / dll.name).read_bytes()
        contents[dll.with_suffix(".log")] = b""
    trial.stage(contents)
    try:
        session.start(path, who, saves)
    except BaseException:
        # Refused before its folder was made: no game ran, no saves to verify, and stop() would wait for them for ever.
        if not os.path.lexists(path):
            trial.retire()
        raise


def start_bare(session, root, run, who, directory, names, saves):
    """Reserve a distinct run for the second staff control without either DLL."""
    path = run_path(root, run)
    trial = plugins(root, run, who, directory, names)
    trial.check()
    require(not path.exists() and not any(os.path.lexists(p) for p in trial.paths),
            "Expected a new bare run")
    Trial(trial.folder, who, ()).stage({})
    session.start(path, who, saves)


def stop_plugins(session, root, run, who, directory, names, *, bare=False, log_subdir=""):
    path = run_path(root, run)
    trial = plugins(root, run, who, directory, names)
    if bare:
        trial.check(closed=False)
        require(not any(os.path.lexists(p) for p in trial.paths), "Expected a bare run")
        trial = Trial(trial.folder, who, ())
    if not trial.pending.exists():
        trial.validate(closed=False)
        # Without the run's own folder the game was never started with these files.
        if os.path.lexists(path):
            session.stop(path)
    trial.retire(path / log_subdir if not bare and path.is_dir() else None)
