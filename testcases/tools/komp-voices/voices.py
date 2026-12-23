"""Who speaks Russian: a talk with placed people, recorded with sound, and the proof which sound file was played. KUMM bug 273.

  voices.py go <run> <people>        lock kumm-voices, the game through Play, one talk per person, quit, lock back
  voices.py stop <run>               the same end by hand after a failed talk
  voices.py heard <run>              without the game: compares every recording with the sounds of the spoken line

people: names of PEOPLE below with commas. A run leaves <name>.mp4 (picture), <name>.wav (sound of the game only),
<name>.txt (subtitles) and heard.txt. The look, the placing and the aim come from komp-combat/cases.py. [NOT-TESTED]
"""
from collections import defaultdict
import os
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "komp-combat")]
ROOT = HERE.parents[2]
WORK = ROOT / ".work/voice_lipsync"
RUNS = WORK / "runs"
WHO = "kumm-voices"
SOUND = WORK / "bin/game_sound.exe"
PAKS = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Paks")
REPAK = "D:/work/ai_sandbox/_tools/repak/repak.exe"
# Base forms of Oblivion.esm. The first four have the second voice in 0.4.2, the last two are controls that never had it back.
PEOPLE = {
    "jailor": ("0018D1F4", "imperial_m"),        # ICPrisonJailorNight
    "forester": ("0006B592", "imperial_m"),      # ImperialLegionForester4
    "apprentice": ("0006A833", ""),              # MGMageApprentice
    "maiq": ("000C47EC", "khajiit_m"),           # M'aiq, voice given by the Unofficial Patch
    # For the voices of GarikGrea in 0.4.3, testcases/TC_komp043.md, V4 to V7: one of each kind.
    "beggar": ("0001C458", "imperial_f"),        # BeggarICMarketSimplicia
    "argonian": ("0003563B", "argonian_m"),      # Amusei, his faces have a track and a short end
    "khajiit": ("00030148", "khajiit_m"),        # JGhasta
    "orc": ("0000BE7F", "orc_m"),                # LordRugdumph. GogrongroBolmog of the Dark Brotherhood is an enemy, nobody can talk to him
    "dunmer": ("00028E73", "dark_elf_f"),        # FalanuHlaalu
    "saint": ("00041712", "golden_saint_m"),     # SEGoldenSaintMaleMelee
    "adamus": ("0002FB2B", "imperial_m"),        # AdamusPhillida, his greeting is V3, 13.04 s, only at the first talk
    "mouth": ("00046653", "imperial_m"),         # ArenaMouth, the announcer of V2
    "sheogorath": ("00013640", "sheogorath_m"),  # SESheogorath, V6
    "thedret": ("0A000F76", "imperial_m"),       # NDSirThedret of Knights.esp, V6
    # Greetings that ask for nothing but the person, the longest of the game, read from Oblivion.esm on 23 December.
    "lovidicus": ("00038EDD", "imperial_m"),     # LordLovidicus, 23.55 s
    "claudius": ("00071D4B", "imperial_m"),      # ClaudiusArcadia, 16.88 s
    "jastira": ("0001783A", "imperial_f"),       # SEJastiraNanusDementia, 15.75 s, Shivering Isles
    "ilav": ("0002D6EC", "imperial_m"),          # IlavDralgoner, a voice of the neural network, V5
}
FREEZE = """
 for _,p in ipairs(FindAllOf("VPairedPawn") or {}) do
  if valid(p) and valid(p.ActorValuesPairingComponent) then
   local o=p.ActorValuesPairingComponent.ObjectRefComponent
   if valid(o) and ("%08x"):format(o.FormIDInstance)==arg then
    p.CharacterMovement:StopMovementImmediately() p.CharacterMovement:DisableMovement() return "stands still"
   end
  end
 end
 return "gone"
"""
CLOSE = """
 local dialog=FindFirstOf("VDialogueMenuViewModel")
 if not valid(dialog) then return "no dialogue" end
 dialog:RegisterSendClickedCloseIcon() return "closed"
"""


