// Checks of the raffle ticket generator (tapkasa/raffle-tickets.js) and its nine pages, in Node 22, no packages:
//   python3 tapkasa/_build/build.py && node tapkasa/_build/test_raffle_tickets.mjs
// 1. The script: numbering, zero padding, prefix, cap, errors, stub on and off, name lines, tickets per page and
//    page count, blanks. It runs here in a bare vm context (no window, no document).
// 2. The script makes no network request and stores nothing but the form (static scan).
// 3. The pages: all nine exist with their strings, hreflang both ways, linked to and from the raffle page of their
//    language, the availability sentence is the one of the raffle page, sitemap entries, no long dashes, no words
//    that would make the tickets an official or fiscal document.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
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

// ------------------------------------------------------------------------------------------- 1. the script
const src = fs.readFileSync(path.join(TAP, 'raffle-tickets.js'), 'utf8');
const ctx = vm.createContext({});
vm.runInContext(src, ctx);
const RT = ctx.RaffleTickets;
const S = { no: 'No.', name: 'Name', phone: 'Phone', blank: 'No prize' };
const base = { ev: 'Spring Fair', org: '', when: '', price: '', from: '1', to: '200', prefix: '', pad: true,
  layout: '10', stub: true, lines: true, blanks: '0' };
const V = o => Object.assign({}, base, o);
const nos = p => Array.from(p.tickets, t => t.blank ? '-' : t.no);  // outer-realm array for deepEqual
const count = (s, re) => (s.match(re) || []).length;

