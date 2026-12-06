/* Fixbill template generator: fills a quote, invoice, job report, handover protocol, delivery note or payment
   receipt in the browser and prints it (Save as PDF). Nothing is sent anywhere. The form is rendered by
   fixbill/_build/build.py, the page config sits in #gen-cfg. Job reports (C.kind == 'report') have three line lists,
   an optional price switch and signature pads; handover protocols (C.kind == 'handover') have a result choice, a
   defects list, a list of handed-over items and the same pads. Delivery notes (C.kind == 'delivery') have one list
   of goods without prices and a "received by" block with name, date and pad; payment receipts (C.kind == 'receipt')
   have no lines, an amount with an optional amount in words typed by the visitor, the payment method and one pad.
   The signatures live only in this page and are never written to localStorage. */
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
  var KEY = 'fixbill-gen:' + C.id;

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
    if (any) paper.appendChild(pay);

    if (val('notes')) paper.appendChild(el('p', 'd-notes', val('notes')));
    if (C.sign) signBoxes(paper, 'd-sign', false);
    return paper;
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
