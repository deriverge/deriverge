// Doklady a odběratel na účtence (1.6.0): jádro mezi značkami DOCS:CORE
// přímo z tapkasa/index.html (s RCPT:CORE a DAY:CORE, na kterých stojí).
// Ověřuje sběr účtenek z otevřených akcí i uzavřených dnů, hledání podle
// čísla, částky, zboží a odběratele, rozsahy dnů, mapu odběratelů se
// stropem, čtení ARES, nadpis a název souboru, zpětnou slučitelnost odkazu
// na účtenku (starý bez odběratele i nový s ním, aplikace i stránka /u/)
// a napojení v aplikaci včetně seznamu klikatelných prvků a textů.
// Synchronizaci kolekce b s účtem hlídá cloud-sync.test.mjs (oddíl 22).
// Spuštění: node store/test/docs.test.mjs tapkasa/index.html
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
const names = ['RCPT_CZ_INV', 'RCPT_CZ_INV_NO', 'RCPT_CZ_DUZP', 'BUYER_FIELDS', 'BUYERS_MAX', 'DOCS_PAGE', 'buyerNorm', 'buyersNorm', 'buyersRecent',
  'docsFold', 'docsCollect', 'docsRange', 'docsFilter', 'docsWhat', 'docsKind', 'aresBuyer', 'docsFileName',
  'rcptNo', 'rcptMake', 'rcptPack', 'rcptUnpack', 'rcptB64', 'RCPT_URL', 'RCPT_QR_MAX'];
const D = new Function(cut(src, 'DAY:CORE') + '\n' + cut(src, 'RCPT:CORE') + '\n' + cut(src, 'DOCS:CORE') + '\nreturn {' + names.join(',') + '};')();
const P = new Function(cut(page, 'RCPT:PAGE') + '\nreturn { rcptUnpack };')();

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const same = (x, y) => JSON.stringify(x) === JSON.stringify(y);
const at = (y, m, d, h = 12, mi = 0) => new Date(y, m - 1, d, h, mi, 0).getTime();
let n = 0;
const sale = (ts, lines, extra = {}) => Object.assign({ id: 's' + (++n), no: n, ts, method: 'cash', total: lines.reduce((s, l) => s + l.price * l.qty, 0),
  lines: lines.map((l) => Object.assign({ vat: '' }, l)) }, extra);

// ---------- sběr ----------
const now = at(2026, 12, 9, 15, 30);   // středa
const sOpen1 = sale(at(2026, 12, 9, 9, 5), [{ name: 'Cappuccino', price: 75, qty: 2 }]);
const sOpen2 = sale(at(2026, 12, 9, 14, 0), [{ name: 'Koláč', price: 60, qty: 1 }], { method: 'card' });
const sPark = sale(at(2026, 12, 8, 18, 0), [{ name: 'Svařák', price: 1250, qty: 1 }]);
const sA1 = sale(at(2026, 12, 8, 10, 0), [{ name: 'Horká čokoláda', price: 55, qty: 1 }], { tip: 5 });
const sA2 = sale(at(2026, 11, 30, 10, 0), [{ name: 'Espresso', price: 49.5, qty: 2 }]);
const sA3 = sale(at(2026, 12, 7, 23, 59), [{ name: 'Čaj', price: 40, qty: 1 }]);
const open = [{ sales: [sOpen1, sOpen2] }, { sales: [sPark] }];
const archives = [
  { id: 'a0', count: 12, total: 500 },                       // starší verze: bez účtenek
  { id: 'a1', sales: [sA1, sA2, null, { id: 'x', lines: [] }, 'x'] },
  { id: 'a2', sales: [sA3, sA1] },                            // tatáž účtenka dvakrát
  { id: 'a3', sales: [], count: 4 },                          // prázdné pole, ale účty měla
  { id: 'a4', sales: [], count: 0 }
];
const col = D.docsCollect(open, archives);
ok('sběr: otevřené akce i archivy, od nejnovější', same(col.list.map((e) => e.id), [sOpen2.id, sOpen1.id, sPark.id, sA1.id, sA3.id, sA2.id]));
ok('sběr: archivy bez uložených účtenek se jen spočítají', col.old === 2);
ok('sběr: prázdný vstup', same(D.docsCollect([], []), { list: [], old: 0 }) && same(D.docsCollect(undefined, undefined), { list: [], old: 0 }));
ok('sběr: záznam drží účtenku samotnou (otevření přes id)', col.list[0].sale === sOpen2);

