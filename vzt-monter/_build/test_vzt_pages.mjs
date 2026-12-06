// Tests of the dedicated VZT Montér calculator pages, Node 22, no packages:
//   python3 vzt-monter/_build/build_vzt.py && node vzt-monter/_build/test_vzt_pages.mjs
// (a) every number printed in a page body (data-check attributes, written by vzt_pages.py) is recomputed with
//     vzt-monter/vzt.js and must print the same; the prerendered results of the forms match vzt.js too;
// (b) vzt.js against the control values of the app's own tests (vzduchotechnika_app/src/calc/*.test.ts, copied here
//     with the line they come from, so this test runs without the app checkout);
// (c) every page has one title, one h1, a canonical URL; all internal links, anchors and hreflang targets exist
//     on disk; hreflang is reciprocal; every page is in sitemap.xml and linked from its landing page;
// (d) the two mathematical claims made in the texts (Swamee-Jain vs Colebrook-White, Huebscher check).
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const VZT = path.join(here, '..');
const ROOT = path.join(VZT, '..');
const require = createRequire(import.meta.url);
const V = require(path.join(VZT, 'vzt.js'));
const BASE = 'https://deriverge.com/';

const PAGES = [
  'de/etage-berechnen', 'en/duct-offset-calculator', 'de/luftmenge-berechnen',
  'de/druckverlust-lueftungskanal', 'de/gleichwertiger-durchmesser', 'en/equivalent-duct-diameter',
  'rychlost-vzduchu-v-potrubi',
];
const LANDINGS = ['', 'sk', 'de', 'pl', 'en'];

let passed = 0, failed = 0, checks = 0;
function test(name, fn) {
  try { fn(); passed++; } catch (err) {
    failed++;
    console.log('FAIL ' + name + '\n     ' + String(err && err.message ? err.message : err).split('\n').slice(0, 6).join('\n     '));
  }
}
const close = (x, y, digits, msg) => assert.ok(Math.abs(x - y) < Math.pow(10, -digits) / 2, `${msg || ''} ${x} vs ${y} (${digits})`);
const read = (rel) => fs.readFileSync(path.join(VZT, rel, 'index.html'), 'utf8');

// Same number format as num() in vzt_pages.py.
function num(lang, x, d, group) {
  let s = x.toFixed(d);
  if (group) {
    const neg = s.startsWith('-'); if (neg) s = s.slice(1);
    let [i, f] = s.split('.');
    i = i.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    s = (neg ? '-' : '') + i + (f !== undefined ? '.' + f : '');
  }
  if (lang === 'en') return s;
  if (lang === 'de') return s.replace(/,/g, '\0').replace(/\./g, ',').replace(/\0/g, '.');
  return s.replace(/,/g, ' ').replace(/\./g, ',');
}
const unesc = (s) => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#x27;/g, "'");

// Map a data-check function name to vzt.js.
const FN = {
  offset: (D, O, a, R) => V.offset(D, O, a, R),
  rolling: (Oh, Ov) => V.rolling(Oh, Ov),
  friction: (v, Dm, k) => V.friction(v, Dm, k),
  velocity: (Q, shape, D, a, b) => V.velocity(Q, shape, D, a, b),
  flow: (mode, Q, v, D) => V.flow(mode, Q, v, D),
  rect: (a, b) => V.rectToRound(a, b),
};

