// Účtenka pro zákazníka (1.5.0): jádro mezi značkami RCPT:CORE přímo
// z tapkasa/index.html a čtení odkazu mezi značkami RCPT:PAGE ze stránky
// tapkasa/u/index.html. Ověřuje číslo účtenky, rozpis daně, zabalení do
// odkazu a zpět, délku odkazu pro QR kód, odolnost vůči podvrženému odkazu
// a to, že stránka čte odkaz stejně jako aplikace a má texty pro každý jazyk.
// Spuštění: node store/test/receipt.test.mjs tapkasa/index.html
import fs from 'node:fs';
import path from 'node:path';
process.env.TZ = 'Europe/Prague';
const appPath = process.argv[2] || 'tapkasa/index.html';
const src = fs.readFileSync(appPath, 'utf8');
const page = fs.readFileSync(path.join(path.dirname(appPath), 'u', 'index.html'), 'utf8');
const cut = (text, name) => {
  const a = text.indexOf('// ' + name + ':START'), b = text.indexOf('// ' + name + ':END');
  if (a < 0 || b < a) { throw new Error('značky ' + name + ' chybí'); }
  return text.slice(a, b);
};
const names = ['RCPT_URL', 'RCPT_QR_MAX', 'rcptB64', 'rcptUnB64', 'rcptNo', 'rcptVat', 'rcptMake', 'rcptPack', 'rcptUnpack'];
const R = new Function(cut(src, 'DAY:CORE') + '\n' + cut(src, 'RCPT:CORE') + '\nreturn {' + names.join(',') + '};')();
const P = new Function(cut(page, 'RCPT:PAGE') + '\nreturn { rcptUnpack };')();
const L10N = new Function(cut(page, 'RCPT:L10N') + '\nreturn L10N;')();

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const rd = (n) => Math.round(n * 100) / 100;
const ts = new Date(2026, 11, 7, 9, 5, 3).getTime();
const seller = ['Kavárna Na Náměstí s.r.o.', 'IČO: 12345678', 'DIČ: CZ12345678', 'Masarykovo nám. 1, 688 01 Uherský Brod'];
const sale = {
  id: 'a1', no: 12, ts, method: 'card', total: 245,
  lines: [{ name: 'Cappuccino', price: 75, qty: 2, vat: '12' }, { name: 'Koláč', price: 60, qty: 1, vat: '' },
          { name: 'Horká čokoláda', price: 35, qty: 1 }]
};
const menu = [{ name: 'Koláč', vat: '12' }, { name: 'Horká čokoláda', vat: '21' }];

// ---------- číslo ----------
ok('rcptNo: den a čas prodeje', R.rcptNo(ts) === '20261207-090503');

// ---------- rozpis daně ----------
{
  const v = R.rcptVat(sale, true, menu, rd);
  ok('rcptVat: sazby vzestupně, základ zpětně z ceny s daní',
     v.length === 2 && v[0].rate === 12 && v[0].base === 187.5 && v[0].tax === 22.5 && v[1].rate === 21 && v[1].base === 28.93 && v[1].tax === 6.07);
  ok('rcptVat: základ a daň dají dohromady tržbu', rd(v.reduce((s, x) => s + x.base + x.tax, 0)) === 245);
  ok('rcptVat: neplátce nemá rozpis', R.rcptVat(sale, false, menu, rd).length === 0);
  const none = { lines: [{ name: 'Záloha', price: 50, qty: 1 }] };
  ok('rcptVat: plátce bez jediné sazby nemá rozpis', R.rcptVat(none, true, [], rd).length === 0);
  const mixed = R.rcptVat({ lines: [{ name: 'Káva', price: 112, qty: 1, vat: '12' }, { name: 'Záloha', price: 50, qty: 1 }] }, true, [], rd);
  ok('rcptVat: položka bez sazby jde do základu celá', mixed.length === 2 && mixed[0].rate === null && mixed[0].base === 50 && mixed[0].tax === 0 &&
     mixed[1].base === 100 && mixed[1].tax === 12);
  const added = R.rcptVat({ taxRate: 8.5, tax: 0.85, taxBase: 10, lines: [{ name: 'Coffee', price: 10, qty: 1 }, { name: 'Deposit', price: 2, qty: 1 }] }, false, [], rd);
  ok('rcptVat: připočtená daň nese základ i daň z účtenky', added.length === 2 && added[0].rate === 8.5 && added[0].base === 10 && added[0].tax === 0.85 &&
     added[1].rate === null && added[1].base === 2);
}

