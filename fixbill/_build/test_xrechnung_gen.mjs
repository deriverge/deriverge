// Tests of the XRechnung generator (fixbill/xrechnung-gen.js) in Node 22, no packages:
//   node fixbill/_build/test_xrechnung_gen.mjs [output folder]
// Each fixture is built, read back with the e-invoice viewer's parser (fixbill/einvoice-viewer.js) and compared:
// number, line count, totals, VAT breakdown, and the viewer's own arithmetic check (EN 16931 BR-CO-10 to -17).
// The fixtures are written to a folder (argument, or $TMPDIR/xrechnung-fixtures) and, when the official KoSIT
// validator with the XRechnung configuration and Java are present, validated: every file must be accepted with
// no error, no warning and no other message. Paths can be changed with XR_VALIDATOR (folder with kosit/ and
// xrechnung-config/) and XR_JAVA (java binary). Without them that part is skipped with a message.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const X = require(path.join(here, '..', 'xrechnung-gen.js'));
const V = require(path.join(here, '..', 'einvoice-viewer.js'));
const OUT = process.argv[2] || path.join(process.env.TMPDIR || os.tmpdir(), 'xrechnung-fixtures');
const HOME = os.homedir();
const VAL = process.env.XR_VALIDATOR || path.join(HOME, 'Projekty_ClaudeCode/audit/einvoice-validators');
const JAVA = process.env.XR_JAVA || path.join(HOME, 'tools/jdk-21.0.12.1+1/Contents/Home/bin/java');

let passed = 0, failed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
  } catch (err) {
    failed++;
    console.log('FAIL ' + name + '\n     ' + (err && err.stack ? err.stack.split('\n').slice(0, 4).join('\n     ') : err));
  }
}

// ------------------------------------------------------------------------------------------- fixtures

const SELLER = {
  s_name: 'Muster Fliesen GmbH', s_street: 'Musterstraße 1', s_zip: '12345', s_city: 'Musterstadt',
  s_vat: 'DE123456789', s_taxno: '', s_legal: 'Amtsgericht Musterstadt HRB 12345', s_contact: 'Max Muster',
  s_phone: '+49 30 1234567', s_email: 'rechnung@example.com', s_eaddr: '',
};
const BUYER = {
  b_name: 'Hausverwaltung Beispiel GmbH', b_street: 'Beispielweg 5', b_zip: '54321', b_city: 'Beispielstadt',
  b_vat: '', b_escheme: 'EM', b_eaddr: 'eingang@example.com', b_ref: '04011000-12345-34', b_order: '',
};
const BASE = {
  ...SELLER, ...BUYER, number: 'RE-2026-001', issue: '2026-12-06', supply: '2026-12-04', due: '2026-12-20',
  terms: '', notes: '', ku: '', iban: 'DE89 3704 0044 0532 0130 00', bic: '', holder: '',
};
const line = (name, qty, unit, price, rate = '19') => ({ name, qty, unit, price, rate });

const awkward = [];
for (let i = 0; i < 40; i++) {
  const q = ['0,3333', '1,005', '2,5', '0,0001', '7', '1.234,5678', '0,125', '3,3'][i % 8];
  const p = ['0,3333', '19,995', '1,005', '0,0049', '99,99', '0,01', '12.345,6789', '0,5'][(i * 3) % 8];
  awkward.push(line(`Position ${i + 1} mit krummen Werten`, q, ['C62', 'HUR', 'MTK', 'MTR', 'LS', 'KGM', 'DAY'][i % 7], p,
    ['19', '7', '0'][i % 3]));
}

