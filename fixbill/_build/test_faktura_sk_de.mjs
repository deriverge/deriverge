// Tests of the German and Slovak invoice pages (rechnung-kleinunternehmer, rechnung-online-erstellen, sk/faktura-vzor,
// sk/faktura-online): GiroCode, PAY by square, the Slovak register RPO, "Nächste Rechnung" / "Ďalšia faktúra".
// Node 22, no packages, no browser:
//   python3 fixbill/_build/build.py && node fixbill/_build/test_faktura_sk_de.mjs
// 1. fixbill/eupay.js: IBAN found in free text (DE, SK, more lines, BIC, wrong check digits, outside SEPA), the EPC
//    string (EPC069-12 version 002), PAY by square unpacked again by Python (base32hex, header, length, raw LZMA1
//    through the standard library lzma, CRC32, fields), reading RPO answers.
// 2. QR codes decoded back with OpenCV (qr_decode.py through `uv run --offline`); skipped with a note without it.
// 3. gen.js on the built pages in a small fake DOM: QR on the invoice and the line under the account field, the
//    register lookup (filled, not found, busy server with one retry, down, wrong IČO), next invoice, shared drafts.
// 4. Page rules: new pages in the sitemap and linked, privacy wording true, scripts in order, no long dashes, only
//    info@deriverge.com, no company search claimed on the German pages.
// All IBANs below are made up with BigInt check digits; bank codes 99999999 and 9999 do not exist.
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
const EU = require(path.join(FIX, 'eupay.js'));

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

// Independent IBAN arithmetic with BigInt (not the code under test).
function ibanValid(iban) {
  const d = (iban.slice(4) + iban.slice(0, 4)).replace(/[A-Z]/g, (c) => String(c.charCodeAt(0) - 55));
  return BigInt(d) % 97n === 1n;
}
function makeIban(cc, bban) {
  const d = (bban + cc + '00').replace(/[A-Z]/g, (c) => String(c.charCodeAt(0) - 55));
  return cc + String(98n - BigInt(d) % 97n).padStart(2, '0') + bban;
}
const DE_IBAN = makeIban('DE', '999999990123456789');   // 22 characters
const SK_IBAN = makeIban('SK', '99990000001111111111');  // 24 characters
const XK_IBAN = makeIban('XK', '1212012345678906');      // valid check digits, Kosovo is not in SEPA
const show = (s) => s.replace(/(.{4})/g, '$1 ').trim();

// ------------------------------------------------------------------------------------------- IBAN

test('IBAN: made-up test IBANs pass the independent check', () => {
  assert.equal(DE_IBAN.length, 22); assert.equal(SK_IBAN.length, 24);
  assert.ok(ibanValid(DE_IBAN) && ibanValid(SK_IBAN) && ibanValid(XK_IBAN));
});
test('IBAN: found in the German bank details field', () => {
  const ok = { iban: DE_IBAN, err: '' };
  assert.deepEqual(EU.findIban(DE_IBAN), ok);
  assert.deepEqual(EU.findIban(show(DE_IBAN).toLowerCase()), ok);
  assert.deepEqual(EU.findIban(`Max Muster\nIBAN ${show(DE_IBAN)}\nBIC TESTDEFFXXX`), ok);
  assert.deepEqual(EU.findIban(`Sparkasse Musterstadt, IBAN: ${show(DE_IBAN)}, BIC: TESTDEFF`), ok);
  assert.deepEqual(EU.findIban(`IBAN ${show(DE_IBAN)} BIC TESTDEFFXXX`), ok, 'BIC on the same line');
  assert.deepEqual(EU.findIban(`Konto: ${show(DE_IBAN)} (Sparkasse)`), ok, 'text after the IBAN');
  assert.deepEqual(EU.findIban(`IBAN ${show(DE_IBAN)}`), ok, 'no-break spaces');
});
test('IBAN: Slovak IBAN', () => {
  assert.deepEqual(EU.findIban(show(SK_IBAN)), { iban: SK_IBAN, err: '' });
  assert.deepEqual(EU.findIban(' ' + SK_IBAN.toLowerCase() + ' '), { iban: SK_IBAN, err: '' });
});
test('IBAN: wrong inputs', () => {
  assert.equal(EU.findIban('').err, 'empty');
  assert.equal(EU.findIban(' \n ').err, 'empty');
  assert.equal(EU.findIban('Kontoinhaber Max Muster').err, 'format');
  assert.equal(EU.findIban('1234567890/0900').err, 'format', 'a Slovak domestic account number');
  assert.equal(EU.findIban('DE00 1234').err, 'format', 'too short to be an IBAN');
  const flip = DE_IBAN.slice(0, -1) + String((Number(DE_IBAN.slice(-1)) + 1) % 10);
  assert.equal(EU.findIban(flip).err, 'iban', 'one digit wrong');
  assert.equal(EU.findIban(SK_IBAN.slice(0, 23)).err, 'iban', 'one character short');
  assert.equal(EU.findIban(DE_IBAN + '1').err, 'iban', 'one digit too many');
  assert.equal(EU.findIban(show(DE_IBAN) + ' 1').err, 'iban', 'one digit too many, after a space');
  assert.equal(EU.findIban(XK_IBAN).err, 'foreign');
  assert.equal(EU.ibanOk(DE_IBAN), true);
  assert.equal(EU.ibanOk(DE_IBAN + '0'), false, 'length of the country');
});

