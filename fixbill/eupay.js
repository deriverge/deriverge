/* Fixbill: euro payment codes and the Slovak register for the invoice generator (fixbill/gen.js) on the German and
   Slovak invoice pages. The QR code itself is drawn by fixbill/czpay.js (FixbillCZ.qrDataUrl), loaded before this file.
   - IBAN found in what the visitor typed (a free text field on the German pages: holder, IBAN, BIC), mod 97 check,
     lengths of the SEPA countries
   - GiroCode / EPC QR code (EPC069-12, version 002, UTF-8, SCT, BIC left out, which version 002 allows in the EEA)
   - PAY by square (header version 1.1.0 with the beneficiary name; fields, CRC32, raw LZMA1, base32hex), ported from
     the Tapkasa till (tapkasa/index.html)
   - reading the answer of the Slovak register of legal persons RPO (api.statistics.sk/rpo/v1/search): foreign data,
     only strings at known places, lengths cut, nothing is ever put into the page as HTML
   Works in the browser (window.FixbillEU) and in Node (module.exports) for the tests. */
(function (root) {
  'use strict';

  // IBAN lengths of the SEPA countries (the same table as the Tapkasa till).
  var IBAN_LEN = { AD: 24, AT: 20, BE: 16, BG: 22, CH: 21, CY: 28, CZ: 24, DE: 22, DK: 18, EE: 20, ES: 24, FI: 18,
    FO: 18, FR: 27, GB: 22, GI: 23, GL: 18, GR: 27, HR: 21, HU: 28, IE: 22, IS: 26, IT: 27, LI: 21, LT: 20, LU: 20,
    LV: 21, MC: 27, MT: 31, NL: 18, NO: 15, PL: 28, PT: 25, RO: 24, SE: 24, SI: 19, SK: 24, SM: 27, VA: 22 };

  function mod97(digits) {
    var r = 0;
    for (var i = 0; i < digits.length; i += 7) r = parseInt(String(r) + digits.slice(i, i + 7), 10) % 97;
    return r;
  }
  function ibanDigits(s) { return s.replace(/[A-Z]/g, function (c) { return String(c.charCodeAt(0) - 55); }); }
  function ibanOk(s) {
    if (!/^[A-Z]{2}\d\d[A-Z0-9]{11,30}$/.test(s)) return false;
    var want = IBAN_LEN[s.slice(0, 2)];
    if (want && s.length !== want) return false;
    return mod97(ibanDigits(s.slice(4) + s.slice(0, 4))) === 1;
  }
  function ibanShow(s) { return String(s || '').replace(/(.{4})/g, '$1 ').trim(); }

  // The IBAN in what the visitor typed: {iban, err}. err: '' | 'empty' | 'format' | 'iban' | 'foreign'.
  // The text may hold more lines (account holder, bank, BIC): the first piece that starts with two letters and two
  // digits is taken; for a SEPA country exactly as many characters as its IBAN has, spaces skipped.
  function findIban(raw) {
    var s = String(raw == null ? '' : raw).toUpperCase();
    if (!s.trim()) return { iban: '', err: 'empty' };
    var parts = s.split(/[\r\n,;]+|\bBIC\b|\bSWIFT\b/);
    for (var i = 0; i < parts.length; i++) {
      var m = /(?:^|[^A-Z0-9])([A-Z]{2}\d\d)/.exec(parts[i]);
      if (!m) continue;
      var rest = parts[i].slice(m.index + m[0].length - 4), want = IBAN_LEN[m[1].slice(0, 2)], got = '';
      for (var k = 0; k < rest.length; k++) {
        var c = rest[k];
        if (c === ' ' || c === ' ' || c === '\t') continue;
        if (!/[A-Z0-9]/.test(c) || (want && got.length === want)) break;
        got += c;
      }
      if (got.length < 15) continue;
      // a digit right after a full IBAN is a typo (one digit too many), not the start of other text
      if (want && got.length === want && /^[\s ]*\d/.test(rest.slice(k))) return { iban: '', err: 'iban' };
      if (!ibanOk(got)) return { iban: '', err: 'iban' };
      if (!want) return { iban: '', err: 'foreign' };
      return { iban: got, err: '' };
    }
    return { iban: '', err: 'format' };
  }

  // Text without diacritics, printable ASCII only (the same rules as fixbill/czpay.js and the Tapkasa till).
  function plain(t) {
    var s = String(t == null ? '' : t);
    try { s = s.normalize('NFD').replace(/[̀-ͯ]/g, ''); } catch (e) { /* old engine */ }
    var map = { 'ß': 'ss', 'ł': 'l', 'Ł': 'L', 'đ': 'd', 'Đ': 'D', 'ø': 'o', 'Ø': 'O', 'æ': 'ae', 'Æ': 'AE',
      'œ': 'oe', 'Œ': 'OE', '\u2013': '-', '\u2014': '-', '„': '"', '“': '"', '”': '"', '’': "'" };
    return s.replace(/[^\x20-\x7e]/g, function (c) { return map[c] || (/\s/.test(c) ? ' ' : ''); })
      .replace(/\s+/g, ' ').trim();
  }
  // One line of text as typed (diacritics kept), control characters and line breaks folded, cut to max characters.
  function line(t, max) {
    var s = String(t == null ? '' : t).replace(/[\u0000-\u001f\u007f-\u009f]/g, ' ').replace(/\s+/g, ' ').trim();
    return Array.from ? Array.from(s).slice(0, max).join('') : s.slice(0, max);
  }
  function utf8Len(s) { return unescape(encodeURIComponent(s)).length; }

  // GiroCode / EPC QR code (EPC069-12 version 002): service tag BCD, version 002, character set 1 (UTF-8),
  // identification SCT, BIC (empty), beneficiary name (max 70), IBAN, amount EUR0.01 to EUR999999999.99, purpose
  // (empty), structured reference (empty), unstructured remittance (max 140). Trailing empty lines are left out.
  // '' when something is missing or the payload would be longer than the 331 bytes the guideline allows.
  function epc(o) {
    var am = Number(o.amount);
    var name = line(o.name, 70);
    if (!o.iban || !name || !(am >= 0.01) || am > 999999999.99) return '';
    // the remittance in the basic Latin set that every SEPA bank carries; German umlauts written out (ü to ue)
    var de = { 'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'Ä': 'Ae', 'Ö': 'Oe', 'Ü': 'Ue' };
    var text = plain(String(o.text == null ? '' : o.text).replace(/[äöüÄÖÜ]/g, function (c) { return de[c]; }));
    var rows = ['BCD', '002', '1', 'SCT', '', name, o.iban, 'EUR' + am.toFixed(2), '', '', text.slice(0, 140)];
    while (rows[rows.length - 1] === '') rows.pop();
    var s = rows.join('\n');
    return utf8Len(s) <= 331 ? s : '';
  }

  // PAY by square, ported from the Tapkasa till: fields separated by tabs in the order of the specification
  // (invoice id, number of payments, type 1 = payment order, amount, currency, due date YYYYMMDD, variable, constant
  // and specific symbol, originator's reference, note, number of accounts, IBAN, BIC, standing order 0, direct
  // debit 0, beneficiary name, address lines), CRC32 in front, raw LZMA1, a 2 byte header (type 0, version 1 = 1.1.0,
  // document 0) and the length, all in base32hex. Version 1.1.0 carries the beneficiary name and is read by apps
  // that do not know 1.2.0.
  function bysquare(o) {
    var am = Number(o.amount);
    if (!o.iban || !(am > 0)) return '';
    var a = am.toFixed(2);
    if (a.length > 12) return '';
    var tab = function (t) { return String(t == null ? '' : t).replace(/\t/g, ' '); };
    var vs = /^\d{1,10}$/.test(String(o.vs || '')) ? String(o.vs) : '';
    var due = /^\d{8}$/.test(String(o.due || '')) ? String(o.due) : '';
    var fields = ['', '1', '1', a, 'EUR', due, vs, '', '', '', tab(plain(o.note)).slice(0, 140),
                  '1', o.iban, '', '0', '0', tab(plain(o.name)).slice(0, 70), '', ''];
    var u = unescape(encodeURIComponent(fields.join('\t'))), body = [], i;
    for (i = 0; i < u.length; i++) body.push(u.charCodeAt(i));
    var c = crc32(body);
    var withCrc = [c & 0xFF, (c >>> 8) & 0xFF, (c >>> 16) & 0xFF, (c >>> 24) & 0xFF].concat(body);
    var all = [0x01, 0x00, withCrc.length & 0xFF, (withCrc.length >>> 8) & 0xFF].concat(lzmaRaw(withCrc));
    return base32hex(all);
  }

  function crc32(bytes) {
    var c, crc = 0xFFFFFFFF;
    for (var i = 0; i < bytes.length; i++) {
      c = (crc ^ bytes[i]) & 0xFF;
      for (var k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1;
      crc = (crc >>> 8) ^ c;
    }
    return (crc ^ 0xFFFFFFFF) >>> 0;
  }

  function base32hex(bytes) {
    var A = '0123456789ABCDEFGHIJKLMNOPQRSTUV', out = '', acc = 0, n = 0;
    for (var i = 0; i < bytes.length; i++) {
      acc = (acc << 8) | bytes[i]; n += 8;
      while (n >= 5) { out += A[(acc >>> (n - 5)) & 31]; n -= 5; }
      acc &= (1 << n) - 1;
    }
    if (n > 0) out += A[(acc << (5 - n)) & 31];
    return out;
  }

  // Raw LZMA1 stream (lc 3, lp 0, pb 2) without a header, as PAY by square wants it. A minimal encoder from the
  // Tapkasa till: only literals and the end of stream marker. That is a valid stream every LZMA decoder reads; for a
  // hundred bytes of payment, searching for matches would save only a few characters. Probabilities and the range
  // coder as in the LZMA SDK (public domain).
  function lzmaRaw(bytes) {
    var out = [], low = 0, range = 0xFFFFFFFF, cache = 0, cacheSize = 1, i;
    var P32 = 4294967296, P24 = 16777216;
    function probs(n) { var a = []; for (var q = 0; q < n; q++) a.push(1024); return a; }
    var isMatch = probs(12 * 16), isRep = probs(12), lit = probs(0x300 << 3);
    var lenChoice = probs(1), lenLow = probs(16 * 8), posSlot = probs(4 * 64), align = probs(16);
    function shiftLow() {
      var lo = low % P32;
      if (lo < 0xFF000000 || low >= P32) {
        var carry = low >= P32 ? 1 : 0, temp = cache;
        do { out.push((temp + carry) & 0xFF); temp = 0xFF; } while (--cacheSize !== 0);
        cache = Math.floor(lo / P24);
      }
      cacheSize++;
      low = (lo % P24) * 256;
    }
    function norm() { while (range < P24) { range = (range * 256) >>> 0; shiftLow(); } }
    function bit(p, ix, b) {
      var pr = p[ix], bound = (range >>> 11) * pr;
      if (b) { low += bound; range -= bound; p[ix] = pr - (pr >>> 5); }
      else { range = bound; p[ix] = pr + ((2048 - pr) >>> 5); }
      norm();
    }
    function tree(p, base, nBits, sym) {
      for (var q = nBits - 1, m = 1; q >= 0; q--) { var b = (sym >>> q) & 1; bit(p, base + m, b); m = (m << 1) | b; }
    }
    var prev = 0;
    for (i = 0; i < bytes.length; i++) {
      bit(isMatch, i & 3, 0);                        // state 0 (literals only), posState = position & 3
      tree(lit, (prev >>> 5) * 0x300, 8, bytes[i]);   // context: the top 3 bits of the previous byte
      prev = bytes[i];
    }
    // end marker: a match of length 2 at distance 0xFFFFFFFF
    var ps = bytes.length & 3;
    bit(isMatch, ps, 1);
    bit(isRep, 0, 0);
    bit(lenChoice, 0, 0);
    tree(lenLow, ps * 8, 3, 0);
    tree(posSlot, 0, 6, 63);
    for (i = 25; i >= 0; i--) { range = range >>> 1; low += range; norm(); }
    for (i = 0, ps = 1; i < 4; i++) { bit(align, ps, 1); ps = (ps << 1) | 1; }
    for (i = 0; i < 5; i++) shiftLow();
    return out;
  }

  // Slovak IČO as the register writes it: 8 digits, shorter ones with leading zeros. '' when it is not 6 to 8 digits.
  function icoSk(t) {
    var s = String(t == null ? '' : t).replace(/\s/g, '');
    if (!/^\d{6,8}$/.test(s)) return '';
    return ('00' + s).slice(-8);
  }

  // RPO answer (search?identifier=<ico>) to {ico, name, street, zip, city, country, reg: {name, office, no}}, or null.
  // Only the entry
  // with this IČO, only values valid today (no validTo), only strings and numbers at known places, lengths cut.
  function rpo(j, want) {
    if (!j || typeof j !== 'object' || !Array.isArray(j.results)) return null;
    var str = function (x, max) {
      var s = typeof x === 'string' ? x : typeof x === 'number' && isFinite(x) ? String(x) : '';
      return s.replace(/[\u0000-\u001f\u007f-\u009f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max || 120);
    };
    var obj = function (x) { return x && typeof x === 'object' && !Array.isArray(x) ? x : {}; };
    // the value valid today: no validTo, the latest validFrom
    var now = function (list) {
      if (!Array.isArray(list)) return null;
      var best = null;
      list.forEach(function (x) {
        x = obj(x);
        if (x.validTo) return;
        if (!best || str(x.validFrom, 10) > str(best.validFrom, 10)) best = x;
      });
      return best;
    };
    for (var i = 0; i < j.results.length; i++) {
      var r = obj(j.results[i]);
      var ids = Array.isArray(r.identifiers) ? r.identifiers : [];
      var hit = ids.some(function (x) { return !obj(x).validTo && icoSk(str(obj(x).value, 12)) === want; });
      if (!want || !hit) continue;
      var nm = now(r.fullNames), ad = obj(now(r.addresses));
      var o = { ico: want, name: nm ? str(nm.value, 160) : '' };
      var no = str(ad.buildingNumber, 12), reg = typeof ad.regNumber === 'number' && ad.regNumber > 0 ? str(ad.regNumber, 10) : '';
      var num = reg && no ? reg + '/' + no : reg || no;
      var city = str(obj(ad.municipality).value, 80), street = str(ad.street, 120);
      // a village without streets: the village and the number
      o.street = street ? street + (num ? ' ' + num : '') : num ? (city + ' ' + num).trim() : '';
      var pc = Array.isArray(ad.postalCodes) ? str(ad.postalCodes[0], 10).replace(/\s/g, '') : '';
      o.zip = /^\d{5}$/.test(pc) ? pc.slice(0, 3) + ' ' + pc.slice(3) : pc;
      o.city = city;
      var ctry = obj(ad.country);
      o.country = str(ctry.code, 5) && str(ctry.code, 5) !== '703' ? str(ctry.value, 60) : '';
      // the register the entry comes from (Obchodný register, Živnostenský register, ...), its office and number
      var src = obj(r.sourceRegister), office = now(src.registrationOffices), rn = now(src.registrationNumbers);
      o.reg = { name: str(obj(src.value).value, 80), office: office ? str(office.value, 80) : '',
                no: rn ? str(rn.value, 40) : '' };
      if (!o.name) return null;
      return o;
    }
    return null;
  }

  var api = { IBAN_LEN: IBAN_LEN, ibanOk: ibanOk, ibanShow: ibanShow, findIban: findIban, plain: plain, epc: epc,
    bysquare: bysquare, crc32: crc32, base32hex: base32hex, lzmaRaw: lzmaRaw, icoSk: icoSk, rpo: rpo };
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.FixbillEU = api;
})(this);
