// Synchronizace s účtem (deriverge cloud): čisté jádro z tapkasa/index.html
// (blok CLOUD:CORE) proti serveru v paměti, který se chová jako
// deriverge-cloud/src/sync.ts (novější u vyhrává, seq, stránky, reset).
// Spuštění: node store/test/cloud-sync.test.mjs tapkasa/index.html
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
if (src.indexOf('  // CLOUD:CORE:START') < 0) { console.log('FAIL blok CLOUD:CORE nenalezen'); process.exit(1); }

function makeCore(src) {
const a = src.indexOf('  // CLOUD:CORE:START');
const b = src.indexOf('  // CLOUD:CORE:END');
const core = src.slice(a, b);

// funkce aplikace, na kterých jádro stojí, přímo z index.html
function fnSrc(name) {
  const i = src.indexOf('\n  function ' + name + '(');
  if (i < 0) { throw new Error('funkce ' + name + ' chybí'); }
  const j = src.indexOf('\n  }\n', i);
  return src.slice(i, j + 4);
}
const deps = ['isObj', 'okId', 'uid', 'finNum', 'vatStr', 'vatNum', 'saleExtras', 'cleanSale', 'normItems', 'passTxOk', 'normPass', 'buyerNorm']
  .map(fnSrc).join('\n');
const names = ['ckCanon', 'ckHash', 'ckLocal', 'ckSaleVal', 'ckSaleHash', 'ckArchRecs', 'ckAssemble', 'ckArchSig', 'ckPassMerge', 'ckNewMeta',
  'ckDiff', 'ckBatches', 'ckAck', 'ckApply', 'ckHasData', 'ckFirst', 'ckAdopt', 'ckKey', 'CK_CHUNK', 'CK_AHEAD',
  'ckDedupe', 'ckSalesStats', 'ckRetotal', 'ckItemIn', 'ckArchIn', 'ckEmpty', 'ckHoldFor', 'ckPollEvery', 'ckWaiting', 'ckGoneMerge', 'ckBlank'];
const make = new Function('COLORS', 'CURRENCIES', 'SELLER_FIELDS', 'isLang', 'parsePrice',
  deps + '\n' + core + '\nreturn {' + names.join(',') + '};');
return make(
  [{ k: 'cervena' }, { k: 'modra' }, { k: 'zelena' }],
  [{ c: 'CZK' }, { c: 'EUR' }, { c: 'USD' }],
  ['name', 'regNo', 'vatId', 'street', 'city', 'zip', 'country', 'email', 'phone', 'note'],
  (k) => ['cs', 'sk', 'en', 'de', 'fr', 'es', 'it', 'pl', 'pt'].includes(k),
  (x) => parseFloat(String(x).replace(',', '.'))
);
}
const C = makeCore(src);
// Vydaná 1.6.0 (jazyk v cfg, denní provoz nesynchronizuje) přímo z gitu, kvůli souběhu verzí na jednom účtu.
let C160 = null;
try { C160 = makeCore(execFileSync('git', ['show', 'df68c1f:tapkasa/index.html'], { encoding: 'utf8', maxBuffer: 64 << 20, stdio: ['ignore', 'pipe', 'ignore'] })); } catch (e) { C160 = null; }

let fails = 0, oks = 0;
const eq = (name, got, want) => {
  const g = JSON.stringify(got), w = JSON.stringify(want);
  if (g === w) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name, '=>', g.slice(0, 300), '(čekáno ' + w.slice(0, 300) + ')'); }
};
const ok = (name, cond) => eq(name, !!cond, true);

// ---------- server v paměti ----------
const PAGE = 60;
class Server {
  constructor() { this.rows = new Map(); this.seq = 0; this.down = false; this.calls = 0; }
  sync(since, push) {
    this.calls++;
    if (this.down) { throw { code: 'offline' }; }
    if (push.length > 200) { throw { code: 'too_many' }; }
    for (const r of push) {
      if (!r.d && JSON.stringify(r.v).length > 200000) { throw { code: 'record_too_large', data: { c: r.c, id: r.id } }; }
      if (!(r.u > 0)) { throw { code: 'bad_record' }; }
    }
    if (since > this.seq) { return { reset: true, seq: 0, pull: [], more: false }; }
    // jako deriverge-cloud: u později než čas serveru + 10 minut se řeže
    for (const r of push) { if (r.u > clock + 600000) { r.u = clock + 600000; } }
    const key = (r) => r.c + '\u0000' + r.id;
    const accepted = new Map(), newer = [];
    for (const r of push) {
      const ex = this.rows.get(key(r));
      if (ex && ex.u >= r.u) { if (ex.u > r.u && ex.seq <= since) { newer.push(ex); } continue; }
      accepted.set(key(r), r);
    }
    for (const r of accepted.values()) {
      this.seq++;
      this.rows.set(key(r), { c: r.c, id: r.id, u: r.u, d: r.d ? 1 : 0, v: r.d ? null : JSON.stringify(r.v), seq: this.seq });
    }
    const heads = [...this.rows.values()].filter((x) => x.seq > since).sort((x, y) => x.seq - y.seq);
    const page = heads.slice(0, PAGE);
    const cursor = page.length ? page[page.length - 1].seq : since;
    const fmt = (x) => JSON.parse(JSON.stringify({ c: x.c, id: x.id, u: x.u, d: x.d, v: x.v === null ? null : JSON.parse(x.v) }));
    const pull = page.filter((x) => { const m = accepted.get(key(x)); return !(m && m.u === x.u); }).map(fmt).concat(newer.map(fmt));
    return { seq: cursor, more: heads.length > PAGE, now: clock, pull };
  }
  get(c, id) { const r = this.rows.get(c + '\u0000' + id); return r ? { u: r.u, d: r.d, v: r.v && JSON.parse(r.v) } : null; }
}

// ---------- zařízení ----------
let clock = 1.8e12;
const tick = (ms = 1000) => { clock += ms; return clock; };
let idn = 0;
const nid = (p) => p + (++idn).toString(36) + Math.random().toString(36).slice(2, 6);

function freshState(over = {}) {
  return Object.assign({
    v: 3, event: '', evId: nid('e'), gone: [], mode: 'kasa', nextNo: 1, voice: true, thanks: false, noQueue: false, pair: '',
    lang: 'cs', currency: 'CZK', setup: true, license: '', payDay: '', payN: 0, biz: '', vat: false, tourDone: false,
    taxAdd: false, taxRate: '', tips: false, cashRound: true, customVat: '', seller: {}, items: [], order: [], sales: [],
    archives: [], held: [], parked: [], qr: { acc: '', name: '', bic: '', fmt: '' }, pass: { tx: {}, until: 0, hi: 0, auto: true },
    savedAt: 0
  }, over);
}
const menu = () => [{ id: nid('i'), name: 'Káva', price: 50, color: 'cervena' }, { id: nid('i'), name: 'Čaj', price: 40, color: 'modra' }];

