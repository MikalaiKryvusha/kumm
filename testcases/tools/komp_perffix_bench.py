"""Flights over the Imperial City with the benchmark kit of LTSharpe on an installed Krinik Oblivion Mod Pack. Cases: testcases/TC_komp_perf210.md, part A.

  komp_perffix_bench.py patch <kit>                                       four local changes of the kit, once for every new version of it
  komp_perffix_bench.py fly <kit> <lock name> <fixed|full> <label> [--sides stock,before,now] [--rounds 2] [--settings <Save_Settings.sav>] [--hidden]
                              [--scenario komp_pace] [--stacks GameThread]
  komp_perffix_bench.py report <kit> <label>                              every flight judged once more by its result.json, then the reports, no game
  komp_perffix_bench.py restore <kit>                                     the settings of the player back out of the copy a broken run has left

Sides: stock  = every switch of the mod at 0 but FrameRateLimitAtStart, the same as his own Bench-Report.ps1 does it
       before = what the version has switched on is off again, the list of its author, <kit>/../before.ini, copied out of his notes
       now    = his files as released
The order turns with every round, so no side has the same place twice. A flight is a fresh start of the game, 30 s still in the world, 111 s of flight.
The game is in front and muted, --hidden puts it off the screen. The caller holds the machine lock, the game is closed, the edition is installed.
KOMP_TRIAL names a folder that is laid over the Lua mods of the pack inside the UE4SS of the kit, for a change of ours that is not installed.
--scenario takes another route of the kit with the same scene, komp_showcase.py --pace makes one at the speed of a hero. --stacks samples what the
named threads do. The profiler comes from the sources of the kit into <kit>/tools, Sample-Timeline.ps1 and FastSampler.cs, and disturbs the times a little.
A round counts when all its sides are kept. A round with a flight that is left out is flown again as a whole, two more rounds at most.
The settings of the player lie in <kit>/../his_settings.sav from the first write to the last, `fly` refuses while that copy is there.

What `patch` changes, and why a kit straight from the author measures another game:
  1. Install-UE4SS.ps1   he puts his own UE4SS in place of the one of the player. Our Lua mods come along, each file by its digest in the receipt.
  2. BenchBridge.ps1     he starts the exe itself. Full starts through its obse64_loader, else no plugin of OBSE is there. That start takes no
                         arguments, so FixedSeed is missing in Full.
  3. Run-Benchmark.ps1   a hidden window may come up smaller, issue 84 of the author. It is brought to 3840 x 2160 or the flight ends.
  4. Run-Benchmark.ps1   a shown game plays its sound, now it is muted as a hidden one. The kit gives the sound back before it closes the game.

@guard komp_perffix_bench
THREAT:         flights without our mods, at another size or with other files are taken for the pack
PROVED-AGAINST: NOT YET
GAP:            it does not see what else ran on the machine, the kit warns of that itself
ON-REAL-PATH:   NOT YET
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

KUMM = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KUMM / "tools"))
import komp_showcase  # noqa: E402

GAME = Path(r"D:\Games\Oblivion\Oblivion_Remastered")
BIN = GAME / "OblivionRemastered/Binaries/Win64"
MARK = "# KOMP, komp_perffix_bench.py"

CARRY = MARK + r""": the Lua mods of the installed pack into the UE4SS of the benchmark
    $journal = Get-Content -Encoding UTF8 -Raw "$env:OBLIVION_GAME_DIR\.komp\installation.json" | ConvertFrom-Json
    if ($journal.profile -ne $env:KOMP_PROFILE) { throw 'KOMP: another edition is installed' }
    foreach ($file in $journal.files) {
        if ($file.path -notmatch '^OblivionRemastered/Binaries/Win64/ue4ss/Mods/(.+)$') { continue }
        $rel = $Matches[1]
        $from = Join-Path $backupDir "Mods/$rel"
        if ((Get-FileHash -LiteralPath $from).Hash -ne $file.sha256) { throw "KOMP: $rel is not the file of the pack" }
        if ($rel -eq 'mods.txt') { continue }
        $to = Join-Path $dir "Mods/$rel"
        [IO.Directory]::CreateDirectory((Split-Path $to)) | Out-Null
        Copy-Item -LiteralPath $from -Destination $to -Force
    }
    $list = Join-Path $dir 'Mods/mods.txt'
    $own = @(Get-Content -LiteralPath "$backupDir/Mods/mods.txt")
    $his = @(Get-Content -LiteralPath $list | Where-Object { $_ -notmatch '^(BPML_GenericFunctions|BPModLoaderMod)\s*:' })
    ($own + $his) | Set-Content -Encoding ascii $list
    if ($env:KOMP_TRIAL) { Copy-Item -Path "$env:KOMP_TRIAL\*" -Destination (Join-Path $dir 'Mods') -Recurse -Force; Write-Host "KOMP trial files over the pack: $env:KOMP_TRIAL" }