// ---------- odkaz tam a zpět ----------
{
  const o = R.rcptMake(sale, seller, 'CZK', 'cs', R.rcptVat(sale, true, menu, rd), true);
  const packed = R.rcptPack(o), url = R.RCPT_URL + '#' + packed;
  ok('rcptPack: jen znaky bezpečné v adrese', /^1\.[A-Za-z0-9_-]+$/.test(packed));
  ok('rcptPack: běžná účtenka se do QR kódu vejde s rezervou', url.length < 700 && url.length <= R.RCPT_QR_MAX);
  const back = R.rcptUnpack(packed);
  ok('rcptUnpack: prodejce i s diakritikou', JSON.stringify(back.seller) === JSON.stringify(seller));
  ok('rcptUnpack: číslo, objednávka, čas na sekundy', back.no === '20261207-090503' && back.ord === 12 && back.ts === Math.round(ts / 1000) * 1000);
  ok('rcptUnpack: platba, částka, měna, jazyk', back.method === 'card' && back.total === 245 && back.cur === 'CZK' && back.lang === 'cs' && back.eet === true);
  ok('rcptUnpack: řádky', back.lines.length === 3 && back.lines[0].n === 'Cappuccino' && back.lines[0].p === 75 && back.lines[0].q === 2 &&
     back.lines[2].n === 'Horká čokoláda');
  ok('rcptUnpack: rozpis daně', back.vat.length === 2 && back.vat[0].rate === 12 && back.vat[0].base === 187.5 && back.vat[1].tax === 6.07 && back.added === false);
  ok('rcptUnpack: přečte i odkaz s křížkem na začátku', R.rcptUnpack('#' + packed).no === back.no);
  ok('stránka čte odkaz stejně jako aplikace', JSON.stringify(P.rcptUnpack('#' + packed)) === JSON.stringify(back));

  const cash = R.rcptMake({ ts, no: 3, method: 'cash', total: 9.99, tip: 1, rnd: 0.01, taxRate: 8.5, tax: 0.78, taxBase: 9.21,
                            lines: [{ name: 'Latte', price: 9.21, qty: 1 }] }, [], 'USD', 'en',
                          [{ rate: 8.5, base: 9.21, tax: 0.78 }], false);
  const b2 = R.rcptUnpack(R.rcptPack(cash));
  ok('rcptUnpack: hotovost, spropitné, zaokrouhlení, připočtená daň', b2.method === 'cash' && b2.tip === 1 && b2.rnd === 0.01 && b2.added === true &&
     b2.eet === false && b2.seller.length === 0);
  const qr = R.rcptUnpack(R.rcptPack(R.rcptMake({ ts, method: 'qr', total: 55, lines: [{ name: 'Espresso', price: 55, qty: 1 }] }, seller, 'CZK', 'cs', [], false)));
  ok('rcptUnpack: QR převod a účtenka bez čísla objednávky', qr.method === 'qr' && qr.ord === 0);

  // dlouhá účtenka: odkaz přeroste mez a aplikace místo kódu nabídne sdílení
  const many = { ts, no: 1, method: 'card', total: 0, lines: [] };
  for (let i = 0; i < 40; i++) { many.lines.push({ name: 'Položka s dlouhým názvem číslo ' + i, price: 49 + i, qty: 1 }); many.total += 49 + i; }
  const big = R.rcptPack(R.rcptMake(many, seller, 'CZK', 'cs', [], false));
  ok('dlouhá účtenka přesáhne mez pro QR kód, ale přečíst jde', (R.RCPT_URL + '#' + big).length > R.RCPT_QR_MAX && R.rcptUnpack(big).lines.length === 40);
}

