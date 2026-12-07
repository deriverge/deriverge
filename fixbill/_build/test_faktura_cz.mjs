// Tests of the Czech invoice pages (faktura-vzor, faktura-online): ARES lookup, QR Platba, "Další faktura".
// Node 22, no packages, no browser:
//   python3 fixbill/_build/build.py && node fixbill/_build/test_faktura_cz.mjs
// 1. fixbill/czpay.js: Czech account number to IBAN (weighted mod 11 checks, mod 97), wrong inputs, the QR Platba
//    string (amount, variable symbol, diacritics and '*' in the message), reading ARES answers (valid, without DIČ,
//    foreign types, empty), IČO check digit.
// 2. QR codes decoded back: SVGs from czpay.js are drawn into bitmaps and decoded with OpenCV (qr_decode.py through
//    `uv run --offline`); skipped with a note when OpenCV is not available.
// 3. gen.js on the built pages in a small fake DOM: QR on the invoice, the line under the account field, ARES
//    (filled, not found, ARES down, wrong IČO, the trade register sentence), "Další faktura", the shared draft.
// 4. Page rules: new page in the sitemap and linked from faktura-vzor and the Czech Fixbill page, privacy wording
//    true on pages with ARES, scripts in the right order, no long dashes, only info@deriverge.com.
// The account numbers below are made up: they only pass the check digits (bank code 9999 does not exist).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const FIX = path.dirname(here);
const ROOT = path.dirname(FIX);
const GEN = fs.readFileSync(path.join(FIX, 'gen.js'), 'utf8');
const CZ = require(path.join(FIX, 'czpay.js'));

const FAKE_ACC = '1111111111/9999';
const FAKE_ACC_PREFIX = '19-1111111111/9999';

let passed = 0, failed = 0;
const pending = [];
function test(name, fn) {
  try {
    const r = fn();
    if (r && typeof r.then === 'function') { pending.push(r.then(() => { passed++; }, (err) => report(name, err))); return; }
    passed++;
  } catch (err) { report(name, err); }
}
function report(name, err) {
  failed++;
  console.log('FAIL ' + name + '\n     ' + (err && err.stack ? err.stack.split('\n').slice(0, 3).join('\n     ') : err));
}

// Independent IBAN check with BigInt (not the code under test).
function ibanValid(iban) {
  const s = iban.slice(4) + iban.slice(0, 4);
  const d = s.replace(/[A-Z]/g, (c) => String(c.charCodeAt(0) - 55));
  return BigInt(d) % 97n === 1n;
}

// ------------------------------------------------------------------------------------------- accounts

test('account: number without prefix to IBAN', () => {
  const a = CZ.account(FAKE_ACC);
  assert.equal(a.err, '');
  assert.equal(a.iban.length, 24);
  assert.match(a.iban, /^CZ\d{2}9999000000\d{10}$/);
  assert.equal(a.iban.slice(14), '1111111111');
  assert.ok(ibanValid(a.iban));
});
test('account: with prefix, spaces and a typed IBAN give the same IBAN', () => {
  const a = CZ.account(FAKE_ACC_PREFIX);
  assert.equal(a.err, '');
  assert.equal(a.iban.slice(4), '99990000191111111111');
  assert.ok(ibanValid(a.iban));
  assert.equal(CZ.account(' 19 - 1111111111 / 9999 ').iban, a.iban);
  const typed = CZ.ibanShow(a.iban).toLowerCase();  // "cz.. 9999 ..." with spaces, lower case
  assert.deepEqual(CZ.account(typed), { iban: a.iban, err: '' });
});
test('account: wrong inputs', () => {
  assert.equal(CZ.account('').err, 'empty');
  assert.equal(CZ.account('   ').err, 'empty');
  assert.equal(CZ.account('123456789/0100').err, 'acc', 'number fails mod 11');
  assert.equal(CZ.account('1111111112/9999').err, 'acc');
  assert.equal(CZ.account('11-1111111111/9999').err, 'acc', 'prefix fails mod 11');
  assert.equal(CZ.account('0000000000/9999').err, 'acc', 'all zeros');
  assert.equal(CZ.account('1111111111/999').err, 'format', 'bank code of 3 digits');
  assert.equal(CZ.account('1111111111').err, 'format', 'no bank code');
  assert.equal(CZ.account('1234567-1111111111/9999').err, 'format', 'prefix of 7 digits');
  assert.equal(CZ.account('účet').err, 'format');
  const good = CZ.account(FAKE_ACC).iban;
  const badCheck = good.slice(0, 2) + String((Number(good.slice(2, 4)) + 1) % 100).padStart(2, '0') + good.slice(4);
  assert.equal(CZ.account(badCheck).err, 'iban', 'wrong IBAN check digits');
  assert.equal(CZ.account(good.slice(0, 23)).err, 'iban', 'Czech IBAN too short');
  assert.equal(CZ.account('DE89370400440532013000').err, 'foreign', 'valid German IBAN, not Czech');
});
test('accOk weights: prefix 10 5 8 4 2 1, number 6 3 7 9 10 5 8 4 2 1', () => {
  assert.ok(CZ.accOk('', '1111111111'));       // 55
  assert.ok(CZ.accOk('19', '1111111111'));     // 2 + 9 = 11
  assert.ok(!CZ.accOk('', '1'), 'needs two non-zero digits');
  assert.ok(!CZ.accOk('', '11'), '2 + 1 = 3');
  assert.ok(!CZ.accOk('1', '1111111111'), 'prefix 1: 1');
});

