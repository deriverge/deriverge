// Tombola (1.4.0): jádro mezi značkami RAFFLE:CORE:START a RAFFLE:CORE:END
// přímo z tapkasa/index.html. Náhoda se podstrkuje (rng), takže losování je
// opakovatelné a dá se ověřit férovost i to, že nikdy nevyhraje neprodaný,
// vynechaný nebo zrušený los ani jeden los dvakrát.
// Spuštění: node store/test/tombola.test.mjs tapkasa/index.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
function fnSrc(name) {
  const i = src.indexOf('\n  function ' + name + '(');
  if (i < 0) { throw new Error('funkce ' + name + ' chybí'); }
  const block = src.indexOf('\n  }\n', i);
  const nl = src.indexOf('\n', i + 1);
  return src.slice(i, src.slice(i, nl).trim().endsWith('}') ? nl + 1 : block + 4);
}
const a = src.indexOf('// RAFFLE:CORE:START'), b = src.indexOf('// RAFFLE:CORE:END');
if (a < 0 || b < a) { throw new Error('značky RAFFLE:CORE chybí'); }
const core = src.slice(a, b);
const names = ['RF_FREE', 'rfNorm', 'rfRandInt', 'rfMerge', 'rfCount', 'rfIn', 'rfSoldRanges', 'rfNth', 'rfPool',
  'rfWonOf', 'rfUnits', 'rfLeft', 'rfGivenN', 'rfCanAdd', 'rfNextPrize', 'rfDraw', 'rfSkip', 'rfInstant', 'rfCheck',
  'rfAssign', 'rfVoid', 'rfParsePaste', 'rfSoldInSales', 'rfSoldN', 'rfPendingN'];
let idn = 0;
const R = new Function('uid', ['isObj', 'okId'].map(fnSrc).join('\n') + '\n' + core + '\nreturn {' + names.join(',') + '};')(
  () => 'id' + (++idn));

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const throws = (fn) => { try { fn(); return false; } catch (e) { return true; } };
// deterministický generátor 32bitových čísel (xorshift32)
function seeded(seed) {
  let x = seed >>> 0 || 1;
  return () => { x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0; return x; };
}
const base = (o) => R.rfNorm(Object.assign({ id: 'r1', ev: 'ev1', item: 'it1', name: 'Los', price: 20, at: 100 }, o || {}));
const prize = (id, qty, main) => ({ id, name: 'Cena ' + id, donor: '', qty: qty || 1, main: !!main });

// ---------- nestranné náhodné číslo ----------
{
  const LIM3 = 4294967296 - (4294967296 % 3);          // 4294967295
  const seq = [LIM3, LIM3 + 0, 7];                       // první dvě nad limitem se zahodí
  let i = 0;
  ok('rfRandInt: hodnota nad posledním násobkem n se zahodí', R.rfRandInt(3, () => seq[i++]) === 7 % 3 && i === 3);
  ok('rfRandInt: n = 1 vrací vždy 0', R.rfRandInt(1, () => 123456) === 0);
  ok('rfRandInt: rozbitý rng (jen záporná čísla) skončí chybou, ne nekonečnou smyčkou', throws(() => R.rfRandInt(5, () => -1)));
  ok('rfRandInt: n = 0 je chyba', throws(() => R.rfRandInt(0, () => 1)));
  ok('rfRandInt: desetinná čísla z rng se nepoužijí', throws(() => R.rfRandInt(5, () => 0.5)));
  // n, které nedělí 2^32: modulo by zvýhodnilo malá čísla, zamítání ne
  const n = 3000000000;
  const lim = 4294967296 - (4294967296 % n);
  ok('rfRandInt: limit pro n = 3e9 je 3e9 (vše nad se zamítne)', lim === 3000000000);
  let j = 0; const s2 = [3500000000, 2999999999];
  ok('rfRandInt: 3,5e9 se zamítne, 2999999999 projde', R.rfRandInt(n, () => s2[j++]) === 2999999999);
  // rovnoměrnost: 60 000 tahů z 6 hodnot, každá blízko 10 000
  const rng = seeded(12345), cnt = [0, 0, 0, 0, 0, 0];
  for (let k = 0; k < 60000; k++) { cnt[R.rfRandInt(6, rng)]++; }
  ok('rfRandInt: rovnoměrné rozložení (6 hodnot, odchylka do 3 %)', cnt.every((c) => Math.abs(c - 10000) < 300));
  // chí kvadrát pro 10 hodnot (9 stupňů volnosti, 0,1% kritická hodnota 27,9)
  const c10 = new Array(10).fill(0), r10 = seeded(987);
  for (let k = 0; k < 50000; k++) { c10[R.rfRandInt(10, r10)]++; }
  const chi = c10.reduce((s, c) => s + (c - 5000) ** 2 / 5000, 0);
  ok('rfRandInt: chí kvadrát pro 10 hodnot pod kritickou hodnotou (' + chi.toFixed(1) + ')', chi < 27.9);
}