// ------------------------------------------------------------------------------------------- EPC

test('EPC: exact string (EPC069-12 version 002)', () => {
  assert.equal(EU.epc({ name: 'Max Müller', iban: DE_IBAN, amount: 1234.5, text: 'Rechnung 2026-001' }),
    `BCD\n002\n1\nSCT\n\nMax Müller\n${DE_IBAN}\nEUR1234.50\n\n\nRechnung 2026-001`);
});
test('EPC: amounts', () => {
  const am = (a) => (EU.epc({ name: 'A', iban: DE_IBAN, amount: a, text: '' }).split('\n')[7] || '');
  assert.equal(am(0.1 + 0.2), 'EUR0.30');
  assert.equal(am(0.01), 'EUR0.01');
  assert.equal(am(999999999.99), 'EUR999999999.99');
  for (const a of [0, 0.004, -1, 1000000000, NaN]) assert.equal(EU.epc({ name: 'A', iban: DE_IBAN, amount: a, text: '' }), '', a);
});
test('EPC: no remittance gives 8 lines, nothing missing gives no code', () => {
  assert.equal(EU.epc({ name: 'A', iban: DE_IBAN, amount: 1, text: '' }), `BCD\n002\n1\nSCT\n\nA\n${DE_IBAN}\nEUR1.00`);
  assert.equal(EU.epc({ name: '', iban: DE_IBAN, amount: 1, text: 'x' }), '');
  assert.equal(EU.epc({ name: '  ', iban: DE_IBAN, amount: 1, text: 'x' }), '');
  assert.equal(EU.epc({ name: 'A', iban: '', amount: 1, text: 'x' }), '');
});
test('EPC: name and remittance cut, umlauts written out, line breaks folded, at most 331 bytes', () => {
  const s = EU.epc({ name: 'Ä'.repeat(100), iban: DE_IBAN, amount: 1, text: 'Prüfung Größe ' + 'x'.repeat(200) });
  const rows = s.split('\n');
  assert.equal(rows.length, 11);
  assert.equal(rows[5], 'Ä'.repeat(70), 'name kept in UTF-8, 70 characters');
  assert.equal(rows[10].length, 140);
  assert.ok(rows[10].startsWith('Pruefung Groesse x'));
  assert.ok(Buffer.byteLength(s) <= 331);
  const nl = EU.epc({ name: 'Max\nMuster', iban: DE_IBAN, amount: 1, text: 'a\nb' }).split('\n');
  assert.equal(nl.length, 11, 'a line break in a value does not add a line');
  assert.equal(nl[5], 'Max Muster'); assert.equal(nl[10], 'a b');
});

// ------------------------------------------------------------------------------------------- PAY by square

// Unpacks PAY by square with Python's standard library (not the code under test): base32hex, header, length, raw LZMA1
// (lc 3, lp 0, pb 2), CRC32 of the fields. Prints one JSON line per argument.
const PY_UNPACK = String.raw`
import binascii, json, lzma, sys
A = '0123456789ABCDEFGHIJKLMNOPQRSTUV'
for s in sys.argv[1:]:
    bits = ''.join(format(A.index(c), '05b') for c in s)
    b = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - len(bits) % 8, 8))
    n = b[2] | b[3] << 8
    d = lzma.LZMADecompressor(lzma.FORMAT_RAW, filters=[{'id': lzma.FILTER_LZMA1, 'lc': 3, 'lp': 0, 'pb': 2,
                                                         'dict_size': 1 << 17}]).decompress(b[4:])
    crc = int.from_bytes(d[:4], 'little')
    print(json.dumps({'header': b[:2].hex(), 'len': n, 'real': len(d), 'crc': crc == binascii.crc32(d[4:]),
                      'fields': d[4:].decode('utf-8').split('\t')}, ensure_ascii=False))
`;
function unpack(...codes) {
  const out = execFileSync('python3', ['-I', '-c', PY_UNPACK, ...codes], { encoding: 'utf8' });
  return out.trim().split('\n').map((l) => JSON.parse(l));
}
const PBS = EU.bysquare({ iban: SK_IBAN, amount: 1234.5, vs: '2026001', due: '20261222', note: 'Faktúra 2026001',
  name: 'Ján Novák' });
