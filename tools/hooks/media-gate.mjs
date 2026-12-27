#!/usr/bin/env node
// Pictures and films are made while a thing is built, not before the release. [OWNER] 27 December 2026 12:59 Minsk, his words: researches/oblivion/KOMP_RELEASE_NOTES.md.
//
//   media-gate.mjs commit-msg <message file>   the hook of the two pack repositories, `install` puts it there
//   media-gate.mjs stop                        the Stop hook of Claude Code in KUMM, reads its JSON from the standard input
//   media-gate.mjs list <repository> <from>    every commit a player can see since <from>, with its picture, its reason or its debt
//   media-gate.mjs install <repository> ...    writes hooks/commit-msg of each repository, an older one of another kind is refused
//
// A commit whose subject begins with feat or fix and that touches what a player sees carries one of these lines at its end:
//   Media: docs/releases/media/0.6.0/wheel.webp     the file lies on the disk, a path of the repository or a full one
//   Media: none, a change in numbers                nothing can be shown, and why
//   Media: wait, the run of case W1                 it is filmed in the next run. One such debt at a time: the next commit of this kind is refused until a commit says
//   Media-for: 1a2b3c4 docs/releases/media/0.6.0/wheel.webp
//
// @guard media-gate
// THREAT:         a release comes with few pictures, because nobody took them while the thing was built
// PROVED-AGAINST: a repository made for the test: no line, a file that is not there, a second debt, an empty reason, all refused. testcases/tools/komp_media_gate_test.mjs
// GAP:            whether the picture is beautiful, that is for the eye
// ON-REAL-PATH:   27 December 2026 13:01, a feat commit on mods/ of the public half was refused there, KUMM .work/coord19
import { execFileSync } from 'node:child_process';
import { existsSync, statSync, readFileSync, writeFileSync, chmodSync } from 'node:fs';
import path from 'node:path';

const SEEN = /^(mods\/|tools\/pack\d+\/)(?!.*(?:^|\/)(?:test_|README|version\.json))/;
const PACKS = ['D:/work/ai_sandbox/OblivionRemastered', 'D:/work/ai_sandbox/OblivionRemastered/github'];
const git = (repo, ...args) => execFileSync('git', ['-C', repo, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 1 << 27 }).trim();
const lines = (text, key) => text.split(/\r?\n/).filter((x) => x.startsWith(key + ':')).map((x) => x.slice(key.length + 1).trim());
function there(repo, file) {
  if (!file) return false;
  const entry = statSync(path.resolve(repo, file), { throwIfNoEntry: false });
  return entry?.isFile() && entry.size > 0;
}
const payment = row => /^([0-9a-f]{7,40})\s+(.+)$/i.exec(row);

/** Commits with `Media: wait` that no later `Media-for:` has paid. */
function debts(repo, ...range) {
  const log = git(repo, 'log', '--format=%H%x1f%s%x1f%b%x1e', ...range).split('\x1e').map((x) => x.trim()).filter(Boolean).map((x) => x.split('\x1f'));
  const paid = log.flatMap(([, , body]) => lines(body ?? '', 'Media-for')).map(x => payment(x)?.[1].toLowerCase()).filter(Boolean);
  return log.filter(([sha, , body]) => lines(body ?? '', 'Media').some((x) => x.startsWith('wait')) && !paid.some((p) => sha.startsWith(p)));
}

function commitMessage(file) {
  const repo = git('.', 'rev-parse', '--show-toplevel');
  const text = readFileSync(file, 'utf8').split(/\r?\n/).filter((x) => !x.startsWith('#')).join('\n');
  const no = (why) => {
    console.error(`media-gate: ${why}\n  Media: <file that lies there> · Media: none, <why> · Media: wait, <the run that films it>\n  A picture is taken while the thing is built, house rule 4a.`);
    process.exit(1);
  };
  const paid = new Set();
  for (const row of lines(text, 'Media-for')) {
    const match = payment(row);
    if (!match || !there(repo, match[2])) no(`Media-for needs a commit and a nonempty file: ${row}`);
    try {
      paid.add(git(repo, 'rev-parse', '--verify', match[1] + '^{commit}'));
    } catch { no(`Media-for: unknown or ambiguous commit ${match[1]}`); }
  }
  if (!/^(feat|fix)\b/.test(text.trimStart())) return;
  const touched = git(repo, 'diff', '--cached', '--name-only').split('\n').filter((x) => SEEN.test(x));
  if (!touched.length) return;
  const said = lines(text, 'Media');
  if (!said.length) no(`a player sees this change and no picture is named: ${touched.slice(0, 3).join(', ')}`);
  for (const row of said) {
    if (/^none\b/.test(row)) { if (row.replace(/^none[,\s]*/, '').length < 8) no('«none» wants its reason'); continue; }
    if (/^wait\b/.test(row)) {
      const owed = debts(repo, '-n', '400', 'HEAD').filter(([sha]) => !paid.has(sha));
      if (owed.length) no(`${owed[0][0]} «${owed[0][1]}» still waits for its picture, take that one first`);
      continue;
    }
    if (!there(repo, row)) no(`not a nonempty file: ${row}`);
  }
}

function stop() {
  let input = {};
  try { input = JSON.parse(readFileSync(0, 'utf8')); } catch { /* a call by hand */ }
  if (input.stop_hook_active) return;
  const owed = PACKS.filter((r) => existsSync(r)).flatMap((r) => { try { return debts(r, '--all', '--since=7.days'); } catch { return []; } });
  if (!owed.length) return;
  console.error(`media-gate: сделано и не снято: ${owed.map(([sha, subject]) => `${sha} «${subject}»`).join('; ')}. Снять в ближайшем прогоне и закрыть коммитом со строкой «Media-for: <sha> <файл>». Игра занята — записать долг в STATUS.md первой строкой.`);
  process.exit(2);
}

function list(repo, from) {
  for (const row of git(repo, 'log', '--reverse', '--format=%h%x1f%s%x1f%b%x1e', `${from}..HEAD`).split('\x1e').map((x) => x.trim()).filter(Boolean)) {
    const [sha, subject, body = ''] = row.split('\x1f');
    if (!/^(feat|fix)\b/.test(subject) || !git(repo, 'show', '--format=', '--name-only', sha).split('\n').some((x) => SEEN.test(x))) continue;
    console.log(sha, subject.slice(0, 90), '|', lines(body, 'Media').join(' · ') || 'NO PICTURE NAMED');
  }
}

function install(repos) {
  for (const repo of repos) {
    const hook = path.join(git(repo, 'rev-parse', '--path-format=absolute', '--git-common-dir'), 'hooks', 'commit-msg');
    if (existsSync(hook) && !readFileSync(hook, 'utf8').includes('media-gate.mjs')) { console.error('another hook stands there: ' + hook); process.exitCode = 1; continue; }
    writeFileSync(hook, '#!/bin/sh\nexec node "D:/work/ai_sandbox/KUMM/tools/hooks/media-gate.mjs" commit-msg "$1"\n');
    chmodSync(hook, 0o755);
    console.log('stands in', hook);
  }
}

const [mode, ...rest] = process.argv.slice(2);
if (mode === 'commit-msg') commitMessage(rest[0]);
else if (mode === 'stop') stop();
else if (mode === 'list') list(...rest);
else if (mode === 'install') install(rest);
else { console.error('media-gate.mjs commit-msg <file> | stop | list <repository> <from> | install <repository> ...'); process.exit(2); }