"""
LAUNCH = "    if ($env:KOMP_PROFILE -eq 'full') { Start-ObseLaunch; return }   " + MARK + "\n"
SIZE = "            " + MARK + r""": one size for every flight
            $wh = [OblvBench.ImageTools]::ClientSize($hwnd)
            Step "KOMP window before the flight: $($wh[0])x$($wh[1])"
            if ($wh[0] -ne 3840 -or $wh[1] -ne 2160) {
                Send-Bench 'exec r.SetRes 3840x2160wf' | Out-Null
                Wait-Game 4
                $wh = [OblvBench.ImageTools]::ClientSize($hwnd)
                if ($wh[0] -ne 3840 -or $wh[1] -ne 2160) { throw 'KOMP: the window is not 3840x2160' }
            }
"""
# file, the line the change goes before, the change
PATCHES = (
    ("Install-UE4SS.ps1", '    Deploy-ProjectMods\n    Say "UE4SS enabled in $bin', "    " + CARRY),
    ("BenchBridge.ps1", "    Start-Process -FilePath $script:GameExe -ArgumentList $GameArgs -WorkingDirectory $script:GameWin64 | Out-Null\n", LAUNCH),
    ("Run-Benchmark.ps1", '            foreach ($d in @(Get-ProfileDrift $prof $hwnd)) { Warn "profile $Profile not in effect after applying it', SIZE),
    ("Run-Benchmark.ps1", " -GameArgs $script:GameLaunchArgs -CpuMask $cpuMask }", " -MuteShown:([bool]$Visible)"),
)
CUSTOM, HIS = "OblivionPerfFixCustom.ini", "his_settings.sav"
SETTINGS = Path(os.environ["USERPROFILE"]) / "Documents/My Games/Oblivion Remastered/Saved/SaveGames/Save_Settings.sav"
DISTURBED = ("other processes used", "not the foreground window", "NOT COMPARABLE", "restarted")


def patch(kit):
    texts = {}
    for name, anchor, change in PATCHES:
        raw = texts.get(name) or (kit / "tools" / name).read_bytes()
        bom, body = (raw[:3], raw[3:]) if raw[:3] == b"\xef\xbb\xbf" else (b"", raw)
        text = body.decode("utf8").replace("\r\n", "\n")
        assert text.count(anchor) == 1, f"{name}: the place for the change stands there {text.count(anchor)} times, read the new version"
        if change + anchor in text:
            print(name, "has it already")
            continue
        texts[name] = bom + text.replace(anchor, change + anchor).replace("\n", "\r\n").encode("utf8")
    for name, body in texts.items():
        (kit / "tools" / name).write_bytes(body)
        print("changed", name)
    komp_showcase.prepare(kit)


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def state():
    """Saves, settings and what the kit touches in the folder of the game. Logs and dumps may change."""
    saved = Path(os.environ["USERPROFILE"]) / "Documents/My Games/Oblivion Remastered/Saved"
    files = [f for part in ("Config", "SaveGames") for f in (saved / part).rglob("*") if f.is_file() and "CrashReportClient" not in f.parts]  # the game makes one of those at every start
    files += [f for f in BIN.iterdir() if f.is_file() and f.suffix.lower() in (".dll", ".ini", ".exe")]
    files += [f for f in (BIN / "ue4ss").rglob("*") if f.is_file() and f.suffix.lower() not in (".log", ".dmp")]
    return {str(f): digest(f) for f in files}


def environment(edition):
    env = os.environ.copy()
    env.pop("PSMODULEPATH", None)  # Windows PowerShell has to find its own modules under a PowerShell 7 parent
    temp = str(KUMM / ".work/tmp")
    env.update(OBLIVION_GAME_DIR=str(GAME), OBLIVION_LAUNCH_METHOD="Direct", OBLV_KIT_NO_OPEN="1", KOMP_PROFILE=edition, TEMP=temp, TMP=temp)
    return env


def shell(kit, env, command):
    """One command of the kit in a Windows PowerShell of its own, as Bench-Report.ps1 does it."""
    run = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", command], cwd=kit, env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT)
    return run.returncode, run.stdout.decode("utf8", "replace")


def keys(kit):
    """What a side writes into the settings of the mod for its start."""
    text = (kit / "fix/OblivionPerfFix.ini").read_text("utf-8-sig")
    fixes = re.search(r"^\[Fixes\]$(.*?)(?=^\[|\Z)", text, re.M | re.S)[1]
    every = re.findall(r"^\s*([A-Za-z0-9]+)\s*=", fixes, re.M)
    before = re.findall(r"^([A-Za-z0-9]+)=0\s*$", (kit.parent / "before.ini").read_text("utf-8-sig"), re.M)
    assert before and set(before) <= set(every), f"no keys of this version: {set(before) - set(every)}"
    return {"stock": [k for k in every if k != "FrameRateLimitAtStart"], "before": before, "now": []}


def ready(kit, who, edition):
    lock = subprocess.run(["node", "D:/work/ai_sandbox/_tools/machine-lock.mjs", "status"], capture_output=True, text=True, encoding="utf8").stdout
    assert lock.startswith(f"BUSY {who} "), f"the lock is not {who}: {lock.strip()}"
    tasks = subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True, text=True, errors="replace").stdout
    assert "OblivionRemastered" not in tasks, "the game runs"
    receipt = json.loads((GAME / ".komp/installation.json").read_text("utf-8-sig"))
    assert receipt["profile"] == edition, f"installed is {receipt['profile']}"
    for name in ("version.dll", "OblivionPerfFix.ini"):
        assert digest(BIN / name) == digest(kit / "fix" / name), f"{name} of the game is not that of the kit"
    for left in ("ue4ss.pre-oblvbench", "dwmapi.dll.pre-ue4ss", "ue4ss/oblvbench-install.json"):
        assert not (BIN / left).exists(), f"{left}: the kit has not cleaned up"
    for tool in ("PresentMon-2.6.0-x64.exe", "ue4ss/ue4ss/UE4SS.dll"):
        assert (kit / "third_party" / tool).is_file(), f"{tool} is missing, tools/Setup-Bench.ps1"
    assert digest(BIN / "ue4ss/UE4SS.dll") == digest(kit / "third_party/ue4ss/ue4ss/UE4SS.dll"), "the pack has another UE4SS than the kit"
    assert all(change + anchor in (kit / "tools" / name).read_text("utf-8-sig") for name, anchor, change in PATCHES), "patch the kit first"
    custom = (BIN / CUSTOM).read_text("utf-8-sig") if (BIN / CUSTOM).exists() else ""
    own = [x for x in custom.splitlines() if re.match(r"\s*\w+\s*=", x)]
    assert not own, f"{CUSTOM} changes his files on the side `now` alone: {own}"
    assert not (kit.parent / HIS).exists(), f"a broken run has left the settings of the player in {kit.parent / HIS}: restore"
    return receipt


def judge(flight):
    """Kept or not, by the numbers the kit has written, never by its console: PowerShell speaks the language of Windows there."""
    if not flight["folder"]:
        return False
    try:
        result = json.loads((Path(flight["folder"]) / "result.json").read_text("utf-8-sig"))
    except (OSError, ValueError) as wrong:
        flight["notes"].append(f"no result: {wrong}")
        return False
    said = [str(w) for s in result["sessions"] for w in (s.get("warnings") or [])]
    flight["warnings"] = said
    scenes = [x for s in result["sessions"] for x in s["scenes"]]
    whole = len(scenes) == 1 and scenes[0]["id"] == komp_showcase.ROUTE and result.get("restarts", 0) == 0
    return whole and not any(d in w for d in DISTURBED for w in said)


def rounds_kept(made):
    """The labels of every round whose sides are all kept, in the order they were flown."""
    whole = [r for r in sorted({f["round"] for f in made["flights"]})
             if {f["side"] for f in made["flights"] if f["round"] == r and f["kept"]} == set(made["sides"])]
    return whole, {s: [f["label"] for f in made["flights"] if f["side"] == s and f["round"] in whole] for s in made["sides"]}


def restore(kit):
    kept = kit.parent / HIS
    SETTINGS.write_bytes(kept.read_bytes())
    assert SETTINGS.read_bytes() == kept.read_bytes()
    kept.unlink()
    print("the settings of the player are back")


def report(kit, out):
    made = json.loads((out / "flights.json").read_text("utf8"))
    env = environment(made["edition"])
    for flight in made["flights"]:
        flight["kept"] = flight.get("sound", True) and judge(flight)
        print(flight["label"], "kept" if flight["kept"] else "LEFT OUT", *flight.get("warnings", []), sep="  ")
    whole, labels = rounds_kept(made)
    made["rounds_kept"] = whole
    (out / "flights.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), "utf8")
    print("whole rounds", whole)
    runs = {s: ",".join(f"'{x}'" for x in names) for s, names in labels.items()}
    if runs.get("stock") and runs.get("now"):
        code, said = shell(kit, env, f"& '{kit}\\tools\\Bench-Report.ps1' -Base {runs['stock']} -Test {runs['now']} -OutDir '{out}\\report'")
        (out / "report.log").write_text(said, "utf8")
        print("report of the kit, exit", code)
    for base in ("before", "stock"):
        if runs.get(base) and runs.get("now"):
            code, said = shell(kit, env, f"& '{kit}\\tools\\Compare-Benchmark.ps1' -Base {runs[base]} -Test {runs['now']}")
            (out / f"compare_{base}.log").write_text(said, "utf8")
            print("comparison with", base, "exit", code)


def fly(kit, who, edition, label, sides, rounds, settings, hidden, scenario=komp_showcase.NAME, stacks=None):
    receipt = ready(kit, who, edition)
    assert re.fullmatch("[a-z0-9]+", label), "letters and digits only"
    out, off = kit.parent / label, keys(kit)
    out.mkdir()  # a label is used once
    first, broken = state(), True
    made = {"edition": edition, "language": receipt["language"], "recipe": receipt["recipeId"], "trial": {p.relative_to(os.environ["KOMP_TRIAL"]).as_posix(): digest(p) for p in Path(os.environ["KOMP_TRIAL"]).rglob("*") if p.is_file()} if os.environ.get("KOMP_TRIAL") else None, "sides": sides, "hidden": hidden, "scenario": scenario, "stacks": stacks, "flights": [],
            "settings": hashlib.sha256(Path(settings).read_bytes()).hexdigest() if settings else digest(SETTINGS),
            "gpu": subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version,power.limit", "--format=csv,noheader"], capture_output=True, text=True).stdout.strip()}
    env = environment(edition)
    try:
        if settings:
            shutil.copy2(SETTINGS, kit.parent / HIS)
            assert digest(kit.parent / HIS) == digest(SETTINGS)
        for r in range(rounds + 2):
            if len(rounds_kept(made)[0]) >= rounds:
                break
            if settings:
                SETTINGS.write_bytes(Path(settings).read_bytes())
            for side in sides[r % len(sides):] + sides[:r % len(sides)]:
                name, began = f"{label}-{side}-r{r + 1}", time.time()
                command = f"& '{kit}\\tools\\Run-Benchmark.ps1' -Scenario {scenario} -Profile own -Pass perf -Session fresh -MenuPsoWait -Label '{name}'"
                command += "" if hidden else " -Visible"
                command += f" -Stacks {stacks} -StackSampler fast" if stacks else ""
                if off[side]:
                    command += " -FixIni @{ " + "; ".join(f"{k} = 0" for k in sorted(off[side])) + " }"
                print(time.strftime("%H:%M:%S"), name, flush=True)
                _, said = shell(kit, env, command)
                (out / f"{name}.log").write_text(said, "utf8")
                verdict = next((x for x in reversed(said.splitlines()) if x.startswith("BENCH-RESULT")), "no verdict")
                found = re.search(r" dir=(.+?) warnings=(\d+)", verdict)
                sound = verdict.startswith("BENCH-RESULT ok") and bool(found) and "comparable=no" not in verdict
                why = [] if sound else [verdict]
                if found:
                    folder = Path(found[1])
                    (folder / "runner.log").write_text(said, "utf8")
                    try:
                        log = kit / "run/bench.log"
                        assert log.stat().st_mtime > began, "no log of this flight"
                        shutil.copy2(log, folder / "bench.log")
                        komp_showcase.check(log)
                    except (AssertionError, ValueError, OSError) as wrong:
                        sound, why = False, why + [f"{type(wrong).__name__}: {wrong}"]
                    if (BIN / "OblivionPerfFix.log").stat().st_mtime > began:
                        shutil.copy2(BIN / "OblivionPerfFix.log", folder / "OblivionPerfFix.log")
                    else:
                        sound, why = False, why + ["no log of OblivionPerfFix of this start"]
                flight = {"label": name, "side": side, "round": r + 1, "sound": sound, "notes": why, "folder": found[1] if found else None,
                          "began": time.strftime("%H:%M:%S", time.localtime(began)), "seconds": round(time.time() - began)}
                flight["kept"] = kept = sound and judge(flight)
                made["flights"].append(flight)
                (out / "flights.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), "utf8")
                print("  kept" if kept else "  LEFT OUT", verdict[:150], *why[-3:], *flight.get("warnings", []), sep="\n  ", flush=True)
                if not found:
                    raise SystemExit("the kit gave no flight, stopped")
        broken = False
    finally:
        code, said = shell(kit, env, f"& '{kit}\\tools\\Run-Benchmark.ps1' -Close")
        if code:
            print("the kit did not close cleanly:", said[-600:])
        if settings and (kit.parent / HIS).exists():
            restore(kit)
        last = state()
        changed = sorted(f for f in first.keys() | last.keys() if first.get(f) != last.get(f))
        (out / "changed.txt").write_text("\n".join(changed), "utf8")
        print("saves, settings and the game as before:", not changed, *changed[:12], sep="\n  " if changed else " ")
    report(kit, out)
    if changed or broken or len(rounds_kept(made)[0]) < rounds:
        raise SystemExit("NOT WHOLE: read the lines above")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    step = parser.add_subparsers(dest="step", required=True)
    one = step.add_parser("patch")
    one.add_argument("kit", type=Path)
    two = step.add_parser("fly")
    for name, kind in (("kit", Path), ("who", str), ("edition", str), ("label", str)):
        two.add_argument(name, type=kind)
    two.add_argument("--sides", type=lambda s: s.split(","), default=["stock", "before", "now"])
    two.add_argument("--rounds", type=int, default=2)
    two.add_argument("--settings")
    two.add_argument("--hidden", action="store_true")
    two.add_argument("--scenario", default=komp_showcase.NAME)
    two.add_argument("--stacks")
    three = step.add_parser("report")
    three.add_argument("kit", type=Path)
    three.add_argument("label")
    step.add_parser("restore").add_argument("kit", type=Path)
    a = parser.parse_args()
    where = a.kit.resolve()
    if a.step == "patch":
        patch(where)
    elif a.step == "restore":
        restore(where)
    elif a.step == "report":
        report(where, where.parent / a.label)
    else:
        assert a.edition in ("fixed", "full") and set(a.sides) <= {"stock", "before", "now"}
        fly(where, a.who, a.edition, a.label, a.sides, a.rounds, a.settings, a.hidden, a.scenario, a.stacks)
