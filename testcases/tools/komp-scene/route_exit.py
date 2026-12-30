"""Operator-only System exit. Stop at each frame and require separate explicit approvals."""

import argparse
import json
from pathlib import Path
import sys
import time
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
from route_stand import Stand, digest, need, pre

PAGE = "menu44_page.webp"
QUESTION = "menu44_confirm.webp"
PHASES = {"page": (0, 3), "question": (3, 5), "exit": (5, 6),
          "review-page": (3, 3), "review-question": (5, 5)}


def frame(folder, name, op):
    """Match the original WebP to its producing operation without converting it."""
    path = folder / name
    need(path.resolve(strict=True) == path and path.is_file(), "indirect frame")
    stamp = path.stat().st_mtime_ns
    base = folder / f"op{op:03}"
    need(base.with_suffix(".intent").stat().st_mtime_ns <= stamp <= base.with_suffix(".out").stat().st_mtime_ns,
         "frame outside operation")
    raw = path.read_bytes()
    need(len(raw) > 10000 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"
         and raw[12:16] in (b"VP8 ", b"VP8L", b"VP8X") and int.from_bytes(raw[4:8], "little") == len(raw)-8
         and path.stat().st_mtime_ns == stamp, "incomplete or changing frame")
    return digest(raw)


def reviews(folder, start, rows, prefix, recipe, receipt):
    """Bind each operator decision to its image, run, history and exact menu response."""
    result = {}
    evidence = [recipe, receipt, prefix, start]
    for size, name, key in ((3, PAGE, "page"), (5, QUESTION, "question")):
        if len(rows) >= size:
            image = frame(folder, name, start + size - 1)
            evidence.extend([image, rows[:size]])
            result[key] = digest(json.dumps(evidence, sort_keys=True, allow_nan=False).encode())
        else:
            need(not (folder / name).exists(), "unexpected prior frame")
    return result


def approvals(args):
    has_page = args.phase in ("question", "exit")
    terminal = args.phase == "exit"
    need((args.approve_page is not None) == has_page, "page approval missing or premature")
    if has_page:
        pre.pin(args.approve_page)
    for value in (args.approve_question, args.approve_dialog, args.approve_review):
        need((value is not None) == terminal, "terminal approval missing or premature")
    if terminal:
        pre.pin(args.approve_question)
        need(args.approve_review == args.start + 4 and args.approve_dialog, "wrong review or empty dialog")


def run(stand, args):
    approvals(args)
    start = args.start
    need(1 <= start <= 395, "menu slot range")
    begin, stop = PHASES[args.phase]
    folder, files = stand.bound(args.copies, args.sha)
    api = stand.post.clients(stand.lang, stand.voice, args.sha)
    archive = stand.archive
    who = api.o.identity(archive, args.pid, args.started, args.boot, time.time())
    api.guard(archive, who, start, start + begin)
    api.o.entry(archive)
    prior, prefix = stand.post.history(archive, who, start, start + begin)
    need(len(prior) == begin, "unexpected earlier steps")

    def snapshot(k):
        api.guard(archive, who, start, start + k)
        rows, pin = stand.post.history(archive, who, start, start + k)
        need(pin == prefix and len(rows) == k and rows[:begin] == prior, "changed menu history")
        api.prefix(who, start, rows)
        proof = reviews(archive, start, rows, prefix, stand.recipe, args.sha)
        if args.approve_page is not None:
            need(args.approve_page == proof["page"], "different page or session")
        if args.phase == "exit":
            need(args.approve_question == proof["question"] and args.approve_dialog == rows[-1][-1],
                 "different warning or dialog")
        return rows, proof

    def verified(path, actor):
        need(path == archive and actor == who and
             api.o.identity(path, args.pid, args.started, args.boot, time.time()) == who, "changed actor")
        need(all((folder/key).read_bytes() == value for key, value in files.items()), "changed stand")
        need(all(digest((args.copies/name).read_bytes()) == args.sha for name in
                 ("installation.json", "installation.copy.json")), "changed copies")
        api.o.entry(path)
        # Recheck operator evidence at the original publisher's last verification.
        if args.approve_page is not None:
            snapshot(k)

    rows, proof = snapshot(begin)
    for k in range(begin, stop):
        job = SimpleNamespace(**vars(args), op=api.ORDER[k], index=start+k, history_sha=prefix)
        api.next_args(who, start, job.index, job.op, rows, job.approve_review, job.approve_dialog)
        # The existing one-shot publisher owns intent, journal, operator identity and terminal checks.
        api.operate(job, verified)
        if k == 5:
            return dict(state="submitted", review=args.approve_review)
        rows, proof = snapshot(k + 1)

    if stop == 3:
        return dict(state="review-page", frame=str(archive/PAGE), page=proof["page"])
    return dict(state="review-question", frame=str(archive/QUESTION), review=start+4,
                dialog=rows[-1][-1], **proof)


def parse(argv=None):
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("phase", choices=PHASES)
    cli.add_argument("run")
    cli.add_argument("lang", choices=("ru", "en"))
    cli.add_argument("boot")
    cli.add_argument("pid", type=int)
    cli.add_argument("started")
    cli.add_argument("start", type=int, help="first menu slot, unchanged for all phases")
    cli.add_argument("--copies", type=Path, required=True)
    cli.add_argument("--sha", required=True)
    cli.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    cli.add_argument("--catalog-sha")
    cli.add_argument("--approve-page")
    cli.add_argument("--approve-question")
    cli.add_argument("--approve-review", type=int)
    cli.add_argument("--approve-dialog")
    return cli.parse_args(argv)


if __name__ == "__main__":
    a = parse()
    try:
        result = run(Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha), a)
        print(json.dumps(result, ensure_ascii=False))
    except (ValueError, AssertionError, RuntimeError, TypeError, KeyError, OSError) as exc:
        sys.exit("HOLD, do not replay: " + str(exc))