// ---------- rozsahy ----------
{
  const r = (k) => D.docsRange(k, now);
  ok('rozsah: dnes', r('today').from === at(2026, 12, 9, 0) && r('today').to === at(2026, 12, 10, 0) - 1);
  ok('rozsah: včera', r('yest').from === at(2026, 12, 8, 0) && r('yest').to === at(2026, 12, 9, 0) - 1);
  ok('rozsah: týden od pondělí', r('week').from === at(2026, 12, 7, 0) && r('week').to === at(2026, 12, 14, 0) - 1);
  ok('rozsah: týden v neděli patří k pondělí před ní', D.docsRange('week', at(2026, 12, 13, 20)).from === at(2026, 12, 7, 0));
  ok('rozsah: měsíc', r('month').from === at(2026, 12, 1, 0) && r('month').to === at(2027, 1, 1, 0) - 1);
  ok('rozsah: jeden den', r('2026-11-30').from === at(2026, 11, 30, 0) && r('2026-11-30').to === at(2026, 12, 1, 0) - 1);
  ok('rozsah: den se změnou času má 25 hodin', D.docsRange('2026-10-25', now).to - D.docsRange('2026-10-25', now).from === 25 * 3600000 - 1);
  ok('rozsah: vše a neznámá volba = bez omezení', r('all').from === 0 && r('all').to > now * 100 && r('cokoli').from === 0);
}

// ---------- filtr ----------
{
  const all = D.docsRange('all', now);
  const f = (q, rk = 'all', buyers = {}) => { const r = D.docsRange(rk, now); return D.docsFilter(col.list, q, r.from, r.to, buyers).map((e) => e.id); };
  ok('filtr: bez hledání vše v rozsahu', f('').length === 6 && same(f('', 'today'), [sOpen2.id, sOpen1.id]));
  ok('filtr: zboží bez ohledu na diakritiku a velikost', same(f('kolac'), [sOpen2.id]) && same(f('HORKÁ'), [sA1.id]) && same(f('čokol'), [sA1.id]));
  ok('filtr: číslo účtenky s pomlčkou i bez', same(f('20261208-180000'), [sPark.id]) && same(f('20261208180000'), [sPark.id]));
  ok('filtr: částka s desetinnou čárkou', same(f('99'), [sA2.id]) && same(f('49,5'), [sA2.id]) && same(f('49.50'), [sA2.id]));
  ok('filtr: částka s mezerou v tisících', same(f('1 250'), [sPark.id]) && same(f('1250'), [sPark.id]));
  ok('filtr: zaplaceno se spropitným', same(f('60'), [sOpen2.id, sA1.id]));
  ok('filtr: víc slov musí sedět všechna', same(f('cappuccino 150'), [sOpen1.id]) && f('cappuccino 151').length === 0);
  ok('filtr: rozsah dne a hledání dohromady', same(f('čaj', '2026-12-07'), [sA3.id]) && f('čaj', 'today').length === 0);
  ok('filtr: včera', same(f('', 'yest'), [sPark.id, sA1.id]));
  const buyers = { [sA2.id]: { name: 'Stavby Novák s.r.o.', regNo: '12345678', vatId: 'CZ12345678', city: 'Uherský Brod', at: 1 } };
  ok('filtr: jméno, IČO, DIČ a město odběratele', same(f('novak', 'all', buyers), [sA2.id]) && same(f('12345678', 'all', buyers), [sA2.id]) &&
    same(f('cz1234', 'all', buyers), [sA2.id]) && same(f('uhersky', 'all', buyers), [sA2.id]) && f('novak').length === 0);
  ok('filtr: zděděné vlastnosti mapy odběratelů se nepočítají', D.docsFilter([{ id: 'constructor', ts: 1, sale: sA1, h: '' }], 'function', all.from, all.to, {}).length === 0);
  ok('filtr: nevrací kopie, pořadí zůstává', D.docsFilter(col.list, '', all.from, all.to, {})[0] === col.list[0]);
  // výkon: rok provozu (45 000 účtenek), hledání jen přes předpočítaný text
  const big = [];
  for (let i = 0; i < 45000; i++) {
    big.push({ id: 'b' + i, ts: at(2026, 1, 1) + i * 600000, sale: sale(at(2026, 1, 1) + i * 600000, [{ name: 'Káva ' + (i % 30), price: 40 + (i % 9), qty: 1 + (i % 3) }]), h: '' });
  }
  const t0 = Date.now();
  const r1 = D.docsFilter(big, 'káva 7', 0, 8.64e15, {});
  const t1 = Date.now();
  D.docsFilter(big, 'kava 17', 0, 8.64e15, {});
  const t2 = Date.now();
  console.log('     (45 000 účtenek: první hledání ' + (t1 - t0) + ' ms, další ' + (t2 - t1) + ' ms)');
  ok('výkon: 45 000 účtenek, první hledání pod 1,5 s, další pod 300 ms', t1 - t0 < 1500 && t2 - t1 < 300 && r1.length > 1000);
  const t3 = Date.now();
  D.docsCollect([{ sales: big.slice(0, 1000).map((e) => e.sale) }], [{ sales: big.slice(1000).map((e) => e.sale) }]);
  ok('výkon: sběr 45 000 účtenek pod 500 ms', Date.now() - t3 < 500);
}

