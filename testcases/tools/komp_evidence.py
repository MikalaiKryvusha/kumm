"""Evidence by case and profile. Unscoped calls are for all-variant static checks only.

  komp_evidence.py status PACK [--profile full/ru/SynthVoiceRu]
  komp_evidence.py ask CASE PACK [--profile ...]
  komp_evidence.py pass CASE PACK REPORT NAME... [--profile ...]
  komp_evidence.py seen CASE WORDS... [--profile ...]

A visual case stays at look until reviewed. A missing catalog entry invalidates its pass.
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time

LEDGER = Path(__file__).resolve().parents[1]/"komp_evidence.json"


def key(case, profile):
    return case if profile is None else case + "@" + "/".join(profile)


def files(pack, names, profile=None):
    """Match only the bytes shipped in this profile. A static audit can cover every variant."""
    if not names or any(not n.strip() for n in names):
        raise ValueError("case requires file names")
    catalog = json.loads((Path(pack)/"catalog.json").read_bytes())
    artifacts = catalog["artifacts"]
    selected = list(artifacts.values())
    if profile:
        variants = catalog["profiles"] + catalog.get("voiceVariants", [])
        variant, = [v for v in variants if (v["id"], v["language"], v["voice"]) == tuple(profile)]
        selected = [artifacts[k] for k in variant["artifacts"]]
    found = {}
    for name in names:
        hits = {a["path"] + "|" + a["sha256"][:16]: a["sha256"] for a in selected if name.lower() in a["path"].lower()}
        if not hits:
            raise FileNotFoundError(f"no file of {pack} carries «{name}»")
        found.update(hits)
    return found


def digest(found):
    return hashlib.sha256("\n".join(sorted(found)).encode()).hexdigest()


def load(ledger=LEDGER):
    return json.loads(ledger.read_text("utf8")) if ledger.exists() else {}


@contextmanager
def transaction(ledger):
    """Serialize read-modify-publish. The OS releases the byte lock even on process death."""
    lock = ledger.with_suffix(".lock")
    if ledger.resolve() == LEDGER.resolve():
        lock = ledger.parents[1]/".work"/"komp_evidence.lock"
        lock.parent.mkdir(exist_ok=True)
    with lock.open("a+b") as guard:
        guard.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(guard.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(guard, fcntl.LOCK_EX)
        rows = load(ledger)
        yield rows
        data = json.dumps(dict(sorted(rows.items())), ensure_ascii=False, indent=1) + "\n"
        with tempfile.NamedTemporaryFile(dir=ledger.parent, prefix=ledger.name+".", delete=False) as tmp:
            path = Path(tmp.name)
            try:
                tmp.write(data.encode())
                tmp.flush()
                os.fsync(tmp.fileno())
            except BaseException:
                tmp.close()
                path.unlink(missing_ok=True)
                raise
        try:
            # A concurrent reader may still hold the previous file open on Windows.
            for attempt in range(50):
                try:
                    os.replace(path, ledger)
                    break
                except PermissionError:
                    if attempt == 49:
                        raise
                    time.sleep(.02)
        finally:
            path.unlink(missing_ok=True)


def state(case, pack, ledger=LEDGER, profile=None, names=None):
    row = load(ledger).get(key(case, profile))
    if not row:
        return "open", "never passed"
    if names and sorted(names) != sorted(row["names"]):
        return "changed", "case dependencies changed"
    try:
        now = files(pack, row["names"], profile)
    except FileNotFoundError as exc:
        return "changed", str(exc)
    if digest(now) != row["digest"]:
        paths = {k.split("|")[0].rsplit("/", 1)[-1] for k in set(row["files"]) ^ set(now)}
        return "changed", ", ".join(sorted(paths))
    if row.get("look") and not row.get("seen"):
        return "look", "nobody has looked at " + ", ".join(row["look"])
    return "holds", f"{row['report']}, {row['at']}, build {row['build']}"


def store(case, pack, report, names, ledger=LEDGER, look=(), profile=None):
    try:
        found = files(pack, names, profile)
    except FileNotFoundError as exc:
        raise ValueError(str(exc)) from exc
    row = dict(names=list(names), digest=digest(found), files=sorted(found), report=report,
               build=Path(pack).name, at=time.strftime("%Y-%m-%d %H:%M"))
    if profile:
        row.update(edition=profile[0], language=profile[1], voice=profile[2])
    if look:
        row["look"] = list(look)
    with transaction(ledger) as rows:
        rows[key(case, profile)] = row
    return row


def seen(case, words, ledger=LEDGER, profile=None):
    if len(words.split()) < 3:
        raise ValueError("say what is on the picture")
    with transaction(ledger) as rows:
        name = key(case, profile)
        if profile is None and "@" not in name:
            candidates = [k for k in rows if k.split("@")[0] == name]
            if len(candidates) != 1:
                raise ValueError("select the exact case and --profile")
            name = candidates[0]
        if not rows[name].get("look"):
            raise ValueError("no picture for this case")
        rows[name]["seen"] = f"{time.strftime('%Y-%m-%d %H:%M')} {words}"


def main(what, *rest, profile=None):
    if what == "status":
        for name, row in load().items():
            scope = (row["edition"], row["language"], row["voice"]) if "edition" in row else None
            if profile and profile != scope:
                continue
            how, words = state(name.split("@")[0], rest[0], profile=scope)
            print(f"{name:12} {how:8} {words}")
    elif what == "ask":
        how, words = state(rest[0], rest[1], profile=profile)
        print(key(rest[0], profile), how, words)
        raise SystemExit(3 if how == "holds" else 0)
    elif what == "seen":
        seen(rest[0], " ".join(rest[1:]), profile=profile)
        print(rest[0], "looked at")
    elif what == "pass":
        case, pack, report, *names = rest
        print(case, "stored,", len(store(case, pack, report, names, profile=profile)["files"]), "files")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("action", choices=("status", "ask", "pass", "seen"))
    cli.add_argument("words", nargs="+")
    cli.add_argument("--profile", type=lambda s: tuple(s.split("/")))
    args = cli.parse_args()
    if args.profile and len(args.profile) != 3:
        cli.error("use edition/language/voice")
    main(args.action, *args.words, profile=args.profile)
