/* Fixbill template generator: fills a quote, invoice, job report, handover protocol, delivery note or payment
   receipt in the browser and prints it (Save as PDF). Nothing is sent anywhere, with one exception: on the Czech
   invoice pages (C.cz) the button "Načíst z ARES" asks the public ARES register for the typed IČO, only when the
   visitor clicks it. The same pages put a QR Platba code on the invoice (fixbill/czpay.js). The German invoice pages
   (C.payqr) put a GiroCode on it, the Slovak ones PAY by square, and their button "Načítať z registra" (C.sk) asks the
   Slovak register RPO for the typed IČO, only on a click (fixbill/eupay.js). The form is rendered by
   fixbill/_build/build.py, the page config sits in #gen-cfg. Job reports (C.kind == 'report') have three line lists,
   an optional price switch and signature pads; handover protocols (C.kind == 'handover') have a result choice, a
   defects list, a list of handed-over items and the same pads. Delivery notes (C.kind == 'delivery') have one list
   of goods without prices and a "received by" block with name, date and pad; payment receipts (C.kind == 'receipt')
   have no lines, an amount with an optional amount in words typed by the visitor, the payment method and one pad.
   The signatures live only in this page and are never written to localStorage. C.store lets pages share one draft
   (the Czech invoice pages share the supplier); C.ui.next adds "next invoice": keeps the supplier, clears the buyer
   and the lines and raises the number by one. */