// ---------- odběratel ----------
{
  ok('odběratel: bez jména není', D.buyerNorm({ regNo: '1' }) === null && D.buyerNorm(null) === null && D.buyerNorm('x') === null &&
    D.buyerNorm([]) === null && D.buyerNorm({ name: '   ' }) === null);
  ok('odběratel: jen texty, mezery srovnané, délky ořezané', same(D.buyerNorm({ name: '  Stavby\n Novák  ', regNo: 12345678, vatId: 'CZ1'.repeat(20),
    street: { a: 1 }, zip: '688 01', city: 'Brod', at: 5.7, x: 'pryč' }),
    { name: 'Stavby Novák', regNo: '', vatId: 'CZ1'.repeat(20).slice(0, 20), street: '', zip: '688 01', city: 'Brod', at: 5 }));
  ok('odběratel: čas jen kladné číslo', D.buyerNorm({ name: 'a', at: -1 }).at === 0 && D.buyerNorm({ name: 'a', at: NaN }).at === 0);
  ok('odběratel: pole formuláře', same(D.BUYER_FIELDS, ['name', 'regNo', 'vatId', 'street', 'zip', 'city']));
  ok('mapa: poškozená hodnota dá prázdnou mapu', same(D.buyersNorm(null), {}) && same(D.buyersNorm([{ name: 'a' }]), {}) && same(D.buyersNorm('x'), {}));
  const m = D.buyersNorm({ s1: { name: 'A', at: 1 }, 'a b': { name: 'B' }, s2: { regNo: '1' }, ['__proto__']: { name: 'C' }, s3: { name: 'D', at: 2 } });
  ok('mapa: jen platné id účtenky a odběratel se jménem', same(Object.keys(m).sort(), ['s1', 's3']));
  const bad = JSON.parse('{"__proto__": {"name": "x"}, "ok": {"name": "y"}}');
  const mb = D.buyersNorm(bad);
  ok('mapa: klíč __proto__ nezmění prototyp', Object.getPrototypeOf(mb) === Object.prototype && same(Object.keys(mb), ['ok']));
  const many = {};
  for (let i = 0; i < D.BUYERS_MAX + 40; i++) { many['s' + i] = { name: 'F' + i, at: 1000 + i }; }
  const cut2 = D.buyersNorm(many, D.BUYERS_MAX);
  ok('mapa: strop ' + D.BUYERS_MAX + ', odpadají nejstarší', Object.keys(cut2).length === D.BUYERS_MAX && !cut2.s0 && !cut2.s39 && !!cut2.s40 && !!cut2['s' + (D.BUYERS_MAX + 39)]);
  ok('mapa: výchozí strop je stejný', Object.keys(D.buyersNorm(many)).length === D.BUYERS_MAX);
  const inp = { s1: { name: 'A' } }, out = D.buyersNorm(inp); out.s1.name = 'Z';
  ok('mapa: vstup se nemění', inp.s1.name === 'A');
  const rec = D.buyersRecent({ a: { name: 'Novák', regNo: '123', at: 5 }, b: { name: 'Novák s.r.o.', regNo: '1 23', at: 9 }, c: { name: 'Pekárna', at: 7 },
    d: { name: 'PEKÁRNA', at: 3 }, e: { name: 'Ovoce', at: 1 } }, 8);
  ok('poslední odběratelé: od nejnovějšího, každý jednou (IČO, jinak jméno)', same(rec.map((b) => b.name), ['Novák s.r.o.', 'Pekárna', 'Ovoce']));
  ok('poslední odběratelé: nejvýš n', D.buyersRecent(many, 8).length === 8 && D.buyersRecent(many, 8)[0].name === 'F' + (D.BUYERS_MAX + 39));
}