test('PAY by square: unpacked by Python lzma, header 1.1.0, length and CRC32', () => {
  assert.match(PBS, /^[0-9A-V]+$/, 'base32hex: QR alphanumeric mode');
  const [u] = unpack(PBS);
  assert.equal(u.header, '0100', 'type 0, version 1 (1.1.0), document 0');
  assert.equal(u.len, u.real);
  assert.equal(u.crc, true);
  assert.deepEqual(u.fields, ['', '1', '1', '1234.50', 'EUR', '20261222', '2026001', '', '', '', 'Faktura 2026001', '1',
    SK_IBAN, '', '0', '0', 'Jan Novak', '', '']);
});
test('PAY by square: without due date and VS, tabs and long texts', () => {
  const a = EU.bysquare({ iban: SK_IBAN, amount: 0.1 + 0.2, vs: '12345678901', due: '2026-12-22', note: 'a\tb',
    name: 'Ž'.repeat(90) });
  const b = EU.bysquare({ iban: SK_IBAN, amount: 5, vs: 'ABC', due: '', note: 'ô'.repeat(200), name: 'X' });
  const [ua, ub] = unpack(a, b);
  assert.equal(ua.fields.length, 19); assert.equal(ub.fields.length, 19);
  assert.equal(ua.fields[3], '0.30');
  assert.equal(ua.fields[5], '', 'due date only as YYYYMMDD');
  assert.equal(ua.fields[6], '', 'VS of 11 digits left out');
  assert.equal(ua.fields[10], 'a b', 'a tab in the note does not add a field');
  assert.equal(ua.fields[16], 'Z'.repeat(70));
  assert.equal(ub.fields[6], '');
  assert.equal(ub.fields[10], 'o'.repeat(140));
  assert.ok(ua.crc && ub.crc);
  assert.equal(EU.bysquare({ iban: SK_IBAN, amount: 0, note: '', name: 'X' }), '');
  assert.equal(EU.bysquare({ iban: '', amount: 1, note: '', name: 'X' }), '');
  assert.equal(EU.bysquare({ iban: SK_IBAN, amount: 1e12, note: '', name: 'X' }), '', 'more than 12 characters');
});
test('PAY by square: same output as the Tapkasa till', () => {
  // the till's paySquare takes the same fields; its helpers are compared byte for byte
  const till = fs.readFileSync(path.join(ROOT, 'tapkasa', 'index.html'), 'utf8');
  const pick = (name) => { const i = till.indexOf('  function ' + name + '('); return till.slice(i, till.indexOf('\n  }\n', i) + 4); };
  const ctx = {};
  vm.runInNewContext(pick('crc32') + pick('base32hex') + pick('lzmaRaw') +
    'this.r = [crc32, base32hex, lzmaRaw];', ctx);
  const bytes = [...Buffer.from('\t1\t1\t5.00\tEUR\tžluť')];
  assert.equal(EU.crc32(bytes), ctx.r[0](bytes));
  assert.deepEqual(EU.lzmaRaw(bytes), Array.from(ctx.r[2](bytes)));
  assert.equal(EU.base32hex(bytes), ctx.r[1](bytes));
});

// ------------------------------------------------------------------------------------------- RPO

// Trimmed answer of the RPO for a public company (35757442, 8 December 2026).
const RPO_OK = { results: [{ id: 1003245, identifiers: [{ value: '35757442', validFrom: '1998-12-07' }],
  fullNames: [{ value: 'VOLKSWAGEN SLOVAKIA a.s.', validFrom: '1998-12-07', validTo: '1999-10-14' },
    { value: 'VOLKSWAGEN SLOVAKIA, a.s.', validFrom: '1999-10-15' }],
  addresses: [{ validFrom: '1999-10-15', street: 'J. Jonáša', regNumber: 0, buildingNumber: '1', postalCodes: ['84302'],
    municipality: { value: 'Bratislava' }, country: { value: 'Slovenská republika', code: '703' } },
  { validFrom: '1998-12-07', validTo: '1999-10-14', street: 'J. Jonáša', regNumber: 0, buildingNumber: '1',
    postalCodes: ['84108'], municipality: { value: 'Bratislava' } }],
  sourceRegister: { value: { value: 'Obchodný register', code: '1' },
    registrationOffices: [{ value: 'Mestský súd Bratislava III', validFrom: '1998-12-07' }],
    registrationNumbers: [{ value: 'Sa/1973/B', validFrom: '1998-12-07' }] } }], license: '...' };
// Made up: a sole trader in a village without streets (house number only).
const RPO_FO = { results: [{ identifiers: [{ value: '99999994' }],
  fullNames: [{ value: '  Ján   Testovací ', validFrom: '2010-01-01' }],
  addresses: [{ validFrom: '2010-01-01', regNumber: 12, postalCodes: ['99901'], municipality: { value: 'Testovce' } }],
  sourceRegister: { value: { value: 'Živnostenský register' },
    registrationOffices: [{ value: 'Okresný úrad Testovce' }], registrationNumbers: [{ value: '999-12345' }] } }] };