(function () {
  'use strict';
  var cfgEl = document.getElementById('gen-cfg');
  var form = document.getElementById('gen-form');
  var out = document.getElementById('gen-doc');
  if (!cfgEl || !form || !out) return;
  var C = JSON.parse(cfgEl.textContent);
  var D = C.doc, U = C.ui;
  var REPORT = C.kind === 'report';
  var HANDOVER = C.kind === 'handover';
  var DELIVERY = C.kind === 'delivery';
  var RECEIPT = C.kind === 'receipt';
  var LINES = REPORT || HANDOVER || DELIVERY || RECEIPT;  // lists of lines that may be empty, signature pads
  var KEY = 'fixbill-gen:' + (C.store || C.id);
  var CZ = C.cz && window.FixbillCZ ? window.FixbillCZ : null;  // ARES and QR Platba (Czech invoice pages)
  // German and Slovak invoice pages: GiroCode or PAY by square (C.payqr), the Slovak register RPO (C.sk).
  // fixbill/eupay.js builds the payloads, fixbill/czpay.js draws the QR code.
  var EU = (C.payqr || C.sk) && window.FixbillEU && window.FixbillCZ ? window.FixbillEU : null;
  var PQ = EU && C.payqr ? C.payqr : null;
  var SK = EU && C.sk ? C.sk : null;

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function isoDay(off) {
    var d = new Date();
    d.setDate(d.getDate() + (off || 0));
    return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  }
  function num(s) {
    s = String(s == null ? '' : s).replace(/[\s  ']/g, '');
    var c = s.lastIndexOf(','), p = s.lastIndexOf('.');
    if (c >= 0 && p >= 0) s = c > p ? s.replace(/\./g, '').replace(',', '.') : s.replace(/,/g, '');
    else if (c >= 0) s = (!C.decComma && /^\d{1,3}(,\d{3})+$/.test(s)) ? s.replace(/,/g, '') : s.replace(',', '.');
    var n = parseFloat(s);
    return isFinite(n) ? n : 0;
  }
  function r2(x) { return Math.round((x + Number.EPSILON) * 100) / 100; }

  var fields = Array.prototype.slice.call(form.querySelectorAll('[data-f]'));
  var byName = {};
  fields.forEach(function (el) { byName[el.name] = el; });
  // Checkboxes are stored as '1' or '', a radio group as the value of its checked button.
  function getV(el) {
    if (el.type === 'radio') {
      var on = form.querySelector('input[type=radio][name="' + el.name + '"]:checked');
      return on ? on.value : '';
    }
    return el.type === 'checkbox' ? (el.checked ? '1' : '') : el.value;
  }
  function setV(el, v) {
    if (el.type === 'radio') el.checked = el.value === v;
    else if (el.type === 'checkbox') el.checked = !!v;
    else el.value = v;
  }

  // Line lists: quotes and invoices have one ('items'), job reports have labour, material and travel.
  var LISTS = C.lists || [{ key: 'items', box: 'gen-items', add: 'gen-add', cols: ['d', 'q', 'u', 'p'],
    labels: [U.desc, U.qty, U.unit, U.price], ex: C.items }];
  function blank(L) {
    var r = {};
    L.cols.forEach(function (c) { r[c] = c === 'q' && !LINES ? '1' : ''; });
    return r;
  }

  // Defaults: values rendered into the form, dates relative to today, example lines from the config.
  fields.forEach(function (el) {
    if (el.dataset.off != null && !el.value) el.value = isoDay(parseInt(el.dataset.off, 10));
  });
  var defaults = { f: {} };
  LISTS.forEach(function (L) {
    defaults[L.key] = L.ex.map(function (row) {
      var r = {};
      L.cols.forEach(function (c, k) { r[c] = row[k]; });
      return r;
    });
  });
  fields.forEach(function (el) { defaults.f[el.name] = getV(el); });

  var state = JSON.parse(JSON.stringify(defaults));
  try {
    var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved && saved.f && LISTS.every(function (L) { return Array.isArray(saved[L.key]); })) state = saved;
  } catch (e) { /* storage blocked: work without it */ }
  // Keep fresh dates when the saved draft has none.
  Object.keys(defaults.f).forEach(function (k) { if (state.f[k] == null) state.f[k] = defaults.f[k]; });
  fields.forEach(function (el) { if (state.f[el.name] != null) setV(el, state.f[el.name]); });
  if (byName.tax && byName.tax.selectedIndex < 0) byName.tax.selectedIndex = 0;

  function save() {
    // Only the form fields and lines: signatures are never stored.
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* ignore */ }
  }

  // ---- line rows ----
  function input(cls, val, label, mode) {
    var i = document.createElement('input');
    i.type = 'text';
    i.className = cls;
    i.value = val == null ? '' : val;
    i.setAttribute('aria-label', label);
    i.placeholder = label;
    if (mode) i.inputMode = mode;
    return i;
  }
  function drawList(L) {
    var box = document.getElementById(L.box);
    if (!box) return;
    box.textContent = '';
    state[L.key].forEach(function (it, idx) {
      var row = document.createElement('div');
      row.className = LINES ? 'item r' + L.cols.length : 'item';
      if (HANDOVER) row.className += ' k-' + L.key;
      L.cols.forEach(function (c, k) {
        var el = input(c, it[c], L.labels[k], c === 'q' || c === 'p' ? 'decimal' : null);
        el.addEventListener('input', function () {
          state[L.key][idx][c] = el.value;
          update();
        });
        row.appendChild(el);
      });
      var x = document.createElement('button');
      x.type = 'button';
      x.textContent = '×';
      x.setAttribute('aria-label', U.remove);
      x.title = U.remove;
      x.addEventListener('click', function () {
        state[L.key].splice(idx, 1);
        if (!state[L.key].length && !LINES) state[L.key].push(blank(L));
        drawList(L);
        update();
      });
      row.appendChild(x);
      box.appendChild(row);
    });
  }
  function drawLists() { LISTS.forEach(drawList); }

  // ---- signature pads (job reports, handover protocols, delivery notes, receipts) ----
  // Strokes are kept as points relative to the pad (0..1), so the pad can be resized and the signature
  // exported at a fixed size. Plain canvas and pointer events, no library.
  var pads = {};
  function Pad(key) {
    var cv = document.getElementById('pad-' + key);
    if (!cv || !cv.getContext) return null;
    var ctx = cv.getContext('2d');
    var strokes = [], cur = null, img = '';
    function paint(c, w, h, lw) {
      c.clearRect(0, 0, w, h);
      c.strokeStyle = c.fillStyle = '#111827';
      c.lineWidth = lw;
      c.lineCap = c.lineJoin = 'round';
      strokes.forEach(function (s) {
        c.beginPath();
        if (s.length === 1) {
          c.arc(s[0][0] * w, s[0][1] * h, lw / 2, 0, 2 * Math.PI);
          c.fill();
          return;
        }
        c.moveTo(s[0][0] * w, s[0][1] * h);
        for (var i = 1; i < s.length; i++) {
          var a = s[i - 1], b = s[i];
          c.quadraticCurveTo(a[0] * w, a[1] * h, (a[0] + b[0]) / 2 * w, (a[1] + b[1]) / 2 * h);
        }
        var l = s[s.length - 1];
        c.lineTo(l[0] * w, l[1] * h);
        c.stroke();
      });
    }
    function draw() { paint(ctx, cv.width, cv.height, 2.4 * (window.devicePixelRatio || 1)); }
    function size() {
      var r = cv.getBoundingClientRect(), dpr = window.devicePixelRatio || 1;
      if (!r.width) return;
      cv.width = Math.round(r.width * dpr);
      cv.height = Math.round(r.height * dpr);
      draw();
    }
    function pt(e) {
      var r = cv.getBoundingClientRect();
      return [Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)),
        Math.min(1, Math.max(0, (e.clientY - r.top) / r.height))];
    }
    function exportImg() {
      if (!strokes.length) return '';
      var c = document.createElement('canvas');
      c.width = 900; c.height = 300;
      paint(c.getContext('2d'), c.width, c.height, 6);
      try { return c.toDataURL('image/png'); } catch (e) { return ''; }
    }
    cv.addEventListener('pointerdown', function (e) {
      if (e.button > 0) return;
      e.preventDefault();
      try { cv.setPointerCapture(e.pointerId); } catch (x) { /* ignore */ }
      cur = [pt(e)];
      strokes.push(cur);
      draw();
    });
    cv.addEventListener('pointermove', function (e) {
      if (!cur) return;
      e.preventDefault();
      var evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
      (evs.length ? evs : [e]).forEach(function (ev) { cur.push(pt(ev)); });
      draw();
    });
    function end() {
      if (!cur) return;
      cur = null;
      img = exportImg();
      render();
    }
    cv.addEventListener('pointerup', end);
    cv.addEventListener('pointercancel', end);
    cv.addEventListener('lostpointercapture', end);
    if (window.ResizeObserver) new window.ResizeObserver(size).observe(cv);
    else window.addEventListener('resize', size);
    size();
    return {
      img: function () { return img; },
      clear: function () { strokes = []; cur = null; img = ''; draw(); }
    };
  }
  if (LINES) {
    (C.sign || []).forEach(function (s) { var p = Pad(s[0]); if (p) pads[s[0]] = p; });
    Array.prototype.forEach.call(form.querySelectorAll('[data-pad-clear]'), function (b) {
      b.addEventListener('click', function () {
        var p = pads[b.getAttribute('data-pad-clear')];
        if (p) { p.clear(); render(); }
      });
    });
  }

  // ---- document ----
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function val(name) { return state.f[name] == null ? '' : String(state.f[name]).trim(); }
  function phText(name) {
    var f = byName[name];
    return f ? (f.placeholder || f.dataset.label || '') : '';
  }
  // Value or a grey placeholder (hidden in print).
  function v(tag, cls, name) {
    var t = val(name);
    if (t) return el(tag, cls, t);
    var e = el(tag, cls);
    e.appendChild(el('span', 'ph', phText(name)));
    return e;
  }
  function date(name) {
    var t = val(name);
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(t);
    if (!m) return t;
    try { return new Intl.DateTimeFormat(C.locale).format(new Date(+m[1], +m[2] - 1, +m[3])); }
    catch (e) { return t; }
  }
  function money(x) {
    var cur = val('cur') || C.currency;
    try { return new Intl.NumberFormat(C.locale, { style: 'currency', currency: cur }).format(x); }
    catch (e) { return x.toFixed(2) + ' ' + cur; }
  }
  function qty(x) {
    try { return new Intl.NumberFormat(C.locale, { maximumFractionDigits: 3 }).format(x); }
    catch (e) { return String(x); }
  }
  function pct() { return /^(en|it|pl)/.test(C.locale) ? '%' : ' %'; }
  function taxInfo() {
    var s = byName.tax;
    if (!s) return { rate: 0, none: true, note: '', label: D.tax };
    var o = s.options[s.selectedIndex] || s.options[0];
    if (!o || /^none/.test(o.value)) return { rate: 0, none: true, note: o ? o.dataset.note || '' : '', label: D.tax };
    var rate = o.value === 'custom' ? num(val('taxrate')) : num(o.value);
    return { rate: rate, none: false, note: o.dataset.note || '', label: o.dataset.tax || D.tax };
  }
  function party(title, prefix) {
    var s = el('section');
    s.appendChild(el('h3', null, title));
    s.appendChild(v('p', 'nm', prefix + 'name'));
    ['addr', 'ids', 'extra', 'contact'].forEach(function (k) {
      if (byName[prefix + k]) {
        var t = val(prefix + k);
        // an IČO typed only into the ARES field still gets onto the invoice
        if (!t && k === 'ids' && CZ && CZ.icoOk(val(prefix + 'ico'))) {
          s.appendChild(el('p', 'pre', C.cz.icoL + ' ' + CZ.icoOk(val(prefix + 'ico'))));
          return;
        }
        if (!t && k === 'ids' && SK && EU.icoSk(val(prefix + 'ico'))) {
          s.appendChild(el('p', 'pre', SK.icoL + ' ' + EU.icoSk(val(prefix + 'ico'))));
          return;
        }
        if (t || k === 'addr') s.appendChild(v('p', 'pre', prefix + k));
      }
    });
    return s;
  }
  function head(paper) {
    var hd = el('header', 'd-head');
    var left = el('div');
    left.appendChild(el('h2', 'd-title', D.title));
    var no = el('p', 'd-no', D.no + ' ');
    no.appendChild(val('number') ? document.createTextNode(val('number')) : el('span', 'ph', phText('number')));
    left.appendChild(no);
    hd.appendChild(left);
    var dl = el('dl', 'd-dates');
    C.dates.forEach(function (k) {
      if (!byName[k] || !val(k)) return;
      dl.appendChild(el('dt', null, byName[k].dataset.label));
      dl.appendChild(el('dd', null, date(k)));
    });
    hd.appendChild(dl);
    paper.appendChild(hd);
    var parties = el('div', 'd-parties');
    parties.appendChild(party(D.seller, 's_'));
    parties.appendChild(party(D.buyer, 'b_'));
    paper.appendChild(parties);
  }
  function block(paper, k, always) {
    if (!byName[k] || (!val(k) && !always)) return;
    var b = el('div', 'd-block');
    b.appendChild(el('h3', null, byName[k].dataset.label));
    b.appendChild(v('p', 'pre', k));
    paper.appendChild(b);
  }
  function grand(net, tax) { return tax.none ? net : r2(net + r2(net * tax.rate / 100)); }
  function totals(paper, net, tax) {
    var tot = el('div', 'd-tot');
    function row(a, b, cls) {
      var d = el('div', cls);
      d.appendChild(el('span', null, a));
      d.appendChild(el('span', null, b));
      tot.appendChild(d);
    }
    if (tax.none) {
      row(D.total, money(net), 'big');
    } else {
      var t = r2(net * tax.rate / 100);
      row(D.net, money(net));
      row(tax.label + ' ' + qty(tax.rate) + pct(), money(t));
      row(D.total, money(r2(net + t)), 'big');
    }
    paper.appendChild(tot);
    if (tax.note) paper.appendChild(el('p', 'd-taxnote', tax.note));
  }
  function signBoxes(paper, cls, withPads) {
    var sg = el('div', cls);
    C.sign.forEach(function (s) {
      var label = withPads ? s[1] : s;
      var box = el('section');
      var line = el('div');
      var p = withPads && pads[s[0]];
      if (p && p.img()) {
        var im = el('img');
        im.src = p.img();
        im.alt = label;
        line.appendChild(im);
      }
      box.appendChild(line);
      box.appendChild(el('p', null, label));
      if (withPads && s[0] === 'cust' && val('signer')) box.appendChild(el('p', 'nm', val('signer')));
      if (withPads && s[0] === 'contr' && val('signer_c')) box.appendChild(el('p', 'nm', val('signer_c')));
      if (withPads && s[0] === 'cust' && byName.rdate && val('rdate')) box.appendChild(el('p', 'dt', date('rdate')));
      sg.appendChild(box);
    });
    paper.appendChild(sg);
  }

  function renderDoc() {
    var tax = taxInfo();
    var paper = el('div', 'paper');
    head(paper);
    ['site', 'start'].forEach(function (k) { block(paper, k); });

    var tbl = el('table', 'd-items');
    var thead = el('thead'), tr = el('tr');
    [D.desc, D.qty, D.unit, tax.none ? D.price : D.priceNet, tax.none ? D.amount : D.amountNet].forEach(function (h) {
      tr.appendChild(el('th', null, h));
    });
    thead.appendChild(tr);
    tbl.appendChild(thead);
    var tb = el('tbody'), net = 0;
    state.items.forEach(function (it) {
      if (!String(it.d || '').trim() && !String(it.p || '').trim()) return;
      var q = num(it.q), p = num(it.p), line = r2(q * p);
      net = r2(net + line);
      var r = el('tr');
      r.appendChild(el('td', null, it.d || ''));
      r.appendChild(el('td', null, qty(q)));
      r.appendChild(el('td', null, it.u || ''));
      r.appendChild(el('td', null, money(p)));
      r.appendChild(el('td', null, money(line)));
      tb.appendChild(r);
    });
    tbl.appendChild(tb);
    paper.appendChild(tbl);
    totals(paper, net, tax);

    var pay = el('dl', 'd-pay'), any = false;
    C.pay.forEach(function (k) {
      var t = val(k);
      if (k === 'ref' && !t && C.refFromNumber) t = val('number').replace(/\D/g, '');
      if (!byName[k] || !t) return;
      any = true;
      var w = el('div');
      w.appendChild(el('dt', null, byName[k].dataset.label));
      w.appendChild(el('dd', null, k === 'due' ? date(k) : t));
      pay.appendChild(w);
    });
    var qr = CZ ? qrInfo(grand(net, tax)) : PQ ? euQrInfo(grand(net, tax)) : null;
    if (qr && qr.text) {
      // pay details and the QR code side by side; without a code the document stays as before
      var row = el('div', 'd-payrow');
      if (any) row.appendChild(pay);
      var fig = el('figure', 'd-qr');
      var img = el('img');
      img.src = window.FixbillCZ.qrDataUrl(qr.text);
      img.alt = (CZ ? C.cz : PQ).qrAlt;
      img.width = img.height = 112;
      fig.appendChild(img);
      fig.appendChild(el('figcaption', null, (CZ ? C.cz : PQ).qrCap));
      row.appendChild(fig);
      paper.appendChild(row);
    } else if (any) paper.appendChild(pay);

    if (val('notes')) paper.appendChild(el('p', 'd-notes', val('notes')));
    if (C.sign) signBoxes(paper, 'd-sign', false);
    return paper;
  }

  // QR Platba for the invoice: {text, msg} where msg is the line under the account field ('' when empty).
  function invoiceNet() {
    var net = 0;
    state.items.forEach(function (it) {
      if (!String(it.d || '').trim() && !String(it.p || '').trim()) return;
      net = r2(net + r2(num(it.q) * num(it.p)));
    });
    return net;
  }
  function qrInfo(total) {
    var M = C.cz.msg, acc = CZ.account(val('account'));
    if (acc.err === 'empty') return { text: '', msg: M.empty };
    if (acc.err) return { text: '', msg: M[acc.err], bad: true };
    if ((val('cur') || C.currency) !== 'CZK') return { text: '', msg: M.cur };
    if (!(total > 0)) return { text: '', msg: M.amount };
    var ref = val('ref') || (C.refFromNumber ? val('number') : '');
    var text = CZ.spd({ iban: acc.iban, amount: total, vs: ref, msg: (D.title + ' ' + val('number')).trim() });
    if (!text) return { text: '', msg: M.big, bad: true };
    var vsOk = !ref || !!CZ.vs(ref);
    return { text: text, msg: (vsOk ? M.ok : M.okNoVs).replace('{iban}', CZ.ibanShow(acc.iban)) };
  }

  // GiroCode (German pages) or PAY by square (Slovak pages): only with a valid SEPA IBAN, in euros, with an amount
  // and the supplier's name (the beneficiary name the bank app shows). Same {text, msg, bad} as qrInfo.
  function euQrInfo(total) {
    var M = PQ.msg, acc = EU.findIban(val('account'));
    if (acc.err === 'empty') return { text: '', msg: M.empty };
    if (acc.err) return { text: '', msg: M[acc.err], bad: true };
    if ((val('cur') || C.currency) !== 'EUR') return { text: '', msg: M.cur };
    if (!(total > 0)) return { text: '', msg: M.amount };
    var name = val('s_name'), no = val('number'), text, vsOk = true;
    if (!name) return { text: '', msg: M.name };
    if (PQ.kind === 'epc') {
      // Verwendungszweck: what the visitor typed, otherwise "Rechnung <number>"
      text = EU.epc({ name: name, iban: acc.iban, amount: total, text: val('ref') || (D.title + ' ' + no).trim() });
    } else {
      // variable symbol: typed or the digits of the invoice number, at most 10 digits (as on the Czech pages)
      var ref = val('ref') || (C.refFromNumber ? no : ''), vs = ref.replace(/\D/g, '');
      vsOk = !ref || /^\d{1,10}$/.test(vs);
      text = EU.bysquare({ iban: acc.iban, amount: total, vs: vsOk ? vs : '', due: val('due').replace(/-/g, ''),
        note: (D.title + ' ' + no).trim(), name: name });
    }
    if (!text) return { text: '', msg: M.big, bad: true };
    return { text: text, msg: (vsOk ? M.ok : M.okNoVs).replace('{iban}', EU.ibanShow(acc.iban)).replace('{name}', name) };
  }

  // Job report: what was done, who worked how long, what was used; prices only when switched on.
  function reportTotals(rows, L) {
    var net = 0, hours = 0;
    rows.forEach(function (it) {
      var q = num(it.q), line = r2(q * num(it.p));
      net = r2(net + line);
      if (L.key === 'labour') hours = r2(hours + q);
    });
    return { net: net, hours: hours };
  }
  function filled(L) {
    return state[L.key].filter(function (it) {
      return L.cols.some(function (c) { return String(it[c] || '').trim(); });
    });
  }
  function renderReport() {
    var prices = !!val('prices');
    var paper = el('div', 'paper report');
    head(paper);
    ['job', 'site'].forEach(function (k) { block(paper, k); });
    block(paper, 'work', true);
    var net = 0;
    LISTS.forEach(function (L) {
      var rows = filled(L);
      if (!rows.length) return;
      var sums = reportTotals(rows, L);
      net = r2(net + sums.net);
      paper.appendChild(el('h3', 'd-sub', L.title));
      var tbl = el('table', 'd-items'), thead = el('thead'), tr = el('tr');
      var cols = L.cols.filter(function (c) { return prices || c !== 'p'; });
      cols.forEach(function (c) { tr.appendChild(el('th', null, L.head[L.cols.indexOf(c)])); });
      if (prices) tr.appendChild(el('th', null, D.amount));
      thead.appendChild(tr);
      tbl.appendChild(thead);
      var tb = el('tbody');
      rows.forEach(function (it) {
        var r = el('tr');
        cols.forEach(function (c) {
          var t = it[c] || '';
          if (c === 'q') t = qty(num(t));
          else if (c === 'p') t = money(num(t));
          r.appendChild(el('td', null, t));
        });
        if (prices) r.appendChild(el('td', null, money(r2(num(it.q) * num(it.p)))));
        tb.appendChild(r);
      });
      tbl.appendChild(tb);
      if (L.key === 'labour') {
        var tf = el('tfoot'), fr = el('tr');
        fr.appendChild(el('td', null, D.hoursTotal));
        fr.appendChild(el('td', null, qty(sums.hours)));
        if (prices) { fr.appendChild(el('td')); fr.appendChild(el('td', null, money(sums.net))); }
        tf.appendChild(fr);
        tbl.appendChild(tf);
      }
      paper.appendChild(tbl);
    });
    if (prices) totals(paper, net, taxInfo());
    if (val('notes')) block(paper, 'notes');
    if (val('confirm')) paper.appendChild(el('p', 'd-confirm', val('confirm')));
    signBoxes(paper, 'd-sign rep', true);
    return paper;
  }

  // Handover protocol: what is handed over, the result (accepted, accepted with defects, refused), the defects
  // with place and agreed deadline, handed-over documents and items, remarks, two signatures.
  function result() {
    var r = val('result');
    return D.res && D.res[r] ? r : 'ok';
  }
  function lineTable(paper, L, numbered) {
    var rows = filled(L);
    if (!rows.length) return;
    paper.appendChild(el('h3', 'd-sub', L.title));
    var tbl = el('table', 'd-items d-list'), thead = el('thead'), tr = el('tr');
    if (numbered) tr.appendChild(el('th', 'n', D.nr));
    L.head.forEach(function (h) { tr.appendChild(el('th', null, h)); });
    thead.appendChild(tr);
    tbl.appendChild(thead);
    var tb = el('tbody');
    rows.forEach(function (it, i) {
      var r = el('tr');
      if (numbered) r.appendChild(el('td', 'n', String(i + 1)));
      L.cols.forEach(function (c) { r.appendChild(el('td', null, it[c] || '')); });
      tb.appendChild(r);
    });
    tbl.appendChild(tb);
    paper.appendChild(tbl);
  }
  function renderHandover() {
    var res = result();
    var paper = el('div', 'paper handover');
    head(paper);
    ['job', 'site'].forEach(function (k) { block(paper, k); });
    block(paper, 'subject', true);
    var box = el('div', 'd-result r-' + res);
    box.appendChild(el('h3', null, D.resultH));
    box.appendChild(el('p', 'res', D.res[res]));
    if (res === 'defects' && D.reserve) box.appendChild(el('p', null, D.reserve));
    if (res === 'refused') {
      var why = el('p', null, D.reasonL + ' ');
      why.appendChild(val('reason') ? document.createTextNode(val('reason')) : el('span', 'ph', phText('reason')));
      box.appendChild(why);
    }
    paper.appendChild(box);
    LISTS.forEach(function (L) {
      if (L.key === 'defects' && res === 'ok') return;
      lineTable(paper, L, L.key === 'defects');
    });
    if (val('notes')) block(paper, 'notes');
    signBoxes(paper, 'd-sign rep', true);
    return paper;
  }

  // Delivery note: supplier, recipient, delivery date, the customer's order or reference, delivery address, the
  // goods with quantity and unit (no prices), a note, the confirmation sentence and the "received by" block.
  function renderDelivery() {
    var paper = el('div', 'paper delivery');
    head(paper);
    ['oref', 'site'].forEach(function (k) { block(paper, k); });
    LISTS.forEach(function (L) {
      if (filled(L).length) { lineTable(paper, L, true); return; }
      // No lines: empty rows to fill in by hand (a blank delivery note).
      paper.appendChild(el('h3', 'd-sub', L.title));
      var tbl = el('table', 'd-items d-list blank'), thead = el('thead'), tr = el('tr'), tb = el('tbody');
      tr.appendChild(el('th', 'n', D.nr));
      L.head.forEach(function (h) { tr.appendChild(el('th', null, h)); });
      thead.appendChild(tr);
      tbl.appendChild(thead);
      for (var i = 0; i < 8; i++) {
        var r = el('tr');
        r.appendChild(el('td', 'n'));
        L.cols.forEach(function () { r.appendChild(el('td')); });
        tb.appendChild(r);
      }
      tbl.appendChild(tb);
      paper.appendChild(tbl);
    });
    if (val('notes')) block(paper, 'notes');
    if (val('confirm')) paper.appendChild(el('p', 'd-confirm', val('confirm')));
    signBoxes(paper, 'd-sign rep', true);
    return paper;
  }

  // Payment receipt: who received and who paid, the amount (with the amount in words exactly as typed), the tax
  // contained in it where the page offers a tax choice, what the payment is for, method, place, remaining balance.
  function renderReceipt() {
    var paper = el('div', 'paper receipt');
    head(paper);
    var amount = num(val('amount'));
    var box = el('div', 'd-amount');
    box.appendChild(el('h3', null, D.amountH));
    box.appendChild(val('amount') ? el('p', 'amt', money(amount)) : v('p', 'amt', 'amount'));
    if (val('words')) box.appendChild(el('p', 'words', D.wordsL + ' ' + val('words')));
    var tax = taxInfo();
    if (byName.tax && !tax.none && val('amount')) {
      var t = r2(amount * tax.rate / (100 + tax.rate));
      box.appendChild(el('p', 'tax', D.taxIncl + ' ' + qty(tax.rate) + pct() + ' ' + tax.label + ': ' + money(t)));
    }
    if (tax.note) box.appendChild(el('p', 'tax', tax.note));
    paper.appendChild(box);
    block(paper, 'purpose', true);
    var pay = el('dl', 'd-pay'), any = false;
    ['method', 'place', 'balance'].forEach(function (k) {
      var t = val(k);
      if (!byName[k] || !t) return;
      if (k === 'method') t = (D.pm && D.pm[t]) || t;
      if (k === 'balance') t = money(num(t));
      any = true;
      var w = el('div');
      // the form label may end with "(optional)"; the printed document shows the label without it
      w.appendChild(el('dt', null, byName[k].dataset.label.replace(/\s*\([^)]*\)\s*$/, '')));
      w.appendChild(el('dd', null, t));
      pay.appendChild(w);
    });
    if (any) paper.appendChild(pay);
    if (val('notes')) block(paper, 'notes');
    if (val('confirm')) paper.appendChild(el('p', 'd-confirm', val('confirm')));
    signBoxes(paper, 'd-sign rep one', true);
    return paper;
  }

  function render() {
    var paper = REPORT ? renderReport() : HANDOVER ? renderHandover() : DELIVERY ? renderDelivery() :
      RECEIPT ? renderReceipt() : renderDoc();
    paper.appendChild(el('p', 'd-made', C.made));
    out.textContent = '';
    out.appendChild(paper);
  }

  function update() {
    fields.forEach(function (f) { state.f[f.name] = getV(f); });
    if (byName.taxrate) byName.taxrate.closest('label').hidden = !(byName.tax && byName.tax.value === 'custom');
    if (byName.prices) form.classList.toggle('no-prices', !byName.prices.checked);
    if (HANDOVER) {
      var res = result();
      ['ok', 'defects', 'refused'].forEach(function (r) { form.classList.toggle('res-' + r, r === res); });
      if (byName.reason) byName.reason.closest('label').hidden = res !== 'refused';
    }
    if (CZ || PQ) {
      var am = document.getElementById('acc-msg');
      if (am) {
        var qi = (CZ ? qrInfo : euQrInfo)(grand(invoiceNet(), taxInfo()));
        am.textContent = qi.msg;
        am.className = 'gen-hint acc-msg' + (qi.bad ? ' bad' : qi.text ? ' ok' : '');
      }
    }
    save();
    render();
  }

  form.addEventListener('input', function (e) { if (e.target.dataset.f != null || e.target.name) update(); });
  form.addEventListener('change', update);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  LISTS.forEach(function (L) {
    var b = document.getElementById(L.add);
    if (!b) return;
    b.addEventListener('click', function () {
      state[L.key].push(blank(L));
      drawList(L);
      update();
      var rows = document.querySelectorAll('#' + L.box + ' .item .' + L.cols[0]);
      if (rows.length) rows[rows.length - 1].focus();
    });
  });
  document.getElementById('gen-reset').addEventListener('click', function () {
    if (!window.confirm(U.resetAsk)) return;
    state = JSON.parse(JSON.stringify(defaults));
    fields.forEach(function (f) { setV(f, state.f[f.name]); });
    try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ }
    Object.keys(pads).forEach(function (k) { pads[k].clear(); });
    drawLists();
    update();
  });

  // ---- ARES (Czech invoice pages): fills name, address, IČO and DIČ of the supplier or the buyer ----
  // The answer is foreign data: it goes only through FixbillCZ.ares (strings at known places, cut lengths) and
  // into form fields as plain values, never as HTML.
  var ARES_URL = 'https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/';
  function aresLookup(p) {
    var btn = document.getElementById('ares-btn-' + p), msg = document.getElementById('ares-msg-' + p);
    var M = C.cz.msg;
    function say(t, cls) { if (msg) { msg.textContent = t; msg.className = 'ares-msg' + (cls ? ' ' + cls : ''); } }
    var raw = val(p + '_ico').replace(/\s/g, '');
    if (/^\d{1,7}$/.test(raw)) raw = ('0000000' + raw).slice(-8);  // older IČO are written without leading zeros
    var ico = CZ.icoOk(raw);
    if (!ico) { say(raw ? M.aresBad : M.aresEmpty, 'bad'); return; }
    if (btn && btn.disabled) return;
    if (btn) btn.disabled = true;
    say(M.aresBusy, 'busy');
    var ctl = null, tmo = null;
    try { ctl = typeof AbortController === 'function' ? new AbortController() : null; } catch (e) { ctl = null; }
    if (ctl) tmo = setTimeout(function () { try { ctl.abort(); } catch (e) { /* ignore */ } }, 10000);
    function done(text, cls, a) {
      if (tmo) clearTimeout(tmo);
      if (btn) btn.disabled = false;
      if (a) {
        var ids = C.cz.icoL + ' ' + a.ico + (a.dic ? '\n' + C.cz.dicL + ' ' + a.dic : '');
        var put = function (n, x) { if (byName[n]) setV(byName[n], x); };
        put(p + '_name', a.name);
        put(p + '_addr', [a.street, (a.zip + ' ' + a.city).trim()].filter(Boolean).join('\n'));
        put(p + '_ids', ids);
        put(p + '_ico', a.ico);
        if (p === 's' && byName.s_extra) {
          // the trade register sentence fits only a sole trader registered under the Trade Licensing Act
          var ex = val('s_extra');
          if (a.form === '101' && !ex) put('s_extra', C.cz.fo);
          else if (a.form !== '101' && ex === C.cz.fo) { put('s_extra', ''); text += ' ' + M.aresReg; }
        }
        update();
      }
      say(text, cls);
    }
    var opt = { headers: { Accept: 'application/json' }, cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer' };
    if (ctl) opt.signal = ctl.signal;
    try {
      window.fetch(ARES_URL + ico, opt).then(function (r) {
        if (r.status === 404 || r.status === 400) return null;
        if (!r.ok) throw new Error('ares ' + r.status);
        return r.json();
      }).then(function (j) {
        var a = j ? CZ.ares(j, ico) : null;
        if (a) done(M.aresOk.replace('{name}', a.name), 'ok', a);
        else done(M.aresNo.replace('{ico}', ico), 'bad');
      }, function () { done(M.aresFail, 'bad'); });
    } catch (e) { done(M.aresFail, 'bad'); }
  }
  if (CZ) {
    ['s', 'b'].forEach(function (p) {
      var b = document.getElementById('ares-btn-' + p);
      if (b) b.addEventListener('click', function () { aresLookup(p); });
      var f = byName[p + '_ico'];
      if (f) f.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { e.preventDefault(); aresLookup(p); }
      });
    });
  }

  // ---- Slovak register RPO (Slovak invoice pages): fills name, address and IČO, for the supplier also the register
  // entry. The Statistical Office answers with CORS for any site; the answer goes only through FixbillEU.rpo and into
  // form fields as plain values. Only the typed IČO is sent, only when the visitor clicks. The register limits how
  // often one address may ask and answers 503 or 429 when busy (measured 8. 12. 2026: two of eight calls five
  // seconds apart, a slow call took 9 s): two more tries, after two and after four seconds, 15 s for each call.
  var RPO_URL = 'https://api.statistics.sk/rpo/v1/search?onlyActive=true&identifier=';
  function rpoLookup(p) {
    var btn = document.getElementById('ares-btn-' + p), msg = document.getElementById('ares-msg-' + p);
    var M = SK.msg;
    function say(t, cls) { if (msg) { msg.textContent = t; msg.className = 'ares-msg' + (cls ? ' ' + cls : ''); } }
    var raw = val(p + '_ico').replace(/\s/g, '');
    var ico = EU.icoSk(raw);
    if (!ico) { say(raw ? M.bad : M.empty, 'bad'); return; }
    if (btn && btn.disabled) return;
    if (btn) btn.disabled = true;
    say(M.busy, 'busy');
    function done(text, cls, a) {
      if (btn) btn.disabled = false;
      if (a) {
        var put = function (n, x) { if (byName[n]) setV(byName[n], x); };
        put(p + '_name', a.name);
        put(p + '_addr', [a.street, (a.zip + ' ' + a.city).trim(), a.country].filter(Boolean).join('\n'));
        put(p + '_ids', SK.icoL + ' ' + a.ico);
        put(p + '_ico', a.ico);
        if (p === 's' && byName.s_extra) {
          // the register entry (§ 3a Obchodného zákonníka) replaces an empty field or one filled from the register
          var ex = val('s_extra');
          // "Živnostenský register, Okresný úrad Košice, číslo zápisu 820-63526"
          var reg = a.reg.name && a.reg.no ?
            [a.reg.name, a.reg.office, SK.regNo + ' ' + a.reg.no].filter(Boolean).join(', ') : '';
          if (reg && (!ex || ex.indexOf(', ' + SK.regNo + ' ') >= 0)) put('s_extra', reg);
        }
        update();
      }
      say(text, cls);
    }
    var tries = 0;
    function go() {
      tries++;
      var ctl = null, tmo = null;
      try { ctl = typeof AbortController === 'function' ? new AbortController() : null; } catch (e) { ctl = null; }
      if (ctl) tmo = setTimeout(function () { try { ctl.abort(); } catch (e) { /* ignore */ } }, 15000);
      var opt = { headers: { Accept: 'application/json' }, cache: 'no-store', credentials: 'omit', referrerPolicy: 'no-referrer' };
      if (ctl) opt.signal = ctl.signal;
      function stop() { if (tmo) clearTimeout(tmo); }
      try {
        window.fetch(RPO_URL + ico, opt).then(function (r) {
          stop();
          if ((r.status === 503 || r.status === 429) && tries < 3) return 'again';
          if (!r.ok) throw new Error('rpo ' + r.status);
          return r.json();
        }).then(function (j) {
          if (j === 'again') { setTimeout(go, 2000 * tries); return; }
          var a = EU.rpo(j, ico);
          if (a) done(M.ok.replace('{name}', a.name), 'ok', a);
          else done(M.none.replace('{ico}', ico), 'bad');
        }, function () { stop(); done(M.fail, 'bad'); });
      } catch (e) { stop(); done(M.fail, 'bad'); }
    }
    go();
  }
  if (SK) {
    ['s', 'b'].forEach(function (p) {
      var b = document.getElementById('ares-btn-' + p);
      if (b) b.addEventListener('click', function () { rpoLookup(p); });
      var f = byName[p + '_ico'];
      if (f) f.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { e.preventDefault(); rpoLookup(p); }
      });
    });
  }

  // ---- next invoice: same supplier, payment and settings; new buyer and lines, number + 1, fresh dates ----
  function nextNumber(s) {
    var m = /^(.*?)(\d+)(\D*)$/.exec(String(s || ''));
    if (!m) return String(s || '');
    var n = String(Number(m[2]) + 1);
    if (n.length < m[2].length) n = (m[2].replace(/\d/g, '0') + n).slice(-m[2].length);
    return m[1] + n + m[3];
  }
  var nextBtn = document.getElementById('gen-next');
  if (nextBtn && U.next) {
    nextBtn.addEventListener('click', function () {
      if (U.nextAsk && !window.confirm(U.nextAsk)) return;
      update();
      fields.forEach(function (f) {
        var n = f.name;
        if (/^b_/.test(n) || n === 'ref') state.f[n] = '';
        else if (f.dataset.off != null) state.f[n] = defaults.f[n];
      });
      state.f.number = nextNumber(state.f.number);
      LISTS.forEach(function (L) { state[L.key] = [blank(L)]; });
      fields.forEach(function (f) { setV(f, state.f[f.name]); });
      ['ares-msg-s', 'ares-msg-b'].forEach(function (id) {
        var m = document.getElementById(id);
        if (m) m.textContent = '';
      });
      drawLists();
      update();
      var first = byName.b_ico || byName.b_name;
      if (first && first.focus) first.focus();
    });
  }

  // Printing: the print stylesheet shows only the document; the title becomes the PDF file name.
  var oldTitle = document.title;
  window.addEventListener('beforeprint', function () {
    render();
    document.title = (D.title + ' ' + val('number')).trim();
  });
  window.addEventListener('afterprint', function () { document.title = oldTitle; });
  Array.prototype.forEach.call(document.querySelectorAll('.gen-print'), function (b) {
    b.addEventListener('click', function () { window.print(); });
  });

  drawLists();
  update();
})();
