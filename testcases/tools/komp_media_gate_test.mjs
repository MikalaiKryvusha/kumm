// The guard tools/hooks/media-gate.mjs in a repository made for this test: node testcases/tools/komp_media_gate_test.mjs. Every refusal is seen, every honest commit passes.
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import path from 'node:path';

const GATE = path.resolve(import.meta.dirname, '../../tools/hooks/media-gate.mjs');
const root = path.resolve(import.meta.dirname, '../../.work/tmp');
mkdirSync(root, { recursive: true });
const repo = mkdtempSync(path.join(root, 'media-gate-'));
const git = (...a) => execFileSync('git', ['-C', repo, ...a], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
let n = 0, bad = 0;
function commit(name, wanted, file, ...message) {
  mkdirSync(path.dirname(path.join(repo, file)), { recursive: true });
  writeFileSync(path.join(repo, file), String(n++));
  git('add', file);
  const done = spawnSync('git', ['-C', repo, 'commit', '-q', ...message.flatMap((m) => ['-m', m])], { encoding: 'utf8' });
  const passed = done.status === 0;
  if (passed !== wanted) bad++;
  console.log(passed === wanted ? 'PASS' : 'FAIL', name, passed ? 'taken' : 'refused: ' + done.stderr.split('\n')[0].slice(0, 120));
  if (!passed) git('reset', '-q');
}
try {
  git('init', '-q'); git('config', 'user.name', 'test'); git('config', 'user.email', 'test@example.invalid'); git('config', 'commit.gpgsign', 'false');
  execFileSync('node', [GATE, 'install', repo], { stdio: 'ignore' });
  commit('the first commit, a text', true, 'README.md', 'docs: begin');
  commit('a feature without a line', false, 'mods/Wheel/main.lua', 'feat: the wheel');
  commit('a file that is not there', false, 'mods/Wheel/main.lua', 'feat: the wheel', 'Media: docs/wheel.webp');
  mkdirSync(path.join(repo, 'docs'), { recursive: true }); writeFileSync(path.join(repo, 'docs/wheel.webp'), 'x');
  commit('a file that lies there', true, 'mods/Wheel/main.lua', 'feat: the wheel', 'Media: docs/wheel.webp');
  commit('none without a reason', false, 'mods/Blessing/a.esp', 'fix: blessings', 'Media: none');
  commit('none with its reason', true, 'mods/Blessing/a.esp', 'fix: blessings', 'Media: none, a change in numbers');
  commit('a debt', true, 'mods/Lamp/a.lua', 'feat: the lamp', 'Media: wait, the run of case L1');
  commit('a second debt', false, 'mods/Well/a.lua', 'feat: the well', 'Media: wait, the run of case W1');
  const sha = git('log', '--grep=the lamp', '--format=%h', '-1');
  commit('the debt is paid with nothing', false, 'docs/a.md', 'docs: the lamp', `Media-for: ${sha} docs/lamp.webp`);
  writeFileSync(path.join(repo, 'docs/lamp.webp'), 'x');
  commit('the debt is paid', true, 'docs/a.md', 'docs: the lamp', `Media-for: ${sha} docs/lamp.webp`);
  commit('the next debt', true, 'mods/Well/a.lua', 'feat: the well', 'Media: wait, the run of case W1');
  commit('a tool of the stand', true, 'testcases/a.py', 'feat: a stand');
} finally { rmSync(repo, { recursive: true, force: true }); }
console.log(bad ? `RESULT ${bad} FAILED` : 'RESULT ALL PASS');
process.exit(bad ? 1 : 0);
