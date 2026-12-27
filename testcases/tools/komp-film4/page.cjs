// The film on the phone of the owner: node page.cjs <port>. Read only, this machine alone, Tailscale brings it out by HTTPS.
// Event: a request. N: one file of film4/master/phone. A phone asks for a video in pieces, so Range is answered, without it an iPhone plays nothing.
// [TESTED: 27 December 2026 · the page and a piece of the film asked over HTTPS]
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const ROOT = path.resolve('F:/ai_sandbox/KUMM_TEMP/film4/master/phone');
const KIND = { '.html': 'text/html; charset=utf-8', '.mp4': 'video/mp4', '.webp': 'image/webp' };
http.createServer((ask, answer) => {
  const name = decodeURIComponent(new URL(ask.url, 'http://x').pathname);
  const file = path.resolve(ROOT, '.' + path.posix.normalize(name === '/' ? '/index.html' : name));
  const kind = KIND[path.extname(file)];
  if (!file.startsWith(ROOT + path.sep) || !kind || !fs.existsSync(file)) return answer.writeHead(404).end();
  const size = fs.statSync(file).size;
  const piece = /^bytes=(\d*)-(\d*)$/.exec(ask.headers.range ?? '');
  const head = { 'content-type': kind, 'accept-ranges': 'bytes', 'cache-control': 'no-store' };
  let from = 0, to = size - 1;
  if (piece && (piece[1] || piece[2])) {
    from = piece[1] ? +piece[1] : Math.max(0, size - +piece[2]);
    to = piece[1] && piece[2] ? Math.min(+piece[2], size - 1) : size - 1;
    if (from > to) return answer.writeHead(416, { 'content-range': `bytes */${size}` }).end();
    answer.writeHead(206, { ...head, 'content-range': `bytes ${from}-${to}/${size}`, 'content-length': to - from + 1 });
  } else answer.writeHead(200, { ...head, 'content-length': size });
  if (ask.method === 'HEAD') return answer.end();
  fs.createReadStream(file, { start: from, end: to }).on('error', () => answer.destroy()).pipe(answer);
}).listen(+process.argv[2], '127.0.0.1', () => console.log('listening', process.argv[2]));
