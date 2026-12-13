// Checks of the Tapkasa landing pages after a build, in Node 22, no packages, no browser:
//   python3 tapkasa/_build/build.py && node tapkasa/_build/test_usecase_pages.mjs
// 1. The single-language use-case pages (French buvette, English garage sale) and the tuned German Vereinsfest page
//    exist, have their canonical URL, no hreflang and no language menu where they have no translation, and are
//    linked from their language's landing page.
// 2. Every Tapkasa page: internal links and images resolve to files, hreflang sets are reciprocal and complete,
//    store links carry valid campaign names, the FAQ JSON-LD matches the visible FAQ.
// 3. sitemap.xml: every /tapkasa/ URL once, every one resolves to a file, the new URLs are there.
// 4. Wording: no long dashes, no forbidden or legal words, "certified" only in a negation, no phone number, no other
//    e-mail than info@deriverge.com, French no-break spaces, RAFFLE_IN_STORES untouched.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const TAP = path.dirname(here);
const ROOT = path.dirname(TAP);
const SITE = 'https://deriverge.com';

let passed = 0, failed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
  } catch (err) {
    failed++;
    console.log('FAIL ' + name + '\n     ' + String(err && err.message || err).split('\n').slice(0, 6).join('\n     '));
  }
}

// every page the build writes: the /tapkasa/ entries of the sitemap minus the hand-written ones
const sitemap = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
const tapLocs = [...sitemap.matchAll(/<loc>(https:\/\/deriverge\.com\/tapkasa\/[^<]*)<\/loc>/g)].map(m => m[1]);
const HAND = new Set(['/tapkasa/', '/tapkasa/support.html', '/tapkasa/privacy.html', '/tapkasa/terms.html']);

function fileOf(urlPath) {
  let p = decodeURIComponent(urlPath.split('#')[0].split('?')[0]);
  if (p.endsWith('/')) p += 'index.html';
  return path.join(ROOT, p);
}
const pathOf = u => u.replace(SITE, '');
const pages = tapLocs.map(pathOf).filter(p => !HAND.has(p));
const html = Object.fromEntries(pages.map(p => [p, fs.existsSync(fileOf(p)) ? fs.readFileSync(fileOf(p), 'utf8') : '']));

const NEW = {
  '/tapkasa/fr/buvette/': { lang: 'fr', home: '/tapkasa/fr/' },
  '/tapkasa/garage-sale-cashier-app.html': { lang: 'en', home: '/tapkasa/pos.html' },
};
const TUNED = '/tapkasa/de/vereinsfest/';

