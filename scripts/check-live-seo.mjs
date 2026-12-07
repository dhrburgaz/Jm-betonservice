// Read-only release verification; no credentials, deployment or form submissions.
// node scripts/check-live-seo.mjs [--self-test]
import assert from 'node:assert/strict';
const origin = 'https://www.jmbetonservice.nl';
const markers = new Map([
  ['/', 'Betonreparatie in Dordrecht'],
  ['/bedrijven/', 'id="jm-bedrijfsvloer-planning"'],
  ['/diensten/injectiewerk-vochtproblemen/', 'id="jm-scheuronderzoek"'],
  ['/contact/', 'geen bezoekadres'],
  ['/projecten/', 'id="jm-breadcrumb-schema"'],
]);
const attr = (tag, name) => {
  const match = tag.match(new RegExp('\\s' + name + '\\s*=\\s*(?:"([^"]*)"|\\x27([^\\x27]*)\\x27|([^\\s>]+))', 'i'));
  return match ? match[1] ?? match[2] ?? match[3] : '';
};
const blocked = value => /(?:^|[\s,:;])(?:noindex|none)(?:$|[\s,:;])/i.test(value);
function pageIssues(url, html, header = '') {
  const errors = [];
  const head = html.match(/<head\b[^>]*>([\s\S]*?)<\/head\s*>/i)?.[1] ?? '';
  const canonicals = [...head.matchAll(/<link\b[^>]*>/gi)].map(x => x[0])
    .filter(x => attr(x, 'rel').toLowerCase().split(/\s+/).includes('canonical'))
    .map(x => attr(x, 'href'));
  if (canonicals.length !== 1 || canonicals[0] !== url) errors.push('canonical mismatch');
  if (blocked(header) || [...head.matchAll(/<meta\b[^>]*>/gi)].some(([tag]) =>
      ['robots', 'googlebot'].includes(attr(tag, 'name').toLowerCase()) && blocked(attr(tag, 'content')))) errors.push('noindex directive');
  const marker = markers.get(new URL(url).pathname);
  if (marker && !html.includes(marker)) errors.push('expected PR #9 release marker missing');
  return errors;
}
function sitemapUrls(xml) {
  const urls = [...xml.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)].map(x => x[1]);
  if (!urls.length || new Set(urls).size !== urls.length) throw Error('Empty or duplicate sitemap');
  for (const url of urls) {
    const u = new URL(url);
    if (u.origin !== origin || u.username || u.password || u.search || u.hash || !u.pathname.endsWith('/')) throw Error('Unexpected sitemap URL: ' + url);
  }
  return urls;
}
async function read(url) {
  if (new URL(url).origin !== origin) throw Error('Unexpected origin');
  const response = await fetch(url, {redirect:'manual', signal:AbortSignal.timeout(12000),
    headers:{'User-Agent':'JM-SEO-Verification/1.0','Cache-Control':'no-cache'}});
  if (response.status !== 200) { await response.body?.cancel(); throw Error('HTTP ' + response.status); }
  return {body:await response.text(), header:response.headers.get('x-robots-tag') ?? ''};
}
async function audit() {
  const urls = sitemapUrls((await read(origin + '/sitemap.xml')).body);
  const errors = [];
  for (const path of markers.keys()) if (!urls.includes(origin + path)) errors.push('Missing sitemap route: ' + path);
  const robots = (await read(origin + '/robots.txt')).body;
  if (!robots.split(/\r?\n/).some(x => x.trim() === 'Sitemap: ' + origin + '/sitemap.xml')) errors.push('Wrong robots sitemap');
  // Full robots rule semantics are handled by existing check-seo.py on the export.
  for (const url of urls) {
    try {
      const {body, header} = await read(url);
      for (const issue of pageIssues(url, body, header)) errors.push(new URL(url).pathname + ': ' + issue);
    } catch (error) { errors.push(url + ': ' + error.message); }
  }
  console.log('Checked ' + urls.length + ' sitemap URLs; ' + errors.length + ' issues.');
  for (const error of errors) console.log('FAIL: ' + error);
  if (errors.length) process.exitCode = 1;
}
function selfTest() {
  const url = origin + '/';
  const base = '<html><head><link rel="canonical" href="' + url + '"></head><body>Betonreparatie in Dordrecht</body></html>';
  assert.deepEqual(pageIssues(url,base),[]);
  assert.deepEqual(pageIssues(url,base.replace('Betonreparatie in Dordrecht','old')),['expected PR #9 release marker missing']);
  assert.deepEqual(pageIssues(url,base,'googlebot: noindex'),['noindex directive']);
  assert.deepEqual(pageIssues(url,base.replace('</head>','<meta content="noindex, follow" name="googlebot"></head>')),['noindex directive']);
  assert.deepEqual(pageIssues(url,base.replace('href="'+url+'"','href="'+origin+'/over-ons/"')),['canonical mismatch']);
  assert.throws(()=>sitemapUrls('<loc>https://example.invalid/</loc>'),/Unexpected sitemap URL/);
  assert.throws(()=>sitemapUrls('<loc>'+url+'</loc><loc>'+url+'</loc>'),/duplicate/);
  assert.deepEqual(sitemapUrls('<loc>'+url+'</loc>'),[url]);
  console.log('PASS: 8 offline assertions');
}
if (process.argv.includes('--self-test')) selfTest();
else await audit().catch(error => {console.error(error.message);process.exitCode=1;});
