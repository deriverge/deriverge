// Vlastní číslo provozovny pro akci (1.5.1): jádro mezi značkami
// EETU:CORE:START a EETU:CORE:END přímo z tapkasa/index.html. Ověřuje, že
// tržba dostane číslo provozovny své akce, akce bez vlastního čísla společné
// a storno číslo původní tržby. Druhá část hlídá, že na jádro navazují
// všechna místa, která číslo provozovny do zprávy pro EET dávají.
// Spuštění: node store/test/eet-units.test.mjs tapkasa/index.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
const a = src.indexOf('// EETU:CORE:START'), b = src.indexOf('// EETU:CORE:END');
if (a < 0 || b < a) { throw new Error('značky EETU:CORE chybí'); }
const names = ['EET_UNIT_RE', 'EET_UNITS_MAX', 'eetUnitsNorm', 'eetUnitPick', 'eetUnitOfSale'];
const U = new Function(src.slice(a, b) + '\nreturn {' + names.join(',') + '};')();

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const same = (x, y) => JSON.stringify(x) === JSON.stringify(y);

// ---------- normalizace mapy ----------
ok('norm: prázdná nebo poškozená hodnota dá prázdnou mapu', same(U.eetUnitsNorm(undefined), {}) && same(U.eetUnitsNorm(null), {}) &&
  same(U.eetUnitsNorm('x'), {}) && same(U.eetUnitsNorm([['a', '5']]), {}) && same(U.eetUnitsNorm(7), {}));
ok('norm: platné záznamy zůstanou', same(U.eetUnitsNorm({ ev1: '303', 'ev-2_b': '11' }), { ev1: '303', 'ev-2_b': '11' }));
ok('norm: číslo musí projít maskou XSD (jen číslice, bez nuly na začátku, nejvýš devět)',
  same(U.eetUnitsNorm({ a: '0', b: '012', c: '1234567890', d: '12a', e: 303, f: '', g: ' 5', h: '999999999' }), { h: '999999999' }));
ok('norm: klíč musí vypadat jako id akce', same(U.eetUnitsNorm({ 'a b': '5', '': '5', '<x>': '5', ok_1: '5' }), { ok_1: '5' }));
{
  const big = {};
  for (let i = 0; i < U.EET_UNITS_MAX + 50; i++) { big['e' + i] = String(i + 1); }
  const cut = U.eetUnitsNorm(big);
  ok('norm: strop počtu záznamů', Object.keys(cut).length === U.EET_UNITS_MAX);
  ok('norm: přes strop zůstávají naposledy přidané akce', cut['e' + (U.EET_UNITS_MAX + 49)] !== undefined && cut.e0 === undefined);
}
{
  const inp = { a: '5' }, out = U.eetUnitsNorm(inp);
  out.a = '6';
  ok('norm: vrací novou mapu, vstup nemění', inp.a === '5');
}

// ---------- výběr čísla ----------
ok('pick: akce s vlastním číslem', U.eetUnitPick({ sklad: '303', stanek: '304' }, '300', 'stanek') === '304');
ok('pick: akce bez vlastního čísla bere společné', U.eetUnitPick({ sklad: '303' }, '300', 'trh') === '300');
ok('pick: bez mapy bere společné', U.eetUnitPick(undefined, '300', 'trh') === '300' && U.eetUnitPick(null, '300', 'trh') === '300');
ok('pick: prázdné společné číslo dá prázdný řetězec', U.eetUnitPick({}, '', 'trh') === '' && U.eetUnitPick({}, undefined, 'trh') === '');
ok('pick: jen vlastní číslo (společné prázdné) pozná, že akce vlastní číslo má', U.eetUnitPick({ sklad: '303' }, '', 'sklad') === '303' &&
  U.eetUnitPick({ sklad: '303' }, '', 'stanek') === '');
