"""Install the one-second Kill Slow Motion into the owner's Full RU test main.

Owner, 19 December 2026 19:22: the build he plays gets the one-second kill slowdown, and the same change ships in 0.5.0.
The body comes from OblivionRemastered/tools/pack050/kill_slow_motion.adapt, the transform the 0.5.0 step applies,
so the installed file and the release file are the same bytes. The swap itself is komp_install_swap.swap.
`--restore` swaps back to the 0.4.0 body (payload/<PIN>, still in the pack); other installs stay as they are.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, "D:/work/ai_sandbox/OblivionRemastered/tools/pack050")
import kill_slow_motion  # noqa: E402
import komp_install_swap as swap  # noqa: E402


def main(argv):
    if argv not in ([], ["--restore"]):
        raise SystemExit("usage: komp_kill_install.py [--restore]")
    old = swap.payload(kill_slow_motion.PIN)
    body = old if argv else kill_slow_motion.adapt(old)
    label = "Kill Slow Motion 0.4.0" if argv else "Kill Slow Motion one second"
    return 0 if swap.swap(kill_slow_motion.PATH, {"ru": body, "en": body}, label) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
