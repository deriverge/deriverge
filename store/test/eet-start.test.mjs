// Začátek evidence tržeb 1. 1. 2027 (1.6.0): jádro mezi značkami
// EETS:CORE:START a EETS:CORE:END přímo z tapkasa/index.html. Ověřuje, že
// s ostrým certifikátem před začátkem evidence žádný záznam nevznikne,
// zkušební certifikát eviduje hned a záznamy, které stihla zapsat verze
// 1.5.0, se při načtení zahodí i se značkou na účtu. Druhá část hlídá
// napojení v aplikaci a texty.
// Spuštění: node store/test/eet-start.test.mjs tapkasa/index.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
const a = src.indexOf('// EETS:CORE:START'), b = src.indexOf('// EETS:CORE:END');
if (a < 0 || b < a) { throw new Error('značky EETS:CORE chybí'); }
const names = ['EET_START', 'eetLive', 'eetEarly', 'eetUnmarkEarly'];
const S = new Function(src.slice(a, b) + '\nreturn {' + names.join(',') + '};')();

let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const same = (x, y) => JSON.stringify(x) === JSON.stringify(y);

// ---------- okamžik začátku ----------
ok('začátek: 1. 1. 2027 0:00 v Praze je 31. 12. 2026 23:00 UTC', new Date(S.EET_START).toISOString() === '2026-12-31T23:00:00.000Z');
ok('začátek: pražský čas toho okamžiku je půlnoc 1. ledna',
  new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Prague', dateStyle: 'short', timeStyle: 'medium' }).format(new Date(S.EET_START)) === '2027-01-01 00:00:00' &&
  new Intl.DateTimeFormat('sv-SE', { timeZone: 'Europe/Prague', dateStyle: 'short', timeStyle: 'medium' }).format(new Date(S.EET_START - 1000)) === '2026-12-31 23:59:59');

// ---------- smí tržba do evidence? ----------
const dec = Date.UTC(2026, 11, 7, 20, 0, 0), eve = S.EET_START - 1, jan = S.EET_START, feb = Date.UTC(2027, 1, 1, 9, 0, 0);
ok('ostrý certifikát: prosinec 2026 se neeviduje', S.eetLive(false, dec) === false);
ok('ostrý certifikát: vteřinu před půlnocí ještě ne', S.eetLive(false, eve) === false);
ok('ostrý certifikát: od půlnoci 1. 1. 2027 ano', S.eetLive(false, jan) === true && S.eetLive(false, feb) === true);
ok('zkušební certifikát: eviduje hned', S.eetLive(true, dec) === true && S.eetLive(true, eve) === true);
ok('pravda musí být skutečné true (poškozený stav se nebere jako zkušební)', S.eetLive(1, dec) === false && S.eetLive('true', dec) === false && S.eetLive(undefined, dec) === false);
ok('chybějící nebo nečíselný čas se neeviduje', S.eetLive(false, undefined) === false && S.eetLive(false, '2027-02-01') === false && S.eetLive(false, NaN) === false);

// ---------- předčasné záznamy z 1.5.0 ----------
const rec = (env, d, sid) => ({ env, d, sid: sid || 's1', k: 's' });
ok('předčasný: ostrý záznam z prosince 2026', S.eetEarly(rec('prod', '2026-12-07T21:07:52+01:00')) === true);
ok('předčasný: 31. 12. 2026 23:59:59 pražského času', S.eetEarly(rec('prod', '2026-12-31T23:59:59+01:00')) === true);
ok('včasný: 1. 1. 2027 00:00:00 pražského času', S.eetEarly(rec('prod', '2027-01-01T00:00:00+01:00')) === false);
ok('včasný: stejný okamžik zapsaný v UTC', S.eetEarly(rec('prod', '2026-12-31T23:00:00Z')) === false);
ok('zkušební záznam se nikdy nezahazuje', S.eetEarly(rec('test', '2026-12-07T21:07:52+01:00')) === false);
ok('nečitelný čas se nezahazuje (rozhodne maska XSD jinde)', S.eetEarly(rec('prod', 'včera')) === false && S.eetEarly(rec('prod', 5)) === false);
ok('prázdný vstup', S.eetEarly(null) === false && S.eetEarly(undefined) === false && S.eetEarly({}) === false);

