/* XRechnung erstellen (deriverge.com/fixbill/de/xrechnung-erstellen/): turns a plain invoice object into an
   XRechnung 3.0 file in the UN/CEFACT CII syntax, entirely in the browser. No network requests, no libraries.
   The same file runs in Node (fixbill/_build/test_xrechnung_gen.mjs): outside a browser it only exports functions.

   Scope (kept small on purpose, the page says so): invoice (type 380) in EUR, seller and buyer in Germany, VAT per
   line at 19 %, 7 % (category S) or 0 % (category Z), or a Kleinunternehmer invoice under § 19 UStG (category E,
   0 %, with the exemption reason). No reverse charge, no discounts or surcharges, no prepayments, no credit notes,
   no negative lines. Payment by SEPA credit transfer (code 58) with IBAN.

   The element order follows the CII D16B schema and the reference implementation in the Fixbill app
   (lib/core/export/einvoice_cii.dart, whose samples the KoSIT validator accepted). Money is integer cents:
   line net = round(quantity x net price) half up, VAT per rate = round(basis x rate / 100) on the summed basis,
   so BR-CO-10, -13, -14, -15, -16 and -17 hold exactly. Quantities and prices are kept in ten-thousandths and
   multiplied as BigInt.

   Fields of the input object (all strings, as typed in the form):
     s_name s_street s_zip s_city s_vat s_taxno s_legal s_contact s_phone s_email s_eaddr
     b_name b_street b_zip b_city b_vat b_escheme ('EM' or '0204') b_eaddr b_ref b_order
     number issue supply due terms notes ku ('1' = Kleinunternehmer) iban bic holder
     lines: [{name, qty, unit, price, rate}]
   validate(f) returns a list of {f: field, c: code}; build(f) returns {xml, inv} and needs an empty list,
   build(f, {lenient: true}) builds whatever is there (for the preview). */