test('RPO: company, values valid today only', () => {
  assert.deepEqual(EU.rpo(RPO_OK, '35757442'), { ico: '35757442', name: 'VOLKSWAGEN SLOVAKIA, a.s.',
    street: 'J. Jonáša 1', zip: '843 02', city: 'Bratislava', country: '',
    reg: { name: 'Obchodný register', office: 'Mestský súd Bratislava III', no: 'Sa/1973/B' } });
});
test('RPO: sole trader, village without streets, spaces folded', () => {
  assert.deepEqual(EU.rpo(RPO_FO, '99999994'), { ico: '99999994', name: 'Ján Testovací', street: 'Testovce 12',
    zip: '999 01', city: 'Testovce', country: '',
    reg: { name: 'Živnostenský register', office: 'Okresný úrad Testovce', no: '999-12345' } });
});
test('RPO: foreign types and odd values, nothing as HTML', () => {
  const odd = JSON.parse(JSON.stringify(RPO_OK));
  const r = odd.results[0];
  r.fullNames = [{ value: '<img src=x onerror=alert(1)>\u0000 a.s.' }];
  r.addresses = [{ street: { x: 1 }, regNumber: '5', buildingNumber: 7, postalCodes: 'nope', municipality: [],
    country: { value: 'Česká republika', code: '203' } }];
  r.sourceRegister = 'x';
  const a = EU.rpo(odd, '35757442');
  assert.equal(a.name, '<img src=x onerror=alert(1)> a.s.', 'a plain string: gen.js puts it into form values only');
  assert.equal(a.street, '7', 'number only, a string regNumber ignored');
  assert.equal(a.zip, ''); assert.equal(a.city, ''); assert.equal(a.country, 'Česká republika');
  assert.deepEqual(a.reg, { name: '', office: '', no: '' });
});
test('RPO: empty, wrong or not matching answers give null', () => {
  for (const j of [null, 'x', [], {}, { results: [] }, { results: 'x' }, { results: [null, 5] }]) assert.equal(EU.rpo(j, '35757442'), null);
  assert.equal(EU.rpo(RPO_OK, '99999994'), null, 'another IČO');
  assert.equal(EU.rpo(RPO_OK, ''), null);
  const noName = JSON.parse(JSON.stringify(RPO_OK)); noName.results[0].fullNames = [];
  assert.equal(EU.rpo(noName, '35757442'), null);
  const old = JSON.parse(JSON.stringify(RPO_OK)); old.results[0].identifiers[0].validTo = '2020-01-01';
  assert.equal(EU.rpo(old, '35757442'), null, 'an IČO that is no longer valid');
});
test('IČO for the register: 6 to 8 digits, leading zeros added', () => {
  assert.equal(EU.icoSk('35 757 442'), '35757442');
  assert.equal(EU.icoSk('151653'), '00151653');
  for (const t of ['', '12345', '123456789', '1234567a']) assert.equal(EU.icoSk(t), '', t);
});

// ------------------------------------------------------------------------------------------- QR decoded back

const shotDir = fs.mkdtempSync(path.join(os.tmpdir(), 'faktura-sk-de-qr-'));
const QR_CASES = {
  epc: EU.epc({ name: 'Max Müller Fliesen', iban: DE_IBAN, amount: 1234.5, text: 'Rechnung 2026-001' }),
  epcLong: EU.epc({ name: 'Ö'.repeat(70), iban: DE_IBAN, amount: 999999999.99, text: 'Ü'.repeat(60) }),
  epcShort: EU.epc({ name: 'A', iban: DE_IBAN, amount: 0.01, text: '' }),
  pbs: PBS,
  pbsLong: EU.bysquare({ iban: SK_IBAN, amount: 999999.99, vs: '9999999999', due: '20271231', note: 'ň'.repeat(140), name: 'Ľ'.repeat(70) }),
  pbsShort: EU.bysquare({ iban: SK_IBAN, amount: 1, vs: '', due: '', note: '', name: 'A' }),
};
const files = Object.entries(QR_CASES).map(([k, t]) => {
  assert.ok(t, 'payload ' + k);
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
  test('QR codes decode back to the same text (OpenCV), PAY by square unpacks after decoding', () => {
    Object.entries(QR_CASES).forEach(([k, t], i) => assert.equal(decoded[files[i]], t, k));
    const [u] = unpack(decoded[files[Object.keys(QR_CASES).indexOf('pbsLong')]]);
    assert.equal(u.fields[3], '999999.99'); assert.equal(u.fields[16], 'L'.repeat(70)); assert.ok(u.crc);
  });
} else {
  console.log('SKIP QR decoding: OpenCV through uv not available (' + decodeNote + ')');
}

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
  const window = { addEventListener() {}, print() {}, confirm, devicePixelRatio: 1, FixbillCZ: CZ, FixbillEU: EU,
    fetch: (url, opt) => { calls.push({ url, opt }); return fetch ? fetch(url, opt, calls.length) : Promise.reject(new Error('offline')); } };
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
    qr: () => find(out.children[0], (e) => e.className === 'd-qr'),
    click: (id) => ids[id].fire('click'),
  };
}
const settle = async () => { for (let i = 0; i < 4; i++) await new Promise((r) => setTimeout(r, 0)); };
const nb = (s) => s.replace(/[  ]/g, ' ');
const DE_PAGES = ['de/rechnung-kleinunternehmer/', 'de/rechnung-online-erstellen/'];
const SK_PAGES = ['sk/faktura-vzor/', 'sk/faktura-online/'];
const isoPlus = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0'); };

