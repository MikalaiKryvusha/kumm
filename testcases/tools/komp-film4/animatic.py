"""The rough cut of film 4: every shot of shots.json at its bars, on the real music, from stand-ins. For the rhythm and the captions, never for show.

  animatic.py <theme | live> [bare]        720p, 30 frames a second, into F:/ai_sandbox/KUMM_TEMP/film4/rough. bare: without the working titles in the corner
  animatic.py plates                       the captions of both languages in 4K with transparency, into film4/master/captions
  animatic.py phone <theme | live>         one frame of every shot at the width of a phone, 390, beside the cut: can the captions be read, is the hero seen

A shot that has a take in film4/takes uses it in place of the stand-in: the newest <id>_*.mp4 whose json does not say REJECTED, from the cut on.
[TESTED: 27 December 2026 · both recordings cut, the cuts found by ffmpeg lie on the bars, every frame says bt709 · six takes of the first window in it]
"""
from concurrent.futures import ThreadPoolExecutor
import io
from pathlib import Path
import subprocess as sp
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

import stage

F = Path("F:/ai_sandbox/KUMM_TEMP")
OLD, SHOTS, NOTES = F / "film3/sources", stage.KUMM / ".work/ft_047/art/screenshots/0.5.0", stage.KUMM / ".work/ft_047/github/docs/releases/media"
TAKES, FOUND = F / "film4/takes", F / "film4/ref/found"         # what this film has shot itself stands in for its own neighbours before anything older does
LOGO = Path("D:/work/ai_sandbox/OblivionRemastered/github/design/assets/komp-logo-white.webp")
FPS, W, H = 30, 1280, 720
COLOUR = "scale=in_range=auto:out_color_matrix=bt709:out_range=tv,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv"
DARK, GREY, NIGHT = "eq=brightness=-.16:saturation=.35:contrast=.8", "eq=saturation=.25:contrast=.85", "eq=brightness=-.2:saturation=.6,colorbalance=bs=.25:bm=.12"
# shot: source, second it starts at, filter
STANDINS = {
    "s01": (OLD / "square.mp4", 3, DARK), "s02": (OLD / "square.mp4", 3, ""), "s03": (OLD / "septim.mp4", 4, ""), "s04": (OLD / "chapel.mp4", 3, ""), "s05": (OLD / "town.mp4", 6, "eq=brightness=-.1"),
    "s06": (SHOTS / "bruma_stairs_1757_clean.webp", 0, ""), "s07": (OLD / "ruinsFinal4K.mp4", 3, GREY), "s08": (OLD / "ruinsFinal4K.mp4", 3, ""), "s09": (OLD / "paleBlue.mp4", 4, DARK),
    "s10": (OLD / "paleBlue.mp4", 6, "eq=brightness=.08:contrast=1.2"), "s12": (TAKES / "s24_01.mp4", 1.3, "crop=iw/1.7:ih/1.7:iw*.2:ih*.36"), "s13": (OLD / "riderC.mp4", 8, DARK), "s14": (OLD / "riderC.mp4", 14, "eq=brightness=.03"),
    "s16": (FOUND / "arch.webp", 0, ""), "s17": (OLD / "tower4kE.mp4", 3, "colorbalance=bs=.4:bm=.3"), "s18": (OLD / "lodge4kD.mp4", 5, "eq=brightness=-.22,colorbalance=rs=.3:rm=.2"), "s19": (OLD / "brumafar.mp4", 2, "eq=brightness=.04"),
    "s21": (TAKES / "x2_01.mp4", .3, ""), "s23": (NOTES / "0.4.1/magic-light.gif", 0, ""), "s24": (NOTES / "0.4.5/staff_fire.webp", 0, ""), "s25": (OLD / "arena05.mp4", 26, NIGHT + ",crop=iw/2:ih/2"),
    "s26": (TAKES / "x2_01.mp4", 4.4, ""), "s27": (TAKES / "x2_01.mp4", 8, ""), "s28": (OLD / "gateLowerO.mp4", 9, "eq=brightness=.12:contrast=1.3"),
    "s29": (OLD / "arena05.mp4", 34, NIGHT), "s30": (OLD / "eastRiver.mp4", 3, "colorbalance=rs=.12:rm=.1:bs=-.08"),
}
SERIF, SANS = "C:/Windows/Fonts/constanb.ttf", "C:/Windows/Fonts/segoeui.ttf"
LETTER = 50                 # 15 pixels at the width of a phone


def lines(text, font, wide):
    """Two lines of nearly one length read easier than a long one and a rest."""
    words = text.split()
    if font.getlength(text) <= wide:
        return [text]
    return min(([" ".join(words[:i]), " ".join(words[i:])] for i in range(1, len(words))), key=lambda pair: max(map(font.getlength, pair)))


