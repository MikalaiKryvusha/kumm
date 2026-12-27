"""The sound of the game under the film, laid from the single sounds in the archives of the installed game, no start of the game and nothing on the screen of the owner.

  mix.py <theme | live>       into F:/ai_sandbox/KUMM_TEMP/film4/sound/mix_<music>.wav, as long as the film. master.py puts it under the music
  mix.py flashes              where the picture of each accepted take jumps to bright, in seconds behind its cut: there the blasts belong
  mix.py levels <theme | live>    the loudness of music and sounds bar by bar, to see where the sounds lead

SOUNDS: (shot, seconds behind its cut or "k" as a part of it, name in the archive, dB, more). more: long = seconds, a loop is laid end to end · fade = (in, out) · fx = filters of ffmpeg ·
pan = -1 to 1, or (from, to) · over = goes on behind the end of the shot · to = a shot, it lasts to the end of that one in either recording. A name with several numbers stands as name_# and takes the next one each time.
[NOT-TESTED: heard by nobody]
"""
from functools import lru_cache
import json
from pathlib import Path
import struct
import subprocess as sp
import sys
import zlib

import numpy as np

import animatic
import stage

RATE = 48000
DATA = Path("D:/Games/Oblivion/Oblivion_Remastered/OblivionRemastered/Content/Dev/ObvData/Data")
ARCHIVES = ("Oblivion - Sounds.bsa", "DLCShiveringIsles - Sounds.bsa")
OUT = animatic.F / "film4/sound"
DEEP, HALL, FAR = "asetrate=48000*.55,aresample=48000", "aecho=.8:.7:90|170|290:.45|.3|.2", "lowpass=f=900"
BOOM = "asetrate=48000*.5,aresample=48000,bass=g=8:f=70"
STEPS = (.15, .70, 1.25, 1.80)           # one step in 0.55 s, the same in s05 and s06. The last one still lies inside the shorter bars of the orchestra