def go(run, people):
    import komp_session as session
    from cases import Combat, scene
    from king import TALK
    wanted = people.split(",")
    assert all(name in PEOPLE for name in wanted), PEOPLE.keys()
    with session.with_lock(WHO, "bug 273: do these people speak Russian", 12):
        folder = RUNS / run
        session.start(folder, WHO)
        live = Combat(folder)
        live.ready()
        live.console("tcai")
        live.ask("controller():SetIgnoreLookInput(true) return 'look input off'")
        for name in wanted:
            # In two runs on 22 December the people were 3 to 9 m away by the time of the talk: they walk off, a speed of 0 does not
            # hold them. So their movement is switched off and the hero is put before the face. The hero begins the talk by the game's own
            # action, as a player does: after startconversation the game crashed on 22 December at the end of the talk (bug 274).
            live.place(PEOPLE[name][0], 110)
            live.say(name, live.ask(FREEZE, live.state["target"]))
            live.step(110, "front")
            live.first_person()
            live.say(name, live.look())
            video = live.record(name, 20)
            sound = subprocess.Popen([str(SOUND), str(live.pid), "20", str(folder / (name + ".wav"))])
            time.sleep(1)
            live.track("head", "Actions/IA_Game_Actions_Activate", 90, 93, 100)
            lines = []
            for _ in range(14):
                time.sleep(1)
                row = live.ask(TALK)
                if row not in lines:
                    lines.append(row)
            (folder / (name + ".txt")).write_text("\n".join(lines), "utf-8")
            live.say(name, "TALK" if any(row.startswith("speaker") for row in lines) else "NO TALK, the person is not heard", lines[-1:])
            live.say(name, live.ask(CLOSE))
            assert video.wait(30) == 0 and sound.wait(30) == 0, "no recording"
            time.sleep(3)  # the person stays near until the game has closed the subtitles, bug 274
            live.console("prid " + live.state["target"])
            live.console("disable")
            time.sleep(1)
        # The name of a thing that the Bashed Patch used to turn back into English, as the message on the screen shows it.
        live.console("player.additem 000055AB 1")
        shown = scene.send("widgets")
        (folder / "names.txt").write_text(shown, "utf-8")
        live.still("names")
        live.say("sabre:", [line.strip()[-60:] for line in shown.splitlines() if re.search("Cutlass|сабля", line)])
        session.stop(folder)
    session.say("DONE")
    heard(run)


def stop(run):
    import komp_session as session
    session.stop(RUNS / run)
    subprocess.run([*session.LOCK, "release", "--who", WHO], check=True)


def texts():
    """Russian text as shown -> line ids."""
    sys.path.insert(0, "D:/work/ai_sandbox/ConanExiles/_config/devkit")
    sys.dont_write_bytecode = True
    import locres
    table = defaultdict(set)
    for e in locres.read(str(WORK / "text/ru.locres"))[1]:
        m = re.search(r"_([0-9a-f]{8})_[^_]+_RESP(\d+)$", e.key, re.I) if e.key.startswith("LOC_RT_") else None
        if m:
            table[" ".join(e.tr.split())].add((m[1].lower()[-6:], int(m[2])))
    return table


def samples(path, rate=8000):
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(rate), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").astype("f8")


def likeness(record, sound):
    """The highest normalised cross-correlation of the sound inside the recording, 1 is the same signal."""
    import numpy as np
    if len(sound) < 800 or len(record) < len(sound):
        return 0.0, 0.0
    size = 1 << (len(record) + len(sound)).bit_length()
    cross = np.fft.irfft(np.fft.rfft(record, size) * np.conj(np.fft.rfft(sound, size)), size)[:len(record) - len(sound) + 1]
    energy = np.concatenate(([0.0], np.cumsum(record ** 2)))
    window = np.sqrt(np.maximum(energy[len(sound):] - energy[:-len(sound)], 1e-9))
    score = np.abs(cross) / (window[:len(cross)] * np.sqrt((sound ** 2).sum()) + 1e-9)
    return float(score.max()), float(score.argmax() / 8000)


