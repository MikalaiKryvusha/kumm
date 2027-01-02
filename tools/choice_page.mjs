#!/usr/bin/env node
// A page for KRINIK's phone to switch between variants of one picture and to choose: one place on the screen, the variants change in it, so the eye sees the difference.
//   node tools/choice_page.mjs <list.json> <port>      on 127.0.0.1, the door of the phone once: tailscale serve --bg --https=PORT http://127.0.0.1:PORT
// list.json: {"title", "intro", "out": "interviews/decisions/x.json", "rows": [{"id", "title", "note", "views": ["Лицо", "Без головы"], "variants": [{"id", "name", "pictures": ["path", "path"]}]}]}
// A picture that is missing shows its words «снимок готовится», the page asks for it anew at every opening. An answer is written at once, the old one goes into "history" of the file.
// Only the addresses of this page answer a vote, a foreign origin gets 403. Work: one small file for a vote, pictures are sent as they lie.
// [TESTED: 2027-01-02 · a vote, its change, a foreign origin and a strange variant on 127.0.0.1, then the page over HTTPS · testcases/reports/2027-01-02_coord81.md#choice]
import { createServer } from 'node:http';
import { existsSync, readFileSync, renameSync, writeFileSync } from 'node:fs';

const [listFile, portWord] = process.argv.slice(2);
const port = Number(portWord);
if (!listFile || !port) { console.error('usage: node tools/choice_page.mjs <list.json> <port>'); process.exit(2); }
const list = () => JSON.parse(readFileSync(listFile, 'utf8'));
const votes = (out) => (existsSync(out) ? JSON.parse(readFileSync(out, 'utf8')) : { answers: {}, history: [] });
const safe = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

const page = (l, v) => `<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${safe(l.title)}</title><style>
body{margin:0;background:#15130f;color:#eee4cf;font:17px/1.45 Georgia,serif}main{max-width:760px;margin:0 auto;padding:14px}h1{font-size:26px;margin:6px 0}h2{font-size:21px;margin:0 0 4px}p{margin:4px 0 10px;color:#cbbb95}
section{margin:26px 0;padding:14px;background:#1e1b15;border:1px solid #3c3527;border-radius:8px}.stage{position:relative;background:#0d0c09;border-radius:6px;overflow:hidden;aspect-ratio:16/15}.stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;visibility:hidden}.stage img.on{visibility:visible}
.stage span{position:absolute;inset:0;display:grid;place-items:center;color:#8f8467}.bar{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}button{font:inherit;min-height:46px;padding:8px 14px;border-radius:6px;border:1px solid #5b5138;background:#2a251b;color:#eee4cf;flex:1 1 auto}
button.on{background:#6b5a2e;border-color:#d8b75e}button.pick{width:100%;background:#274a2b;border-color:#5f9a63}button.pick.done{background:#3c7a42}.views button{flex:0 1 auto;min-height:38px;padding:4px 12px}textarea{width:100%;box-sizing:border-box;margin-top:8px;font:inherit;background:#12100c;color:#eee4cf;border:1px solid #5b5138;border-radius:6px;padding:8px}
</style></head><body><main><h1>${safe(l.title)}</h1><p>${safe(l.intro)}</p>${l.rows.map((r) => `<section data-row="${safe(r.id)}"><h2>${safe(r.title)}</h2><p>${safe(r.note || '')}</p>
<div class="stage"><span>Снимок готовится</span>${r.variants.flatMap((x) => x.pictures.map((p, i) => `<img data-v="${safe(x.id)}" data-i="${i}" src="/p/${safe(r.id)}/${safe(x.id)}/${i}" alt="" onerror="this.remove()">`)).join('')}</div>
<div class="bar variants">${r.variants.map((x) => `<button data-v="${safe(x.id)}">${safe(x.name)}</button>`).join('')}</div>${r.views.length > 1 ? `<div class="bar views">${r.views.map((w, i) => `<button data-i="${i}">${safe(w)}</button>`).join('')}</div>` : ''}
<div class="bar"><button class="pick"></button></div><textarea rows="1" placeholder="Замечание, если есть">${safe(v.answers[r.id]?.note || '')}</textarea></section>`).join('')}</main><script>
const chosen=${JSON.stringify(Object.fromEntries(Object.entries(v.answers).map(([k, a]) => [k, a.choice]))).replace(/</g, '\\u003c')};
for(const s of document.querySelectorAll('section')){const id=s.dataset.row,names={};let v,i='0';const pick=s.querySelector('.pick'),note=s.querySelector('textarea');
for(const b of s.querySelectorAll('.variants button'))names[b.dataset.v]=b.textContent;
const show=()=>{for(const m of s.querySelectorAll('img'))m.classList.toggle('on',m.dataset.v===v&&m.dataset.i===i);for(const b of s.querySelectorAll('.variants button'))b.classList.toggle('on',b.dataset.v===v);for(const b of s.querySelectorAll('.views button'))b.classList.toggle('on',b.dataset.i===i);
const mine=chosen[id]===v;pick.classList.toggle('done',mine);pick.textContent=mine?'✓ Выбрано: '+names[v]:'Выбрать: '+names[v]};
const send=async(c)=>{const r=await fetch('/vote',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({row:id,choice:c,note:note.value})});if(r.ok){chosen[id]=c;show()}else pick.textContent='Не записалось, нажмите ещё раз'};
v=chosen[id]||Object.keys(names)[0];s.querySelector('.variants').onclick=e=>{if(e.target.dataset.v){v=e.target.dataset.v;show()}};const w=s.querySelector('.views');if(w)w.onclick=e=>{if(e.target.dataset.i){i=e.target.dataset.i;show()}};
pick.onclick=()=>send(v).catch(()=>{pick.textContent='Нет связи, нажмите ещё раз'});note.onchange=()=>{if(chosen[id])send(chosen[id])};show()}
</script></body></html>`;