SOUNDS = [
    ("s01", 0, "amb_rainstorm_lp", -20, dict(to="s02", fade=(.3, .6))), ("s01", 0, "amb_thunderdistant_01", -17, dict(long=5, fade=(.1, 2), over=True)),
    ("s01", .40, "itm_torchheld_equip", -3, {}), ("s01", .42, "spl_fireball_cast", -12, dict(fx=DEEP, long=1.6, fade=(.02, .8))), ("s01", .5, "itm_torchheld_lp", -14, dict(to="s02", fade=(.2, .3))),
    *(("s02", t, "itm_torchheld_equip", d, dict(fx=DEEP, pan=p)) for t, d, p in ((.05, -7, -.5), (.24, -8, .4), (.52, -9, -.2), (.9, -11, .5))),
    ("s03", 0, "amb_windheavy_lp", -17, dict(long=4.3, fade=(.4, .6))), ("s03", "0.40", "spl_destruction_cast", -7, dict(fx=BOOM, long=3, fade=(.05, 1.4), over=True)),
    ("s03", "0.44", "amb_firecolumn_lp", -16, dict(long=2.2, fade=(.6, .5))),
    ("s05", 0, "amb_water_river_lp", -17, dict(long=2.12, fade=(.05, .05))), ("s05", 0, "ambr_forest_crickets_lp_01", -26, dict(long=2.12, fade=(.05, .05))), *(("s05", t, "fst_stone_0#", -8, {}) for t in STEPS),
    ("s05", 0, "itm_torchheld_lp", -20, dict(to="s06", fade=(.1, .1))),
    ("s06", 0, "amb_windheavy_lp", -10, dict(long=2.12, fade=(.04, .05))), ("s06", 0, "ambr_mountain_windgust_03", -13, dict(long=2.12, fade=(.04, .1))), *(("s06", t, "fst_snow_0#", -5, {}) for t in STEPS),
    ("s07", 0, "amb_water_lake_lp", -19, dict(to="s08", fade=(.1, .2))), ("s07", .2, "ambr_bird_owl_03", -19, dict(fx=HALL)), ("s07", 0, "ambr_plains_windgust_01", -16, dict(long=2.6, fade=(.2, .8), over=True)),
    ("s08", 0, "itm_torchheld_lp", -12, dict(long=2.16, fade=(.2, .1))), ("s08", .1, "itm_torchheld_ext", -14, dict(fx=DEEP)), *(("s08", t, "fst_stone_0#", -9, dict(fx=HALL)) for t in (.3, .86, 1.42)),
    ("s09", 0, "amb_dungeon2d_lp_03", -13, dict(to="s10", fade=(.3, .1))), ("s09", 0, "amb_dungeondrip_lp_02", -14, dict(to="s10", fade=(.1, .3))),
    *(("s09", t, "fst_stone_0#", -9, dict(fx=HALL)) for t in (.2, .8, 1.4)), ("s09", 0, "itm_torchheld_lp", -21, dict(long=2.1, fade=(.1, .1))),
    ("s10", .1, "spl_fireball_cast", -5, dict(fx=HALL)), ("s10", .42, "spl_fireball_travel_lp", -7, dict(long=.6, fade=(.03, .1), fx=HALL)), ("s10", .92, "spl_fireball_hit", -1, dict(fx=HALL)),
    ("s10", .92, "spl_destruction_hit", -4, dict(fx=BOOM, long=2.4, fade=(.01, 1.6))), ("s10", 1.3, "amb_welkyndstone_lp", -8, dict(long=2.9, fade=(1.2, .3), fx=HALL)), ("s10", 1.6, "amb_chimes_hit_02", -17, dict(fx=HALL, pan=-.4)),
    ("s10", 1.4, "amb_caverumble_lp", -13, dict(long=2.8, fade=(.6, .2))), ("s10", 2.9, "npc_skeleton_idle_02", -13, dict(fx=HALL, pan=.6)),
    ("s12", 0, "spl_fireball_travel_lp", -8, dict(long=.68, fade=(.55, .02))), ("s12", .64, "spl_fireball_hit", 0, dict(over=True)), ("s12", .64, "spl_destruction_hit", 1, dict(fx=BOOM, long=2.6, fade=(.01, 1.6), over=True)),
    ("s13", 0, "amb_obelisk_heart_01", -9, dict(long=2.1, fade=(.05, .3), fx=DEEP)), ("s13", 0, "ambr_forest_windgust_02", -15, dict(long=2.6, fade=(.4, .8), over=True)), ("s13", 0, "ambr_forest_crickets_lp_02", -24, dict(to="s14", fade=(.4, .5))),
    *(("s13", t, "fst_stone_0#", -10, dict(pan=p, fx=HALL)) for t, p in ((.2, .1), (.32, -.5), (.41, .5), (.85, .1), (.97, -.5), (1.06, .5), (1.5, .1), (1.62, -.5))),
    ("s14", "0.10", "itm_torchheld_equip", -4, {}), ("s14", "0.12", "spl_fireball_cast", -14, dict(fx=DEEP, long=1.4, fade=(.02, .7))), ("s14", "0.14", "itm_torchheld_lp", -15, dict(long=3.6, fade=(.2, .3))),
    *(("s14", t, "itm_torchheld_ext", d, dict(fx=DEEP, pan=p)) for t, d, p in ((.75, -9, -.5), (1.25, -11, -.3), (2.2, -14, -.6), (2.65, -16, 0))), *(("s14", t, "fst_earth_0#", -13, {}) for t in (.4, 1.0, 1.6, 2.2, 2.8, 3.4)),
    ("s16", 0, "itm_torchheld_lp", -15, dict(long=2.15, fade=(.1, .1))), *(("s16", t, "fst_stone_0#", -9, dict(fx=HALL)) for t in (.1, .67, 1.24, 1.81)), ("s16", 0, "amb_windlight_lp", -20, dict(long=2.2, fade=(.1, .1))),
    ("s17", 0, "amb_water_lake_lp", -13, dict(long=4.3, fade=(.2, .4))), ("s17", 0, "ambr_mountain_windgust_02", -15, dict(long=4.3, fade=(.6, .8))), ("s17", .1, "amb_chimes_hit_04", -20, dict(long=4, fade=(.05, 1.5))),
    ("s19", 0, "amb_windheavy_lp", -13, dict(long=4.25, fade=(2.5, .05))), ("s19", 1.0, "ambr_mountain_windgust_09", -10, dict(long=3.25, fade=(1.4, .05))), ("s19", 2.6, "amb_thunderdistant_03", -12, dict(long=1.65, fade=(.5, .02))),
    ("s21", 0, "amb_thunder_01", -4, dict(long=4, fade=(.005, 1.6))), ("s21", 0, "amb_rainstorm_lp", -20, dict(to="s29", fade=(.1, .5))), ("s21", 0, "amb_arenacrowdcheerloud_lp", -19, dict(to="s23", fade=(.3, .3))),
    ("s21", 1.9, "amb_arenacrowdreactchant_01", -14, dict(long=4.2, fade=(.3, .8), over=True)),
    ("s23", .55, "spl_fireball_cast", -5, {}), ("s23", .6, "amb_playerfire_lp", -9, dict(long=1.6, fade=(.5, .05))),
    ("s24", 0, "spl_fireball_travel_lp", -8, dict(long=.26, fade=(.01, .02))), ("s24", .24, "spl_fireball_hit", -1, {}), ("s24", .24, "spl_destruction_hit", -2, dict(fx=BOOM, long=2, fade=(.005, 1.2))), ("s24", .5, "amb_arenacrowdreactoh_01", -10, dict(over=True)), ("s24", .1, "amb_firelarge_lp_01", -12, dict(long=1.9, fade=(.1, .3))),
    ("s25", 0, "spl_frost_cast", -5, dict(pan=-.5)), ("s25", .35, "spl_frost_travel_lp", -10, dict(long=.8, fade=(.05, .2), pan=(-.6, .4))), ("s25", .96, "spl_frost_hit", -1, {}), ("s25", .2, "spl_conjuration_cast", -7, dict(pan=.5)),
    ("s26", 0, "spl_fireball_hit", -6, dict(pan=-.6)), ("s26", .5, "amb_thunder_04", -9, dict(long=2.2, fade=(.005, .8), over=True)), *(("s26", t, "fst_stone_0#", -9, {}) for t in (.2, .8, 1.4)), ("s26", 0, "amb_arenacrowdcheerloud_lp", -17, dict(to="s28", fade=(.2, .3))),
    ("s27", .2, "spl_shock_cast", -6, {}), ("s27", .85, "spl_shock_hit", -2, dict(long=1.27, fade=(.005, .1))), ("s27", .2, "spl_conjuration_travel_lp", -13, dict(long=1.6, fade=(.2, .1))),
    ("s28", .14, "spl_fireball_hit", 1, dict(fx=BOOM)), ("s28", .14, "spl_destruction_hit", 2, dict(fx=BOOM, long=3, fade=(.005, 1.6), over=True)), ("s28", .2, "spl_shock_hit", -6, dict(fx=DEEP)),
    ("s29", .68, "spl_fireball_hit", -2, {}), ("s29", .68, "spl_destruction_hit", -3, dict(fx=BOOM, long=2.6, fade=(.005, 1.8), over=True)), ("s29", 1.0, "phy_bodyfall_h_01", -7, dict(pan=-.4)), ("s29", 1.1, "phy_bodyfall_h_02", -7, dict(pan=0)), ("s29", 1.25, "phy_bodyfall_h_03", -7, dict(pan=.4)), ("s29", 1.0, "amb_arenacrowdcheerwin", -9, dict(long=3.6, fade=(.5, 2), over=True)),
    ("s30", 0, "amb_water_lake_lp", -14, dict(to="s32", fade=(1, 3))), ("s30", .3, "ambr_forest_bird_05", -14, dict(pan=.5)), ("s30", 1.6, "ambr_forest_bird_11", -15, dict(pan=-.5)), ("s30", 0, "amb_forest_birds_day_lp_01", -23, dict(to="s32", fade=(1.4, 3))),
    ("s30", 0, "itm_torchheld_lp", -14, dict(long=2.2, fade=(.3, .2))), ("s30", "0.5", "itm_torchheld_unequip", -6, {}), ("s30", 2.6, "ambr_forest_bird_14", -15, dict(pan=.2, over=True)),
]

