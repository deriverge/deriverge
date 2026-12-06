/* Tapkasa raffle ticket generator: numbered tickets for printing or saving as PDF, built in the browser.
   Nothing is sent anywhere: no requests, no uploads. The form values are kept in localStorage of this browser only.
   The page (built by tapkasa/_build/build.py) renders the form and puts its strings in #rt-cfg as JSON.
   The pure part (RaffleTickets.plan, .label, .sheetsHtml) also runs in Node for the tests. */
(function (root) {
  'use strict';

  var CAP = 2000;          // tickets per print run
  var MAX_NO = 999999;     // six digits at most
  // Tickets per page: columns x rows, ticket height in mm. A sheet is 186 mm wide and at most 250 mm high, so it fits
  // the printable area of both A4 (210 x 297 mm) and US Letter (216 x 279 mm) with the 12 / 10 mm page margins.
  var LAYOUTS = {
    5: { cols: 1, rows: 5, h: 50 },
    10: { cols: 2, rows: 5, h: 50 },
    20: { cols: 2, rows: 10, h: 25 }
  };

  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }
  function int(s) {
    s = String(s == null ? '' : s).trim();
    return /^\d{1,7}$/.test(s) ? parseInt(s, 10) : NaN;
  }

  // Ticket number as printed: optional prefix, then the number, zero-padded to the width of the highest number.
  function label(n, v) {
    var s = String(n);
    if (v.pad) {
      var w = String(Math.max(int(v.to) || 0, n)).length;
      while (s.length < w) s = '0' + s;
    }
    return String(v.prefix || '').trim() + s;
  }

  // Validates the form values and lists the tickets. Returns {error, tickets, perPage, pages}; error is one of
  // 'num' (not whole numbers in range), 'range' (last below first), 'cap' (more than CAP tickets) or ''.
  function plan(v) {
    var from = int(v.from), to = int(v.to);
    var blanks = String(v.blanks == null ? '' : v.blanks).trim() === '' ? 0 : int(v.blanks);
    var lay = LAYOUTS[v.layout] ? +v.layout : 10;
    var out = { error: '', tickets: [], perPage: lay, pages: 0, count: 0 };
    if (isNaN(from) || isNaN(to) || isNaN(blanks) || from > MAX_NO || to > MAX_NO || blanks > MAX_NO) {
      out.error = 'num';
      return out;
    }
    if (to < from) { out.error = 'range'; return out; }
    out.count = to - from + 1 + blanks;
    if (out.count > CAP) { out.error = 'cap'; return out; }
    for (var n = from; n <= to; n++) out.tickets.push({ no: label(n, v) });
    for (var b = 0; b < blanks; b++) out.tickets.push({ blank: true });
    out.pages = Math.ceil(out.tickets.length / lay);
    return out;
  }

  function ticketHtml(t, v, S) {
    var stub = v.stub && !t.blank;
    var lines = '';
    ['ev', 'org', 'when', 'price'].forEach(function (k) {
      var x = String(v[k] || '').trim();
      if (x) lines += '<span class="rt-' + k + '">' + esc(x) + '</span>';
    });
    var main = '<div class="rt-main">' + lines + '<b class="rt-no">' +
      (t.blank ? esc(S.blank) : esc(S.no) + '&nbsp;' + esc(t.no)) + '</b></div>';
    if (!stub) return '<div class="rt-t' + (t.blank ? ' rt-blank' : '') + '">' + main + '</div>';
    var s = '<div class="rt-stub"><b class="rt-sno">' + esc(S.no) + '&nbsp;' + esc(t.no) + '</b>';
    if (v.lines) s += '<span class="rt-ln">' + esc(S.name) + '</span><span class="rt-ln">' + esc(S.phone) + '</span>';
    return '<div class="rt-t rt-has-stub">' + s + '</div>' + main + '</div>';
  }

  // HTML of the sheets: one .rt-sheet per printed page, at most maxPages of them.
  function sheetsHtml(p, v, S, maxPages) {
    var L = LAYOUTS[p.perPage];
    var n = Math.min(p.pages, maxPages == null ? p.pages : maxPages);
    var out = [];
    for (var i = 0; i < n; i++) {
      var cells = p.tickets.slice(i * p.perPage, (i + 1) * p.perPage).map(function (t) { return ticketHtml(t, v, S); });
      out.push('<div class="rt-sheet rt-l' + p.perPage + '" style="grid-template-columns:repeat(' + L.cols +
        ',1fr);grid-template-rows:repeat(' + L.rows + ',' + L.h + 'mm)">' + cells.join('') + '</div>');
    }
    return out.join('');
  }

  var RT = { CAP: CAP, LAYOUTS: LAYOUTS, plan: plan, label: label, sheetsHtml: sheetsHtml, esc: esc };
  root.RaffleTickets = RT;

  // ---------------------------------------------------------------------------------------------- the page
  if (typeof document === 'undefined') return;
  var cfgEl = document.getElementById('rt-cfg');
  var form = document.getElementById('rt-form');
  var preview = document.getElementById('rt-preview');
  var printBox = document.getElementById('rt-print');
  if (!cfgEl || !form || !preview || !printBox) return;
  var C = JSON.parse(cfgEl.textContent);
  var S = C.ui;
  var KEY = 'tapkasa-raffle-tickets:' + C.lang;
  var status = document.getElementById('rt-status');
  var printBtn = document.getElementById('rt-printbtn');
  var resetBtn = document.getElementById('rt-reset');
  var fields = Array.prototype.slice.call(form.querySelectorAll('[name]'));

  function getV(el) { return el.type === 'checkbox' ? el.checked : el.value; }
  function setV(el, x) { if (el.type === 'checkbox') el.checked = !!x; else el.value = x; }
  function values() {
    var v = {};
    fields.forEach(function (el) { v[el.name] = getV(el); });
    return v;
  }
  var defaults = values();
  try {
    var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved && typeof saved === 'object') {
      fields.forEach(function (el) { if (saved[el.name] != null) setV(el, saved[el.name]); });
    }
  } catch (e) { /* storage blocked: work without it */ }

  function fill(tpl, n, p) { return tpl.replace('{n}', n.toLocaleString(C.locale)).replace('{p}', p.toLocaleString(C.locale)); }

  var timer = 0;
  function render() {
    clearTimeout(timer);
    timer = 0;
    var v = values();
    var lines = form.querySelector('[name=lines]');
    if (lines) lines.disabled = !v.stub;
    var p = plan(v);
    if (p.error) {
      status.textContent = S['err_' + p.error];
      status.className = 'rt-status rt-err';
      preview.innerHTML = '';
      printBox.innerHTML = '';
      printBtn.disabled = true;
    } else {
      status.textContent = fill(S.status, p.tickets.length, p.pages);
      status.className = 'rt-status';
      preview.innerHTML = sheetsHtml(p, v, S, 1);
      printBox.innerHTML = sheetsHtml(p, v, S);
      printBtn.disabled = false;
    }
    fit();
    try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* ignore */ }
  }
  function later() { clearTimeout(timer); timer = setTimeout(render, 150); }

  // The preview shows the first sheet at its real size in mm, scaled down to the width of its box.
  function fit() {
    var sheet = preview.firstChild;
    if (!sheet) return;
    sheet.style.transform = '';
    var w = sheet.offsetWidth, box = preview.clientWidth;
    var k = w && box ? Math.min(1, box / w) : 1;
    sheet.style.transform = 'scale(' + k + ')';
    preview.style.height = Math.ceil(sheet.offsetHeight * k) + 'px';
  }

  form.addEventListener('input', later);
  form.addEventListener('change', render);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  window.addEventListener('resize', fit);
  printBtn.addEventListener('click', function () {
    if (timer) render();
    if (!printBtn.disabled) window.print();
  });
  resetBtn.addEventListener('click', function () {
    fields.forEach(function (el) { setV(el, defaults[el.name]); });
    try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ }
    render();
  });
  window.addEventListener('beforeprint', function () { if (timer) render(); });
  render();
})(typeof window !== 'undefined' ? window : globalThis);