for (const p of DE_PAGES) {
  test(`${p}: GiroCode with name, IBAN, total and Verwendungszweck`, () => {
    const g = page(p);
    assert.equal(g.qr().length, 0, 'no QR without an IBAN');
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.payqr.msg.empty);
    g.set({ s_name: 'Max Muster Fliesen', account: `Max Muster\nIBAN ${show(DE_IBAN)}\nBIC TESTDEFFXXX`, number: '2026-007' });
    // example lines: 12 × 38 + 84,50 + 25 = 565,50, Kleinunternehmer
    const want = `BCD\n002\n1\nSCT\n\nMax Muster Fliesen\n${DE_IBAN}\nEUR565.50\n\n\nRechnung 2026-007`;
    assert.equal(EU.epc({ name: 'Max Muster Fliesen', iban: DE_IBAN, amount: 565.5, text: 'Rechnung 2026-007' }), want);
    const img = find(g.qr()[0], (e) => e.tagName === 'IMG')[0];
    assert.equal(img.src, CZ.qrDataUrl(want));
    assert.equal(img.alt, g.cfg.payqr.qrAlt);
    assert.ok(g.text().includes('GiroCode'));
    assert.ok(g.text().includes('BIC TESTDEFFXXX'), 'the bank details are printed as typed');
    assert.match(g.ids['acc-msg'].className, /\bok\b/);
    assert.equal(g.ids['acc-msg'].textContent,
      `Auf der Rechnung steht ein GiroCode: Überweisung an Max Muster Fliesen, IBAN ${show(DE_IBAN)}, mit Betrag und Verwendungszweck.`);
    g.set({ tax: '19' });  // 565,50 + 107,45 = 672,95
    assert.ok(nb(g.text()).includes('672,95 €'));
    assert.equal(g.qr()[0].children[0].src, CZ.qrDataUrl(want.replace('EUR565.50', 'EUR672.95')));
    g.set({ ref: 'Kundennr. 4711, Rechnung 7 für Bad' });
    assert.equal(g.qr()[0].children[0].src,
      CZ.qrDataUrl(want.replace('EUR565.50', 'EUR672.95').replace('Rechnung 2026-007', 'Kundennr. 4711, Rechnung 7 fuer Bad')));
  });
  test(`${p}: no GiroCode and a plain message for a wrong IBAN, CHF, no name or no amount`, () => {
    const g = page(p);
    const none = () => g.qr().length === 0;
    const msg = () => g.ids['acc-msg'].textContent;
    g.set({ s_name: 'Max', account: 'Max Muster, Sparkasse' });
    assert.ok(none()); assert.equal(msg(), g.cfg.payqr.msg.format);
    assert.match(g.ids['acc-msg'].className, /\bbad\b/);
    g.set({ account: DE_IBAN.slice(0, -1) + (DE_IBAN.endsWith('0') ? '1' : '0') });
    assert.ok(none()); assert.equal(msg(), g.cfg.payqr.msg.iban);
    g.set({ account: XK_IBAN });
    assert.ok(none()); assert.equal(msg(), g.cfg.payqr.msg.foreign);
    g.set({ account: DE_IBAN, cur: 'CHF' });
    assert.ok(none()); assert.equal(msg(), g.cfg.payqr.msg.cur);
    g.set({ cur: 'EUR', s_name: '' });
    assert.ok(none()); assert.equal(msg(), g.cfg.payqr.msg.name);
    g.set({ s_name: 'Max' });
    assert.ok(!none());
  });
  test(`${p}: no lines, no GiroCode`, () => {
    const store = { 'fixbill-gen:de-rechnung-kleinunternehmer': JSON.stringify({ f: { s_name: 'A', account: DE_IBAN }, items: [] }) };
    const g = page(p, { store });
    assert.equal(g.qr().length, 0);
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.payqr.msg.amount);
  });
}
test('German pages: Nächste Rechnung keeps the supplier and bank details, clears customer, Verwendungszweck, lines', () => {
  const g = page('de/rechnung-online-erstellen/');
  g.set({ s_name: 'Max', account: DE_IBAN, b_name: 'Kunde', b_addr: 'Weg 1', number: '2026-009', ref: 'Rg 9',
    tax: '19', issue: '2026-01-02' });
  g.click('gen-next');
  assert.equal(g.field('s_name').value, 'Max');
  assert.equal(g.field('account').value, DE_IBAN);
  assert.equal(g.field('tax').value, '19');
  for (const n of ['b_name', 'b_addr', 'ref']) assert.equal(g.field(n).value, '', n);
  assert.equal(g.field('number').value, '2026-010');
  assert.notEqual(g.field('issue').value, '2026-01-02');
  assert.equal(g.qr().length, 0, 'no amount yet');
  assert.ok(g.field('b_name').focused);
  const no = page('de/rechnung-kleinunternehmer/', { confirm: () => false });
  no.set({ b_name: 'Bleibt' });
  no.click('gen-next');
  assert.equal(no.field('b_name').value, 'Bleibt');
});
test('both German invoice pages share the draft', () => {
  const a = page('de/rechnung-kleinunternehmer/');
  a.set({ s_name: 'Geteilt', account: DE_IBAN });
  const b = page('de/rechnung-online-erstellen/', { store: a.store });
  assert.equal(b.field('s_name').value, 'Geteilt');
  assert.equal(b.field('account').value, DE_IBAN);
  assert.ok(b.qr().length === 1);
});