// ---------- značky na účtech ----------
{
  const q = [rec('prod', '2026-12-07T21:07:52+01:00', 'a'), rec('prod', '2027-01-02T10:00:00+01:00', 'b'),
             rec('test', '2026-12-07T21:07:52+01:00', 'c'), rec('prod', '2026-12-20T10:00:00+01:00', 'd')];
  const open = [{ id: 'a', eet: '1' }, { id: 'b', eet: '2' }, { id: 'x' }];
  const parked = [{ id: 'c', eet: '3' }];
  const arch = [{ id: 'd', eet: '4' }, null, { id: 'e', eet: '5' }];
  const n = S.eetUnmarkEarly(q, [open, parked, undefined, arch]);
  ok('značky: odznačí se jen účty s předčasným ostrým záznamem', n === 2 &&
    same(open, [{ id: 'a' }, { id: 'b', eet: '2' }, { id: 'x' }]) && same(parked, [{ id: 'c', eet: '3' }]) &&
    same(arch, [{ id: 'd' }, null, { id: 'e', eet: '5' }]));
  ok('značky: bez předčasných záznamů se nic nemění', S.eetUnmarkEarly([rec('prod', '2027-03-01T10:00:00+01:00', 'a')], [[{ id: 'a', eet: '1' }]]) === 0);
  ok('značky: poškozený vstup nespadne', S.eetUnmarkEarly(undefined, undefined) === 0 && S.eetUnmarkEarly('x', 5) === 0 &&
    S.eetUnmarkEarly([rec('prod', '2026-12-07T21:07:52+01:00', 'a')], 'x') === 0);
  const proto = [{ id: 'constructor', eet: '1' }, { id: 'toString', eet: '1' }];
  ok('značky: zděděné vlastnosti objektu se nepletou', S.eetUnmarkEarly([rec('prod', '2026-12-07T21:07:52+01:00', 'a')], [proto]) === 0 &&
    proto[0].eet === '1');
  ok('značky: záznam bez id účtu nic neodznačí', S.eetUnmarkEarly([{ env: 'prod', d: '2026-12-07T21:07:52+01:00', sid: '' }], [[{ id: '', eet: '1' }]]) === 0);
}

// ---------- napojení v aplikaci ----------
ok('aplikace: nová tržba se ptá pojistky', src.includes('if (!eetLive(state.eet.cert.test, sale.ts)) { return; }'));
{
  const i = src.indexOf('function eetSale(sale)'), j = src.indexOf('eetNewRec(sale.id', i), g = src.indexOf('eetLive(', i);
  ok('aplikace: pojistka je před vznikem záznamu', i > 0 && g > i && g < j);
}
ok('aplikace: načtení stavu předčasné záznamy zahodí', src.includes('.filter(eetRecOk).filter(function (r) { return !eetEarly(r); })'));
{
  const i = src.indexOf('eetUnmarkEarly(d.eet.q'), j = src.indexOf('d.eet = normEet(d.eet);');
  ok('aplikace: značky se odstraní dřív, než se fronta normalizuje', i > 0 && j > i);
}
ok('aplikace: ověření spojení před začátkem neposílá a říká proč', src.includes('if (!eetLive(e.cert.test, Date.now())) { eetNote = T("eetNotYet"); render(); return; }'));
ok('aplikace: Menu říká, že se čeká na začátek', src.includes('rows.push(\'<span class="w">\' + esc(T("eetWaitsStart")) + "</span>")'));
ok('aplikace: věta „odešle se hned“ se před začátkem neukazuje', src.includes('(live ? \'<p class="hint" style="text-align:left;padding-top:0">\' + esc(T("eetOnHint")) + "</p>" : "")'));
ok('aplikace: storno vzniká jen u evidované tržby', /function eetStorno\(sale\) \{\s*if \(!sale \|\| !sale\.eet/.test(src));

// ---------- texty ----------
{
  const i = src.indexOf('var EETS_I18N = {'), j = src.indexOf('Object.keys(EETS_I18N)');
  const L = new Function(src.slice(i, j) + '\nreturn EETS_I18N;')();
  const langs = ['cs', 'en', 'sk', 'de', 'fr', 'es', 'it', 'pl', 'pt'];
  const keys = Object.keys(L.cs).sort();
  ok('texty: devět jazyků', same(Object.keys(L).sort(), langs.slice().sort()));
  ok('texty: stejné klíče ve všech jazycích', langs.every((l) => same(Object.keys(L[l]).sort(), keys)));
  ok('texty: nic prázdného, žádná dlouhá pomlčka, všude rok 2027', langs.every((l) => keys.every((k) => L[l][k].trim().length > 20 && !/[—–]/.test(L[l][k]) && L[l][k].includes('2027'))));
  ok('texty: aplikace používá každý klíč', keys.every((k) => src.includes('T("' + k + '")')));
}
{
  // průvodce: heslo jen jednou, platnost rok, žádná „aktivace“ evidence
  const step = (k) => [...src.matchAll(new RegExp('^\\s*' + k + ': "(.*)",?$', 'gm'))].map((m) => m[1]);
  const s1 = step('eetStep1'), s3 = step('eetStep3');
  ok('průvodce: krok 1 a 3 v devíti jazycích', s1.length === 9 && s3.length === 9);
  ok('průvodce: krok 1 vede do portálu MOJE daně a nic neaktivuje', s1.every((t) => t.includes('MOJE daně') && t.includes('Evidenc')) &&
    !s1.some((t) => /aktivujte|activate|aktivieren|activez|active el|attivate|aktywować|ative o/.test(t)));
  ok('průvodce: krok 3 říká, že heslo je vidět jen jednou', s3.every((t) => /jen jednou|only once|len raz|nur einmal|qu’une seule fois|una sola vez|una sola volta|tylko raz|uma única vez/.test(t)));
  ok('průvodce: bez dlouhých pomlček', s1.concat(s3).every((t) => !/[—–]/.test(t)));
}

console.log(`\n${oks} v pořádku, ${fails} selhalo`);
process.exit(fails ? 1 : 0);