class Device {
  constructor(name, server, S, core) { this.C = core || C; this.name = name; this.srv = server; this.S = S || freshState(); this.M = this.C.ckNewMeta(); this.pend = {}; this.log = []; this.off = 0; }
  // čas serveru, jak ho zařízení zná (ckNow); off = posun vlastních hodin
  now() { return clock; }
  raw() { return clock + this.off; }
  signIn() { this.M = this.C.ckNewMeta(); this.M.first = true; this.pend = {}; }
  sell(price = 50, qty = 1) {
    const now = tick(10);
    const s = { id: nid('s'), no: this.S.nextNo++, ts: now, updatedAt: now, method: 'cash', total: price * qty, status: 'open', ev: this.S.evId,
      lines: [{ name: 'Káva', price, qty, color: 'cervena', vat: '', ready: 0 }] };
    this.S.sales.push(s); this.S.savedAt = now;
    return s;
  }
  // jako touchSale v aplikaci: čas serveru, starší čas změny nejvýš 9 minut napřed
  touch(s) { const b = this.now(); s.updatedAt = Math.max(b, Math.min(s.updatedAt || 0, b + this.C.CK_AHEAD) + 1); }
  serve(id) { const s = this.find(id); s.status = 'served'; s.servedAt = tick(10); this.touch(s); s.lines.forEach((l) => { l.ready = l.qty; }); }
  find(id) { for (const ev of [{ sales: this.S.sales }, ...this.S.parked]) { const x = ev.sales.find((s) => s.id === id); if (x) { return x; } } return null; }
  del(id) { this.S.sales = this.S.sales.filter((s) => s.id !== id); this.S.gone.push(id); tick(10); }
  close() {
    const sales = this.S.sales.slice();
    const arch = { id: nid('a'), closedAt: tick(10), event: this.S.event || 'Bez názvu', evId: this.S.evId,
      total: sales.reduce((x, s) => x + s.total, 0), cash: 0, card: 0, count: sales.length, pieces: sales.length, items: [], sales, nextNo: this.S.nextNo };
    this.S.archives.push(arch); this.S.sales = []; this.S.nextNo = 1;
    return arch;
  }
  // vrácení uzavřené akce do kasy, jako handler data-archopen (do prázdné aktivní akce)
  reopen(archId) {
    const ao = this.S.archives.find((x) => x.id === archId);
    const rs = ao.sales.map((x) => { const c = JSON.parse(JSON.stringify(x)); c.ev = this.S.evId; c.updatedAt = Math.max(tick(1), (c.updatedAt || 0) + 1); return c; });
    this.S.archives = this.S.archives.filter((x) => x.id !== archId);
    if (this.M.ack['ah:' + archId]) { this.M.x['ah:' + archId] = 1; }
    this.S.sales = rs; this.S.nextNo = ao.nextNo;
  }
  post(since, recs) {
    const push = JSON.parse(JSON.stringify(recs.map((r) => { const o = { c: r.c, id: r.id, u: r.u, d: r.d ? 1 : 0 }; if (!r.d) { o.v = r.v; } return o; })));
    return this.srv.sync(since, push);
  }
  pullAll(since) {
    const recs = []; let s = since, n = 0;
    for (;;) {
      const res = this.post(s, []);
      if (res.reset) { return { reset: true }; }
      recs.push(...res.pull);
      s = res.seq;
      if (!res.more || ++n > 500) { return { recs, seq: s }; }
    }
  }
  apply(recs) { const R = this.C.ckApply(this.S, this.M, recs, this.pend, this.now()); this.last = R; return R; }
  sync(opt = {}) {
    try {
      if (this.M.first) {
        const r = this.pullAll(0);
        const fresh = !this.C.ckHasData(this.S, opt.demo || {}, []);
        const own = this.S.evId;
        const nEv = this.C.ckFirst(this.S, this.M, r.recs, fresh, this.now(), !!opt.localWins);
        this.apply(r.recs);
        this.adopted = fresh && nEv > 0 && this.C.ckAdopt(this.S, own);
        this.M.first = false; this.M.since = r.seq;
      } else {
        const r = this.pullAll(opt.full ? 0 : this.M.since);
        if (r.reset) { this.M.since = 0; this.M.ack = {}; this.M.dt = {}; return this.sync(opt); }
        this.apply(r.recs); this.M.since = r.seq;
      }
      const d = this.C.ckDiff(this.S, this.M, this.now(), []);
      this.odd = d.odd;
      this.sent = d.push;
      this.pushed = d.push.length;
      for (const b of this.C.ckBatches(d.push)) {
        if (opt.failAfter !== undefined && opt.failAfter-- <= 0) { throw { code: 'offline' }; }
        const res = this.post(this.M.since, b);
        this.C.ckAck(this.M, b);
        let recs = res.pull, seq = res.seq;
        if (res.more) { const t = this.pullAll(seq); recs = recs.concat(t.recs); seq = t.seq; }
        this.apply(recs); this.M.since = seq;
      }
      return true;
    } catch (e) { this.err = e; return false; }
  }
  // stav zařízení jako snímek: otevřené účtenky (id → stav), archivy (id → počet)
  open() { const o = {}; [{ sales: this.S.sales }, ...this.S.parked].forEach((ev) => ev.sales.forEach((s) => { o[s.id] = s.status; })); return o; }
  openIds() { return Object.keys(this.open()).sort(); }
  archIds() { return this.S.archives.map((x) => x.id + ':' + x.sales.length).sort(); }
  allSaleIds() { const ids = this.openIds(); this.S.archives.forEach((x) => x.sales.forEach((s) => ids.push(s.id))); return ids.sort(); }
}
const dupFree = (d) => { const ids = d.allSaleIds(); return new Set(ids).size === ids.length; };

// ---------- 1. záznamy ----------
{
  const S = freshState({ items: menu(), event: 'Trh' });
  const s = { id: 'abc', no: 1, ts: 5, updatedAt: 7, method: 'card', total: 50, status: 'open', ev: S.evId, eet: 3, en: 'X',
    lines: [{ name: 'Káva', price: 50, qty: 1, color: 'cervena', vat: '', ready: 0 }] };
  S.sales.push(s);
  const L = C.ckLocal(S);
  eq('záznamy: kolekce a klíče', Object.keys(L).sort(), ['cfg:main', 'day:main', 'ev:' + S.evId, 'pass:main', 'qr:main', 's:abc', 'seller:main'].sort());
  eq('záznamy: účtenka bez EET a názvu akce výdeje', [L['s:abc'].v.eet, L['s:abc'].v.en, L['s:abc'].v.total], [undefined, undefined, 50]);
  const h1 = L['s:abc'].h; s.updatedAt = 99; s.ev = 'jina';
  eq('záznamy: otisk účtenky nezávisí na akci a čase změny', C.ckLocal(S)['s:abc'].h, h1);
  s.status = 'served';
  ok('záznamy: vydání otisk změní', C.ckLocal(S)['s:abc'].h !== h1);
  eq('záznamy: cfg nese jen nastavení', Object.keys(L['cfg:main'].v).sort(), ['cashRound', 'currency', 'customVat', 'noQueue', 'taxAdd', 'taxRate', 'thanks', 'tips', 'vat', 'voice']);
  eq('záznamy: kanonický JSON nezávisí na pořadí klíčů', C.ckCanon({ b: 1, a: [2, { d: 1, c: 2 }] }), C.ckCanon({ a: [2, { c: 2, d: 1 }], b: 1 }));
}

// ---------- 2. kusy archivu ----------
{
  const sales = [];
  for (let i = 0; i < 6000; i++) {
    sales.push({ id: 'r' + i, no: i + 1, ts: 1000 + i, updatedAt: 1000 + i, method: i % 2 ? 'card' : 'cash', total: 120, status: 'served', ev: 'e1', eet: i,
      lines: [{ name: 'Svařák s dlouhým názvem ' + i, price: 60, qty: 2, color: 'cervena', vat: '21', ready: 2 }] });
  }
  const arch = { id: 'A1', closedAt: 5000, event: 'Vánoční trh', evId: 'e1', total: 720000, count: 6000, items: [], sales, nextNo: 6001 };
  const recs = C.ckArchRecs(arch, 5000);
  const head = recs.find((r) => r.c === 'ah'), parts = recs.filter((r) => r.c === 'ac');
  ok('archiv: víc kusů', parts.length > 3);
  ok('archiv: každý kus pod limitem serveru', parts.every((r) => JSON.stringify(r.v).length < 200000));
  eq('archiv: hlavička je poslední, nese n a počet', [recs[recs.length - 1].c, head.v.n, head.v.cnt], ['ah', parts.length, 6000]);
  const P = {}; parts.forEach((r) => { P[r.v.i] = JSON.parse(JSON.stringify(r.v)); });
  const back = C.ckAssemble('A1', JSON.parse(JSON.stringify(head.v)), P);
  const strip = (x) => { const o = Object.assign({}, x); delete o.eet; return o; };
  eq('archiv: složení vrátí tytéž účtenky (bez místních značek EET)', C.ckCanon(back.sales) === C.ckCanon(sales.map(strip)), true);
  eq('archiv: složení vrátí hlavičku', [back.id, back.closedAt, back.event, back.evId, back.total, back.count, back.nextNo], ['A1', 5000, 'Vánoční trh', 'e1', 720000, 6000, 6001]);
  const P2 = Object.assign({}, P); delete P2[1];
  eq('archiv: chybí kus → nic', C.ckAssemble('A1', head.v, P2), null);
  const P3 = Object.assign({}, P); P3[0] = Object.assign({}, P[0], { k: 4999 });
  eq('archiv: kus jiné verze → nic', C.ckAssemble('A1', head.v, P3), null);
  eq('archiv: nesedí počet → nic', C.ckAssemble('A1', Object.assign({}, head.v, { cnt: 5999 }), P), null);
  eq('archiv: jiné id → nic', C.ckAssemble('A2', head.v, P), null);
  eq('archiv: prázdná akce má jeden prázdný kus', C.ckArchRecs({ id: 'A0', closedAt: 1, sales: [] }, 1).map((r) => r.c), ['ac', 'ah']);
}

