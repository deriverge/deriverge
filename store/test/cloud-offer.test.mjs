// Nabídka účtu podle toho, co server právě umí (GET /v1/config): funkce ckProviders,
// ckMailOn a ckOffered přímo z tapkasa/index.html.
// Spuštění: node store/test/cloud-offer.test.mjs tapkasa/index.html
import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2] || 'tapkasa/index.html', 'utf8');
function fnSrc(name) {
  const i = src.indexOf('\n  function ' + name + '(');
  if (i < 0) { throw new Error('funkce ' + name + ' chybí'); }
  const one = src.indexOf('}\n', i), block = src.indexOf('\n  }\n', i);
  // jednořádková funkce končí na svém řádku, víceřádková až na „  }“
  const nl = src.indexOf('\n', i + 1);
  return src.slice(i, src.slice(i, nl).trim().endsWith('}') ? nl + 1 : block + 4);
}
const code = ['isObj', 'cloudOn', 'ckProviders', 'ckMailOn', 'ckOffered'].map(fnSrc).join('\n');
// prostředí: uložený stav účtu (cm), nativní aplikace ano/ne, iOS ano/ne, mosty obalu
function env(cm, native, ios, bridges) {
  const window = bridges || {};
  return new Function('cm', 'nativeApp', 'iosApp', 'window', code + '\nreturn { ckProviders, ckMailOn, ckOffered };')(
    cm, () => native, () => ios, window);
}
let fails = 0, oks = 0;
const ok = (name, cond) => { if (cond) { oks++; console.log('OK  ', name); } else { fails++; console.log('FAIL', name); } };
const now = { email: false, apple: true, apple_web: false, google: false };   // server bez e-mailů a Google
const cfg = (p) => ({ tok: '', cfgc: { p, at: 1 } });
const iosBridges = { __kasaAppleSignIn() {}, __kasaAuthBrowser() {} };
const andBridges = { __kasaAuthBrowser() {} };

ok('bez odpovědi serveru se účet nenabízí (iOS)', !env({ tok: '' }, true, true, iosBridges).ckOffered());
ok('bez odpovědi serveru se účet nenabízí (web)', !env(null, false, false).ckOffered());
ok('iPhone: jen s Apple se účet nenabízí (nešel by otevřít na Androidu ani na webu)', !env(cfg(now), true, true, iosBridges).ckOffered());
ok('iPhone: e-mail zapnutý, účet se nabízí', env(cfg({ ...now, email: true }), true, true, iosBridges).ckOffered());
ok('iPhone: e-mail vypnutý, tlačítko e-mailu se neukáže', !env(cfg(now), true, true, iosBridges).ckMailOn());
ok('Android: bez e-mailu a Google se účet nenabízí', !env(cfg(now), true, false, andBridges).ckOffered());
ok('web: bez e-mailu, Apple a Google se účet nenabízí', !env(cfg(now), false, false).ckOffered());
ok('Android: e-mail zapnutý, účet se nabízí', env(cfg({ ...now, email: true }), true, false, andBridges).ckOffered());
ok('Android: jen s Google se účet nenabízí', !env(cfg({ ...now, google: true }), true, false, andBridges).ckOffered());
ok('web: e-mail zapnutý, účet se nabízí', env(cfg({ ...now, email: true }), false, false).ckOffered());
ok('iPhone bez Apple i e-mailu: nenabízí se', !env(cfg({ ...now, apple: false }), true, true, iosBridges).ckOffered());
ok('přihlášený vidí účet vždy', env({ tok: 't', cfgc: null }, true, false, andBridges).ckOffered());
ok('skončená relace: účet zůstává vidět', env({ tok: '', expired: true }, true, false, andBridges).ckOffered());
ok('stará odpověď bez klíče email: e-mail se nepovažuje za potvrzený', !env(cfg({ apple: false }), false, false).ckMailOn());
// Úvodní věta průvodce: zmínka o účtu jen tam, kde se účet nabízí; každý jazyk má i znění bez účtu.
const intro = (src.match(/^    obIntro: "/gm) || []).length, local = (src.match(/^    obIntroLocal: "/gm) || []).length;
ok('každý jazyk má úvodní větu i bez účtu (' + intro + ' a ' + local + ')', intro > 0 && intro === local);
ok('průvodce volí úvodní větu podle nabídky účtu', src.includes('T(ckOffered() ? "obIntro" : "obIntroLocal")'));
ok('znění bez účtu o cloudu nemluví', !/^    obIntroLocal: ".*(cloud|nube|nuvem|chmur|Konto|účt|account)/im.test(src));
console.log(fails ? `\n${fails} FAIL, ${oks} OK` : `\nvše OK (${oks})`);
process.exit(fails ? 1 : 0);
