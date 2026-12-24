"""Other bytes in files of the installed game for one run, and the old ones back, each compared. Import it, or after a run that broke off: komp_swap.py back <folder>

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


@contextmanager
def swapped(files, folder):
    folder = Path(folder)
    assert not session.running(), "a game is open"
    assert not folder.exists(), f"an earlier run has not been brought back: komp_swap.py back {folder}"
    folder.mkdir(parents=True)
    old = {Path(p): Path(p).read_bytes() for p in files}
    for n, body in enumerate(old.values()):
        (folder / str(n)).write_bytes(body)
    (folder / "note.json").write_text(json.dumps([{"path": str(p), "old": sha(b), "new": sha(files[f])} for (p, b), f in zip(old.items(), files)], indent=1), "utf8")
    try:
        for path, body in files.items():
            Path(path).write_bytes(body)
        yield
    finally:
        back(folder)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "back":
        raise SystemExit(__doc__)
    back(sys.argv[2])