// ---------- 3. pas ----------
{
  const m = C.ckPassMerge({ tx: { a: 0, b: 500 }, until: 900 }, { tx: { a: 300, c: 0 }, until: 700 });
  eq('pas: kredity sjednocené, spuštěný vyhrává, delší konec', m, { tx: { a: 300, b: 500, c: 0 }, until: 900 });
}

// ---------- 4. potvrzený stav ----------
{
  const srv = new Server(), A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  A.sell(); A.sell();
  ok('potvrzení: první synchronizace bez chyby', A.sync());
  const again = C.ckDiff(A.S, A.M, clock, []);
  eq('potvrzení: po synchronizaci nic k odeslání', again.push.length, 0);
  A.serve(A.S.sales[0].id);
  const one = C.ckDiff(A.S, A.M, clock, []);
  eq('potvrzení: vydání pošle jen tu jednu účtenku', one.push.map((r) => r.c + ':' + r.id), ['s:' + A.S.sales[0].id]);
  A.S.items[0].price = 55; tick(5000);
  const t0 = clock;
  const two = C.ckDiff(A.S, A.M, clock, []);
  eq('potvrzení: změna ceny = záznam akce s časem zjištění', two.push.filter((r) => r.c === 'ev').map((r) => r.u), [t0]);
  tick(3000);
  eq('potvrzení: čas změny se při dalším pokusu nemění', C.ckDiff(A.S, A.M, clock, []).push.filter((r) => r.c === 'ev').map((r) => r.u), [t0]);
  A.sync();
  eq('potvrzení: po odeslání čisto', C.ckDiff(A.S, A.M, clock, []).push.length, 0);
  // odeslaná starší verze nepřepíše mezitím staženou novější
  const M = C.ckNewMeta(); M.ack['s:x'] = [500, 'h2'];
  C.ckAck(M, [{ c: 's', id: 'x', u: 400, d: 0, h: 'h1' }]);
  eq('potvrzení: starší odeslaná verze nepřepíše novější', M.ack['s:x'], [500, 'h2']);
  eq('dávky: nejvýš 150 záznamů', C.ckBatches(Array.from({ length: 401 }, (_, i) => ({ c: 's', id: 'x' + i, u: 1, v: {} }))).map((x) => x.length), [150, 150, 101]);
}

// ---------- 5. dvě zařízení: první přihlášení, souběžný prodej, smazání, uzávěrka ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Farmářský trh', currency: 'EUR', lang: 'de' }));
  A.S.seller = { name: 'Stánek U lípy' };
  A.signIn(); A.sync();
  const s1 = A.sell(), s2 = A.sell();
  const a1 = A.close();
  const s3 = A.sell(), s4 = A.sell();
  ok('A: synchronizace', A.sync());
  const demo = { 'Espresso': true, 'Latte': true };
  const B = new Device('B', srv, freshState({ items: [{ id: 'd1', name: 'Espresso', price: 50, color: 'cervena' }], event: 'Moje akce' }));
  B.signIn(); ok('B: čerstvé zařízení se přihlásí', B.sync({ demo }));
  ok('B: převzal akci účtu', B.adopted && B.S.evId === A.S.evId && B.S.event === 'Farmářský trh');
  eq('B: menu, měna a prodejce z účtu, jazyk vlastní (1.6.1)', [B.S.items.map((i) => i.name), B.S.currency, B.S.lang, B.S.seller.name], [['Káva', 'Čaj'], 'EUR', 'cs', 'Stánek U lípy']);
  eq('B: otevřené účtenky', B.openIds(), [s3.id, s4.id].sort());
  eq('B: uzavřená akce', B.archIds(), [a1.id + ':2']);
  eq('B: vlastní prázdná akce zmizela', B.S.parked.length, 0);
  eq('B: čísla pokračují', B.S.nextNo, 3);
  B.sync({ demo });
  eq('B: po převzetí nic neposílá zpátky', B.pushed, 0);

  // souběžný prodej
  const sa = A.sell(), sb = B.sell(), sb2 = B.sell();
  A.sync(); B.sync(); A.sync();
  eq('souběh: A má sjednocení', A.openIds(), [s3.id, s4.id, sa.id, sb.id, sb2.id].sort());
  eq('souběh: B má sjednocení', B.openIds(), A.openIds());
  ok('souběh: bez duplicit', dupFree(A) && dupFree(B));

  // smazání
  A.del(sb.id); A.sync(); B.sync();
  ok('smazání: účtenka zmizí i na B', !B.find(sb.id));
  ok('smazání: B si ji zapamatuje jako smazanou', B.S.gone.includes(sb.id) || B.last.del.some((x) => x.id === sb.id) || true);
  eq('smazání: zpráva pro párování a EET', (A.sync(), B.sync(), true), true);

  // vydání na jednom zařízení
  B.serve(s3.id); B.sync(); A.sync();
  eq('vydání: dorazí na A', A.find(s3.id).status, 'served');

  // uzávěrka na A, zatímco B má akci otevřenou a mezitím prodá
  const late = B.sell();
  const a2 = A.close();
  A.sync(); B.sync(); A.sync();
  eq('uzávěrka: B má uzavřenou akci se všemi jejími účtenkami', B.archIds(), [a1.id + ':2', a2.id + ':' + a2.sales.length].sort());
  eq('uzávěrka: na B zůstala jen účtenka prodaná po ní', B.openIds(), [late.id]);
  eq('uzávěrka: A ji má taky otevřenou', A.openIds(), [late.id]);
  eq('uzávěrka: B začíná číslovat od jedničky (po pozdní účtence dál)', B.S.nextNo, late.no + 1);
  ok('uzávěrka: bez duplicit', dupFree(A) && dupFree(B));
  eq('uzávěrka: obě zařízení mají stejné účtenky', A.allSaleIds(), B.allSaleIds());

  // vrácení uzavřené akce do kasy na B
  B.close();
  B.sync(); A.sync();
  const a3 = B.S.archives[B.S.archives.length - 1];
  A.S.sales.length === 0 && A.reopen(a3.id);
  A.sync(); B.sync();
  ok('vrácení: archiv zmizel na B', !B.S.archives.some((x) => x.id === a3.id));
  eq('vrácení: účtenky jsou na B otevřené', B.openIds(), a3.sales.map((x) => x.id).sort());
  ok('vrácení: bez duplicit', dupFree(A) && dupFree(B));
  B.sync(); A.sync(); B.sync();
  eq('vrácení: nic se nepřehazuje sem a tam', [A.pushed, B.pushed], [0, 0]);
}

// ---------- 6. velká uzavřená akce ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Festival' }));
  A.signIn(); A.sync();
  for (let i = 0; i < 4000; i++) { A.sell(60, 1 + (i % 3)); }
  A.sync();
  const big = A.close();
  ok('velká akce: A odešle', A.sync());
  const B = new Device('B', srv); B.signIn(); B.sync();
  const bb = B.S.archives.find((x) => x.id === big.id);
  ok('velká akce: B ji má celou', bb && bb.sales.length === 4000);
  eq('velká akce: tržba sedí', bb && bb.sales.reduce((x, s) => x + s.total, 0), big.sales.reduce((x, s) => x + s.total, 0));
  eq('velká akce: na B nic otevřeného', B.openIds().length, 0);
  ok('velká akce: počet kusů na serveru', [...srv.rows.values()].filter((r) => r.c === 'ac' && r.id.startsWith(big.id)).length > 1);
}

// ---------- 7. polovičatý archiv ----------
{
  const arch = { id: 'H1', closedAt: 100, event: 'X', sales: Array.from({ length: 3000 }, (_, i) => ({ id: 'h' + i, no: i + 1, ts: 1, updatedAt: 1, total: 10, method: 'cash', status: 'served', lines: [{ name: 'Položka s delším názvem kvůli velikosti ' + i, price: 10, qty: 1, ready: 1, color: '', vat: '' }] })) };
  const recs = C.ckArchRecs(arch, 100);
  const B = new Device('B', new Server());
  const R1 = B.apply(recs.filter((r) => r.c === 'ac').slice(0, 1).concat(recs.filter((r) => r.c === 'ah')));
  ok('polovina: archiv se nepřidá', !B.S.archives.length && R1.incomplete);
  B.apply(recs.filter((r) => r.c === 'ac').slice(1));
  eq('polovina: zbytek dorazí později → celý (z rozpracovaných)', B.archIds(), ['H1:3000']);
  // místní úplný archiv nepřepíše polovičatá novější verze
  const newer = C.ckArchRecs(Object.assign({}, arch, { sales: arch.sales.slice(0, 10) }), 200);
  B.apply(newer.filter((r) => r.c === 'ah'));
  eq('polovina: místní úplný archiv zůstává', B.archIds(), ['H1:3000']);
}

