// usage: node hand.js <page.html> <q> <outprefix>
// Builds a fake WebXR hand (25 joints) and runs the app's own hand-tracking mesh (__bk.tracked) in front of the camera.
const { chromium } = require('playwright');
const [page_, q, out] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 960, height: 600 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(`http://localhost:8765/${page_}?q=${q}`);
  await p.waitForFunction(() => window.__bk && window.__bk.env, null, { timeout: 120000 });
  await p.waitForTimeout(1500);
  await p.addStyleTag({ content: 'body > *:not(#stage):not(script){display:none !important}' });
  await p.evaluate(() => {
    const bk = window.__bk, cam = bk.camera;
    const V = cam.position.constructor, Q = cam.quaternion.constructor, G = bk.rig.constructor;
    const hand = new G();
    const J = {}, mk = (n, x, y, z) => { J[n] = { position: new V(x, y, z), quaternion: new Q(), visible: true }; };
    mk('wrist', 0, 0, 0);
    mk('thumb-metacarpal', .025, -.012, -.03); mk('thumb-phalanx-proximal', .045, -.014, -.055);
    mk('thumb-phalanx-distal', .062, -.014, -.08); mk('thumb-tip', .074, -.014, -.1);
    const F = { index: [.022, 1], middle: [.005, 1.06], ring: [-.012, 1], pinky: [-.028, .85] };
    for (const [f, [x, s]] of Object.entries(F)) {
      mk(f + '-finger-metacarpal', x * .6, 0, -.03);
      mk(f + '-finger-phalanx-proximal', x, 0, -.09 * s);
      mk(f + '-finger-phalanx-intermediate', x, -.004, -.09 * s - .045 * s);
      mk(f + '-finger-phalanx-distal', x, -.008, -.09 * s - .072 * s);
      mk(f + '-finger-tip', x, -.012, -.09 * s - .094 * s);
    }
    hand.joints = J;
    cam.add(hand);
    window.__hand = hand;
    window.__handApi = bk.tracked(hand);
    window.__handApi.update();
  });
  const views = [
    ['back', [.0, -.07, -.22], [.9, 0, 0]],
    ['side', [.04, -.03, -.17], [.3, 1.4, 0]],
    ['palm', [.0, .02, -.2], [-1.2, 0, 3.14]],
    ['tips', [.0, .0, -.24], [.2, 3.0, 0]],
  ];
  for (const [n, pos, rot] of views) {
    await p.evaluate(([pos, rot]) => { __hand.position.set(...pos); __hand.rotation.set(...rot); __handApi.update(); __bk.fastForward(.1); }, [pos, rot]);
    await p.waitForTimeout(500);
    await p.screenshot({ timeout: 180000, path: `${out}_${n}.png`, clip: { x: 230, y: 50, width: 500, height: 500 } });
  }
  console.log('errors', errs);
  await b.close();
})();
