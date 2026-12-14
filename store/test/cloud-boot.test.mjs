// Celá aplikace (blok APP z tapkasa/index.html) v Node s napodobeným
// prohlížečem: start nesmí spadnout, a to ani s účtem a uzavřenou akcí,
// která přišla ze serveru s nebezpečným obsahem. Do sítě nejde nic
// (fetch odmítne). Spuštění: node store/test/cloud-boot.test.mjs tapkasa/index.html
import fs from 'node:fs';
import vm from 'node:vm';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
const seg = src.slice(src.indexOf('<!-- APP:START -->'), src.indexOf('<!-- APP:END -->'));
let code = seg.slice(seg.indexOf('<script>') + 8, seg.lastIndexOf('</script>'));
// funkce z IIFE ven, jen pro test
const tail = code.lastIndexOf('})();');
code = code.slice(0, tail) +
  'window.__T = { render: render, renderStats: renderHistory, ckStatus: ckStatus, acctBlock: acctBlock,' +
  ' acoutSheet: acoutSheet, acswitchSheet: acswitchSheet, cloudAction: cloudAction, docBody: docBody, cloudBase: cloudBase,' +
  ' st: function () { return state; }, setSheet: function (s) { sheet = s; }, getSheet: function () { return sheet; }, ckHoldFor: ckHoldFor, ckApply: ckApply, cm: function () { return cm; },' +
  ' acctSheet: acctSheet, cloudMailAdded: cloudMailAdded, ckErrText: ckErrText, ckFail: ckFail,' +
  ' ckMeLoad: ckMeLoad, ckMeDue: ckMeDue, ck: function () { return ck; }, toast: function () { return toast; }, tourWanted: tourWanted, closeAsk: closeAsk, acswitchSheetHtml: acswitchSheet, textSheet: function (sh) { sheet = sh; return render(); }, lastHtml: function () { return document.body.innerHTML; } };\n' +
  code.slice(tail);

let fails = 0, oks = 0;
const ok = (name, cond, info) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name, info === undefined ? '' : String(info).slice(0, 300)); } };

function boot(store, loc, extra) {
  const html = { last: '' };
  const el = () => new Proxy(function () {}, {
    get(t, k) {
      if (k === 'innerHTML') { return html.last; }
      if (k === 'style' || k === 'dataset' || k === 'classList') { return new Proxy({}, { get: (o, kk) => (kk === 'contains' ? () => false : typeof kk === 'string' && /^(add|remove|toggle|setProperty)$/.test(kk) ? () => {} : o[kk]), set: () => true }); }
      if (k === 'children' || k === 'childNodes') { return []; }
      if (k === 'firstChild' || k === 'firstElementChild' || k === 'lastElementChild' || k === 'parentNode' || k === 'nextSibling' || k === 'offsetParent') { return null; }
      if (k === 'value' || k === 'textContent') { return ''; }
      if (k === 'getBoundingClientRect') { return () => ({ top: 0, left: 0, width: 100, height: 100, right: 100, bottom: 100 }); }
      if (k === 'querySelectorAll' || k === 'getElementsByTagName' || k === 'getElementsByClassName') { return () => []; }
      if (k === 'querySelector' || k === 'closest') { return () => null; }
      if (k === 'getAttribute') { return () => null; }
      if (typeof k === 'string' && /^(scroll|client|offset)(Top|Left|Width|Height)$/.test(k)) { return 0; }
      return () => {};
    },
    set(t, k, v) { if (k === 'innerHTML') { html.last = String(v); } return true; },
    apply() { return undefined; }
  });
  const ls = {
    getItem: (k) => (store.has(k) ? store.get(k) : null),
    setItem: (k, v) => { store.set(k, String(v)); },
    removeItem: (k) => { store.delete(k); },
    key: (i) => [...store.keys()][i] || null,
    get length() { return store.size; }
  };
  const listeners = {};
  const doc = {
    readyState: 'complete', visibilityState: 'visible', hidden: false, title: '',
    documentElement: el(), body: el(), head: el(), activeElement: null,
    getElementById: () => el(), querySelector: () => el(), querySelectorAll: () => [], createElement: () => el(),
    createElementNS: () => el(), createTextNode: () => el(),
    addEventListener: (t, f) => { (listeners[t] = listeners[t] || []).push(f); }, removeEventListener: () => {},
    execCommand: () => false, fonts: { ready: Promise.resolve() }
  };
  const timers = [];
  const win = {
    document: doc, localStorage: ls, sessionStorage: ls, location: loc,
    navigator: { userAgent: 'Node', language: 'cs-CZ', languages: ['cs-CZ'], onLine: true, maxTouchPoints: 0, serviceWorker: undefined },
    addEventListener: () => {}, removeEventListener: () => {},
    setTimeout: (f, ms) => { timers.push(f); return timers.length; }, clearTimeout: () => {},
    setInterval: () => 0, clearInterval: () => {},
    requestAnimationFrame: () => 0, cancelAnimationFrame: () => {},
    matchMedia: () => ({ matches: false, addEventListener() {}, addListener() {} }),
    getComputedStyle: () => new Proxy({}, { get: () => '' }),
    fetch: () => Promise.reject(new Error('síť v testu není')),
    history: { replaceState() {} }, screen: { width: 400, height: 800 }, innerWidth: 400, innerHeight: 800, devicePixelRatio: 2,
    crypto: globalThis.crypto, TextEncoder, URLSearchParams, Intl, Date, Math, JSON, Promise, console,
    speechSynthesis: undefined, indexedDB: undefined, Capacitor: undefined
  };
  Object.assign(win, extra || {});
  win.window = win; win.self = win; win.globalThis = win;
  const ctx = vm.createContext(win);
  vm.runInContext(code, ctx, { filename: 'tapkasa-app.js' });
  return { win, html, timers };
}

