// Library-move rehearsal (Claude, 2026-12-31; TEAM_AGREEMENT.md section 4). Runs the three stages on ONE origin in headless
// Chrome, carrying a returning reader's browser storage through every check, then rolls back to step 1.
// Build three folders first, each a complete copy of the site as it would be served:
//   <dir>/step0  = today's main (git archive origin/main)
//   <dir>/step1  = this branch (library at /library.html, root sends everyone there)
//   <dir>/step2  = Lexy's release overlay (node site/release/prepare-release.mjs) + library.html, vr.html, manifest, icons
// usage: NODE_PATH=$(npm root -g) node tools/migration_rehearsal.js <dir>
// Limits: "installed app" is simulated (matchMedia display-mode: standalone made true), a TV by a Tizen user agent.
// Real installed apps, real TVs, iOS storage containers and GitHub Pages caching need real devices (see HANDOFF.md).
const { chromium } = require('playwright');
const cp = require('child_process');
const R = process.argv[2];
const O = 'http://localhost:8766';
const TVUA = 'Mozilla/5.0 (SMART-TV; Linux; Tizen 6.5) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/4.0 Chrome/85.0 TV Safari/537.36';
const STANDALONE = () => { const mm = window.matchMedia.bind(window); window.matchMedia = q => /display-mode:\s*standalone/.test(q) ? { matches: true, media: q, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} } : mm(q); };
const res = []; const ok = (n, c, i = '') => res.push((c ? 'PASS ' : 'FAIL ') + n + (i ? '  [' + i + ']' : ''));
let srv = null;
const swap = async s => { if (srv) { srv.kill(); await new Promise(r => setTimeout(r, 700)); } srv = cp.spawn('python3', ['-m', 'http.server', '8766', '--directory', R + '/' + s], { stdio: 'ignore' }); await new Promise(r => setTimeout(r, 1000)); };
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const errs = [];
  let state;
  const open = async (url, o = {}) => {
    const ctx = await b.newContext({ storageState: state, userAgent: o.ua, viewport: { width: 1100, height: 700 } });
    if (o.standalone) await ctx.addInitScript(STANDALONE);
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(url + ': ' + e.message));
    await p.goto(O + url); await p.waitForTimeout(1500);
    return p;
  };
  const snap = p => p.evaluate(() => JSON.stringify([localStorage.getItem('infinity-library-v1'), localStorage.getItem('bookendless-teasers-v1')]));
  try {
    await swap('step0');
    let p = await open('/');
    await p.evaluate(() => {
      const v = JSON.parse(localStorage.getItem('infinity-library-v1') || '{}');
      v.lib = [{ t: 'Rehearsal Book One', a: 'Test Author' }, { t: 'Rehearsal Book Two', a: 'Test Author', g: 'Fantasy' }, { t: 'Moby-Dick', a: 'Herman Melville' }];
      v.theme = 'used'; v.speed = 40; v.tags = { 'Rehearsal Book One|Test Author': ['Read'] };
      localStorage.setItem('infinity-library-v1', JSON.stringify(v));
      localStorage.setItem('bookendless-teasers-v1', JSON.stringify({ x: { d: 'cached teaser' } }));
    });
    await p.reload(); await p.waitForTimeout(1200);
    const before = await snap(p); state = await p.context().storageState(); await p.context().close();

    await swap('step1');
    for (const [u, want] of [['/', '/library.html'], ['/index.html', '/library.html'], ['/?tv', '/library.html?tv'], ['/#add=abc', '/library.html#add=abc'], ['/?utm_source=x', '/library.html?utm_source=x']]) {
      p = await open(u); const got = p.url().replace(O, ''); ok('step1 ' + u + ' -> ' + want, got === want, got);
      if (u === '/') { ok('step1 storage unchanged', (await snap(p)) === before); ok('step1 shelves have the saved books', await p.evaluate(() => document.body.innerHTML.includes('Rehearsal Book One'))); }
      await p.context().close();
    }
    p = await open('/manifest.webmanifest'); const man = JSON.parse(await p.evaluate(() => document.body.innerText)); ok('step1 manifest id "/", start ./library.html', man.id === '/' && man.start_url === './library.html', man.id + ' ' + man.start_url); await p.context().close();
    p = await open('/vr.html'); const vrOk = await p.waitForFunction(() => window.__bk && window.__bk.env, null, { timeout: 120000 }).then(() => true, () => false); ok('step1 vr.html loads', vrOk); ok('step1 storage unchanged after VR', (await snap(p)) === before); await p.context().close();

    await swap('step2');
    for (const [u, o, want] of [
      ['/', {}, '/'], ['/?utm_source=tiktok&utm_campaign=launch', {}, '/?utm_source=tiktok&utm_campaign=launch'], ['/?fbclid=abc123', {}, '/?fbclid=abc123'], ['/#experiences', {}, '/#experiences'],
      ['/', { standalone: true }, '/library.html'], ['/index.html', { standalone: true }, '/library.html'], ['/', { ua: TVUA }, '/library.html'], ['/?tv', {}, '/library.html?tv'], ['/#add=abc', {}, '/library.html#add=abc']]) {
      p = await open(u, o); const got = p.url().replace(O, ''); ok('step2 ' + u + (o.standalone ? ' (installed app)' : '') + (o.ua ? ' (TV)' : '') + ' -> ' + want, got === want, got);
      if (got.startsWith('/library.html')) ok('   ...and the shelves have the saved books', await p.evaluate(() => document.body.innerHTML.includes('Rehearsal Book One')));
      await p.context().close();
    }
    p = await open('/');
    const btn = await p.evaluate(() => [...document.querySelectorAll('a')].filter(a => /library/i.test(a.textContent)).map(a => a.href));
    ok('step2 homepage "Open my library" links go to https://bookendless.app/library.html', btn.length && btn.every(h => h === 'https://bookendless.app/library.html'), btn.length + ' links');
    ok('step2 homepage has the manifest link', await p.evaluate(() => !!document.querySelector('link[rel=manifest][href="manifest.webmanifest"]')));
    ok('step2 homepage did not touch storage', (await snap(p)) === before); await p.context().close();
    for (const sub of ['/discover/', '/indie/', '/journal/', '/authors/']) { p = await open(sub); ok('step2 ' + sub + ' loads', p.url() === O + sub); await p.context().close(); }
    p = await open('/library.html', { standalone: true }); ok('About line, installed app', /installed app/.test(await p.evaluate(() => document.getElementById('openedAs').textContent))); await p.context().close();
    p = await open('/library.html', { ua: TVUA }); ok('About line, TV', /TV/.test(await p.evaluate(() => document.getElementById('openedAs').textContent))); await p.context().close();
    p = await open('/library.html'); ok('About line, browser', /web browser\./.test(await p.evaluate(() => document.getElementById('openedAs').textContent))); await p.context().close();
    await swap('step1');
    p = await open('/'); ok('rollback to step 1: / -> /library.html with books', p.url() === O + '/library.html' && (await snap(p)) === before); await p.context().close();
  } catch (e) { res.push('ERROR ' + e.message); }
  console.log(res.join('\n')); console.log('page errors:', JSON.stringify(errs));
  await b.close(); srv && srv.kill();
})();