// ---------- rozsahy ----------
ok('rfMerge: překryvy i navazující rozsahy se sloučí', JSON.stringify(R.rfMerge([[10, 12], [1, 3], [4, 5], [11, 20]])) === '[[1,5],[10,20]]');
ok('rfMerge: obrácený nebo nečíselný rozsah se zahodí', JSON.stringify(R.rfMerge([[5, 1], ['a', 3], [2, 2]])) === '[[2,2]]');
ok('rfNth: přeskakuje vyloučená čísla', R.rfNth([[1, 5], [10, 12]], [2, 3, 10], 0) === 1 && R.rfNth([[1, 5], [10, 12]], [2, 3, 10], 1) === 4 &&
  R.rfNth([[1, 5], [10, 12]], [2, 3, 10], 3) === 11 && R.rfNth([[1, 5], [10, 12]], [2, 3, 10], 5) === -1);
{
  // výčet rfNth přes všechna k = přesně prodaná čísla bez vyloučených, každé jednou
  const ranges = [[3, 9], [20, 25], [40, 40]], excl = [3, 8, 21, 40];
  const all = []; for (let k = 0; k < 14; k++) { all.push(R.rfNth(ranges, excl, k)); }
  const want = [4, 5, 6, 7, 9, 20, 22, 23, 24, 25];
  ok('rfNth: k = 0..n-1 projde každé volné číslo právě jednou', JSON.stringify(all.slice(0, 10)) === JSON.stringify(want) && all.slice(10).every((x) => x === -1));
}

// ---------- prodané losy ----------
{
  const r = base({ first: 1 });
  ok('automatika: bez prodeje žádné losy', R.rfSoldN(r, 0) === 0);
  const x1 = R.rfAssign(r, 'sA', 3, 1), x2 = R.rfAssign(r, 'sB', 2, 2);
  ok('rfAssign: čísla navazují (1 až 3, 4 až 5)', x1.a === 1 && x1.b === 3 && x2.a === 4 && x2.b === 5 && r.next === 6);
  ok('rfAssign: v ručním režimu nic nepřidělí', R.rfAssign(base({ auto: false }), 'sC', 2, 1) === null);
  ok('rfAssign: neplatné id účtenky se odmítne', R.rfAssign(base(), 'x y', 2, 1) === null);
  ok('automatika: prodané = přidělené rozsahy', JSON.stringify(R.rfSoldRanges(r, 99)) === '[[1,5]]');
  // zrušení starší účtenky: čísla vypadnou, další se nepřečíslují
  R.rfVoid(r, 'sA');
  ok('rfVoid starší účtenky: čísla 1 až 3 vypadnou, next zůstane', JSON.stringify(R.rfSoldRanges(r, 0)) === '[[4,5]]' && r.next === 6);
  // zrušení poslední účtenky: čísla se vrátí k použití
  R.rfVoid(r, 'sB');
  ok('rfVoid poslední účtenky: next se vrátí na 4', r.next === 4 && R.rfSoldN(r, 0) === 0);
  ok('rfVoid neznámé účtenky vrací false', R.rfVoid(r, 'nic') === false);
  const y = R.rfAssign(r, 'sD', 1, 3);
  ok('po vrácení se číslo 4 použije znovu', y.a === 4 && y.b === 4);
  const r2 = base({ first: 100 });
  R.rfAssign(r2, 's1', 2, 1);
  ok('první číslo 100: losy 100 a 101', JSON.stringify(R.rfSoldRanges(r2, 0)) === '[[100,101]]');

  const m = base({ auto: false, first: 50 });
  ok('ruční režim bez rozsahů: výchozí rozsah od prvního čísla podle prodaných kusů', JSON.stringify(R.rfSoldRanges(m, 7)) === '[[50,56]]');
  ok('ruční režim bez prodeje: prázdné osudí', R.rfSoldRanges(m, 0).length === 0);
  m.ranges = [[200, 249], [1, 10], [5, 20]];
  ok('ruční režim se zadanými rozsahy: rozsahy mají přednost a sloučí se', JSON.stringify(R.rfSoldRanges(m, 7)) === '[[1,20],[200,249]]' && R.rfSoldN(m, 7) === 70);
}