(function () {
  'use strict';

  var GUIDELINE = 'urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0';
  var PROCESS = 'urn:fdc:peppol.eu:2017:poacc:billing:01:1.0';
  var NS = ' xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100"' +
    ' xmlns:qdt="urn:un:unece:uncefact:data:standard:QualifiedDataType:100"' +
    ' xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100"' +
    ' xmlns:udt="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100"';
  var COUNTRY = 'DE';
  var UNITS = ['C62', 'HUR', 'MTK', 'MTR', 'LS', 'KGM', 'DAY'];  // UN/ECE Recommendation 20
  var RATES = ['19', '7', '0'];
  var KU_REASON = 'Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.';
  var MAX_QTY = 1000000 * 10000;     // 1 000 000, in ten-thousandths
  var MAX_PRICE = 100000000 * 10000;  // 100 000 000 EUR, in ten-thousandths
  var MAX_LINES = 500;

  // ------------------------------------------------------------------------------------------- small helpers

  function str(v) { return v == null ? '' : String(v).trim(); }

  /** XML text: escaped, characters XML 1.0 does not allow removed (controls, lone surrogates, U+FFFE/U+FFFF). */
  function xmlText(s) {
    return String(s)
      .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F￾￿]/g, '')
      .replace(/[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(^|[^\uD800-\uDBFF])[\uDC00-\uDFFF]/g, '$1')
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&apos;');
  }

  /** German or plain decimal ("1.234,5", "12,5", "12.5", "1 500") as an integer scaled by 10^4.
      Returns {v} or {err: 'num' | 'decimals'}. A dot followed by groups of exactly three digits is a thousands
      separator ("1.500" = 1500), as a German reader means it. */
  function parseDec(input) {
    var s = str(input).replace(/[\s  ']/g, '');
    if (!s) return { err: 'missing' };
    var c = s.lastIndexOf(','), p = s.lastIndexOf('.');
    if (c >= 0 && p >= 0) s = c > p ? s.replace(/\./g, '').replace(',', '.') : s.replace(/,/g, '');
    else if (c >= 0) s = s.replace(',', '.');
    else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
    var m = /^(\d+)(?:\.(\d*))?$/.exec(s);
    if (!m) return { err: 'num' };
    var frac = (m[2] || '').replace(/0+$/, '');
    if (frac.length > 4) return { err: 'decimals' };
    var whole = m[1].replace(/^0+(?=\d)/, '');
    if (whole.length > 12) return { err: 'too_big' };
    return { v: parseInt(whole, 10) * 10000 + parseInt((frac + '0000').slice(0, 4), 10) };
  }

  /** Ten-thousandths as a plain number: "12", "12.5", "0.2773". */
  function plain4(v) {
    var w = Math.floor(v / 10000), f = String(v % 10000);
    f = ('0000' + f).slice(-4).replace(/0+$/, '');
    return f ? w + '.' + f : String(w);
  }
  /** Ten-thousandths as a price with two to four decimals: "12.50", "0.2773". */
  function price4(v) {
    var w = Math.floor(v / 10000), f = ('0000' + (v % 10000)).slice(-4);
    while (f.length > 2 && f.charAt(f.length - 1) === '0') f = f.slice(0, -1);
    return w + '.' + f;
  }
  /** Cents as "1234.50". */
  function amount2(c) {
    var neg = c < 0;
    c = Math.abs(c);
    return (neg ? '-' : '') + Math.floor(c / 100) + '.' + ('0' + (c % 100)).slice(-2);
  }
  /** round(qty x price) in cents, half up; both in ten-thousandths. */
  function lineCents(q, p) {
    var n = BigInt(q) * BigInt(p);
    return Number((n + BigInt(500000)) / BigInt(1000000));
  }
  /** round(basis x rate / 100) in cents, half up (basis >= 0, integer rate). */
  function taxCents(basis, rate) { return Math.floor((basis * rate + 50) / 100); }

  function validDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(str(s));
    if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] &&
      +m[1] >= 2000 && +m[1] <= 2099;
  }
  function date102(s) { return str(s).replace(/-/g, ''); }

  // Same pattern as the XRechnung schematron (XR-EMAIL-REGEX, BR-DE-28) and the phone rule (BR-DE-27).
  var EMAIL_RE = /^[^@\s]+@([^@.\s]+\.)+[^@.\s]+$/;
  function validEmail(s) { return EMAIL_RE.test(str(s)); }
  function validPhone(s) { return (str(s).match(/\d/g) || []).length >= 3; }

  function cleanIban(s) { return str(s).replace(/\s+/g, '').toUpperCase(); }
  /** IBAN: format, ISO 13616 check digits (mod 97), and 22 characters for Germany. */
  function ibanCheck(s) {
    var v = cleanIban(s);
    if (!/^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/.test(v)) return 'iban';
    if (v.slice(0, 2) === 'DE' && v.length !== 22) return 'iban';
    var r = v.slice(4) + v.slice(0, 4), rem = 0;
    for (var i = 0; i < r.length; i++) {
      var ch = r.charCodeAt(i);
      var d = ch >= 65 ? String(ch - 55) : r.charAt(i);
      for (var k = 0; k < d.length; k++) rem = (rem * 10 + (d.charCodeAt(k) - 48)) % 97;
    }
    return rem === 1 ? '' : 'iban_check';
  }
  function cleanVat(s) { return str(s).replace(/[\s.\-]/g, '').toUpperCase(); }
  /** USt-IdNr.: country prefix and number; a German one is DE and nine digits. */
  function validVat(s) {
    var v = cleanVat(s);
    if (/^DE/.test(v)) return /^DE\d{9}$/.test(v);
    return /^(AT|BE|BG|CY|CZ|DK|EE|EL|ES|FI|FR|HR|HU|IE|IT|LT|LU|LV|MT|NL|PL|PT|RO|SE|SI|SK|XI)[0-9A-Z+*]{2,12}$/.test(v);
  }
  function cleanBic(s) { return str(s).replace(/\s+/g, '').toUpperCase(); }

  /** Payment terms (BT-20): lines starting with "#" are reserved for Skonto in XRechnung (BR-DE-18). A valid
      Skonto line stays and gets a line break after it; any other "#" becomes the look-alike "＃" (U+FF03). */
  var SKONTO_RE = /^#SKONTO#TAGE=[0-9]+#PROZENT=[0-9]+\.[0-9]{2}(#BASISBETRAG=-?[0-9]+\.[0-9]{2})?#$/;
  function paymentTerms(t) {
    var skonto = false;
    var out = str(t).replace(/\r\n?/g, '\n').split('\n').map(function (l) {
      if (SKONTO_RE.test(l.trim())) { skonto = true; return l.trim(); }
      return l.replace(/#/g, '＃');
    }).join('\n');
    return skonto && out.charAt(out.length - 1) !== '\n' ? out + '\n' : out;
  }

  // ------------------------------------------------------------------------------------------- validation

  var REQUIRED = ['s_name', 's_street', 's_zip', 's_city', 's_contact', 's_phone', 's_email',
                  'b_name', 'b_street', 'b_zip', 'b_city', 'b_eaddr', 'b_ref',
                  'number', 'issue', 'supply', 'iban'];

  /** Everything that is missing or invalid, in form order: [{f, c}]. Empty list = ready to build. */
  function validate(f) {
    var out = [];
    function add(field, code) { out.push({ f: field, c: code }); }
    function req(k) { return str(f[k]) === ''; }
    var missing = {};
    REQUIRED.forEach(function (k) { if (req(k)) missing[k] = true; });

    // Seller.
    ['s_name', 's_street'].forEach(function (k) { if (missing[k]) add(k, 'missing'); });
    if (missing.s_zip) add('s_zip', 'missing'); else if (!/^\d{5}$/.test(str(f.s_zip))) add('s_zip', 'zip');
    if (missing.s_city) add('s_city', 'missing');
    if (req('s_vat') && req('s_taxno')) add('s_tax', 'missing');
    if (!req('s_vat') && !validVat(f.s_vat)) add('s_vat', 'vat');
    if (!req('s_taxno')) {
      var digits = (str(f.s_taxno).match(/\d/g) || []).length;
      if (digits < 10 || digits > 13) add('s_taxno', 'taxno');
    }
    if (missing.s_contact) add('s_contact', 'missing');
    if (missing.s_phone) add('s_phone', 'missing'); else if (!validPhone(f.s_phone)) add('s_phone', 'phone');
    if (missing.s_email) add('s_email', 'missing'); else if (!validEmail(f.s_email)) add('s_email', 'email');
    if (!req('s_eaddr') && !validEmail(f.s_eaddr)) add('s_eaddr', 'email');

    // Buyer.
    ['b_name', 'b_street'].forEach(function (k) { if (missing[k]) add(k, 'missing'); });
    if (missing.b_zip) add('b_zip', 'missing'); else if (!/^\d{5}$/.test(str(f.b_zip))) add('b_zip', 'zip');
    if (missing.b_city) add('b_city', 'missing');
    if (!req('b_vat') && !validVat(f.b_vat)) add('b_vat', 'vat');
    var scheme = f.b_escheme === '0204' ? '0204' : 'EM';
    if (missing.b_eaddr) add('b_eaddr', 'missing');
    else if (scheme === 'EM' && !validEmail(f.b_eaddr)) add('b_eaddr', 'email');
    else if (scheme === '0204' && !/^[0-9A-Za-z-]+$/.test(str(f.b_eaddr))) add('b_eaddr', 'leitweg');
    if (missing.b_ref) add('b_ref', 'missing');

    // Invoice.
    if (missing.number) add('number', 'missing');
    if (missing.issue) add('issue', 'missing'); else if (!validDate(f.issue)) add('issue', 'date');
    if (missing.supply) add('supply', 'missing'); else if (!validDate(f.supply)) add('supply', 'date');
    if (!req('due')) {
      if (!validDate(f.due)) add('due', 'date');
      else if (validDate(f.issue) && str(f.due) < str(f.issue)) add('due', 'due_before');
    }

    // Lines.
    var lines = Array.isArray(f.lines) ? f.lines : [];
    if (!lines.length) add('lines', 'no_lines');
    if (lines.length > MAX_LINES) add('lines', 'too_many');
    lines.slice(0, MAX_LINES).forEach(function (l, i) {
      var p = 'l' + i + '_';
      if (!str(l.name)) add(p + 'name', 'missing');
      var q = parseDec(l.qty);
      if (q.err) add(p + 'qty', q.err);
      else if (q.v === 0) add(p + 'qty', 'zero');
      else if (q.v > MAX_QTY) add(p + 'qty', 'too_big');
      if (UNITS.indexOf(l.unit) < 0) add(p + 'unit', 'missing');
      var pr = parseDec(l.price);
      if (pr.err) add(p + 'price', pr.err);
      else if (pr.v > MAX_PRICE) add(p + 'price', 'too_big');
      if (f.ku !== '1' && RATES.indexOf(str(l.rate)) < 0) add(p + 'rate', 'missing');
    });

    // Payment.
    if (missing.iban) add('iban', 'missing');
    else { var ic = ibanCheck(f.iban); if (ic) add('iban', ic); }
    if (!req('bic') && !/^[A-Z]{4}[A-Z]{2}[A-Z0-9]{2}([A-Z0-9]{3})?$/.test(cleanBic(f.bic))) add('bic', 'bic');
    if (req('due') && req('terms')) add('pay_terms', 'missing');
    return out;
  }

  // ------------------------------------------------------------------------------------------- model

  /** Amounts of the invoice: lines with cents, VAT breakdown, totals. Invalid numbers count as 0 (preview). */
  function compute(f) {
    var ku = f.ku === '1';
    var lines = (Array.isArray(f.lines) ? f.lines : []).slice(0, MAX_LINES).map(function (l, i) {
      var q = parseDec(l.qty), p = parseDec(l.price);
      var qv = q.err || q.v > MAX_QTY ? 0 : q.v, pv = p.err || p.v > MAX_PRICE ? 0 : p.v;
      var rate = ku ? 0 : (RATES.indexOf(str(l.rate)) >= 0 ? +str(l.rate) : 19);
      return { id: String(i + 1), name: str(l.name), qty: qv, unit: UNITS.indexOf(l.unit) >= 0 ? l.unit : 'C62',
               price: pv, net: lineCents(qv, pv), rate: rate, cat: ku ? 'E' : (rate === 0 ? 'Z' : 'S') };
    });
    var groups = {};
    lines.forEach(function (l) {
      var g = groups[l.rate] || (groups[l.rate] = { category: l.cat, rate: l.rate, basis: 0, tax: 0 });
      g.basis += l.net;
    });
    var vat = Object.keys(groups).map(function (k) { return groups[k]; })
      .sort(function (a, b) { return b.rate - a.rate; });
    vat.forEach(function (v) {
      v.tax = taxCents(v.basis, v.rate);
      if (v.category === 'E') v.reason = KU_REASON;
    });
    var lineTotal = lines.reduce(function (s, l) { return s + l.net; }, 0);
    var taxTotal = vat.reduce(function (s, v) { return s + v.tax; }, 0);
    return { lines: lines, vat: vat, lineTotal: lineTotal, taxBasis: lineTotal, taxTotal: taxTotal,
             grandTotal: lineTotal + taxTotal, duePayable: lineTotal + taxTotal };
  }

  // ------------------------------------------------------------------------------------------- XML

  function build(f, opts) {
    var lenient = !!(opts && opts.lenient);
    if (!lenient) {
      var issues = validate(f);
      if (issues.length) {
        var err = new Error('xrechnung: ' + issues.map(function (x) { return x.f + ':' + x.c; }).join(', '));
        err.issues = issues;
        throw err;
      }
    }
    var inv = compute(f);
    var x = [], depth = 0;
    function pad() { return new Array(depth + 1).join('  '); }
    function open(n, attrs) { x.push(pad() + '<' + n + (attrs || '') + '>'); depth++; }
    function close(n) { depth--; x.push(pad() + '</' + n + '>'); }
    function el(n, v, attrs) { x.push(pad() + '<' + n + (attrs || '') + '>' + xmlText(v) + '</' + n + '>'); }
    function opt(n, v, attrs) { if (str(v)) el(n, str(v), attrs); }
    function date(n, v) {
      if (!validDate(v)) return;
      open(n);
      el('udt:DateTimeString', date102(v), ' format="102"');
      close(n);
    }
    function wrap(outer, inner, v, attrs) {
      if (!str(v)) return;
      open(outer);
      el(inner, str(v), attrs);
      close(outer);
    }

    var vatId = str(f.s_vat) ? cleanVat(f.s_vat) : '';
    var taxNo = str(f.s_taxno);
    var sellerEmail = str(f.s_email);
    var sellerAddr = str(f.s_eaddr) || sellerEmail;
    var scheme = f.b_escheme === '0204' ? '0204' : 'EM';

    x.push('<?xml version="1.0" encoding="UTF-8"?>');
    open('rsm:CrossIndustryInvoice', NS);
    open('rsm:ExchangedDocumentContext');
    wrap('ram:BusinessProcessSpecifiedDocumentContextParameter', 'ram:ID', PROCESS);
    wrap('ram:GuidelineSpecifiedDocumentContextParameter', 'ram:ID', GUIDELINE);
    close('rsm:ExchangedDocumentContext');

    open('rsm:ExchangedDocument');
    el('ram:ID', str(f.number));
    el('ram:TypeCode', '380');
    date('ram:IssueDateTime', f.issue);
    if (str(f.notes)) wrap('ram:IncludedNote', 'ram:Content', str(f.notes).replace(/\r\n?/g, '\n'));
    close('rsm:ExchangedDocument');

    open('rsm:SupplyChainTradeTransaction');
    inv.lines.forEach(function (l) {
      open('ram:IncludedSupplyChainTradeLineItem');
      wrap('ram:AssociatedDocumentLineDocument', 'ram:LineID', l.id);
      open('ram:SpecifiedTradeProduct');
      el('ram:Name', l.name || '-');
      close('ram:SpecifiedTradeProduct');
      open('ram:SpecifiedLineTradeAgreement');
      wrap('ram:NetPriceProductTradePrice', 'ram:ChargeAmount', price4(l.price));
      close('ram:SpecifiedLineTradeAgreement');
      open('ram:SpecifiedLineTradeDelivery');
      el('ram:BilledQuantity', plain4(l.qty), ' unitCode="' + l.unit + '"');
      close('ram:SpecifiedLineTradeDelivery');
      open('ram:SpecifiedLineTradeSettlement');
      open('ram:ApplicableTradeTax');
      el('ram:TypeCode', 'VAT');
      el('ram:CategoryCode', l.cat);
      el('ram:RateApplicablePercent', String(l.rate));
      close('ram:ApplicableTradeTax');
      wrap('ram:SpecifiedTradeSettlementLineMonetarySummation', 'ram:LineTotalAmount', amount2(l.net));
      close('ram:SpecifiedLineTradeSettlement');
      close('ram:IncludedSupplyChainTradeLineItem');
    });

    open('ram:ApplicableHeaderTradeAgreement');
    opt('ram:BuyerReference', f.b_ref);
    // Seller (BG-4). BR-CO-26: without a VAT ID the tax number is also the seller identifier (BT-29).
    open('ram:SellerTradeParty');
    if (!vatId) opt('ram:ID', taxNo);
    el('ram:Name', str(f.s_name));
    opt('ram:Description', f.s_legal);
    open('ram:DefinedTradeContact');
    opt('ram:PersonName', f.s_contact);
    wrap('ram:TelephoneUniversalCommunication', 'ram:CompleteNumber', f.s_phone);
    wrap('ram:EmailURIUniversalCommunication', 'ram:URIID', sellerEmail);
    close('ram:DefinedTradeContact');
    open('ram:PostalTradeAddress');
    opt('ram:PostcodeCode', f.s_zip);
    opt('ram:LineOne', f.s_street);
    opt('ram:CityName', f.s_city);
    el('ram:CountryID', COUNTRY);
    close('ram:PostalTradeAddress');
    wrap('ram:URIUniversalCommunication', 'ram:URIID', sellerAddr, ' schemeID="EM"');
    wrap('ram:SpecifiedTaxRegistration', 'ram:ID', vatId, ' schemeID="VA"');
    wrap('ram:SpecifiedTaxRegistration', 'ram:ID', taxNo, ' schemeID="FC"');
    close('ram:SellerTradeParty');
    // Buyer (BG-7).
    open('ram:BuyerTradeParty');
    el('ram:Name', str(f.b_name));
    open('ram:PostalTradeAddress');
    opt('ram:PostcodeCode', f.b_zip);
    opt('ram:LineOne', f.b_street);
    opt('ram:CityName', f.b_city);
    el('ram:CountryID', COUNTRY);
    close('ram:PostalTradeAddress');
    wrap('ram:URIUniversalCommunication', 'ram:URIID', str(f.b_eaddr), ' schemeID="' + scheme + '"');
    wrap('ram:SpecifiedTaxRegistration', 'ram:ID', str(f.b_vat) ? cleanVat(f.b_vat) : '', ' schemeID="VA"');
    close('ram:BuyerTradeParty');
    wrap('ram:BuyerOrderReferencedDocument', 'ram:IssuerAssignedID', f.b_order);
    close('ram:ApplicableHeaderTradeAgreement');

    open('ram:ApplicableHeaderTradeDelivery');
    if (validDate(f.supply)) {
      open('ram:ActualDeliverySupplyChainEvent');
      date('ram:OccurrenceDateTime', f.supply);
      close('ram:ActualDeliverySupplyChainEvent');
    }
    close('ram:ApplicableHeaderTradeDelivery');

    open('ram:ApplicableHeaderTradeSettlement');
    opt('ram:PaymentReference', f.number);
    el('ram:InvoiceCurrencyCode', 'EUR');
    open('ram:SpecifiedTradeSettlementPaymentMeans');
    el('ram:TypeCode', '58');
    open('ram:PayeePartyCreditorFinancialAccount');
    el('ram:IBANID', cleanIban(f.iban));
    el('ram:AccountName', str(f.holder) || str(f.s_name));
    close('ram:PayeePartyCreditorFinancialAccount');
    wrap('ram:PayeeSpecifiedCreditorFinancialInstitution', 'ram:BICID', cleanBic(f.bic));
    close('ram:SpecifiedTradeSettlementPaymentMeans');
    inv.vat.forEach(function (v) {
      open('ram:ApplicableTradeTax');
      el('ram:CalculatedAmount', amount2(v.tax));
      el('ram:TypeCode', 'VAT');
      opt('ram:ExemptionReason', v.reason);
      el('ram:BasisAmount', amount2(v.basis));
      el('ram:CategoryCode', v.category);
      el('ram:RateApplicablePercent', String(v.rate));
      close('ram:ApplicableTradeTax');
    });
    var terms = paymentTerms(f.terms);
    if (terms.trim() || validDate(f.due)) {
      open('ram:SpecifiedTradePaymentTerms');
      if (terms.trim()) el('ram:Description', terms);
      date('ram:DueDateDateTime', f.due);
      close('ram:SpecifiedTradePaymentTerms');
    }
    open('ram:SpecifiedTradeSettlementHeaderMonetarySummation');
    el('ram:LineTotalAmount', amount2(inv.lineTotal));
    el('ram:TaxBasisTotalAmount', amount2(inv.taxBasis));
    el('ram:TaxTotalAmount', amount2(inv.taxTotal), ' currencyID="EUR"');
    el('ram:GrandTotalAmount', amount2(inv.grandTotal));
    el('ram:DuePayableAmount', amount2(inv.duePayable));
    close('ram:SpecifiedTradeSettlementHeaderMonetarySummation');
    close('ram:ApplicableHeaderTradeSettlement');
    close('rsm:SupplyChainTradeTransaction');
    close('rsm:CrossIndustryInvoice');
    return { xml: x.join('\n') + '\n', inv: inv };
  }

  /** File name: XRechnung-<number>.xml, characters that file systems refuse replaced by "-". */
  function fileName(number) {
    var n = str(number).replace(/[\\\/:*?"<>|\x00-\x1F]+/g, '-').replace(/\s+/g, '-').slice(0, 80);
    return 'XRechnung-' + (n || 'Rechnung') + '.xml';
  }

  var api = { build: build, validate: validate, compute: compute, parseDec: parseDec, ibanCheck: ibanCheck,
              validVat: validVat, fileName: fileName, xmlText: xmlText, paymentTerms: paymentTerms,
              UNITS: UNITS, RATES: RATES, KU_REASON: KU_REASON, GUIDELINE: GUIDELINE };
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;

  // ------------------------------------------------------------------------------------------- page

  var cfgEl = document.getElementById('xr-cfg');
  var form = document.getElementById('xr-form');
  if (!cfgEl || !form) return;
  var C = JSON.parse(cfgEl.textContent);
  var U = C.ui;
  var KEY = 'fixbill-xrechnung';
  var E = window.FixbillEInvoice;
  var draw = E ? E.makeRenderer(C.view, C.locale) : null;
  var out = document.getElementById('gen-doc');
  var listBox = document.getElementById('xr-lines');
  var missBox = document.getElementById('xr-missing');
  var missList = document.getElementById('xr-missing-list');
  var okBox = document.getElementById('xr-ready');
  var dl = document.getElementById('xr-download');
  var dl2 = document.getElementById('xr-download-2');
  var reset = document.getElementById('xr-reset');
  var countEl = document.getElementById('xr-count');

  var fields = Array.prototype.slice.call(form.querySelectorAll('[data-x]'));
  function getV(el) {
    if (el.type === 'checkbox') return el.checked ? '1' : '';
    if (el.type === 'radio') {
      var on = form.querySelector('input[type=radio][name="' + el.name + '"]:checked');
      return on ? on.value : '';
    }
    return el.value;
  }
  function setV(el, v) {
    if (el.type === 'checkbox') el.checked = v === '1';
    else if (el.type === 'radio') el.checked = el.value === v;
    else el.value = v == null ? '' : v;
  }

  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function isoDay(off) {
    var d = new Date();
    d.setDate(d.getDate() + off);
    return d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate());
  }
  function blankLine() { return { name: '', qty: '1', unit: 'C62', price: '', rate: '19' }; }
  function fresh() {
    var s = { lines: [blankLine()] };
    fields.forEach(function (el) {
      if (el.type === 'radio' && !el.defaultChecked) return;
      if (el.tagName === 'SELECT') {
        var def = Array.prototype.filter.call(el.options, function (o) { return o.defaultSelected; })[0] || el.options[0];
        s[el.name] = def ? def.value : '';
      } else {
        s[el.name] = el.type === 'checkbox' ? (el.defaultChecked ? '1' : '') : el.type === 'radio' ? el.value : el.defaultValue;
      }
      if (el.dataset.off != null) s[el.name] = isoDay(parseInt(el.dataset.off, 10));
    });
    return s;
  }

  var state = fresh();
  try {
    var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved && typeof saved === 'object' && Array.isArray(saved.lines)) {
      Object.keys(state).forEach(function (k) {
        if (k !== 'lines' && typeof saved[k] === 'string') state[k] = saved[k];
      });
      state.lines = saved.lines.filter(function (l) { return l && typeof l === 'object'; }).slice(0, MAX_LINES)
        .map(function (l) {
          var b = blankLine();
          Object.keys(b).forEach(function (k) { if (typeof l[k] === 'string') b[k] = l[k]; });
          return b;
        });
      if (!state.lines.length) state.lines.push(blankLine());
    }
  } catch (err) { /* storage blocked: work without it */ }
  fields.forEach(function (el) { if (state[el.name] != null) setV(el, state[el.name]); });

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (err) { /* ignore */ }
  }

  // ---- lines ----
  function cell(cls, label, ctl) {
    var lab = document.createElement('label');
    lab.className = 'xr-c ' + cls;
    var sp = document.createElement('span');
    sp.textContent = label;
    lab.appendChild(sp);
    lab.appendChild(ctl);
    return lab;
  }
  function select(options, value) {
    var s = document.createElement('select');
    options.forEach(function (o) {
      var op = document.createElement('option');
      op.value = o[0];
      op.textContent = o[1];
      s.appendChild(op);
    });
    s.value = value;
    if (s.selectedIndex < 0) s.selectedIndex = 0;
    return s;
  }
  function drawLines() {
    listBox.textContent = '';
    state.lines.forEach(function (l, i) {
      var row = document.createElement('div');
      row.className = 'item xr-item';
      var head = document.createElement('p');
      head.className = 'xr-pos';
      head.textContent = U.pos.replace('{n}', i + 1);
      row.appendChild(head);
      function text(key, mode) {
        var inp = document.createElement('input');
        inp.type = 'text';
        inp.value = l[key];
        inp.id = 'xr-l' + i + '_' + key;
        if (mode) inp.inputMode = mode;
        inp.autocomplete = 'off';
        inp.addEventListener('input', function () { l[key] = inp.value; update(); });
        return inp;
      }
      function sel(key, opts) {
        var s = select(opts, l[key]);
        s.id = 'xr-l' + i + '_' + key;
        l[key] = s.value;
        s.addEventListener('change', function () { l[key] = s.value; update(); });
        return s;
      }
      row.appendChild(cell('d', U.desc, text('name')));
      row.appendChild(cell('q', U.qty, text('qty', 'decimal')));
      row.appendChild(cell('u', U.unit, sel('unit', C.units)));
      row.appendChild(cell('p', U.price, text('price', 'decimal')));
      row.appendChild(cell('r', U.rate, sel('rate', C.rates)));
      var x = document.createElement('button');
      x.type = 'button';
      x.className = 'xr-x';
      x.textContent = '×';
      x.setAttribute('aria-label', U.remove.replace('{n}', i + 1));
      x.title = U.remove.replace('{n}', i + 1);
      x.addEventListener('click', function () {
        state.lines.splice(i, 1);
        if (!state.lines.length) state.lines.push(blankLine());
        drawLines();
        update();
      });
      row.appendChild(x);
      listBox.appendChild(row);
    });
  }

  // ---- missing list, preview, download ----
  var current = null;
  function label(issue) {
    var m = /^l(\d+)_(\w+)$/.exec(issue.f);
    var l = m ? U.pos.replace('{n}', +m[1] + 1) + ': ' + C.lineLabels[m[2]] : C.labels[issue.f] || issue.f;
    var how = C.codes[issue.c];
    return how ? l + ' (' + how + ')' : l;
  }
  function target(issue) {
    var m = /^l(\d+)_(\w+)$/.exec(issue.f);
    if (m) return document.getElementById('xr-' + issue.f);
    var map = { s_tax: 's_vat', pay_terms: 'due', lines: 'xr-add' };
    var id = map[issue.f] || issue.f;
    return document.getElementById(id === 'xr-add' ? id : 'x-' + id);
  }
  function update() {
    fields.forEach(function (el) {
      if (el.type === 'radio' && !el.checked) return;
      state[el.name] = getV(el);
    });
    form.classList.toggle('xr-ku', state.ku === '1');
    save();
    var issues = validate(state);
    missList.textContent = '';
    issues.forEach(function (it) {
      var li = document.createElement('li');
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'xr-jump';
      b.textContent = label(it);
      b.addEventListener('click', function () {
        var t = target(it);
        if (t) { t.focus(); if (t.scrollIntoView) t.scrollIntoView({ block: 'center' }); }
      });
      li.appendChild(b);
      missList.appendChild(li);
    });
    missBox.hidden = !issues.length;
    countEl.textContent = !issues.length ? '' : issues.length === 1 ? U.count1 : U.count.replace('{n}', issues.length);
    okBox.hidden = !!issues.length;
    [dl, dl2].forEach(function (b) { if (b) b.disabled = !!issues.length; });
    current = null;
    var res;
    try { res = build(state, { lenient: true }); } catch (err) { res = null; }
    if (res && !issues.length) current = res.xml;
    if (draw && res) {
      try {
        draw(out, { invoice: E.parseEInvoiceXml(res.xml), xml: res.xml, container: 'xml' }, fileName(state.number));
      } catch (err) { out.textContent = ''; }
    }
  }

  function download() {
    if (!current) return;
    var blob = new Blob([current], { type: 'application/xml' });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = fileName(state.number);
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 30000);
  }

  form.addEventListener('input', function (ev) { if (ev.target.hasAttribute('data-x')) update(); });
  form.addEventListener('change', function (ev) { if (ev.target.hasAttribute('data-x')) update(); });
  document.getElementById('xr-add').addEventListener('click', function () {
    if (state.lines.length >= MAX_LINES) return;
    var last = state.lines[state.lines.length - 1];
    var l = blankLine();
    if (last) { l.unit = last.unit; l.rate = last.rate; }
    state.lines.push(l);
    drawLines();
    update();
    var inp = document.getElementById('xr-l' + (state.lines.length - 1) + '_name');
    if (inp) inp.focus();
  });
  [dl, dl2].forEach(function (b) { if (b) b.addEventListener('click', download); });
  reset.addEventListener('click', function () {
    if (!window.confirm(U.resetAsk)) return;
    try { localStorage.removeItem(KEY); } catch (err) { /* ignore */ }
    state = fresh();
    fields.forEach(function (el) { setV(el, state[el.name]); });
    drawLines();
    update();
  });
  drawLines();
  update();
})();