// ------------------------------------------------------------------------------------------- SPD

const IBAN = CZ.account(FAKE_ACC).iban;
test('SPD: exact string with amount, VS and message', () => {
  assert.equal(CZ.spd({ iban: IBAN, amount: 1234.5, vs: '2026001', msg: 'Faktura 2026001' }),
    `SPD*1.0*ACC:${IBAN}*AM:1234.50*CC:CZK*X-VS:2026001*MSG:Faktura 2026001`);
});
test('SPD: amount with two decimals, at most 10 characters', () => {
  assert.match(CZ.spd({ iban: IBAN, amount: 0.1 + 0.2, vs: '', msg: '' }), /\*AM:0\.30\*CC:CZK$/);
  assert.match(CZ.spd({ iban: IBAN, amount: 9999999.99, vs: '', msg: '' }), /\*AM:9999999\.99\*/);
  assert.equal(CZ.spd({ iban: IBAN, amount: 10000000, vs: '', msg: '' }), '', '11 characters');
  assert.equal(CZ.spd({ iban: IBAN, amount: 0, vs: '1', msg: 'x' }), '');
  assert.equal(CZ.spd({ iban: IBAN, amount: -5, vs: '1', msg: 'x' }), '');
  assert.equal(CZ.spd({ iban: '', amount: 5, vs: '1', msg: 'x' }), '');
});
test('SPD: variable symbol digits only, at most 10', () => {
  assert.match(CZ.spd({ iban: IBAN, amount: 1, vs: 'FV-2026/001', msg: '' }), /\*X-VS:2026001$/);
  assert.match(CZ.spd({ iban: IBAN, amount: 1, vs: '0012', msg: '' }), /\*X-VS:0012$/);
  assert.doesNotMatch(CZ.spd({ iban: IBAN, amount: 1, vs: '12345678901', msg: '' }), /X-VS/);
  assert.doesNotMatch(CZ.spd({ iban: IBAN, amount: 1, vs: 'ABC', msg: '' }), /X-VS/);
  assert.equal(CZ.vs('2026 001'), '2026001');
});
test('SPD: diacritics, star and length of the message', () => {
  const s = CZ.spd({ iban: IBAN, amount: 1, vs: '', msg: 'Faktura č. 5 Žluťoučký kůň * úpěl ďábelské ódy' });
  assert.match(s, /\*MSG:Faktura c\. 5 Zlutoucky kun %2A upel dabelske ody$/);
  const long = CZ.spd({ iban: IBAN, amount: 1, vs: '', msg: 'ř'.repeat(80) });
  assert.equal(/\*MSG:(.*)$/.exec(long)[1], 'r'.repeat(60));
  assert.ok(!/[^\x20-\x7e]/.test(s), 'ASCII only');
  assert.equal(s.split('*').length, 6, 'the star in the message does not add a field');
});

// ------------------------------------------------------------------------------------------- ARES

