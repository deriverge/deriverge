/* Fixbill: Czech payment helpers for the invoice generator (fixbill/gen.js) on the Czech pages.
   - QR code drawn as SVG, no library, no network (encoder ported from tapkasa/index.html, level M)
   - Czech account number ([prefix-]number/bank code, weighted mod 11 checks) to IBAN (mod 97), IBAN check
   - QR Platba string (SPAYD 1.0: SPD*1.0*ACC:...*AM:...*CC:CZK*X-VS:...*MSG:...)
   - reading the ARES answer (ekonomicke-subjekty/<ico>): foreign data, only strings at known places,
     lengths cut, nothing is ever put into the page as HTML
   Works in the browser (window.FixbillCZ) and in Node (module.exports) for the tests. */
(function (root) {
  'use strict';

  var QR_ALNUM = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ $%*+-./:";
  // úroveň M: EC kódová slova na blok a počet bloků pro verze 1-40
  var QR_ECC_M = [0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22, 24, 24, 28, 28, 26, 26, 26,
                  26, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28];
  var QR_BLK_M = [0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9, 9, 10, 10, 11, 13, 14, 16,
                  17, 17, 18, 20, 21, 23, 25, 26, 28, 29, 31, 33, 35, 37, 38, 40, 43, 45, 47, 49];
  function qrMatrix(text) {
    var s = String(text), i, j, k;
    var alnum = s.length > 0 && s.split("").every(function (c) { return QR_ALNUM.indexOf(c) >= 0; });
    var bytes = [];
    if (!alnum) {
      var u = unescape(encodeURIComponent(s));
      for (i = 0; i < u.length; i++) { bytes.push(u.charCodeAt(i)); }
    }
    // kolik bitů nese daná verze (moduly bez funkčních vzorů) a kolik dat potřebujeme
    function rawModules(v) {
      var r = (16 * v + 128) * v + 64;
      if (v >= 2) {
        var na = Math.floor(v / 7) + 2;
        r -= (25 * na - 10) * na - 55;
        if (v >= 7) { r -= 36; }
      }
      return r;
    }
    function ccBits(v) {
      return alnum ? (v < 10 ? 9 : v < 27 ? 11 : 13) : (v < 10 ? 8 : 16);
    }
    function dataBits() {
      return alnum ? Math.floor(s.length / 2) * 11 + (s.length % 2) * 6 : bytes.length * 8;
    }
    var ver = 1, rawCw, cap;
    for (; ver <= 40; ver++) {
      rawCw = Math.floor(rawModules(ver) / 8);
      cap = rawCw - QR_ECC_M[ver] * QR_BLK_M[ver];
      if (4 + ccBits(ver) + dataBits() <= cap * 8) { break; }
    }
    if (ver > 40) { return null; }
    var ecLen = QR_ECC_M[ver], nb = QR_BLK_M[ver];
    var size = ver * 4 + 17;

    // data: režim (0100 bajty, 0010 alfanumerický), délka, obsah, ukončení,
    // výplň 0xEC 0x11
    var bits = [];
    function put(v, n) { for (var q = n - 1; q >= 0; q--) { bits.push((v >>> q) & 1); } }
    if (alnum) {
      put(2, 4); put(s.length, ccBits(ver));
      for (i = 0; i + 1 < s.length; i += 2) { put(QR_ALNUM.indexOf(s[i]) * 45 + QR_ALNUM.indexOf(s[i + 1]), 11); }
      if (s.length % 2) { put(QR_ALNUM.indexOf(s[s.length - 1]), 6); }
    } else {
      put(4, 4); put(bytes.length, ccBits(ver));
      bytes.forEach(function (b) { put(b, 8); });
    }
    put(0, Math.min(4, cap * 8 - bits.length));
    while (bits.length % 8) { bits.push(0); }
    var data = [];
    for (i = 0; i < bits.length; i += 8) {
      var v = 0;
      for (k = 0; k < 8; k++) { v = (v << 1) | bits[i + k]; }
      data.push(v);
    }
    for (var pad = 0xEC; data.length < cap; pad ^= 0xEC ^ 0x11) { data.push(pad); }

    // Reed-Solomon nad GF(256), polynom 0x11D
    function mul(x, y) {
      var z = 0;
      for (var q = 7; q >= 0; q--) { z = (z << 1) ^ ((z >>> 7) * 0x11D); z ^= ((y >>> q) & 1) * x; }
      return z;
    }
    var div = [];
    for (i = 0; i < ecLen - 1; i++) { div.push(0); }
    div.push(1);
    var root = 1;
    for (i = 0; i < ecLen; i++) {
      for (j = 0; j < div.length; j++) {
        div[j] = mul(div[j], root);
        if (j + 1 < div.length) { div[j] ^= div[j + 1]; }
      }
      root = mul(root, 2);
    }
    // Od verze 5 se bloky dělí na kratší a o jedno slovo delší; slova se
    // prokládají po sloupcích, výplň kratších bloků se vynechá.
    var nShort = nb - rawCw % nb, shortLen = Math.floor(rawCw / nb), blocks = [], at = 0;
    for (i = 0; i < nb; i++) {
      var blk = data.slice(at, at + shortLen - ecLen + (i < nShort ? 0 : 1)), rem = div.map(function () { return 0; });
      at += blk.length;
      blk.forEach(function (b) {
        var f = b ^ rem.shift();
        rem.push(0);
        for (var q = 0; q < div.length; q++) { rem[q] ^= mul(div[q], f); }
      });
      if (i < nShort) { blk.push(0); }
      blocks.push(blk.concat(rem));
    }
    var code = [];
    for (i = 0; i < blocks[0].length; i++) {
      for (j = 0; j < nb; j++) {
        if (i !== shortLen - ecLen || j >= nShort) { code.push(blocks[j][i]); }
      }
    }

    // matice a příznak funkčních modulů (hledáčky, časování, zarovnání, formát, verze)
    var m = [], fn = [];
    for (i = 0; i < size; i++) { m.push([]); fn.push([]); for (j = 0; j < size; j++) { m[i].push(false); fn[i].push(false); } }
    function setF(x, y, dark) { m[y][x] = dark; fn[y][x] = true; }
    for (i = 0; i < size; i++) { setF(6, i, i % 2 === 0); setF(i, 6, i % 2 === 0); }
    [[3, 3], [size - 4, 3], [3, size - 4]].forEach(function (c) {
      for (var dy = -4; dy <= 4; dy++) {
        for (var dx = -4; dx <= 4; dx++) {
          var x = c[0] + dx, y = c[1] + dy, d = Math.max(Math.abs(dx), Math.abs(dy));
          if (x >= 0 && x < size && y >= 0 && y < size) { setF(x, y, d !== 2 && d !== 4); }
        }
      }
    });
    var al = [];
    if (ver > 1) {
      var na = Math.floor(ver / 7) + 2, step = Math.floor((ver * 8 + na * 3 + 5) / (na * 4 - 4)) * 2;
      al = [6];
      for (var ap = size - 7; al.length < na; ap -= step) { al.splice(1, 0, ap); }
    }
    for (i = 0; i < al.length; i++) {
      for (j = 0; j < al.length; j++) {
        if ((i === 0 && j === 0) || (i === 0 && j === al.length - 1) || (i === al.length - 1 && j === 0)) { continue; }
        for (var ay = -2; ay <= 2; ay++) {
          for (var ax = -2; ax <= 2; ax++) { setF(al[i] + ax, al[j] + ay, Math.max(Math.abs(ax), Math.abs(ay)) !== 1); }
        }
      }
    }
    // informace o verzi (od verze 7), BCH kód s polynomem 0x1F25
    if (ver >= 7) {
      var vr = ver;
      for (i = 0; i < 12; i++) { vr = (vr << 1) ^ ((vr >>> 11) * 0x1F25); }
      var vb = (ver << 12) | vr;
      for (i = 0; i < 18; i++) {
        var bit = ((vb >>> i) & 1) !== 0, va = size - 11 + i % 3, vc = Math.floor(i / 3);
        setF(va, vc, bit); setF(vc, va, bit);
      }
    }
    function drawFormat(mask) {
      var d = mask, r = d;   // úroveň M má bity 00
      for (var q = 0; q < 10; q++) { r = (r << 1) ^ ((r >>> 9) * 0x537); }
      var f = ((d << 10) | r) ^ 0x5412;
      function b(n) { return ((f >>> n) & 1) !== 0; }
      for (var q2 = 0; q2 <= 5; q2++) { setF(8, q2, b(q2)); }
      setF(8, 7, b(6)); setF(8, 8, b(7)); setF(7, 8, b(8));
      for (q2 = 9; q2 < 15; q2++) { setF(14 - q2, 8, b(q2)); }
      for (q2 = 0; q2 < 8; q2++) { setF(size - 1 - q2, 8, b(q2)); }
      for (q2 = 8; q2 < 15; q2++) { setF(8, size - 15 + q2, b(q2)); }
      setF(8, size - 8, true);
    }
    drawFormat(0);   // zatím jen vyhradí místo

    var n = 0;
    for (var right = size - 1; right >= 1; right -= 2) {
      if (right === 6) { right = 5; }
      for (var vert = 0; vert < size; vert++) {
        for (j = 0; j < 2; j++) {
          var x = right - j, up = ((right + 1) & 2) === 0, y = up ? size - 1 - vert : vert;
          if (!fn[y][x] && n < code.length * 8) {
            m[y][x] = ((code[n >>> 3] >>> (7 - (n & 7))) & 1) !== 0;
            n++;
          }
        }
      }
    }

    function flip(mask) {
      for (var y = 0; y < size; y++) {
        for (var x = 0; x < size; x++) {
          if (fn[y][x]) { continue; }
          var inv = mask === 0 ? (x + y) % 2 === 0
                  : mask === 1 ? y % 2 === 0
                  : mask === 2 ? x % 3 === 0
                  : mask === 3 ? (x + y) % 3 === 0
                  : mask === 4 ? (Math.floor(x / 3) + Math.floor(y / 2)) % 2 === 0
                  : mask === 5 ? x * y % 2 + x * y % 3 === 0
                  : mask === 6 ? (x * y % 2 + x * y % 3) % 2 === 0
                  : ((x + y) % 2 + x * y % 3) % 2 === 0;
          if (inv) { m[y][x] = !m[y][x]; }
        }
      }
    }
    // penalizace podle normy: dlouhé řady, bloky 2×2, vzor hledáčku, poměr tmavých
    function penalty() {
      var p = 0, dark = 0, a, b2;
      for (a = 0; a < size; a++) {
        for (var dir = 0; dir < 2; dir++) {
          var run = 1, line = [];
          for (b2 = 0; b2 < size; b2++) { line.push(dir ? m[b2][a] : m[a][b2]); }
          for (b2 = 1; b2 <= size; b2++) {
            if (b2 < size && line[b2] === line[b2 - 1]) { run++; continue; }
            if (run >= 5) { p += run - 2; }
            run = 1;
          }
          var str = line.map(function (c) { return c ? "1" : "0"; }).join("");
          var pat = /(?=(10111010000|00001011101))/g;
          while (pat.exec(str)) { p += 40; pat.lastIndex++; }
        }
      }
      for (a = 0; a < size - 1; a++) {
        for (b2 = 0; b2 < size - 1; b2++) {
          var c = m[a][b2];
          if (c === m[a][b2 + 1] && c === m[a + 1][b2] && c === m[a + 1][b2 + 1]) { p += 3; }
        }
      }
      for (a = 0; a < size; a++) { for (b2 = 0; b2 < size; b2++) { if (m[a][b2]) { dark++; } } }
      var total = size * size;
      return p + Math.floor(Math.abs(dark * 20 - total * 10) / total) * 10;
    }
    var best = 0, bestP = Infinity;
    for (var mk = 0; mk < 8; mk++) {
      flip(mk); drawFormat(mk);
      var pp = penalty();
      if (pp < bestP) { bestP = pp; best = mk; }
      flip(mk);
    }
    flip(best); drawFormat(best);
    return m;
  }


  // QR as SVG markup: dark modules as one path, 4 module quiet zone, always black on white.
  function qrSvg(text) {
    var m = qrMatrix(text);
    if (!m) return '';
    var n = m.length, q = 4, path = '';
    for (var y = 0; y < n; y++) {
      for (var x = 0; x < n; x++) { if (m[y][x]) path += 'M' + (x + q) + ' ' + (y + q) + 'h1v1h-1z'; }
    }
    var w = n + 2 * q;
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + w + ' ' + w + '" shape-rendering="crispEdges">' +
      '<rect width="' + w + '" height="' + w + '" fill="#fff"/><path fill="#000" d="' + path + '"/></svg>';
  }
  // The same as a data: URL for an <img>: prints like any picture and needs no innerHTML.
  function qrDataUrl(text) {
    var s = qrSvg(text);
    return s ? 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s) : '';
  }

  // Text without diacritics, printable ASCII only (domestic payments do not carry more).
  function plain(t) {
    var s = String(t == null ? '' : t);
    try { s = s.normalize('NFD').replace(/[̀-ͯ]/g, ''); } catch (e) { /* old engine */ }
    var map = { 'ß': 'ss', 'ł': 'l', 'Ł': 'L', 'đ': 'd', 'Đ': 'D', 'ø': 'o', 'Ø': 'O', 'æ': 'ae', 'Æ': 'AE',
      'œ': 'oe', 'Œ': 'OE', '\u2013': '-', '\u2014': '-', '„': '"', '“': '"', '”': '"', '’': "'" };
    return s.replace(/[^\x20-\x7e]/g, function (c) { return map[c] || (/\s/.test(c) ? ' ' : ''); })
      .replace(/\s+/g, ' ').trim();
  }

  function mod97(digits) {
    var r = 0;
    for (var i = 0; i < digits.length; i += 7) r = parseInt(String(r) + digits.slice(i, i + 7), 10) % 97;
    return r;
  }
  function ibanDigits(s) { return s.replace(/[A-Z]/g, function (c) { return String(c.charCodeAt(0) - 55); }); }
  function ibanOk(s) {
    if (!/^[A-Z]{2}\d\d[A-Z0-9]{11,30}$/.test(s)) return false;
    if (s.slice(0, 2) === 'CZ' && s.length !== 24) return false;
    return mod97(ibanDigits(s.slice(4) + s.slice(0, 4))) === 1;
  }
  // Czech account number: prefix (up to 6 digits) and number (2 to 10 digits), each with a weighted sum
  // divisible by 11 (ČNB decree 169/2011 Coll.); the number needs at least two non-zero digits.
  function accOk(prefix, number) {
    var wp = [10, 5, 8, 4, 2, 1], wn = [6, 3, 7, 9, 10, 5, 8, 4, 2, 1], a = 0, b = 0, i;
    var p = ('000000' + prefix).slice(-6), n = ('0000000000' + number).slice(-10);
    for (i = 0; i < 6; i++) a += wp[i] * Number(p[i]);
    for (i = 0; i < 10; i++) b += wn[i] * Number(n[i]);
    return a % 11 === 0 && b % 11 === 0 && /[1-9].*[1-9]/.test(n);
  }
  function czIban(prefix, number, bank) {
    var bban = bank + ('000000' + prefix).slice(-6) + ('0000000000' + number).slice(-10);
    var ck = 98 - mod97(ibanDigits(bban + 'CZ00'));
    return 'CZ' + ('0' + ck).slice(-2) + bban;
  }
  // What the visitor typed: {iban, err}. err: '' | 'empty' | 'format' | 'acc' | 'iban' | 'foreign'.
  function account(raw) {
    var s = String(raw == null ? '' : raw).replace(/\s+/g, '').toUpperCase();
    if (!s) return { iban: '', err: 'empty' };
    var dom = /^(?:(\d{1,6})-)?(\d{2,10})\/(\d{4})$/.exec(s);
    if (dom) {
      if (!accOk(dom[1] || '', dom[2])) return { iban: '', err: 'acc' };
      return { iban: czIban(dom[1] || '', dom[2], dom[3]), err: '' };
    }
    if (/^[A-Z]{2}\d\d/.test(s)) {
      if (!ibanOk(s)) return { iban: '', err: 'iban' };
      if (s.slice(0, 2) !== 'CZ') return { iban: '', err: 'foreign' };
      return { iban: s, err: '' };
    }
    return { iban: '', err: 'format' };
  }
  function ibanShow(s) { return String(s || '').replace(/(.{4})/g, '$1 ').trim(); }

  // Variable symbol for the payment: digits only, at most 10; '' when there are none or too many.
  function vs(t) {
    var d = String(t == null ? '' : t).replace(/\D/g, '');
    return /^\d{1,10}$/.test(d) ? d : '';
  }

  // QR Platba (SPAYD 1.0). amount in CZK; '' when the amount does not fit or is not positive.
  // Values must not contain '*' (field separator), it is written as %2A.
  function spd(o) {
    var am = Number(o.amount);
    if (!o.iban || !(am > 0)) return '';
    var a = am.toFixed(2);
    if (a.length > 10) return '';
    var sv = function (t, max) { return plain(t).slice(0, max).replace(/\*/g, '%2A'); };
    var p = 'SPD*1.0*ACC:' + o.iban + '*AM:' + a + '*CC:CZK';
    var v = vs(o.vs);
    if (v) p += '*X-VS:' + v;
    var msg = sv(o.msg, 60);
    if (msg) p += '*MSG:' + msg;
    return p;
  }

  // IČO: 8 digits, the last one a weighted mod 11 check digit.
  function icoOk(t) {
    var s = String(t == null ? '' : t).replace(/\s/g, '');
    if (!/^\d{8}$/.test(s)) return '';
    var w = 0;
    for (var i = 0; i < 7; i++) w += Number(s[i]) * (8 - i);
    return (11 - w % 11) % 10 === Number(s[7]) ? s : '';
  }

  // ARES answer to {ico, name, dic, street, zip, city, form}, or null. Only strings and numbers at known
  // places, whitespace and control characters folded, lengths cut.
  function ares(j, want) {
    if (!j || typeof j !== 'object' || Array.isArray(j)) return null;
    var str = function (x, max) {
      var s = typeof x === 'string' ? x : typeof x === 'number' && isFinite(x) ? String(x) : '';
      return s.replace(/[\u0000-\u001f\u007f-\u009f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max || 120);
    };
    var sd = j.sidlo && typeof j.sidlo === 'object' && !Array.isArray(j.sidlo) ? j.sidlo : {};
    var cd = str(sd.cisloDomovni, 10), co = str(sd.cisloOrientacni, 10) + str(sd.cisloOrientacniPismeno, 3);
    var num = cd && co ? cd + '/' + co : cd || co;
    var street = '';
    if (str(sd.nazevUlice)) street = str(sd.nazevUlice) + (num ? ' ' + num : '');
    else if (num) street = (str(sd.nazevCastiObce) || str(sd.nazevObce)) + ' ' + num;
    else if (str(sd.textovaAdresa, 200)) street = str(sd.textovaAdresa, 200).split(',')[0];
    var psc = str(sd.psc, 10).replace(/\s/g, '');
    var city = str(sd.nazevObce), part = str(sd.nazevMestskeCastiObvodu);
    if (part && city && part.indexOf(city) === 0) city = part;
    var ico = icoOk(str(j.ico, 12));
    var o = {
      ico: ico, name: str(j.obchodniJmeno, 160), street: street.slice(0, 160),
      zip: /^\d{5}$/.test(psc) ? psc.slice(0, 3) + ' ' + psc.slice(3) : psc,
      city: city, form: /^\d{3}$/.test(str(j.pravniForma, 5)) ? str(j.pravniForma, 5) : ''
    };
    var dic = str(j.dic, 14).replace(/\s/g, '').toUpperCase();
    o.dic = /^CZ\d{8,10}$/.test(dic) ? dic : '';
    if (!o.name || !o.ico || (want && o.ico !== want)) return null;
    return o;
  }

  var api = { qrMatrix: qrMatrix, qrSvg: qrSvg, qrDataUrl: qrDataUrl, plain: plain, ibanOk: ibanOk, accOk: accOk,
    czIban: czIban, account: account, ibanShow: ibanShow, vs: vs, spd: spd, icoOk: icoOk, ares: ares };
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.FixbillCZ = api;
})(this);