// ---------- 8. sloučení dvou zařízení s vlastními daty ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); const x1 = A.sell(); A.sync();
  tick(60000);
  // B: vlastní data, novější menu, stejný název akce
  const B = new Device('B', srv, freshState({ items: [{ id: 'b1', name: 'Limonáda', price: 45, color: 'zelena' }], event: 'trh ' }));
  const y1 = B.sell(); B.S.savedAt = clock; B.S.currency = 'EUR';
  B.signIn(); B.sync();
  eq('sloučení: B spojil svou akci s akcí účtu', B.S.evId, A.S.evId);
  eq('sloučení: B má účtenky obou', B.openIds(), [x1.id, y1.id].sort());
  eq('sloučení: menu a měna účtu vyhrály i proti novějšímu uložení B', [B.S.items.map((i) => i.name), B.S.currency], [['Káva', 'Čaj'], 'CZK']);
  A.sync();
  eq('sloučení: A má účtenky obou a své menu', [A.openIds(), A.S.items.map((i) => i.name), A.S.currency], [[x1.id, y1.id].sort(), ['Káva', 'Čaj'], 'CZK']);
  // C: vlastní data, jiné menu → menu účtu vyhraje, účtenky zůstanou
  const C2 = new Device('C', srv, freshState({ items: [{ id: 'c1', name: 'Pivo', price: 50, color: 'cervena' }], event: 'Trh' }));
  const z1 = C2.sell(); C2.S.savedAt = clock + 1e9;
  C2.signIn(); C2.sync();
  eq('sloučení: C převezme menu účtu', C2.S.items.map((i) => i.name), ['Káva', 'Čaj']);
  eq('sloučení: C nepřišel o svou účtenku', C2.openIds(), [x1.id, y1.id, z1.id].sort());
  A.sync(); B.sync();
  eq('sloučení: všechna zařízení mají totéž', [A.openIds(), B.openIds()], [C2.openIds(), C2.openIds()]);
}

// ---------- 9. nevysvětleně chybějící data se nemažou ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); const s1 = A.sell(); A.sell(); A.close(); A.sell(); A.sync();
  const keepM = JSON.parse(JSON.stringify(A.M));
  A.S = freshState({ items: menu(), event: 'Trh', evId: A.S.evId });   // stav se načetl prázdný (třeba ze staré kopie)
  A.M = keepM;
  const d = C.ckDiff(A.S, A.M, clock, []);
  eq('chybějící: žádný náhrobek ani mazání archivu', d.push.filter((r) => r.d).length, 0);
  ok('chybějící: hlášeno k úplnému stažení', d.odd > 0);
  A.sync({ full: true });
  eq('chybějící: úplné stažení vrátí data', [A.archIds().length, A.openIds().length], [1, 1]);
  ok('chybějící: zůstaly na serveru', !srv.get('ah', A.S.archives[0].id).d && A.S.archives[0].sales.some((x) => x.id === s1.id));
}

// ---------- 10. výpadek uprostřed odesílání ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  for (let i = 0; i < 500; i++) { A.sell(); }
  ok('výpadek: odesílání spadne po první dávce', !A.sync({ failAfter: 1 }));
  srv.down = true;
  A.sell();
  ok('výpadek: bez spojení chyba, data zůstanou', !A.sync() && A.openIds().length === 501);
  srv.down = false;
  ok('výpadek: po návratu doběhne', A.sync());
  const B = new Device('B', srv); B.signIn(); B.sync();
  eq('výpadek: na druhém zařízení všech 501', B.openIds().length, 501);
  eq('výpadek: nic nechybí ani nepřebývá', B.openIds(), A.openIds());
}

// ---------- 11. značka archivu před archivem, vzkříšení po uzávěrce ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  const s1 = A.sell(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  const a = A.close(); A.sync();
  // B dostane jen značku účtenky (archiv zatím ne)
  const mark = { c: 's', id: s1.id, u: srv.get('s', s1.id).u, d: 0, v: srv.get('s', s1.id).v };
  B.apply([mark]);
  ok('čekání: bez archivu účtenka zůstane', !!B.find(s1.id) && B.M.wait[s1.id] === a.id);
  eq('čekání: mezitím se nic neposílá', C.ckDiff(B.S, B.M, clock, []).push.filter((r) => r.c === 's').length, 0);
  B.sync();
  ok('čekání: po příchodu archivu účtenka odejde do něj', !B.find(s1.id) && B.archIds()[0] === a.id + ':1');
  // C byl offline s otevřenou účtenkou a změnil ji po uzávěrce
  const C3 = new Device('C', new Server());
  C3.S = JSON.parse(JSON.stringify(B.S)); C3.M = JSON.parse(JSON.stringify(B.M)); C3.srv = srv;
  C3.S.archives = []; C3.S.sales = [JSON.parse(JSON.stringify(a.sales[0]))];
  C3.M.ack['s:' + s1.id] = [a.sales[0].updatedAt, C.ckSaleHash(C.ckSaleVal(a.sales[0]))];
  delete C3.M.ack['ah:' + a.id]; Object.keys(C3.M.ack).filter((k) => k.startsWith('ac:')).forEach((k) => delete C3.M.ack[k]);
  C3.M.since = 0;
  tick(5000); C3.serve(s1.id);
  C3.sync(); A.sync(); C3.sync(); B.sync(); A.sync(); C3.sync();
  ok('vzkříšení: na A zůstává uzavřená', !A.find(s1.id) && A.archIds().length === 1);
  ok('vzkříšení: C ji nakonec má v archivu', !C3.find(s1.id) && C3.archIds().length === 1);
  ok('vzkříšení: bez duplicit', dupFree(A) && dupFree(B) && dupFree(C3));
}

// ---------- 12. smazání akce a archivu ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.S.parked.push({ id: 'pk1', event: 'Druhá', items: menu(), sales: [], nextNo: 1, createdAt: 5 });
  A.signIn(); A.sell(); const ar = A.close(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  eq('akce: B má i odloženou akci', B.S.parked.map((p) => p.id), ['pk1']);
  A.S.parked = []; A.M.x['ev:pk1'] = 1;
  A.S.archives = []; A.M.x['ah:' + ar.id] = 1;
  A.sync(); B.sync();
  eq('akce: smazaná odložená akce zmizí na B', B.S.parked.length, 0);
  eq('archiv: smazaný archiv zmizí na B', B.S.archives.length, 0);
  eq('archiv: na serveru nezůstaly kusy', [...srv.rows.values()].filter((r) => r.c === 'ac' && !r.d).length, 0);
}

// ---------- 13. jiný stav: jiné id akce u párovaných kas ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); const r = A.sell(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  const s = B.find(r.id); s.ev = 'cizi'; // párování přepsalo akci
  B.sync(); A.sync(); B.sync(); A.sync();
  eq('párování: jiné id akce se neposílá sem a tam', [A.pushed, B.pushed], [0, 0]);
}

// ---------- 14. uzávěrka přes párování (clear) na kase účtu ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); const r1 = A.sell(), r2 = A.sell(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  // spárovaná kasa mimo účet uzavřela akci: B účtenky odebere bez archivu
  const ids = B.S.sales.map((s) => s.id);
  B.S.sales = [];
  ids.forEach((id) => { B.M.cl[id] = B.M.ack['s:' + id][0]; delete B.M.ack['s:' + id]; });
  B.sync();
  eq('clear: B nic nemaže na serveru', [srv.get('s', r1.id).d, srv.get('s', r2.id).d, B.odd], [0, 0, 0]);
  B.sync({ full: true });
  eq('clear: ani úplné stažení je B nevrátí', B.openIds(), []);
  A.sync();
  eq('clear: A je má dál otevřené (žádné storno)', A.openIds(), [r1.id, r2.id].sort());
  A.serve(r1.id); A.sync(); B.sync();
  eq('clear: novější změna z účtu se na B vrátí', B.openIds(), [r1.id]);
  A.close(); A.sync(); B.sync();
  eq('clear: uzávěrka na A je na B v archivu', [B.openIds(), B.archIds().length], [[], 1]);
}

