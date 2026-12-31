// Creates a reviewable release overlay, never writes to the actual repository root.
import { readFile, writeFile, mkdir, readdir, cp } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const site = path.dirname(here);
const repo = path.dirname(site);
const arg = process.argv[2];
if (!arg) throw Error('Usage: node site/release/prepare-release.mjs /path/to/empty-staging-directory');
const out = path.resolve(arg);
if (out === repo || out.startsWith(repo + path.sep) || repo.startsWith(out + path.sep)) {
  throw Error('Use a staging directory outside the repository, not an ancestor of it.');
}
await mkdir(out, {recursive:true});
if ((await readdir(out)).length) throw Error('Staging directory must be empty.');
const origin = 'https://bookendless.app';
const routes = ['', 'discover', 'indie', 'journal', 'authors'];
const redirect = `<script>
(function () {
  var dest = "library.html" + location.search + location.hash;
  // Claude's installed-app redirect; sendEveryone becomes false for the landing page.
  var installed = (window.navigator && navigator.standalone) ||
    (window.matchMedia && (matchMedia("(display-mode: standalone)").matches ||
                           matchMedia("(display-mode: fullscreen)").matches ||
                           matchMedia("(display-mode: minimal-ui)").matches));
  var sendEveryone = false;
  // Proposed legacy compatibility extensions: TV browser UA and existing add fragment.
  var tvBrowser = /Silk|AFT[A-Z0-9]|SMART-?TV|Tizen|Web0S|WebOS|Android.*TV|CrKey|HbbTV|VIDAA/i.test(navigator.userAgent || "");
  var oldAdd = /^#add=/.test(location.hash);
  if (installed || sendEveryone || /[?&]tv\\b/.test(location.search) || tvBrowser || oldAdd) location.replace(dest);
})();
</script>`;
for (const route of routes) {
  const filename = path.join(site, route, 'index.html');
  const base = await readFile(filename, 'utf8');
  let html = base
    .replace('content="noindex,nofollow"', 'content="index,follow"')
    .replaceAll('href="https://bookendless.app/"', 'href="https://bookendless.app/library.html"')
    .replace('Development preview. The library and VR links open the current live experiences. There are no affiliate links or tracking scripts in this prototype.',
      'These public pages use no Bookendless tracking scripts or affiliate links. Author submissions are sent only at your choice.');
  const canonical = route ? `${origin}/${route}/` : origin + '/';
  const description = html.match(/<meta name="description" content="([^"]+)"/)?.[1];
  const title = html.match(/<title>([^<]+)<\/title>/)?.[1];
  if (!description || !title) throw Error('Missing title or description: ' + route);
  const shareMeta = `<link rel="canonical" href="${canonical}"><meta property="og:type" content="website"><meta property="og:site_name" content="Bookendless"><meta property="og:title" content="${title}"><meta property="og:description" content="${description}"><meta property="og:url" content="${canonical}"><meta property="og:image" content="${origin}/site/assets/library-hero-gloves.webp"><meta property="og:image:width" content="1536"><meta property="og:image:height" content="1024"><meta property="og:image:alt" content="A warm library with shelves, an arched window and a leather reading chair"><meta name="twitter:card" content="summary_large_image">`;
  if (route) {
    html = html.replaceAll('../assets/', '../site/assets/').replaceAll('../../icon-192.png', '../icon-192.png');
  } else {
    html = html.replaceAll('href="assets/', 'href="site/assets/').replaceAll('src="assets/', 'src="site/assets/').replaceAll('../icon-192.png', 'icon-192.png');
    html = html.replace('</head>', '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Bookendless"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png">' + redirect + '</head>');
  }
  html = html.replace('</head>', shareMeta + '</head>');
  const dst = path.join(out, route, 'index.html');
  await mkdir(path.dirname(dst), {recursive:true});
  await writeFile(dst, html);
}
await mkdir(path.join(out, 'site'), {recursive:true});
await cp(path.join(site, 'assets'), path.join(out,'site','assets'), {recursive:true});
// App-owned files (library.html, vr.html, manifest, icons) deliberately excluded.
console.log('Staged homepage, four public sections and site-owned assets in ' + out);
console.log('Do not deploy until the migration, handoff, device checks, privacy review and founder approval are complete.');