// Trimmed answer of ARES for a public company (27082440, 4 December 2026).
const ARES_OK = {
  ico: '27082440', obchodniJmeno: 'Alza.cz a.s.', pravniForma: '121', dic: 'CZ27082440',
  sidlo: { kodStatu: 'CZ', nazevObce: 'Praha', nazevMestskeCastiObvodu: 'Praha 7', nazevUlice: 'Jankovcova',
    cisloDomovni: 1522, cisloOrientacni: 53, nazevCastiObce: 'Holešovice', psc: 17000,
    textovaAdresa: 'Jankovcova 1522/53, Holešovice, 17000 Praha 7' },
};
// Made up: a sole trader without DIČ, house number only (village without streets).
const ARES_NO_DIC = {
  ico: '99999994', obchodniJmeno: '  Testovací   Živnostník ', pravniForma: '101',
  sidlo: { nazevObce: 'Testov', nazevCastiObce: 'Testov', cisloDomovni: 12, psc: 99901 },
};
test('ARES: valid answer', () => {
  assert.deepEqual(CZ.ares(ARES_OK, '27082440'), { ico: '27082440', name: 'Alza.cz a.s.', street: 'Jankovcova 1522/53',
    zip: '170 00', city: 'Praha 7', form: '121', dic: 'CZ27082440' });
});
test('ARES: without DIČ, house number only, spaces folded', () => {
  assert.deepEqual(CZ.ares(ARES_NO_DIC), { ico: '99999994', name: 'Testovací Živnostník', street: 'Testov 12',
    zip: '999 01', city: 'Testov', form: '101', dic: '' });
});
test('ARES: foreign types and odd values', () => {
  const odd = {
    ico: 27082440, obchodniJmeno: '<img src=x onerror=alert(1)>\u0000Firma\n s.r.o.', dic: { x: 1 }, pravniForma: ['121'],
    sidlo: [{ nazevUlice: 'X' }],
  };
  const a = CZ.ares(odd);
  assert.equal(a.ico, '27082440', 'number IČO read as text');
  assert.equal(a.name, '<img src=x onerror=alert(1)> Firma s.r.o.', 'kept as plain text, control characters gone');
  assert.equal(a.dic, '');
  assert.equal(a.form, '');
  assert.equal(a.street, '');
  assert.equal(CZ.ares({ ...ARES_OK, dic: 'DE123456789' }).dic, '', 'only a Czech DIČ');
  assert.equal(CZ.ares({ ...ARES_OK, obchodniJmeno: 'x'.repeat(500) }).name.length, 160);
  const textOnly = CZ.ares({ ico: '27082440', obchodniJmeno: 'A', sidlo: { textovaAdresa: 'Ulice 1, Obec, 10000 Obec', psc: 'abc' } });
  assert.equal(textOnly.street, 'Ulice 1');
  assert.equal(textOnly.zip, 'abc');
});
test('ARES: empty, wrong or not matching answers give null', () => {
  for (const j of [null, undefined, '', 'text', 42, [], {}, { ico: '27082440' }, { obchodniJmeno: 'A' },
    { ico: '27082441', obchodniJmeno: 'A' }, { kod: 'NENALEZENO', popis: 'x' }]) {
    assert.equal(CZ.ares(j), null, JSON.stringify(j));
  }
  assert.equal(CZ.ares(ARES_OK, '99999994'), null, 'answer for another IČO');
});
test('IČO check digit', () => {
  assert.equal(CZ.icoOk('27082440'), '27082440');
  assert.equal(CZ.icoOk('2708 2440'), '27082440');
  assert.equal(CZ.icoOk('99999994'), '99999994');
  assert.equal(CZ.icoOk('12345678'), '');
  assert.equal(CZ.icoOk('1234567'), '');
  assert.equal(CZ.icoOk('abcdefgh'), '');
  assert.equal(CZ.icoOk('00006947'), '00006947', 'leading zeros');
});

// ------------------------------------------------------------------------------------------- QR decoded back

