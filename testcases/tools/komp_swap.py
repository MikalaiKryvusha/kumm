"""Other bytes in files of the installed game for one run, and the old ones back, each compared.

  komp_swap.py put <folder> <game folder> <file> ...   for several commands in a row: each file goes to where one of the same name stands in the game folder already
  komp_swap.py back <folder>                           afterwards, and after a run that broke off

  with swapped({path: bytes, ...}, folder):   the originals wait in the folder with a note of their digests, the note comes first. At the end every original
                                              is back and the folder is gone. A game that is still open keeps everything as it is, the folder says how to go on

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
    return hashlib.sha256(body).hexdigest()


def back(folder):
    folder = Path(folder)
    note = json.loads((folder / "note.json").read_text("utf8"))
    assert not session.running(), f"the game is open, afterwards: komp_swap.py back {folder}"
    for n, row in enumerate(note):
        path, body = Path(row["path"]), path_body(folder / str(n), row["old"])
        now = sha(path.read_bytes())
        assert now in (row["old"], row["new"]), f"somebody else has changed {path}, its original waits in {folder / str(n)}"
        if now != row["old"]:
            path.write_bytes(body)
        assert sha(path.read_bytes()) == row["old"], f"not back: {path}"
    for n in range(len(note)):
        (folder / str(n)).unlink()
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
    folder.mkdir(parents=True)
    old = {Path(p): Path(p).read_bytes() for p in files}
    for n, body in enumerate(old.values()):
        (folder / str(n)).write_bytes(body)
    (folder / "note.json").write_text(json.dumps([{"path": str(p), "old": sha(b), "new": sha(files[f])} for (p, b), f in zip(old.items(), files)], indent=1), "utf8")
    for path, body in files.items():
        Path(path).write_bytes(body)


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