test('script loads without a browser and exposes plan, label, sheetsHtml', () => {
  assert.equal(typeof RT.plan, 'function');
  assert.equal(typeof RT.sheetsHtml, 'function');
  assert.equal(RT.CAP, 2000);
});
test('numbering: every number from first to last once, in order', () => {
  const p = RT.plan(V({ from: '5', to: '12', pad: false }));
  assert.equal(p.error, '');
  assert.deepEqual(nos(p), ['5', '6', '7', '8', '9', '10', '11', '12']);
});
test('zero padding to the width of the last number', () => {
  assert.deepEqual(nos(RT.plan(V({ from: '1', to: '200' }))).slice(0, 2), ['001', '002']);
  assert.equal(nos(RT.plan(V({ from: '1', to: '200' })))[199], '200');
  assert.deepEqual(nos(RT.plan(V({ from: '98', to: '1000' }))).slice(0, 1), ['0098']);
  assert.deepEqual(nos(RT.plan(V({ from: '1', to: '9' }))).slice(0, 1), ['1']);
  assert.deepEqual(nos(RT.plan(V({ from: '1', to: '200', pad: false }))).slice(0, 1), ['1']);
});
test('prefix or series letter goes in front of the padded number', () => {
  assert.deepEqual(nos(RT.plan(V({ from: '1', to: '50', prefix: 'A-' }))).slice(0, 1), ['A-01']);
  assert.deepEqual(nos(RT.plan(V({ from: '7', to: '7', prefix: ' B ', pad: false }))), ['B7']);
});
test('cap: 2000 tickets pass, 2001 do not, blanks count', () => {
  assert.equal(RT.plan(V({ from: '1', to: '2000' })).error, '');
  assert.equal(RT.plan(V({ from: '1', to: '2000' })).tickets.length, 2000);
  assert.equal(RT.plan(V({ from: '1', to: '2001' })).error, 'cap');
  assert.equal(RT.plan(V({ from: '1', to: '1990', blanks: '11' })).error, 'cap');
  assert.equal(RT.plan(V({ from: '500001', to: '502000' })).error, '');
  assert.equal(RT.plan(V({ from: '1', to: '999999' })).tickets.length, 0);
});
test('errors: last below first, not whole numbers, over six digits', () => {
  assert.equal(RT.plan(V({ from: '10', to: '9' })).error, 'range');
  for (const bad of [{ from: '' }, { to: 'abc' }, { from: '1.5' }, { from: '-3' }, { to: '1000000' }, { blanks: 'x' }]) {
    assert.equal(RT.plan(V(bad)).error, 'num', JSON.stringify(bad));
  }
  assert.equal(RT.plan(V({ from: ' 3 ', to: '4' })).error, '');
});
test('tickets per page and page count for the three layouts', () => {
  for (const [lay, n, pages] of [['5', 23, 5], ['10', 200, 20], ['10', 201, 21], ['20', 2000, 100], ['20', 1, 1]]) {
    const v = V({ from: '1', to: String(n), layout: lay });
    const p = RT.plan(v);
    assert.equal(p.perPage, +lay);
    assert.equal(p.pages, pages, `${n} tickets at ${lay} per page`);
    const html = RT.sheetsHtml(p, v, S);
    assert.equal(count(html, /class="rt-sheet /g), pages);
    assert.equal(count(html, /class="rt-t[ "]/g), n);
    assert.equal(count(RT.sheetsHtml(p, v, S, 1), /class="rt-sheet /g), 1, 'preview shows one sheet');
  }
  assert.equal(RT.plan(V({ layout: '7' })).perPage, 10, 'unknown layout falls back to 10');
});
test('every sheet fits A4 and US Letter (at most 186 x 250 mm)', () => {
  for (const L of Object.values(RT.LAYOUTS)) assert.ok(L.rows * L.h <= 250, JSON.stringify(L));
  const css = fs.readFileSync(path.join(TAP, 'raffle-tickets.css'), 'utf8');
  assert.match(css, /\.rt-sheet\{width:186mm;/);
  assert.match(css, /@page\{margin:12mm 10mm\}/);
  assert.ok(!/@page\s*\{[^}]*size/.test(css), 'no fixed paper size');
  assert.match(css, /\.rt-sheet\+\.rt-sheet\{break-before:page\}/);
  assert.match(css, /\.rt-t\{[^}]*break-inside:avoid/);
});
test('stub on: the stub repeats the number, with or without name and phone lines', () => {
  const v = V({ from: '1', to: '1' });
  const h = RT.sheetsHtml(RT.plan(v), v, S);
  assert.equal(count(h, /No\.&nbsp;1</g), 2);
  assert.match(h, /class="rt-stub"/);
  assert.equal(count(h, /class="rt-ln"/g), 2);
  assert.ok(h.includes('>Name<') && h.includes('>Phone<'));
  const v2 = V({ from: '1', to: '1', lines: false });
  const h2 = RT.sheetsHtml(RT.plan(v2), v2, S);
  assert.match(h2, /class="rt-stub"/);
  assert.equal(count(h2, /class="rt-ln"/g), 0);
});
test('stub off: one number per ticket, no stub, no lines', () => {
  const v = V({ from: '1', to: '3', stub: false });
  const h = RT.sheetsHtml(RT.plan(v), v, S);
  assert.ok(!h.includes('rt-stub'));
  assert.ok(!h.includes('rt-ln'));
  assert.equal(count(h, /No\.&nbsp;1</g), 1);
});
test('blanks: winning numbers first, then N blanks without number and without stub', () => {
  const v = V({ from: '1', to: '30', blanks: '170', layout: '20' });
  const p = RT.plan(v);
  assert.equal(p.tickets.length, 200);
  assert.equal(p.pages, 10);
  assert.deepEqual(nos(p).slice(28, 32), ['29', '30', '-', '-']);
  const h = RT.sheetsHtml(p, v, S);
  assert.equal(count(h, /rt-blank/g), 170);
  assert.equal(count(h, /class="rt-stub"/g), 30);
  assert.equal(count(h, />No prize</g), 170);
  assert.equal(RT.plan(V({ blanks: '' })).tickets.length, 200, 'empty blanks field means none');
});
test('the typed text is escaped and empty lines are left out', () => {
  const v = V({ from: '1', to: '1', ev: '<b>Gala</b> & "Ball"', org: '  ', price: '$2' });
  const h = RT.sheetsHtml(RT.plan(v), v, S);
  assert.ok(h.includes('&lt;b&gt;Gala&lt;/b&gt; &amp; &quot;Ball&quot;'));
  assert.ok(!h.includes('<b>Gala'));
  assert.ok(!h.includes('rt-org'));
  assert.ok(h.includes('<span class="rt-price">$2</span>'));
});

// ------------------------------------------------------------------------------------------- 2. no network
test('raffle-tickets.js makes no network request and loads nothing', () => {
  const code = src.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  for (const re of [/fetch\s*\(/, /XMLHttpRequest/, /sendBeacon/, /WebSocket/, /EventSource/, /\bimport\s*\(/,
    /https?:\/\//, /new\s+Image/, /\.src\s*=/, /createElement\(\s*['"](?:script|img|iframe|link)/, /navigator\.(?!language)/,
    /document\.cookie/, /postMessage/, /window\.open/, /location\s*=/]) {
    assert.ok(!re.test(code), String(re));
  }
  assert.equal(count(code, /localStorage\.setItem/g), 1, 'stores only the form');
});
test('raffle-tickets.css loads nothing either', () => {
  const css = fs.readFileSync(path.join(TAP, 'raffle-tickets.css'), 'utf8');
  assert.ok(!/url\(|@import/.test(css));
});

// ------------------------------------------------------------------------------------------- 3. the pages
const CODES = ['cs', 'sk', 'en', 'de', 'pl', 'fr', 'es', 'it', 'pt'];
const TICKETS = {
  cs: '/tapkasa/listky-do-tomboly.html', sk: '/tapkasa/sk/tombolove-listky/', en: '/tapkasa/printable-raffle-tickets.html',
  de: '/tapkasa/de/tombola-lose-drucken/', pl: '/tapkasa/pl/losy-na-loterie-do-druku/',
  fr: '/tapkasa/fr/billets-de-tombola-a-imprimer/', es: '/tapkasa/es/papeletas-rifa-para-imprimir/',
  it: '/tapkasa/it/biglietti-lotteria-da-stampare/', pt: '/tapkasa/pt/bilhetes-de-rifa-para-imprimir/',
};
const RAFFLE = {
  cs: '/tapkasa/tombola-na-ples.html', sk: '/tapkasa/sk/tombola-na-ples/', en: '/tapkasa/raffle-app.html',
  de: '/tapkasa/de/tombola/', pl: '/tapkasa/pl/loteria-fantowa/', fr: '/tapkasa/fr/tombola/',
  es: '/tapkasa/es/rifa-solidaria/', it: '/tapkasa/it/lotteria-di-beneficenza/', pt: '/tapkasa/pt/rifa/',
};
const fileOf = p => path.join(ROOT, p.endsWith('/') ? p + 'index.html' : p);
const read = p => fs.existsSync(fileOf(p)) ? fs.readFileSync(fileOf(p), 'utf8') : '';
const unesc = s => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&rsaquo;/g, '›').replace(/&middot;/g, '·').replace(/&amp;/g, '&');
const visible = s => unesc(s.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
const alternates = s => [...s.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">/g)].map(m => [m[1], m[2]]);
const UI_KEYS = ['no', 'name', 'phone', 'blank', 'status', 'err_num', 'err_range', 'err_cap'];
const FIELDS = ['ev', 'org', 'when', 'price', 'from', 'to', 'prefix', 'pad', 'layout', 'stub', 'lines', 'blanks'];
const sitemap = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');

for (const c of CODES) {
  const p = TICKETS[c], h = read(p), r = read(RAFFLE[c]);
  test(`${c} ${p}: exists with lang, canonical, title, h1, the form and the script`, () => {
    assert.ok(h, 'missing');
    assert.match(h, new RegExp(`<html lang="${c}(-[A-Z]{2})?">`));
    assert.ok(h.includes(`<link rel="canonical" href="${SITE}${p}">`));
    assert.match(h, /<title>[^<]{20,}<\/title>/);
    assert.match(h, /<h1>[^<]{15,}<\/h1>/);
    for (const f of FIELDS) assert.ok(h.includes(`name="${f}"`), f);
    for (const id of ['rt-form', 'rt-preview', 'rt-print', 'rt-printbtn', 'rt-reset', 'rt-status']) assert.ok(h.includes(`id="${id}"`), id);
    const scripts = [...h.matchAll(/<script src="([^"]+)"/g)].map(m => m[1]);
    assert.deepEqual(scripts, ['/tapkasa/landing.js?v=1', '/tapkasa/raffle-tickets.js?v=1']);
    assert.ok(h.includes('<link rel="stylesheet" href="/tapkasa/raffle-tickets.css?v=1">'));
  });
  test(`${c}: the script strings are all there and filled`, () => {
    const m = h.match(/<script type="application\/json" id="rt-cfg">([\s\S]*?)<\/script>/);
    assert.ok(m, 'no #rt-cfg');
    const cfg = JSON.parse(m[1]);
    assert.equal(cfg.lang, c);
    for (const k of UI_KEYS) assert.ok(typeof cfg.ui[k] === 'string' && cfg.ui[k].trim(), k);
    assert.ok(cfg.ui.status.includes('{n}') && cfg.ui.status.includes('{p}'));
    assert.match(cfg.ui.err_cap, /2[\s\u00a0.,]?000/);
    assert.equal(new Set(UI_KEYS.map(k => cfg.ui[k])).size, UI_KEYS.length, 'two strings are the same');
    assert.equal((h.match(/<option value="(5|10|20)"/g) || []).length, 3);
    assert.match(h, /name="ev" value="[^"]{5,}"/, 'example event name');
  });
  test(`${c}: hreflang set of all nine generator pages, the same on each`, () => {
    const alts = alternates(h);
    assert.deepEqual(alts.map(a => a[0]).sort(), [...CODES, 'x-default'].sort());
    for (const [l, u] of alts) {
      const want = l === 'x-default' ? TICKETS.en : TICKETS[l];
      assert.equal(u, SITE + want, l);
      assert.deepEqual(alternates(read(want)).sort(), alts.slice().sort(), `${want} differs`);
    }
    assert.ok(h.includes('class="lang"'), 'language menu');
    for (const o of CODES) if (o !== c) assert.match(h, new RegExp(`<a href="${TICKETS[o]}" lang="${o}`), `menu link ${o}`);
  });
  test(`${c}: linked from the raffle page and back`, () => {
    assert.ok(r.includes(`<li><a href="${p}">`), 'raffle page does not link the generator');
    assert.ok(h.includes(`<a href="${RAFFLE[c]}">`), 'generator does not link the raffle page');
  });
  test(`${c}: the app sentence is the availability sentence of the raffle page`, () => {
    const note = r.match(/<p class="note">([^<]*1\.4\.0[^<]*)<\/p>/);
    assert.ok(note, 'no availability note on the raffle page');
    assert.ok(unesc(h).includes(unesc(note[1])), 'generator has a different availability sentence');
    assert.ok(!h.includes('%AVAIL%') && !h.includes('%RAFFLE%'));
  });
  test(`${c}: sitemap entry with all nine alternates`, () => {
    const block = sitemap.match(new RegExp(`<url>\\s*<loc>${(SITE + p).replace(/[.?]/g, '\\$&')}</loc>[\\s\\S]*?</url>`));
    assert.ok(block, 'not in sitemap');
    assert.equal(count(block[0], /xhtml:link/g), 10);
  });
  test(`${c}: wording (no long dashes, no official or fiscal claim, no phone, only info@deriverge.com)`, () => {
    assert.ok(!/[—–]/.test(h), 'long dash');
    const t = visible(h);
    const bad = t.match(/.{0,40}\b(?:official|offiziell|officiel|oficial|ufficiale|oficjaln\w*|oficiáln\w*|oficiáln\w*|fiscal|fiskal\w*|legal|légal\w*|certif\w*|zertifiz\w*|guarantee\w*)\b.{0,20}/i);
    assert.equal(bad && bad[0], null);
    assert.ok(!/href="(?:tel|sms):/.test(h));
    const mails = [...new Set([...h.matchAll(/[\w.+-]+@[\w-]+\.[\w.]+/g)].map(m => m[0]))];
    assert.deepEqual(mails, ['info@deriverge.com']);
    assert.ok(!/mojekafe/i.test(h));
  });
  test(`${c}: does not say the app prints tickets (only that it does not)`, () => {
    const t = visible(h.match(/<section class="cta">\s*<h2>[^<]*<\/h2>\s*(<div class="prose">[\s\S]*?<\/div>)/)[1]);
    const s = t.split(/(?<=[.!?])\s+/).filter(x => /Tapkasa/.test(x) && /(print|druck|tisk|tlač|druk|imprim|stamp)/i.test(x));
    assert.ok(s.length >= 1, 'the page should say that Tapkasa does not print');
    for (const x of s) assert.match(x, /\b(not|nicht|ne\w*|nie|n'|non|no|não)\b/i, x);
  });
}

test('raffle-tickets.js and .css have no long dashes', () => {
  assert.ok(!/[—–]/.test(src));
  assert.ok(!/[—–]/.test(fs.readFileSync(path.join(TAP, 'raffle-tickets.css'), 'utf8')));
});

console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