const shotDir = fs.mkdtempSync(path.join(os.tmpdir(), 'faktura-qr-'));
const QR_CASES = {
  short: `SPD*1.0*ACC:${IBAN}*AM:1.00*CC:CZK`,
  invoice: CZ.spd({ iban: IBAN, amount: 27588.6, vs: '2026001', msg: 'Faktura 2026001' }),
  prefix: CZ.spd({ iban: CZ.account(FAKE_ACC_PREFIX).iban, amount: 9999999.99, vs: '9999999999', msg: 'Faktura č. 9999999999 Žluťoučký kůň*' }),
  long: CZ.spd({ iban: IBAN, amount: 1, vs: '1', msg: 'Ř'.repeat(60) }),
  utf8: 'Příliš žluťoučký kůň úpěl ďábelské ódy',
};
const files = Object.entries(QR_CASES).map(([k, t]) => {
  const f = path.join(shotDir, k + '.svg');
  fs.writeFileSync(f, CZ.qrSvg(t));
  return f;
});
let decoded = null, decodeNote = '';
try {
  const outJson = execFileSync('uv', ['run', '--offline', '--quiet', '--no-project', '--with', 'opencv-python', '--with', 'numpy',
    'python', path.join(here, 'qr_decode.py'), ...files], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  decoded = JSON.parse(outJson.trim().split('\n').pop());
} catch (err) {
  decodeNote = String(err.message || err).split('\n')[0];
}
if (decoded) {
  test('QR codes decode back to the same text (OpenCV)', () => {
    Object.entries(QR_CASES).forEach(([k, t], i) => assert.equal(decoded[files[i]], t, k));
  });
} else {
  console.log('SKIP QR decoding: OpenCV through uv not available (' + decodeNote + ')');
}
test('QR as data URL is an SVG picture, black on white', () => {
  const u = CZ.qrDataUrl(QR_CASES.invoice);
  assert.ok(u.startsWith('data:image/svg+xml;charset=utf-8,'));
  const svg = decodeURIComponent(u.slice(u.indexOf(',') + 1));
  assert.match(svg, /^<svg xmlns="http:\/\/www\.w3\.org\/2000\/svg" viewBox="0 0 (\d+) \1"/);
  assert.match(svg, /fill="#fff"/);
  assert.doesNotMatch(svg, /<script|on\w+=/);
});

// ------------------------------------------------------------------------------------------- fake DOM

const read = (p) => fs.readFileSync(path.join(FIX, p, 'index.html'), 'utf8');
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&middot;/g, '·').replace(/&rsaquo;/g, '›').replace(/&rarr;/g, '→').replace(/&amp;/g, '&');
function parseAttrs(s) {
  const a = {};
  for (const m of s.matchAll(/([\w-]+)(?:="([^"]*)")?/g)) a[m[1]] = m[2] == null ? '' : unesc(m[2]);
  return a;
}
function parseFields(h) {
  const form = /<form class="gen-form[^"]*" id="gen-form"[\s\S]*?<\/form>/.exec(h)[0];
  const out = [];
  for (const m of form.matchAll(/<input ([^>]*)>|<textarea ([^>]*)>([\s\S]*?)<\/textarea>|<select ([^>]*)>([\s\S]*?)<\/select>/g)) {
    if (m[1] != null) out.push({ tag: 'input', attrs: parseAttrs(m[1]) });
    else if (m[2] != null) out.push({ tag: 'textarea', attrs: parseAttrs(m[2]), text: unesc(m[3]) });
    else {
      const opts = [...m[5].matchAll(/<option ([^>]*)>([\s\S]*?)<\/option>/g)].map((o) => ({ attrs: parseAttrs(o[1]), text: unesc(o[2]) }));
      out.push({ tag: 'select', attrs: parseAttrs(m[4]), opts });
    }
  }
  return out.filter((f) => 'data-f' in f.attrs);
}
class El {
  constructor(tag) {
    this.tagName = tag.toUpperCase(); this.children = []; this.className = ''; this.attrs = {}; this.dataset = {};
    this._text = ''; this.hidden = false; this.listeners = {}; this.disabled = false;
    const self = this;
    this.classList = {
      toggle(c, on) { const s = new Set(self.className.split(' ').filter(Boolean)); if (on) s.add(c); else s.delete(c); self.className = [...s].join(' '); },
    };
  }
  appendChild(c) { this.children.push(c); return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return this.attrs[k] == null ? null : this.attrs[k]; }
  addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); }
  fire(t, ev) { (this.listeners[t] || []).forEach((f) => f(ev || { target: this, preventDefault() {} })); }
  closest() { return this.label || (this.label = new El('label')); }
  focus() { this.focused = true; }
  get textContent() { return this.nodeType === 3 ? this._text : this._text + this.children.map((c) => c.textContent).join(''); }
  set textContent(v) { this.children = []; this._text = v == null ? '' : String(v); }
}
function find(root, pred, out = []) { for (const c of root.children) { if (pred(c)) out.push(c); find(c, pred, out); } return out; }
function makeField(f) {
  const el = new El(f.tag);
  el.name = f.attrs.name;
  el.placeholder = f.attrs.placeholder || '';
  for (const [k, v] of Object.entries(f.attrs)) if (k.startsWith('data-')) el.dataset[k.slice(5).replace(/-(\w)/g, (_, c) => c.toUpperCase())] = v;
  if (f.tag === 'input') { el.type = f.attrs.type; el.value = f.attrs.value || ''; el.checked = 'checked' in f.attrs; }
  else if (f.tag === 'textarea') { el.type = 'textarea'; el.value = f.text; }
  else {
    el.type = 'select-one';
    el.options = f.opts.map((o) => ({ value: o.attrs.value, text: o.text, dataset: { note: o.attrs['data-note'], tax: o.attrs['data-tax'] } }));
    const sel = f.opts.findIndex((o) => 'selected' in o.attrs);
    el.selectedIndex = sel < 0 ? 0 : sel;
    Object.defineProperty(el, 'value', {
      get() { return el.options[el.selectedIndex] ? el.options[el.selectedIndex].value : ''; },
      set(v) { el.selectedIndex = el.options.findIndex((o) => o.value === v); },
    });
  }
  return el;
}

