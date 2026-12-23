"""The page that shows Nikolai the one formula for Sneak beside today's steps: formula_page.py <folder of the stealth page>.

It takes the look and the chart code of index.html in that folder, the page he praised on 23 December 2026 at 14:41, and adds the formula
E(S) = 100 * log2(1 + S / 100). Writes formula.html there. Trigger: by hand, when the formula changes. Its picture was looked at on the day it was made.
"""
from pathlib import Path
import sys

folder = Path(sys.argv[1])
old = (folder / "index.html").read_text("utf-8")


def between(a, b):
    i = old.index(a)
    return old[i:old.index(b, i)]


style = between("<style>", "</style>").replace("--mod:#f47230}", "--mod:#f47230;--formula:#7a4fd0}").replace("--mod:#e76624}", "--mod:#e76624;--formula:#9b7bea}")
assert style.count("--formula") == 3
model = between("const GAME", "const MEASURED")
draw = between("const asked", "function scene") + between("function tip", "function bars") + between("function fill", "function skills")

HTML = """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Скрытность по одной формуле</title>
%(style)s</style>
</head>
<body class="viz-root">
<main>
  <h1>Скрытность по одной формуле</h1>
  <p>Сейчас навык работает только до 100, а часть его пользы приходит ступенями. По новой формуле каждый пункт что-то даёт: первые больше, следующие всё меньше, и предела нет.</p>
  <p><b>Навык работает как 100 · log₂(1 + навык / 100).</b> Перехода на отметке 100 нет, это одна линия от нуля.</p>

  <section class="card">
    <h2>Сколько даёт навык</h2>
    <div class="sub">По горизонтали навык героя, по вертикали то, как он работает. Сейчас линия упирается в 100 и дальше лежит.</div>
    <div class="legend"><span><i class="line" style="background:var(--mod)"></i>сейчас</span><span><i class="line" style="background:var(--formula)"></i>по формуле</span></div>
    <svg id="skill" role="img" aria-label="Как работает навык"></svg>
  </section>

  <div class="filters" role="group" aria-label="Условия">
    <label>Враг<select id="sight"><option value="1">смотрит на вас</option><option value="0">стоит спиной или за стеной</option></select></label>
    <label>Время<select id="light"><option value="99">день, открытое место</option><option value="24">ночь, открытое место</option></select></label>
    <label>Обувь<select id="boots"><option value="2">лёгкая, вес 2</option><option value="18">тяжёлая, вес 18</option></select></label>
    <label>Герой<select id="run"><option value="0">крадётся шагом</option><option value="1">крадётся бегом</option></select></label>
  </div>
  <section class="card">
    <h2>С какого расстояния враг замечает героя</h2>
    <div class="sub">Метры. Чем ниже линия, тем ближе можно подойти. Условия выбираются над графиком.</div>
    <div class="legend"><span><i class="line" style="background:var(--game)"></i>обычная игра</span><span><i class="line" style="background:var(--mod)"></i>боевой мод сейчас</span><span><i class="line" style="background:var(--formula)"></i>боевой мод по формуле</span></div>
    <svg id="way" role="img" aria-label="Расстояние, с которого замечают"></svg>
  </section>

  <section class="card">
    <h2>Громкость шагов, когда герой крадётся</h2>
    <div class="sub">За 100 %% взят шаг при навыке 0. Сейчас шаги становятся тише один раз, на отметке 50.</div>
    <div class="legend"><span><i class="line" style="background:var(--mod)"></i>сейчас</span><span><i class="line" style="background:var(--formula)"></i>по формуле</span></div>
    <svg id="steps" role="img" aria-label="Громкость шагов"></svg>
  </section>

  <section class="card">
    <h2>Во сколько раз сильнее заклинание из укрытия</h2>
    <div class="sub">«Скрытность» и «Разрушение» прокачаны одинаково. Сейчас множитель растёт ступенями и упирается в 3.</div>
    <div class="legend"><span><i class="line" style="background:var(--mod)"></i>сейчас</span><span><i class="line" style="background:var(--formula)"></i>по формуле</span></div>
    <svg id="spell" role="img" aria-label="Множитель заклинания"></svg>
  </section>

  <section class="card">
    <h2>Те же числа таблицей</h2>
    <div style="overflow-x:auto"><table id="table"></table></div>
  </section>
  <p class="sub">Все линии посчитаны по формулам, в игре новая формула ещё не проверена. Враг на графике расстояния имеет навык скрытности 20, столько у крысы. Выстрел из укрытия тоже перейдёт на эту формулу, его график появится, когда из игры будут прочитаны её собственные числа.</p>
</main>
<div id="tip" role="status"></div>
<script>
%(model)s
%(draw)s
const works = s => 100 * Math.log2(1 + Math.max(0, s) / 100);
const now = s => Math.min(100, s);
const loudNow = s => (s < 50 ? 1.6 : .8) / 1.6 * 100, loud = s => Math.pow(.5, works(s) / 100) * 100;
const quarter = s => Math.floor(s / 25) * .25, spellNow = s => Math.min(3, 1 + 2 * quarter(s)), spell = s => 1 + 2 * works(s) / 100;
// The same sum as level(true, p) with the hero's skill through the formula. Observers keep the limit of the game.
function levelFormula(p) {
  const n = row(true, p), reach = n.reach * n.outside;
  if (p.distance > reach) return FAR;
  const way = (reach - p.distance) / reach, noise = (n.boots + n.bootMult * p.boots) * (p.running ? n.run : 1);
  const sound = Math.max(0, noise * way * (p.sight ? 1 : n.noSight) * 1.6 * loud(p.sneak) / 100);
  const seen = Math.max(0, n.light * (LIGHT + p.light) * way * (p.sight ? 1 : 0));
  const sum = n.base + sound + seen + n.skill * (Math.min(100, p.against) * way - works(p.sneak));
  return sum > 0 && sum < 1 ? 1 : Math.trunc(sum);
}
const place = s => ({light: +$("light").value, boots: +$("boots").value, sight: +$("sight").value, chameleon: 0, sneak: s, against: 20, crouched: 1, moving: 1, running: +$("run").value, outside: 1, loop: true});
function noticedFormula(p) { for (let d = 5000; d >= 0; d -= 5) if (levelFormula({...p, distance: d}) > 0) return d; return 0; }
const range = (to, step, f) => Array.from({length: to / step + 1}, (_, i) => [i * step, f(i * step)]);
const round = (v, n = 0) => v.toLocaleString("ru-RU", {maximumFractionDigits: n, minimumFractionDigits: n});
const XS = [0, 50, 100, 150, 200, 250, 300, 350, 400], xname = v => "навык " + v;
function two(id, a, b, y1, ys, unit, to = 400) {
  lines($(id), {W: 1180, H: 300, x0: 0, x1: to, y0: 0, y1, xs: XS.filter(v => v <= to), ys, title: "", unit, xname,
    series: [{color: "mod", name: "сейчас", points: range(to, 1, a)}, {color: "formula", name: "по формуле", points: range(to, 1, b)}]});
}
function way() {
  const p = f => range(300, 2, s => f(place(s)) / 100);
  lines($("way"), {W: 1180, H: 320, x0: 0, x1: 300, y0: 0, y1: 40, xs: XS.filter(v => v <= 300), ys: [0, 10, 20, 30, 40], title: "", xname, unit: v => v ? round(v, 1) + " м" : "не замечает",
    series: [{color: "game", name: "обычная игра", points: p(q => noticed(false, q))}, {color: "mod", name: "мод сейчас", points: p(q => noticed(true, q))}, {color: "formula", name: "мод по формуле", points: p(noticedFormula)}]});
  const m = d => d ? round(d / 100, 1) + " м" : "не замечает";
  fill($("table"), [["Навык", "Работает как", "Громкость шагов сейчас", "По формуле", "Заклинание сейчас", "По формуле", "Замечают сейчас", "По формуле"],
    ...[0, 25, 50, 75, 100, 150, 200, 300, 400].map(s => [String(s), round(works(s)), round(loudNow(s)) + " %%", round(loud(s)) + " %%", "×" + round(spellNow(s), 1), "×" + round(spell(s), 1), m(noticed(true, place(s))), m(noticedFormula(place(s)))])]);
}
two("skill", now, works, 250, [0, 50, 100, 150, 200, 250], v => round(v));
two("steps", loudNow, loud, 100, [0, 25, 50, 75, 100], v => round(v) + " %%");
two("spell", spellNow, spell, 6, [0, 1, 2, 3, 4, 5, 6], v => "×" + round(v, 2));
for (const id of ["sight", "light", "boots", "run"]) { if (asked.get(id)) $(id).value = asked.get(id); $(id).addEventListener("input", way); }
way();
</script>
</body>
</html>
"""
(folder / "formula.html").write_text(HTML % dict(style=style, model=model, draw=draw), "utf-8", newline="\n")
print("formula.html", (folder / "formula.html").stat().st_size)
