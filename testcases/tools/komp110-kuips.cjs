// Stronghold 1.1.0, plan 147. Run with --live to test released tags through GitHub.
// [TESTED: 2026-12-20 · Chromium --live · testcases/reports/2026-12-20_komp110_kuips.md]
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('../../../KUIPS/node_modules/playwright');
const source = pathToFileURL(path.resolve(__dirname, '../../.work/komp041/github/design/round-two.html'));
const project = 'https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/tag/';

async function main() {
  const browser = await chromium.launch();
  try {
    const p = await browser.newPage({viewport: {width: 1280, height: 720}, locale: 'ru-RU'});
    const errors = [];
    p.on('pageerror', e => errors.push(e.message));
    const show = state => p.goto(source + '?screen=stronghold&ui=ru&state=' + state);
    const links = p.locator('.release-notes');
    const change = async lang => {
      await p.click('.language-picker > button');
      await p.click('.language-options button[lang=' + lang + ']');
    };
    for (const [state, tags] of Object.entries({
      installed: [], 'pack-update': ['v0.4.1'], 'launcher-update': ['launcher-v1.1.0'],
      'installed-updates': ['v0.4.1', 'launcher-v1.1.0']
    })) {
      await show(state);
      for (const lang of ['ru', 'en', 'ru']) {
        await change(lang);
        assert.equal(await links.count(), tags.length);
        for (const [i, tag] of tags.entries()) {
          const a = links.nth(i);
          const title = lang === 'ru' ? 'Русский' : 'English';
          assert.equal(decodeURIComponent(await a.getAttribute('href')),
            project + tag + '#' + title.toLowerCase() + ':~:text=' + title);
          assert.equal(await a.innerText(), lang === 'ru' ? 'Что нового' : 'What’s new');
          assert.equal(await a.getAttribute('target'), '_blank');
          const ok = await a.evaluate(el => {
            const rect = el.getBoundingClientRect();
            const btn = el.previousElementSibling.getBoundingClientRect();
            const css = getComputedStyle(el);
            return rect.top >= btn.bottom && Math.abs(rect.left + rect.width/2 - btn.left - btn.width/2) < 1 &&
              rect.bottom < 620 && css.backgroundColor === 'rgba(0, 0, 0, 0)' &&
              css.borderWidth === '0px' && parseFloat(css.fontSize) < parseFloat(getComputedStyle(el.previousElementSibling).fontSize);
          });
          assert(ok, state + ' ' + lang);
          await a.hover();
          assert.equal(await a.evaluate(el => getComputedStyle(el).textDecorationLine), 'underline');
        }
      }
      console.log('OK', state, tags);
    }
    for (const [state, action] of [['home','install'],['installed','setup']]) {
      await show(state);
      await change('en');
      await p.click('[data-action=' + action + ']');
      const text = p.locator('select[name=language]'), voice = p.locator('select[name=voice]');
      for (const t of ['ru','en']) for (const v of ['Оригинальная','SynthVoiceRu']) {
        await text.selectOption(t);
        await voice.selectOption(v);
        assert.equal(await text.inputValue(), t);
        assert.equal(await voice.inputValue(), v);
        assert.equal(await p.locator('html').getAttribute('lang'), 'en');
      }
      console.log('OK', action, '4 pairs');
    }
    if (process.argv.includes('--live')) {
      await show('installed-updates&example=published&text=en');
      for (const [lang, heading] of [['ru','Русский'],['en','English']]) {
        await change(lang);
        for (const tag of ['v0.4.0','launcher-v0.4.0']) {
          const [tab] = await Promise.all([p.waitForEvent('popup'), p.locator('a[data-tag="' + tag + '"]').click()]);
          await tab.waitForLoadState('load', {timeout: 45000});
          assert.equal(tab.url().split('#')[0], project + tag);
          await tab.waitForFunction(h => {
            const y = [...document.querySelectorAll('h2')].find(e => e.textContent === h)?.getBoundingClientRect().top;
            return y >= 0 && y < innerHeight;
          }, heading, {timeout: 10000});
          console.log('OK', tag, heading);
          await tab.close();
          assert.equal(await p.locator('dialog[open],.has-task').count(), 0);
        }
      }
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