def overlay(shot, working, file, k=1, lang=""):
    """The caption on a shade at the foot, the name of the game at the upper right, the working title at the upper left. k: 1 for the rough cut, 3 for 4K. lang: "" or "_en"."""
    w, h = W * k, H * k
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    caption, tag = shot.get("caption" + lang, ""), shot.get("tag" + lang, "")
    if caption:
        font = ImageFont.truetype(SERIF, LETTER * k)
        rows = lines(caption, font, w * .84)
        assert max(map(font.getlength, rows)) <= w * .94, shot["id"]
        top = h - (70 + 58 * len(rows)) * k
        for y in range(top - 60 * k, h):
            d.line((0, y, w, y), (0, 0, 0, min(165, int(165 * (y - top + 60 * k) / (110 * k)))))
        for i, text in enumerate(rows):
            d.text((w / 2, h - (58 + 58 * (len(rows) - 1 - i)) * k), text, (252, 246, 230), font, "mm", stroke_width=2 * k, stroke_fill=(0, 0, 0, 200))
    if tag:
        font = ImageFont.truetype(SERIF, 38 * k)
        long = font.getlength(tag)
        d.rounded_rectangle((w - long - 62 * k, 22 * k, w - 22 * k, 80 * k), 6 * k, (0, 0, 0, 150))
        d.text((w - 42 * k - long, 52 * k), tag, (252, 246, 230), font, "lm")
    if working:
        text, font = f"{shot['id']} · такт {shot['bars'][0]} · {shot['title']}", ImageFont.truetype(SANS, 18 * k)
        d.rectangle((14 * k, 12 * k, 26 * k + font.getlength(text), 38 * k), (0, 0, 0, 150))
        d.text((20 * k, 25 * k), text, (255, 214, 120), font, "lm")
    im.save(file)


