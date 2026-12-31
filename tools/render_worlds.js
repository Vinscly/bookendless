// Bookendless VR desktop render check (see VR_TESTING.md).
// Serve the repo root first:  python3 -m http.server 8765
// usage: node tools/render_worlds.js <page.html> <high|low> <outdir> [world,world,...] [rabbit-views-json]
//   default worlds: rabbit,garden,hobbit,gothic,merlin,pilothouse; 4 views per world at 90° yaw steps from env.spawn.
//   optional views JSON (rabbit only): [[x|null, z|null, yaw, pitch], ...]  (null x/z = stay at spawn, yaw relative to spawn)
//   To compare a change: copy the old vr.html to _before.html in the repo root, render both, then run
//   python3 tools/compare_renders.py <before_dir> <after_dir>. Delete _before.html before committing.
// Needs Playwright (NODE_PATH=$(npm root -g)) and /usr/bin/google-chrome. Prints page errors at the end.
const { chromium } = require('playwright');
const [page_, q, out, wl, extra] = process.argv.slice(2);
const worlds = (wl || 'rabbit,garden,hobbit,gothic,merlin,pilothouse').split(',');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 960, height: 600 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type()==='error') errs.push('console:'+m.text()); });
  await p.goto(`http://localhost:8765/${page_}?q=${q}`);
  await p.waitForFunction(() => window.__bk && window.__bk.env, null, { timeout: 120000 });
  await p.waitForTimeout(1500);
  await p.addStyleTag({ content: 'body > *:not(#stage):not(script){display:none !important}' });
  for (const w of worlds) {
    await p.evaluate(w => { if (w !== 'rabbit' || window.__bk.env.id !== 'rabbit-hole') window.__bk.goTo(w); }, w);
    await p.waitForTimeout(2500);
    await p.evaluate(() => { const bk = window.__bk; bk.fastForward(4); const s = bk.env.spawn; bk.stand(s.x, s.z); });
    const views = extra && w === 'rabbit' ? JSON.parse(extra) : [0,1,2,3].map(i => [null, null, i*Math.PI/2, 0]);
    let i = 0;
    for (const [x, z, yaw, pitch] of views) {
      await p.evaluate(([x, z, yaw, pitch]) => { const bk = window.__bk; if (x !== null) bk.stand(x, z); bk.look(yaw + (bk.env.spawn.yaw||0)*(x===null?1:0), pitch); bk.fastForward(.05); }, [x, z, yaw, pitch]);
      await p.waitForTimeout(400);
      await p.screenshot({ timeout: 180000, path: `${out}/${w}_${q}_${i++}.png` });
    }
  }
  console.log('errors', JSON.stringify(errs));
  await b.close();
})();