const FIXTURES = {
  'standard-19': { ...BASE, lines: [line('Fliesen verlegen', '12,5', 'MTK', '54')] },
  'mixed-19-7': {
    ...BASE, number: 'RE-2026-002',
    lines: [line('Arbeitszeit', '3', 'HUR', '62'), line('Fachbuch Fliesenkunde', '2', 'C62', '24,90', '7'),
            line('Abbruch und Entsorgung', '1', 'LS', '480')],
  },
  'kleinunternehmer': {
    ...BASE, number: 'RE-2026-003', ku: '1', s_vat: '', s_taxno: '27/123/45678', s_legal: '',
    lines: [line('Malerarbeiten', '8', 'HUR', '45', ''), line('Material', '1', 'LS', '84,50', '')],
  },
  'forty-lines-rounding': { ...BASE, number: 'RE-2026-004', lines: awkward },
  'special-characters': {
    ...BASE, number: 'RE/2026 <005> & "A"',
    s_name: 'Müller & Söhne <Bad> "Fliesen" \'GmbH\'', s_street: 'Größenweg 3 & 4', s_city: 'Düsseldorf',
    s_contact: 'Jürgen O\'Brien & Co', b_name: 'Bäckerei <Schmidt> & Töchter "Ü"', b_city: 'München',
    b_street: 'Straße der Einheit 1', b_ref: 'Projekt <Ä&Ö> "1"', b_order: 'B-17 & <x>',
    notes: 'Vielen Dank! Größe <> & "Anführungszeichen" \'einfach\'\nZweite Zeile #1',
    terms: 'Zahlbar ohne Abzug.\n# kein Skonto, aber mit Raute',
    lines: [line('Fliesen 30×60 cm, „Anthrazit“ <matt> & rutschhemmend', '4,25', 'MTK', '39,90'),
            line('Silikonfuge & Eckschutz \'weiß\'', '12', 'MTR', '3,15', '7')],
  },
  'tax-number-only': {
    ...BASE, number: 'RE-2026-006', s_vat: '', s_taxno: '123/456/78901', b_vat: 'DE987654321',
    lines: [line('Wartung Heizung', '1', 'LS', '189'), line('Kleinteile', '6', 'C62', '2,35')],
  },
  'payment-terms-only': {
    ...BASE, number: 'RE-2026-007', due: '', terms: 'Zahlbar innerhalb von 14 Tagen nach Rechnungseingang ohne Abzug.',
    bic: 'COBADEFFXXX', holder: 'Max Muster', b_escheme: '0204', b_eaddr: '991-12345-67',
    lines: [line('Beratung vor Ort', '1,5', 'DAY', '640'), line('Photovoltaik-Modul', '10', 'C62', '120', '0')],
  },
};

// ------------------------------------------------------------------------------------------- expectations

/** Independent reference: plain floating point with a generous check against the integer result. */
function expected(f) {
  const groups = new Map();
  let lineTotal = 0;
  for (const l of f.lines) {
    const n = (s) => Number(s.replace(/\./g, '').replace(',', '.'));
    const net = Math.round(n(l.qty) * n(l.price) * 100 + 1e-7);
    lineTotal += net;
    const rate = f.ku === '1' ? 0 : Number(l.rate);
    groups.set(rate, (groups.get(rate) || 0) + net);
  }
  const vat = [...groups.entries()].sort((a, b) => b[0] - a[0]).map(([rate, basis]) => ({
    rate, basis, tax: Math.round(basis * rate / 100 + 1e-9),
    category: f.ku === '1' ? 'E' : rate === 0 ? 'Z' : 'S',
  }));
  const tax = vat.reduce((s, v) => s + v.tax, 0);
  return { lineTotal, vat, tax, grand: lineTotal + tax };
}

fs.mkdirSync(OUT, { recursive: true });
for (const f of fs.readdirSync(OUT)) if (f.endsWith('.xml')) fs.rmSync(path.join(OUT, f));
const written = [];