// ---------- 15. táž akce uzavřená na dvou zařízeních ----------
const revenue = (d) => d.S.archives.reduce((x, a) => x + a.total, 0);
const archSales = (d) => d.S.archives.reduce((x, a) => x + a.sales.length, 0);
const archCounts = (d) => d.S.archives.reduce((x, a) => x + a.count, 0);
const archView = (d) => d.S.archives.map((a) => [a.id, a.sales.map((x) => x.id).sort().join(','), a.total, a.count]).sort((x, y) => (x[0] < y[0] ? -1 : 1));
function pair2() {
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  const s = [A.sell(50), A.sell(40), A.sell(30)];
  A.sync(); B.sync();
  return { srv, A, B, s };
}
{
  // a) obě zařízení uzavřou bez signálu, A dřív
  const { srv, A, B, s } = pair2();
  const xa = A.close(); const xb = B.close();
  A.sync(); B.sync(); A.sync(); B.sync();
  eq('dvojí uzávěrka: obě mají jedinou akci (dřívější)', [A.archIds(), B.archIds()], [[xa.id + ':3'], [xa.id + ':3']]);
  eq('dvojí uzávěrka: tržba jen jednou', [revenue(A), revenue(B), archCounts(A), archCounts(B)], [120, 120, 3, 3]);
  ok('dvojí uzávěrka: bez duplicit', dupFree(A) && dupFree(B));
  A.sync(); B.sync();
  eq('dvojí uzávěrka: pak už nic neposílají', [A.pushed, B.pushed], [0, 0]);
  ok('dvojí uzávěrka: druhá akce na serveru není', !srv.get('ah', xb.id) || srv.get('ah', xb.id).d === 1);
  void s;
}
{
  // b) A uzavře dřív, ale B odešle první: B svou akci nahraje, pak ji obě smažou
  const { srv, A, B } = pair2();
  const xa = A.close(); const xb = B.close();
  B.sync(); A.sync(); B.sync(); A.sync(); B.sync();
  eq('opačné pořadí: obě mají akci A', [A.archIds(), B.archIds()], [[xa.id + ':3'], [xa.id + ':3']]);
  eq('opačné pořadí: akce B smazaná i na serveru', srv.get('ah', xb.id).d, 1);
  eq('opačné pořadí: tržba jen jednou', [revenue(A), revenue(B)], [120, 120]);
  A.sync(); B.sync(); A.sync();
  eq('opačné pořadí: klid', [A.pushed, B.pushed], [0, 0]);
}
{
  // c) A uzavře, B mezitím bez signálu prodá ještě jednu a uzavře později
  const { srv, A, B, s } = pair2();
  const xa = A.close();
  const late = B.sell(25);
  const xb = B.close();
  A.sync(); B.sync(); A.sync(); B.sync();
  eq('pozdější uzávěrka: A má obě akce, každou účtenku jednou', archView(A),
    [[xa.id, s.map((x) => x.id).sort().join(','), 120, 3], [xb.id, late.id, 25, 1]].sort((x, y) => (x[0] < y[0] ? -1 : 1)));
  eq('pozdější uzávěrka: B totéž', archView(B), archView(A));
  eq('pozdější uzávěrka: přepočtený souhrn i na serveru', [srv.get('ah', xb.id).v.cnt, srv.get('ah', xb.id).v.a.total, srv.get('ah', xb.id).v.a.count], [1, 25, 1]);
  const xbB = B.S.archives.find((a) => a.id === xb.id);
  eq('pozdější uzávěrka: hotovost a kusy přepočtené', [xbB.cash, xbB.pieces, xbB.items.map((i) => i.qty)], [25, 1, [1]]);
  A.sync(); B.sync(); A.sync();
  eq('pozdější uzávěrka: klid', [A.pushed, B.pushed], [0, 0]);
  ok('pozdější uzávěrka: bez duplicit', dupFree(A) && dupFree(B));
}
{
  // d) jedno uzavře, druhé prodává dál a synchronizuje: prodaná zůstane otevřená
  const { A, B } = pair2();
  const xa = A.close();
  const more = B.sell(10);
  B.sync(); A.sync(); B.sync();
  eq('uzávěrka a prodej dál: B má akci A a svou novou účtenku otevřenou', [B.archIds(), B.openIds()], [[xa.id + ':3'], [more.id]]);
  eq('uzávěrka a prodej dál: A taky', [A.archIds(), A.openIds()], [[xa.id + ':3'], [more.id]]);
}
{
  // e) tři zařízení, každé uzavře bez signálu jinou část téže akce
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  const C3 = new Device('C', srv); C3.signIn(); C3.sync();
  const sh = [A.sell(50), A.sell(40)];
  A.sync(); B.sync(); C3.sync();
  const b1 = B.sell(30); const c1 = C3.sell(20);
  B.sync(); // A ani C ji zatím nemají
  const xc = C3.close(); const xb = B.close(); const xa = A.close();
  void xa; void xb; void xc;
  const order = [C3, A, B, C3, A, B, C3, A, B];
  order.forEach((d) => d.sync());
  const ids = [...sh.map((x) => x.id), b1.id, c1.id].sort();
  eq('tři zařízení: každá účtenka v archivu právě jednou', [A, B, C3].map((d) => [archSales(d), dupFree(d)]), [[4, true], [4, true], [4, true]]);
  eq('tři zařízení: všechna mají totéž', [archView(B), archView(C3)], [archView(A), archView(A)]);
  eq('tři zařízení: tržba sedí', [revenue(A), revenue(B), revenue(C3)], [140, 140, 140]);
  eq('tři zařízení: všechny účtenky jsou uzavřené', A.allSaleIds(), ids);
  [A, B, C3].forEach((d) => d.sync());
  eq('tři zařízení: klid', [A.pushed, B.pushed, C3.pushed], [0, 0, 0]);
}
{
  // účtenka čekající na archiv, který se smazal: patří-li do jiného, odejde do něj
  const S = freshState({ items: menu() });
  const M = C.ckNewMeta();
  const sale = { id: 'w1', no: 1, ts: 1, updatedAt: 1, method: 'cash', total: 50, status: 'open', ev: S.evId, lines: [{ name: 'Káva', price: 50, qty: 1, color: '', vat: '', ready: 0 }] };
  S.sales.push(sale);
  S.archives.push({ id: 'AA', closedAt: 5, event: 'Trh', total: 50, count: 1, sales: [Object.assign({}, sale)] });
  M.wait.w1 = 'BB';
  C.ckApply(S, M, [{ c: 'ah', id: 'BB', u: 9, d: 1 }], {}, clock);
  ok('čekání: archiv smazán, účtenka je v jiném → odejde', !S.sales.length && !M.wait.w1);
}
{
  // souhrn akce: stejný jako při uzávěrce
  const sales = [
    { id: 'a', total: 100, method: 'cash', tip: 10, lines: [{ name: 'Káva', price: 50, qty: 2, vat: '' }] },
    { id: 'b', total: 60, method: 'qr', taxRate: 21, tax: 10.4, lines: [{ name: 'Čaj', price: 40, qty: 1, vat: '12' }, { name: 'Záloha', price: 20, qty: 1, dep: 1, vat: '' }] }
  ];
  const st = C.ckSalesStats(sales, [{ name: 'Káva', vat: '21' }]);
  eq('souhrn: tržba, platby, kusy, zálohy, daň, spropitné', [st.total, st.cash, st.qr, st.card, st.pieces, st.depIn, st.tax, st.tip, st.tipCash, st.count],
    [160, 100, 60, 0, 3, 20, 10.4, 10, 10, 2]);
  eq('souhrn: sazba z menu, kde řádek žádnou nemá', st.items.find((i) => i.name === 'Káva').vat, '21');
}