// Runs czpay.js + gen.js on a built page. Returns helpers to set fields, click buttons and read the document.
function page(p, { store = {}, fetch = null, confirm = () => true } = {}) {
  const h = read(p);
  const fields = parseFields(h).map(makeField);
  const form = new El('form'), out = new El('div');
  const cfgEl = new El('script'); cfgEl._text = /<script type="application\/json" id="gen-cfg">([\s\S]*?)<\/script>/.exec(h)[1];
  const ids = { 'gen-cfg': cfgEl, 'gen-form': form, 'gen-doc': out, 'gen-reset': new El('button') };
  for (const m of h.matchAll(/id="(gen-items|gen-add|gen-next|ares-btn-[sb]|ares-msg-[sb]|acc-msg)"/g)) ids[m[1]] = new El('x');
  form.querySelectorAll = (sel) => { if (sel === '[data-f]') return fields; throw new Error('selector ' + sel); };
  form.querySelector = () => null;
  const document = {
    title: 'page', getElementById: (id) => ids[id] || null, createElement: (t) => new El(t),
    createTextNode: (t) => { const n = new El('#text'); n.nodeType = 3; n._text = String(t); return n; },
    querySelectorAll: () => [],
  };
  const calls = [];
  const window = { addEventListener() {}, print() {}, confirm, devicePixelRatio: 1, FixbillCZ: CZ,
    fetch: (url, opt) => { calls.push({ url, opt }); return fetch ? fetch(url, opt) : Promise.reject(new Error('offline')); } };
  const localStorage = { getItem: (k) => store[k] || null, setItem: (k, v) => { store[k] = v; }, removeItem: (k) => { delete store[k]; } };
  vm.runInNewContext(GEN, { document, window, localStorage, console, setTimeout, clearTimeout, AbortController });
  const field = (n) => fields.find((f) => f.name === n);
  return {
    h, ids, store, calls, field,
    cfg: JSON.parse(unesc(cfgEl._text).replace(/<\\\//g, '</')),
    set(vals) {
      for (const [n, v] of Object.entries(vals)) { assert.ok(field(n), 'no field ' + n); field(n).value = v; }
      form.fire('change', { target: {} });
    },
    paper: () => out.children[0],
    text: () => out.children[0].textContent,
    click: (id) => ids[id].fire('click'),
  };
}
const settle = () => new Promise((r) => setTimeout(r, 0));
const nb = (s) => s.replace(/[\u00a0\u202f]/g, ' ');
const CS_PAGES = ['cs/faktura-vzor/', 'cs/faktura-online/'];

for (const p of CS_PAGES) {
  test(`${p}: QR Platba on the invoice with the total and the VS`, () => {
    const g = page(p);
    assert.equal(find(g.paper(), (e) => e.className === 'd-qr').length, 0, 'no QR without an account');
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.empty);
    g.set({ account: FAKE_ACC, number: 'FV-2026/007' });
    const qr = find(g.paper(), (e) => e.className === 'd-qr');
    assert.equal(qr.length, 1);
    const img = find(qr[0], (e) => e.tagName === 'IMG')[0];
    // example lines: 12 × 950 + 2 100 + 6 × 650 = 17 400, no VAT
    const want = CZ.spd({ iban: IBAN, amount: 17400, vs: '2026007', msg: 'Faktura FV-2026/007' });
    assert.equal(want, `SPD*1.0*ACC:${IBAN}*AM:17400.00*CC:CZK*X-VS:2026007*MSG:Faktura FV-2026/007`);
    assert.equal(img.src, CZ.qrDataUrl(want));
    assert.equal(img.alt, g.cfg.cz.qrAlt);
    assert.ok(g.text().includes('QR Platba') && g.text().includes(FAKE_ACC));
    assert.match(g.ids['acc-msg'].className, /\bok\b/);
    assert.ok(g.ids['acc-msg'].textContent.includes(CZ.ibanShow(IBAN)));
    // VAT payer 21 %: 17 400 + 3 654 = 21 054
    g.set({ tax: '21' });
    const img2 = find(g.paper(), (e) => e.className === 'd-qr')[0].children[0];
    assert.equal(img2.src, CZ.qrDataUrl(want.replace('AM:17400.00', 'AM:21054.00')));
    assert.ok(nb(g.text()).includes('21 054,00 Kč'));
    // a VS typed by hand wins
    g.set({ ref: '555' });
    assert.equal(find(g.paper(), (e) => e.className === 'd-qr')[0].children[0].src,
      CZ.qrDataUrl(want.replace('AM:17400.00', 'AM:21054.00').replace('X-VS:2026007', 'X-VS:555')));
  });
  test(`${p}: no QR and a plain message for a wrong account, euro or zero`, () => {
    const g = page(p);
    const none = () => find(g.paper(), (e) => e.className === 'd-qr').length === 0;
    g.set({ account: '123456789/0100' });
    assert.ok(none());
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.acc);
    assert.match(g.ids['acc-msg'].className, /\bbad\b/);
    assert.ok(g.text().includes('123456789/0100'), 'the account is still printed as typed');
    g.set({ account: 'CZ00 1234' });
    assert.ok(none()); assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.iban);
    g.set({ account: 'DE89370400440532013000' });
    assert.ok(none()); assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.foreign);
    g.set({ account: 'abc' });
    assert.ok(none()); assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.format);
    g.set({ account: FAKE_ACC, cur: 'EUR' });
    assert.ok(none()); assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.cur);
    g.set({ cur: 'CZK', number: '12345678901' });
    assert.ok(!none());
    assert.ok(g.ids['acc-msg'].textContent.startsWith('Na faktuře je QR Platba') && g.ids['acc-msg'].textContent.includes('10 číslic'));
    assert.doesNotMatch(decodeURIComponent(find(g.paper(), (e) => e.className === 'd-qr')[0].children[0].src), /X-VS/);
  });
  test(`${p}: QR with no lines is not shown`, () => {
    const key = 'fixbill-gen:cs-faktura-vzor';
    const store = { [key]: JSON.stringify({ f: { account: FAKE_ACC }, items: [] }) };
    const g = page(p, { store });
    assert.equal(find(g.paper(), (e) => e.className === 'd-qr').length, 0);
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.cz.msg.amount);
  });
}