// ---------- nadpis a soubor ----------
{
  ok('nadpis: česká účtenka v korunách s odběratelem je faktura', D.docsKind('cs', 'CZK', true, false, '') === 1);
  ok('nadpis: plátce s DIČ má daňový doklad', D.docsKind('cs', 'CZK', true, true, 'CZ12345678') === 2 && D.docsKind('cs', 'CZK', true, true, '  ') === 1);
  ok('nadpis: jinde a bez odběratele vždy účtenka', D.docsKind('sk', 'EUR', true, true, 'SK1') === 0 && D.docsKind('cs', 'EUR', true, true, 'CZ1') === 0 &&
    D.docsKind('en', 'CZK', true, true, 'CZ1') === 0 && D.docsKind('cs', 'CZK', false, true, 'CZ1') === 0);
  ok('nadpis: texty bez pomlčky', same(D.RCPT_CZ_INV, ['Faktura', 'Faktura, daňový doklad']) && !/[—–]/.test(D.RCPT_CZ_INV.join() + D.RCPT_CZ_INV_NO + D.RCPT_CZ_DUZP));
  ok('soubor: uctenka, faktura, jinak receipt', D.docsFileName('20261207-090503', 0, 'cs') === 'uctenka-20261207-090503.pdf' &&
    D.docsFileName('20261207-090503', 1, 'cs') === 'faktura-20261207-090503.pdf' && D.docsFileName('20261207-090503', 2, 'cs') === 'faktura-20261207-090503.pdf' &&
    D.docsFileName('20261207-090503', 0, 'de') === 'receipt-20261207-090503.pdf' && D.docsFileName('20261207-090503', 0, 'sk') === 'receipt-20261207-090503.pdf');
  ok('soubor: jen bezpečné znaky', D.docsFileName('a/b c', 0, 'cs') === 'uctenka-a-b-c.pdf');
  ok('řádek seznamu: zkráceně', D.docsWhat(sOpen1, 80) === '2× Cappuccino' && D.docsWhat(sale(1, [{ name: 'x'.repeat(100), price: 1, qty: 1 }]), 20).length === 20);
}

