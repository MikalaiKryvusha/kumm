"""The film itself: 3840 x 2160, 60 frames a second, from the takes alone, in both languages. The bars and the choice of the takes are those of animatic.py.

  master.py missing                        the shots that have no accepted take yet
  master.py motion <take>                  twelve frames in a row of a take between its cuts, <take>_motion.webp beside it. To be looked at before a take is accepted
  master.py seen <take> <claude | codex> <yes | no> <words>      what the twelve frames show: feet, falls, jerks, the way of a spell, what the hit ones do afterwards, what the caption covers. Without it a take does not count.
                                           Each writes his own into .work/film4/seen/<take>_<who>.txt, neither writes that of the other
  master.py <ru | en> <theme | live> [draft]      into F:/ai_sandbox/KUMM_TEMP/film4/master/film4_<language>_<music>.mp4. draft: stand-ins fill the holes, the name says draft

The sound of the game lies in film4/sound/mix_<music>.wav, made to the length of the film. It is laid anew with every cut.
[TESTED: 27 December 2026 · the draft in Russian on the theme, 4188 frames, -13.4 LUFS, stand-ins in twelve shots] [NOT-TESTED: the English one, the sound of the game]
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as sp
import sys
import tempfile

import animatic
import mix as sounds
import stage

RATE, LOUD = 60, -14            # frames a second, LUFS, what YouTube plays without turning it down
OUT = animatic.F / "film4/master"
SEEN = stage.KUMM / ".work/film4/seen"
CODE = ["-c:v", "hevc_nvenc", "-preset", "p7", "-tune", "hq", "-rc", "vbr", "-cq", "17", "-b:v", "0", "-pix_fmt", "yuv420p", "-tag:v", "hvc1", "-video_track_timescale", "60000", *stage.BT709]
FADE = .25                      # a line comes and goes in a quarter of a second


def missing():
    """Ids of the shots without a take that may stand in the film."""
    out = []
    for key, shot in stage.shots()[1].items():
        if "camera" in shot:
            found = animatic.chosen(key)
            note = found and stage.json.loads(found[0].with_suffix(".json").read_text("utf-8"))
            if not found or note["verdict"].startswith("REJECTED") or not both(found[0].stem):
                out.append(key)
    return out


def both(take):
    """His order of 18:04: every shot has to satisfy Claude and Codex, each has watched it move and says what he saw. Their two words are the verdict, that of the man who filmed counts for nothing."""
    said = [SEEN / f"{take}_{who}.txt" for who in ("claude", "codex")]
    return all(f.exists() and (word := f.read_text("utf-8")).startswith("yes ") and len(word) >= 60 for f in said)


def motion(name):
    """Nikolai, 27 December 2026: skeletons that stand on alive behind the blast, a hero who falls off the ruins. Three stills of each take had shown neither."""
    take = animatic.TAKES / f"{name}.mp4"
    shot = stage.json.loads(take.with_suffix(".json").read_text("utf-8"))["shot"]
    long, sheet = stage.length(shot) / stage.FPS, take.with_name(name + "_motion.webp")
    sp.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{stage.front(shot) / stage.FPS:.3f}", "-t", f"{long:.3f}", "-i", str(take), "-vf", f"fps={12 / long:.4f},scale=480:-1,tile=4x3:padding=4", "-frames:v", "1", str(sheet)], check=True)
    print(sheet)


def seen(name, who, verdict, *words):
    assert who in ("claude", "codex") and verdict in ("yes", "no")
    said = verdict + " " + " ".join(words)
    assert (animatic.TAKES / f"{name}_motion.webp").exists(), "the twelve frames have not been made: motion.py " + name
    assert len(said) >= 60, "say what the frames show, not that they are fine"
    SEEN.mkdir(parents=True, exist_ok=True)
    (SEEN / f"{name}_{who}.txt").write_text(said, "utf-8")
    print(name, who, said)


def spans(rows, music):
    """[(shot, its frames in the film)]. The cuts are rounded from the first beat on, so no error adds up."""
    first = stage.seconds(rows["s01"], music)[0]
    out = []
    for shot in rows.values():
        begin, long = stage.seconds(shot, music)
        out.append((shot, round((begin - first + long) * RATE) - round((begin - first) * RATE)))
    return first, out


def same_line(rows, key, lang):
    """Does the caption go on from the shot before, and into the next one: then it does not fade at that cut."""
    ids, field = list(rows), "caption" + lang
    at, text = ids.index(key), rows[key].get(field)
    before = at > 0 and rows[ids[at - 1]].get(field) == text and rows[ids[at - 1]].get("caption_until", 1) == 1
    after = at + 1 < len(ids) and rows[ids[at + 1]].get(field) == text and rows[key].get("caption_until", 1) == 1
    return before, after


def film(language, music="theme", draft=""):
    lang = {"ru": "", "en": "_en"}[language]
    holes = missing()
    assert draft or not holes, f"no accepted take: {holes}"
    _, rows = stage.shots()
    first, plan = spans(rows, music)
    out = OUT / f"film4_{language}_{music}{'_draft' if draft else ''}.mp4"
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=animatic.F / "film4") as folder:
        folder = Path(folder)

        def part(job):
            shot, frames = job
            key, long = shot["id"], frames / RATE
            clip, take = folder / f"{key}.mp4", animatic.chosen(key)
            if take:
                head = ["-ss", f"{take[1]:.4f}", "-i", str(take[0])]
                look = "null"
            elif "camera" in shot:
                source, at, look = animatic.STANDINS[key]
                still = source.suffix != ".mp4"
                if still:
                    one = animatic.Image.open(source)
                    one.seek(getattr(one, "n_frames", 1) // 2)
                    source = folder / f"{key}_still.png"
                    one.convert("RGB").save(source)
                head = [*(["-loop", "1", "-t", "9"] if still else ["-ss", str(at)]), "-i", str(source)]
                look = look or "null"
            else:
                source = folder / "card.png"
                animatic.card(source, 3)
                head, look = ["-loop", "1", "-t", "9", "-i", str(source)], "fade=t=in:st=0:d=0.5"
            look += f",scale=3840:2160:force_original_aspect_ratio=increase:flags=lanczos,crop=3840:2160,fps={RATE},tpad=stop_mode=clone:stop_duration=8"
            if key == "s12":
                look += f",fade=t=out:st={long * .55:.3f}:d=0.12"
            graph, more, last = f"[0:v]{look}[v]", [], "[v]"
            if shot.get("caption" + lang):
                top = folder / f"{key}.png"
                animatic.overlay(shot, False, top, 3, lang)
                before, after = same_line(rows, key, lang)
                end = long * shot.get("caption_until", 1)
                fades = ([] if before else [f"fade=t=in:st=0:d={FADE}:alpha=1"]) + ([] if after else [f"fade=t=out:st={end - FADE:.3f}:d={FADE}:alpha=1"])
                more = ["-loop", "1", "-t", f"{long + 1:.3f}", "-r", str(RATE), "-i", str(top)]
                graph += f";[1:v]{','.join(['format=rgba', *fades])}[c];[v][c]overlay=format=auto[o]"
                last = "[o]"
            graph += f";{last}{animatic.COLOUR},format=yuv420p[f]"
            sp.run(["ffmpeg", "-v", "error", "-y", *head, *more, "-filter_complex", graph, "-map", "[f]", "-frames:v", str(frames), "-an", *CODE, str(clip)], check=True)
            return clip
        with ThreadPoolExecutor(3) as pool:                         # the coder of the card takes three streams without a queue
            clips = list(pool.map(part, plan))
        (folder / "list.txt").write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), "utf-8")
        total = sum(n for _, n in plan)
        score = stage.json.loads((stage.HERE / "bars.json").read_text("utf-8"))[music]["file"]
        mix = animatic.F / f"film4/sound/mix_{music}.wav"
        sounds.write(music)                                 # laid anew every time: an older one was laid for other cuts
        layers = ["-ss", f"{first:.3f}", "-i", score] + (["-i", str(mix)] if mix.exists() else [])
        tail = f"afade=t=out:st={total / RATE - 2.2:.2f}:d=2.2,loudnorm=I={LOUD}:TP=-1.5:LRA=11,aresample=48000"
        sound = f"[1:a][2:a]amix=inputs=2:duration=first:normalize=0,{tail}[a]" if mix.exists() else f"[1:a]{tail}[a]"
        sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(folder / "list.txt"), *layers, "-filter_complex", sound, "-map", "0:v", "-map", "[a]", "-t", f"{total / RATE:.3f}",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", "-video_track_timescale", "60000", str(out)], check=True)
    ask = ["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=width,height,nb_read_packets,avg_frame_rate,color_space,color_range", "-of", "default=nw=1:nk=1", str(out)]
    seen = sp.run(ask, capture_output=True, text=True, check=True).stdout.split()
    up, down = map(int, next(w for w in seen if "/" in w).split("/"))          # the joints of the clips are rounded, the mean is 60.005
    assert {"3840", "2160", "tv", "bt709", str(total)} <= set(seen) and abs(up / down - RATE) < .02, (total, seen)
    print(out, total, "frames", round(total / RATE, 2), "s", round(out.stat().st_size / 1e6), "MB", "" if mix.exists() else "· MUSIC ALONE, no sound of the game", f"· stand-ins: {holes}" if holes else "")


if __name__ == "__main__":
    if sys.argv[1:2] == ["missing"]:
        print("without an accepted take:", missing())
    elif sys.argv[1:2] and sys.argv[1] in ("motion", "seen"):
        {"motion": motion, "seen": seen}[sys.argv[1]](*sys.argv[2:])
    elif sys.argv[1:2] and sys.argv[1] in ("ru", "en"):
        film(*sys.argv[1:])
    else:
        sys.exit(__doc__)
