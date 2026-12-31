import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const stage=process.argv[2];
if(!stage)throw Error('Usage: node site/release/check-release.mjs /path/to/staging-directory');
const root=fs.readFileSync(path.join(stage,'index.html'),'utf8');
const redirect=root.match(/<script>\s*\(function \(\) \{[\s\S]*?<\/script>/)[0].replace(/^<script>|<\/script>$/g,'');
function test(search,hash,standalone,mode,ua,expect) {
  let dest;
  const navigator={standalone,userAgent:ua};
  const matchMedia=q=>({matches:q===`(display-mode: ${mode})`});
  vm.runInNewContext(redirect,{navigator,window:{navigator,matchMedia},matchMedia,location:{search,hash,replace:x=>dest=x}});
  assert.equal(dest,expect);
}
test('','',false,'browser','Desktop',undefined);
test('?utm_source=tiktok','#experiences',false,'browser','Mobile',undefined);
test('','',true,'browser','iPhone','library.html');
test('?x=1','#add=abc',false,'standalone','Desktop','library.html?x=1#add=abc');
test('?tv=1','#some',false,'browser','Desktop','library.html?tv=1#some');
test('','',false,'browser','SMART-TV','library.html');
test('','#add=abc',false,'browser','Desktop','library.html#add=abc');
test('','',false,'fullscreen','Desktop','library.html');
test('','',false,'minimal-ui','Desktop','library.html');
const externalAppPaths=new Set(['icon-192.png','apple-touch-icon.png','manifest.webmanifest']);
for(const route of ['','discover','indie','journal','authors']){
  const file=path.join(stage,route,'index.html'),html=fs.readFileSync(file,'utf8');
  assert(!/<a\b[^>]*href="https:\/\/bookendless\.app\/"[^>]*>/i.test(html));
  assert(html.includes('https://bookendless.app/library.html'));
  assert(html.includes('property="og:image"'));
  assert(!html.includes('content="noindex,nofollow"'));
  for(const m of html.matchAll(/(?:href|src)="([^"]+)"/g)){
    const u=m[1]; if(u.startsWith('#')||/^[a-z]+:/i.test(u))continue;
    const dst=path.resolve(path.dirname(file),u);
    if(externalAppPaths.has(path.relative(stage,dst)))continue;
    assert(fs.existsSync(dst),`missing: ${route} -> ${u}`);
  }
}
assert(!fs.existsSync(path.join(stage,'library.html')));
assert(!fs.existsSync(path.join(stage,'vr.html')));
assert(!fs.existsSync(path.join(stage,'manifest.webmanifest')));
console.log('PASS: browser homepage, social query/hash, installed-app redirect, legacy TV/add links, five-page asset/nav check, app ownership isolation.');