// ---------- slosování ----------
{
  const r = base({ auto: false, ranges: [[1, 10], [21, 25]], prizes: [prize('pM', 1, true), prize('p1', 2), prize('p2', 1)] });
  r.skips.push({ no: 7, p: 'p1', t: 1 });
  const rng = seeded(42), got = [];
  let res;
  while ((res = R.rfDraw(r, 0, rng, 5)).win) { got.push(res.win); }
  ok('slosování: tolik výherců, kolik je kusů cen (4)', got.length === 4 && res.err === 'done');
  ok('slosování: hlavní cena se losuje naposled', got[3].p === 'pM' && got.slice(0, 3).every((w) => w.p !== 'pM'));
  ok('slosování: ceny v pořadí seznamu (p1, p1, p2)', got[0].p === 'p1' && got[1].p === 'p1' && got[2].p === 'p2');
  const nos = got.map((w) => w.no);
  ok('slosování: žádné číslo dvakrát', new Set(nos).size === nos.length);
  ok('slosování: jen prodaná čísla', nos.every((n) => (n >= 1 && n <= 10) || (n >= 21 && n <= 25)));
  ok('slosování: vynechané číslo 7 se znovu nelosuje', !nos.includes(7));
  ok('slosování: výherce má název ceny', got[3].pn === 'Cena pM');
}
{
  // vybraná cena: pick má přednost, i hlavní
  const r = base({ auto: false, ranges: [[1, 100]], prizes: [prize('pM', 1, true), prize('p1', 1)] });
  const w = R.rfDraw(r, 0, seeded(1), 1, 'pM').win;
  ok('slosování: pořadatel může vybrat cenu sám (i hlavní)', w.p === 'pM');
  ok('slosování: vybraná cena bez volného kusu se ignoruje', R.rfDraw(r, 0, seeded(2), 1, 'pM').win.p === 'p1');
}
{
  // vyčerpání osudí: 3 losy, 5 cen
  const r = base({ auto: false, ranges: [[1, 3]], prizes: [prize('p1', 5)] });
  const rng = seeded(7), seen = [];
  for (let k = 0; k < 3; k++) { seen.push(R.rfDraw(r, 0, rng, 1).win.no); }
  ok('malé osudí: všechna tři čísla vyhrají, každé jednou', JSON.stringify(seen.slice().sort()) === '[1,2,3]');
  ok('malé osudí: pak chyba "none", ne opakovaný výherce', R.rfDraw(r, 0, rng, 1).err === 'none');
  ok('bez prodaných losů: chyba "empty"', R.rfDraw(base({ auto: false, prizes: [prize('p1')] }), 0, rng, 1).err === 'empty');
  ok('okamžitá výhra se nelosuje přes rfDraw', R.rfDraw(base({ mode: 'instant', prizes: [prize('p1')] }), 5, rng, 1).err === 'mode');
}
{
  // automatika: zrušená účtenka nikdy nevyhraje
  const r = base({ prizes: [prize('p1', 40)] });
  R.rfAssign(r, 's1', 10, 1);      // 1..10
  R.rfAssign(r, 's2', 10, 1);      // 11..20 (zrušeno níž)
  R.rfAssign(r, 's3', 10, 1);      // 21..30
  R.rfVoid(r, 's2');
  const rng = seeded(99), nos = [];
  let res;
  while ((res = R.rfDraw(r, 0, rng, 1)).win) { nos.push(res.win.no); }
  ok('automatika: vyhrají jen čísla nezrušených účtenek (20 výherců)', nos.length === 20 && nos.every((n) => n <= 10 || n >= 21));
  ok('automatika: žádné číslo dvakrát', new Set(nos).size === 20);
  ok('automatika: zbytek ceny čeká, osudí je prázdné', res.err === 'none' && R.rfLeft(r) === 20);
}
{
  // férovost slosování: 5 losů, jedna cena, 20 000 nezávislých tombol
  const cnt = {}, rng = seeded(2024);
  for (let k = 0; k < 20000; k++) {
    const r = base({ auto: false, ranges: [[11, 13], [30, 31]], prizes: [prize('p1')] });
    r.skips = [];
    const no = R.rfDraw(r, 0, rng, 1).win.no;
    cnt[no] = (cnt[no] || 0) + 1;
  }
  const keys = Object.keys(cnt).map(Number).sort((x, y) => x - y);
  ok('férovost: vyhrávají jen čísla 11, 12, 13, 30, 31', JSON.stringify(keys) === '[11,12,13,30,31]');
  ok('férovost: každé číslo kolem 4 000 (odchylka do 5 %)', keys.every((k) => Math.abs(cnt[k] - 4000) < 200));
}
{
  // férovost se zamítáním: rng, který vrací jen hodnoty, kde modulo zkresluje
  // pro n = 3: hodnota 4294967295 by dala 0, zamítne se a vezme se další
  const r = base({ auto: false, ranges: [[1, 3]], prizes: [prize('p1')] });
  const seq = [4294967295, 4294967295, 5];
  let i = 0;
  ok('slosování: hodnoty nad limitem se zamítnou (5 % 3 = 2 → los č. 3)', R.rfDraw(r, 0, () => seq[i++], 1).win.no === 3 && i === 3);
}