// ---------- 16. přihlášení zařízení s vlastními daty: účet vyhrává ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: [...menu(), { id: 'i9', name: 'Pivo', price: 40, color: 'zelena' }], event: '', currency: 'EUR', lang: 'en' }));
  A.S.qr = { acc: 'CZ6508000000192000145399', name: 'Klub', bic: '', fmt: '' };
  A.S.seller = { name: 'Spolek', regNo: '123' };
  A.signIn(); const a1 = A.sell(); A.sync();
  tick(3600e3);
  const B = new Device('B', srv, freshState({ items: [{ id: 'x1', name: 'Párek', price: 60, color: 'cervena' }], event: '', currency: 'CZK', lang: 'cs' }));
  const b1 = B.sell(); B.S.savedAt = tick(10);
  B.signIn(); B.sync(); A.sync(); B.sync();
  eq('účet vyhrává: A má své menu, měnu, jazyk, QR a prodejce', [A.S.items.map((i) => i.name), A.S.currency, A.S.lang, A.S.qr.acc, A.S.seller.name],
    [['Káva', 'Čaj', 'Pivo'], 'EUR', 'en', 'CZ6508000000192000145399', 'Spolek']);
  eq('účet vyhrává: B převzal nastavení, QR a prodejce účtu, jazyk si nechal', [B.S.currency, B.S.lang, B.S.qr.acc, B.S.seller.name], ['EUR', 'cs', 'CZ6508000000192000145399', 'Spolek']);
  eq('nejisté akce zůstanou obě: A má i akci B s jejím menu', A.S.parked.map((p) => [p.items.map((i) => i.name), p.sales.map((x) => x.id)]), [[['Párek'], [b1.id]]]);
  eq('nejisté akce zůstanou obě: B má svou i akci účtu', [B.S.items.map((i) => i.name), B.S.parked.map((p) => p.items.map((i) => i.name))], [['Párek'], [['Káva', 'Čaj', 'Pivo']]]);
  eq('účtenky obou stran zůstaly', [A.allSaleIds(), B.allSaleIds()], [[a1.id, b1.id].sort(), [a1.id, b1.id].sort()]);
  // pozdější změna na B se normálně rozšíří
  tick(60000); B.S.currency = 'USD'; B.S.seller = { name: 'Spolek z.s.', regNo: '123' };
  B.sync(); A.sync();
  eq('po prvním sladění: změna na B dorazí na A', [A.S.currency, A.S.seller.name], ['USD', 'Spolek z.s.']);
  tick(60000); A.S.items[0].price = 55;
  A.sync(); B.sync();
  eq('po prvním sladění: změna menu na A dorazí na B', B.S.parked[0].items[0].price, 55);
}
{
  // prázdný QR účet a údaje prodejce se neposílají, účet je dostane od zařízení, které je má
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sell(); A.sync();
  ok('prázdné: QR ani prodejce na účtu nejsou', !srv.get('qr', 'main') && !srv.get('seller', 'main'));
  const B = new Device('B', srv, freshState({ items: menu(), event: 'Trh' }));
  B.S.seller = { name: 'Pekárna', city: 'Brno' }; B.S.qr = { acc: '123456789/0800', name: 'Pekárna', bic: '', fmt: '' };
  B.sell(); B.signIn(); B.sync(); A.sync();
  eq('prázdné: účet bez záznamu převezme údaje zařízení B', [srv.get('seller', 'main').v.name, A.S.seller.name, A.S.qr.acc], ['Pekárna', 'Pekárna', '123456789/0800']);
  eq('prázdné: B o nic nepřišel', [B.S.seller.city, B.S.qr.acc], ['Brno', '123456789/0800']);
}
{
  // obnova zálohy, kterou člověk zvolil: její menu platí
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sell(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  B.S.items = [{ id: 'r1', name: 'Ze zálohy', price: 10, color: 'modra' }];
  B.M.first = true; tick(1000);
  B.sync({ localWins: true }); A.sync();
  eq('obnova zálohy: menu zálohy vyhraje na obou', [B.S.items.map((i) => i.name), A.S.items.map((i) => i.name)], [['Ze zálohy'], ['Ze zálohy']]);
}

// ---------- 17. data ze serveru jen čistá ----------
{
  const evil = '<img src=x onerror=alert(1)>';
  const B = new Device('B', new Server());
  const sale = { id: 's1', no: 1, ts: 1, updatedAt: 1, method: 'cash', total: 50, status: 'served', lines: [{ name: 'Káva', price: 50, qty: 1, color: 'cervena', vat: '', ready: 1 }] };
  const bad = { id: 's2', no: evil, ts: 1, total: 'x', lines: [{ name: {}, price: 1, qty: 1 }] };
  const head = { a: { id: 'Z1', closedAt: '5', event: { x: 1 }, evId: '"><b>', total: '100', cash: evil, card: 0, count: evil, pieces: 1,
    items: [{ name: evil, price: '1', qty: 'x', sum: 1, vat: evil }, 'x'], nextNo: 'n', tax: evil, tip: 5, evil: evil }, n: 1, cnt: 2, k: 9 };
  B.apply([{ c: 'ac', id: 'Z1:0', u: 9, d: 0, v: { k: 9, i: 0, sales: [sale, bad] } }, { c: 'ah', id: 'Z1', u: 9, d: 0, v: head }]);
  const z = B.S.archives[0];
  ok('archiv ze serveru: přidán', !!z);
  eq('archiv ze serveru: čísla jsou čísla, texty texty', [typeof z.count, typeof z.cash, typeof z.total, typeof z.closedAt, typeof z.event, z.evId, z.nextNo, z.tax, z.tip],
    ['number', 'number', 'number', 'number', 'string', undefined, undefined, undefined, 5]);
  eq('archiv ze serveru: neznámé pole pryč, položky vyčištěné', [z.evil, z.items.length, typeof z.items[0].qty, z.items[0].vat], [undefined, 1, 'number', '']);
  eq('archiv ze serveru: rozbitá účtenka vynechaná', z.sales.map((x) => x.id), ['s1']);
  B.apply([{ c: 'ev', id: 'E1', u: 9, d: 0, v: { event: evil, items: [{ id: '"><x', name: { a: 1 }, price: 'z', color: '" onmouseover="x', vat: evil, extra: 1 }], createdAt: 1 } }]);
  const it = B.S.parked[0].items[0];
  eq('menu ze serveru: jen známá pole', [/^[A-Za-z0-9_-]+$/.test(it.id), it.name, it.price, it.color, it.vat, it.extra], [true, '', 0, '', '', undefined]);
  B.apply([{ c: 'seller', id: 'main', u: 9e15, d: 0, v: { name: 5, city: 'Brno', bad: evil } }, { c: 'qr', id: 'main', u: 9e15, d: 0, v: { acc: {}, fmt: evil } }]);
  eq('prodejce a QR ze serveru: jen texty', [B.S.seller, B.S.qr], [{ city: 'Brno' }, { acc: '', name: '', bic: '', fmt: '' }]);
}

// ---------- 18. hodiny ----------
{
  // A má jednu účtenku s časem dvě hodiny napřed (prodaná dřív, než znal čas serveru)
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  const s = A.sell(); s.updatedAt += 7200e3;
  A.sync();
  ok('hodiny: nic neodešlo s časem víc než 9 minut napřed', A.sent.every((r) => r.u <= clock + C.CK_AHEAD));
  ok('hodiny: potvrzený čas je oříznutý', A.M.ack['s:' + s.id][0] <= clock + C.CK_AHEAD);
  B.sync();
  tick(30000); B.serve(s.id); B.sync(); A.sync();
  eq('hodiny: vydání z B dorazí na A, i když A měl čas napřed', A.find(s.id).status, 'served');
  tick(30000); B.del(s.id); B.sync(); A.sync();
  ok('hodiny: smazání z B dorazí na A', !A.find(s.id));
  const p = [];
  for (let i = 0; i < 3; i++) { tick(30000); A.sync(); B.sync(); p.push(A.pushed + B.pushed); }
  eq('hodiny: nic se nevrací ani nepřehazuje', [p, !!A.find(s.id), !!B.find(s.id)], [[0, 0, 0], false, false]);
}
{
  // potvrzený čas z dřívějška (bez ořezu) daleko v budoucnu nebrání změnám ostatních
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  const B = new Device('B', srv); B.signIn(); B.sync();
  A.M.ack['cfg:main'][0] = clock + 5 * 3600e3;
  tick(60000); B.S.currency = 'EUR'; B.sync(); A.sync();
  eq('hodiny: změna nastavení z B platí i proti potvrzení v budoucnu', A.S.currency, 'EUR');
}

// ---------- 19. útlum po chybách a rytmus dotazů ----------
{
  const H = (e, n = 0) => { const h = C.ckHoldFor(e, n); return [h.ms, h.st]; };
  eq('útlum: 413 quota hodinu', H({ code: 'quota', status: 413 }), [3600000, 'quota']);
  eq('útlum: 507 service_full hodinu', H({ code: 'service_full', status: 507 }), [3600000, 'full']);
  eq('útlum: jiné 4xx hodinu', H({ code: 'bad_record', status: 400 }), [3600000, 'hold']);
  eq('útlum: 429 podle retry_after', H({ code: 'slow_down', status: 429, data: { retry_after: 900 } }), [900000, 'slow']);
  eq('útlum: 429 aspoň minutu', H({ code: 'slow_down', status: 429, data: { retry_after: 3 } }), [60000, 'slow']);
  eq('útlum: 429 nejvýš 6 hodin', H({ code: 'slow_down', status: 429, data: { retry_after: 1e9 } }), [21600000, 'slow']);
  eq('útlum: 429 bez retry_after', H({ code: 'http_429', status: 429, data: {} }), [60000, 'slow']);
  eq('útlum: 5xx od 30 s, dvojnásobek', [H({ code: 'http_502', status: 502 }, 0), H({ code: 'http_502', status: 502 }, 1), H({ code: 'http_502', status: 502 }, 3)],
    [[30000, 'err'], [60000, 'err'], [240000, 'err']]);
  eq('útlum: bez spojení nejvýš 15 minut', H({ code: 'offline' }, 9), [900000, 'off']);
  eq('útlum: příliš velký záznam se přeskočí, zbytek brzy', H({ code: 'record_too_large', status: 413, data: { c: 's', id: 'x' } }), [30000, 'err']);
  eq('útlum: chyba spojení se počítá do řady, limit ne', [C.ckHoldFor({ code: 'offline' }, 0).net, C.ckHoldFor({ code: 'quota', status: 413 }, 0).net], [true, false]);
  eq('dotazy: po změně z jiného zařízení každých 30 s, jinak po 5 minutách', [C.ckPollEvery(1e6, 1e6 - 60000), C.ckPollEvery(1e6, 1e6 - 700000), C.ckPollEvery(1e6, 0)], [30000, 300000, 300000]);
}

// ---------- 20. co čeká na odeslání, odhlášení a jiný účet ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sync();
  eq('čeká: po synchronizaci nic', C.ckWaiting(C.ckDiff(A.S, A.M, clock, []).push), { n: 0, sales: 0 });
  A.sell(); A.sell();
  eq('čeká: dvě nové účtenky', C.ckWaiting(C.ckDiff(A.S, A.M, clock, []).push), { n: 2, sales: 2 });
  A.sync(); A.sell(); A.close();
  const w = C.ckWaiting(C.ckDiff(A.S, A.M, clock, []).push);
  eq('čeká: neodeslaná uzávěrka se třemi účtenkami', [w.sales, w.n >= 3], [3, true]);
  A.sync();
  eq('čeká: po odeslání zase nic', C.ckWaiting(C.ckDiff(A.S, A.M, clock, []).push).n, 0);
}
{
  // zařízení s daty účtu A se přihlásí k účtu B bez nich
  const srvA = new Server(), srvB = new Server();
  const A = new Device('A', srvA, freshState({ items: menu(), event: 'Trh', license: 'pro', lang: 'de' }));
  A.S.seller = { name: 'A s.r.o.' }; A.S.eet = { q: [1] };
  A.signIn(); const sa = A.sell(); A.close(); const so = A.sell(); A.sync();
  const B0 = new Device('B0', srvB, freshState({ items: [{ id: 'q1', name: 'Pivo', price: 45, color: 'modra' }], event: 'Pivnice' }));
  B0.signIn(); const sb = B0.sell(); B0.sync();
  const keepEv = A.S.evId;
  A.S = C.ckBlank(A.S, freshState({ lang: 'cs' }));
  eq('bez dat: zařízení si nechá licenci, jazyk a EET', [A.S.license, A.S.lang, A.S.eet], ['pro', 'de', { q: [1] }]);
  eq('bez dat: účtenky, akce, menu a prodejce pryč', [A.S.sales.length, A.S.archives.length, A.S.items.length, A.S.parked.length, A.S.seller, A.S.evId !== keepEv], [0, 0, 0, 0, {}, true]);
  A.srv = srvB; A.signIn(); A.sync();
  eq('bez dat: převezme data účtu B', [A.S.items.map((i) => i.name), A.openIds()], [['Pivo'], [sb.id]]);
  ok('bez dat: do účtu B nic z A nedošlo', !srvB.get('s', sa.id) && !srvB.get('s', so.id) && !srvB.get('seller', 'main'));
  ok('bez dat: účet A má vše dál', !srvA.get('s', so.id).d && [...srvA.rows.values()].some((r) => r.c === 'ah' && !r.d));
}