createServer((q, a) => {
  const end = (code, body = '', type = 'text/plain; charset=utf-8') => { a.writeHead(code, { 'content-type': type, 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' }); a.end(body); };
  try {
    const l = list();
    if (q.method === 'GET' && q.url === '/') return end(200, page(l, votes(l.out)), 'text/html; charset=utf-8');
    const p = q.method === 'GET' && q.url.match(/^\/p\/([\w-]+)\/([\w-]+)\/(\d)$/);
    if (p) {
      const file = l.rows.find((r) => r.id === p[1])?.variants.find((x) => x.id === p[2])?.pictures[+p[3]];
      return file && existsSync(file) ? end(200, readFileSync(file), 'image/webp') : end(404);
    }
    if (q.method === 'POST' && q.url === '/vote') {
      const from = q.headers.origin || '';
      if (new URL(from || 'http://none').host !== q.headers.host) return end(403);
      let body = '';
      q.on('data', (d) => { body += d; if (body.length > 5000) q.destroy(); });
      q.on('end', () => {
        try {
          const { row, choice, note } = JSON.parse(body);
          const r = l.rows.find((x) => x.id === row);
          if (!r?.variants.some((x) => x.id === choice)) return end(400);
          const v = votes(l.out), now = { choice, note: String(note || '').slice(0, 2000), at: new Date().toISOString() };
          if (v.answers[row]) v.history.push({ row, ...v.answers[row] });
          v.answers[row] = now;
          writeFileSync(l.out + '.new', JSON.stringify(v, null, 2));
          renameSync(l.out + '.new', l.out);
          end(200, '{"ok":true}', 'application/json');
        } catch { end(400); }
      });
      return;
    }
    end(404);
  } catch (e) { console.error(e.message); end(500); }
}).listen(port, '127.0.0.1', () => console.log(`http://127.0.0.1:${port}/`));