for (const [name, f] of Object.entries(FIXTURES)) {
  test(name, () => {
    assert.deepEqual(X.validate(f), [], name + ': validate');
    const { xml } = X.build(f);
    const e = V.parseEInvoiceXml(xml);
    const ex = expected(f);
    assert.equal(e.number, f.number);
    assert.equal(e.guideline, X.GUIDELINE);
    assert.equal(e.typeCode, '380');
    assert.equal(e.currency, 'EUR');
    assert.equal(e.lines.length, f.lines.length);
    assert.equal(e.lineTotal, ex.lineTotal);
    assert.equal(e.taxBasis, ex.lineTotal);
    assert.equal(e.taxTotal, ex.tax);
    assert.equal(e.grandTotal, ex.grand);
    assert.equal(e.duePayable, ex.grand);
    assert.deepEqual(e.vat.map((v) => ({ rate: v.rate, basis: v.basis, tax: v.tax, category: v.category })), ex.vat);
    assert.deepEqual(V.checkArithmetic(e, 0), [], 'arithmetic, strict');
    // Text round trip: what was typed comes back unchanged.
    assert.equal(e.seller.name, f.s_name);
    assert.equal(e.buyer.name, f.b_name);
    assert.equal(e.buyerReference, f.b_ref);
    assert.equal(e.seller.contactName, f.s_contact);
    f.lines.forEach((l, i) => assert.equal(e.lines[i].name, l.name));
    assert.equal(e.iban, f.iban.replace(/\s/g, ''));
    if (f.notes) assert.deepEqual(e.notes, [f.notes]);
    if (f.ku === '1') {
      assert.equal(e.vat[0].exemptionReason, X.KU_REASON);
      assert.equal(e.seller.taxNumber, f.s_taxno);
      assert.equal(e.seller.vatId, '');
    }
    if (!f.due) assert.equal(e.dueDate, null);
    else assert.equal(e.dueDate, f.due);
    assert.ok(!/&(?!(amp|lt|gt|quot|apos);)/.test(xml), 'bare & in the XML');
    const file = path.join(OUT, name + '.xml');
    fs.writeFileSync(file, xml);
    written.push(file);
  });
}