// ---------- ARES ----------
{
  const resp = { ico: '00006947', obchodniJmeno: 'Ministerstvo financí', dic: 'CZ00006947',
    sidlo: { nazevObce: 'Praha', nazevMestskeCastiObvodu: 'Praha 1', nazevUlice: 'Letenská', cisloDomovni: 525, cisloOrientacni: 15, psc: 11800,
             textovaAdresa: 'Letenská 525/15, Malá Strana, 11800 Praha 1' } };
  ok('ARES: jméno, DIČ, ulice s čísly, PSČ a město', same(D.aresBuyer(resp),
    { name: 'Ministerstvo financí', regNo: '00006947', vatId: 'CZ00006947', street: 'Letenská 525/15', zip: '118 00', city: 'Praha 1' }));
  ok('ARES: obec bez ulic', same(D.aresBuyer({ obchodniJmeno: 'Farma', sidlo: { nazevObce: 'Lhota', nazevCastiObce: 'Dolní Lhota', cisloDomovni: 12, psc: '68801' } }),
    { name: 'Farma', regNo: '', vatId: '', street: 'Dolní Lhota 12', zip: '688 01', city: 'Lhota' }));
  ok('ARES: jen textová adresa', D.aresBuyer({ obchodniJmeno: 'X', sidlo: { textovaAdresa: 'Náměstí 1, Brno' } }).street === 'Náměstí 1');
  ok('ARES: nesmysl nebo bez jména dá null', D.aresBuyer(null) === null && D.aresBuyer([]) === null && D.aresBuyer({ kod: 'NENALEZENO' }) === null &&
    D.aresBuyer({ obchodniJmeno: { a: 1 } }) === null && D.aresBuyer('x') === null);
  const evil = D.aresBuyer({ obchodniJmeno: '<b>'.repeat(100), dic: ['CZ'], sidlo: { nazevUlice: { x: 1 }, cisloDomovni: '<i>', psc: { a: 1 }, nazevObce: 7 } });
  ok('ARES: cizí typy se zahodí, délky ořežou', evil.name.length === 160 && evil.vatId === '' && evil.street === '7 <i>' && evil.zip === '' && evil.city === '7' &&
    !('at' in evil));
}

