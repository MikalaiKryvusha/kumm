"""Other bytes in files of the installed game for one run, and the old ones back, each compared.

  komp_swap.py put <folder> <game folder> <file> ...   for several commands in a row: each file goes to where one of the same name stands in the game folder already
  komp_swap.py back <folder>                           afterwards, and after a run that broke off

  with swapped({path: bytes, ...}, folder):   the originals wait in the folder with a note of their digests, the note comes first. At the end every original
                                              is back and the folder is gone. A game that is still open keeps everything as it is, the folder says how to go on
  None instead of bytes takes a file away for the run. A path that does not exist yet is a file the run adds, it goes again at the end.

The caller holds the lock of the game and has it closed.
"""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import komp_session as session  # noqa: E402


def sha(body):
    # None stands for a file that is not there.
    return None if body is None else hashlib.sha256(body).hexdigest()


def read(path):
    return Path(path).read_bytes() if Path(path).exists() else None


def write(path, body):
    if body is None:
        Path(path).unlink(missing_ok=True)
    else:
        Path(path).write_bytes(body)


def back(folder):
    folder = Path(folder)
    note = json.loads((folder / "note.json").read_text("utf8"))
    assert not session.running(), f"the game is open, afterwards: komp_swap.py back {folder}"
    for n, row in enumerate(note):
        path, body = Path(row["path"]), None if row["old"] is None else path_body(folder / str(n), row["old"])
        now = sha(read(path))
        assert now in (row["old"], row["new"]), f"somebody else has changed {path}, its original waits in {folder / str(n)}"
        if now != row["old"]:
            write(path, body)
        assert sha(read(path)) == row["old"], f"not back: {path}"
    for n in range(len(note)):
        (folder / str(n)).unlink(missing_ok=note[n]["old"] is None)
    (folder / "note.json").unlink()
    folder.rmdir()
    print("PASS", len(note), "files of the game are as before", flush=True)


def path_body(path, digest):
    body = path.read_bytes()
    assert sha(body) == digest, f"the kept file is damaged: {path}"
    return body


def put(files, folder):
    folder = Path(folder)
    assert not session.running(), "a game is open"
    assert not folder.exists(), f"an earlier run has not been brought back: komp_swap.py back {folder}"
    old = {Path(p): read(p) for p in files}
    lost = [str(p) for (p, body), new in zip(old.items(), files.values()) if not p.parent.is_dir() or (body is None and new is None)]
    assert not lost, f"no such file to take away, or no folder for a new one: {lost}"
    folder.mkdir(parents=True)
    for n, body in enumerate(old.values()):
        if body is not None:
            (folder / str(n)).write_bytes(body)
    (folder / "note.json").write_text(json.dumps([{"path": str(p), "old": sha(b), "new": sha(files[f])} for (p, b), f in zip(old.items(), files)], indent=1), "utf8")
    for path, body in files.items():
        write(path, body)


@contextmanager
def swapped(files, folder):
    """A write that fails half way is brought back too, but never the leftovers of an earlier run."""
    assert not Path(folder).exists(), f"an earlier run has not been brought back: komp_swap.py back {folder}"
    try:
        put(files, folder)
        yield
    finally:
        if (Path(folder) / "note.json").exists():
            back(folder)


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "back" and len(rest) == 1:
        back(rest[0])
    elif step == "put" and len(rest) > 2:
        new = {}
        for file in map(Path, rest[2:]):
            there = [p for p in Path(rest[1]).rglob(file.name) if p.is_file()]
            assert len(there) == 1, f"{file.name} stands {len(there)} times in {rest[1]}"
            new[there[0]] = file.read_bytes()
        put(new, rest[0])
        print("PASS", len(new), "files of the game are the new ones, afterwards: komp_swap.py back", rest[0])
    else:
        raise SystemExit(__doc__)