test('ARES: buyer filled from the answer, nothing else sent', async () => {
  const g = page('cs/faktura-online/', { fetch: async () => ({ ok: true, status: 200, json: async () => ARES_OK }) });
  g.set({ b_ico: '2708 2440' });
  g.click('ares-btn-b');
  assert.equal(g.ids['ares-msg-b'].textContent, g.cfg.cz.msg.aresBusy);
  assert.equal(g.ids['ares-btn-b'].disabled, true);
  await settle(); await settle(); await settle();
  assert.equal(g.calls.length, 1);
  assert.equal(g.calls[0].url, 'https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/27082440');
  assert.equal(g.calls[0].opt.credentials, 'omit');
  assert.equal(g.field('b_name').value, 'Alza.cz a.s.');
  assert.equal(g.field('b_addr').value, 'Jankovcova 1522/53\n170 00 Praha 7');
  assert.equal(g.field('b_ids').value, 'IČO: 27082440\nDIČ: CZ27082440');
  assert.equal(g.field('b_ico').value, '27082440');
  assert.equal(g.ids['ares-msg-b'].textContent, 'Vyplněno z ARES (Alza.cz a.s.). Údaje prosím zkontrolujte.');
  assert.equal(g.ids['ares-btn-b'].disabled, false);
  assert.ok(g.text().includes('Alza.cz a.s.') && g.text().includes('DIČ: CZ27082440'), 'on the invoice');
});
test('ARES: supplier company loses the trade register sentence, sole trader gets it', async () => {
  const g = page('cs/faktura-vzor/', { fetch: async () => ({ ok: true, status: 200, json: async () => ARES_OK }) });
  assert.equal(g.field('s_extra').value, g.cfg.cz.fo);
  g.set({ s_ico: '27082440' });
  g.click('ares-btn-s');
  await settle(); await settle(); await settle();
  assert.equal(g.field('s_extra').value, '');
  assert.ok(g.ids['ares-msg-s'].textContent.endsWith(g.cfg.cz.msg.aresReg));
  const g2 = page('cs/faktura-vzor/', { fetch: async () => ({ ok: true, status: 200, json: async () => ARES_NO_DIC }) });
  g2.set({ s_ico: '99999994', s_extra: '' });
  g2.click('ares-btn-s');
  await settle(); await settle(); await settle();
  assert.equal(g2.field('s_extra').value, g2.cfg.cz.fo);
  assert.equal(g2.field('s_ids').value, 'IČO: 99999994', 'no DIČ line');
  assert.equal(g2.field('s_addr').value, 'Testov 12\n999 01 Testov');
});
test('ARES: not found, ARES down, wrong answer, wrong IČO', async () => {
  const g = page('cs/faktura-online/', { fetch: async () => ({ ok: false, status: 404, json: async () => ({}) }) });
  g.set({ b_ico: '99999994', b_name: 'Ručně' });
  g.click('ares-btn-b');
  await settle(); await settle(); await settle();
  assert.equal(g.ids['ares-msg-b'].textContent, 'IČO 99999994 v ARES není. Vyplňte údaje ručně.');
  assert.equal(g.field('b_name').value, 'Ručně', 'fields stay as they were');
  const down = page('cs/faktura-online/');  // fetch rejects
  down.set({ b_ico: '27082440' });
  down.click('ares-btn-b');
  await settle(); await settle(); await settle();
  assert.equal(down.ids['ares-msg-b'].textContent, down.cfg.cz.msg.aresFail);
  assert.equal(down.ids['ares-btn-b'].disabled, false);
  const e500 = page('cs/faktura-online/', { fetch: async () => ({ ok: false, status: 500, json: async () => ({}) }) });
  e500.set({ b_ico: '27082440' });
  e500.click('ares-btn-b');
  await settle(); await settle(); await settle();
  assert.equal(e500.ids['ares-msg-b'].textContent, e500.cfg.cz.msg.aresFail);
  const other = page('cs/faktura-online/', { fetch: async () => ({ ok: true, status: 200, json: async () => ARES_NO_DIC }) });
  other.set({ b_ico: '27082440' });
  other.click('ares-btn-b');
  await settle(); await settle(); await settle();
  assert.equal(other.ids['ares-msg-b'].textContent, 'IČO 27082440 v ARES není. Vyplňte údaje ručně.', 'answer for another IČO');
  const bad = page('cs/faktura-online/');
  bad.set({ b_ico: '12345678' });
  bad.click('ares-btn-b');
  assert.equal(bad.ids['ares-msg-b'].textContent, bad.cfg.cz.msg.aresBad);
  bad.set({ b_ico: '' });
  bad.click('ares-btn-b');
  assert.equal(bad.ids['ares-msg-b'].textContent, bad.cfg.cz.msg.aresEmpty);
  assert.equal(bad.calls.length, 0, 'no request for a wrong IČO');
  const short = page('cs/faktura-online/');
  short.set({ b_ico: '6947' });
  short.click('ares-btn-b');
  assert.equal(short.calls[0].url.slice(-8), '00006947', 'leading zeros added');
});
test('IČO typed without ARES still gets onto the invoice', () => {
  const g = page('cs/faktura-online/');
  g.set({ b_ico: '27082440', b_ids: '' });
  assert.ok(g.text().includes('IČO: 27082440'));
  g.set({ b_ico: '12345678' });
  assert.ok(!g.text().includes('12345678'), 'not a wrong one');
});

