// Denní provoz (1.5.0): jádro mezi značkami DAY:CORE:START a DAY:CORE:END
// přímo z tapkasa/index.html. Ověřuje rozdělení účtenek po dnech (uzávěrka
// až po čtvrté ranní), období Přehledu, souhrn s rozpisem daně a tabulku
// pro účetní.
// Spuštění: node store/test/daily.test.mjs tapkasa/index.html
import fs from 'node:fs';
process.env.TZ = 'Europe/Prague';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
const a = src.indexOf('// DAY:CORE:START'), b = src.indexOf('// DAY:CORE:END');
if (a < 0 || b < a) { throw new Error('značky DAY:CORE chybí'); }
const names = ['DAY_CUT_H', 'dayKeyOf', 'bizDayOf', 'dayDate', 'bizDayStart', 'dayGroups', 'daySplit', 'perRange', 'perRateKey', 'perVat', 'perStats',
  'perMonths', 'perCsv'];
const D = new Function(src.slice(a, b) + '\nreturn {' + names.join(',') + '};')();

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const at = (y, m, d, h = 12, mi = 0) => new Date(y, m - 1, d, h, mi).getTime();
const sale = (ts, total, method, lines, extra) => Object.assign({ id: 's' + ts, ts, total, method: method || 'cash',
  lines: lines || [{ name: 'Káva', price: total, qty: 1 }] }, extra || {});

// ---------- dny ----------
ok('dayKeyOf: kalendářní den v místním čase', D.dayKeyOf(at(2026, 12, 7, 0, 5)) === '2026-12-07' && D.dayKeyOf(at(2026, 12, 7, 23, 59)) === '2026-12-07');
ok('bizDayOf: do čtyř do rána patří účtenka k předchozímu dni', D.bizDayOf(at(2026, 12, 8, 3, 59)) === '2026-12-07' &&
  D.bizDayOf(at(2026, 12, 8, 4, 0)) === '2026-12-08');
ok('bizDayOf: přelom roku', D.bizDayOf(at(2027, 1, 1, 1, 30)) === '2026-12-31');
ok('dayDate: zpět na datum', D.dayDate('2027-01-05').getDate() === 5 && D.dayDate('2027-01-05').getMonth() === 0);
{
  // přechod na letní čas (29. 3. 2026, 2:00 → 3:00) nesmí den posunout
  ok('bizDayOf: noc změny času', D.bizDayOf(at(2026, 3, 29, 3, 30)) === '2026-03-28' && D.bizDayOf(at(2026, 3, 29, 5, 0)) === '2026-03-29');
  // hranice zůstává ve čtyři místního času i v den změny (dřív se posunula na pátou, na podzim na třetí)
  ok('bizDayOf: letní čas, 4:30 už je nový den', D.bizDayOf(at(2026, 3, 29, 4, 30)) === '2026-03-29');
  ok('bizDayOf: zimní čas, 3:30 je ještě včerejšek', D.bizDayOf(at(2026, 10, 25, 3, 30)) === '2026-10-24' &&
    D.bizDayOf(at(2026, 10, 25, 4, 0)) === '2026-10-25');
}
{
  ok('bizDayStart: ráno je to dnešní čtvrtá', D.bizDayStart(at(2026, 12, 8, 9, 0)) === at(2026, 12, 8, 4, 0));
  ok('bizDayStart: po půlnoci ještě včerejší čtvrtá', D.bizDayStart(at(2026, 12, 8, 3, 0)) === at(2026, 12, 7, 4, 0));
  ok('bizDayStart: v den změny času', D.bizDayStart(at(2026, 3, 29, 12, 0)) === at(2026, 3, 29, 4, 0) &&
    D.bizDayStart(at(2026, 10, 25, 12, 0)) === at(2026, 10, 25, 4, 0));
  // hranice, kterou uzávěrka dne posílá spárovanému zařízení, musí dělit
  // účtenky stejně jako daySplit: nic dnešního pod ní, nic staršího nad ní
  const now = at(2026, 12, 8, 9, 0), cut = D.bizDayStart(now) - 1;
  const probe = [at(2026, 12, 7, 8), at(2026, 12, 7, 23, 59), at(2026, 12, 8, 0, 30), at(2026, 12, 8, 3, 59),
    at(2026, 12, 8, 4, 0), at(2026, 12, 8, 8, 59), at(2026, 12, 6, 12)].map((t) => sale(t, 10));
  const sp = D.daySplit(probe, now);
  ok('bizDayStart: hranice pro protějšek sedí s daySplit', probe.every((x) => (x.ts <= cut) === (sp.keep.indexOf(x) < 0)));
  const g = D.dayGroups(probe);
  ok('dayGroups: po obchodních dnech, seřazené', g.keys.join() === '2026-12-06,2026-12-07,2026-12-08' &&
    g.by['2026-12-07'].length === 4 && g.by['2026-12-08'].length === 2 && g.by['2026-12-06'].length === 1);
  ok('dayGroups: účtenka bez času nespadne', D.dayGroups([{ id: 'x' }]).keys.length === 1);
}