// ------------------------------------------------------------------------------------------------ (a)
for (const p of PAGES) {
  const h = read(p);
  const lang = h.match(/<html lang="(\w+)"/)[1];
  test(`${p}: printed numbers equal vzt.js`, () => {
    const re = /<(span|td) data-check="([^"]+)">([^<]*)<\/\1>/g;
    let m, n = 0;
    while ((m = re.exec(h))) {
      const [fn, argStr, key, d, flags] = m[2].split('|');
      const args = argStr.split(',').map((x) => (/^[A-Za-z]+$/.test(x) ? x : Number(x)));
      const mul = /x([\d.]+)/.test(flags) ? Number(flags.match(/x([\d.]+)/)[1]) : 1;
      const val = FN[fn](...args)[key] * mul;
      assert.equal(m[3], num(lang, val, Number(d), flags.includes('g')), `${m[2]}`);
      n++; checks++;
    }
    assert.ok(n >= 5, `only ${n} checked numbers`);
  });
  test(`${p}: prerendered form results equal vzt.js`, () => {
    const out = (form, k) => { const m = form.match(new RegExp(`data-out="${k}">([^<]*)<`)); return m && unesc(m[1]); };
    const forms = h.match(/<form [\s\S]*?<\/form>/g);
    assert.ok(forms && forms.length >= 1);
    for (const f of forms) {
      const kind = f.match(/data-calc="(\w+)"/)[1];
      if (kind === 'offset') {
        const r = V.offset(200, 500, 45, 200);
        for (const k of ['L', 'C', 'A', 'arm', 'total']) if (out(f, k) !== null) { assert.equal(out(f, k), num(lang, r[k], 0) + ' mm', k); checks++; }
      } else if (kind === 'velocity') {
        const r = V.velocity(1000, 'round', 315);
        assert.equal(out(f, 'v'), num(lang, r.v, 2) + ' m/s');
        assert.equal(out(f, 'dp'), num(lang, r.dp, 2) + ' Pa/m');
        if (out(f, 'Re') !== null) { assert.equal(out(f, 'Re'), num(lang, r.Re, 0)); assert.equal(out(f, 'f'), num(lang, r.f, 4)); }
        checks += 2;
      } else if (kind === 'rect') {
        const r = V.rectToRound(400, 200);
        assert.equal(out(f, 'De'), num(lang, r.De, 1) + ' mm');
        assert.equal(out(f, 'spiro'), `Ø${r.spiro.lo} / Ø${r.spiro.hi} mm`);
        checks += 2;
      } else if (kind === 'flow') {
        // The form starts in the mode whose radio is checked, with Q 1000 m3/h, v 5 m/s, D 315 mm in the fields.
        const mode = f.match(/name="mode" value="(\w)" checked/)[1];
        const r = V.flow(mode, 1000, 5, 315);
        assert.equal(out(f, 'Q'), num(lang, r.Q, 0) + ' m³/h');  // prerendered without digit grouping
        assert.equal(out(f, 'v'), num(lang, r.v, 2) + ' m/s');
        assert.equal(out(f, 'S'), num(lang, r.S, 4) + ' m²');
        checks += 3;
      }
    }
  });
}

