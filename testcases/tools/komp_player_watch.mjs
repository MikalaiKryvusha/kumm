// Waits for a word of a stranger on GitHub: a new issue or comment in our pack repository, or an answer of LTSharpe
// in the five issues we wrote. Prints one line per event and exits, so a background task wakes the coordinator once.
//   node testcases/tools/komp_player_watch.mjs [--since <ISO>] [--minutes 115] [--every 120] [--once]
// Exit: 0 something came, 2 nothing came in the time, 3 GitHub did not answer in the last round.
import { execFileSync } from 'node:child_process';

const arg = (name, fallback) => { const i = process.argv.indexOf(name); return i < 0 ? fallback : process.argv[i + 1]; };
const once = process.argv.includes('--once');
const since = new Date(arg('--since', new Date().toISOString())).toISOString().replace(/\.\d+Z$/, 'Z');
const until = Date.now() + Number(arg('--minutes', 115)) * 60_000;
const every = Number(arg('--every', 120)) * 1000;
const PACK = 'MikalaiKryvusha/krinik-oblivion-mod-pack';
const FIX = 'LTSharpe/OblivionRemasteredPerformanceFix';
const OURS = new Set(['MikalaiKryvusha', 'github-actions[bot]']);
const asks = [
  `repos/${PACK}/issues?state=all&since=${since}&per_page=50`,
  `repos/${PACK}/issues/comments?since=${since}&per_page=50`,
  `repos/${FIX}/issues/123/comments?since=${since}&per_page=50`,
  `repos/${FIX}/issues/131/comments?since=${since}&per_page=50`,
  `repos/${FIX}/issues/136/comments?since=${since}&per_page=50`,
  `repos/${FIX}/issues/137/comments?since=${since}&per_page=50`,
  `repos/${FIX}/issues/138/comments?since=${since}&per_page=50`,
];

function round() {
  let failed = 0; const lines = [];
  for (const path of asks) {
    try {
      const rows = JSON.parse(execFileSync('gh', ['api', path], { encoding: 'utf8', timeout: 60_000, windowsHide: true, maxBuffer: 1 << 26 }));
      // `since` of GitHub filters by the update. An old issue touched by us is no news, so created_at decides.
      for (const r of rows) if (!OURS.has(r.user.login) && r.created_at >= since)
        lines.push(`${r.created_at} ${r.user.login} ${r.html_url} · ${(r.title ?? r.body ?? '').replace(/\s+/g, ' ').slice(0, 160)}`);
    } catch (e) { failed++; if (once) console.log(`GitHub did not answer: ${path.split('?')[0]} · ${String(e.message).split('\n')[0]}`); }
  }
  return { failed, lines };
}

for (;;) {
  const { failed, lines } = round();
  if (lines.length) { console.log(lines.join('\n')); process.exit(0); }
  if (once || Date.now() + every > until) {
    console.log(failed ? `nothing seen, ${failed} of ${asks.length} questions failed` : `nothing new since ${since}`);
    process.exit(failed ? 3 : 2);
  }
  await new Promise(r => setTimeout(r, every));
}