QUIETER = {"theme": 0, "live": -7}         # the orchestra was recorded that much lower than the theme of the game
TRIM = {"s03": 6, "s05": 7, "s06": 3, "s07": 8, "s08": 5, "s09": 6, "s10": -1, "s12": -5, "s13": -2, "s14": 0, "s16": 6, "s17": 4, "s19": 6, "s21": 2, "s24": -4, "s26": 2, "s28": -6, "s29": -4, "s30": 3}      # dB for a whole shot, set by `levels`


@lru_cache
def archive():
    out = {}
    for name in ARCHIVES:
        with (DATA / name).open("rb") as f:
            magic, version, _, flags, folders, _, _, names, _ = struct.unpack("<4s8I", f.read(36))
            assert magic == b"BSA\0" and version == 103, (magic, version)
            head = [struct.unpack("<QII", f.read(16))[1] for _ in range(folders)]
            rows = []
            for n in head:
                f.read(f.read(1)[0])
                rows += [struct.unpack("<QII", f.read(16))[1:] for _ in range(n)]
            words = f.read(names).split(b"\0")
        for word, (size, at) in zip(words, rows):
            out.setdefault(word.decode("cp1252").rsplit(".", 1)[0].lower(), (name, at, size & 0x3FFFFFFF, bool(size & 0x40000000) != bool(flags & 4)))
    return out


