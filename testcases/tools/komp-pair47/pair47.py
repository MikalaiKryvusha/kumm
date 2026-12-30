"""Offline controller. No transport to a game, no filesystem output."""
import argparse
import json
from pathlib import Path
import sys
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import replay
from replay import HERE, decode, need
from routes import Pair, binding, site


def prepare(archive, build):
    speed = replay.sources(archive)
    index, expected = replay.profile(archive, build)
    zips = replay.settings(archive, build, expected)
    replay.single(archive, build, expected)
    replay.paired(archive, build, expected, speed)
    return binding(build, zips, index)


def send(row):
    print(json.dumps(row, ensure_ascii=False, allow_nan=False), flush=True)


def drive(expected, lines, publish=send):
    """Consume one complete observation at a time from the two-client test adapter."""
    events = iter(lines)
    header = decode(next(events, "{}"))
    pair = Pair(expected, header["guard"], header["workers"])
    for role in "AB":
        publish(pair.advance(role, header["at_ns"]))
    for line in events:
        event = decode(line)
        if "exits" in event:
            need(pair.done == {"A","B"}, "unfinished routes")
            verdict = pair.exits(event["exits"], idle=event["idle"])
            need(next(events, None) is None, "events after exit")
            publish({"offline":verdict})
            return
        if "role" not in event:
            pair.check_deadlines(event["at_ns"])
            continue
        request = pair.advance(event["role"], event["at_ns"], event["reply"])
        if request:
            publish(request)
    raise ValueError("unconfirmed reply or exits at EOF")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, default=HERE/"d19.json")
    parser.add_argument("--events", action="store_true", help="consume test adapter JSONL from stdin")
    args = parser.parse_args()
    need(sys.flags.dont_write_bytecode and __debug__, "use python -B without optimization")
    build = decode(args.build.read_bytes())
    common = prepare(replay.Archive(Path(".work")), build)
    if args.events:
        drive(common, sys.stdin)
    else:
        send(dict(status="PLAN_ONLY", binding=common,
                  sites={role:site(role,common["index"]) for role in "AB"}))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
        sys.exit("HOLD "+str(exc))
