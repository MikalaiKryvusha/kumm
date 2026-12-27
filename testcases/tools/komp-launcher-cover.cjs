// Check the public launcher page and both README download buttons without running the EXE.
const assert = require('node:assert/strict');
const path = require('node:path');
const { chromium } = require('../../../KUIPS/node_modules/playwright');
const version = process.argv[2];
assert.match(version, /^\d+\.\d+\.\d+$/);
const owner = 'MikalaiKryvusha/krinik-oblivion-mod-pack';
const repo = 'https://github.com/' + owner;
const cover = 'https://raw.githubusercontent.com/' + owner + '/main/art/storefront/komp-cover.webp';
const tag = 'launcher-v' + version;
const download = repo + '/releases/download/' + tag + '/KrinikOblivionLauncher_' + version + '.exe';

async function check() {
    const browser = await chromium.launch({ channel: 'chrome' });
    try {
        const page = await browser.newPage({ viewport: { width: 1220, height: 900 } });
        for (const [type, url] of [['release', repo + '/releases/tag/' + tag], ['README', repo]]) {
            const response = await page.goto(url, { waitUntil: 'domcontentloaded' });
            assert.equal(response.status(), 200);
            const buttons = page.locator('a[href="' + download + '"] img:visible');
            await buttons.first().waitFor({ timeout: 12000 });
            const root = buttons.first().locator('xpath=ancestor::*[contains(concat(" ", normalize-space(@class), " "), " markdown-body ")][1]');
            if (type === 'release') {
                const image = root.locator('img').first();
                await image.scrollIntoViewIfNeeded();
                await image.evaluate(img => img.decode());
                assert.equal(await image.getAttribute('src'), cover);
                assert.equal(await image.getAttribute('width'), '960');
                assert.ok(await image.evaluate(img => img.naturalWidth > 0 && img.getBoundingClientRect().width > 0 &&
                    img.getBoundingClientRect().bottom <= img.closest('.markdown-body').querySelector('h2').getBoundingClientRect().top));
                assert.equal(await root.locator('h1').count(), 0);
                await page.evaluate(() => window.scrollTo(0, 0));
                await page.screenshot({path: path.resolve('.work', 'launcher-' + version + '-cover.png')});
            }
            assert.equal(await buttons.count(), 2);
            const languages = await buttons.evaluateAll(images => images.map(img => (img.getAttribute('data-canonical-src') || img.src).match(/download-(en|ru)\.webp/)?.[1]));
            assert.deepEqual(languages.sort(), ['en', 'ru']);
            for (const image of await buttons.all()) await image.evaluate(img => img.decode());
            console.log(type, languages, download);
        }
    } finally { await browser.close(); }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