@lru_cache(maxsize=None)
def sound(name, fx=""):
    """Two channels of floats at 48 kHz. A single channel is laid on both."""
    file, at, size, packed = archive()[name]
    with (DATA / file).open("rb") as f:
        f.seek(at)
        body = f.read(size)
    body = zlib.decompress(body[4:]) if packed else body
    chain = "aresample=48000" + ("," + fx if fx else "")
    raw = sp.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-af", chain, "-ac", "2", "-ar", str(RATE), "-f", "f32le", "pipe:1"], input=body, capture_output=True, check=True).stdout
    return np.frombuffer(raw, "<f4").reshape(-1, 2)


def named(counters, name):
    """fst_stone_0# : the next of those that are there, always in the same order."""
    if "#" not in name:
        return name
    every = sorted(n for n in archive() if len(n) == len(name) and n.startswith(name.split("#")[0]) and n[-1].isdigit())
    counters[name] = counters.get(name, -1) + 1
    return every[counters[name] % len(every)]


def lay(music):
    """The track, and where each shot begins in it."""
    _, rows = stage.shots()
    first = stage.seconds(rows["s01"], music)[0]
    spans = {k: (stage.seconds(s, music)[0] - first, stage.seconds(s, music)[1]) for k, s in rows.items()}
    end = max(a + b for a, b in spans.values())
    track, counters = np.zeros((round(end * RATE) + 1, 2)), {}
    for shot, at, name, level, more in SOUNDS:
        begin, long = spans[shot]
        begin += float(at) * stage.length(rows[shot]) / 60 if isinstance(at, str) else at      # the take runs by its own length, the bar of the orchestra only cuts it short
        s = sound(named(counters, name), more.get("fx", ""))
        want = sum(spans[more["to"]]) - begin if "to" in more else more.get("long", len(s) / RATE)
        if not (more.get("over") or "to" in more):
            want = min(want, spans[shot][0] + long - begin)             # nothing hangs over a cut that did not ask for it
        n = round(want * RATE)
        s = (np.tile(s, (-(-n // len(s)), 1)) if n > len(s) and ("long" in more or "to" in more) else s)[:n].copy()
        into, out = more.get("fade", (.004, .06))
        for size, edge in ((round(into * RATE), 0), (round(out * RATE), 1)):
            size = min(size, len(s))
            if size:
                ramp = np.sin(np.linspace(0, np.pi / 2, size))[:, None]
                if edge:
                    s[-size:] *= ramp[::-1]
                else:
                    s[:size] *= ramp
        pan = more.get("pan", 0)
        a, b = pan if isinstance(pan, tuple) else (pan, pan)
        side = np.linspace(a, b, len(s))
        s[:, 0] *= np.sqrt((1 - side) / 2) * 1.414
        s[:, 1] *= np.sqrt((1 + side) / 2) * 1.414
        i = round(begin * RATE)
        s = s[:len(track) - i]
        track[i:i + len(s)] += s * 10 ** ((level + TRIM.get(shot, 0) + QUIETER[music]) / 20)
    return track, spans


def write(music):
    track, _ = lay(music)
    # The half bar of black behind the blast of s12 belongs to its echo alone.
    peak = np.abs(track).max()
    if peak > .89:
        track = np.tanh(track / .89) * .89             # only the blasts reach it, a soft edge instead of a clipped one
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / f"mix_{music}.wav"
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", "pipe:0", "-c:a", "pcm_s24le", str(target)], input=track.astype("<f4").tobytes(), check=True)
    print(target, f"{len(track) / RATE:.2f} s, {len(SOUNDS)} sounds, peak before the soft edge {20 * np.log10(peak):.1f} dB")


def flashes():
    for key, shot in stage.shots()[1].items():
        found = "camera" in shot and animatic.chosen(key)
        if not found:
            continue
        long = stage.seconds(shot)[1]
        raw = sp.run(["ffmpeg", "-v", "error", "-ss", f"{found[1]:.4f}", "-t", f"{long:.3f}", "-i", str(found[0]), "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "pipe:1"], capture_output=True, check=True).stdout
        light = np.frombuffer(raw, np.uint8).reshape(-1, 64 * 36).mean(1)
        jump = np.diff(light, prepend=light[0])
        best = [i for i in np.argsort(-jump)[:12] if jump[i] > 1.5]
        kept = [i for n, i in enumerate(best) if all(abs(i - j) > 8 for j in best[:n])]
        print(key, found[0].stem, "light", " ".join(f"{v:.0f}" for v in light[::12]), "· jumps", " ".join(f"{i / 60:.2f}s +{jump[i]:.0f}" for i in sorted(kept)))


def levels(music):
    track, _ = lay(music)
    rows = json.loads((stage.HERE / "bars.json").read_text("utf-8"))[music]
    raw = sp.run(["ffmpeg", "-v", "error", "-i", rows["file"], "-ac", "2", "-ar", str(RATE), "-f", "f32le", "pipe:1"], capture_output=True, check=True).stdout
    song = np.frombuffer(raw, "<f4").reshape(-1, 2)
    bars = rows["bars"]

    def db(x):
        return 10 * np.log10(np.mean(x ** 2) + 1e-9)
    for n, (a, b) in enumerate(zip(bars, bars[1:]), 1):
        i, j, o = round(a * RATE), round(b * RATE), round(bars[0] * RATE)
        print(f"bar {n:2d}  music {db(song[i:j]):6.1f}  sounds {db(track[i - o:j - o]):6.1f}  {db(track[i - o:j - o]) - db(song[i:j]):+5.1f}")


if __name__ == "__main__":
    what, *rest = sys.argv[1:] or [""]
    if what in ("theme", "live"):
        write(what)
    elif what == "flashes":
        flashes()
    elif what == "levels":
        levels(rest[0] if rest else "theme")
    else:
        raise SystemExit(__doc__)