for (const p of SK_PAGES) {
  test(`${p}: PAY by square with the total, VS, due date and the supplier's name`, () => {
    const g = page(p);
    assert.equal(g.qr().length, 0);
    assert.equal(g.ids['acc-msg'].textContent, g.cfg.payqr.msg.empty);
    g.set({ s_name: 'Ján Novák', account: show(SK_IBAN), number: 'FA-2026/007' });
    // example lines: 12 × 30 + 64,50 + 6 × 28 = 592,50, no VAT
    const want = EU.bysquare({ iban: SK_IBAN, amount: 592.5, vs: '2026007', due: isoPlus(14), note: 'Faktúra FA-2026/007',
      name: 'Ján Novák' });
    const img = g.qr()[0].children[0];
    assert.equal(img.src, CZ.qrDataUrl(want));
    assert.equal(img.alt, g.cfg.payqr.qrAlt);
    const [u] = unpack(want);
    assert.deepEqual(u.fields.slice(3, 17), ['592.50', 'EUR', isoPlus(14), '2026007', '', '', '', 'Faktura FA-2026/007',
      '1', SK_IBAN, '', '0', '0', 'Jan Novak']);
    assert.ok(g.ids['acc-msg'].textContent.includes(show(SK_IBAN)));
    g.set({ tax: '23' });  // 592,50 + 136,28 = 728,78
    assert.ok(nb(g.text()).includes('728,78 €'));
    g.set({ ref: '555' });
    const want2 = EU.bysquare({ iban: SK_IBAN, amount: 728.78, vs: '555', due: isoPlus(14), note: 'Faktúra FA-2026/007',
      name: 'Ján Novák' });
    assert.equal(g.qr()[0].children[0].src, CZ.qrDataUrl(want2));
    const [u2] = unpack(want2);
    assert.equal(u2.fields[3], '728.78');
    assert.equal(u2.fields[6], '555');
  });
  test(`${p}: no code for a domestic number, CZK, long VS shows a note`, () => {
    const g = page(p);
    g.set({ s_name: 'A', account: '1234567890/0900' });
    assert.equal(g.qr().length, 0); assert.equal(g.ids['acc-msg'].textContent, g.cfg.payqr.msg.format);
    g.set({ account: SK_IBAN, cur: 'CZK' });
    assert.equal(g.qr().length, 0); assert.equal(g.ids['acc-msg'].textContent, g.cfg.payqr.msg.cur);
    g.set({ cur: 'EUR', number: '12345678901' });
    assert.equal(g.qr().length, 1);
    assert.ok(g.ids['acc-msg'].textContent.includes('10 číslic'));
  });
}
const RPO_URL = 'https://api.statistics.sk/rpo/v1/search?onlyActive=true&identifier=';
const ok = (j) => async () => ({ ok: true, status: 200, json: async () => j });
test('RPO: supplier filled with the register entry, only the IČO sent', async () => {
  const g = page('sk/faktura-online/', { fetch: ok(RPO_OK) });
  g.set({ s_ico: '35 757 442' });
  g.click('ares-btn-s');
  assert.equal(g.ids['ares-msg-s'].textContent, g.cfg.sk.msg.busy);
  assert.equal(g.ids['ares-btn-s'].disabled, true);
  await settle();
  assert.equal(g.calls.length, 1);
  assert.equal(g.calls[0].url, RPO_URL + '35757442');
  assert.equal(g.calls[0].opt.credentials, 'omit');
  assert.equal(g.calls[0].opt.referrerPolicy, 'no-referrer');
  assert.equal(g.field('s_name').value, 'VOLKSWAGEN SLOVAKIA, a.s.');
  assert.equal(g.field('s_addr').value, 'J. Jonáša 1\n843 02 Bratislava');
  assert.equal(g.field('s_ids').value, 'IČO: 35757442');
  assert.equal(g.field('s_extra').value, 'Obchodný register, Mestský súd Bratislava III, číslo zápisu Sa/1973/B');
  assert.ok(g.ids['ares-msg-s'].textContent.startsWith('Vyplnené z registra (VOLKSWAGEN SLOVAKIA, a.s.)'));
  assert.equal(g.ids['ares-btn-s'].disabled, false);
  assert.ok(g.text().includes('číslo zápisu Sa/1973/B'), 'on the invoice');
  // another supplier replaces the line filled from the register, but not one typed by hand
  const g2 = page('sk/faktura-online/', { store: g.store, fetch: ok(RPO_FO) });
  g2.set({ s_ico: '99999994' });
  g2.click('ares-btn-s');
  await settle();
  assert.equal(g2.field('s_extra').value, 'Živnostenský register, Okresný úrad Testovce, číslo zápisu 999-12345');
  assert.equal(g2.field('s_addr').value, 'Testovce 12\n999 01 Testovce');
  const g3 = page('sk/faktura-vzor/', { fetch: ok(RPO_OK) });
  g3.set({ s_extra: 'Zapísaný v ŽR OÚ Žilina, č. 580-1' , s_ico: '35757442' });
  g3.click('ares-btn-s');
  await settle();
  assert.equal(g3.field('s_extra').value, 'Zapísaný v ŽR OÚ Žilina, č. 580-1');
});
test('RPO: buyer, not found, busy server retried twice, down, wrong IČO', async () => {
  const b = page('sk/faktura-vzor/', { fetch: ok(RPO_FO) });
  b.set({ b_ico: '99999994' });
  b.click('ares-btn-b');
  await settle();
  assert.equal(b.field('b_name').value, 'Ján Testovací');
  assert.equal(b.field('b_ids').value, 'IČO: 99999994');
  assert.equal(b.field('s_extra').value, '', 'the buyer does not touch the supplier');
  const none = page('sk/faktura-online/', { fetch: ok({ results: [] }) });
  none.set({ b_ico: '12345678', b_name: 'Ručne' });
  none.click('ares-btn-b');
  await settle();
  assert.equal(none.ids['ares-msg-b'].textContent, 'IČO 12345678 sme medzi aktívnymi subjektmi v registri nenašli. Vyplňte údaje ručne.');
  assert.equal(none.field('b_name').value, 'Ručne');
  const busy = page('sk/faktura-online/', { fetch: async (u, o, n) => n === 1 ? { ok: false, status: 503, json: async () => ({}) } : { ok: true, status: 200, json: async () => RPO_OK } });
  busy.set({ b_ico: '35757442' });
  busy.click('ares-btn-b');
  await new Promise((r) => setTimeout(r, 2200)); await settle();
  assert.equal(busy.calls.length, 2);
  assert.equal(busy.field('b_name').value, 'VOLKSWAGEN SLOVAKIA, a.s.');
  const busy2 = page('sk/faktura-online/', { fetch: async () => ({ ok: false, status: 503, json: async () => ({}) }) });
  busy2.set({ b_ico: '35757442' });
  busy2.click('ares-btn-b');
  await new Promise((r) => setTimeout(r, 2200)); await settle();
  assert.equal(busy2.calls.length, 2, 'the first retry after two seconds');
  assert.equal(busy2.ids['ares-btn-b'].disabled, true, 'still asking');
  await new Promise((r) => setTimeout(r, 4200)); await settle();
  assert.equal(busy2.calls.length, 3, 'the second retry after four more seconds, then no more');
  assert.equal(busy2.ids['ares-msg-b'].textContent, busy2.cfg.sk.msg.fail);
  const down = page('sk/faktura-online/');
  down.set({ b_ico: '35757442' });
  down.click('ares-btn-b');
  await settle();
  assert.equal(down.ids['ares-msg-b'].textContent, down.cfg.sk.msg.fail);
  assert.equal(down.ids['ares-btn-b'].disabled, false);
  const bad = page('sk/faktura-online/');
  bad.set({ b_ico: '1234' });
  bad.click('ares-btn-b');
  assert.equal(bad.ids['ares-msg-b'].textContent, bad.cfg.sk.msg.bad);
  bad.set({ b_ico: '' });
  bad.click('ares-btn-b');
  assert.equal(bad.ids['ares-msg-b'].textContent, bad.cfg.sk.msg.empty);
  assert.equal(bad.calls.length, 0);
});
test('Slovak IČO typed without the register still gets onto the invoice', () => {
  const g = page('sk/faktura-online/');
  g.set({ b_ico: '35757442', b_ids: '' });
  assert.ok(g.text().includes('IČO: 35757442'));
});
test('Slovak pages: Ďalšia faktúra and the shared draft', () => {
  const g = page('sk/faktura-online/');
  g.set({ s_name: 'Dodávateľ', s_ico: '35757442', account: SK_IBAN, b_name: 'Odberateľ', b_ico: '99999994',
    number: '2026009', ref: '77', tax: '23' });
  g.click('gen-next');
  assert.equal(g.field('s_name').value, 'Dodávateľ'); assert.equal(g.field('s_ico').value, '35757442');
  assert.equal(g.field('account').value, SK_IBAN); assert.equal(g.field('tax').value, '23');
  for (const n of ['b_name', 'b_ico', 'b_addr', 'b_ids', 'ref']) assert.equal(g.field(n).value, '', n);
  assert.equal(g.field('number').value, '2026010');
  assert.ok(g.field('b_ico').focused);
  const v = page('sk/faktura-vzor/', { store: g.store });
  assert.equal(v.field('s_name').value, 'Dodávateľ');
  assert.equal(v.field('number').value, '2026010');
});

