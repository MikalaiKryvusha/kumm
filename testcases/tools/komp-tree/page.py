"""The page of the tree for the phone of KRINIK: page.py RUN   takes the 4K stills of the run, writes mesto.html of port 50991.

One block for a place on the square. A place has hours, an hour has views, two buttons turn them, far views first. A still that is not there
is left out, a view that shows a wall instead of the tree stands in DROP.
"""
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import sys
from pathlib import Path

RUN = sys.argv[1]
SHOTS = Path("D:/work/ai_sandbox/KUMM/.work/plays")/RUN
OUT = Path("F:/ai_sandbox/KUMM_TEMP/film4/master/phone")
VIEWS = [("nebo_vostok", "издалека, сверху, со стороны ворот"), ("nebo_yug", "издалека, сверху, с юга"), ("nebo_sever", "издалека, сверху, с севера"), ("nebo_zapad", "издалека, сверху, с запада"),
         ("ot_vorot", "от городских ворот"), ("s_verhney", "с верхней площади"), ("ot_chasovni", "со ступеней часовни"), ("s_severa", "с северной улицы"), ("s_yuga", "с южной улицы"),
         ("sprava", "ближе, справа"), ("sleva", "ближе, слева"), ("blizko", "вблизи"), ("podarki", "подарки")]
HOURS = [("noch", "ночь"), ("den", "день")]
DROP = {"1": {"nebo_zapad", "s_severa", "s_yuga", "stena"}, "4": {"stena"}, "7": {"nebo_sever", "nebo_yug", "s_severa", "s_yuga", "sleva", "stena"}, "8": {"s_severa", "s_yuga", "stena"}}
PLACES = [
    ("1", "У большого костра", "Справа от ворот, на снегу между костром и домом. Крыша дома свободна."),
    ("2", "Посреди нижней площади", "Прямо перед воротами. Ель встречает каждого, кто входит в город."),
    ("3", "На скале над площадью", "На возвышении у большого дома. Ель видна отовсюду, даже с дальних улиц."),
    ("4", "На площади перед часовней", "Перед ступенями, между жаровней и статуей. Ветви не достают ни до огня, ни до стен, скамеек под елью нет."),
    ("5", "Напротив часовни", "На верхней площади, между статуей и большим домом."),
    ("7", "У чердачного окна большого дома", "Ближе к дому, на снежном склоне. Крыша и стены свободны, подарки лежат вдоль снега."),
    ("8", "У крыльца большого дома", "Тот же дом со стороны ворот: снежный бугор над площадью. Ель видна каждому, кто входит в город."),
    ("6", "У таверны", "На нижней площади слева от ворот, возле таверны."),
]
KEEP = ("7", "4", "1", "8")      # the three KRINIK left, 1 January 2027, 14:17, 8 is offered beside 7
PLACES = sorted((p for p in PLACES if p[0] in KEEP), key=lambda p: KEEP.index(p[0]))
NOTE = sys.argv[2] if len(sys.argv) > 2 else ""


def small(name):
    src, out = SHOTS/f"{name}.webp", OUT/f"el_{name}.webp"
    if not src.exists():
        return None
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src), "-vf", "scale=1920:-2:flags=lanczos", "-quality", "86", str(out)], check=True)
    return f"{out.name}?{int(src.stat().st_mtime)}"


with ThreadPoolExecutor(8) as pool:
    made = {(n, h, v): pool.submit(small, f"m{n}_{h}_{v}") for n, *_ in PLACES for h, _ in HOURS for v, _ in VIEWS if v not in DROP.get(n, ())}
places = []
for n, title, text in PLACES:
    series = {word: [[made[n, h, v].result(), said] for v, said in VIEWS if (n, h, v) in made and made[n, h, v].result()] for h, word in HOURS}
    if series := {word: rows for word, rows in series.items() if rows}:
        places.append([n, title, text, series])
html = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Рождественская ель на площади Брумы · Krinik Oblivion</title>
<style>
body{margin:0;background:#14120f;color:#efe6d3;font:17px/1.55 Georgia,serif;overflow-wrap:anywhere}
main{max-width:1100px;margin:0 auto;padding:20px 16px 56px}
h1{font-size:27px;margin:0 0 6px}h2{font-size:22px;margin:38px 0 8px}
p{margin:10px 0}.when{color:#a99c80;font-size:15px}
.letter{color:#e0b464}
.view{position:relative;touch-action:pan-y}
.view img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:6px;display:block;background:#000}
.hours{display:flex;gap:10px;margin:0 0 8px}
.hours button{flex:1;height:44px;font:17px Georgia,serif;color:#efe6d3;background:#2a241a;border:1px solid #6b5a36;border-radius:8px;cursor:pointer}
.hours button[aria-pressed=true]{background:#e0b464;color:#14120f;border-color:#e0b464}
.bar{display:flex;align-items:center;gap:12px;margin-top:8px}
.bar button{flex:0 0 64px;height:52px;font-size:26px;line-height:1;color:#14120f;background:#e0b464;border:0;border-radius:8px;cursor:pointer}
.bar button:active{background:#f0cc86}
button:focus-visible{outline:3px solid #efe6d3}
.bar span{flex:1;text-align:center;font-size:16px}
.ask{margin-top:36px;padding:14px 16px;border:1px solid #6b5a36;border-radius:8px;background:#1d1a14}
</style>
</head>
<body>
<main>
<h1>Ель на главной площади Брумы</h1>
<p class="when">Снято 1 января 2027 года в игре с вашей графикой. Кнопки под кадром меняют ракурс, на телефоне кадр можно листать пальцем. @NOTE@</p>
<div id="places"></div>
<div class="ask"><p>Все места входят в мод, каждый год игроку выпадает одно из них. Если где-то ель стоит плохо, напишите номер.</p></div>
</main>
<script>
const PLACES = @PLACES@;
const root = document.getElementById('places');
for (const [letter, title, text, series] of PLACES) {
  const box = document.createElement('section'), hours = Object.keys(series);
  box.innerHTML = `<h2><span class="letter">${letter}.</span> ${title}</h2><p>${text}</p><div class="hours"></div><div class="view"><img alt=""></div>
    <div class="bar"><button aria-label="Предыдущий ракурс">‹</button><span></span><button aria-label="Следующий ракурс">›</button></div>`;
  const img = box.querySelector('img'), said = box.querySelector('.bar span'), [back, next] = box.querySelectorAll('.bar button'), row = box.querySelector('.hours');
  let hour = hours[0], at = 0, from = null;
  const show = (n) => {
    const shots = series[hour];
    at = (n + shots.length) % shots.length;
    img.src = shots[at][0];
    img.alt = `${title}: ${shots[at][1]}`;
    said.textContent = `${at + 1} из ${shots.length} · ${shots[at][1]}`;
    for (const b of row.children) b.setAttribute('aria-pressed', b.textContent === hour);
    const ahead = new Image(); ahead.src = shots[(at + 1) % shots.length][0];
  };
  for (const h of hours) {
    const b = document.createElement('button');
    b.textContent = h;
    b.onclick = () => { const word = series[hour][at][1]; hour = h; const same = series[h].findIndex((s) => s[1] === word); show(same < 0 ? 0 : same); };
    row.append(b);
  }
  if (hours.length < 2) row.style.display = 'none';
  back.onclick = () => show(at - 1);
  next.onclick = () => show(at + 1);
  const view = box.querySelector('.view');
  view.addEventListener('touchstart', (e) => { from = e.touches[0].clientX; }, { passive: true });
  view.addEventListener('touchend', (e) => { const way = e.changedTouches[0].clientX - from; if (Math.abs(way) > 40) show(at + (way < 0 ? 1 : -1)); }, { passive: true });
  show(0);
  root.append(box);
}
</script>
</body>
</html>
""".replace("@PLACES@", json.dumps(places, ensure_ascii=False)).replace("@NOTE@", NOTE)
(OUT/"mesto.html").write_text(html, "utf8", newline="\n")
print({p[0]: {k: len(v) for k, v in p[3].items()} for p in places})
