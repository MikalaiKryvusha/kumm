module.exports = async function chooseGameFolder(page) {
  const screen = page.locator('.stronghold');
  const direct = screen.locator('[data-action="folder"]');
  let picker = direct;
  if (!await direct.isVisible()) {
    await screen.locator('[data-action="install"]').click();
    picker = page.getByRole('dialog').getByRole('button', {name:'Обзор…'});
  }
  await page.evaluate(() => {
    window.folderSelectionFinished = new Promise(resolve => {
      function received({data}) {
        if (!['game', 'cancelled'].includes(data.kind)) return;
        window.chrome.webview.removeEventListener('message', received);
        resolve();
      }
      window.chrome.webview.addEventListener('message', received);
    });
  });
  await picker.click();
  await page.evaluate(() => window.folderSelectionFinished);
  if (await page.getByRole('dialog').isVisible()) await page.keyboard.press('Escape');
};