// ------------------------------------------------------------------------------------------------ (b)
test('app offset.test.ts:28  D=200 O=500 45° R=200 -> C 707,107 A 500 rameno 82,843 L 541,421', () => {
  const r = V.offset(200, 500, 45, 200);
  close(r.C, 707.107, 3); close(r.A, 500, 3); close(r.arm, 82.843, 3); close(r.L, 541.421, 3); assert.ok(r.ok);
});
test('app offset.test.ts:37  D=315 O=300 30° R=315 -> C 600 A 519,615 rameno 84,404 L 431,192', () => {
  const r = V.offset(315, 300, 30, 315);
  close(r.C, 600, 3); close(r.A, 519.615, 3); close(r.arm, 84.404, 3); close(r.L, 431.192, 3);
});
test('app offset.test.ts:46  D=250 O=150 60° R=250 -> L -115,470, fails, suggests 45°', () => {
  const r = V.offset(250, 150, 60, 250);
  close(r.L, -115.47, 3); assert.equal(r.ok, false); assert.equal(r.suggest, 45);
});
test('app offset.test.ts:63  70° (outside the series) still suggests 45°', () => {
  assert.equal(V.offset(250, 150, 70, 250).suggest, 45);
});
test('app offset.test.ts:76  O=50 R=1000 30° -> no suggestion', () => {
  const r = V.offset(200, 50, 30, 1000); assert.equal(r.ok, false); assert.equal(r.suggest, null);
});
test('app offset.test.ts:328 D=200 O=100: 90° L=-300, 15° L=333,7', () => {
  close(V.offset(200, 100, 90, 200).L, -300, 6); close(V.offset(200, 100, 15, 200).L, 333.7, 1);
});
test('app fittings.ts standardBendRadiusMm: standard bend up to 100 mm has R = 100 mm, above it R = D', () => {
  assert.equal(V.bendRadius(63, 1), 100); assert.equal(V.bendRadius(80, 1), 100); assert.equal(V.bendRadius(100, 1), 100);
  assert.equal(V.bendRadius(125, 1), 125); assert.equal(V.bendRadius(200, 1), 200);
  assert.equal(V.bendRadius(80, 1.5), 120); assert.equal(V.bendRadius(80, 0.6), 48);
  // Ø80, 45°: leg 100 * tan 22.5° = 41.4 mm (not 33.1 mm)
  close(V.offset(80, 300, 45, V.bendRadius(80, 1)).arm, 41.421, 3); checks += 8;
});
test('app offset.test.ts:369 overall length 500 + 2 x 82,84 = 665,69', () => {
  close(V.offset(200, 500, 45, 200).total, 665.685, 3);
});
test('app offset.test.ts:125 rolling O_h=300 O_v=400 -> 500, 36,870°', () => {
  const r = V.rolling(300, 400); close(r.O, 500, 6); close(r.theta, 36.87, 2);
});
test('app sizing.test.ts:36  Huebscher 400 x 200 -> 304,7', () => { close(V.huebscher(400, 200), 304.7, 0); });
test('app sizing.test.ts:48  Huebscher symmetric', () => { close(V.huebscher(300, 200), V.huebscher(200, 300), 9); });
test('app sizing.test.ts:58  D=315 v=5 -> S 0,077931, Q 1402,8', () => {
  const r = V.flow('Q', 0, 5, 315); close(r.S, 0.077931, 6); close(r.Q, 1402.8, 1);
});
test('app sizing.test.ts:66  Q 1402,8 v 5 -> D 315', () => { close(V.flow('D', 1402.8, 5, 0).D, 315, 1); });
test('app sizing.test.ts:72  Q 1402,8 D 315 -> v 5', () => { close(V.flow('v', 1402.8, 0, 315).v, 5, 2); });
test('app sizing.test.ts:86-103 nearest spiral sizes', () => {
  assert.deepEqual(V.nearestSpiro(304.7), { lo: 300, hi: 315 });
  assert.deepEqual(V.nearestSpiro(315), { lo: 315, hi: 315 });
  assert.deepEqual(V.nearestSpiro(50), { lo: null, hi: 63 });
  assert.deepEqual(V.nearestSpiro(2000), { lo: 1250, hi: null });
  assert.deepEqual(V.nearestSpiro(290), { lo: 280, hi: 300 });
});
test('app sizing.test.ts:107 spiral series', () => {
  assert.deepEqual(V.SPIRO, [63, 80, 100, 125, 150, 160, 180, 200, 224, 250, 280, 300, 315, 355, 400, 450, 500, 560, 630, 710,
    800, 900, 1000, 1120, 1250]);
});
test('app pressure.test.ts:22 D 0,315 v 5 L 10 k 0,09 -> Re 104235, f 0,0199 and 9,5 Pa within 5 %', () => {
  const r = V.friction(5, 0.315, 0.09);
  close(r.Re, 104235, -2);
  assert.ok(Math.abs(r.f - 0.0199) / 0.0199 <= 0.05);
  assert.ok(Math.abs(r.dp * 10 - 9.5) / 9.5 <= 0.05);
});
test('app pressure.test.ts:58 laminar below Re 2300: f = 64/Re', () => {
  const v = 1000 * V.NU / 0.315; close(V.friction(v, 0.315, 0.09).f, 64 / 1000, 9);
});
test('app pressure.test.ts:259 400 x 200, 5 m/s, k 0,15 -> Re 88242, f 0,02101, 1,18 Pa/m', () => {
  const r = V.velocity(5 * 0.08 * 3600, 'rect', 0, 400, 200);
  close(r.Dh, 266.667, 3); close(r.Re, 88242, 0); close(r.f, 0.02101, 5); close(r.dp, 1.18, 2);
});
test('app pressure.ts constants: rho 1,2, nu 15,11e-6, k 0,09 / 0,15', () => {
  assert.equal(V.RHO, 1.2); assert.equal(V.NU, 15.11e-6); assert.equal(V.K_ROUND, 0.09); assert.equal(V.K_RECT, 0.15);
});

// ------------------------------------------------------------------------------------------------ (c)
function resolveLocal(fromRel, href) {
  const [p, frag] = href.split('#');
  let target = path.resolve(path.join(VZT, fromRel), p || '.');
  if (href.startsWith('/')) target = path.join(ROOT, p);
  if (!p || p.endsWith('/') || fs.existsSync(target) && fs.statSync(target).isDirectory()) target = path.join(target, 'index.html');
  return { target, frag };
}
const urlToFile = (u) => { const rel = u.slice(BASE.length); return path.join(ROOT, rel.endsWith('/') || rel === '' ? rel + 'index.html' : rel); };
const sitemap = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8');