const LOC = { protocol: 'https:', hostname: 'tapkasa.deriverge.com', host: 'tapkasa.deriverge.com', origin: 'https://tapkasa.deriverge.com', pathname: '/', search: '', hash: '', href: 'https://tapkasa.deriverge.com/' };

// 1. čistý start
{
  let b = null, err = null;
  try { b = boot(new Map(), LOC); } catch (e) { err = e; }
  ok('start: čerstvá instalace bez chyby', b && !err, err && err.stack);
}

// 2. přihlášený, s uzavřenou akcí z účtu s nebezpečným obsahem
{
  const store = new Map();
  const evil = '<img src=x onerror=alert(1)>';
  const sale = { id: 's1', no: 1, ts: Date.now() - 86400000, updatedAt: Date.now() - 86400000, method: 'cash', total: 50, status: 'served', ev: 'e1',
    lines: [{ name: evil, price: 50, qty: 1, color: 'cervena', vat: '', ready: 1 }] };
  const st = { v: 3, event: 'Trh', evId: 'e1', items: [{ id: 'i1', name: 'Káva', price: 50, color: 'cervena' }], sales: [], archives: [], parked: [],
    setup: true, tourDone: true, lang: 'cs', currency: 'CZK', mode: 'kasa', savedAt: 1 };
  store.set('kavakasa.v1', JSON.stringify(st));
  store.set('kavakasa.v1.cloud', JSON.stringify({ since: 5, ack: {}, dt: {}, x: {}, wait: {}, skip: {}, cl: {}, full: false, tok: 't', uid: 'uAbc',
    user: { id: 'uAbc', email: evil }, at: Date.now() - 60000, skew: 0, hold: Date.now() + 3600000, holdSt: 'slow' }));
  store.set('kavakasa.v1.cloud.base', 'https://evil.example');
  let b = null, err = null;
  try { b = boot(store, LOC); } catch (e) { err = e; }
  ok('start: přihlášený bez chyby', b && !err, err && err.stack);
  if (b) {
    const T = b.win.__T;
    ok('adresa serveru: na veřejném webu přesměrovat nejde', T.cloudBase() === 'https://deriverge-cloud.deriverge-gateway.workers.dev', T.cloudBase());
    const head = { a: { id: 'Z1', closedAt: Date.now() - 3600000, event: evil, total: '100', cash: evil, card: 0, count: evil, items: [{ name: evil, price: 1, qty: evil, sum: 1 }] }, n: 1, cnt: 1, k: 9 };
    const R = T.ckApply(T.st(), T.cm(), [{ c: 'ac', id: 'Z1:0', u: 9, d: 0, v: { k: 9, i: 0, sales: [sale] } }, { c: 'ah', id: 'Z1', u: 9, d: 0, v: head }], {}, Date.now());
    ok('archiv z účtu přidán', R.archNew === 1);
    let h = '', e2 = null;
    try { h = T.renderStats(); } catch (e) { e2 = e; }
    ok('výpis uzavřených akcí bez chyby', !e2, e2 && e2.stack);
    ok('výpis uzavřených akcí bez značek ze serveru', h.indexOf('<img') < 0 && h.indexOf('&lt;img') >= 0, h.slice(0, 200));
    let d = null, e3 = null;
    try { d = T.docBody('', '', ''); } catch (e) { e3 = e; }
    ok('doklad z uzavřené akce bez chyby', !e3 && d && typeof d.text === 'string', e3 && e3.stack);
    let st2 = null;
    try { st2 = T.ckStatus(); } catch (e) { st2 = e; }
    ok('stav účtu po limitu 429: klidná zpráva jako běžný stav', st2 && st2.on === true && /později/.test(st2.t) && /Naposledy/.test(st2.t) && !/nepovedla|chyb/i.test(st2.t), st2 && (st2.t || st2.stack));
    let ab = '';
    try { ab = T.acctBlock(); } catch (e) { ab = 'ERR ' + e.stack; }
    ok('blok účtu: e-mail ze serveru escapovaný', ab.indexOf('<img') < 0 && ab.indexOf('ERR') !== 0, ab.slice(0, 300));
    let so = '';
    try { T.setSheet({ step: 'acout', kind: 'out', n: 3, sales: 2 }); so = T.acoutSheet(); } catch (e) { so = 'ERR ' + e.stack; }
    ok('odhlášení s neodeslanými: počet a nabídka synchronizace', /2/.test(so) && /data-ac="syncfirst"/.test(so) && /data-ac="leave"/.test(so), so);
    let sw = '';
    try { T.setSheet({ step: 'acswitch', tok: 'x', user: { id: 'u2', email: evil } }); sw = T.acswitchSheet(); } catch (e) { sw = 'ERR ' + e.stack; }
    ok('jiný účet: tři možnosti, e-mail escapovaný', /data-ac="clean"/.test(sw) && /data-ac="merge"/.test(sw) && sw.indexOf('<img') < 0, sw);
    // tombola v účtu uložená není: dokud běží, zařízení o svá data přijít nesmí
    let sr = '', kept = null;
    try {
      T.st().raffle = { v: 1, id: 'r1', ev: 'e1', item: 'i1', name: 'Los', prizes: [{ id: 'p1', name: 'Dort', qty: 1 }], asg: [], ranges: [], wins: [], skips: [] };
      T.setSheet({ step: 'acswitch', tok: 'x', user: { id: 'u2', email: 'a@b.cz' } });
      sr = T.acswitchSheet();
      T.cloudAction('clean');
      kept = T.st().raffle && T.getSheet() && T.getSheet().step === 'acswitch';
      T.st().raffle = null;
    } catch (e) { sr = 'ERR ' + e.stack; }
    ok('jiný účet s rozběhnutou tombolou: začít s daty účtu se nenabízí', !/data-ac="clean"/.test(sr) && /data-ac="merge"/.test(sr) && /data-ac="nomerge"/.test(sr), sr);
    ok('jiný účet s rozběhnutou tombolou: ani přímá akce tombolu nesmaže', kept === true, kept);
    let rr = null;
    try { T.setSheet(null); T.render(); rr = true; } catch (e) { rr = e; }
    ok('vykreslení bez chyby', rr === true, rr && rr.stack);
  }
}