// ---------- uzávěrka po dnech ----------
{
  const s1 = sale(at(2026, 12, 5, 10), 60), s2 = sale(at(2026, 12, 5, 17), 80), s3 = sale(at(2026, 12, 6, 9), 55),
    s4 = sale(at(2026, 12, 7, 8), 70), late = sale(at(2026, 12, 7, 1, 15), 90);
  const sp = D.daySplit([s1, s2, s3, late, s4], at(2026, 12, 7, 8, 30));
  ok('daySplit: dnešní účtenky zůstávají', sp.keep.length === 1 && sp.keep[0] === s4);
  ok('daySplit: starší po dnech, seřazené', sp.keys.join() === '2026-12-05,2026-12-06' && sp.past['2026-12-05'].length === 2);
  ok('daySplit: účtenka po půlnoci patří k včerejšímu večeru', sp.past['2026-12-06'].length === 2 && sp.past['2026-12-06'][1] === late);
  const night = D.daySplit([s4, sale(at(2026, 12, 7, 23, 50), 40)], at(2026, 12, 8, 0, 30));
  ok('daySplit: půl hodiny po půlnoci se ještě neuzavírá', night.keys.length === 0 && night.keep.length === 2);
  const morning = D.daySplit([s4], at(2026, 12, 8, 4, 1));
  ok('daySplit: po čtvrté ranní je včerejšek k uzavření', morning.keys.join() === '2026-12-07' && morning.keep.length === 0);
  const broken = D.daySplit([{ id: 'x' }, s4], at(2026, 12, 7, 9));
  ok('daySplit: účtenka bez času nespadne a jde mezi staré', broken.keys.length === 1 && broken.keep.length === 1);
  const future = D.daySplit([sale(at(2026, 12, 9, 9), 10)], at(2026, 12, 7, 9));
  ok('daySplit: účtenka s časem v budoucnu (posunuté hodiny) zůstává', future.keep.length === 1 && future.keys.length === 0);
}

// ---------- období ----------
{
  const now = at(2026, 12, 9, 15);            // středa
  const w = D.perRange('w', 0, now, 1);
  ok('perRange: týden od pondělí do neděle', D.dayKeyOf(w.from) === '2026-12-07' && D.dayKeyOf(w.to) === '2026-12-13');
  const wUs = D.perRange('w', 0, now, 0);
  ok('perRange: týden od neděle', D.dayKeyOf(wUs.from) === '2026-12-06' && D.dayKeyOf(wUs.to) === '2026-12-12');
  const wPrev = D.perRange('w', -1, now, 1);
  ok('perRange: předchozí týden', D.dayKeyOf(wPrev.from) === '2026-11-30' && D.dayKeyOf(wPrev.to) === '2026-12-06');
  const m = D.perRange('m', 0, now);
  ok('perRange: měsíc', D.dayKeyOf(m.from) === '2026-12-01' && D.dayKeyOf(m.to) === '2026-12-31');
  const mNext = D.perRange('m', 1, now);
  ok('perRange: další měsíc přes přelom roku', D.dayKeyOf(mNext.from) === '2027-01-01' && D.dayKeyOf(mNext.to) === '2027-01-31');
  const feb = D.perRange('m', -10, now);
  ok('perRange: únor má 28 dní', D.dayKeyOf(feb.from) === '2026-02-01' && D.dayKeyOf(feb.to) === '2026-02-28');
  const y = D.perRange('y', 0, now);
  ok('perRange: rok', D.dayKeyOf(y.from) === '2026-01-01' && D.dayKeyOf(y.to) === '2026-12-31');
  ok('perRange: konec období je poslední milisekunda dne', new Date(m.to).getHours() === 23 && new Date(m.to).getMilliseconds() === 999);
  const sun = D.perRange('w', 0, at(2026, 12, 13, 10), 1);   // neděle patří k týdnu, který končí
  ok('perRange: neděle patří do týdne od pondělí', D.dayKeyOf(sun.from) === '2026-12-07');
}