for (const p of [...PAGES, ...LANDINGS]) {
  const h = read(p);
  test(`${p || 'cs'}: links, anchors and hreflang targets exist`, () => {
    for (const m of h.matchAll(/(?:href|src)="([^"]+)"/g)) {
      const href = unesc(m[1]);
      if (/^(https?:|mailto:)/.test(href)) continue;
      if (href.startsWith('#')) { assert.ok(h.includes(`id="${href.slice(1)}"`), `anchor ${href}`); continue; }
      const { target, frag } = resolveLocal(p, href);
      assert.ok(fs.existsSync(target), `missing ${href} -> ${target}`);
      if (frag) assert.ok(fs.readFileSync(target, 'utf8').includes(`id="${frag}"`), `missing anchor ${href}`);
      checks++;
    }
    for (const m of h.matchAll(/<link rel="alternate" hreflang="([\w-]+)" href="([^"]+)">/g)) {
      assert.ok(fs.existsSync(urlToFile(m[2])), `hreflang ${m[2]}`);
      checks++;
    }
  });
}

for (const p of PAGES) {
  const h = read(p);
  const url = BASE + 'vzt-monter/' + p + '/';
  test(`${p}: one title, one h1, canonical, description, JSON-LD parses`, () => {
    assert.equal((h.match(/<title>/g) || []).length, 1);
    const title = h.match(/<title>([^<]+)<\/title>/)[1];
    assert.ok(unesc(title).length <= 62, `title ${title.length}: ${title}`);
    assert.equal((h.match(/<h1[ >]/g) || []).length, 1);
    assert.ok(h.includes(`<link rel="canonical" href="${url}">`));
    assert.ok(/<meta name="description" content="[^"]{80,170}">/.test(h), 'description length');
    for (const m of h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) JSON.parse(m[1]);
    assert.ok(!/[–—]/.test(h), 'long dash');
    assert.ok(!/(innerHTML|fetch\(|XMLHttpRequest|document\.cookie)/.test(h), 'script use');
  });
  test(`${p}: hreflang reciprocal and self-referencing`, () => {
    const alts = [...h.matchAll(/<link rel="alternate" hreflang="([\w-]+)" href="([^"]+)">/g)].map((m) => m[2]);
    if (!alts.length) return;
    assert.ok(alts.includes(url), 'self');
    for (const a of alts) {
      const other = fs.readFileSync(urlToFile(a), 'utf8');
      assert.ok(other.includes(`hreflang`) && other.includes(`href="${url}"`), `${a} does not point back`);
    }
  });
  test(`${p}: in sitemap.xml and linked from its landing page`, () => {
    assert.ok(sitemap.includes(`<loc>${url}</loc>`), 'sitemap');
    const [lang, slug] = p.includes('/') ? p.split('/') : ['', p];
    assert.ok(read(lang).includes(`href="${slug}/"`), 'landing link');
  });
}
test('vzt.js: no innerHTML, no network, no cookies', () => {
  const js = fs.readFileSync(path.join(VZT, 'vzt.js'), 'utf8');
  assert.ok(!/(innerHTML|insertAdjacentHTML|fetch\(|XMLHttpRequest|document\.cookie|localStorage)/.test(js));
});

// ------------------------------------------------------------------------------------------------ (d)
test('claim: Swamee-Jain within 1,5 % of Colebrook-White (D 100..1250 mm, v 1..10 m/s, k 0,09 and 0,15)', () => {
  function colebrook(Re, kMm, D) {
    let f = 0.02;
    for (let i = 0; i < 200; i++) f = Math.pow(-2 * Math.log10(kMm / 1000 / (3.7 * D) + 2.51 / (Re * Math.sqrt(f))), -2);
    return f;
  }
  let worst = 0;
  for (const D of [100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250])
    for (const v of [1, 2, 3, 4, 5, 6, 8, 10])
      for (const k of [0.09, 0.15]) {
        const r = V.friction(v, D / 1000, k);
        worst = Math.max(worst, Math.abs(r.f / colebrook(r.Re, k, D / 1000) - 1));
      }
  console.log(`     Swamee-Jain vs Colebrook-White: largest deviation ${(worst * 100).toFixed(2)} %`);
  assert.ok(worst <= 0.015);
});
test('claim: Huebscher round duct has about the same loss per metre as 400 x 200 at the same airflow', () => {
  const rect = V.velocity(1440, 'rect', 0, 400, 200).dp;
  const De = V.huebscher(400, 200);
  const v = V.flow('v', 1440, 0, De).v;
  const round = V.friction(v, De / 1000, 0.15).dp;
  console.log(`     400 x 200 at 1440 m3/h: ${rect.toFixed(3)} Pa/m, round ${De.toFixed(1)} mm: ${round.toFixed(3)} Pa/m`);
  assert.ok(Math.abs(round / rect - 1) < 0.02);
});

console.log(`\n${passed} passed, ${failed} failed, ${checks} individual values and links checked`);
process.exit(failed ? 1 : 0);
