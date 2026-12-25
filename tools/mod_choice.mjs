// mod_choice.mjs: one page where the owner answers "want" or "do not want" to a list of mods.
//
//   node tools/mod_choice.mjs <texts.json> <mods.json> --out <decision.json> [--port N] [--no-open]
//
// texts.json  title, intro and groups; a mod is [id, advice yes|doubt|no, what the player gets, comment of the agent]
// mods.json   public data of Nexus for the same ids: modId, name, pictureUrl, endorsements, updatedAt
// decision    { document, by, at, done, comment, choices: { id: { choice: "want"|"no"|"", comment } } }, rewritten on every change
//
// The look is the page of offers of 23 December 2026 (researches/oblivion/nexus_offers_ru.html), he asked for the same kind of page on
// 25 December 2026 13:14. The interview contour shows one column with letters, 42 cards want a grid, so the page has a server of its own.
// The process ends with 0 when he presses the button of the end. It listens on 127.0.0.1 only and accepts a write from its own page alone.
// [TESTED: 2026-12-25 13:20 · C1 to C7 on the real 42 mods, testcases/reports/2026-12-25_mod_choice_page.md]
import { createServer } from 'node:http';
import { readFileSync, writeFileSync, renameSync, existsSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { resolve } from 'node:path';

const args = process.argv.slice(2);
const flag = (name) => { const i = args.indexOf(name); return i < 0 ? null : args[i + 1]; };
const [textsPath, modsPath] = args;
const out = flag('--out');
if (!textsPath || !modsPath || !out) { console.error('usage: mod_choice.mjs <texts.json> <mods.json> --out <decision.json> [--port N] [--no-open]'); process.exit(1); }

const texts = JSON.parse(readFileSync(textsPath, 'utf8'));
const nexus = new Map(JSON.parse(readFileSync(modsPath, 'utf8')).map((m) => [m.modId, m]));
const ids = texts.groups.flatMap((g) => g.mods.map((m) => m[0]));
if (new Set(ids).size !== ids.length) throw new Error('a mod stands twice in the texts');
const lost = ids.filter((id) => !nexus.get(id)?.name);
if (lost.length) throw new Error('no data of Nexus for ' + lost.join(', '));

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const ADVICE = { yes: 'советую взять', doubt: 'сомневаюсь', no: 'советую не брать' };
const day = (iso) => `${iso.slice(8, 10)}.${iso.slice(5, 7)}.${iso.slice(0, 4)}`;

const card = ([id, advice, what, comment]) => {
  const m = nexus.get(id);
  return `<article class="${advice}" data-id="${id}"><img loading="lazy" referrerpolicy="no-referrer" src="${esc(m.pictureUrl)}" alt=""><div>
<h3><a href="https://www.nexusmods.com/oblivionremastered/mods/${id}" target="_blank" rel="noreferrer">${esc(m.name)}</a> <span>${id}</span></h3>
<p>${esc(what)}</p><p class="advice"><b>Мой комментарий, ${ADVICE[advice]}.</b> ${esc(comment)}</p>
<div class="pick" role="radiogroup" aria-label="${esc(m.name)}"><label><input type="radio" name="m${id}" value="want"><span>Хочу</span></label><label><input type="radio" name="m${id}" value="no"><span>Не хочу</span></label>
<input type="text" placeholder="Ваш комментарий" aria-label="Ваш комментарий"></div>
<footer>одобрений ${m.endorsements}, обновлён ${day(m.updatedAt)}</footer></div></article>`;
};

const page = () => `<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(texts.title)}</title><style>
:root{color-scheme:dark;--bg:#141414;--card:#1e1e1e;--text:#efefef;--soft:#b5b5b5;--line:#3a3a3a;--accent:#338ced;--yes:#4f9d5b;--doubt:#d7a94b;--no:#c25b52}
@media (prefers-color-scheme:light){:root{color-scheme:light;--bg:#f6f5f2;--card:#fff;--text:#191919;--soft:#555;--line:#d6d3cc;--accent:#1f6fca;--yes:#2f7d3c;--doubt:#946500;--no:#a83a31}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:19px/1.45 "Segoe UI",system-ui,sans-serif}main{max-width:1760px;margin:0 auto;padding:28px 24px 130px}
h1{font-size:33px;margin:0 0 6px}h2{font-size:26px;margin:38px 0 4px}.soft{color:var(--soft);margin:0 0 14px;max-width:1050px}
section{display:grid;grid-template-columns:repeat(auto-fill,minmax(600px,1fr));gap:16px}article{display:grid;grid-template-columns:210px 1fr;gap:18px;background:var(--card);border:1px solid var(--line);border-left:5px solid var(--line);border-radius:8px;padding:14px}
article.yes{border-left-color:var(--yes)}article.doubt{border-left-color:var(--doubt)}article.no{border-left-color:var(--no)}article>div{display:flex;flex-direction:column;min-width:0}
article>img{width:210px;height:140px;object-fit:cover;border-radius:5px;background:#000}h3{font-size:20px;line-height:1.3;margin:0 0 6px}h3 span{color:var(--soft);font-weight:400;font-size:16px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}article p{margin:0 0 8px}.advice{color:var(--soft)}.advice b{font-weight:600}.yes .advice b{color:var(--yes)}.doubt .advice b{color:var(--doubt)}.no .advice b{color:var(--no)}
.pick{display:flex;flex-wrap:wrap;gap:10px;margin-top:auto;padding-top:6px}.pick label{cursor:pointer}.pick input[type=radio]{position:absolute;opacity:0}
.pick label span{display:block;min-width:104px;text-align:center;padding:9px 18px;border:1px solid var(--line);border-radius:7px}.pick label:hover span{border-color:var(--accent)}
.pick input:focus-visible+span{outline:3px solid var(--accent);outline-offset:2px}.pick input[value=want]:checked+span{background:var(--yes);border-color:var(--yes);color:#fff}.pick input[value=no]:checked+span{background:var(--no);border-color:var(--no);color:#fff}
.pick input[type=text],textarea{flex:1 1 180px;min-width:0;font:inherit;color:inherit;background:transparent;border:1px solid var(--line);border-radius:7px;padding:8px 12px}textarea{width:100%;max-width:1050px;min-height:96px}
footer{color:var(--soft);font-size:15px;margin-top:8px}
#bar{position:fixed;left:0;right:0;bottom:0;background:var(--card);border-top:1px solid var(--line);padding:12px 24px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:center}
button{font:inherit;padding:10px 24px;border-radius:7px;border:0;background:var(--accent);color:#fff;cursor:pointer}#state.bad{color:var(--no);font-weight:600}
@media (max-width:700px){section{grid-template-columns:1fr}article{grid-template-columns:1fr}article>img{width:100%;height:190px}}
</style></head><body><main><h1>${esc(texts.title)}</h1><p class="soft">${esc(texts.intro)}</p>
${texts.groups.map((g) => `<h2>${esc(g.title)}</h2>${g.note ? `<p class="soft">${esc(g.note)}</p>` : ''}<section>${g.mods.map(card).join('')}</section>`).join('\n')}
<h2>Комментарий ко всей подборке</h2><textarea id="all" placeholder="Например, другой порядок версий"></textarea></main>
<div id="bar"><span id="count"></span><span id="state"></span><button id="copy" hidden>Скопировать для чата</button><button id="done">Готово</button></div>
<script>
const START=${JSON.stringify(existsSync(out) ? JSON.parse(readFileSync(out, 'utf8')) : { choices: {}, comment: '' }).replace(/</g, '\\u003c')};
const $=(id)=>document.getElementById(id),cards=[...document.querySelectorAll('article')];
const put=(d)=>{for(const c of cards){const x=(d.choices||{})[c.dataset.id];if(!x)continue;const r=c.querySelector('input[value="'+x.choice+'"]');if(r)r.checked=true;c.querySelector('input[type=text]').value=x.comment||''}$('all').value=d.comment||''};
const take=()=>{const choices={};for(const c of cards){const choice=c.querySelector('input:checked')?.value||'',comment=c.querySelector('input[type=text]').value.trim();if(choice||comment)choices[c.dataset.id]={choice,comment}}return{choices,comment:$('all').value.trim()}};
const say=(t,bad)=>{$('state').textContent=t;$('state').className=bad?'bad':'';$('copy').hidden=!bad};
const count=()=>{const v=Object.values(take().choices);$('count').textContent='Хочу: '+v.filter(x=>x.choice==='want').length+' · Не хочу: '+v.filter(x=>x.choice==='no').length+' · Без ответа: '+(cards.length-v.filter(x=>x.choice).length)};
let line=Promise.resolve();
const save=(done)=>{count();const d=take();localStorage.setItem('mod_choice',JSON.stringify(d));
 return line=line.then(async()=>{try{const r=await fetch('/save',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({...d,done:!!done})});if(!r.ok)throw 0;say(done?'Готово, ответы записаны. Страницу можно закрыть.':'Сохранено');return true}
 catch{say('Агент сейчас не слышит страницу. Ответы остались здесь, их можно скопировать в чат.',true);return false}})};
let timer;document.addEventListener('input',(e)=>{clearTimeout(timer);if(e.target.type==='radio')save();else timer=setTimeout(save,600)});
$('done').addEventListener('click',()=>{clearTimeout(timer);save(true)});
$('copy').addEventListener('click',async()=>{const d=take(),n=(k)=>Object.entries(d.choices).filter(([,x])=>x.choice===k).map(([i])=>i).join(', ');
 const notes=Object.entries(d.choices).filter(([,x])=>x.comment).map(([i,x])=>i+': '+x.comment).join('; ');await navigator.clipboard.writeText('Хочу: '+n('want')+'. Не хочу: '+n('no')+'. '+notes+' '+d.comment);$('copy').textContent='Скопировано'});
put(START);count();
</script></body></html>`;

const clean = (s) => String(s ?? '').slice(0, 4000);
function record(d) {
  const choices = {};
  for (const id of ids) {
    const x = d.choices?.[id];
    if (x) choices[id] = { choice: ['want', 'no'].includes(x.choice) ? x.choice : '', comment: clean(x.comment) };
  }
  const now = new Date();
  const doc = { document: textsPath.replaceAll('\\', '/'), by: 'Mikalai Kryvusha (KOT KRINIK)', at: now.toISOString(), atHuman: now.toLocaleString('ru-RU'), done: d.done === true, comment: clean(d.comment), choices };
  // Written beside and renamed: a stop in the middle leaves the answers of the click before.
  writeFileSync(out + '.new', JSON.stringify(doc, null, 2) + '\n', 'utf8');
  renameSync(out + '.new', out);
  return doc;
}

const server = createServer((req, res) => {
  const own = `http://127.0.0.1:${server.address().port}`;
  if (req.method === 'GET' && req.url === '/') { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }); return res.end(page()); }
  if (req.method !== 'POST' || req.url !== '/save' || req.headers.origin !== own) { res.writeHead(404); return res.end(); }
  const chunks = []; let size = 0;
  req.on('data', (c) => { size += c.length; if (size > 1e6) req.destroy(); else chunks.push(c); });
  req.on('end', () => {
    try {
      const doc = record(JSON.parse(Buffer.concat(chunks).toString('utf8')));
      res.writeHead(200, { connection: 'close' }); res.end('ok');
      const v = Object.values(doc.choices);
      console.log(`${doc.atHuman} want ${v.filter((x) => x.choice === 'want').length}, no ${v.filter((x) => x.choice === 'no').length} of ${ids.length}${doc.done ? ', done' : ''}`);
      if (doc.done) setTimeout(() => process.exit(0), 500);
    } catch (e) { console.error('not saved: ' + e.message); res.writeHead(500); res.end(); }
  });
});
server.listen(Number(flag('--port') ?? 0), '127.0.0.1', () => {
  const url = `http://127.0.0.1:${server.address().port}/`;
  console.log(`page ${url} · ${ids.length} mods · answers go to ${resolve(out)}`);
  if (!args.includes('--no-open')) spawn('cmd', ['/c', 'start', '', url], { detached: true, stdio: 'ignore', windowsHide: true }).unref();
});