test('Další faktura: keeps the supplier and payment, clears buyer and lines, number + 1', () => {
  const g = page('cs/faktura-online/');
  g.set({ s_name: 'Dodavatel Test', s_ico: '27082440', account: FAKE_ACC, b_name: 'Odběratel Test', b_ico: '99999994',
    b_addr: 'Někde 1', number: '2026009', ref: '77', tax: '21', notes: 'Děkujeme.', issue: '2026-01-02' });
  g.click('gen-next');
  assert.equal(g.field('s_name').value, 'Dodavatel Test');
  assert.equal(g.field('s_ico').value, '27082440');
  assert.equal(g.field('account').value, FAKE_ACC);
  assert.equal(g.field('tax').value, '21');
  assert.equal(g.field('notes').value, 'Děkujeme.');
  for (const n of ['b_name', 'b_ico', 'b_addr', 'b_ids', 'ref']) assert.equal(g.field(n).value, '', n);
  assert.equal(g.field('number').value, '2026010');
  assert.notEqual(g.field('issue').value, '2026-01-02', 'fresh dates');
  const saved = JSON.parse(g.store['fixbill-gen:cs-faktura-vzor']);
  assert.deepEqual(saved.items, [{ d: '', q: '1', u: '', p: '' }]);
  assert.equal(saved.f.b_name, '');
  assert.equal(find(g.paper(), (e) => e.className === 'd-qr').length, 0, 'no amount yet, no QR');
  assert.ok(g.field('b_ico').focused, 'focus on the buyer');
});
test('Další faktura: number formats and the question', () => {
  for (const [a, b] of [['FV-0099', 'FV-0100'], ['99', '100'], ['2026/009-A', '2026/010-A'], ['ABC', 'ABC'], ['', '']]) {
    const g = page('cs/faktura-online/');
    g.set({ number: a });
    g.click('gen-next');
    assert.equal(g.field('number').value, b, a);
  }
  const no = page('cs/faktura-online/', { confirm: () => false });
  no.set({ b_name: 'Zůstane', number: '5' });
  no.click('gen-next');
  assert.equal(no.field('b_name').value, 'Zůstane');
  assert.equal(no.field('number').value, '5');
});
test('both Czech invoice pages share the draft (supplier ready on the other page)', () => {
  const a = page('cs/faktura-vzor/');
  a.set({ s_name: 'Sdílený dodavatel', account: FAKE_ACC });
  const b = page('cs/faktura-online/', { store: a.store });
  assert.equal(b.field('s_name').value, 'Sdílený dodavatel');
  assert.equal(b.field('account').value, FAKE_ACC);
});

