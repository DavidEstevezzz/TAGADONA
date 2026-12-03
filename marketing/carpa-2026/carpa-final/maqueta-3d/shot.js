// Renderiza vistas de la maqueta 3D (index.html servida en localhost:8765) a PNG.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const views = JSON.parse(process.argv[2]);
  for (const [name, q] of views) {
    const p = await b.newPage({ viewport: { width: 1600, height: 1100 } });
    p.on('console', m => console.log(name, m.text()));
    p.on('pageerror', e => console.log(name, 'ERR', e.message));
    await p.goto('http://localhost:8765/index.html?' + q);
    await p.waitForFunction(() => document.title === 'ok', null, { timeout: 120000 });
    await p.screenshot({ path: `${name}.png` });
    await p.close();
  }
  await b.close();
})();