// 3. místní vývojový server: adresa serveru jde přesměrovat
{
  const store = new Map();
  store.set('kavakasa.v1.cloud.base', 'http://127.0.0.1:8787');
  const b = boot(store, { protocol: 'http:', hostname: '127.0.0.1', host: '127.0.0.1:8080', origin: 'http://127.0.0.1:8080', pathname: '/', search: '', hash: '', href: 'http://127.0.0.1:8080/' });
  ok('adresa serveru: na místním vývojovém serveru přesměrovat jde', b.win.__T.cloudBase() === 'http://127.0.0.1:8787', b.win.__T.cloudBase());
  const store2 = new Map();
  store2.set('kavakasa.v1.cloud.base', 'http://127.0.0.1:8787');
  const b2 = boot(store2, { protocol: 'https:', hostname: 'localhost', host: 'localhost', origin: 'https://localhost', pathname: '/', search: '', hash: '', href: 'https://localhost/' });
  ok('adresa serveru: v aplikaci (https://localhost) ne', b2.win.__T.cloudBase() === 'https://deriverge-cloud.deriverge-gateway.workers.dev', b2.win.__T.cloudBase());
}

// 4. odhlášení RevenueCat neodhlašuje; přidání e-mailu k účtu
const signedIn = (user, extra) => {
  const store = new Map();
  store.set('kavakasa.v1', JSON.stringify({ v: 3, event: 'Trh', evId: 'e1', items: [{ id: 'i1', name: 'Káva', price: 50, color: 'cervena' }], sales: [], archives: [], parked: [],
    setup: true, tourDone: true, lang: 'cs', currency: 'CZK', mode: 'kasa', savedAt: 1 }));
  store.set('kavakasa.v1.cloud', JSON.stringify({ since: 0, ack: {}, dt: {}, x: {}, wait: {}, skip: {}, cl: {}, full: false, tok: 't', uid: 'uAbc',
    user, at: Date.now() - 60000, skew: 0 }));
  return boot(store, LOC, extra);
};
{
  let outs = 0;
  const b = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] }, { __kasaAccountOut: () => { outs++; }, __kasaAccount: () => {} });
  b.win.__T.cloudAction('out');
  // nic ještě nebylo odesláno: nejdřív nabídka synchronizace, pak „Přesto se odhlásit“
  ok('odhlášení: s neodeslanými změnami nejdřív otázka', b.win.__T.getSheet() && b.win.__T.getSheet().step === 'acout');
  b.win.__T.cloudAction('leave');
  ok('odhlášení: hotovo, data zůstala', !b.win.__T.cm().tok && b.win.__T.st().items.length === 1);
  ok('odhlášení: RevenueCat se neodhlašuje', outs === 0 && b.win.__KASA_ACCOUNT_ID__ === '');
  const billing = fs.readFileSync(new URL('../../mobile/billing.js', import.meta.url), 'utf8');
  ok('most: billing.js nevolá logOut ani __kasaAccountOut', !/logOut|__kasaAccountOut/.test(billing) && !/__kasaAccountOut/.test(src));
}
{
  const evil = '<b>x</b>@privaterelay.appleid.com';
  const b = signedIn({ id: 'uAbc', email: evil, providers: ['apple'] });
  const T = b.win.__T;
  // dokud server neumí posílat kódy e-mailem, přidání e-mailu se nenabízí
  const ab0 = T.acctBlock();
  ok('účet přes Apple, server bez e-mailů: přidání e-mailu se nenabízí', /Přihlašování: Apple/.test(ab0) && !/data-ac="addmail"/.test(ab0), ab0);
  T.cm().cfgc = { p: { email: true, apple: true, apple_web: false, google: false }, at: Date.now() };
  const ab = T.acctBlock();
  ok('účet přes Apple: ukazuje cestu přihlášení a nabídku e-mailu', /Přihlašování: Apple/.test(ab) && /data-ac="addmail"/.test(ab) && ab.indexOf('<b>x') < 0, ab);
  T.cloudAction('addmail');
  const sh = T.getSheet();
  ok('přidání e-mailu: krok s adresou', sh && sh.step === 'acct' && sh.add === true && /id="acMail"/.test(T.acctSheet()), JSON.stringify(sh));
  // od sloučení účtů (13. 12.) znamená email_taken jen „tuhle adresu přidat nejde“, přihlásit se s ní nepomůže
  const tk = T.ckErrText({ code: 'email_taken', status: 409 });
  ok('přidání e-mailu: obsazená adresa srozumitelně a bez rady přihlásit se s ní', /přidat nejde/.test(tk) && !/přihlas/i.test(tk), tk);
  ok('429 s krátkým čekáním: minuty', /za 5 min/.test(T.ckErrText({ code: 'rate_limited', status: 429, data: { retry_after: 300 } })));
  const lt = T.ckErrText({ code: 'rate_limited', status: 429, data: { retry_after: 50000 } });
  ok('429 s dlouhým čekáním (sloučení, denní limit): jen později', /později/.test(lt) && !/min/.test(lt), lt);
  sh.mail = 'novy@example.com';
  T.cloudMailAdded({ user: { id: 'uAbc', email: 'novy@example.com', providers: ['apple', 'email', '<x>'] } });
  ok('přidání e-mailu: uživatel uložený s adresou a cestami', T.cm().user.email === 'novy@example.com' && T.cm().user.providers.join() === 'email,apple' && T.getSheet() === null,
    JSON.stringify(T.cm().user));
  const ab2 = T.acctBlock();
  ok('po přidání: adresa vidět, nabídka zmizí', /novy@example.com/.test(ab2) && /Přihlašování: e-mail, Apple/.test(ab2) && !/data-ac="addmail"/.test(ab2), ab2);
  let bad = null;
  try { T.cloudMailAdded({ user: { id: 'cizi', email: 'x@y.cz' } }); } catch (e) { bad = e; }
  ok('přidání e-mailu: odpověď pro jiného uživatele se nepoužije', bad && T.cm().user.email === 'novy@example.com');
  const b2 = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email', 'google'] });
  ok('účet s e-mailem: žádná nabídka', !/data-ac="addmail"/.test(b2.win.__T.acctBlock()));
}
{
  // sloučení účtů: jiná hláška a hned synchronizace
  const calls = [];
  const fetch = (url, opt) => { calls.push(String(url)); return Promise.reject(new Error('síť v testu není')); };
  const b = signedIn({ id: 'uAbc', email: 'x@privaterelay.appleid.com', providers: ['apple'] }, { fetch });
  const T = b.win.__T;
  T.cm().cfgc = { p: { email: true, apple: true, apple_web: false, google: false }, at: Date.now() };
  T.setSheet({ step: 'acct', add: true, ph: 'code', mail: 'stary@example.com', code: '123456' });
  T.ck().netAt = Date.now();
  T.cloudMailAdded({ user: { id: 'uAbc', email: 'stary@example.com', providers: ['apple', 'email'] }, merged: true });
  const tt = T.toast() && T.toast().text;
  ok('sloučení: hláška o sloučení a stahování dat', /sloučené/.test(tt) && /stahují/.test(tt) && /stary@example.com/.test(tt), tt);
  ok('sloučení: uživatel uložený, okno zavřené', T.cm().user.email === 'stary@example.com' && T.getSheet() === null);
  ok('sloučení: synchronizace hned (ne až při dalším dotazu za minuty)', T.ck().netAt === 0 && (T.ck().busy || calls.some((u) => /\/v1\/sync\/tapkasa/.test(u)) || b.timers.length > 0), JSON.stringify(calls));
  const b2 = signedIn({ id: 'uAbc', email: 'x@privaterelay.appleid.com', providers: ['apple'] });
  b2.win.__T.setSheet({ step: 'acct', add: true, ph: 'code', mail: 'novy@example.com' });
  b2.win.__T.ck().netAt = 12345;
  b2.win.__T.cloudMailAdded({ user: { id: 'uAbc', email: 'novy@example.com', providers: ['apple', 'email'] } });
  const b3 = signedIn({ id: 'uAbc', email: 'jana@icloud.com', providers: ['apple'] });
  b3.win.__T.setSheet({ step: 'acct', add: true, ph: 'code', mail: 'stanek@example.com' });
  b3.win.__T.cloudMailAdded({ user: { id: 'uAbc', email: 'jana@icloud.com', providers: ['apple', 'email'] }, merged: true });
  ok('sloučení u Apple s vlastní adresou: hláška jmenuje přidanou adresu', /stanek@example.com/.test(b3.win.__T.toast().text) && !/icloud/.test(b3.win.__T.toast().text), b3.win.__T.toast().text);
  ok('bez sloučení: obvyklá hláška, žádná synchronizace navíc', /je přidaný/.test(b2.win.__T.toast().text) && b2.win.__T.ck().netAt === 12345, b2.win.__T.toast().text);
}