// ---------- podvržený nebo poškozený odkaz ----------
{
  const enc = (a) => '1.' + R.rcptB64(JSON.stringify(a));
  [R, P].forEach((X, i) => {
    const who = i ? 'stránka' : 'aplikace';
    ok(who + ': prázdný a nesmyslný odkaz dá null', X.rcptUnpack('') === null && X.rcptUnpack('#') === null && X.rcptUnpack('1.@@@') === null &&
       X.rcptUnpack('2.abc') === null && X.rcptUnpack(enc({ a: 1 })) === null && X.rcptUnpack(enc([2])) === null);
    ok(who + ': účtenka bez řádků nebo bez času dá null', X.rcptUnpack(enc([1, [], 'x', 1, 0, 0, 5, 0, 0, 'CZK', 'cs', [['a', 5, 1]]])) === null &&
       X.rcptUnpack(enc([1, [], 'x', 1, 1700000000, 0, 5, 0, 0, 'CZK', 'cs', []])) === null);
    const evil = X.rcptUnpack(enc([1, ['<img src=x onerror=alert(1)>', 7, { a: 1 }, 'x'.repeat(500)], 5, '9', 1700000000, 'card', '100', NaN, null, 'czk',
      '<script>', [['<b>k</b>', '5', 1e400], 'x', [null, 2, 3]], [['12', 1, 2], [null, 'a', 3]], 'yes', 'yes']));
    ok(who + ': špatné typy se srovnají, nic nespadne', evil !== null && evil.seller.length === 2 && evil.seller[1].length === 160 && evil.no === '' &&
       evil.ord === 0 && evil.method === 'card' && evil.total === 0 && evil.tip === 0 && evil.rnd === 0 && evil.cur === '' && evil.lang === 'en' &&
       evil.lines.length === 2 && evil.lines[0].p === 0 && evil.lines[0].q === 0 && evil.lines[1].n === '' &&
       evil.vat[0].rate === null && evil.vat[1].base === 0 && evil.added === false && evil.eet === false);
    ok(who + ': příliš dlouhý odkaz se nečte', X.rcptUnpack('1.' + 'A'.repeat(7000)) === null);
    const lots = [];
    for (let k = 0; k < 500; k++) { lots.push(['x', 1, 1]); }
    ok(who + ': nejvýš 200 řádků', (X.rcptUnpack(enc([1, [], 'n', 1, 1700000000, 0, 5, 0, 0, 'CZK', 'cs', lots.slice(0, 260)])) || { lines: [] }).lines.length === 200);
  });
}

// ---------- stránka ----------
{
  ok('stránka: texty účtenky nikdy přes innerHTML', !/innerHTML|insertAdjacentHTML|document\.write/.test(page));
  ok('stránka: neindexovat a neposílat odkazující adresu', /<meta name="robots" content="noindex, nofollow">/.test(page) && /<meta name="referrer" content="no-referrer">/.test(page));
  ok('stránka: žádné síťové volání', !/fetch\(|XMLHttpRequest|sendBeacon|new Image\(|WebSocket/.test(page));
  const appLangs = (src.match(/var LANGS = \[([\s\S]*?)\];/) || ['', ''])[1].match(/k: "([a-z]{2})"/g) || [];
  const keys = Object.keys(L10N.cs);
  Object.keys(L10N).forEach((l) => {
    const miss = keys.filter((k) => typeof L10N[l][k] !== 'string' || !L10N[l][k]);
    const extra = Object.keys(L10N[l]).filter((k) => keys.indexOf(k) < 0);
    ok('stránka: jazyk ' + l + ' má všechny texty', miss.length === 0 && extra.length === 0);
    ok('stránka: jazyk ' + l + ' má zástupné znaky na svém místě', ['no', 'order', 'each'].every((k) => (L10N[l][k] || '').indexOf('{0}') >= 0));
  });
  ok('stránka: čeština a angličtina nechybí', !!L10N.cs && !!L10N.en);
  if (appLangs.length) {
    const want = appLangs.map((x) => x.slice(4, 6));
    ok('stránka: zná každý jazyk aplikace (' + want.join(', ') + ')', want.every((l) => !!L10N[l]));
  }
}

console.log('\n' + oks + ' v pořádku, ' + fails + ' chyb');
process.exit(fails ? 1 : 0);
