const { execFileSync } = require('node:child_process');
const path = require('node:path');
const assert = require('node:assert/strict');

// WebView2 supplies the physical client surface at the monitor's actual DPI.
module.exports = async function capture(page, folder, frame) {
  const { jpeg, width, height } = await page.evaluate(frameName => new Promise((resolve, reject) => {
    const bridge = window.chrome.webview;
    const timeout = setTimeout(() => {
      bridge.removeEventListener('message', listener);
      reject(new Error('Native window capture timed out'));
    }, 10000);
    function listener({ data }) {
      if (data.kind !== 'captured' || data.frame !== frameName) return;
      clearTimeout(timeout);
      bridge.removeEventListener('message', listener);
      const state = document.querySelector('.stronghold').dataset;
      resolve({ jpeg: data.jpeg, width: Number(state.clientWidth), height: Number(state.clientHeight) });
    }
    bridge.addEventListener('message', listener);
    bridge.postMessage({ action: 'stand-capture', frame: frameName });
  }), frame);
  const file = path.join(folder, frame + '.webp');
  execFileSync('ffmpeg', ['-y','-loglevel','error','-i','pipe:0','-frames:v','1','-c:v','libwebp',
    '-quality','90',file], {input:Buffer.from(jpeg,'base64'), windowsHide:true});
  const metadata = JSON.parse(execFileSync('ffprobe', ['-v','error','-show_entries','stream=codec_name,width,height',
    '-of','json',file], {encoding:'utf8', windowsHide:true})).streams[0];
  assert.equal(metadata.codec_name, 'webp');
  assert.ok(Math.abs(metadata.width - width) <= 1 && Math.abs(metadata.height - height) <= 1,
    `Capture ${metadata.width}x${metadata.height} exceeds client ${width}x${height}`);
};