// občasné načtení uživatele (GET /v1/me): po spuštění, pak nejvýš jednou za 12 hodin
const tick = () => new Promise((r) => setTimeout(r, 0));
const meFetch = (calls, reply) => (url, opt) => {
  calls.push(String(url));
  if (/\/v1\/me$/.test(String(url))) { return reply(); }
  return Promise.reject(new Error('síť v testu není'));
};
const okRes = (body, status) => Promise.resolve({ ok: (status || 200) < 300, status: status || 200, text: () => Promise.resolve(JSON.stringify(body)) });
{
  const calls = [];
  const fresh = { user: { id: 'uAbc', email: 'novy@example.com', providers: ['apple', 'email'] } };
  const b = signedIn({ id: 'uAbc', email: 'x@privaterelay.appleid.com', providers: ['apple'] }, { fetch: meFetch(calls, () => okRes(fresh)) });
  const T = b.win.__T;
  await tick(); await tick();
  const n0 = calls.filter((u) => /\/v1\/me$/.test(u)).length;
  ok('/v1/me: po spuštění se zeptá jednou', n0 === 1, JSON.stringify(calls));
  ok('/v1/me: nová adresa a cesty přihlášení uložené', T.cm().user.email === 'novy@example.com' && T.cm().user.providers.join() === 'email,apple', JSON.stringify(T.cm().user));
  T.cm().cfgc = { p: { email: true, apple: true, apple_web: false, google: false }, at: Date.now() };
  const ab = T.acctBlock();
  ok('/v1/me: Přidat e-mail se už nenabízí, vidět nová adresa', !/data-ac="addmail"/.test(ab) && /novy@example.com/.test(ab), ab);
  T.ckMeLoad(); T.ckMeLoad(); await tick();
  ok('/v1/me: v rámci 12 hodin znovu ne', calls.filter((u) => /\/v1\/me$/.test(u)).length === 1);
  T.ck().meAt = Date.now() - 12 * 3600000 - 1000;
  T.ckMeLoad(); await tick();
  ok('/v1/me: po 12 hodinách znovu', calls.filter((u) => /\/v1\/me$/.test(u)).length === 2);
  ok('ckMeDue: hodiny zařízení šly zpátky = zeptat se', T.ckMeDue(1000, 5000, 0) === true && T.ckMeDue(5000 + 3600000, 5000, 0) === false);
}
{
  // bez spojení: nic se nezmění, odhlášení ne, další pokus až za 15 minut
  const calls = [];
  const b = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] }, { fetch: meFetch(calls, () => Promise.reject(new Error('offline'))) });
  const T = b.win.__T;
  await tick(); await tick();
  T.ckMeLoad(); await tick();
  ok('/v1/me bez spojení: přihlášení i uživatel zůstanou, hned znovu se nezkouší', T.cm().tok === 't' && T.cm().user.email === 'a@b.cz' &&
    calls.filter((u) => /\/v1\/me$/.test(u)).length === 1, JSON.stringify(calls));
  T.ck().meFail = Date.now() - 16 * 60000;
  T.ckMeLoad(); await tick();
  ok('/v1/me bez spojení: po 15 minutách další pokus', calls.filter((u) => /\/v1\/me$/.test(u)).length === 2);
}
{
  // 401: relace skončila (třeba druhý účet sloučený do jiného), data zůstávají
  const calls = [];
  const b = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] }, { fetch: meFetch(calls, () => okRes({ error: 'unauthorized' }, 401)) });
  const T = b.win.__T;
  await tick(); await tick();
  ok('/v1/me 401: odhlášeno jako jinde, data zůstala', !T.cm().tok && T.cm().expired === true && T.st().items.length === 1);
}
{
  // jiný uživatel v odpovědi: nepoužít
  const calls = [];
  const b = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] }, { fetch: meFetch(calls, () => okRes({ user: { id: 'cizi', email: 'x@y.cz', providers: ['email'] } })) });
  await tick(); await tick();
  ok('/v1/me: odpověď pro jiného uživatele se nepoužije', b.win.__T.cm().user.email === 'a@b.cz');
}
{
  // nepřihlášený se neptá
  const calls = [];
  boot(new Map(), LOC, { fetch: meFetch(calls, () => okRes({})) });
  await tick();
  ok('/v1/me: bez přihlášení se neptá', !calls.some((u) => /\/v1\/me$/.test(u)), JSON.stringify(calls));
}
{
  // limit odesílání po přihlášení: běžný stav, ne chyba
  const b = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] });
  const T = b.win.__T;
  T.ckFail({ code: 'slow_down', status: 429, data: { retry_after: 3600 } });
  const st = T.ckStatus();
  ok('429 po přihlášení: zelený stav a klidný text', st.on === true && /zbytek se nahraje později/.test(st.t) && !/nepovedla/.test(st.t), st.t);
}
{
  // nápověda pro Apple: na webu ano, v aplikaci pro iPhone ne
  const wT = boot(new Map(), LOC).win.__T;
  // účet se nepřihlášenému nabízí, až když server potvrdí aspoň jednu cestu přihlášení
  ok('odhlášeno na webu, server nic nepotvrdil: účet se nenabízí', wT.acctBlock() === '', wT.acctBlock());
  wT.cm().cfgc = { p: { email: false, apple: true, apple_web: false, google: false }, at: Date.now() };
  ok('odhlášeno na webu, server umí jen Apple v iPhonu: účet se nenabízí', wT.acctBlock() === '', wT.acctBlock());
  wT.cm().cfgc = { p: { email: true, apple: true, apple_web: false, google: false }, at: Date.now() };
  const web = wT.acctBlock();
  ok('odhlášeno na webu, e-mail zapnutý: tlačítko e-mailu', /data-ac="open"/.test(web), web);
  ok('odhlášeno na webu: nápověda pro Apple z iPhonu', /přidejte e-mail/.test(web), web);
  const ios = boot(new Map(), LOC, { Capacitor: { isNativePlatform: () => true, getPlatform: () => 'ios' } }).win.__T.acctBlock();
  ok('odhlášeno v aplikaci pro iPhone: bez nápovědy', !/přidejte e-mail/.test(ios));
}

