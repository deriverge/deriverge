// Tests of the delivery note and payment receipt pages (fixbill/_build/texts_delivery_receipt.py, gen.js kinds
// 'delivery' and 'receipt') in Node 22, no packages, no browser:
//   python3 fixbill/_build/build.py && node fixbill/_build/test_delivery_receipt.mjs
// 1. Page structure of every built page: the form with every required field and a label, the config with no
//    missing text, signature pads, the tool before the explanation, FAQ, related links, app box, hreflang inside
//    the set of translations, sitemap entries, links that resolve to files, store campaign names.
// 2. Wording rules: no forbidden words, no long dashes, no phone number, no other contact than info@deriverge.com,
//    the receipt says it does not replace a till receipt or fiscal document, the app is not said to make delivery
//    notes or receipts while DOCS_IN_APP is False.
// 3. gen.js run against a small fake DOM built from the page's own form: the printed document of each page has
//    its title, lines, amount, payment method, tax and signature blocks.
// Optional: FIXBILL_GEN_BASE=/path/to/older/gen.js compares the documents the older and the current gen.js draw
// for every existing generator page (quote, invoice, report, handover): they must be identical.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const FIX = path.dirname(here);
const ROOT = path.dirname(FIX);
const GEN = fs.readFileSync(path.join(FIX, 'gen.js'), 'utf8');
const TEXTS = fs.readFileSync(path.join(here, 'texts_delivery_receipt.py'), 'utf8');
const DOCS_IN_APP = /^DOCS_IN_APP = True/m.test(TEXTS);

let passed = 0, failed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
  } catch (err) {
    failed++;
    console.log('FAIL ' + name + '\n     ' + (err && err.stack ? err.stack.split('\n').slice(0, 3).join('\n     ') : err));
  }
}

// ------------------------------------------------------------------------------------------- pages

const DELIVERY = {
  'delivery-receipt-template/': 'en', 'en-gb/delivery-note-template/': 'en-GB', 'cs/dodaci-list-vzor/': 'cs',
  'sk/dodaci-list-vzor/': 'sk', 'de/lieferschein-vorlage/': 'de', 'fr/bon-de-livraison-vierge/': 'fr',
  'es/albaran-online/': 'es', 'pl/dowod-dostawy-wzor/': 'pl', 'nl/pakbon-maken/': 'nl',
};
const RECEIPT = {
  'payment-receipt-template/': 'en', 'en-gb/receipt-of-payment-template/': 'en-GB', 'cs/prijmovy-doklad-vzor/': 'cs',
  'sk/prijmovy-doklad-vzor/': 'sk', 'de/quittung-vorlage/': 'de', 'fr/recu-de-paiement-modele/': 'fr',
  'es/recibo-de-pago-para-rellenar/': 'es', 'it/ricevuta-generica-non-fiscale/': 'it',
  'pl/pokwitowanie-odbioru-pieniedzy-wzor/': 'pl', 'nl/kwitantie-maken/': 'nl',
};
// Document titles as in the app (l10n/doc/*.json "delivery" and "receipt", en_US for the root English pages).
const TITLES = {
  'delivery-receipt-template/': 'Delivery receipt', 'en-gb/delivery-note-template/': 'Delivery note',
  'cs/dodaci-list-vzor/': 'Dodací list', 'sk/dodaci-list-vzor/': 'Dodací list', 'de/lieferschein-vorlage/': 'Lieferschein',
  'fr/bon-de-livraison-vierge/': 'Bon de livraison', 'es/albaran-online/': 'Albarán', 'pl/dowod-dostawy-wzor/': 'Dowód dostawy',
  'payment-receipt-template/': 'Payment receipt', 'en-gb/receipt-of-payment-template/': 'Payment receipt',
  'cs/prijmovy-doklad-vzor/': 'Potvrzení o přijetí platby', 'sk/prijmovy-doklad-vzor/': 'Potvrdenie o prijatí platby',
  'de/quittung-vorlage/': 'Quittung', 'fr/recu-de-paiement-modele/': 'Reçu de paiement', 'es/recibo-de-pago-para-rellenar/': 'Recibo',
  'it/ricevuta-generica-non-fiscale/': 'Ricevuta di pagamento', 'pl/pokwitowanie-odbioru-pieniedzy-wzor/': 'Potwierdzenie zapłaty',
  'nl/pakbon-maken/': 'Pakbon', 'nl/kwitantie-maken/': 'Kwitantie',
};
// A word of the sentence that says the receipt does not replace a till receipt or fiscal document.
const NOT_REPLACE = { en: /does not replace/, 'en-GB': /does not replace/, de: /Kassenbeleg ersetzt sie nicht|ersetzt keinen Kassenbeleg/,
  es: /No sustituye/, it: /Non sostituisce/, fr: /ne remplace pas/, cs: /Nenahrazuje účtenku/,
  sk: /Nenahrádza pokladničný doklad/, pl: /Nie zastępuje paragonu/, nl: /vervangt geen factuur, en geen kassabon/ };