ok('pick: zděděné vlastnosti objektu se nepočítají', U.eetUnitPick({}, '300', 'constructor') === '300' &&
  U.eetUnitPick({}, '300', 'toString') === '300' && U.eetUnitPick({}, '300', '__proto__') === '300');
ok('pick: poškozený záznam v mapě se nepoužije', U.eetUnitPick({ sklad: '03' }, '300', 'sklad') === '300' &&
  U.eetUnitPick({ sklad: 303 }, '300', 'sklad') === '300');
ok('pick: id akce musí být řetězec', U.eetUnitPick({ 1: '303' }, '300', 1) === '300');

// ---------- storno ----------
{
  const recs = [
    { sid: 's1', k: 's', u: '303' },
    { sid: 's2', k: 's', u: '304' },
    { sid: 's1', k: 'x', u: '999' },
    { sid: 's3', k: 's', u: '303' },
    { sid: 's3', k: 's', u: '305' }
  ];
  ok('storno: číslo původní tržby', U.eetUnitOfSale(recs, 's2') === '304');
  ok('storno: záznam storna se jako původní tržba nepočítá', U.eetUnitOfSale(recs, 's1') === '303');
  ok('storno: víc záznamů účtu, platí nejnovější', U.eetUnitOfSale(recs, 's3') === '305');
  ok('storno: neznámý účet', U.eetUnitOfSale(recs, 's9') === '' && U.eetUnitOfSale([], 's1') === '');
  ok('storno: prázdné id účtu nic nenajde', U.eetUnitOfSale([{ sid: '', k: 's', u: '303' }], '') === '');
}

// ---------- napojení v aplikaci ----------
ok('aplikace: stav EET mapu nese a normalizuje', /units: \{\}/.test(src) && src.includes('o.units = eetUnitsNorm(e.units);'));
ok('aplikace: nový záznam bere číslo aktivní akce', src.includes('u: unit || eetUnitNow()'));
ok('aplikace: ověřovací zpráva bere číslo aktivní akce', src.includes('id_jednotky: eetUnitNow()'));
ok('aplikace: žádná zpráva nebere společné číslo napřímo', !/id_jednotky: e\.unit\b/.test(src) && !/\bu: e\.unit\b/.test(src));
ok('aplikace: tlačítka jsou v seznamu klikatelných prvků', ['eetev', 'eetevsave', 'eetevclear'].every((k) => src.includes('[data-' + k + ']') && src.includes('data-' + k + '="1"')));
ok('aplikace: storno hledá číslo původní tržby ve frontě i v protokolu',
  src.includes('eetUnitOfSale(e.q, sale.id) || eetUnitOfSale(e.log, sale.id)'));
{
  // texty ve všech devíti jazycích, se stejnými zástupnými znaky jako čeština
  const i = src.indexOf('var EETU_I18N = {'), j = src.indexOf('Object.keys(EETU_I18N)');
  const L = new Function(src.slice(i, j) + '\nreturn EETU_I18N;')();
  const langs = ['cs', 'en', 'sk', 'de', 'fr', 'es', 'it', 'pl', 'pt'];
  const keys = Object.keys(L.cs).sort();
  const marks = (s) => (s.match(/\{\d\}/g) || []).sort().join('');
  ok('texty: devět jazyků', same(Object.keys(L).sort(), langs.slice().sort()));
  ok('texty: stejné klíče ve všech jazycích', langs.every((l) => same(Object.keys(L[l]).sort(), keys)));
  ok('texty: stejné zástupné znaky', langs.every((l) => keys.every((k) => marks(L[l][k]) === marks(L.cs[k]))));
  ok('texty: nic prázdného a žádná dlouhá pomlčka', langs.every((l) => keys.every((k) => L[l][k].trim().length > 3 && !/[—–]/.test(L[l][k]))));
  ok('texty: aplikace používá každý klíč', keys.every((k) => src.includes('"' + k + '"')));
}

console.log(`\n${oks} v pořádku, ${fails} selhalo`);
process.exit(fails ? 1 : 0);
