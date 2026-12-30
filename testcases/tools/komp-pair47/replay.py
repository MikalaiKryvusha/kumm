"""Read closed archives only. No imports from a launcher, game or live controller."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

HERE = Path(__file__).resolve().parent
OLD = "d1539f"
SLOT = "komp044 1, Playing Time 00.02.16 - Криник - LOC_FN_ImperialDungeon01, Level 1"
SLOT_SHA = "9c0d137d0325f4c7606a29d759a6224b325cbfc41b327d4e2714896f00198b5e"
WORLD = "OK 811 77 -55 hp=80 mp=80 held=false"
EPOCH = 116444736000000000
NS = 10**9


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique(pairs):
    pairs = list(pairs)
    result = dict(pairs)
    need(len(pairs) == len(result), "duplicate JSON key")
    return result


def decode(data):
    return json.loads(data, object_pairs_hook=unique)


class Archive:
    """Snapshot each input into memory once. Fault injection only touches these bytes."""

    def __init__(self, work):
        self.work = work.resolve(strict=True)
        self.copies = {}

    def raw(self, key, pin=None):
        if key not in self.copies:
            path = self.work / key
            need(path.resolve(strict=True) == path and path.is_relative_to(self.work)
                 and path.is_file(), f"unsafe input {key}")
            self.copies[key] = path.read_bytes()
        data = self.copies[key]
        if pin:
            need(digest(data) == pin, "digest mismatch " + key)
        return data

    def obj(self, key, pin=None):
        return decode(self.raw(key, pin))

    def text(self, key):
        return self.raw(key).decode("utf-8-sig")


def sources(a):
    prefix = "coord39/guard39/"
    old = a.raw(prefix+"sources_f.sha256", "bf06f038c64047ba6ad98d22093676a65dfeef5d73539d1082371a48c4788c4e")
    revised = a.raw(prefix+"sources_f_revised.sha256", "811699bf88815acb2b668908c2d8ceea7601e1158c67d4d0dcca4c76d4981c67")
    def index(data):
        return unique((name, pin) for pin, name in
                      (line.split("  ") for line in data.decode().splitlines()))
    first, current = index(old), index(revised)
    need(first.keys() == current.keys() and len(current) == 64 and
         [k for k in current if first[k] != current[k]] == ["coord39/debug_config.py"], "source drift")
    for path, pin in first.items():
        a.raw("coord39/f_original/"+path, pin)
    for path, pin in current.items():
        a.raw(path, pin)
    a.raw(prefix+"audit39.py", "79c0b65a4fd8655adbdfdac8e073ad2217d53af0bbed89033bd6ae5d92a857c7")
    a.raw(prefix+"speed39.py", "65caa2a21f8792357bfb5db9f1edcacb7401fdf96c7d4637b89da33b036ff798")
    a.raw("ft_logic_stands/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.6.0_debug.exe",
          "338318e1c9aa32622413fe7b92a36c52e781b9c08e0e802aac469cb6bfc80c75")
    # Use only the pure independent transcript/rate checks on the in-memory copies.
    sys.path.insert(0, str(a.work / prefix))
    import speed39
    return speed39


def profile(a, b):
    pack, receipts = b["pack"], b["receipts"]
    catalog = a.obj(pack+"/catalog.json", b["catalog"])
    installed = a.obj(receipts+"/installation.json", b["receipt"])
    a.raw(receipts+"/installation.copy.json", b["receipt"])
    evidence = a.obj(receipts+"/evidence.json", b["evidence"])
    need((catalog["gameVersion"], catalog["release"], catalog["executableSha256"]) ==
         (b["game"], b["release"], b["game_sha"]), "game version")
    need((installed["recipeId"], installed["targetGame"], installed["version"],
          installed["profile"], installed["language"], installed["voice"]) ==
         (b["catalog"], b["game"], b["release"], "full", "ru", "SynthVoiceRu"), "profile")
    need(evidence["receipt"] == b["receipt"] and evidence["locale"] == "ru", "receipt origin")
    selected, = [v for v in catalog["profiles"] if (v["id"], v["language"], v["voice"])
                 == ("full", "ru", "SynthVoiceRu")]
    rows = [catalog["artifacts"][k] for k in selected["artifacts"]]
    def inventory(items, size_key):
        return unique((x["path"].replace("\\", "/").casefold(), (x["sha256"], x[size_key]))
                      for x in items)
    index = inventory(rows, "size")
    need(len(index) == b["files"] and index == inventory(installed["files"], "bytes"),
         "catalogue and installed inventory")
    for file, pin in (("plugins.txt", b["order"]), ("li_empireheart.esp", b["heart"])):
        entry, = [v for k, v in index.items() if k.endswith("/"+file)]
        need(entry[0] == pin, "unexpected "+file)
        data = a.raw(pack+"/payload/"+pin, pin)
        need(len(data) == entry[1], "payload size")
    order = a.raw(pack+"/payload/"+b["order"]).decode("utf-8-sig").splitlines()
    need(order == selected["plugins"] and len(set(k.casefold() for k in order)) == len(order)
         and order[0] == "Oblivion.esm", "ambiguous order")
    for name, pin in b["sources"].items():
        a.raw(b["stack"]+"/"+name, pin)
    manual = a.text(b["stack"]+"/manual19.py")
    need(all(x in manual for x in (b["catalog"], b["receipt"], b["single"], "SynthVoiceRu")),
         "unbound single stack")
    a.raw("pack15/KrinikOblivionLauncher_0.6.0.exe", b["launcher"])
    return order.index("LI_EmpireHeart.esp"), evidence["personal"]["settings"]


def settings(a, b, expected):
    slots = [b["archives"]+"/"+name+".zip" for name in ("previous", "current")]
    paths = [a.work / key for key in slots]
    need(all(path.stat().st_nlink == 1 for path in paths) and not paths[0].samefile(paths[1]),
         "settings copies not independent")
    last = 0
    need(expected["recipe"] == b["catalog"] and len(expected["files"]) == 58, "personal inventory")
    for key, recipe in zip(slots, (b["previous_recipe"], b["catalog"])):
        with zipfile.ZipFile(io.BytesIO(a.raw(key))) as z:
            meta = decode(z.read("manifest.json"))
            need(meta["schema"] == 1 and meta["recipe"] == recipe and
                 meta["created_ns"] > last, "archive provenance")
            last = meta["created_ns"]
            need(meta["files"] == expected["files"] and meta["owned"] == expected["owned"],
                 "settings changed")
            entries = {name: pin for name, pin in meta["files"].items() if pin is not None}
            need(len(entries) == 51 and sorted(z.namelist()) == sorted([*entries, "manifest.json"]),
                 "settings inventory")
            for name, pin in entries.items():
                need(digest(z.read(name)) == pin, "bad archived setting "+name)
    return [digest(a.raw(k)) for k in slots]


def backup(a, name, seal_pin, originals, personal):
    run, control = "coord33/runs/"+name, "coord33/control/"+name
    first = a.obj(control+"/before.json")
    seal = a.obj(control+"/sealed.json", seal_pin)
    journal = a.text(control+".journal").splitlines()
    need(journal == [digest(a.raw(control+"/before.json")), seal_pin] and
         seal["first"] == journal[0] and first["context"] == seal["context"] and
         Path(seal["context"]["run"]) == a.work/run and first["at"] < seal["at"], "guard chain")
    files = a.obj(run+"/hashes.json", originals)
    need(seal["count"] == len(files) == 64 and seal["manifest"] == originals, "originals")
    refs = unique((r["name"].replace("\\", "/"), r["hash"].lower()) for r in files)
    need(sum(k.startswith("SaveGames/") for k in refs) == 18, "saved games")
    for k, pin in refs.items():
        a.raw(run+"/backup/"+k, pin)
    for k, pin in personal["files"].items():
        if k.startswith("Saved/") and pin is not None:
            need(refs.get(k[6:]) == pin, "settings vs backup "+k)
    for k, value in [("verified.txt", "verified 64"), ("exit.txt", "exit 0")]:
        need(a.raw(run+"/"+k).decode("utf-16").strip() == value, k)
    return seal["context"]["guard_pid"]


def manual(a, folder, n):
    prompt = a.text(folder+"/dialog.txt")
    need(prompt.strip() == "Вы уверены, что хотите загрузить эту игру?" and
         a.text(folder+"/approved.txt") == prompt, "missing load approval")
    select = a.text(f"{folder}/manual_{n}_select.txt")
    prefix, token, action, slot = select.split("|")
    need(prefix == "OK F38" and re.fullmatch("[a-f0-9]{32}", token)
         and action == "clicked" and slot == SLOT, "selected slot")
    need(a.text(f"{folder}/manual_{n+1}_dialog.txt") == f"OK F38|{token}|dialog|{prompt}"
         and a.text(f"{folder}/manual_{n+2}_confirm.txt") == f"OK F38|{token}|submitted",
         "missing load confirmation")
    need(a.text(folder+"/manual.checked") == SLOT and a.text(folder+"/manual_world.txt") == WORLD,
         "unverified save")
    return token


def single(a, b, personal):
    name = b["single"]
    run = "coord33/runs/"+name
    guard = a.raw("coord33/"+name+"/guard.ps1", b["guard"])
    need(b["launcher"].upper().encode() in guard and
         "KOMP_"+name+" " in a.text("coord33/control/"+name+".lease"), "single lease or launcher")
    backup(a, name, b["seal"], b["originals"], personal)
    manual(a, run, 5)
    identity = a.obj(run+"/channel-identity.json")
    world = a.obj(run+"/world19.json")
    request, result = a.obj(run+"/menu_exit.intent"), a.obj(run+"/menu_exit.result")
    process = result["process"]
    need(identity["originals"] == b["originals"] and Path(identity["folder"]) == a.work/run
         and int(a.text(run+"/game.txt")) == identity["pid"] == process["pid"]
         and all(world[k] == identity[k] for k in ("pid", "started", "session"))
         and world["held_s"] >= 30 and world["result"] == "RU_WORLD_MATCH" and world["culture"] == "ru"
         and world["slot"] == SLOT and world["digest"] == SLOT_SHA and world["world"] == WORLD,
         "single client entry")
    need(request["identity"] == identity and request["birth"] == process["birth"]
         and identity["started"] == (process["birth"]/10**7-11644473600).hex()
         and request["dialog"] == a.obj(run+"/op035.out") and request["label"] == "Да"
         and (process["death"]-EPOCH)*100 > request["attempt_ns"]
         and (result["reply"], result["guard"], result["restored"], process["code"]) ==
         ("ACK", 0, 64, 0), "single exit")
    return identity["pid"]


class Transcript:
    """Supply private byte copies to the independent shift-39 lane reader."""

    def __init__(self, a):
        self.a = a

    def data(self, path, limit=2**20):
        data = self.a.raw(path.relative_to(self.a.work).as_posix())
        need(len(data) <= limit, "oversize record")
        return data

    def obj(self, path):
        return decode(self.data(path))

    def absent(self, path):
        need(not path.exists(), "unexpected hold")


def client(a, pair, side):
    p = pair["expected"][side]
    boot = p["boot"]
    run = f"coord33/runs/{OLD}/{side}"
    remote = f"komp_remote/{side}/{boot}"
    found = a.obj(run+"/found.json")
    armed = a.obj(run+"/armed.json")
    peer = pair["expected"]["A"]
    baseline = [] if side == "A" else [[peer["pid"], peer["filetime"]]]
    need(found["event"] == "FOUND" and found["boot"] is None and
         all(found[k] == p[k] for k in ("desktop", "pid", "filetime", "started", "stand"))
         and armed["baseline"] == baseline and armed["event"] == "ARMED"
         and armed["stand"] == side and armed["desktop"] == p["desktop"]
         and armed["unix_ns"] < found["unix_ns"], "foreign child")
    need(a.text(run+"/launcher/language.txt").strip() == "ru" and
         a.raw(run+"/launcher.txt") == a.raw(run+"/play.intent") and
         a.raw(run+"/launcher.exit") == b"0" and int(a.text(run+"/game.txt")) == p["pid"],
         "launcher or child")
    cfg = {k:p[k] for k in ("stand", "boot", "desktop")}
    need(a.obj(run+"/config.json") == cfg == a.obj(remote+"/stand.json") and
         a.text(remote+"/retired.txt") == boot and
         a.text(remote+"/boot.txt").split()[:2] == [side, boot], "crossed generation")
    token = manual(a, run, 4)
    entry = a.obj(remote+"/entry.json")
    proof = a.obj(run+"/world.proof.json")
    need(entry["action"] == token and proof["process"] == p and
         all(proof[k] == entry[k] for k in ("observed_ns", "verified_ns")) and
         proof["reply"] == a.text(run+"/world_cvars.txt").replace("\r\n", "\n") and
         proof["reply"].splitlines()[0] == "OK LOW38|"+proof["selector"] and
         proof["selector"].startswith(side+"|"+boot+"|") and
         proof["report"] == a.obj(run+"/world.json"), "world proof")
    proof_hash = {"A": "0351182c1217950bac1477bb92268962a28b2cc18f3e0b18d5a6278f708dcea9",
                  "B": "d5d959c8bf656266b11f2d6779d8d588ff6a44bc1f270ff5303512c08264bb95"}
    a.raw(run+"/world.proof.json", proof_hash[side])
    for name, phase in [("first", "title"), ("world", "world")]:
        profile = a.obj(run+"/"+name+".json")
        need(profile["stand"] == side and profile["client"] == [1280,720] and profile["phase"] == phase
             and profile["status"] == "OBSERVED" and not profile["missing"] and
             not profile["overrides"] and profile["values"]["t.MaxFPS"] == 30, "logic profile")
    exit_row = a.obj(run+"/exited.json")
    need(exit_row == pair["actual"][side] and exit_row["process"] == p and
         exit_row["created_filetime"] == p["filetime"] and exit_row["pid"] == p["pid"]
         and exit_row["signaled"] is True and exit_row["code"] == 0 and
         exit_row["run"] == OLD, "foreign or failed OS exit")
    last = a.obj(remote+"/worker.parallel.json")["unix_ns"]
    for key in ("closing", "quit"):
        row = a.obj(remote+"/worker."+key+".json")
        need(row["event"] == key and row["process"] == p and row["boot"] == boot and
             row["run"] == OLD and row["stand"] == side and row["reason"] == "requested"
             and last <= row["unix_ns"], "missing exit confirmation")
        last = row["unix_ns"]
    need(last < (exit_row["exit_filetime"]-EPOCH)*100 <= exit_row["observed_ns"] and
         a.obj(remote+"/go.quit.json") == dict(action="quit", boot=boot, process=p, run=OLD,
                                               stand=side, start_ns=None), "exit timeline")
    return token


def paired(a, b, personal, speed):
    run, control, side = "coord33/runs/"+OLD, "coord33/control/"+OLD, "coord39/"+OLD
    seal = "a0ba82ba71f8b6fc58475d2a8dac9459b3c216441e49ad42486a7f4946b3c1d0"
    owner = backup(a, OLD, seal, b["originals"], personal)
    guard = a.raw(side+"/guard.ps1", "a8daabbbaf21bddad47950b7996f52b5b9e15278c5fe7c9e7a02e22eccdcab34")
    pattern = re.search(r"Name -cnotmatch '([^']+)'", guard.decode("utf-8-sig"))[1].replace(r"\z", r"\Z")
    need(re.fullmatch(pattern, OLD) and not re.fullmatch(pattern, b["single"])
         and b["launcher"].upper().encode() in guard, "wrong guard compatibility")
    claim = dict(owner="kumm-pack15", catalog=speed.a.entry38.CAT, coordinator_pid=owner,
                 backup=seal, lease=digest(a.raw(control+".lease")))
    cold = a.obj(run+"/cold.ready")
    need(claim == cold["claim"] == a.obj(run+"/cold.intent")["claim"]
         and claim["catalog"] != b["catalog"] and cold["hashes"] == a.obj(run+"/A/before.json"),
         "guard lease")
    overlay = a.obj(control+"/overlaid.json")
    need(overlay["seal"] == seal and overlay["pins"] == speed.a.EXPECTED, "disposable slot")
    intent, ready = a.obj(run+"/settings.intent"), a.obj(run+"/settings.ready")
    need(intent["run"] == ready["run"] == OLD and intent["seal"] == ready["seal"] == seal and
         intent["overlay"] == digest(a.raw(control+"/overlaid.json")) and
         intent["cold"] == digest(a.raw(run+"/cold.ready")) and
         ready["intent"] == digest(a.raw(run+"/settings.intent")) and
         ready["sha256"] == intent["source"] == digest(a.raw(side+"/Save_Settings.sav")) and
         overlay["at"] <= ready["at"] <= a.obj(run+"/A/armed.json")["unix_ns"], "settings publication")
    a.raw(run+"/B/before.json", "d0718d568a8596bd9d8ee745dec1d94bb8bd43e03204c34cb8027fc3ee577fbd")
    a.raw(run+"/settings.ready", "dd3d6cc664d914a82f5dc460f37469f773f29af077da786bd4584c5ef1d9f624")
    patch = a.obj(side+"/patch.json")
    need(patch["name"] == OLD and patch["sha256"] == a.text(side+"/patch.applied") ==
         a.text(side+"/patch.removed") == "56eaecfa57aeba10434bbf139ca48a1c1b7672ac083f808d194c1e25188ef663",
         "temporary file retirement")
    pair = a.obj(run+"/pair.json")
    need(pair["planned"] == 2 and pair["aborted"] is False and pair["run"] == OLD and
         set(pair["expected"]) == set(pair["actual"]) == {"A", "B"}, "incomplete pair")
    # Check identities before using the private channel names in file paths.
    for role, process in pair["expected"].items():
        speed.verify_identity(process, role)
    need(client(a,pair,"A") != client(a,pair,"B"), "shared approval")
    records, seen = Transcript(a), set()
    solo, _, root = speed.lane(records, OLD, pair, "A", "single", seen)
    left, start, _ = speed.lane(records, OLD, pair, "A", "parallel", seen)
    right, other, _ = speed.lane(records, OLD, pair, "B", "parallel", seen)
    need(start == other and a.obj(side+"/second.json") ==
         dict(run=OLD, baseline=solo[0]["digest"], proceed=True), "B admission")
    result = dict(run=OLD, **speed.rates((solo,left,right)))
    speed.check_results(result, a.obj(side+"/result.json"), records.obj(root/"control.parallel.json"))
    a.raw(side+"/result.json", "f5cc629fe5627f5be7ca26071bf633aa03b487b0fcba25df801fb0d749214b0b")
    admission = a.obj(control+"/admitted.json", "e342057fcd50cfd62bc8906410681ba77a8939b3ee95c5c05dae9ae5d8df89b1")
    need(admission["result"] == "BOTH_EXITED" and admission["system_idle"] is True and
         admission["pair"] == digest(a.raw(run+"/pair.json")) and
         admission["pair_ns"] >= max(row["observed_ns"] for row in pair["actual"].values()),
         "premature recovery")
    lines = a.raw(side+"/guard.log").decode("ascii", "replace").splitlines()
    need([v for v in lines if v.startswith("guard39 ")] == ["guard39 "+k for k in speed.a.BOUND]
         and lines.count(f"restored {owner} 64") == 1, "guard recovery order")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, default=HERE/"d19.json")
    args = parser.parse_args()
    need(sys.flags.dont_write_bytecode and __debug__, "use python -B without optimization")
    a = Archive(Path(".work"))
    b = decode(args.build.read_bytes())
    speed = sources(a)
    index, expected = profile(a,b)
    settings(a,b,expected)
    pid = single(a,b,expected)
    print(f'{b["single"]} SINGLE_ONLY pid={pid} inventory={b["files"]} slot={index:02X} backups=2x(51+7)')
    result = paired(a,b,expected,speed)
    print(f'{OLD} BOTH_EXITED 30 + 60 verified, overlap {result["overlap_ns"]/NS:.6f}s, '
          f'ratio {result["speedup"]:.6f}, restored 64 once')
    print("OFFLINE ONLY. Old guard rejects new build. No dual game or quest verdict.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
        sys.exit("HOLD "+str(exc))
