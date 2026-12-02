import fs from 'node:fs';
const src = fs.readFileSync(process.argv[2], 'utf8');
const a = src.indexOf('  var RATE_AT = [2, 10, 50];');
const b = src.indexOf('  // Po zaplacení: kolik vlastních účtů má dnešek.');
const block = src.slice(a, b);
function run(steps, init = {}, atLimit = false) {
  let asked = 0;
  const state = Object.assign({ rateN: 0, rateAsked: 0, rateAskedAt: 0, ratePending: '' }, init);
  const window = { __kasaAskReview() { asked++; } };
  const save = () => {};
  const setTimeout = (f) => f();
  let now = 1e12;
  const Date = { now: () => now };
  const limitHit = () => atLimit;
  const fn = new Function('state', 'window', 'save', 'setTimeout', 'Date', 'limitHit', block + '\nreturn maybeAskReview;');
  const maybe = fn(state, window, save, setTimeout, Date, limitHit);
  const log = [];
  for (const st of steps) {
    if (st.days) { now += st.days * 86400000; continue; }
    state.rateN += 1; const before = asked; maybe(st.count); log.push(asked > before ? 'ASK' : '-');
  }
  return log.join(' ');
}
const eq = (name, got, want) => { console.log(got === want ? 'OK  ' : 'FAIL', name, '=>', got, got === want ? '' : '(čekáno ' + want + ')'); if (got !== want) process.exitCode = 1; };
eq('první uzávěrka s 12 účty', run([{ count: 12 }]), 'ASK');
eq('první uzávěrka se 3 účty, druhá s 5', run([{ count: 3 }, { count: 5 }]), '- ASK');
eq('první s 12, druhá hned potom', run([{ count: 12 }, { count: 40 }]), 'ASK -');
eq('první s 12, po 61 dnech druhá (odstup 60 dní dodržen), další až desátá a jen po odstupu', run([{ count: 12 }, { days: 61 }, ...Array(8).fill({ count: 20 }), { count: 20 }]), 'ASK ASK - - - - - - - -');
eq('zkušební uzávěrka bez účtů', run([{ count: 0 }]), '-');
eq('starý uživatel, už dotázaný před 10 dny, 3. uzávěrka', run([{ count: 50 }], { rateN: 2, rateAsked: 2, rateAskedAt: 1e12 - 10 * 86400000 }), '-');
eq('bez počtu (starý způsob volání)', run([{}, {}]), '- ASK');
eq('první uzávěrka s 10 účty, ale bez Pro na dnešním limitu', run([{ count: 10 }], {}, true), '-');
eq('na limitu: druhá uzávěrka se zeptá jako dřív', run([{ count: 10 }, { count: 10 }], {}, true), '- ASK');
