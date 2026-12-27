"""Edit real 24 fps captures against absolute music marks. Render either language from the clean master."""
import argparse
import json
from pathlib import Path
import subprocess as sp
import tempfile

FPS = 24
ROOT = Path(__file__).resolve().parents[3]
GAME = Path("D:/Games/Oblivion/Oblivion_Remastered")
O = ROOT.parent / "OblivionRemastered"
STAND = Path("F:/ai_sandbox/KUMM_TEMP/film2/captures/bench")
OUTPUT = Path("F:/ai_sandbox/KUMM_TEMP/film3/films/second")
MUSIC = GAME / "OblivionRemastered/Content/Dev/ObvData/Data/Music/Special/tes4title.mp3"
LOGO = O / "github/design/assets/komp-logo-white.webp"
MASTER = "Krinik_Oblivion_040_Master_4K.mp4"
FIRST = "20261212-205647-two"
SECOND = "20261212-210949-retake"
# Music mark, source, first source frame. No desktop, no sound from the game.
EDIT = [
    (0, "title", 0), (7.97, "emerge", 32), (16.82, "water", 45), (21, "tunnel", 35),
    (25.27, "tower", 48), (33.79, "orbit", 48), (42.62, "gate", 49), (46.85, "ground", 86),
    (51.06, "street", 44), (55.30, "rain", 43), (60.09, "hill", 44),
    (68.00, "strange", 35), (77.16, "well", 47), (81.13, "stone2", 55),
    (84.90, "bridge", 36), (92.87, "azura", 43), (98.60, "snow3", 79),
    (105.30, "end", 0), (110.94, "", 0)]
TEXT = [
    (16.94,20.86,"100+ high-resolution textures reworked","Обновлено свыше 100 текстур высокого разрешения"),
    (51.18,55.16,"A reason to travel after dark","В путь после заката"),
    (68.30,76.78,"80+ mods. One adventure.","Больше 80 модов. Одно приключение."),
    (81.18,84.82,"Skills and attributes beyond 100","Навыки и характеристики выше 100"),
    (98.85,104.98,"Better lighting. 400+ new lights across Cyrodiil.","В Сиродиле зажглось свыше 400 новых огней")]
STYLE = """[Script Info]
ScriptType: v4.00+
PlayResX: 3840
PlayResY: 2160
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,Georgia,106,&H00DCEDFF,&H00FFFFFF,&H600D0B06,&H40000000,0,0,0,0,100,100,1,0,1,2.4,4,1,200,140,165,1
Style: Mark,Georgia,84,&H009AD1F5,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,0,0,0,1
Style: URL,Segoe UI,70,&H00EAF3FA,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(seconds):
    m, c = divmod(round(seconds * 100), 6000)
    return f"0:{m:02}:{c//100:02}.{c%100:02}"


def event(a, b, style, value, effect=r"{\fad(450,450)\blur0.6}"):
    return f"Dialogue: 0,{ts(a)},{ts(b)},{style},,0,0,0,,{effect}{value}\n"


def video_args(rate):
    return ["-c:v","h264_nvenc","-preset","p6","-tune","hq","-rc","vbr","-cq","13",
            "-b:v",f"{rate}M","-maxrate",f"{rate*2}M","-bufsize",f"{rate*3}M","-pix_fmt","yuv420p",
            "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709"]


def run(*args):
    sp.run(["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-y",*map(str,args)], cwd=OUTPUT, check=True)


def check(src, minimum, exact=False):
    meta = json.loads(sp.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries",
        "stream=width,height,r_frame_rate,nb_frames","-of","json",str(src)]))["streams"][0]
    n = int(meta["nb_frames"])
    if (meta["width"],meta["height"],meta["r_frame_rate"]) != (3840,2160,"24/1") or n < minimum or (exact and n != minimum):
        raise ValueError(f"{src}: {meta}")


def master():
    with tempfile.TemporaryDirectory(dir=OUTPUT) as work:
        tmp = Path(work)
        cut = []
        for i, ((at, name, start), (until, _, _)) in enumerate(zip(EDIT, EDIT[1:])):
            n = round(until*FPS)-round(at*FPS)
            target = tmp / f"part{i:02}.mp4"
            print(name, n, flush=True)
            if name in ("title", "end"):
                length = n / FPS
                begin = 1.97 if i == 0 else .44
                fade = 1.41 if i == 0 else 1.0
                text = STYLE + event(begin,length,"Mark","0.4.0",r"{\pos(1920,1510)\fad(520,0)}")
                text += event(begin,length,"URL","github.com/MikalaiKryvusha/krinik-oblivion-mod-pack",r"{\pos(1920,1640)\fad(520,0)}")
                (OUTPUT/f"{name}.ass").write_text(text,"utf-8-sig")
                fx = (f"[0:v][1:v]overlay=(W-w)/2:526,ass={name}.ass,fade=in:s=0:n=18,"
                      f"fade=out:s={n-round(fade*FPS)}:n={round(fade*FPS)-1},setsar=1[v]")
                run("-f","lavfi","-i","color=c=0x080809:s=3840x2160:r=24","-loop","1","-framerate",24,
                    "-i",LOGO,"-filter_complex",fx,"-map","[v]","-frames:v",n,*video_args(68),target)
            else:
                src = next((STAND/r/"video"/(name+".mp4") for r in (SECOND,FIRST)
                            if (STAND/r/"video"/(name+".mp4")).is_file()))
                check(src, start+n)
                fx = f"trim=start_frame={start}:end_frame={start+n},setpts=PTS-STARTPTS,setsar=1"
                if i == 1:
                    fx += ",fade=in:s=0:n=9"
                if name.startswith("snow"):
                    fx += f",fade=out:s={n-24}:n=23"
                run("-i",src,"-vf",fx,"-an","-frames:v",n,"-r",24,*video_args(68),target)
            check(target,n,True)
            cut.append(f"file '{target.name}'\n")
        listing = tmp/"edit.txt"
        listing.write_text("".join(cut),"utf8")
        run("-f","concat","-safe","0","-i",listing,"-i",MUSIC,"-map","0:v","-map","1:a",
            "-t",f"{round(EDIT[-1][0]*FPS)/FPS:.6f}","-c:v","copy","-c:a","aac","-b:a","320k",
            "-metadata","title=Krinik Oblivion Mod Pack | Cyrodiil II","-movflags","+faststart",tmp/MASTER)
        check(tmp/MASTER,round(EDIT[-1][0]*FPS),True)
        (tmp/MASTER).replace(OUTPUT/MASTER)


def render(lang):
    track = STYLE + "".join(event(a,b,"Caption",en if lang=="EN" else ru) for a,b,en,ru in TEXT)
    (OUTPUT/f"{lang}.ass").write_text(track,"utf-8-sig")
    out = OUTPUT/f"Krinik_Oblivion_040_{lang}_4K.mp4"
    print("Rendering",out,flush=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT) as work:
        pending = Path(work)/out.name
        run("-i",MASTER,"-vf","ass="+lang+".ass","-map","0:v:0","-map","0:a:0",*video_args(50),
            "-c:a","copy","-movflags","+faststart",pending)
        check(pending,round(EDIT[-1][0]*FPS),True)
        pending.replace(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("parts",choices=["master","RU","EN"],nargs="+")
    OUTPUT.mkdir(exist_ok=True,parents=True)
    for part in ap.parse_args().parts:
        if part=="master":
            master()
        else:
            render(part)