{
  // průvodce: sám jen pro toho, kdo ještě neprodával (1.6.1: vyskakoval po
  // prázdném menu a prvních prodejích, i po přihlášení k účtu s tržbami)
  const store = new Map();
  store.set('kavakasa.v1', JSON.stringify({ v: 3, event: 'Trh', evId: 'e1', items: [{ id: 'i1', name: 'Káva', price: 50, color: 'cervena' }], sales: [], archives: [], parked: [],
    setup: true, tourDone: false, lang: 'cs', currency: 'CZK', mode: 'kasa', savedAt: 1 }));
  const T = boot(store, LOC).win.__T;
  ok('průvodce: nový uživatel s položkami ano', T.tourWanted() === true);
  T.st().sales.push({ id: 's1', no: 1, ts: Date.now(), method: 'cash', total: 50, status: 'served', lines: [] });
  ok('průvodce: po prvním prodeji v témže spuštění už ne', T.tourWanted() === false);
  T.st().sales.length = 0;
  T.st().archives.push({ id: 'Z1', closedAt: Date.now(), total: 50, items: [] });
  ok('průvodce: s uzavřeným dnem nebo akcí (třeba z účtu) ne', T.tourWanted() === false);
  T.st().archives.length = 0;
  T.st().items.length = 0;
  ok('průvodce: s prázdným menu ne', T.tourWanted() === false);
}