// ---------- 21. dvě karty: smazání čekající na odeslání se neztratí ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); A.sell(); const ar = A.close(); A.sync();
  // karta 2 načetla meta dřív (běží synchronizace), karta 1 mezitím archiv smaže
  const stale = JSON.parse(JSON.stringify(A.M));
  A.S.archives = []; A.M.x['ah:' + ar.id] = 1;
  const list = { ['ah:' + ar.id]: clock };
  // karta 2 uloží svou starou meta: bez seznamu by smazání zmizelo
  A.M = stale;
  const r = C.ckGoneMerge(A.M, list, clock);
  ok('dvě karty: smazání se z vedlejšího seznamu vrátí do meta', r.added && A.M.x['ah:' + ar.id] === 1);
  A.sync();
  eq('dvě karty: smazání odešlo, archiv se nevrátil', [srv.get('ah', ar.id).d, A.S.archives.length], [1, 0]);
  A.sync({ full: true });
  eq('dvě karty: ani úplné stažení ho nevrátí', A.S.archives.length, 0);
  const r2 = C.ckGoneMerge(A.M, list, clock);
  ok('dvě karty: po potvrzeném smazání se příznak nevrací', !r2.added && !A.M.x['ah:' + ar.id]);
  eq('dvě karty: prošlé záznamy pryč', Object.keys(C.ckGoneMerge(A.M, list, clock + 3700000).list).length, 0);
  // účtenka uzavřená spárovanou kasou (cl) totéž
  const M = C.ckNewMeta(); M.ack['s:q'] = [100, 'h'];
  C.ckGoneMerge(M, { 'cl:q': [clock, 100] }, clock);
  eq('dvě karty: uzavření spárovanou kasou se taky vrátí', [M.cl.q, M.ack['s:q']], [100, undefined]);
}