def plates():
    """Every caption of both languages in 4K with transparency, and a sheet of them on grey at the width of a phone."""
    _, rows = stage.shots()
    folder, small = F / "film4/master/captions", []
    folder.mkdir(parents=True, exist_ok=True)
    for lang, name in (("", "ru"), ("_en", "en")):
        for shot in rows.values():
            if shot.get("caption" + lang) or shot.get("tag" + lang):
                file = folder / f"{shot['id']}_{name}.png"
                overlay(shot, False, file, 3, lang)
                one = Image.open(file)
                assert one.size == (3840, 2160) and one.mode == "RGBA" and one.getpixel((1920, 1000))[3] == 0, file
                grey = Image.new("RGB", one.size, (120, 124, 118))
                grey.paste(one, (0, 0), one)
                small.append(grey.resize((390, 219), Image.LANCZOS))
    sheet = Image.new("RGB", (390 * 5, 223 * ((len(small) + 4) // 5)))
    for i, one in enumerate(small):
        sheet.paste(one, (i % 5 * 390, i // 5 * 223))
    sheet.save(folder / "phone.webp", quality=90)
    print(folder, len(small), "plates")


def card(file, k=1):
    im = Image.new("RGB", (W * k, H * k), "black")
    logo = Image.open(LOGO).convert("RGBA")
    ratio = min(620 * k / logo.width, 330 * k / logo.height)
    logo = logo.resize((round(logo.width * ratio), round(logo.height * ratio)), Image.LANCZOS)
    im.paste(logo, ((im.width - logo.width) // 2, 130 * k), logo)
    d = ImageDraw.Draw(im)
    for y, size, text in ((500, 46, "0.5.0"), (590, 38, "github.com/MikalaiKryvusha/krinik-oblivion-mod-pack")):
        d.text((im.width / 2, y * k), text, (240, 236, 226), ImageFont.truetype(SERIF, size * k), "mm")
    im.save(file)


def chosen(shot_id):
    """The take for the cut: the last one that is not REJECTED, else the last of all. (file, seconds to its first frame) by the shot as it was filmed, `from` in the json moves the beginning by frames."""
    use = stage.shots()[1].get(shot_id, {}).get("use")           # [take, frames after its cut]: a piece of a long take of the battle
    if use:
        take = F / f"film4/takes/{use[0]}.mp4"
        note = stage.json.loads(take.with_suffix(".json").read_text("utf-8"))
        return take, (stage.front(note["shot"]) + use[1]) / stage.FPS
    takes = sorted((F / "film4/takes").glob(shot_id + "_*.mp4"), key=lambda p: p.stat().st_mtime)
    notes = [(t, stage.json.loads(t.with_suffix(".json").read_text("utf-8"))) for t in takes if t.with_suffix(".json").exists()]
    if not notes:
        return None
    take, note = ([n for n in notes if not n[1]["verdict"].startswith("REJECTED")] or notes)[-1]
    return take, (stage.front(note["shot"]) + note.get("from", 0)) / stage.FPS         # the take runs at 60, this cut at 30


def cut(music="theme", bare=""):
    _, rows = stage.shots()
    out = F / "film4/rough" / f"animatic_{music}{'_bare' if bare else ''}.mp4"
    file = stage.json.loads((stage.HERE / "bars.json").read_text("utf-8"))[music]["file"]
    first = stage.seconds(rows["s01"], music)[0]
    with tempfile.TemporaryDirectory(dir=stage.KUMM / ".work/tmp") as folder:
        folder = Path(folder)

        def part(shot):
            begin, long = stage.seconds(shot, music)
            a, b = round((begin - first) * FPS), round((begin - first + long) * FPS)
            top, clip = folder / f"{shot['id']}.png", folder / f"{shot['id']}.mp4"
            overlay(shot, not bare, top)
            take = chosen(shot["id"])
            if take:
                source, at, look = *take, ""
            elif "camera" in shot:
                source, at, look = STANDINS[shot["id"]]
            else:
                source, at, look = folder / "card.png", 0, "fade=t=in:st=0:d=0.4"
                card(source)
            still = source.suffix in (".webp", ".png", ".gif")
            if source.suffix in (".webp", ".gif"):
                one = Image.open(source)
                one.seek(getattr(one, "n_frames", 1) // 2)
                source = folder / f"{shot['id']}_still.png"
                one.convert("RGB").save(source)
            look = ",".join(x for x in (look, f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", f"fps={FPS}", "tpad=stop_mode=clone:stop_duration=8") if x)
            if shot["id"] == "s12":                         # half a bar of black behind the fire
                look += f",fade=t=out:st={long * .55:.3f}:d=0.12"
            sp.run(["ffmpeg", "-v", "error", "-y", *(["-loop", "1", "-t", "9"] if still else ["-ss", str(at)]), "-i", str(source), "-i", str(top), "-filter_complex",
                    f"[0:v]{look}[v];[v][1:v]overlay=format=auto:enable='lt(t,{long * shot.get('caption_until', 1) + 1 / FPS:.3f})',{COLOUR},format=yuv420p", "-frames:v", str(b - a), "-an", "-threads", "2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", *stage.BT709, str(clip)], check=True)
            return clip, b - a
        with ThreadPoolExecutor(4) as pool:
            clips = list(pool.map(part, rows.values()))
        (folder / "list.txt").write_text("".join(f"file '{c.as_posix()}'\n" for c, _ in clips), "utf-8")
        frames = sum(n for _, n in clips)
        sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(folder / "list.txt"), "-ss", f"{first:.3f}", "-t", f"{frames / FPS:.3f}", "-i", file, "-map", "0:v", "-map", "1:a",
                "-af", f"afade=t=out:st={frames / FPS - 2.2:.2f}:d=2.2", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    seen = sp.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "frame=color_space,color_primaries,color_transfer,color_range", "-of", "csv=p=0", str(out)], capture_output=True, text=True).stdout.split()
    seen = [line.strip(",") for line in seen]               # a key frame carries an empty field more
    kinds = {line: seen.count(line) for line in set(seen)}
    assert len(seen) == frames and len(kinds) == 1 and next(iter(kinds)).count("bt709") == 3, (len(seen), frames, kinds)
    print(out, frames, "frames", round(frames / FPS, 2), "s ·", kinds)


def phone(music="theme"):
    """What a phone in the hand shows: each shot at half of its length, 390 pixels wide, seven in a row."""
    _, rows = stage.shots()
    film, first, wide = F / "film4/rough" / f"animatic_{music}_bare.mp4", stage.seconds(rows["s01"], music)[0], 390
    tiles = []
    for shot in rows.values():
        begin, long = stage.seconds(shot, music)
        one = sp.run(["ffmpeg", "-v", "error", "-ss", f"{begin - first + long * .5:.3f}", "-i", str(film), "-frames:v", "1", "-vf", f"scale={wide}:-2:flags=lanczos", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True)
        tiles.append(Image.open(io.BytesIO(one.stdout)))
    high = tiles[0].height
    sheet = Image.new("RGB", (wide * 5, (high + 6) * ((len(tiles) + 4) // 5)))
    for i, tile in enumerate(tiles):
        sheet.paste(tile, (i % 5 * wide, i // 5 * (high + 6)))
    sheet.save(film.with_name(f"phone_{music}.webp"), quality=92)
    print(film.with_name(f"phone_{music}.webp"), len(tiles), "shots")


if __name__ == "__main__":
    commands = {"phone": phone, "plates": plates}
    commands[sys.argv[1]](*sys.argv[2:]) if sys.argv[1:2] and sys.argv[1] in commands else cut(*sys.argv[1:])