// ------------------------------------------------------------------------------------------- page rules

const visible = (h) => unesc(h.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ')
  .replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
const NEW = {
  'de/rechnung-online-erstellen/': { h1: 'Rechnung online erstellen, kostenlos und ohne Anmeldung', words: /ohne Anmeldung/, tpl: 'de/rechnung-kleinunternehmer/', lang: 'de/' },
  'sk/faktura-online/': { h1: 'Faktúra online zadarmo, bez registrácie', words: /bez registrácie/, tpl: 'sk/faktura-vzor/', lang: 'sk/' },
};
for (const [p, w] of Object.entries(NEW)) {
  test(`${p}: title, description, h1, canonical, FAQ, structured data, links, sitemap`, () => {
    const h = read(p);
    assert.match(h, new RegExp(`<link rel="canonical" href="https://deriverge\\.com/fixbill/${p.replace(/\//g, '\\/')}">`));
    assert.ok(h.includes(`<h1>${w.h1}</h1>`));
    for (const t of ['FAQPage', 'WebApplication', 'BreadcrumbList']) assert.ok(h.includes(`"@type": "${t}"`), t);
    const desc = unesc(/<meta name="description" content="([^"]*)">/.exec(h)[1]);
    assert.ok(desc.length >= 120 && desc.length <= 170, desc.length + ' ' + desc);
    assert.match(desc, w.words);
    assert.ok(h.includes(`href="/fixbill/${w.tpl}"`) && h.includes(`href="/fixbill/${w.lang}"`));
    assert.ok(read(w.tpl).includes(`href="/fixbill/${p}"`), 'linked from the template page');
    assert.ok(read(w.lang).includes(`href="/fixbill/${p}"`), 'linked from the language page');
    const sm = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
    assert.equal(sm.split(`<loc>https://deriverge.com/fixbill/${p}</loc>`).length - 1, 1);
  });
}
test('scripts: czpay.js, eupay.js, gen.js in this order on the four pages only', () => {
  for (const p of [...DE_PAGES, ...SK_PAGES]) {
    const h = read(p), a = h.indexOf('/fixbill/czpay.js'), b = h.indexOf('/fixbill/eupay.js'), c = h.indexOf('/fixbill/gen.js');
    assert.ok(a > 0 && a < b && b < c, p);
  }
  for (const p of ['cs/faktura-vzor/', 'sk/cenova-ponuka-vzor/', 'de/kostenvoranschlag-vorlage/', 'sk/dodaci-list-vzor/']) {
    assert.ok(!read(p).includes('eupay.js'), p);
  }
});
test('other Slovak and German generators keep their form: no QR, no register, no shared draft, no next', () => {
  for (const p of ['sk/cenova-ponuka-vzor/', 'de/kostenvoranschlag-vorlage/']) {
    const h = read(p);
    const cfg = JSON.parse(unesc(/<script type="application\/json" id="gen-cfg">([\s\S]*?)<\/script>/.exec(h)[1]).replace(/<\\\//g, '</'));
    assert.ok(!('payqr' in cfg) && !('sk' in cfg) && !('store' in cfg) && !(cfg.ui && cfg.ui.next), p);
    assert.ok(!h.includes('id="gen-next"') && !h.includes('ares-btn'), p);
  }
});
test('wording: privacy true, no company search on German pages, no long dashes, only info@', () => {
  for (const p of SK_PAGES) {
    const h = read(p), t = visible(h);
    assert.doesNotMatch(t, /nič sa nikam neodosiela|nič neodosielame|neopúšťajú váš prehliadač/i, p);
    assert.ok(t.includes('Načítať z registra') && /Štatistického úradu SR/.test(t), p);
  }
  assert.doesNotMatch(visible(read('sk/')), /Nič sa nikam neodosiela/);
  for (const p of DE_PAGES) {
    const t = visible(read(p));
    assert.doesNotMatch(t, /Handelsregister|Firmensuche|Unternehmensregister/, p);
    assert.ok(!read(p).includes('ares-btn'), p);
  }
  for (const p of [...DE_PAGES, ...SK_PAGES]) {
    const h = read(p), t = visible(h);
    assert.ok(!/[–—]/.test(h), 'long dash in ' + p);
    const mails = new Set(h.match(/[\w.+-]+@[\w-]+\.[\w.]+/g) || []);
    mails.delete('info@deriverge.com'); mails.delete('name@example.com');
    assert.deepEqual([...mails], [], p);
    assert.doesNotMatch(t, /\+42[01]|\+49|\b\d{3} \d{3} \d{3}\b/, 'no phone number');
  }
  const js = fs.readFileSync(path.join(FIX, 'eupay.js'), 'utf8') + GEN;
  assert.ok(!/[–—]/.test(js), 'no long dash in the scripts');
});

await Promise.all(pending);
fs.rmSync(shotDir, { recursive: true, force: true });
console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