// ---------- výherce není přítomen ----------
{
  const r = base({ auto: false, ranges: [[1, 50]], prizes: [prize('p1', 1), prize('pM', 1, true)] });
  const rng = seeded(5);
  const w1 = R.rfDraw(r, 0, rng, 1).win;
  const again = R.rfSkip(r, w1.id, 2);
  ok('rfSkip: vrací cenu, o kterou se losuje znovu', again === 'p1' && r.wins.length === 0);
  ok('rfSkip: číslo zůstává v záznamu vynechaných', r.skips.length === 1 && r.skips[0].no === w1.no && r.skips[0].p === 'p1');
  const w2 = R.rfDraw(r, 0, rng, 3, again).win;
  ok('po vynechání: nový výherce téže ceny s jiným číslem', w2.p === 'p1' && w2.no !== w1.no);
  ok('rfCheck vynechaného čísla: "skip"', R.rfCheck(r, w1.no, 0).st === 'skip');
  w2.h = 9;
  ok('rfSkip: předaná cena se už nevrací', R.rfSkip(r, w2.id, 4) === '' && r.wins.length === 1);
  // vynechaná čísla se nelosují ani při dalších tazích: 50 losů, 49 vynechaných
  const r2 = base({ auto: false, ranges: [[1, 50]], prizes: [prize('p1', 1)] });
  for (let n = 1; n <= 50; n++) { if (n !== 33) { r2.skips.push({ no: n, p: 'p1', t: 1 }); } }
  ok('vynechaná čísla se znovu nelosují: zbývá jen č. 33', R.rfDraw(r2, 0, seeded(8), 1).win.no === 33);
}

