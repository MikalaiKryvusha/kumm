// How well the hero hides, the game's own numbers beside those of KrinikOblivionCombat (Better Sneak 3.5).
// One source for the page stealth.html and for its check: `node stealth.cjs <MSPR.log>...` compares both rows of numbers with
// every PAIR line CombatProbe wrote in the game, the game's level and ours.
// Formula: 0x65AE210 of 1.512.105.0, GAME_ARCHITECTURE_INTERNAL_MAP.md. Numbers: SETTING lines of run c4 and the plan NEW_combat_mods.md.
const GAME = {base: -25, boots: 10, bootMult: 1, reach: 1500, outside: 1.5, run: 1.3, skill: .5, noSight: 1, light: 1.4, sleep: -10};
const MOD = {
  foot: {base: -25, boots: 14, bootMult: 1.5, reach: 2000, outside: 2.5, run: 1.3, skill: .5, noSight: .5, light: 1.4, sleep: -10},
  footWalk: {base: -30, boots: 14, bootMult: 1.5, reach: 2000, outside: 2.5, run: 1.3, skill: .5, noSight: .5, light: 1.4, sleep: -10},
  crouch: {base: -10, boots: 20, bootMult: 4, reach: 2000, outside: 1.7, run: 1.5, skill: .6, noSight: .3, light: 2.5, sleep: -10},
  crouchWalk: {base: -15, boots: 15, bootMult: 3, reach: 2000, outside: 1.5, run: 1.5, skill: .5, noSight: .2, light: 2.5, sleep: -15},
};
const SOUND = [2, 1.6, 1.6, .8, .8, .8], LIGHT = 15, FAR = -50;

const row = (mod, p) => !mod ? GAME : p.crouched ? (p.running ? MOD.crouch : MOD.crouchWalk) : p.running ? MOD.foot : MOD.footWalk;

// p: distance, light, boots, sight, chameleon, sneak, against, crouched, moving, running, outside, sleeping, loop
// ranks: the steps of KrinikOblivionCombat up to build 3, before KrinikOblivionStealth had its curve
const worth = skill => 100 * Math.log2(1 + Math.max(0, skill) / 100);
function level(mod, p) {
  const n = row(mod, p), reach = n.reach * (p.outside ? n.outside : 1);
  if (p.distance > reach) return p.loop === false ? 0 : FAR;
  const way = (reach - p.distance) / reach;
  // The hero's Sneak has one curve for his points and for the loudness of his steps. The game, and builds before Stealth, have ranks.
  const curve = mod && !p.ranks, rank = p.sneak < 25 ? 1 : p.sneak < 50 ? 2 : p.sneak < 75 ? 3 : p.sneak < 100 ? 4 : 5;
  const loud = !p.crouched ? SOUND[0] : curve ? SOUND[1] * (SOUND[5] / SOUND[1]) ** (worth(p.sneak) / 100) : SOUND[rank];
  const noise = p.moving ? (n.boots + n.bootMult * p.boots) * (p.running ? n.run : 1) : 0;
  const sound = Math.max(0, noise * way * (p.sight ? 1 : n.noSight) * loud);
  let seen = Math.max(0, n.light * (LIGHT + p.light) * way * (p.sight ? 1 : 0) * (100 - p.chameleon) / 100);
  if (p.sleeping) seen = n.sleep;
  const skill = n.skill * (Math.min(100, p.against) * way - (p.crouched ? curve ? worth(p.sneak) : Math.min(100, p.sneak) : 0));
  const sum = n.base + sound + seen + skill;
  return sum > 0 && sum < 1 ? 1 : Math.trunc(sum);
}

// The farthest place where the level is above the border, in units of the game, 1.42875 cm each.
function noticed(mod, p, border = 0) {
  for (let d = 5000; d >= 0; d -= 5) if (level(mod, {...p, distance: d}) > border) return d;
  return 0;
}

if (typeof module !== "undefined") module.exports = {level, noticed, GAME, MOD};
if (typeof require !== "undefined" && require.main === module) {
  const LINE = /PAIR (\w+) flags (\w+) distance (\d+) light (-?\d+) boots (\d+) sight (\d+) chameleon (\d+) Sneak (\d+) against (\d+) .*game (-?\d+) ours (-?\d+)/;
  const off = {game: 0, mod: 0}, bad = [];
  let lines = 0, fights = 0;
  for (const file of process.argv.slice(2)) {
    const whole = require("fs").readFileSync(file, "utf8"), ranks = !/KrinikOblivionStealth 1\.0\.0 build/.test(whole);
    for (const text of whole.split("\n")) {
      const m = LINE.exec(text);
      if (!m) continue;
      const f = parseInt(m[2], 16);
      if (f & 0xB0) { ++fights; continue; }  // a fight, an attack's run, water: other rules, not on the page
      const [distance, light, boots, sight, chameleon, sneak, against, game, ours] = m.slice(3).map(Number);
      const p = {distance, light, boots, sight, chameleon, sneak, against, moving: f & 2, crouched: f & 4, running: f & 8,
        sleeping: f & 0x40, outside: f & 0x100, loop: !!(f & 1), ranks};
      ++lines;
      // The log cuts the fraction of the distance, that alone can move a level by one point.
      for (const [name, want, got] of [["game", game, level(false, p)], ["mod", ours, level(true, p)]])
        if (Math.abs(want - got) > 1) { ++off[name]; if (bad.length < 6) bad.push(`${name}: written ${want}, counted ${got}: ${m[0].slice(0, 190)}`); }
    }
  }
  console.log(`${lines} lines compared, ${fights} of a fight left out, differ: the game ${off.game}, the mod ${off.mod}`);
  bad.forEach(b => console.log(b));
  process.exit(lines && !off.game && !off.mod ? 0 : 1);
}