// ---------- odkaz na účtenku: zpětná slučitelnost ----------
{
  const ts = at(2026, 12, 7, 9, 5) + 3000;
  const seller = ['Kavárna s.r.o.', 'IČO: 12345678'];
  const s = sale(ts, [{ name: 'Káva', price: 50, qty: 2 }]);
  const old = D.rcptMake(s, seller, 'CZK', 'cs', [], false);
  const packedOld = D.rcptPack(old);
  // odkaz ve tvaru verze 1.5.x: pole o 15 prvcích, bez odběratele
  const legacy = '1.' + D.rcptB64(JSON.stringify([1, seller, D.rcptNo(ts), s.no, Math.round(ts / 1000), 0, 100, 0, 0, 'CZK', 'cs', [['Káva', 50, 2]], [], 0, 0]));
  ok('odkaz: bez odběratele vypadá přesně jako ve verzi 1.5', packedOld === legacy);
  [D, P].forEach((X, i) => {
    const who = i ? 'stránka' : 'aplikace';
    const o = X.rcptUnpack(legacy);
    ok(who + ': starý odkaz se čte dál, odběratel žádný', o && o.lines.length === 1 && o.total === 100 && o.buyer === null && o.kind === 0);
  });
  const b = { name: 'Stavby Novák s.r.o.', regNo: '12345678', vatId: 'CZ12345678', street: 'Masarykovo nám. 1', zip: '688 01', city: 'Uherský Brod', at: 99 };
  const withB = D.rcptMake(s, seller, 'CZK', 'cs', [], false, b, 2);
  ok('účtenka: odběratel bez času uložení', same(withB.buyer, { name: b.name, regNo: b.regNo, vatId: b.vatId, street: b.street, zip: b.zip, city: b.city }) && withB.kind === 2);
  const packed = D.rcptPack(withB);
  const arr = JSON.parse(Buffer.from(packed.slice(2).replace(/-/g, '+').replace(/_/g, '/'), 'base64').toString('utf8'));
  ok('odkaz: odběratel jako poslední prvek, verze zůstává', arr[0] === 1 && arr.length === 16 && packed.slice(0, 2) === '1.' && same(arr[15].slice(0, 6), [b.name, b.regNo, b.vatId, b.street, b.zip, b.city]) && arr[15][6] === 2);
  ok('odkaz: s odběratelem se vejde do QR kódu', (D.RCPT_URL + '#' + packed).length <= D.RCPT_QR_MAX);
  const back = D.rcptUnpack(packed);
  ok('odkaz: odběratel a nadpis zpátky', same(back.buyer, withB.buyer) && back.kind === 2);
  ok('stránka čte odkaz s odběratelem stejně jako aplikace', same(P.rcptUnpack('#' + packed), back));
  // starší stránka (bez čtení prvku 15) by odkaz s odběratelem přečetla taky
  const oldPage = (str) => { const o = P.rcptUnpack(str); if (o) { delete o.buyer; delete o.kind; } return o; };
  ok('odkaz: prvních 15 prvků beze změny', same(oldPage(packed), oldPage(packedOld)));
  ok('účtenka: nadpis faktury jen s odběratelem', D.rcptMake(s, seller, 'CZK', 'cs', [], false, null, 2).kind === 0 &&
    D.rcptMake(s, seller, 'CZK', 'cs', [], false, { name: '' }, 1).buyer === null);
  // nadpis z odkazu platí jen česky a v korunách
  const enc = (a) => '1.' + D.rcptB64(JSON.stringify(a));
  const base = [1, seller, 'n', 1, 1700000000, 0, 5, 0, 0, 'EUR', 'sk', [['a', 5, 1]], [], 0, 0, ['Firma', '1', '', '', '', '', 2]];
  [D, P].forEach((X, i) => {
    const who = i ? 'stránka' : 'aplikace';
    const o = X.rcptUnpack(enc(base));
    ok(who + ': mimo češtinu a korunu žádná faktura', o.buyer.name === 'Firma' && o.kind === 0);
    const e = X.rcptUnpack(enc([1, [], 'n', 1, 1700000000, 0, 5, 0, 0, 'CZK', 'cs', [['a', 5, 1]], [], 0, 0,
      ['<script>'.repeat(40), 5, { a: 1 }, 'u'.repeat(400), null, ['x'], 7]]));
    ok(who + ': podvržený odběratel se srovná', e.buyer.name.length === 160 && e.buyer.regNo === '' && e.buyer.vatId === '' &&
      e.buyer.street.length === 160 && e.buyer.zip === '' && e.buyer.city === '' && e.kind === 0);
    const e2 = X.rcptUnpack(enc([1, [], 'n', 1, 1700000000, 0, 5, 0, 0, 'CZK', 'cs', [['a', 5, 1]], [], 0, 0, 'Firma']));
    const e3 = X.rcptUnpack(enc([1, [], 'n', 1, 1700000000, 0, 5, 0, 0, 'CZK', 'cs', [['a', 5, 1]], [], 0, 0, [5, 'x']]));
    ok(who + ': odběratel jinak než pole nebo bez jména se ignoruje', e2.buyer === null && e3.buyer === null && e2.kind === 0);
  });
}