const ALL = { ...DELIVERY, ...RECEIPT };
const read = (p) => fs.readFileSync(path.join(FIX, p, 'index.html'), 'utf8');
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>')
  .replace(/&middot;/g, '·').replace(/&rsaquo;/g, '›').replace(/&rarr;/g, '→').replace(/&amp;/g, '&');
const visible = (h) => unesc(h.replace(/<script[\s\S]*?<\/script>/g, ' ').replace(/<svg[\s\S]*?<\/svg>/g, ' ')
  .replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ');
const cfgOf = (h) => JSON.parse(unesc(/<script type="application\/json" id="gen-cfg">([\s\S]*?)<\/script>/.exec(h)[1])
  .replace(/<\\\//g, '</'));

const REQUIRED = {
  delivery: ['s_name', 's_addr', 's_contact', 'b_name', 'b_addr', 'number', 'date', 'oref', 'site', 'notes', 'confirm',
    'signer', 'rdate'],
  receipt: ['b_name', 'b_addr', 's_name', 's_addr', 's_contact', 'amount', 'cur', 'words', 'purpose', 'method', 'balance',
    'number', 'date', 'place', 'notes', 'confirm', 'signer_c'],
};

for (const [p, lang] of Object.entries(ALL)) {
  const kind = p in DELIVERY ? 'delivery' : 'receipt';
  test(`${p} structure`, () => {
    const h = read(p);
    assert.match(h, new RegExp(`<html lang="${lang}">`));
    const fields = parseFields(h);
    for (const n of REQUIRED[kind]) {
      const f = fields.filter((x) => x.attrs.name === n);
      assert.ok(f.length, `field ${n} missing`);
      f.forEach((x) => assert.ok((x.attrs['data-label'] || '').trim(), `field ${n} has no label`));
    }
    if (kind === 'receipt') {
      const m = fields.filter((x) => x.attrs.name === 'method').map((x) => x.attrs.value);
      assert.deepEqual(m, ['cash', 'bank', 'card']);
      assert.ok(fields.some((x) => x.attrs.name === 'method' && 'checked' in x.attrs), 'no payment method checked');
      assert.ok(fields.some((x) => x.attrs.name === 'tax') === (p === 'de/quittung-vorlage/'), 'tax choice only on the German receipt');
    }
    const cfg = cfgOf(h);
    assert.equal(cfg.kind, kind);
    const noEmpty = (o, where) => {
      for (const [k, v] of Object.entries(o)) {
        if (typeof v === 'string') { if (!(where === 'doc' && (k === 'taxIncl' || k === 'tax'))) assert.ok(v.trim(), `${where}.${k} empty`); }
        else if (v && typeof v === 'object' && !Array.isArray(v)) noEmpty(v, where + '.' + k);
      }
    };
    noEmpty(cfg.doc, 'doc');
    noEmpty(cfg.ui, 'ui');
    assert.equal(cfg.doc.title, TITLES[p]);
    assert.ok(cfg.made.includes('deriverge.com/fixbill'));
    if (kind === 'delivery') {
      assert.equal(cfg.lists.length, 1);
      assert.deepEqual(cfg.lists[0].cols, ['d', 'q', 'u'], 'delivery lines have no price');
      assert.ok(cfg.lists[0].ex.length >= 2);
      cfg.lists[0].head.forEach((x) => assert.ok(x.trim()));
      assert.match(h, /id="gen-list-items"/);
      assert.match(h, /<canvas id="pad-cust"/);
      assert.match(h, /<canvas id="pad-contr"/);
      assert.deepEqual(cfg.sign.map((s) => s[0]), ['contr', 'cust']);
    } else {
      assert.equal(cfg.lists.length, 0);
      assert.match(h, /<canvas id="pad-contr"/);
      assert.doesNotMatch(h, /<canvas id="pad-cust"/);
      assert.ok(['cash', 'bank', 'card'].every((k) => cfg.doc.pm[k]));
    }
    // order: intro, tool, explanation, FAQ, app box, related links
    const order = ['class="intro"', 'id="gen"', 'class="prose"', 'class="faq"', 'id="app"', 'class="related"'].map((s) => h.indexOf(s));
    order.forEach((i, k) => assert.ok(i > 0, 'missing section ' + k));
    assert.deepEqual([...order].sort((a, b) => a - b), order, 'sections out of order');
    assert.match(h, /<ul class="example">/);
    assert.ok((h.match(/<details><summary>/g) || []).length >= 3, 'FAQ has fewer than 3 questions');
    assert.match(h, /"@type": "FAQPage"/);
    // the related links name the invoice or quote template and the job report of the same language
    const rel = /<nav class="related"[\s\S]*?<\/nav>/.exec(h)[0];
    // Dutch has only three tool pages, so two related links
    assert.ok((rel.match(/<li>/g) || []).length >= (lang === 'nl' ? 2 : 3));
  });

  test(`${p} wording`, () => {
    const h = read(p);
    const text = visible(h);
    assert.ok(!/[–—]/.test(h), 'long dash');
    for (const w of [/rechtssicher/i, /GoBD/i, /compliant/i, /\bofficial\b/i, /offiziell/i, /certified/i, /zertifiziert/i,
      /certifi[ée]/i, /\bAI\b/, /\bKI\b/, /künstliche Intelligenz/i, /intelligence artificielle/i, /lexoffice|sevdesk|fakturoid|idoklad|holded|quickbooks|freshbooks|zoho|debitoor|invoice ninja/i]) {
      assert.ok(!w.test(text), 'forbidden word ' + w);
    }
    // "fiscal" only in a sentence that says what the page is not
    for (const m of text.matchAll(/[^.!?]*\b(fiscal\w*|fiskal\w*)[^.!?]*/gi)) {
      assert.match(m[0], /\b(not|nicht|keine?n?|non|no|ne|pas|nie|ni|geen)\b|Nenahr/i, 'fiscal without negation: ' + m[0].trim());
    }
    assert.ok(!/\+\d{2,3}[\s\d]{6,}/.test(text), 'phone number');
    for (const m of h.matchAll(/mailto:([^"]+)/g)) assert.equal(m[1], 'info@deriverge.com');
    for (const m of text.matchAll(/[\w.+-]+@[\w-]+\.[\w.]+/g)) assert.ok(/^(info@deriverge\.com|\w+@example\.com)$/.test(m[0]), m[0]);
    if (p in RECEIPT) {
      const lede = /<p class="lede">([\s\S]*?)<\/p>/.exec(h)[1];
      assert.match(unesc(lede), NOT_REPLACE[lang], 'lede does not say what the receipt does not replace');
      assert.match(visible(/<article class="prose">[\s\S]*?<\/article>/.exec(h)[0]), NOT_REPLACE[lang]);
    }
    // the app: no word about delivery notes or receipts in the app sentence while DOCS_IN_APP is False
    const appP = unesc(/<section class="app-box" id="app">[\s\S]*?<p>([\s\S]*?)<\/p>/.exec(h)[1]);
    const afterApp = appP.slice(appP.indexOf('Fixbill'));
    const docWords = /lieferschein|quittung|albar|recibo|ricevut|livraison|reçu|delivery|receipt|dodac|potvrz|potvrd|příjm|príjm|dowód|dowod|pokwit|potwierdz|pakbon|kwitantie/i;
    if (!DOCS_IN_APP) assert.ok(!docWords.test(afterApp), 'app sentence names the new documents: ' + afterApp);
    else assert.ok(docWords.test(afterApp), 'DOCS_IN_APP is True but the app sentence does not name the document');
    const prose = /<article class="prose">[\s\S]*?<\/article>/.exec(h)[0] + /<section class="faq">[\s\S]*?<\/section>/.exec(h)[0];
    assert.ok(!/Fixbill/.test(visible(prose)), 'the explanation or FAQ mentions the app');
  });

  test(`${p} links, hreflang, campaigns`, () => {
    const h = read(p);
    for (const m of h.matchAll(/href="(\/fixbill\/[^"#?]*)/g)) {
      let f = path.join(ROOT, m[1]);
      if (m[1].endsWith('/')) f = path.join(f, 'index.html');
      assert.ok(fs.existsSync(f), 'broken link ' + m[1]);
    }
    for (const m of h.matchAll(/[?&](?:amp;)?ct=([^&"]+)/g)) {
      assert.ok(m[1].length <= 40 && /^[a-z0-9-]+$/.test(m[1]), 'campaign ' + m[1]);
    }
    for (const m of h.matchAll(/utm_campaign%3D([^"&]+)/g)) assert.match(m[1], /^[a-z0-9-]+$/);
    const group = p in DELIVERY ? DELIVERY : RECEIPT;
    const alts = [...h.matchAll(/<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">/g)].map((m) => [m[1], m[2]]);
    const want = Object.entries(group).map(([q, l]) => [l, 'https://deriverge.com/fixbill/' + q]);
    for (const w of want) assert.ok(alts.some((a) => a[0] === w[0] && a[1] === w[1]), 'hreflang missing ' + w);
    const xd = alts.filter((a) => a[0] === 'x-default');
    assert.equal(xd.length, 1);
    assert.ok(xd[0][1].endsWith(p in DELIVERY ? '/delivery-receipt-template/' : '/payment-receipt-template/'));
    assert.equal(alts.length, want.length + 1, 'hreflang outside the set of translations');
    assert.match(h, new RegExp(`<link rel="canonical" href="https://deriverge.com/fixbill/${p.replace(/\//g, '\\/')}">`));
  });
}

test('sitemap lists every page once', () => {
  const xml = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');
  for (const p of Object.keys(ALL)) {
    const n = xml.split(`<loc>https://deriverge.com/fixbill/${p}</loc>`).length - 1;
    assert.equal(n, 1, p);
  }
});

test('language index pages link the new pages of their language', () => {
  const idx = { en: 'index.html', 'en-GB': 'en-gb/index.html', cs: 'cs/index.html', sk: 'sk/index.html',
    de: 'de/index.html', fr: 'fr/index.html', es: 'es/index.html', it: 'it/index.html', pl: 'pl/index.html' };
  for (const [p, lang] of Object.entries(ALL)) {
    if (lang === 'nl') continue;  // Dutch has tool pages only, see the next test
    const h = fs.readFileSync(path.join(FIX, idx[lang]), 'utf8');
    assert.ok(h.includes(`<a class="card" href="/fixbill/${p}"`), `${idx[lang]} has no card for ${p}`);
  }
});

const NL_PAGES = ['nl/pakbon-maken/', 'nl/kwitantie-maken/', 'nl/ubl-factuur-viewer/', 'nl/werkbon-maken/',
  'nl/opleverformulier/'];

test('Dutch work report and handover pages: wording', () => {
  const TEXTS_R = fs.readFileSync(path.join(here, 'texts_report.py'), 'utf8');
  const REPORT_IN_APP = /^REPORT_IN_APP = True/m.test(TEXTS_R);
  for (const p of ['nl/werkbon-maken/', 'nl/opleverformulier/']) {
    const h = read(p);
    const text = visible(h);
    assert.ok(!/[–—]/.test(h), 'long dash ' + p);
    assert.doesNotMatch(text, /woningborg|onderhoudstermijn|verborgen gebrek|depot|5 ?%/i, 'legal or guarantee topic on ' + p);
    assert.ok(!/\+\d{2,3}[\s\d]{6,}/.test(text), 'phone number');
    for (const m of h.matchAll(/mailto:([^"]+)/g)) assert.equal(m[1], 'info@deriverge.com');
    const appP = unesc(/<section class="app-box" id="app">[\s\S]*?<p>([\s\S]*?)<\/p>/.exec(h)[1]);
    const afterApp = appP.slice(appP.indexOf('Fixbill'));
    if (p === 'nl/werkbon-maken/') {
      // flag on: the sentence says the app makes werkbonnen (Dutch word order puts the word before the app name);
      // flag off: nothing after the app name may mention them
      if (REPORT_IN_APP) assert.match(appP, /werkbon[\s\S]*app Fixbill/i, 'app sentence vs REPORT_IN_APP: ' + appP);
      else assert.doesNotMatch(afterApp, /werkbon/i, 'app sentence vs REPORT_IN_APP: ' + appP);
    } else assert.doesNotMatch(afterApp, /oplever/i, 'the app does not make handover forms');
    const prose = /<article class="prose">[\s\S]*?<\/article>/.exec(h)[0] + /<section class="faq">[\s\S]*?<\/section>/.exec(h)[0];
    assert.ok(!/Fixbill/.test(visible(prose)), 'the explanation or FAQ mentions the app');
    assert.match(h, /"@type": "FAQPage"/);
  }
  // the handover page says plainly that it is not a rental handover form
  const op = visible(read('nl/opleverformulier/'));
  assert.match(op, /niet voor de oplevering van een huurwoning/);
  assert.match(op, /niet bedoeld voor de oplevering van een huurwoning of bedrijfsruimte/);
});

test('Dutch: tool pages only, no language page, no menu entry, footer of every page links them', () => {
  assert.ok(!fs.existsSync(path.join(FIX, 'nl', 'index.html')), 'no Dutch language page');
  const en = fs.readFileSync(path.join(FIX, 'index.html'), 'utf8');
  assert.doesNotMatch(/<details class="lang">[\s\S]*?<\/details>/.exec(en)[0], /Nederlands|\/fixbill\/nl\//);
  for (const p of NL_PAGES) {
    const h = read(p);
    assert.match(h, /<html lang="nl">/);
    assert.match(h, /<meta property="og:locale" content="nl_NL">/);
    assert.match(h, /<nav class="crumbs" aria-label="Breadcrumb"><a href="\/fixbill\/">Fixbill<\/a>/);
    assert.ok(en.includes(`<a href="/fixbill/${p}" lang="nl">`), 'English footer links ' + p);
    // formal "u", never the informal "je"/"jij"/"jouw" of the app store texts
    assert.doesNotMatch(visible(h.slice(h.indexOf('<main>'), h.indexOf('</main>'))), /\b(je|jij|jouw|jullie)\b/i, p);
  }
  // the Dutch pages are alternates of their siblings, both ways
  for (const [q, nl] of [['de/lieferschein-vorlage/', 'nl/pakbon-maken/'], ['payment-receipt-template/', 'nl/kwitantie-maken/'],
    ['de/e-rechnung-viewer/', 'nl/ubl-factuur-viewer/'], ['fr/lecteur-factur-x/', 'nl/ubl-factuur-viewer/'],
    ['de/regiebericht-vorlage/', 'nl/werkbon-maken/'], ['work-order-template/', 'nl/werkbon-maken/'],
    ['de/abnahmeprotokoll-vorlage/', 'nl/opleverformulier/'], ['en-gb/snag-list-template/', 'nl/opleverformulier/']]) {
    assert.ok(read(q).includes(`<link rel="alternate" hreflang="nl" href="https://deriverge.com/fixbill/${nl}">`), q);
    assert.ok(read(nl).includes(`<link rel="alternate" hreflang="${q.startsWith('de/') ? 'de' : q.startsWith('en-gb/') ? 'en-GB' : q.startsWith('fr/') ? 'fr' : 'en'}" href="https://deriverge.com/fixbill/${q}">`), nl + ' -> ' + q);
  }
  // the Arbeitsbericht is outside the report set and stays without a Dutch alternate
  assert.doesNotMatch(read('de/arbeitsbericht-vorlage/'), /hreflang="nl"/);
  // every Dutch page links all other Dutch pages under related tools
  for (const p of NL_PAGES) {
    const rel = /<nav class="related"[\s\S]*?<\/nav>/.exec(read(p))[0];
    for (const q of NL_PAGES) if (q !== p) assert.ok(rel.includes(`href="/fixbill/${q}"`), `${p} related misses ${q}`);
  }
});

test('Italian delivery note (DDT) is not built', () => {
  assert.ok(!Object.keys(ALL).some((p) => p.startsWith('it/') && p in DELIVERY));
  const it = fs.readFileSync(path.join(FIX, 'it/index.html'), 'utf8');
  assert.doesNotMatch(it, /documento di trasporto|ddt/i);
});

// ------------------------------------------------------------------------------------------- fake DOM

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
    this._text = ''; this.hidden = false; this.listeners = {}; this.parent = null;
    const self = this;
    this.classList = {
      toggle(c, on) { const s = new Set(self.className.split(' ').filter(Boolean)); if (on) s.add(c); else s.delete(c); self.className = [...s].join(' '); },
      add(c) { this.toggle(c, true); }, contains(c) { return self.className.split(' ').includes(c); },
    };
  }
  appendChild(c) { this.children.push(c); c.parent = this; return c; }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return this.attrs[k] == null ? null : this.attrs[k]; }
  addEventListener(t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); }
  closest() { return this.label || (this.label = new El('label')); }
  focus() {}
  get textContent() { return this.nodeType === 3 ? this._text : this._text + this.children.map((c) => c.textContent).join(''); }
  set textContent(v) { this.children = []; this._text = v == null ? '' : String(v); }
  html() {
    if (this.nodeType === 3) return esc(this._text);
    const t = this.tagName.toLowerCase();
    const at = (this.className ? ` class="${this.className}"` : '') + (this.src ? ` src="${this.src.slice(0, 16)}"` : '');
    return `<${t}${at}>${esc(this._text)}${this.children.map((c) => c.html()).join('')}</${t}>`;
  }
}
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
function find(root, pred, out = []) { for (const c of root.children) { if (pred(c)) out.push(c); find(c, pred, out); } return out; }

function makeField(f) {
  const el = new El(f.tag);
  el.name = f.attrs.name;
  el.placeholder = f.attrs.placeholder || '';
  for (const [k, v] of Object.entries(f.attrs)) if (k.startsWith('data-')) el.dataset[k.slice(5).replace(/-(\w)/g, (_, c) => c.toUpperCase())] = v;
  if (f.tag === 'input') {
    el.type = f.attrs.type;
    el.value = f.attrs.value || '';
    el.checked = 'checked' in f.attrs;
  } else if (f.tag === 'textarea') {
    el.type = 'textarea'; el.value = f.text;
  } else {
    el.type = 'select-one';
    el.options = f.opts.map((o) => {
      const opt = { value: o.attrs.value, text: o.text, dataset: {} };
      if (o.attrs['data-note']) opt.dataset.note = o.attrs['data-note'];
      if (o.attrs['data-tax']) opt.dataset.tax = o.attrs['data-tax'];
      return opt;
    });
    const sel = f.opts.findIndex((o) => 'selected' in o.attrs);
    el.selectedIndex = sel < 0 ? 0 : sel;
    Object.defineProperty(el, 'value', {
      get() { return el.options[el.selectedIndex] ? el.options[el.selectedIndex].value : ''; },
      set(v) { const i = el.options.findIndex((o) => o.value === v); el.selectedIndex = i; },
    });
  }
  return el;
}

// Runs gen.js on a page; `fill` sets field values (by name) before the first draw via the saved draft.
function run(page, code = GEN, edit) {
  const h = read(page);
  const fields = parseFields(h).map(makeField);
  const form = new El('form');
  const out = new El('div');
  const cfgText = /<script type="application\/json" id="gen-cfg">([\s\S]*?)<\/script>/.exec(h)[1];
  const cfgEl = new El('script'); cfgEl._text = cfgText;
  const ids = { 'gen-cfg': cfgEl, 'gen-form': form, 'gen-doc': out, 'gen-reset': new El('button') };
  for (const m of h.matchAll(/id="(gen-list-[\w-]+|gen-items|gen-add[\w-]*)"/g)) ids[m[1]] = new El('div');
  form.querySelectorAll = (sel) => {
    if (sel === '[data-f]') return fields;
    if (sel === '[data-pad-clear]') return [];
    throw new Error('selector ' + sel);
  };
  form.querySelector = (sel) => {
    const m = /^input\[type=radio\]\[name="([^"]+)"\]:checked$/.exec(sel);
    if (!m) throw new Error('selector ' + sel);
    return fields.find((f) => f.type === 'radio' && f.name === m[1] && f.checked) || null;
  };
  const store = {};
  const document = {
    title: 'page',
    getElementById: (id) => ids[id] || null,
    createElement: (t) => new El(t),
    createTextNode: (t) => { const n = new El('#text'); n.nodeType = 3; n._text = String(t); return n; },
    querySelectorAll: () => [],
  };
  const window = { addEventListener() {}, print() {}, confirm: () => true, devicePixelRatio: 1 };
  const localStorage = { getItem: (k) => store[k] || null, setItem: (k, v) => { store[k] = v; }, removeItem: (k) => { delete store[k]; } };
  vm.runInNewContext(code, { document, window, localStorage, console });
  const fire = () => (form.listeners.change || []).forEach((f) => f({ target: {} }));
  if (edit) {
    edit({ field: (n) => fields.filter((f) => f.name === n), set(n, v) {
      const fs_ = fields.filter((f) => f.name === n);
      assert.ok(fs_.length, 'no field ' + n);
      if (fs_[0].type === 'radio') fs_.forEach((f) => { f.checked = f.value === v; });
      else if (fs_[0].type === 'checkbox') fs_[0].checked = !!v;
      else fs_[0].value = v;
    } });
    fire();
  }
  const paper = out.children[0];
  return { paper, html: paper.html(), text: paper.textContent, cfg: JSON.parse(unesc(cfgText).replace(/<\\\//g, '</')) };
}
const nb = (s) => s.replace(/[  ]/g, ' ');

// ------------------------------------------------------------------------------------------- rendering

for (const p of Object.keys(DELIVERY)) {
  test(`${p} renders a delivery note`, () => {
    const r = run(p);
    assert.match(r.paper.className, /paper delivery/);
    assert.equal(find(r.paper, (e) => e.className === 'd-title')[0].textContent, TITLES[p]);
    const rows = find(r.paper, (e) => e.tagName === 'TBODY')[0].children;
    assert.equal(rows.length, r.cfg.lists[0].ex.length);
    assert.equal(rows[0].children.length, 4, 'number, description, quantity, unit');
    assert.equal(rows[0].children[1].textContent, r.cfg.lists[0].ex[0][0]);
    assert.ok(r.text.includes(r.cfg.doc.seller) && r.text.includes(r.cfg.doc.buyer));
    const sign = find(r.paper, (e) => /d-sign/.test(e.className))[0];
    assert.equal(sign.children.length, 2);
    assert.ok(find(r.paper, (e) => e.className === 'd-confirm').length, 'confirmation sentence');
    assert.ok(!/[0-9],[0-9]{2}\s?€|\$[0-9]/.test(r.text), 'no prices on a delivery note');
  });
  test(`${p} received-by block and blank lines`, () => {
    const r = run(p, GEN, (f) => {
      f.set('signer', 'Test Person'); f.set('rdate', '2026-12-04'); f.set('oref', 'PO-77'); f.set('number', 'N-1');
    });
    const cust = find(r.paper, (e) => /d-sign/.test(e.className))[0].children[1];
    assert.ok(cust.textContent.includes('Test Person'));
    assert.ok(/4/.test(find(cust, (e) => e.className === 'dt')[0].textContent), 'date received');
    assert.ok(r.text.includes('PO-77'));
    // all lines removed: a blank table with empty rows to fill in by hand
    const h = read(p);
    const key = 'fixbill-gen:' + cfgOf(h).id;
    const r2 = runWithDraft(p, key, (s) => { s.items = []; });
    const blank = find(r2.paper, (e) => /blank/.test(e.className));
    assert.equal(blank.length, 1);
    assert.equal(find(blank[0], (e) => e.tagName === 'TBODY')[0].children.length, 8);
  });
}

// Draws the page with a saved draft changed by `change` (the draft is what gen.js keeps in localStorage).
function runWithDraft(p, key, change) {
  const first = run(p);
  const draft = JSON.parse(JSON.stringify({ f: {}, items: first.cfg.lists.length ? first.cfg.lists[0].ex.map((r) => ({ d: r[0], q: r[1], u: r[2] })) : [] }));
  change(draft);
  const code = `var __d=${JSON.stringify(JSON.stringify(draft))};localStorage.setItem(${JSON.stringify(key)},__d);` + GEN;
  return run(p, code);
}

const AMOUNT = { 'payment-receipt-template/': '$240.00', 'en-gb/receipt-of-payment-template/': '£240.00',
  'cs/prijmovy-doklad-vzor/': '2 400,00 Kč', 'sk/prijmovy-doklad-vzor/': '240,00 €', 'de/quittung-vorlage/': '240,00 €',
  'fr/recu-de-paiement-modele/': '240,00 €', 'es/recibo-de-pago-para-rellenar/': '240,00 €',
  'it/ricevuta-generica-non-fiscale/': '240,00 €', 'pl/pokwitowanie-odbioru-pieniedzy-wzor/': '1000,00 zł',
  'nl/kwitantie-maken/': '€ 240,00' };

for (const p of Object.keys(RECEIPT)) {
  test(`${p} renders a receipt`, () => {
    const r = run(p);
    assert.match(r.paper.className, /paper receipt/);
    assert.equal(find(r.paper, (e) => e.className === 'd-title')[0].textContent, TITLES[p]);
    const amt = find(r.paper, (e) => e.className === 'amt')[0].textContent;
    assert.equal(nb(amt), AMOUNT[p]);
    assert.ok(r.text.includes(r.cfg.doc.pm.cash), 'payment method');
    assert.equal(find(r.paper, (e) => e.className === 'words').length, 0, 'no amount in words unless typed');
    assert.equal(find(r.paper, (e) => /d-sign/.test(e.className))[0].children.length, 1);
    assert.equal(find(r.paper, (e) => e.tagName === 'TABLE').length, 0);
  });
  test(`${p} words, method, balance, signer, currency`, () => {
    let second = null;
    const r = run(p, GEN, (f) => {
      f.set('words', 'typed words 123'); f.set('method', 'bank'); f.set('balance', '10'); f.set('signer_c', 'Test Person');
      f.set('place', 'Testplace');
      const o = f.field('cur')[0].options;
      if (o.length > 1) { second = o[1].value; f.set('cur', second); }
    });
    assert.equal(find(r.paper, (e) => e.className === 'words')[0].textContent, r.cfg.doc.wordsL + ' typed words 123');
    assert.ok(r.text.includes(r.cfg.doc.pm.bank) && !r.text.includes(r.cfg.doc.pm.cash + ' '));
    assert.ok(r.text.includes('Test Person') && r.text.includes('Testplace'));
    const cur = second || r.cfg.currency;
    const want = new Intl.NumberFormat(r.cfg.locale, { style: 'currency', currency: cur }).format(10);
    assert.ok(r.text.includes(want), `balance in ${cur}: ${want}`);
  });
}

test('Dutch delivery note: Dutch quantities and dates', () => {
  const r = run('nl/pakbon-maken/', GEN, (f) => { f.set('date', '2026-12-04'); f.set('rdate', '2026-12-04'); f.set('signer', 'Anna de Vries'); });
  assert.ok(r.text.includes('18,5'), 'decimal comma');
  assert.ok(r.text.includes('4-12-2026'), 'date as d-m-yyyy: ' + r.text.slice(0, 300));
  assert.ok(r.text.includes('Met zijn handtekening bevestigt de klant de ontvangst van de bovenstaande goederen.'));
  assert.ok(r.text.includes('Voor ontvangst') && r.text.includes('Anna de Vries'));
});

test('Dutch receipt: amount, balance, words, method', () => {
  const r = run('nl/kwitantie-maken/', GEN, (f) => {
    f.set('amount', '1.234,56'); f.set('balance', '1960'); f.set('words', 'twaalfhonderdvierendertig euro en zesenvijftig cent');
    f.set('method', 'card'); f.set('date', '2026-12-04');
  });
  assert.equal(nb(find(r.paper, (e) => e.className === 'amt')[0].textContent), '€ 1.234,56');
  assert.ok(nb(r.text).includes('€ 1.960,00'), 'balance');
  assert.ok(r.text.includes('Zegge: twaalfhonderdvierendertig euro en zesenvijftig cent'));
  assert.ok(r.text.includes('Pin of kaart') && r.text.includes('Ontvangen van') && r.text.includes('Ontvangen bedrag'));
  assert.ok(r.text.includes('4-12-2026'));
});

test('Dutch work report renders: title, hours, prices off, btw when on', () => {
  const r = run('nl/werkbon-maken/', GEN, (f) => { f.set('date', '2026-12-04'); f.set('signer', 'Anna de Vries'); });
  assert.equal(find(r.paper, (e) => e.className === 'd-title')[0].textContent, 'Werkbon');
  assert.ok(r.text.includes('Ontstekingselektrode') && r.text.includes('1,5') && r.text.includes('Voorrijkosten'));
  assert.ok(r.text.includes('4-12-2026') && r.text.includes('Anna de Vries'));
  assert.ok(r.text.includes('Met zijn handtekening bevestigt de klant dat de bovenstaande werkzaamheden zijn uitgevoerd'));
  assert.ok(!/€/.test(r.text), 'no prices while the switch is off');
  const p = run('nl/werkbon-maken/', GEN, (f) => { f.set('prices', '1'); f.set('tax', '21'); });
  const t = nb(p.text);
  // 1,5 h × 62 + 24,90 + 12,40 + 35 = 165,30 net, 21 % btw 34,71, total 200,01
  assert.ok(t.includes('€ 165,30') && t.includes('€ 34,71') && t.includes('€ 200,01'), t.slice(-400));
});

test('Dutch handover form renders: result, opleverpunten, items, both signatures', () => {
  const r = run('nl/opleverformulier/');
  assert.equal(find(r.paper, (e) => e.className === 'd-title')[0].textContent, 'Opleverformulier');
  assert.ok(r.text.includes('De opdrachtgever accepteert het werk met de opleverpunten hieronder.'));
  assert.ok(r.text.includes('Verfdruppel op de plint') && r.text.includes('Reservesleutel teruggegeven'));
  assert.equal(find(r.paper, (e) => /d-sign/.test(e.className))[0].children.length, 2);
  const ok = run('nl/opleverformulier/', GEN, (f) => f.set('result', 'ok'));
  assert.ok(ok.text.includes('Er zijn geen gebreken geconstateerd.') && !ok.text.includes('Verfdruppel'));
  const no = run('nl/opleverformulier/', GEN, (f) => { f.set('result', 'refused'); f.set('reason', 'Werk niet af'); });
  assert.ok(no.text.includes('De opdrachtgever accepteert het werk niet.') && no.text.includes('Reden: Werk niet af'));
});

test('German receipt: tax contained in the amount', () => {
  const r = run('de/quittung-vorlage/', GEN, (f) => f.set('tax', '19'));
  const t = find(r.paper, (e) => e.className === 'tax');
  assert.equal(t.length, 1);
  assert.equal(nb(t[0].textContent), 'Darin enthalten 19 % Umsatzsteuer: 38,32 €');
  const r7 = run('de/quittung-vorlage/', GEN, (f) => f.set('tax', '7'));
  assert.equal(nb(find(r7.paper, (e) => e.className === 'tax')[0].textContent), 'Darin enthalten 7 % Umsatzsteuer: 15,70 €');
  const r0 = run('de/quittung-vorlage/');
  assert.equal(find(r0.paper, (e) => e.className === 'tax').length, 0, 'no tax line by default');
});

// ------------------------------------------------------------------------------------------- older gen.js

if (process.env.FIXBILL_GEN_BASE) {
  const BASE = fs.readFileSync(process.env.FIXBILL_GEN_BASE, 'utf8');
  const pages = [];
  (function walk(d) {
    for (const n of fs.readdirSync(d)) {
      const f = path.join(d, n);
      if (fs.statSync(f).isDirectory()) { if (n !== '_build') walk(f); } else if (n === 'index.html') {
        const h = fs.readFileSync(f, 'utf8');
        if (h.includes('id="gen-cfg"')) pages.push(path.relative(FIX, d) + '/');
      }
    }
  })(FIX);
  const old = pages.filter((p) => !(p in ALL));
  test(`older gen.js draws the same ${old.length} existing pages`, () => {
    assert.ok(old.length >= 30, 'found only ' + old.length);
    for (const p of old) {
      const a = run(p, BASE), b = run(p, GEN);
      assert.equal(b.html, a.html, p);
      const ea = (f) => { f.set('notes', 'x'); };
      assert.equal(run(p, GEN, ea).html, run(p, BASE, ea).html, p + ' with notes');
    }
  });
}

console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
