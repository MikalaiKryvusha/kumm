"""Wait for a specific protected fru1 prompt. Each independent decision publishes once."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_stand as stand
from route_stand import digest, need, pre

GATES = {"labels": ("labels_requested.json", "menu.webp", "labels_approved.json"),
         "dialog": ("dialog.txt", "choice.webp", "approved.txt")}
STOP = ("entry.failed", "desks.failed", "exit.txt", "verified.txt", "manual.checked", "active",
        "mspr_before.txt", "menu_exit.intent", "menu_exit.result")
SLOT = stand.desk.entry43.FRU_SLOT
SLOT_SHA = stand.desk.entry43.FRU_SHA


def present(path):
    return os.path.lexists(path)


def pending(folder, gate):
    request, _, approval = GATES[gate]
    need(not any(present(folder/name) for name in (*STOP, approval)), "spent or stopped load")
    if gate == "labels":
        need(not any(present(folder/name) for name in ("manual_1_open.txt", "dialog.txt", "approved.txt")),
             "past labels")
    return folder/request


def wait(folder, gate, seconds):
    """Wait only for the named file. No timer delay when the gate is already open."""
    need(math.isfinite(seconds) and 0 <= seconds <= 600, "invalid wait")
    deadline = time.monotonic() + seconds
    while True:
        path = pending(folder, gate)
        if path.is_file() and path.stat().st_size:
            return
        left = deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("no " + path.name)
        time.sleep(min(0.05, left))


def inspect(folder, gate, who, sha, lang, voice, now):
    """Replay only the exact prefix up to the requested decision."""
    request, image, _ = GATES[gate]
    pending(folder, gate)
    need(folder.resolve(strict=True) == folder and who["folder"] == str(folder) and
         who["files"] == 64 and who["originals"] == stand.desk.o.ORIGINALS and
         re.fullmatch("[0-9a-f]{16}", who["session"]), "wrong actor")
    new, load, question, _ = stand.stack.base.LANG[lang]
    evidence = []
    times = []

    def read(name):
        path = folder/name
        need(path.resolve(strict=True) == path and path.is_file(), "indirect input " + name)
        stat = path.stat()
        raw = path.read_bytes()
        need(raw and len(raw) == stat.st_size and path.stat().st_mtime_ns == stat.st_mtime_ns,
             "changing input " + name)
        evidence.append((name, stat.st_mtime_ns, digest(raw)))
        times.append(stat.st_mtime_ns)
        return raw

    def picture(name):
        raw = read(name)
        need(len(raw) > 10000 and raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"
             and int.from_bytes(raw[4:8], "little") == len(raw)-8, "incomplete frame")

    need(pre.decode(read("channel-identity.json")) == who, "new process")
    picture("menu.webp")
    observed = read("manual_0_review.txt").decode()
    labels = read("labels_requested.json")
    expected = dict(boot=who["session"], receipt=sha, voice=voice, slot_sha=SLOT_SHA,
                    slot=SLOT, observed=observed)
    need(labels == json.dumps(expected, ensure_ascii=False, sort_keys=True).encode(), "different title review")
    head, nonce, event, culture, left, right = observed.split("|")
    need(head == "OK F38" and event == "labels" and re.fullmatch("[0-9a-f]{32}", nonce)
         and re.fullmatch("[A-Za-z0-9_-]+", culture), "wrong title response")
    menus = set()
    for line, role, label in ((left, "load", load), (right, "new", new)):
        path, caption = line.split("\t")
        owner = re.fullmatch(r"\S+ (.+\.WBP_LegacyMenu_Main_C_\d+)\..+\.main_" + role + r"_wrapper\..+", path)
        need(owner and path.isprintable() and caption == label, "wrong visible title labels")
        menus.add(owner[1])
    need(len(menus) == 1, "mixed title menus")
    offered = labels
    summary = [load, new]
    names = {"manual_0_review.txt"}
    if gate == "dialog":
        need(read("labels_approved.json") == labels, "unapproved title")
        prefix = "OK F38|" + nonce + "|"
        index = 1

        def step(action, value):
            nonlocal index
            name = f"manual_{index}_{action}.txt"
            need(read(name).decode() == prefix + value, "wrong step " + name)
            names.add(name)
            index += 1

        step("open", "opened")
        for j in range(17):
            group = "expand" if j else "open"
            row = read(f"list_{group}_{j}.txt").decode()
            found = re.fullmatch(r"OK headers [1-9]\d* exact slots ([01])", row)
            need(found, "ambiguous group")
            if found[1] == "1":
                break
            step("peek", "header|Криник")
            step("expand", "expanded")
        else:
            raise ValueError("no unique slot")
        step("peek", "slot|" + SLOT)
        step("select", "clicked|" + SLOT)
        dialog = read(f"manual_{index}_dialog.txt").decode()
        names.add(f"manual_{index}_dialog.txt")
        picture("choice.webp")
        offered = read(request)
        word = offered.decode()
        need(word in (question, question+" ") and dialog == prefix+"dialog|"+word, "different load question")
        summary = [SLOT, word]
    need({p.name for p in folder.glob("manual_*_*.txt")} == names, "unexpected menu step")
    need(times == sorted(times) and float.fromhex(who["started"]) <= times[0]/1e9 <= now
         and 0 <= now - times[-1]/1e9 < 240, "stale or reordered prompt")
    decision = digest(json.dumps([gate, lang, evidence]).encode())
    return dict(gate=gate, frame=str(folder/image), prompt=summary, decision=decision,
                boot=who["session"], pid=who["pid"], remaining_s=round(240 + times[-1]/1e9-now, 2)), offered


def publish(folder, gate, decision, read):
    """A closed, exclusive sibling and Windows create-only rename. Never retry a failure."""
    need(os.name == "nt" and pre.pin(decision), "Windows approval required")
    report, raw = read()
    need(report["gate"] == gate and report["decision"] == decision, "wrong review")
    dest = folder/GATES[gate][2]
    stage = dest.with_name(dest.name + ".prepare")
    need(not present(dest), "already published")
    with stage.open("xb") as stream:
        need(stream.write(raw) == len(raw), "short approval")
        stream.flush()
        os.fsync(stream.fileno())
    latest, current = read()
    need(latest["decision"] == decision and current == raw == stage.read_bytes()
         and not present(dest), "changed prompt or approval")
    os.rename(stage, dest)
    need(dest.read_bytes() == raw, "uncertain publication")


def by_words(folder, read, seconds, waiting=None):
    """Both decisions by the words of the game, no picture. inspect has compared the two buttons, the exact name of the test save, the exact question,
    the process and the receipt, that is the whole decision. Each approval is still published once. [OWNER] 30 December 2026 21:16."""
    for gate in ("labels", "dialog"):
        (waiting or wait)(folder, gate, seconds)
        report = read(gate)[0]
        publish(folder, gate, report["decision"], lambda requested=gate: read(requested))
        print(gate, report["prompt"], flush=True)


def reader(s, copies, sha):
    """The host owns the hidden desktop. Verify the process without window input."""
    folder, files = s.bound(copies, sha)
    code = (stand.WORK/"coord33/shore_route44.py").read_bytes()
    need(digest(code) == stand.HOST, "changed host")
    sys.path.insert(0, str(stand.WORK/"coord33"))
    import shore_route44 as host
    current = stand.desk.functions(code, ["current"], vars(host) | dict(
        name=s.run, RECEIPT=sha, PACK=s.pack, CAT=s.recipe)).current
    from protect import load
    menu = load("route_load_menu", folder/"menu19.py", digest(files["menu19.py"]))

    def observe(gate):
        current()
        # A prompt may wait for minutes. Recheck the independent pair even on
        # the final approval read, including aliases and a changed installation.
        s.installed(copies, sha)
        host.i.active(s.archive)
        who = host.i.identity(s.archive)
        held = menu.Held(host.i.token(who))
        try:
            need(host.sha(host.MAIN) == host.NEW and
                 all((folder/name).read_bytes() == raw for name, raw in files.items()), "changed stand")
            data = inspect(s.archive, gate, who, sha, s.lang, s.voice, time.time())
            need(held.times() == (held.birth, 0), "stopped process")
            return data
        finally:
            held.close()
    return observe


def main():
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    cli.add_argument("action", choices=("words", "labels", "dialog", "approve-labels", "approve-dialog"))
    cli.add_argument("run")
    cli.add_argument("lang", choices=("ru", "en"))
    cli.add_argument("--copies", type=Path, required=True)
    cli.add_argument("--sha", required=True)
    cli.add_argument("--voice", choices=pre.VOICES, default="SynthVoiceRu")
    cli.add_argument("--catalog-sha")
    cli.add_argument("--decision")
    cli.add_argument("--wait", type=float, default=240)
    a = cli.parse_args()
    need(math.isfinite(a.wait) and 0 <= a.wait <= 600, "invalid wait")
    approval = a.action.startswith("approve-")
    need(approval == (a.decision is not None), "explicit decision required only on approval")
    s = stand.Stand(a.run, a.lang, a.voice, catalog_sha=a.catalog_sha)
    read = reader(s, a.copies, a.sha)
    if a.action == "words":
        by_words(s.archive, read, a.wait)
        return
    gate = a.action.removeprefix("approve-")
    if approval:
        publish(s.archive, gate, a.decision, lambda requested=gate: read(requested))
        print("published once", gate, flush=True)
        if gate == "dialog":
            return
        gate = "dialog"
    wait(s.archive, gate, a.wait)
    print(json.dumps(read(gate)[0], ensure_ascii=False), flush=True)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, RuntimeError, AssertionError) as exc:
        sys.exit("HOLD, do not replay: " + str(exc))