// ---------- stránka /u/ ----------
{
  const L10N = new Function(cut(page, 'RCPT:L10N') + '\nreturn L10N;')();
  ok('stránka: každý jazyk má popisky odběratele', Object.keys(L10N).length === 9 &&
    Object.keys(L10N).every((l) => ['buyer', 'regNo', 'vatId'].every((k) => typeof L10N[l][k] === 'string' && L10N[l][k].length > 2)));
  ok('stránka: odběratel jako prostý text', /el\("strong", "", o\.buyer\.name\)/.test(page) && !/innerHTML/.test(page));
  ok('stránka: slovo faktura jen v české konstantě', page.split('\n').filter((ln) => /faktur/i.test(ln) && !/^\s*\/\//.test(ln)).every((ln) => /var CZ_INV = /.test(ln)) &&
    !/factur|invoice|rechnung|fattur|faktúr/i.test(cut(page, 'RCPT:L10N')));
}

// ---------- napojení v aplikaci ----------
{
  const attrs = ['docs', 'docsrk', 'docsmore', 'docsopen', 'rcptpdf', 'rcptbuyer', 'bpick', 'bares', 'bsave', 'bdel'];
  const sel = (src.match(/var SEL =([\s\S]*?);\n/) || ['', ''])[1];
  ok('aplikace: každé nové tlačítko je v seznamu klikatelných prvků', attrs.every((k) => sel.includes('[data-' + k + ']')));
  ok('aplikace: každé nové tlačítko se vykresluje a má obsluhu', attrs.every((k) => src.includes('data-' + k + '="') && src.includes('d.' + k + ')')));
  ok('aplikace: Doklady v Přehledu jen pro kasu', /state\.mode === "kasa" \? '<button class="act strong" data-docs="1">'/.test(src) &&
    /if \(state\.mode === "kasa"\) \{\n\s*h \+= '<div class="acts docs-acts"><button class="act" data-docs="1">'/.test(src));
  ok('aplikace: řádek Dokladů otevře účtenku s cestou zpět', src.includes('sheet = { step: "rcpt", id: d.docsopen, qr: false, back: sheet };') &&
    src.includes('T(sheet.back ? "back" : "close")'));
  ok('aplikace: list účtenky má tlačítka v daném pořadí', (() => {
    const i = src.indexOf('function rcptSheet()'), j = src.indexOf('function buyerOpen()');
    const body = src.slice(i, j).split('return h + rcptHtml(o)')[1] || '';
    const ix = ['data-rcptqr="1"', 'data-rcptshare="1"', 'data-rcptpdf="1"', 'data-rcptbuyer="1"', 'closeBtn'].map((x) => body.indexOf(x));
    return ix.every((x, k) => x >= 0 && (k === 0 || x > ix[k - 1]));
  })());
  ok('aplikace: hledání se zpožděním a vykresluje se jen stránka', /docsTimer = setTimeout\([\s\S]{0,160}\}, 250\)/.test(src) &&
    src.includes('Math.min(res.length, sheet.n || DOCS_PAGE)') && src.includes('DOCS_PAGE = 50'));
  ok('aplikace: seznam se sbírá jednou a po změně stavu znovu', src.includes('if (!docsCache) { docsCache = docsCollect(openEventList(), state.archives); }') &&
    /function save\(\) \{\n\s*perCache = null;[^\n]*\n\s*docsCache = null;/.test(src));
  ok('aplikace: stav odběratele nese a normalizuje', src.includes('d.buyers = buyersNorm(d.buyers, BUYERS_MAX);') && /\n\s*buyers: \{\}\n\s*\};/.test(src));
  ok('aplikace: odběratel se neukládá do účtenky', !/sale\.buyer\b|s\.buyer\b|\.buyer = /.test(cut(src, 'CLOUD:CORE')) &&
    !/\b(sale|f\.sale|t)\.buyer\s*=/.test(src));
  ok('aplikace: smazání účtenky a uzavřené akce bere odběratele', src.includes('rfVoidSale(id);\n        buyerDrop([id]);') &&
    src.includes('rfVoidSale(sale.id);\n    buyerDrop([sale.id]);') && /cloudGone\("ah", \[ad\.id\]\);[\s\S]{0,120}buyerDrop\(/.test(src) &&
    src.includes('cloudGone("b", out)'));
  ok('aplikace: synchronizace zná kolekci b (odeslání, příjem, první přihlášení, jiný účet)', (() => {
    const core = cut(src, 'CLOUD:CORE');
    return core.includes('put("b", id, bm[id])') && core.includes('take("b")') && core.includes('if (r.c === "s" || r.c === "b") { return; }') &&
      core.includes('F.buyers = {};') && core.includes('if (r.c === "b") { return Math.min(cap, Math.max(r.v.at || 0, au)); }');
  })());
  ok('aplikace: záloha nese odběratele a obnova je normalizuje', /body: JSON\.stringify\(state, function \(k, v\) \{ return this === state && k === "pass" \? undefined : v; \}\)/.test(src) &&
    src.includes('var next = parseState(raw);'));
  ok('aplikace: ARES jen u koruny, z jediné adresy, odpověď přes aresBuyer', src.includes('var ARES_URL = "https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/";') &&
    src.includes('state.currency !== "CZK"') && src.includes('if (cz) {') && src.includes('var a = j ? aresBuyer(j) : null;') &&
    (src.match(/ares\.gov\.cz/g) || []).length === 1);
  ok('aplikace: PDF účtenky stejnou cestou jako souhrn', src.includes('return buildPdf(jpegs);') && src.includes('rfShareFile(blob, docsFileName(o.no, o.kind, state.lang), "application/pdf"') &&
    /function rcptPdfBlob[\s\S]*?PDF_SANS[\s\S]*?if \(y > LAST\) \{ page\(\); head\(\); \}/.test(src));
  ok('aplikace: slovo faktura jen v české konstantě a názvu souboru', (() => {
    const hits = [];
    src.split('\n').forEach((ln, i) => { if (/faktur/i.test(ln) && !/^\s*\/\//.test(ln)) { hits.push(ln.trim()); } });
    return hits.length === 3 && hits.every((h) => /RCPT_CZ_INV|var pre = kind \? "faktura"/.test(h)) &&
      !/invoice|rechnung|factura|fattura|faktúr|fatura/i.test(cut(src, 'DOCS:CORE') + src.slice(src.indexOf('var DOCS_I18N = {'), src.indexOf('Object.keys(DOCS_I18N)')));
  })());
}

// ---------- texty ----------
{
  const i = src.indexOf('var DOCS_I18N = {'), j = src.indexOf('Object.keys(DOCS_I18N)');
  const L = new Function(src.slice(i, j) + '\nreturn DOCS_I18N;')();
  const langs = ['cs', 'en', 'sk', 'de', 'fr', 'es', 'it', 'pl', 'pt'];
  const keys = Object.keys(L.cs).sort();
  const marks = (s) => (s.match(/\{\d\}/g) || []).sort().join('');
  ok('texty: devět jazyků', same(Object.keys(L).sort(), langs.slice().sort()));
  ok('texty: stejné klíče ve všech jazycích', langs.every((l) => same(Object.keys(L[l]).sort(), keys)));
  ok('texty: stejné zástupné znaky', langs.every((l) => keys.every((k) => marks(L[l][k]) === marks(L.cs[k]))));
  ok('texty: nic prázdného a žádná dlouhá pomlčka', langs.every((l) => keys.every((k) => L[l][k].trim().length >= 3 && !/[—–]/.test(L[l][k]))));
  ok('texty: aplikace používá každý klíč', keys.every((k) => src.includes('"' + k + '"')));
  ok('texty: česky vykání', !/(^|[\s„])(ulož|vyplň|zkus|zkontroluj|načti|zadej)([\s,.!]|$)/i.test(Object.values(L.cs).join(' ')));
  ok('texty: blok Odběratel v každém jazyce', same(langs.map((l) => L[l].buyerHead), ['Odběratel', 'Customer', 'Odberateľ', 'Kunde', 'Client', 'Cliente', 'Cliente', 'Nabywca', 'Cliente']));
  ok('texty: Doklady se v Přehledu zapojí do celého jazyka', langs.every((l) => L[l].docsBtn && L[l].rcPdfBtn && L[l].rcBuyerIs.includes('{0}')));
}

console.log('\n' + oks + ' v pořádku, ' + fails + ' chyb');
process.exit(fails ? 1 : 0);