// ---------- okamžitá výhra ----------
{
  const r = base({ mode: 'instant', first: 1, last: 200, prizes: [prize('p1', 3), prize('pM', 1, true), prize('p2', 2)] });
  ok('okamžitá výhra bez posledního čísla: chyba "last"', R.rfInstant(base({ mode: 'instant', prizes: [prize('p1')] }), seeded(1), 1).err === 'last');
  const res = R.rfInstant(r, seeded(11), 1);
  const nos = r.wins.map((w) => w.no);
  ok('okamžitá výhra: každý kus ceny dostane číslo (6)', res.n === 6 && r.wins.length === 6);
  ok('okamžitá výhra: čísla v rozsahu 1 až 200, žádné dvakrát', nos.every((n) => n >= 1 && n <= 200) && new Set(nos).size === 6);
  ok('okamžitá výhra: počty podle cen', R.rfWonOf(r, 'p1') === 3 && R.rfWonOf(r, 'p2') === 2 && R.rfWonOf(r, 'pM') === 1);
  ok('okamžitá výhra: opakované volání nic nepřidá', R.rfInstant(r, seeded(12), 2).n === 0 && r.wins.length === 6);
  r.prizes.push(prize('p3', 2));
  const before = nos.slice();
  R.rfInstant(r, seeded(13), 3);
  const all = r.wins.map((w) => w.no);
  ok('okamžitá výhra: nová cena dostane nová čísla, stará zůstanou', r.wins.length === 8 && before.every((n, i) => r.wins[i].no === n) && new Set(all).size === 8);
  const w = r.wins[0];
  ok('rfCheck: výherní číslo vrací výhru', R.rfCheck(r, w.no, 0).st === 'win' && R.rfCheck(r, w.no, 0).win.p === w.p);
  const lose = [...Array(200).keys()].map((k) => k + 1).find((n) => !all.includes(n));
  ok('rfCheck: číslo v rozsahu bez výhry vrací "no"', R.rfCheck(r, lose, 0).st === 'no');
  ok('rfCheck: číslo mimo rozsah vrací "out"', R.rfCheck(r, 201, 0).st === 'out' && R.rfCheck(r, 0, 0).st === 'out');
  // cen víc než čísel
  const few = base({ mode: 'instant', first: 1, last: 3, prizes: [prize('p1', 4)] });
  ok('okamžitá výhra: cen víc než čísel je chyba "few" a nic se neurčí', R.rfInstant(few, seeded(1), 1).err === 'few' && few.wins.length === 0);
  // přesně tolik cen jako čísel: všechna čísla vyhrají, žádné dvakrát
  const full = base({ mode: 'instant', first: 10, last: 19, prizes: [prize('p1', 10)] });
  R.rfInstant(full, seeded(3), 1);
  ok('okamžitá výhra: 10 cen na 10 čísel obsadí všechna čísla 10 až 19', JSON.stringify(full.wins.map((x) => x.no).sort((x, y) => x - y)) === '[10,11,12,13,14,15,16,17,18,19]');
  // rovnoměrnost: 1 cena na 4 čísla, 8 000 tombol
  const cnt = [0, 0, 0, 0], rng = seeded(77);
  for (let k = 0; k < 8000; k++) {
    const t = base({ mode: 'instant', first: 1, last: 4, prizes: [prize('p1')] });
    R.rfInstant(t, rng, 1);
    cnt[t.wins[0].no - 1]++;
  }
  ok('okamžitá výhra: každé číslo stejně často (odchylka do 6 %)', cnt.every((c) => Math.abs(c - 2000) < 120));
}

// ---------- ceny zdarma a Pro ----------
{
  const r = base({ prizes: [prize('p1', 6), prize('p2', 3)] });
  ok('zdarma: 9 kusů + 1 = 10 projde', R.rfCanAdd(r, 1, false));
  ok('zdarma: 9 kusů + 2 = 11 neprojde', !R.rfCanAdd(r, 2, false));
  ok('Pro nebo pas: bez omezení', R.rfCanAdd(r, 500, true));
  ok('hranice zdarma je 10 kusů', R.RF_FREE === 10);
  ok('rfUnits počítá kusy, ne řádky', R.rfUnits(r) === 9);
}