{
  // uzávěrka s nevydanými objednávkami: potvrzení řekne kolik jich z fronty zmizí
  const mk = (st) => ({ id: 's' + Math.random().toString(36).slice(2, 8), no: 1, ts: Date.now(), updatedAt: Date.now(), method: 'cash', total: 50, status: st, ev: 'e1',
    lines: [{ name: 'Káva', price: 50, qty: 1, color: 'cervena', vat: '', ready: st === 'served' ? 1 : 0 }] });
  const store = new Map();
  store.set('kavakasa.v1', JSON.stringify({ v: 3, event: 'Kavárna', evId: 'e1', items: [{ id: 'i1', name: 'Káva', price: 50, color: 'cervena' }],
    sales: [mk('open'), mk('served'), mk('open')], archives: [], parked: [], setup: true, tourDone: true, lang: 'cs', currency: 'CZK', mode: 'kasa', daily: true, savedAt: 1 }));
  const T = boot(store, LOC).win.__T;
  const cx = T.closeAsk();
  ok('uzávěrka dne: potvrzení řekne počet nevydaných objednávek', cx[0] === 'Uzavřít den' && /nevydané objednávky: 2\./.test(cx[1]) && /účtenky zůstanou/.test(cx[1]), cx[1]);
  T.st().sales.forEach((x) => { x.status = 'served'; });
  ok('uzávěrka bez nevydaných: bez věty o frontě', !/fronty/.test(T.closeAsk()[1]), T.closeAsk()[1]);
  T.st().daily = false; T.st().sales[0].status = 'open'; T.st().lang = 'de';
  const cd = T.closeAsk();
  ok('uzávěrka akce, německy: věta o frontě i tady', /Warteschlange: 1\./.test(cd[1]), cd[1]);
  // „Sloučit a přihlásit“ je hlavní tlačítko, ne nebezpečná akce
  T.st().lang = 'cs';
  T.setSheet({ step: 'acswitch', tok: 'x', user: { id: 'u2', email: 'a@b.cz' } });
  const sw = T.acswitchSheetHtml();
  ok('jiný účet: Sloučit a přihlásit bez varovné barvy', /class="btn-done" data-ac="merge"/.test(sw) && !/warn[^>]*data-ac="merge"/.test(sw), sw);
}
{
  // záloha ve webové verzi: Uložit soubor jako hlavní, kopírování jako druhá možnost
  const T = signedIn({ id: 'uAbc', email: 'a@b.cz', providers: ['email'] }).win.__T;
  let h = '';
  try { T.textSheet({ step: 'text', backup: true, title: 'Záloha dat', body: '{"v":3}' }); h = T.lastHtml(); } catch (e) { h = 'ERR ' + e.stack; }
  ok('záloha na webu: tlačítko Uložit zálohu do souboru a Zkopírovat', /data-backupfile="web"[^>]*>Uložit zálohu do souboru/.test(h) && /class="btn-ghost" data-copytext="1"/.test(h), h.slice(0, 400));
}

console.log((fails ? 'FAIL ' : 'OK ') + oks + ' ok, ' + fails + ' chyb');
if (fails) { process.exitCode = 1; }