test('special characters: escaped, # in payment terms replaced', () => {
  const { xml } = X.build(FIXTURES['special-characters']);
  assert.ok(xml.includes('Müller &amp; Söhne &lt;Bad&gt; &quot;Fliesen&quot; &apos;GmbH&apos;'));
  assert.ok(!/<ram:Description>[^<]*\n#/.test(xml), 'no line may start with #');
  const e = V.parseEInvoiceXml(xml);
  assert.ok(e.paymentTerms.includes('＃ kein Skonto'));
});

test('rounding: 0.3333 x 0.3333 and 1.005 x 19.995', () => {
  const f = { ...BASE, lines: [line('a', '0,3333', 'C62', '0,3333'), line('b', '1,005', 'C62', '19,995')] };
  const inv = X.compute(f);
  assert.equal(inv.lines[0].net, 11);    // 0.11108889
  assert.equal(inv.lines[1].net, 2009);  // 20.094975
  assert.equal(inv.vat[0].tax, Math.floor((2020 * 19 + 50) / 100));
});

test('parseDec', () => {
  const p = (s) => X.parseDec(s);
  assert.deepEqual(p('12,5'), { v: 125000 });
  assert.deepEqual(p('12.5'), { v: 125000 });
  assert.deepEqual(p('1.500'), { v: 15000000 });
  assert.deepEqual(p('1.234,56'), { v: 12345600 });
  assert.deepEqual(p('1,234.56'), { v: 12345600 });
  assert.deepEqual(p('0,00010'), { v: 1 });
  assert.equal(p('0,00001').err, 'decimals');
  assert.equal(p('-3').err, 'num');
  assert.equal(p('abc').err, 'num');
  assert.equal(p('').err, 'missing');
});

test('validation: every required field and format', () => {
  const empty = { lines: [] };
  const codes = X.validate(empty).map((x) => x.f + ':' + x.c);
  for (const k of ['s_name', 's_street', 's_zip', 's_city', 's_tax', 's_contact', 's_phone', 's_email', 'b_name',
                   'b_street', 'b_zip', 'b_city', 'b_eaddr', 'b_ref', 'number', 'issue', 'supply', 'lines', 'iban',
                   'pay_terms']) {
    assert.ok(codes.includes(k + (k === 'lines' ? ':no_lines' : ':missing')), k);
  }
  const bad = { ...BASE, s_zip: '1234', s_email: 'a@b', s_phone: '12', s_vat: 'DE12345', s_taxno: '12/34',
                b_eaddr: 'x@y', iban: 'DE89370400440532013001', bic: 'ABC', due: '2026-12-01', s_eaddr: 'nope',
                lines: [line('', '0', 'XXX', 'x', '16')] };
  const c2 = X.validate(bad).map((x) => x.f + ':' + x.c);
  for (const k of ['s_zip:zip', 's_email:email', 's_phone:phone', 's_vat:vat', 's_taxno:taxno', 'b_eaddr:email',
                   'iban:iban_check', 'bic:bic', 'due:due_before', 's_eaddr:email', 'l0_name:missing', 'l0_qty:zero',
                   'l0_unit:missing', 'l0_price:num', 'l0_rate:missing']) {
    assert.ok(c2.includes(k), k + ' in ' + c2.join(' '));
  }
  assert.equal(X.ibanCheck('DE89370400440532013000'), '');
  assert.equal(X.ibanCheck('DE8937040044053201300'), 'iban');
  assert.throws(() => X.build(bad), /xrechnung:/);
});

test('file name', () => {
  assert.equal(X.fileName('RE/2026 <005>'), 'XRechnung-RE-2026--005-.xml');
  assert.equal(X.fileName(''), 'XRechnung-Rechnung.xml');
});

// The preview on the page uses the viewer's renderer: run it on a minimal DOM stand-in.
test('preview renders with the viewer renderer', () => {
  function node(tag) {
    return { tag, children: [], className: '', _t: '', nodeType: 1,
             appendChild(c) { this.children.push(c); return c; },
             set textContent(v) { this._t = v; this.children = []; },
             get textContent() { return this._t + this.children.map((c) => c.textContent).join(''); } };
  }
  globalThis.document = { createElement: node };
  try {
    const U = { number: 'Nr.', missing: '-', types: { 380: 'Rechnung' }, units: {}, cats: {}, means_codes: {} };
    const draw = V.makeRenderer(U, 'de-DE');
    const out = node('div');
    const { xml } = X.build(FIXTURES['mixed-19-7']);
    draw(out, { invoice: V.parseEInvoiceXml(xml), xml, container: 'xml' }, X.fileName('RE-2026-002'));
    const text = out.textContent;
    assert.ok(text.includes('Muster Fliesen GmbH') && text.includes('RE-2026-002') && text.includes('Fachbuch'));
  } finally {
    delete globalThis.document;
  }
});

// ------------------------------------------------------------------------------------------- official validator

function runValidator() {
  const jar = path.join(VAL, 'kosit/validator-1.6.3.jar');
  const cfg = path.join(VAL, 'xrechnung-config');
  if (!fs.existsSync(jar) || !fs.existsSync(path.join(cfg, 'scenarios.xml')) || !fs.existsSync(JAVA)) {
    console.log(`SKIP validator: not found (${jar}, ${cfg}, ${JAVA}). Set XR_VALIDATOR and XR_JAVA to run it.`);
    return;
  }
  const rep = path.join(OUT, 'reports');
  fs.rmSync(rep, { recursive: true, force: true });
  fs.mkdirSync(rep);
  let log = '';
  try {
    log = execFileSync(JAVA, ['-cp', `${jar}:${path.join(VAL, 'kosit/libs/*')}`,
      'de.kosit.validationtool.cmd.CommandLineApplication', '-s', path.join(cfg, 'scenarios.xml'), '-r', cfg,
      '-o', rep, ...written], { encoding: 'utf-8', stdio: ['ignore', 'pipe', 'pipe'] });
  } catch (err) {
    log = String(err.stdout || '') + String(err.stderr || '');  // non-zero exit when a file is rejected
  }
  for (const file of written) {
    const name = path.basename(file, '.xml');
    test('KoSIT: ' + name, () => {
      const r = path.join(rep, name + '-report.xml');
      assert.ok(fs.existsSync(r), 'report missing for ' + name + '\n' + log.slice(-2000));
      const x = fs.readFileSync(r, 'utf-8');
      assert.ok(/EN16931 XRechnung \(CII\)/.test(x), name + ': scenario');
      assert.ok(/<rep:accept\s*\/?>|<rep:accept>/.test(x), name + ': not accepted');
      const msgs = [...x.matchAll(/<rep:message\b[^>]*>[\s\S]*?<\/rep:message>/g)].map((m) => m[0].replace(/\s+/g, ' '));
      const failed = [...x.matchAll(/<svrl:failed-assert\b[^>]*>/g)].map((m) => m[0]);
      const reports = [...x.matchAll(/<svrl:successful-report\b[^>]*>/g)].map((m) => m[0]);
      assert.deepEqual(msgs.concat(failed, reports), [], name + ': messages');
    });
  }
  console.log(`KoSIT validator 1.6.3 + XRechnung configuration: ${written.length} files checked, reports in ${rep}`);
}

runValidator();
console.log(`${passed} passed, ${failed} failed (fixtures in ${OUT})`);
process.exit(failed ? 1 : 0);