def sources():
    """{language: {number of a sound: pak}}. "ru" are the voices of SynthVoiceRu, "new" those of GarikGrea, whichever is installed."""
    found = {}
    for language, paks in (("ru", [PAKS / "OblivionRemastered-Windows_P.pak"]), ("new", sorted((PAKS / "~mods").glob("*Voices*_P.pak")))):
        for pak in filter(Path.is_file, paks):
            rows = subprocess.run([REPAK, "list", str(pak)], capture_output=True, text=True, encoding="utf-8", check=True).stdout.splitlines()
            found.setdefault(language, {}).update((row.rsplit("/", 1)[1][:-4], pak) for row in rows if row.endswith(".wem"))
    return found


def heard(run):
    folder, held = RUNS / run, sources()
    cache = WORK / "sounds"
    cache.mkdir(exist_ok=True)
    russian = texts()
    lines = defaultdict(list)
    for row in (WORK / "lists/lines.tsv").read_text(encoding="utf-8").splitlines():
        name, state, _, ids = row.split("\t")
        m = re.match(r"^(.*)_([0-9a-f]{8})_(\d+)$", name)
        if m and "," not in ids:
            lines[(m[2][-6:], int(m[3]))].append((name, state, ids))

    def wav(number, language):
        target = cache / f"{number}_{language}.wav"
        if not target.exists():
            pak = PAKS / "OblivionRemastered-Windows.pak" if language == "en" else held[language][number]
            wem = target.with_suffix(".wem")
            with wem.open("wb") as f:
                subprocess.run([REPAK, "get", str(pak), f"OblivionRemastered/Content/WwiseAudio/Media/English(US)/{number}.wem"],
                               stdout=f, check=True)
            subprocess.run(["D:/work/ai_sandbox/_tools/vgmstream/app/vgmstream-cli.exe", "-o", str(target), str(wem)], check=True, capture_output=True)
            os.unlink(wem)
        return samples(target)

    report = []
    for shown in sorted(folder.glob("*.txt")):
        record = folder / (shown.stem + ".wav")
        if shown.stem not in PEOPLE or not record.exists():
            continue
        text = " ".join(shown.read_text("utf-8").split())
        found = [(line, key) for line, keys in russian.items() if len(line) > 12 and line in text for key in keys]
        # A short line such as «Да?» stands inside many others. It counts when it is the whole subtitle and the person has that voice.
        said = {" ".join(row.split("\t")[3].split()) for row in shown.read_text("utf-8").splitlines() if row.count("\t") > 2}
        short = {key for line in said if 0 < len(line) <= 12 for key in russian.get(line, ())}
        found += [(line, key) for line in said if len(line) <= 12 for key in russian.get(line, ())]
        rows = {}
        track = samples(record)
        for line, key in found:
            for name, _, number in lines.get(key, []):
                if key in short and not name.startswith(PEOPLE[shown.stem][1]):
                    continue
                for language in ["en"] + [kind for kind in held if number in held[kind]]:
                    if (number, language) not in rows:
                        rows[(number, language)] = (*likeness(track, wav(number, language)), name, line)
        best = sorted(rows.items(), key=lambda item: -item[1][0])[:3]
        report.append(f"{shown.stem}: {len(found)} spoken lines on the screen, {len(rows)} sounds compared")
        report += [f"   {score:.3f} at {at:.2f} s  {language.upper()} {name} ({number}) | {line[:80]}" for (number, language), (score, at, name, line) in best]
    print("\n".join(report))
    (folder / "heard.txt").write_text("\n".join(report) + "\n", "utf-8")


if __name__ == "__main__":
    commands = {"go": (go, 4), "stop": (stop, 3), "heard": (heard, 3)}
    if len(sys.argv) < 2 or sys.argv[1] not in commands or len(sys.argv) != commands[sys.argv[1]][1]:
        raise SystemExit(__doc__)
    commands[sys.argv[1]][0](*sys.argv[2:])