const unesc = s => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&rsaquo;/g, '›').replace(/&middot;/g, '·').replace(/&amp;/g, '&');
const noScripts = s => s.replace(/<script[\s\S]*?<\/script>/g, '');
const visible = s => unesc(noScripts(s).replace(/<[^>]+>/g, ' ')).replace(/[ \t]+/g, ' ');
const alternates = s => [...s.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">/g)].map(m => [m[1], m[2]]);

// ------------------------------------------------------------------------------------------- 1. the three pages

for (const [p, info] of Object.entries(NEW)) {
  test(`${p}: exists with canonical, lang and content`, () => {
    const h = html[p];
    assert.ok(h, 'page missing or not in sitemap');
    assert.ok(h.includes(`<html lang="${info.lang}">`), 'html lang');
    assert.ok(h.includes(`<link rel="canonical" href="${SITE}${p}">`), 'canonical');
    assert.match(h, /<h1>[^<]{10,}<\/h1>/, 'h1');
    assert.ok((h.match(/<details><summary>/g) || []).length >= 5, 'faq entries');
  });
  test(`${p}: no hreflang, no language menu (no translation exists)`, () => {
    assert.deepEqual(alternates(html[p]), []);
    assert.ok(!html[p].includes('class="lang"'), 'language menu present');
  });
  test(`${p}: linked from ${info.home} and from the breadcrumb back to it`, () => {
    assert.ok(html[info.home].includes(`<a href="${p}">`), 'no link from the landing page');
    assert.ok(html[p].includes(`<nav class="crumbs" aria-label="Breadcrumb"><a href="${info.home}">`), 'breadcrumb');
  });
}

test('fr/buvette answers the measured questions (fond de caisse, application gratuite, caisse enregistreuse)', () => {
  const t = visible(html['/tapkasa/fr/buvette/']);
  assert.match(t, /fond de caisse/i);
  assert.match(t, /Tapkasa ne le gère pas/);
  assert.match(t, /application de caisse gratuite/);
  assert.match(t, /caisse enregistreuse/);
});

test('garage sale page answers the measured questions (checkout app free, cashier, several families)', () => {
  const t = visible(html['/tapkasa/garage-sale-cashier-app.html']);
  assert.match(t, /free garage sale checkout app/);
  assert.match(t, /cashier app/i);
  assert.match(t, /does not know who brought which item/);
});

test(`${TUNED}: title, H1, FAQ for Bonkasse and TSE, still the German club page with its translations`, () => {
  const h = html[TUNED];
  assert.ok(h.includes('<title>Kassen-App für Vereinsfeste: kostenlos bis 10 Bons am Tag | Tapkasa</title>'));
  assert.ok(h.includes('<h1>Kassen-App für Vereine: kassieren beim Vereinsfest und Schulfest</h1>'));
  assert.ok(h.includes('<summary>Ist Tapkasa eine Bonkasse? Druckt die App Bons?</summary>'));
  assert.ok(h.includes('<summary>Hat Tapkasa eine TSE?</summary>'));
  const langs = alternates(h).map(a => a[0]).sort();
  assert.deepEqual(langs, ['cs', 'de', 'en', 'es', 'fr', 'it', 'pl', 'pt', 'sk', 'x-default']);
});

// ------------------------------------------------------------------------------------------- 2. every page

for (const p of pages) {
  const h = html[p];
  test(`${p}: file exists`, () => assert.ok(h));
  if (!h) continue;

  test(`${p}: internal links and images resolve to files`, () => {
    const refs = [...h.matchAll(/\s(?:href|src)="(\/[^"]*)"/g)].map(m => unesc(m[1]));
    const missing = refs.filter(r => !fs.existsSync(fileOf(r)));
    assert.deepEqual(missing, []);
  });

  test(`${p}: hreflang set is reciprocal and points to existing pages`, () => {
    const alts = alternates(h);
    if (!alts.length) return;
    const self = alts.find(([, u]) => u === SITE + p);
    assert.ok(self, 'the set does not contain the page itself');
    assert.ok(alts.some(([l]) => l === 'x-default'), 'x-default missing');
    const set = JSON.stringify(alts.slice().sort());
    for (const [, u] of alts) {
      const other = html[pathOf(u)];
      assert.ok(other, `alternate ${u} is not a built page`);
      assert.equal(JSON.stringify(alternates(other).sort()), set, `${u} has a different hreflang set`);
    }
  });

  test(`${p}: store campaign names valid`, () => {
    const cts = [...h.matchAll(/[?&](?:amp;)?ct=([^&"]+)/g)].map(m => m[1]);
    assert.ok(cts.length >= 3, 'App Store links with ct missing');
    for (const ct of cts) assert.ok(ct.length <= 40 && /^[a-z0-9-]+$/.test(ct), ct);
    for (const m of h.matchAll(/apps\.apple\.com\/app\/id6807075649\?([^"]+)"/g)) {
      assert.match(unesc(m[1]), /^pt=129332661&ct=[a-z0-9-]+&mt=8$/);
    }
    const utm = [...h.matchAll(/utm_campaign%3D([^"&]+)/g)].map(m => m[1]);
    assert.ok(utm.length >= 3, 'Google Play links with utm_campaign missing');
    for (const c of utm) assert.match(c, /^tapkasa-[a-z]{2}-[a-z]+(-(cta|bar))?$/);
  });

  test(`${p}: FAQ JSON-LD has one question per visible FAQ entry`, () => {
    const visibleN = (h.match(/<details><summary>/g) || []).length;
    const ldN = (h.match(/"@type": "Question"/g) || []).length;
    assert.equal(ldN, visibleN);
  });
}

// ------------------------------------------------------------------------------------------- 3. sitemap

test('sitemap: every /tapkasa/ URL exactly once', () => {
  const dup = tapLocs.filter((u, i) => tapLocs.indexOf(u) !== i);
  assert.deepEqual(dup, []);
});
test('sitemap: the new URLs are there once and every /tapkasa/ URL resolves to a file', () => {
  for (const p of Object.keys(NEW)) assert.equal(tapLocs.filter(u => u === SITE + p).length, 1, p);
  assert.deepEqual(tapLocs.filter(u => !fs.existsSync(fileOf(pathOf(u)))), []);
});
test('sitemap: new single-language pages carry no xhtml:link alternates', () => {
  for (const p of Object.keys(NEW)) {
    const block = sitemap.match(new RegExp(`<url>\\s*<loc>${(SITE + p).replace(/[.?]/g, '\\$&')}</loc>[\\s\\S]*?</url>`))[0];
    assert.ok(!block.includes('xhtml:link'), p);
  }
});

// ------------------------------------------------------------------------------------------- 4. wording

// Words that must not appear on the new and tuned pages at all (the shared blocks included). "AI" and "KI" are checked
// as whole words in the visible text.
const FORBIDDEN = [/compliant/i, /\bofficial\b/i, /\blegal\b/i, /fiscal-ready/i, /\bofficiel/i, /\blégal/i,
  /\bconforme\b/i, /erlaubt/i, /Pflicht/, /gesetzlich/i, /rechtssicher/i, /finanzamtkonform/i, /GoBD/,
  /\bAI\b/, /\bKI\b/, /\bIA\b/, /artificial intelligence/i, /intelligence artificielle/i, /künstliche Intelligenz/i,
  /cashier plus/i, /\b\d+[,.]?\d*\s*(?:users|utilisateurs|Nutzer)\b/i, /★|stars\b|étoiles\b|Sterne\b/i];
const CERT = /certif|zertifiz/i;
const NEG = /\b(?:not|no|n['’]|ne|pas|kein\w*|nicht)\b/i;

for (const p of [...Object.keys(NEW), TUNED]) {
  const t = visible(html[p] || '');
  test(`${p}: no forbidden words`, () => {
    const hits = FORBIDDEN.filter(re => re.test(t)).map(String);
    assert.deepEqual(hits, []);
  });
  test(`${p}: "certified" only inside a negation`, () => {
    const sentences = t.split(/(?<=[.!?])\s+/).filter(s => CERT.test(s));
    // a question is not a claim (its answer starts with No / Non / Nein, checked by the negation of that answer)
    assert.deepEqual(sentences.filter(s => !NEG.test(s) && !/[?]\s*$/.test(s.trim())), []);
  });
}

for (const p of pages) {
  const h = html[p];
  if (!h) continue;
  test(`${p}: no long dashes, no phone, only info@deriverge.com`, () => {
    assert.ok(!/[—–]/.test(h), 'long dash');
    assert.ok(!/href="(?:tel|sms):/.test(h), 'tel: link');
    assert.ok(!/\+\d{3}\s?\d{3}\s?\d{3}\s?\d{3}/.test(visible(h)), 'phone number');
    const mails = [...new Set([...h.matchAll(/[\w.+-]+@[\w-]+\.[\w.]+/g)].map(m => m[0]))];
    assert.deepEqual(mails, ['info@deriverge.com']);
  });
  if (h.includes('<html lang="fr">')) {
    test(`${p}: French no-break spaces before : ; ? ! and inside « »`, () => {
      const t = visible(h);
      const bad = [...t.matchAll(/.{0,25} [:;?!].{0,10}|« |.{0,20} »/g)].map(m => m[0]);
      assert.deepEqual(bad, []);
    });
  }
}

test('build.py: RAFFLE_IN_STORES stays on (1.4.0 with the raffle is live in both stores)', () => {
  const b = fs.readFileSync(path.join(here, 'build.py'), 'utf8');
  assert.match(b, /^RAFFLE_IN_STORES = True$/m);
});

test('sitemap: the app page (noindex) is not listed', () => {
  assert.ok(!tapLocs.includes('https://deriverge.com/tapkasa/'), 'the noindex app page is in the sitemap');
  const app = fs.readFileSync(path.join(ROOT, 'tapkasa', 'index.html'), 'utf8');
  assert.match(app, /<meta name="robots" content="noindex">/);
});

console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