// ---------- souhrn ----------
const rd = (n) => Math.round(n * 100) / 100;
{
  const menu = [{ name: 'Káva', price: 60, vat: 21 }, { name: 'Koláč', price: 45, vat: 12 }];
  const open = [
    sale(at(2026, 12, 7, 9), 165, 'cash', [{ name: 'Káva', price: 60, qty: 2, vat: '21' }, { name: 'Koláč', price: 45, qty: 1, vat: '12' }], { eet: '5' }),
    sale(at(2026, 12, 7, 10), 60, 'card', [{ name: 'Káva', price: 60, qty: 1 }], { tip: 10, eet: '6' }),
    sale(at(2026, 12, 8, 9), 45, 'qr', [{ name: 'Koláč', price: 45, qty: 1, vat: '12' }])
  ];
  const archived = [
    sale(at(2026, 12, 1, 9), 120, 'cash', [{ name: 'Káva', price: 60, qty: 2, vat: '21' }]),
    sale(at(2026, 11, 30, 9), 60, 'cash', [{ name: 'Káva', price: 60, qty: 1, vat: '21' }])
  ];
  const srcs = [{ sales: open, items: menu }, { sales: archived, items: menu }];
  const r = D.perRange('m', 0, at(2026, 12, 9));
  const st = D.perStats(srcs, r.from, r.to, true, rd, rd);
  ok('perStats: tržba, účtenky a způsoby platby za měsíc', st.total === 390 && st.bills === 4 && st.cash === 285 && st.card === 60 && st.qr === 45 && st.qrOn);
  ok('perStats: listopadová účtenka do prosince nepatří', st.days.length === 3 && st.days[0].key === '2026-12-01');
  ok('perStats: dny seřazené, se součty', st.days[1].key === '2026-12-07' && st.days[1].total === 225 && st.days[1].bills === 2 &&
    st.days[1].cash === 165 && st.days[1].card === 60);
  ok('perStats: spropitné mimo tržbu', st.tip === 10 && st.tipCard === 10 && st.days[1].tip === 10);
  ok('perStats: počet účtenek v EET', st.eet === 2 && st.days[1].eet === 2 && st.days[2].eet === 0);
  ok('perStats: sazba z menu, když ji řádek nenese', st.days[1].gross['21'] === 180 && st.days[1].gross['12'] === 45);
  const v21 = st.vatRows.find((v) => v.rate === 21), v12 = st.vatRows.find((v) => v.rate === 12);
  ok('perStats: rozpis daně z úhrnu za období', v21 && v21.gross === 300 && v21.base === rd(300 / 1.21) && v21.tax === rd(300 - rd(300 / 1.21)) &&
    v12 && v12.gross === 90 && v12.base === rd(90 / 1.12));
  ok('perStats: základ a daň dají dohromady tržbu', rd(st.vatBase + st.vatTax) === st.total);
  ok('perStats: prodané kusy a položky podle tržby', st.pieces === 7 && st.items[0].name === 'Káva' && st.items[0].qty === 5 && st.items[0].sum === 300);
  ok('perStats: sazby od nejvyšší', st.rates.join() === '21,12' && st.noRate === false);

  const non = D.perStats(srcs, r.from, r.to, false, rd, rd);
  ok('perStats: neplátce nemá rozpis daně', non.vatRows.length === 0 && non.rates.length === 0 && non.total === 390);

  const all = D.perStats(srcs, at(2026, 1, 1, 0), at(2026, 12, 31, 23, 59), true, rd, rd);
  const months = D.perMonths(all.days);
  ok('perMonths: součty po měsících', months.length === 2 && months[0].key === '2026-11' && months[0].total === 60 &&
    months[1].key === '2026-12' && months[1].total === 390 && months[1].days === 3 && months[1].bills === 4);
}
{
  // vratná záloha, vrácení a položka bez sazby
  const s = [sale(at(2026, 12, 7, 9), 110, 'cash', [{ name: 'Svařák', price: 60, qty: 1, vat: '21' }, { name: 'Hrnek', price: 50, qty: 1, dep: 1 }]),
    sale(at(2026, 12, 7, 11), -50, 'cash', [{ name: 'Vrácení hrnku', price: -50, qty: 1 }])];
  const st = D.perStats([{ sales: s, items: [] }], at(2026, 12, 7, 0), at(2026, 12, 7, 23, 59), true, rd, rd);
  ok('perStats: zálohy a vrácení zvlášť, kusy jen zboží', st.depIn === 50 && st.depOut === 50 && st.pieces === 1 && st.total === 60);
  ok('perStats: položky bez sazby jdou do základu celé', st.noRate === true && rd(st.vatBase + st.vatTax) === 60);
}
{
  // daň připočtená při placení (USA): účtenka nese sazbu, základ i daň
  const s = [sale(at(2026, 7, 4, 12), 10, 'card', [{ name: 'Lemonade', price: 5, qty: 2 }], { tax: 0.89, taxRate: 8.875, taxBase: 10 })];
  const st = D.perStats([{ sales: s }], at(2026, 7, 4, 0), at(2026, 7, 4, 23, 59), false, rd, rd);
  ok('perStats: připočtená daň má vlastní řádek', st.addedTax === true && st.vatRows.length === 1 && st.vatRows[0].rate === 8.875 &&
    st.vatRows[0].base === 10 && st.vatRows[0].tax === 0.89 && st.days[0].tax === 0.89);
}
{
  // stará uzávěrka bez účtenek se počítá dnem uzavření
  const arch = { closedAt: at(2026, 12, 3, 20), count: 12, total: 900, cash: 500, card: 400,
    items: [{ name: 'Káva', price: 60, qty: 15, sum: 900, vat: '21' }] };
  const st = D.perStats([{ arch }], at(2026, 12, 1, 0), at(2026, 12, 31, 23, 59), true, rd, rd);
  ok('perStats: stará uzávěrka bez účtenek', st.total === 900 && st.bills === 12 && st.days[0].key === '2026-12-03' && st.cash === 500 &&
    st.card === 400 && st.vatRows[0].gross === 900);
  const out = D.perStats([{ arch }], at(2026, 11, 1, 0), at(2026, 11, 30, 23, 59), true, rd, rd);
  ok('perStats: mimo období nic', out.bills === 0 && out.days.length === 0);
}
{
  // poškozená data nesmí souhrn shodit
  const st = D.perStats([null, { sales: [null, { ts: at(2026, 12, 7) }, sale(at(2026, 12, 7), 30)] }, { sales: 'x' }],
    at(2026, 12, 7, 0), at(2026, 12, 7, 23, 59), false, rd, rd);
  ok('perStats: poškozené účtenky se přeskočí', st.bills === 1 && st.total === 30);
}

