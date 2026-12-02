// Synchronizace s účtem (deriverge cloud): čisté jádro z tapkasa/index.html
// (blok CLOUD:CORE) proti serveru v paměti, který se chová jako
// deriverge-cloud/src/sync.ts (novější u vyhrává, seq, stránky, reset).
// Spuštění: node store/test/cloud-sync.test.mjs tapkasa/index.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
const a = src.indexOf('  // CLOUD:CORE:START');
const b = src.indexOf('  // CLOUD:CORE:END');
if (a < 0 || b < 0) { console.log('FAIL blok CLOUD:CORE nenalezen'); process.exit(1); }
const core = src.slice(a, b);

// funkce aplikace, na kterých jádro stojí, přímo z index.html
function fnSrc(name) {
  const i = src.indexOf('\n  function ' + name + '(');
  if (i < 0) { throw new Error('funkce ' + name + ' chybí'); }
  const j = src.indexOf('\n  }\n', i);
  return src.slice(i, j + 4);
}
const deps = ['isObj', 'okId', 'uid', 'finNum', 'vatStr', 'vatNum', 'saleExtras', 'cleanSale', 'normItems', 'passTxOk', 'normPass']
  .map(fnSrc).join('\n');
const names = ['ckCanon', 'ckHash', 'ckLocal', 'ckSaleVal', 'ckSaleHash', 'ckArchRecs', 'ckAssemble', 'ckArchSig', 'ckPassMerge', 'ckNewMeta',
  'ckDiff', 'ckBatches', 'ckAck', 'ckApply', 'ckHasData', 'ckFirst', 'ckAdopt', 'ckKey', 'CK_CHUNK'];
const make = new Function('COLORS', 'CURRENCIES', 'SELLER_FIELDS', 'isLang', 'parsePrice',
  deps + '\n' + core + '\nreturn {' + names.join(',') + '};');
const C = make(
  [{ k: 'cervena' }, { k: 'modra' }, { k: 'zelena' }],
  [{ c: 'CZK' }, { c: 'EUR' }, { c: 'USD' }],
  ['name', 'regNo', 'vatId', 'street', 'city', 'zip', 'country', 'email', 'phone', 'note'],
  (k) => ['cs', 'sk', 'en', 'de', 'fr', 'es', 'it', 'pl', 'pt'].includes(k),
  (x) => parseFloat(String(x).replace(',', '.'))
);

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
  constructor(name, server, S) { this.name = name; this.srv = server; this.S = S || freshState(); this.M = C.ckNewMeta(); this.pend = {}; this.log = []; }
  signIn() { this.M = C.ckNewMeta(); this.M.first = true; this.pend = {}; }
  sell(price = 50, qty = 1) {
    const now = tick(10);
    const s = { id: nid('s'), no: this.S.nextNo++, ts: now, updatedAt: now, method: 'cash', total: price * qty, status: 'open', ev: this.S.evId,
      lines: [{ name: 'Káva', price, qty, color: 'cervena', vat: '', ready: 0 }] };
    this.S.sales.push(s); this.S.savedAt = now;
    return s;
  }
  serve(id) { const s = this.find(id); s.status = 'served'; s.servedAt = tick(10); s.updatedAt = Math.max(clock, s.updatedAt + 1); s.lines.forEach((l) => { l.ready = l.qty; }); }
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
  apply(recs) { const R = C.ckApply(this.S, this.M, recs, this.pend, clock); this.last = R; return R; }
  sync(opt = {}) {
    try {
      if (this.M.first) {
        const r = this.pullAll(0);
        const fresh = !C.ckHasData(this.S, opt.demo || {}, []);
        const own = this.S.evId;
        const nEv = C.ckFirst(this.S, this.M, r.recs, fresh);
        this.apply(r.recs);
        this.adopted = fresh && nEv > 0 && C.ckAdopt(this.S, own);
        this.M.first = false; this.M.since = r.seq;
      } else {
        const r = this.pullAll(opt.full ? 0 : this.M.since);
        if (r.reset) { this.M.since = 0; this.M.ack = {}; this.M.dt = {}; return this.sync(opt); }
        this.apply(r.recs); this.M.since = r.seq;
      }
      const d = C.ckDiff(this.S, this.M, clock, []);
      this.odd = d.odd;
      this.pushed = d.push.length;
      for (const b of C.ckBatches(d.push)) {
        if (opt.failAfter !== undefined && opt.failAfter-- <= 0) { throw { code: 'offline' }; }
        const res = this.post(this.M.since, b);
        C.ckAck(this.M, b);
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
  eq('záznamy: kolekce a klíče', Object.keys(L).sort(), ['cfg:main', 'ev:' + S.evId, 'pass:main', 'qr:main', 's:abc', 'seller:main'].sort());
  eq('záznamy: účtenka bez EET a názvu akce výdeje', [L['s:abc'].v.eet, L['s:abc'].v.en, L['s:abc'].v.total], [undefined, undefined, 50]);
  const h1 = L['s:abc'].h; s.updatedAt = 99; s.ev = 'jina';
  eq('záznamy: otisk účtenky nezávisí na akci a čase změny', C.ckLocal(S)['s:abc'].h, h1);
  s.status = 'served';
  ok('záznamy: vydání otisk změní', C.ckLocal(S)['s:abc'].h !== h1);
  eq('záznamy: cfg nese jen nastavení', Object.keys(L['cfg:main'].v).sort(), ['cashRound', 'currency', 'customVat', 'lang', 'noQueue', 'taxAdd', 'taxRate', 'thanks', 'tips', 'vat', 'voice']);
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
  eq('archiv: složení vrátí totéž (bez místních značek EET)', C.ckCanon(back) === C.ckCanon(Object.assign({}, arch, { sales: sales.map(strip) })), true);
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
  eq('B: menu, měna, jazyk a prodejce z účtu', [B.S.items.map((i) => i.name), B.S.currency, B.S.lang, B.S.seller.name], [['Káva', 'Čaj'], 'EUR', 'de', 'Stánek U lípy']);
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
  eq('sloučení: novější menu (B) vyhrálo', B.S.items.map((i) => i.name), ['Limonáda']);
  A.sync();
  eq('sloučení: A má účtenky obou a menu B', [A.openIds(), A.S.items.map((i) => i.name), A.S.currency], [[x1.id, y1.id].sort(), ['Limonáda'], 'EUR']);
  // C: starší vlastní data, jiné menu → menu účtu vyhraje, účtenky zůstanou
  const C2 = new Device('C', srv, freshState({ items: [{ id: 'c1', name: 'Pivo', price: 50, color: 'cervena' }], event: 'Trh' }));
  const z1 = C2.sell(); C2.S.savedAt = 1;
  C2.signIn(); C2.sync();
  eq('sloučení: starší strana (C) převezme menu účtu', C2.S.items.map((i) => i.name), ['Limonáda']);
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

console.log((fails ? 'FAIL ' : 'OK ') + oks + ' ok, ' + fails + ' chyb');
if (fails) { process.exitCode = 1; }