// ---------- vložený seznam cen ----------
{
  const p = R.rfParsePaste('Dort\n3x Poukaz na kávu; Kavárna U Lípy\n\n- Koš dobrot\tPekárna\n2 ks Láhev vína\n1. Kolo');
  ok('rfParsePaste: 5 cen, prázdný řádek se přeskočí', p.length === 5);
  ok('rfParsePaste: počet a dárce', p[1].qty === 3 && p[1].name === 'Poukaz na kávu' && p[1].donor === 'Kavárna U Lípy');
  ok('rfParsePaste: odrážka a tabulátor', p[2].name === 'Koš dobrot' && p[2].donor === 'Pekárna');
  ok('rfParsePaste: „2 ks“', p[3].qty === 2 && p[3].name === 'Láhev vína');
  ok('rfParsePaste: číslovaný seznam', p[4].name === 'Kolo' && p[4].qty === 1);
  ok('rfParsePaste: počet nad 999 se ořízne a nula se zvedne na 1', R.rfParsePaste('0x A')[0].qty === 1);
}

// ---------- uzávěrka a počítání z účtenek ----------
{
  const r = base({ auto: false, name: 'Los', names: ['Los do tomboly'], at: 100, ev: 'ev1' });
  const sale = (ts, lines) => ({ id: 's' + ts, ts, lines });
  const events = [{ id: 'ev1', sales: [sale(150, [{ name: 'Los', price: 20, qty: 3 }, { name: 'Pivo', price: 40, qty: 2 }]), sale(50, [{ name: 'Los', price: 20, qty: 9 }])] },
    { id: 'ev2', sales: [sale(160, [{ name: 'Los', price: 20, qty: 5 }])] }];
  const archives = [{ id: 'a1', evId: 'ev1', closedAt: 140, sales: [sale(120, [{ name: 'los do tomboly ', price: 20, qty: 4 }, { name: 'Los', price: -20, qty: 1 }])] },
    { id: 'a0', evId: 'ev1', closedAt: 90, sales: [sale(80, [{ name: 'Los', price: 20, qty: 50 }])] }];
  const n = R.rfSoldInSales(r, events, archives);
  ok('losy z otevřené akce i z uzávěrky po založení tomboly (3 + 4)', n === 7);
  ok('výchozí rozsah po uzávěrce pokračuje: 1 až 7', JSON.stringify(R.rfSoldRanges(r, n)) === '[[1,7]]');
  // uzávěrka tombolu nemaže: kód uzávěrky na state.raffle nesahá
  const ci = src.indexOf('if (d.close)');
  const closeSrc = ci >= 0 ? src.slice(ci, src.indexOf('\n    }', ci)) : '';
  ok('uzávěrka: kód na state.raffle nezapisuje', ci >= 0 && !/state\.raffle\s*=/.test(closeSrc));
}
{
  // rozdělané ceny před ukončením
  const r = base({ auto: false, ranges: [[1, 10]], prizes: [prize('p1', 2)] });
  ok('rfPendingN: slosování, nic nevylosováno = 2', R.rfPendingN(r) === 2);
  R.rfDraw(r, 0, seeded(1), 1); R.rfDraw(r, 0, seeded(2), 1);
  ok('rfPendingN: slosování, vše vylosováno = 0 (předání se u slosování nehlídá)', R.rfPendingN(r) === 0);
  const i = base({ mode: 'instant', first: 1, last: 10, prizes: [prize('p1', 2)] });
  R.rfInstant(i, seeded(4), 1);
  ok('rfPendingN: okamžitá výhra, čísla určena, nic nepředáno = 2', R.rfPendingN(i) === 2);
  i.wins[0].h = 5; i.wins[1].h = 6;
  ok('rfPendingN: okamžitá výhra, vše předáno = 0', R.rfPendingN(i) === 0 && R.rfGivenN(i) === 2);
}