// ---------- CSV ----------
{
  const L = { date: 'Datum', bills: 'Účtenek', total: 'Tržba', cash: 'Hotově', card: 'Kartou', qr: 'QR', tip: 'Spropitné', rnd: 'Zaokrouhlení',
    gross: 'Tržby {0} % s DPH', noVat: 'Bez DPH', tax: 'Daň', eet: 'V EET', sum: 'Celkem', vatHead: 'Sazba', vatGross: 'S daní', vatBase: 'Základ', vatTax: 'DPH' };
  const menu = [{ name: 'Káva', price: 60, vat: 21 }];
  const s = [sale(at(2026, 12, 7, 9), 120.5, 'cash', [{ name: 'Káva', price: 60.25, qty: 2, vat: '21' }], { eet: '1' }),
    sale(at(2026, 12, 8, 9), 45, 'card', [{ name: 'Koláč; "domácí"', price: 45, qty: 1, vat: '12' }])];
  const st = D.perStats([{ sales: s, items: menu }], at(2026, 12, 1, 0), at(2026, 12, 31, 23, 59), true, rd, rd);
  const csv = D.perCsv(st, L, ';', true).split('\r\n');
  ok('perCsv: hlavička se sazbami od nejvyšší', csv[0] === 'Datum;Účtenek;Tržba;Hotově;Kartou;Tržby 21 % s DPH;Tržby 12 % s DPH;V EET');
  ok('perCsv: řádek dne s desetinnou čárkou', csv[1] === '2026-12-07;1;120,50;120,50;0,00;120,50;0,00;1');
  ok('perCsv: součtový řádek', csv[3] === 'Celkem;2;165,50;120,50;45,00;120,50;45,00;1');
  ok('perCsv: rozpis daně pod tabulkou', csv[4] === '' && csv[5] === 'Sazba;S daní;Základ;DPH' && csv[6].startsWith('12 %;45,00;') && csv[7].startsWith('21 %;120,50;'));
  const en = D.perCsv(st, L, ',', false).split('\r\n');
  ok('perCsv: anglická varianta s tečkou a čárkou jako oddělovačem', en[1] === '2026-12-07,1,120.50,120.50,0.00,120.50,0.00,1');
  const L2 = Object.assign({}, L, { date: 'Datum; den' });
  ok('perCsv: text s oddělovačem jde do uvozovek', D.perCsv(st, L2, ';', true).startsWith('"Datum; den";'));
  const plain = D.perStats([{ sales: s, items: menu }], at(2026, 12, 1, 0), at(2026, 12, 31, 23, 59), false, rd, rd);
  const p = D.perCsv(plain, L, ';', true).split('\r\n');
  ok('perCsv: neplátce bez sloupců daně a bez rozpisu', p[0] === 'Datum;Účtenek;Tržba;Hotově;Kartou;V EET' && p.length === 5);
}

console.log('\n' + oks + ' v pořádku, ' + fails + ' chyb');
process.exit(fails ? 1 : 0);