// ------------------------------------------------------------------------------------------- page rules

const visible = (h) => unesc(h.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ')
  .replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
test('new page: title, description, h1, canonical, FAQ, structured data', () => {
  const h = read('cs/faktura-online/');
  assert.match(h, /<title>Faktura online zdarma bez registrace, s ARES a QR Platbou<\/title>/);
  assert.match(h, /<link rel="canonical" href="https:\/\/deriverge\.com\/fixbill\/cs\/faktura-online\/">/);
  assert.match(h, /<h1>Faktura online zdarma, bez registrace<\/h1>/);
  assert.match(h, /"@type": "FAQPage"/);
  assert.match(h, /"@type": "WebApplication"/);
  assert.match(h, /"@type": "BreadcrumbList"/);
  const desc = unesc(/<meta name="description" content="([^"]*)">/.exec(h)[1]);
  assert.ok(desc.length >= 120 && desc.length <= 170, desc.length + ' ' + desc);
  assert.ok(/faktur/i.test(desc) && /bez registrace/.test(desc) && /ARES/.test(desc));
  assert.ok(h.includes('href="/fixbill/cs/faktura-vzor/"'), 'links the template page');
  assert.ok(h.includes('href="/fixbill/cs/"'), 'links the Czech app page');
});
test('links to the new page from faktura-vzor and the Czech Fixbill page; sitemap', () => {
  assert.ok(read('cs/faktura-vzor/').includes('href="/fixbill/cs/faktura-online/"'));
  assert.ok(read('cs/').includes('href="/fixbill/cs/faktura-online/"'));
  const sm = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
  assert.equal(sm.split('<loc>https://deriverge.com/fixbill/cs/faktura-online/</loc>').length - 1, 1);
});
test('scripts: czpay.js before gen.js on the Czech invoice pages only', () => {
  for (const p of CS_PAGES) {
    const h = read(p);
    assert.ok(h.indexOf('/fixbill/czpay.js') > 0 && h.indexOf('/fixbill/czpay.js') < h.indexOf('/fixbill/gen.js'), p);
  }
  for (const p of ['cs/vykaz-prace-vzor/', 'cs/cenova-nabidka-vzor/', 'de/rechnungsvorlage/']) {
    if (fs.existsSync(path.join(FIX, p, 'index.html'))) assert.ok(!read(p).includes('czpay.js'), p);
  }
});
test('Czech quote and work report keep their own form: no ARES, no QR, no shared draft, no "Další faktura"', () => {
  for (const p of ['cs/cenova-nabidka-vzor/', 'cs/vykaz-prace-vzor/']) {
    const h = read(p);
    const cfg = JSON.parse(unesc(/<script type="application\/json" id="gen-cfg">([\s\S]*?)<\/script>/.exec(h)[1]).replace(/<\\\//g, '</'));
    assert.ok(!('cz' in cfg) && !('store' in cfg) && !(cfg.ui && cfg.ui.next), p);
    assert.ok(!h.includes('id="gen-next"') && !h.includes('ares-btn') && !h.includes('ARES'), p);
    assert.match(visible(h), /Údaje zůstávají jen ve vašem prohlížeči/, p);
  }
});
test('privacy wording true on pages with ARES; wording rules', () => {
  for (const p of CS_PAGES) {
    const h = read(p), t = visible(h);
    assert.doesNotMatch(t, /nic se nikam neodesílá|nic neodesíláme|neopouštějí váš prohlížeč/i, p);
    assert.doesNotMatch(unesc(/<meta name="description" content="([^"]*)">/.exec(h)[1]), /neodesílá/);
    assert.ok(t.includes('Načíst z ARES') && /registr/.test(t), p);
    assert.ok(!/[–—]/.test(h), 'long dash in ' + p);
    const mails = new Set(h.match(/[\w.+-]+@[\w-]+\.[\w.]+/g) || []);
    mails.delete('info@deriverge.com'); mails.delete('name@example.com');
    assert.deepEqual([...mails], [], p);
    assert.doesNotMatch(t, /\+420|\b\d{3} \d{3} \d{3}\b/, 'no phone number');
  }
  assert.doesNotMatch(visible(read('cs/')), /Nic se nikam neodesílá/);
  const js = fs.readFileSync(path.join(FIX, 'czpay.js'), 'utf8') + GEN;
  assert.ok(!/[–—]/.test(js), 'no long dash in the scripts');
});

await Promise.all(pending);
fs.rmSync(shotDir, { recursive: true, force: true });
console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