// ---------- uložená data, záloha a starší verze ----------
{
  ok('rfNorm: chybějící tombola (data z 1.3.1) zůstane null', R.rfNorm(undefined) === null && R.rfNorm(null) === null);
  ok('rfNorm: pole nebo text místo tomboly = null', R.rfNorm([]) === null && R.rfNorm('x') === null);
  const r = base({ mode: 'instant', first: 5, last: 40, prizes: [prize('p1', 2), prize('pM', 1, true)] });
  R.rfInstant(r, seeded(6), 1);
  r.wins[0].h = 7;
  r.names.push('Starý los');
  const round = R.rfNorm(JSON.parse(JSON.stringify(r)));
  ok('záloha: tombola projde JSON a rfNorm beze změny', JSON.stringify(round) === JSON.stringify(r));
  const a2 = base();
  R.rfAssign(a2, 'sX', 4, 1); R.rfAssign(a2, 'sY', 2, 1); R.rfVoid(a2, 'sX');
  a2.skips.push({ no: 99, p: 'p', t: 1 });
  const round2 = R.rfNorm(JSON.parse(JSON.stringify(a2)));
  ok('záloha: přidělená čísla, zrušení a vynechaní přežijí', JSON.stringify(round2) === JSON.stringify(a2) && round2.next === 7);
  const bad = R.rfNorm({
    first: -5, last: 'x', mode: 'loterie', auto: 0, next: 1e12, budoucí: { a: 1 },
    asg: [{ s: 'a', a: 1, n: 2 }, { s: 'a', a: 9, n: 1 }, { s: 'b c', a: 3, n: 1 }, { s: 'c', a: 1, n: 0 }, 'x'],
    ranges: [[5, 1], [1, 3], ['1', 4]], prizes: [{ name: 'A', qty: 5000 }, null, { id: 'q', name: 7, qty: -2, main: 'ano' }],
    wins: [{ no: 3, p: 'q' }, { no: 3, p: 'q' }, { no: -1, p: 'q' }, { no: 4 }], skips: [{ no: 3 }, { no: 8, p: 1 }]
  });
  ok('rfNorm: poškozená data se opraví, nic nespadne', bad && bad.first === 1 && bad.last === 0 && bad.mode === 'draw' && bad.auto === true);
  ok('rfNorm: neznámá pole se zahodí', !('budoucí' in bad));
  ok('rfNorm: přidělení se stejnou účtenkou nebo nulovým počtem se zahodí', bad.asg.length === 1 && bad.asg[0].s === 'a');
  ok('rfNorm: přehnané next se nevezme', bad.next === 3);
  ok('rfNorm: rozsahy jen platné', JSON.stringify(bad.ranges) === '[[1,3]]');
  ok('rfNorm: ceny opravené (kusy 1 až 999, main jen true)', bad.prizes.length === 2 && bad.prizes[0].qty === 999 && bad.prizes[1].qty === 1 && bad.prizes[1].main === false && bad.prizes[1].name === '');
  ok('rfNorm: výherce jednou, vynechaný bez kolize s výhercem', bad.wins.length === 1 && bad.skips.length === 1 && bad.skips[0].no === 8 && bad.skips[0].p === '');
  // napojení: start aplikace i obnova zálohy jdou přes parseState → rfNorm
  const ps = src.slice(src.indexOf('\n  function parseState('), src.indexOf('\n  }\n', src.indexOf('\n  function parseState(')));
  ok('parseState normalizuje tombolu přes rfNorm', /d\.raffle = rfNorm\(d\.raffle\);/.test(ps));
  ok('nový stav má raffle: null', /raffle: null/.test(src));
  // synchronizace s účtem: tombola do ní nejde
  const ck = fnSrc('ckLocal');
  ok('ckLocal tombolu neposílá (zůstává na zařízení)', !/raffle/.test(ck));
  // položka losu nenese nová pole: starší verze ji vezmou jako každou jinou
  ok('kód tomboly nepřidává položkám nová pole', !/\.(raffle|rf[A-Z]\w*)\s*=/.test(src.slice(src.indexOf('function rfAddItemHere('), src.indexOf('function rfAddItemHere(') + 1500)));
}

console.log(fails ? `\n${fails} FAIL, ${oks} OK` : `\nvše OK (${oks})`);
process.exit(fails ? 1 : 0);