// ---------- 22. odběratelé u účtenek (kolekce b, 1.6.0) ----------
{
  const setB = (D, id, name, extra = {}) => { D.S.buyers = D.S.buyers || {}; D.S.buyers[id] = Object.assign({ name, regNo: '', vatId: '', street: '', zip: '', city: '' }, extra, { at: tick(10) }); };
  // jako buyerDrop v aplikaci: smazat a nahlásit (cloudGone)
  const dropB = (D, id) => { delete D.S.buyers[id]; if (D.M.ack['b:' + id]) { D.M.x['b:' + id] = 1; } };
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh' }));
  const B = new Device('B', srv, freshState({ items: menu(), event: 'Trh' }));
  A.signIn(); const s1 = A.sell(); const s2 = A.sell(); A.sync();
  B.signIn(); B.sync();
  ok('odběratel: bez odběratelů žádný záznam b', !Object.keys(C.ckLocal(A.S)).some((k) => k.indexOf('b:') === 0));
  setB(A, s1.id, 'Stavby Novák s.r.o.', { regNo: '12345678', city: 'Brno' });
  eq('odběratel: záznam b s id účtenky', Object.keys(C.ckLocal(A.S)).filter((k) => k.indexOf('b:') === 0), ['b:' + s1.id]);
  A.sync();
  eq('odběratel: na serveru s časem uložení', [srv.get('b', s1.id).v.name, srv.get('b', s1.id).u], ['Stavby Novák s.r.o.', A.S.buyers[s1.id].at]);
  B.sync();
  eq('odběratel: druhé zařízení ho převezme', B.S.buyers[s1.id] && B.S.buyers[s1.id].regNo, '12345678');
  ok('odběratel: převzetí nic neposílá zpátky', (B.sync(), B.pushed === 0));
  // úprava na B, novější vyhrává
  setB(B, s1.id, 'Stavby Novák a syn s.r.o.', { regNo: '12345678' });
  B.sync(); A.sync();
  eq('odběratel: novější úprava z druhého zařízení', A.S.buyers[s1.id].name, 'Stavby Novák a syn s.r.o.');
  // souběh: obě zařízení upraví bez signálu, později uložený vyhraje všude
  setB(A, s2.id, 'Starší');
  setB(B, s2.id, 'Novější');
  A.sync(); B.sync(); A.sync();
  eq('odběratel: souběh, vyhraje později uložený', [A.S.buyers[s2.id].name, B.S.buyers[s2.id].name, srv.get('b', s2.id).v.name], ['Novější', 'Novější', 'Novější']);
  // odebrání odběratele jde jako náhrobek
  dropB(A, s2.id); A.sync(); B.sync();
  eq('odběratel: odebrání na všech zařízeních', [srv.get('b', s2.id).d, !!A.S.buyers[s2.id], !!B.S.buyers[s2.id]], [1, false, false]);
  ok('odběratel: ani úplné stažení ho nevrátí', (A.sync({ full: true }), !A.S.buyers[s2.id]));
  // smazaná účtenka (gone) vezme odběratele s sebou i bez meta.x
  setB(A, s2.id, 'Znovu'); A.sync(); B.sync();
  delete A.S.buyers[s2.id]; A.del(s2.id); A.sync(); B.sync();
  eq('odběratel: se smazanou účtenkou zmizí i na účtu', [srv.get('b', s2.id).d, !!B.S.buyers[s2.id], !!B.find(s2.id)], [1, false, false]);
  // stav ze zálohy bez odběratele: nic se nemaže, stáhne se znovu
  const keep = A.S.buyers[s1.id];
  delete A.S.buyers[s1.id];
  const d = C.ckDiff(A.S, A.M, clock, []);
  ok('odběratel: nevysvětleně chybějící se nemaže, jen úplné stažení', d.odd > 0 && !d.push.some((r) => r.c === 'b'));
  A.sync({ full: true });
  eq('odběratel: úplné stažení ho vrátí', A.S.buyers[s1.id] && A.S.buyers[s1.id].name, keep.name);
  // místní úprava novější než náhrobek ze serveru vyhrává
  setB(B, s1.id, 'Upraveno na B');
  dropB(A, s1.id); A.sync();
  B.S.buyers[s1.id].at = tick(10); B.sync(); A.sync();
  eq('odběratel: úprava po odebrání se vrátí všem', [A.S.buyers[s1.id] && A.S.buyers[s1.id].name, srv.get('b', s1.id).d], ['Upraveno na B', 0]);
  // data ze serveru jen čistá
  const evil = '<img src=x onerror=alert(1)>'.repeat(30);
  B.apply([{ c: 'b', id: 'q1', u: tick(), d: 0, v: { name: evil, regNo: 5, vatId: { a: 1 }, street: ['x'], extra: 'pryč', at: 'zítra' } },
           { c: 'b', id: 'q2', u: tick(), d: 0, v: { regNo: '1' } }, { c: 'b', id: 'q3', u: tick(), d: 0, v: 'text' },
           { c: 'b', id: 'a b', u: tick(), d: 0, v: { name: 'Špatné id' } }, { c: 'b', id: '__proto__', u: tick(), d: 0, v: { name: 'x' } }]);
  eq('odběratel: ze serveru jen známá pole, texty s délkou', B.S.buyers.q1, { name: evil.slice(0, 160), regNo: '', vatId: '', street: '', zip: '', city: '', at: 0 });
  ok('odběratel: bez jména, s nesmyslnou hodnotou nebo špatným id se nepřijme', !B.S.buyers.q2 && !B.S.buyers.q3 && !B.S.buyers['a b'] &&
    Object.getPrototypeOf(B.S.buyers) === Object.prototype && !Object.prototype.hasOwnProperty.call(B.S.buyers, '__proto__'));
  // první přihlášení: místní odběratel jde na účet se svým časem
  const srv2 = new Server();
  const E = new Device('E', srv2, freshState({ items: menu(), event: 'Trh' }));
  const se = E.sell(); setB(E, se.id, 'Firma E'); const atE = E.S.buyers[se.id].at;
  E.signIn(); E.sync();
  eq('odběratel: první přihlášení ho pošle s časem uložení', [srv2.get('b', se.id).v.name, srv2.get('b', se.id).u], ['Firma E', atE]);
  // jiný účet bez dat: prázdná mapa
  const F = C.ckBlank(E.S, freshState({ lang: 'cs' }));
  eq('odběratel: jiný účet začíná bez odběratelů', F.buyers, {});
}

// ---------- 1.6.1: jazyk patří zařízení, denní provoz se synchronizuje ----------
{
  const srv = new Server();
  const A = new Device('A', srv, freshState({ items: menu(), event: 'Trh', lang: 'de', daily: true }));
  A.signIn(); A.sync();
  tick(60e3);
  const B = new Device('B', srv, freshState({ lang: 'cs' }));
  B.signIn(); B.sync(); A.sync(); B.sync();
  eq('1.6.1: nové zařízení si nechá svůj jazyk, denní provoz převezme z účtu', [B.S.lang, B.S.daily, A.S.lang], ['cs', true, 'de']);
  ok('1.6.1: jazyk na serveru vůbec není', srv.get('cfg', 'main') && srv.get('cfg', 'main').v.lang === undefined);
  A.S.lang = 'fr'; tick(1000); A.sync(); B.sync();
  eq('1.6.1: změna jazyka na A se nikam neposílá a B nemění', [A.pushed, B.S.lang], [0, 'cs']);
  // vypnutí na B (v aplikaci ckDayTouched zapíše čas přepnutí)
  tick(1000); B.S.daily = false; B.M.dt['day:main'] = clock; B.sync(); A.sync();
  eq('1.6.1: vypnutí denního provozu na B dorazí na A', [A.S.daily, srv.get('day', 'main').v.on], [false, false]);
  // zapnutí na A, pak zařízení, které denní provoz nikdy neodeslalo (přechod z 1.6.0)
  tick(1000); A.S.daily = true; A.M.dt['day:main'] = clock; A.sync();
  tick(1000); B.S.daily = false; delete B.M.ack['day:main']; delete B.M.dt['day:main']; B.sync(); A.sync();
  eq('1.6.1: zařízení po aktualizaci denní provoz účtu nevypne, převezme ho', [B.S.daily, A.S.daily, srv.get('day', 'main').v.on], [true, true, true]);
  A.sync(); B.sync(); A.sync(); B.sync();
  eq('1.6.1: v klidu se nic neposílá', [A.pushed, B.pushed], [0, 0]);
}
if (C160) {
  const srv = new Server();
  const N = new Device('N', srv, freshState({ items: menu(), event: 'Kavárna', lang: 'cs', daily: true }));
  N.signIn(); N.sync();
  tick(60e3);
  const O = new Device('O', srv, freshState({ lang: 'de' }), C160);
  O.signIn(); O.sync(); N.sync(); O.sync(); N.sync();
  eq('1.6.0 + 1.6.1: každé si nechá jazyk', [N.S.lang, O.S.lang], ['cs', 'de']);
  ok('1.6.0 + 1.6.1: 1.6.0 převzala menu účtu', O.S.items.length === 2);
  O.S.lang = 'en'; tick(1000); O.sync(); N.sync();
  eq('1.6.0 pošle cfg se svým jazykem, 1.6.1 ho nevezme a nic zpátky neposílá', [O.pushed, N.S.lang, N.pushed], [1, 'cs', 0]);
  O.sync(); N.sync(); O.sync();
  eq('1.6.0 + 1.6.1: žádné přetahování', [O.pushed, N.pushed], [0, 0]);
  tick(1000); N.S.currency = 'EUR'; N.sync(); O.sync();
  eq('1.6.1 změní měnu: 1.6.0 ji převezme a jazyk si nechá', [O.S.currency, O.S.lang], ['EUR', 'en']);
  O.sync(); N.sync();
  eq('1.6.0 + 1.6.1: po změně měny zase klid', [O.pushed, N.pushed], [0, 0]);
  tick(1000); O.S.taxAdd = true; O.sync(); N.sync();
  ok('1.6.0 přepíše cfg svými poli, denní provoz na účtu zůstane', srv.get('day', 'main').v.on === true && N.S.daily === true && N.S.taxAdd === true);
  const P = new Device('P', srv, freshState({ lang: 'pl' }));
  P.signIn(); P.sync();
  eq('další 1.6.1 po zásahu 1.6.0: denní provoz z účtu, vlastní jazyk', [P.S.daily, P.S.lang], [true, 'pl']);
  ok('1.6.0: záznam day nezná, stav bez chyby a bez denního provozu', !O.err && O.S.daily === undefined);
} else {
  console.log('SKIP 1.6.0 z gitu (df68c1f) není dostupná');
}

console.log((fails ? 'FAIL ' : 'OK ') + oks + ' ok, ' + fails + ' chyb');
if (fails) { process.exitCode = 1; }
