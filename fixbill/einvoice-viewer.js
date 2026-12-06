/* Prohlížeč e-faktur na stránkách Fixbillu: XRechnung, ZUGFeRD, Factur-X (CII) a UBL 2.1 (Invoice, CreditNote)
   jako XML nebo PDF s vloženým XML. Všechno běží v prohlížeči, soubor ani jeho obsah se nikam neposílá, žádné cizí
   skripty ani knihovny. Čtení je převzaté z aplikace Fixbill (lib/core/einvoice_read.dart): stejné stropy (50 MB
   soubor, 20 MB rozbalený proud), lineární hledání objektů v PDF a stejná tolerance při kontrole součtů.
   Prohlížeč obsah jen zobrazuje, fakturu proti normě neověřuje.
   Stejný kód běží i v Node (fixbill/_build/test_einvoice_viewer.mjs): mimo prohlížeč se jen exportují funkce.
   Stránku a texty skládá fixbill/_build/build.py, konfigurace stránky je v #ev-cfg. */
(function () {
  'use strict';

  // ------------------------------------------------------------------------------------------- stropy a chyby

  var MAX_FILE = 50 * 1024 * 1024;      // největší čtený soubor
  var MAX_STREAM = 20 * 1024 * 1024;    // nejvíc bajtů po rozbalení jednoho proudu PDF (ochrana proti „zip bombě“)
  var MAX_INFLATE_TOTAL = 100 * 1024 * 1024;  // celkem rozbaleno ze všech proudů jednoho PDF
  var MAX_INFLATE_COUNT = 3000;         // nejvíc rozbalovaných proudů v jednom PDF (vložená faktura jde první)
  var MAX_DEPTH = 200;                  // nejhlubší vnoření prvků XML
  var MAX_ELEMENTS = 500000;            // nejvíc prvků v jednom XML
  var TAX_TOLERANCE = 100;              // odchylka daně v rozpisu v centech (oficiální schematron EN 16931 pro CII)

  /** Chyba čtení s kódem pro hlášku: too_large, not_invoice, no_xml_in_pdf, encrypted, bad_xml, dtd, zugferd1. */
  function ReadError(code) {
    this.code = code;
    this.message = 'einvoice: ' + code;
  }
  ReadError.prototype = Object.create(Error.prototype);
  ReadError.prototype.name = 'ReadError';

  // ------------------------------------------------------------------------------------------- parser XML

  // Malý parser XML se jmennými prostory. DTD a deklarace entit odmítá (žádné rozbalování entit, žádné externí
  // soubory), zná CDATA, komentáře, instrukce pro zpracování a číselné odkazy na znaky. Strom: prvek je
  // {q, local, ns, attrs, nodes}, kde nodes jsou řetězce textu a podřízené prvky v pořadí dokumentu.
  var ENT = { lt: '<', gt: '>', amp: '&', quot: '"', apos: "'" };
  var ENT_RE = /&([^;&<]{0,12});?/g;

  function decodeText(s) {
    if (s.indexOf('&') < 0) return s;
    return s.replace(ENT_RE, function (m, name) {
      if (m.charAt(m.length - 1) !== ';') throw new ReadError('bad_xml');
      if (name.charAt(0) === '#') {
        var cp = name.charAt(1) === 'x' || name.charAt(1) === 'X'
          ? (/^#[xX][0-9a-fA-F]{1,6}$/.test(name) ? parseInt(name.slice(2), 16) : NaN)
          : (/^#[0-9]{1,7}$/.test(name) ? parseInt(name.slice(1), 10) : NaN);
        if (!(cp > 0 && cp <= 0x10FFFF) || (cp >= 0xD800 && cp <= 0xDFFF)) throw new ReadError('bad_xml');
        return String.fromCodePoint(cp);
      }
      if (Object.prototype.hasOwnProperty.call(ENT, name)) return ENT[name];
      throw new ReadError('bad_xml');  // jiné pojmenované entity by potřebovaly DTD
    });
  }

  var NAME_RE = /[^\s\/>=<"']+/y;
  var ATTR_RE = /\s+([^\s\/>=<"']+)\s*=\s*(?:"([^"<]*)"|'([^'<]*)')/y;
  var END_RE = /\s*(\/?)>/y;

  function parseXml(src) {
    var i = src.charCodeAt(0) === 0xFEFF ? 1 : 0;
    var n = src.length;
    var stack = [];
    var root = null, count = 0;
    function addText(s) {
      if (!stack.length) {
        if (/\S/.test(s)) throw new ReadError('bad_xml');  // text mimo kořen
        return;
      }
      stack[stack.length - 1].nodes.push(s);
    }
    while (i < n) {
      var lt = src.indexOf('<', i);
      if (lt < 0) { addText(src.slice(i)); break; }
      if (lt > i) addText(decodeText(src.slice(i, lt)));
      var c1 = src.charCodeAt(lt + 1);
      var end;
      if (c1 === 33) {  // <!
        if (src.startsWith('<!--', lt)) {
          end = src.indexOf('-->', lt + 4);
          if (end < 0) throw new ReadError('bad_xml');
          i = end + 3;
          continue;
        }
        if (src.startsWith('<![CDATA[', lt)) {
          end = src.indexOf(']]>', lt + 9);
          if (end < 0 || !stack.length) throw new ReadError('bad_xml');
          stack[stack.length - 1].nodes.push(src.slice(lt + 9, end));
          i = end + 3;
          continue;
        }
        // <!DOCTYPE, <!ENTITY a podobné: e-faktura je nepotřebuje, a odmítnutí brání rozbalování entit.
        throw new ReadError('dtd');
      }
      if (c1 === 63) {  // <? … ?>
        end = src.indexOf('?>', lt + 2);
        if (end < 0) throw new ReadError('bad_xml');
        i = end + 2;
        continue;
      }
      if (c1 === 47) {  // </jméno>
        end = src.indexOf('>', lt + 2);
        if (end < 0) throw new ReadError('bad_xml');
        var closeName = src.slice(lt + 2, end).trim();
        var open = stack.pop();
        if (!open || open.q !== closeName) throw new ReadError('bad_xml');
        i = end + 1;
        continue;
      }
      // počáteční značka
      NAME_RE.lastIndex = lt + 1;
      var nm = NAME_RE.exec(src);
      if (!nm || nm.index !== lt + 1) throw new ReadError('bad_xml');
      var pos = NAME_RE.lastIndex;
      var attrs = {};
      for (;;) {
        ATTR_RE.lastIndex = pos;
        var am = ATTR_RE.exec(src);
        if (!am) break;
        attrs[am[1]] = decodeText(am[2] != null ? am[2] : am[3]);
        pos = ATTR_RE.lastIndex;
      }
      END_RE.lastIndex = pos;
      var em = END_RE.exec(src);
      if (!em) throw new ReadError('bad_xml');
      i = END_RE.lastIndex;
      if (root && !stack.length) throw new ReadError('bad_xml');  // druhý kořen
      if (++count > MAX_ELEMENTS || stack.length >= MAX_DEPTH) throw new ReadError('bad_xml');
      var parentNs = stack.length ? stack[stack.length - 1].nsMap : null;
      var nsMap = parentNs;
      for (var a in attrs) {
        if (a === 'xmlns' || a.startsWith('xmlns:')) {
          if (nsMap === parentNs) nsMap = Object.create(parentNs);
          nsMap[a === 'xmlns' ? '' : a.slice(6)] = attrs[a];
        }
      }
      if (!nsMap) nsMap = Object.create(null);
      var q = nm[0], colon = q.indexOf(':');
      var prefix = colon < 0 ? '' : q.slice(0, colon);
      var el = { q: q, local: colon < 0 ? q : q.slice(colon + 1), ns: nsMap[prefix] || '', attrs: attrs, nodes: [],
                 nsMap: nsMap };
      if (stack.length) stack[stack.length - 1].nodes.push(el);
      else root = el;
      if (!em[1]) stack.push(el);
    }
    if (stack.length || !root) throw new ReadError('bad_xml');
    return root;
  }

  function innerText(el) {
    if (!el) return '';
    var out = '', todo = [el];
    // Iterativně (hluboké stromy bez rekurze), v pořadí dokumentu.
    while (todo.length) {
      var x = todo.pop();
      if (typeof x === 'string') { out += x; continue; }
      for (var k = x.nodes.length - 1; k >= 0; k--) todo.push(x.nodes[k]);
    }
    return out;
  }

  // ------------------------------------------------------------------------------------------- pomůcky nad stromem

  function kids(e, name) {
    if (!e) return [];
    var out = [];
    for (var k = 0; k < e.nodes.length; k++) {
      var c = e.nodes[k];
      if (typeof c !== 'string' && c.local === name) out.push(c);
    }
    return out;
  }
  function kid(e, name) {
    if (!e) return null;
    for (var k = 0; k < e.nodes.length; k++) {
      var c = e.nodes[k];
      if (typeof c !== 'string' && c.local === name) return c;
    }
    return null;
  }
  function path(e, p) {
    var cur = e, parts = p.split('/');
    for (var k = 0; k < parts.length && cur; k++) cur = kid(cur, parts[k]);
    return cur || null;
  }
  function t(e, p) { return innerText(p == null ? e : path(e, p)).trim(); }
  function attr(e, name) { return e && e.attrs[name] != null ? e.attrs[name] : ''; }

  var NUM_RE = /^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/;
  function num(s, def) {
    s = String(s || '').trim();
    return NUM_RE.test(s) ? parseFloat(s) : (def == null ? 0 : def);
  }
  /** Zaokrouhlení „od nuly“ na celé číslo (jako roundAway v aplikaci). */
  function roundAway(v) {
    var eps = 1e-9;
    return v >= 0 ? Math.floor(v + 0.5 + eps) : -Math.floor(-v + 0.5 + eps);
  }
  /** Částka v centech (setinách hlavní jednotky měny). */
  function amount(s) { return roundAway(num(s) * 100); }
  function amountOrNull(s) { return String(s || '').trim() === '' ? null : amount(s); }
  function numOrNull(s) { s = String(s || '').trim(); return NUM_RE.test(s) ? parseFloat(s) : null; }

  /** Datum CII (102 = RRRRMMDD, 610 = RRRRMM) nebo UBL (RRRR-MM-DD) jako 'RRRR-MM-DD' nebo 'RRRR-MM'. */
  function date(s) {
    var d = String(s || '').trim();
    var m = /^(\d{4})-?(\d{2})-?(\d{2})/.exec(d);
    if (m) {
      var mo = +m[2], da = +m[3];
      return mo >= 1 && mo <= 12 && da >= 1 && da <= 31 ? m[1] + '-' + m[2] + '-' + m[3] : null;
    }
    m = /^(\d{4})(\d{2})$/.exec(d);
    if (m && +m[2] >= 1 && +m[2] <= 12) return m[1] + '-' + m[2];
    return null;
  }
  function ciiDate(e) { return e ? date(t(e, 'DateTimeString')) : null; }

  // ------------------------------------------------------------------------------------------- model

  function party() {
    return { name: '', line1: '', line2: '', zip: '', city: '', country: '', vatId: '', taxNumber: '', legalId: '',
             legalScheme: '', id: '', electronicAddress: '', electronicScheme: '', contactName: '', contactPhone: '',
             contactEmail: '', additionalLegal: '' };
  }
  function invoice(syntax) {
    return { syntax: syntax, root: '', guideline: '', process: '', typeCode: '380', number: '', issueDate: null,
             dueDate: null, deliveryDate: null, periodStart: null, periodEnd: null, currency: '', taxCurrency: '',
             buyerReference: '', orderReference: '', notes: [], seller: party(), buyer: party(), lines: [],
             allowances: [], vat: [], lineTotal: 0, allowanceTotal: 0, chargeTotal: 0, taxBasis: 0, taxTotal: 0,
             taxTotalTaxCurrency: null, grandTotal: 0, prepaid: 0, rounding: 0, duePayable: 0, paymentMeansCode: '',
             paymentMeansText: '', paymentReference: '', iban: '', accountName: '', bic: '', paymentTerms: '',
             precedingNumber: '', precedingDate: null };
  }

  /** Přečte XML faktury (CII nebo UBL). Neznámý kořen = ReadError not_invoice. */
  function parseEInvoiceXml(xml) {
    var root = parseXml(xml);
    try {
      if (root.local === 'CrossIndustryInvoice') return parseCii(root);
      if ((root.local === 'Invoice' || root.local === 'CreditNote') && root.ns.indexOf('ubl') >= 0) return parseUbl(root);
    } catch (err) {
      if (err instanceof ReadError) throw err;
      throw new ReadError('not_invoice');  // neočekávaná struktura: radši „není faktura“ než pád
    }
    if (root.local === 'CrossIndustryDocument') throw new ReadError('zugferd1');
    throw new ReadError('not_invoice');
  }

  function parseCii(root) {
    var e = invoice('cii');
    e.root = 'CrossIndustryInvoice';
    var ctx = kid(root, 'ExchangedDocumentContext');
    e.guideline = t(ctx, 'GuidelineSpecifiedDocumentContextParameter/ID');
    e.process = t(ctx, 'BusinessProcessSpecifiedDocumentContextParameter/ID');
    var hd = kid(root, 'ExchangedDocument');
    e.number = t(hd, 'ID');
    e.typeCode = t(hd, 'TypeCode');
    e.issueDate = ciiDate(kid(hd, 'IssueDateTime'));
    kids(hd, 'IncludedNote').forEach(function (n) {
      var c = t(n, 'Content');
      if (c) e.notes.push(c);
    });
    var tx = kid(root, 'SupplyChainTradeTransaction');
    kids(tx, 'IncludedSupplyChainTradeLineItem').forEach(function (li) {
      var ad = kid(li, 'AssociatedDocumentLineDocument');
      var prod = kid(li, 'SpecifiedTradeProduct');
      var agr = kid(li, 'SpecifiedLineTradeAgreement');
      var del = kid(li, 'SpecifiedLineTradeDelivery');
      var set = kid(li, 'SpecifiedLineTradeSettlement');
      var netP = kid(agr, 'NetPriceProductTradePrice');
      var basisQty = num(t(netP, 'BasisQuantity'), 1);
      var price = num(t(netP, 'ChargeAmount')) / (basisQty === 0 ? 1 : basisQty);
      var qty = kid(del, 'BilledQuantity');
      var tax = kid(set, 'ApplicableTradeTax');
      var allowance = 0;
      kids(set, 'SpecifiedTradeAllowanceCharge').forEach(function (ac) {
        var charge = t(ac, 'ChargeIndicator/Indicator') === 'true';
        allowance += (charge ? -1 : 1) * amount(t(ac, 'ActualAmount'));
      });
      e.lines.push({
        id: t(ad, 'LineID'),
        note: kids(ad, 'IncludedNote').map(function (n) { return t(n, 'Content'); }).filter(Boolean).join('\n'),
        name: t(prod, 'Name'),
        description: t(prod, 'Description'),
        qty: num(innerText(qty)),
        unitCode: attr(qty, 'unitCode'),
        netPrice: roundAway(price * 10000),
        lineNet: amount(t(set, 'SpecifiedTradeSettlementLineMonetarySummation/LineTotalAmount')),
        allowance: allowance,
        category: t(tax, 'CategoryCode'),
        rate: num(t(tax, 'RateApplicablePercent')),
      });
    });
    var agr = kid(tx, 'ApplicableHeaderTradeAgreement');
    e.buyerReference = t(agr, 'BuyerReference');
    e.seller = ciiParty(kid(agr, 'SellerTradeParty'));
    e.buyer = ciiParty(kid(agr, 'BuyerTradeParty'));
    e.orderReference = t(agr, 'BuyerOrderReferencedDocument/IssuerAssignedID');
    var del = kid(tx, 'ApplicableHeaderTradeDelivery');
    e.deliveryDate = ciiDate(path(del, 'ActualDeliverySupplyChainEvent/OccurrenceDateTime'));
    var set = kid(tx, 'ApplicableHeaderTradeSettlement');
    e.paymentReference = t(set, 'PaymentReference');
    e.taxCurrency = t(set, 'TaxCurrencyCode');
    e.currency = t(set, 'InvoiceCurrencyCode');
    var pm = kid(set, 'SpecifiedTradeSettlementPaymentMeans');
    if (pm) {
      e.paymentMeansCode = t(pm, 'TypeCode');
      e.paymentMeansText = t(pm, 'Information');
      var acc = kid(pm, 'PayeePartyCreditorFinancialAccount');
      e.iban = t(acc, 'IBANID') || t(acc, 'ProprietaryID');
      e.accountName = t(acc, 'AccountName');
      e.bic = t(pm, 'PayeeSpecifiedCreditorFinancialInstitution/BICID');
    }
    kids(set, 'ApplicableTradeTax').forEach(function (x) {
      e.vat.push({ category: t(x, 'CategoryCode'), rate: num(t(x, 'RateApplicablePercent')),
                   basis: amount(t(x, 'BasisAmount')), tax: amount(t(x, 'CalculatedAmount')),
                   exemptionReason: t(x, 'ExemptionReason'), exemptionCode: t(x, 'ExemptionReasonCode') });
    });
    var period = kid(set, 'BillingSpecifiedPeriod');
    e.periodStart = ciiDate(kid(period, 'StartDateTime'));
    e.periodEnd = ciiDate(kid(period, 'EndDateTime'));
    kids(set, 'SpecifiedTradeAllowanceCharge').forEach(function (ac) {
      var ct = kid(ac, 'CategoryTradeTax');
      e.allowances.push({ charge: t(ac, 'ChargeIndicator/Indicator') === 'true', amount: amount(t(ac, 'ActualAmount')),
                          base: amountOrNull(t(ac, 'BasisAmount')), pct: numOrNull(t(ac, 'CalculationPercent')),
                          reason: t(ac, 'Reason'), reasonCode: t(ac, 'ReasonCode'), category: t(ct, 'CategoryCode'),
                          rate: num(t(ct, 'RateApplicablePercent')) });
    });
    var terms = kids(set, 'SpecifiedTradePaymentTerms');
    e.paymentTerms = terms.map(function (x) { return t(x, 'Description'); }).filter(Boolean).join('\n');
    terms.forEach(function (x) { if (!e.dueDate) e.dueDate = ciiDate(kid(x, 'DueDateDateTime')); });
    var sum = kid(set, 'SpecifiedTradeSettlementHeaderMonetarySummation');
    e.lineTotal = amount(t(sum, 'LineTotalAmount'));
    e.chargeTotal = amount(t(sum, 'ChargeTotalAmount'));
    e.allowanceTotal = amount(t(sum, 'AllowanceTotalAmount'));
    e.taxBasis = amount(t(sum, 'TaxBasisTotalAmount'));
    kids(sum, 'TaxTotalAmount').forEach(function (x) {
      var cur = attr(x, 'currencyID');
      if (!cur || cur === e.currency) e.taxTotal = amount(innerText(x));
      else e.taxTotalTaxCurrency = amount(innerText(x));
    });
    e.rounding = amount(t(sum, 'RoundingAmount'));
    e.grandTotal = amount(t(sum, 'GrandTotalAmount'));
    e.prepaid = amount(t(sum, 'TotalPrepaidAmount'));
    e.duePayable = amount(t(sum, 'DuePayableAmount'));
    var ref = kid(set, 'InvoiceReferencedDocument');
    e.precedingNumber = t(ref, 'IssuerAssignedID');
    e.precedingDate = ciiDate(kid(ref, 'FormattedIssueDateTime'));
    return e;
  }

  function ciiParty(p) {
    var out = party();
    if (!p) return out;
    out.id = kids(p, 'ID').map(function (x) { return innerText(x).trim(); }).filter(Boolean)[0] || '';
    if (!out.id) out.id = t(p, 'GlobalID');
    out.name = t(p, 'Name');
    out.additionalLegal = t(p, 'Description');
    var legal = kid(p, 'SpecifiedLegalOrganization');
    out.legalId = t(legal, 'ID');
    out.legalScheme = attr(kid(legal, 'ID'), 'schemeID');
    if (!out.name) out.name = t(legal, 'TradingBusinessName');
    var contact = kid(p, 'DefinedTradeContact');
    out.contactName = [t(contact, 'PersonName'), t(contact, 'DepartmentName')].filter(Boolean).join(', ');
    out.contactPhone = t(contact, 'TelephoneUniversalCommunication/CompleteNumber');
    out.contactEmail = t(contact, 'EmailURIUniversalCommunication/URIID');
    var a = kid(p, 'PostalTradeAddress');
    out.zip = t(a, 'PostcodeCode');
    out.line1 = t(a, 'LineOne');
    out.line2 = [t(a, 'LineTwo'), t(a, 'LineThree')].filter(Boolean).join(', ');
    out.city = t(a, 'CityName');
    out.country = t(a, 'CountryID');
    var uri = path(p, 'URIUniversalCommunication/URIID');
    out.electronicAddress = innerText(uri).trim();
    out.electronicScheme = attr(uri, 'schemeID');
    kids(p, 'SpecifiedTaxRegistration').forEach(function (r) {
      var id = kid(r, 'ID');
      var v = innerText(id).trim();
      if (attr(id, 'schemeID') === 'VA') out.vatId = v;
      else if (v) out.taxNumber = v;
    });
    return out;
  }

  function parseUbl(root) {
    var credit = root.local === 'CreditNote';
    var e = invoice('ubl');
    e.root = root.local;
    e.guideline = t(root, 'CustomizationID');
    e.process = t(root, 'ProfileID');
    e.number = t(root, 'ID');
    e.issueDate = date(t(root, 'IssueDate'));
    e.dueDate = date(t(root, 'DueDate'));
    e.typeCode = t(root, credit ? 'CreditNoteTypeCode' : 'InvoiceTypeCode') || (credit ? '381' : '380');
    kids(root, 'Note').forEach(function (n) {
      var s = innerText(n).trim();
      if (s) e.notes.push(s);
    });
    e.currency = t(root, 'DocumentCurrencyCode');
    e.taxCurrency = t(root, 'TaxCurrencyCode');
    e.buyerReference = t(root, 'BuyerReference');
    var period = kid(root, 'InvoicePeriod');
    e.periodStart = date(t(period, 'StartDate'));
    e.periodEnd = date(t(period, 'EndDate'));
    e.orderReference = t(root, 'OrderReference/ID');
    var billing = path(root, 'BillingReference/InvoiceDocumentReference');
    e.precedingNumber = t(billing, 'ID');
    e.precedingDate = date(t(billing, 'IssueDate'));
    e.seller = ublParty(path(root, 'AccountingSupplierParty/Party'));
    e.buyer = ublParty(path(root, 'AccountingCustomerParty/Party'));
    kids(root, 'Delivery').forEach(function (d) { if (!e.deliveryDate) e.deliveryDate = date(t(d, 'ActualDeliveryDate')); });
    var pm = kid(root, 'PaymentMeans');
    if (pm) {
      e.paymentMeansCode = t(pm, 'PaymentMeansCode');
      e.paymentReference = t(pm, 'PaymentID');
      var acc = kid(pm, 'PayeeFinancialAccount');
      e.iban = t(acc, 'ID');
      e.accountName = t(acc, 'Name');
      e.bic = t(acc, 'FinancialInstitutionBranch/ID');
    }
    e.paymentTerms = kids(root, 'PaymentTerms').map(function (x) { return t(x, 'Note'); }).filter(Boolean).join('\n');
    kids(root, 'AllowanceCharge').forEach(function (ac) {
      var cat = kid(ac, 'TaxCategory');
      e.allowances.push({ charge: t(ac, 'ChargeIndicator') === 'true', amount: amount(t(ac, 'Amount')),
                          base: amountOrNull(t(ac, 'BaseAmount')), pct: numOrNull(t(ac, 'MultiplierFactorNumeric')),
                          reason: t(ac, 'AllowanceChargeReason'), reasonCode: t(ac, 'AllowanceChargeReasonCode'),
                          category: t(cat, 'ID'), rate: num(t(cat, 'Percent')) });
    });
    kids(root, 'TaxTotal').forEach(function (tt) {
      var amt = kid(tt, 'TaxAmount');
      var cur = attr(amt, 'currencyID');
      var subs = kids(tt, 'TaxSubtotal');
      if (cur && cur !== e.currency && !subs.length) {
        e.taxTotalTaxCurrency = amount(innerText(amt));
        return;
      }
      e.taxTotal = amount(innerText(amt));
      subs.forEach(function (s) {
        var cat = kid(s, 'TaxCategory');
        e.vat.push({ category: t(cat, 'ID'), rate: num(t(cat, 'Percent')), basis: amount(t(s, 'TaxableAmount')),
                     tax: amount(t(s, 'TaxAmount')), exemptionReason: t(cat, 'TaxExemptionReason'),
                     exemptionCode: t(cat, 'TaxExemptionReasonCode') });
      });
    });
    var sum = kid(root, 'LegalMonetaryTotal');
    e.lineTotal = amount(t(sum, 'LineExtensionAmount'));
    e.taxBasis = amount(t(sum, 'TaxExclusiveAmount'));
    e.grandTotal = amount(t(sum, 'TaxInclusiveAmount'));
    e.allowanceTotal = amount(t(sum, 'AllowanceTotalAmount'));
    e.chargeTotal = amount(t(sum, 'ChargeTotalAmount'));
    e.prepaid = amount(t(sum, 'PrepaidAmount'));
    e.rounding = amount(t(sum, 'PayableRoundingAmount'));
    e.duePayable = amount(t(sum, 'PayableAmount'));
    kids(root, credit ? 'CreditNoteLine' : 'InvoiceLine').forEach(function (li) {
      var qty = kid(li, credit ? 'CreditedQuantity' : 'InvoicedQuantity');
      var item = kid(li, 'Item');
      var cat = kid(item, 'ClassifiedTaxCategory');
      var price = kid(li, 'Price');
      var baseQty = num(t(price, 'BaseQuantity'), 1);
      var allowance = 0;
      kids(li, 'AllowanceCharge').forEach(function (ac) {
        allowance += (t(ac, 'ChargeIndicator') === 'true' ? -1 : 1) * amount(t(ac, 'Amount'));
      });
      e.lines.push({
        id: t(li, 'ID'),
        note: kids(li, 'Note').map(function (n) { return innerText(n).trim(); }).filter(Boolean).join('\n'),
        name: t(item, 'Name'),
        description: t(item, 'Description'),
        qty: num(innerText(qty)),
        unitCode: attr(qty, 'unitCode'),
        netPrice: roundAway(num(t(price, 'PriceAmount')) / (baseQty === 0 ? 1 : baseQty) * 10000),
        lineNet: amount(t(li, 'LineExtensionAmount')),
        allowance: allowance,
        category: t(cat, 'ID'),
        rate: num(t(cat, 'Percent')),
      });
    });
    return e;
  }

  function ublParty(p) {
    var out = party();
    if (!p) return out;
    var ep = kid(p, 'EndpointID');
    out.electronicAddress = innerText(ep).trim();
    out.electronicScheme = attr(ep, 'schemeID');
    out.id = t(p, 'PartyIdentification/ID');
    out.name = t(p, 'PartyName/Name');
    var a = kid(p, 'PostalAddress');
    out.line1 = t(a, 'StreetName');
    out.line2 = [t(a, 'AdditionalStreetName'), t(a, 'AddressLine/Line')].filter(Boolean).join(', ');
    out.city = t(a, 'CityName');
    out.zip = t(a, 'PostalZone');
    out.country = t(a, 'Country/IdentificationCode');
    kids(p, 'PartyTaxScheme').forEach(function (ts) {
      var id = t(ts, 'CompanyID');
      if (t(ts, 'TaxScheme/ID').toUpperCase() === 'VAT') out.vatId = id;
      else if (id) out.taxNumber = id;
    });
    var legal = kid(p, 'PartyLegalEntity');
    if (!out.name) out.name = t(legal, 'RegistrationName');
    out.legalId = t(legal, 'CompanyID');
    out.legalScheme = attr(kid(legal, 'CompanyID'), 'schemeID');
    out.additionalLegal = t(legal, 'CompanyLegalForm');
    var c = kid(p, 'Contact');
    out.contactName = t(c, 'Name');
    out.contactPhone = t(c, 'Telephone');
    out.contactEmail = t(c, 'ElectronicMail');
    return out;
  }

  // ------------------------------------------------------------------------------------------- kontrola součtů

  function taxOf(basis, rate) { return roundAway(basis * rate / 100); }

  /** Nesrovnalosti v součtech jako pravidla EN 16931 (BR-CO-10 až 17, BR-x-08), daň s tolerancí ±1 jednotky
      měny jako oficiální schematron pro CII. Co v souboru chybí (profil bez řádků nebo bez rozpisu DPH), se
      nekontroluje. Vrací kódy pravidel; prázdné pole = sedí. */
  function checkArithmetic(e, taxTolerance) {
    var tol = taxTolerance == null ? TAX_TOLERANCE : taxTolerance;
    var out = [];
    function sum(arr, f) { return arr.reduce(function (a, x) { return a + f(x); }, 0); }
    var allow = sum(e.allowances.filter(function (a) { return !a.charge; }), function (a) { return a.amount; });
    var charge = sum(e.allowances.filter(function (a) { return a.charge; }), function (a) { return a.amount; });
    if (e.lines.length && sum(e.lines, function (l) { return l.lineNet; }) !== e.lineTotal) out.push('BR-CO-10');
    if (allow !== e.allowanceTotal) out.push('BR-CO-11');
    if (charge !== e.chargeTotal) out.push('BR-CO-12');
    if (e.lines.length && e.taxBasis !== e.lineTotal - e.allowanceTotal + e.chargeTotal) out.push('BR-CO-13');
    if (e.vat.length && e.taxTotal !== sum(e.vat, function (v) { return v.tax; })) out.push('BR-CO-14');
    if (e.grandTotal !== e.taxBasis + e.taxTotal) out.push('BR-CO-15');
    if (e.duePayable !== e.grandTotal - e.prepaid + e.rounding) out.push('BR-CO-16');
    if (e.vat.some(function (v) { return Math.abs(v.tax - taxOf(v.basis, v.rate)) > tol; })) out.push('BR-CO-17');
    if (e.lines.length) {
      e.vat.forEach(function (v) {
        function same(c, r) { return c === v.category && r === v.rate; }
        var basis = sum(e.lines.filter(function (l) { return same(l.category, l.rate); }), function (l) { return l.lineNet; }) +
          sum(e.allowances.filter(function (a) { return a.charge && same(a.category, a.rate); }), function (a) { return a.amount; }) -
          sum(e.allowances.filter(function (a) { return !a.charge && same(a.category, a.rate); }), function (a) { return a.amount; });
        if (basis !== v.basis) out.push('BR-' + v.category + '-08');
      });
    }
    return out;
  }

  function isCreditNote(e) { return ['381', '261', '396', '81', '83', '532'].indexOf(e.typeCode) >= 0; }

  /** Formát podle identifikátoru specifikace (BT-24). Vrací krátké jméno, nebo '' když ho nezná. */
  function profileName(guideline) {
    var g = String(guideline || '');
    var m = /xrechnung[_-]?(\d+(?:\.\d+)*)/i.exec(g);
    if (m) return 'XRechnung ' + m[1];
    if (/xrechnung/i.test(g)) return 'XRechnung';
    if (/urn:factur-x\.eu:1p0:minimum/i.test(g)) return 'Factur-X / ZUGFeRD MINIMUM';
    if (/urn:factur-x\.eu:1p0:basicwl/i.test(g)) return 'Factur-X / ZUGFeRD BASIC WL';
    if (/urn:factur-x\.eu:1p0:basic/i.test(g)) return 'Factur-X / ZUGFeRD BASIC';
    if (/urn:factur-x\.eu:1p0:extended/i.test(g)) return 'Factur-X / ZUGFeRD EXTENDED';
    m = /urn:zugferd\.de:2p0:(\w+)/i.exec(g);
    if (m) return 'ZUGFeRD 2.0 ' + m[1].toUpperCase();
    if (/peppol\.eu:2017:poacc:billing:3\.0/i.test(g)) return 'Peppol BIS Billing 3.0';
    if (/nlcius/i.test(g)) return 'NLCIUS (SI-UBL 2.0)';
    if (/^urn:cen\.eu:en16931:2017$/i.test(g)) return 'EN 16931';
    if (/^urn:cen\.eu:en16931:2017/i.test(g)) return 'EN 16931 (CIUS)';
    return '';
  }

  // ------------------------------------------------------------------------------------------- bajty, text, PDF

  function latin1(bytes) {
    // Jeden znak na bajt, takže pozice v textu = pozice v bajtech.
    var out = '', CH = 0x8000;
    for (var k = 0; k < bytes.length; k += CH) out += String.fromCharCode.apply(null, bytes.subarray(k, k + CH));
    return out;
  }

  function decodeXmlBytes(b) {
    if (b.length >= 2 && ((b[0] === 0xFF && b[1] === 0xFE) || (b[0] === 0xFE && b[1] === 0xFF))) {
      return new TextDecoder(b[0] === 0xFF ? 'utf-16le' : 'utf-16be').decode(b);
    }
    var head = latin1(b.subarray(0, Math.min(b.length, 200)));
    var enc = /^\s*<\?xml[^>]*encoding\s*=\s*["']([A-Za-z0-9._-]+)["']/.exec(head);
    var label = enc ? enc[1].toLowerCase() : 'utf-8';
    if (label === 'iso-8859-1' || label === 'latin1' || label === 'windows-1252' || label === 'iso-8859-15') {
      try { return new TextDecoder(label).decode(b); } catch (err) { /* neznámé kódování: jako UTF-8 */ }
    }
    var s = new TextDecoder('utf-8').decode(b);  // vadné bajty nahradí, nespadne
    return s.charCodeAt(0) === 0xFEFF ? s.slice(1) : s;
  }

  function isPdf(bytes) {
    // Hlavička %PDF smí podle specifikace být až v prvním kilobajtu.
    return latin1(bytes.subarray(0, Math.min(bytes.length, 1024))).indexOf('%PDF-') >= 0;
  }

  var TOO_LARGE = {};

  /** Rozbalí data jedním formátem DecompressionStream nejvýš na `limit` bajtů. Vadná nebo useknutá data:
      vrátí, co se rozbalit dalo (kontrolní součet se nekontroluje, jako v aplikaci), nebo null. */
  function inflateWith(format, data, limit) {
    var ds;
    try { ds = new DecompressionStream(format); } catch (err) { return Promise.resolve(null); }
    var writer = ds.writable.getWriter();
    writer.write(data).catch(function () {});
    writer.close().catch(function () {});
    var reader = ds.readable.getReader();
    var chunks = [], total = 0;
    function finish() {
      if (!total) return null;
      var out = new Uint8Array(total), off = 0;
      chunks.forEach(function (c) { out.set(c, off); off += c.length; });
      return out;
    }
    function step() {
      return reader.read().then(function (r) {
        if (r.done) return finish();
        total += r.value.length;
        if (total > limit) {
          reader.cancel().catch(function () {});
          throw TOO_LARGE;
        }
        chunks.push(r.value);
        return step();
      });
    }
    return step().catch(function (err) {
      if (err === TOO_LARGE) throw err;
      return finish();
    });
  }

  /** FlateDecode: zlib, nebo holý deflate bez hlavičky. Víc než limit = null. */
  function inflateLimited(data, limit) {
    var zlib = data.length >= 2 && (data[0] & 0x0F) === 8 && ((data[0] << 8) | data[1]) % 31 === 0;
    var tries = zlib ? [['deflate', data], ['deflate-raw', data.subarray(2)]] : [['deflate-raw', data]];
    var k = 0;
    function next() {
      if (k >= tries.length) return Promise.resolve(null);
      var tr = tries[k++];
      return inflateWith(tr[0], tr[1], limit).then(function (out) { return out && out.length ? out : next(); });
    }
    return next().catch(function (err) { if (err === TOO_LARGE) return null; throw err; });
  }

  /** Index prvního prvku seřazeného pole, který je >= pos (nebo délka pole). */
  function firstAtOrAfter(sorted, pos) {
    var lo = 0, hi = sorted.length;
    while (lo < hi) {
      var mid = (lo + hi) >> 1;
      if (sorted[mid] < pos) lo = mid + 1;
      else hi = mid;
    }
    return lo;
  }
  function allPositions(re, text) {
    var out = [], m;
    re.lastIndex = 0;
    while ((m = re.exec(text))) {
      out.push(m.index);
      if (m[0].length === 0) re.lastIndex++;
    }
    return out;
  }

  /** Začátky hlaviček objektů („12 0 obj“). Hledá se „obj“ a teprve od něj krátce dozadu: regulární výraz
      \d+\s+\d+\s+obj přes celý text by byl na dlouhé řadě číslic kvadratický. */
  function objectHeads(text) {
    var out = [], p = text.indexOf('obj');
    while (p >= 0) {
      var before = text.charCodeAt(p - 1), after = text.charCodeAt(p + 3);
      if ((before === 32 || before === 10 || before === 13 || before === 9 || before === 12) &&
          !(after >= 48 && after <= 57) && !(after >= 65 && after <= 90) && !(after >= 97 && after <= 122)) {
        var w0 = Math.max(0, p - 40);
        var m = /(\d+)\s+\d+\s+$/.exec(text.slice(w0, p));
        if (m) out.push(w0 + m.index);
      }
      p = text.indexOf('obj', p + 3);
    }
    return out;
  }

  var INVOICE_NAMES = ['factur-x.xml', 'zugferd-invoice.xml', 'xrechnung.xml'];
  var ROOT_RE = /<(\w+:)?(CrossIndustryInvoice|CrossIndustryDocument|Invoice|CreditNote)[\s>]/;
  var SKIP_RE = /\/Subtype\s*\/Image|\/FontFile|\/Length1|\/Type\s*\/(ObjStm|XRef|XObject|Metadata|Pattern)/;

  /** Najde v PDF vložený soubor s fakturou a vrátí jeho text, jinak null. Proudy označené jako EmbeddedFile
      a soubory se známým jménem (factur-x.xml, zugferd-invoice.xml, xrechnung.xml) se zkoušejí první.
      Všechna hledání jsou lineární: pozice hlaviček objektů, „endobj“ a „endstream“ se najdou jednou a pak
      se v nich hledá půlením. */
  function extractInvoiceXmlFromPdf(bytes) {
    var text = latin1(bytes);
    if (/\/Encrypt\s/.test(text)) return Promise.reject(new ReadError('encrypted'));
    var heads = objectHeads(text);
    var endobjs = allPositions(/endobj/g, text);
    var ends = allPositions(/endstream/g, text);
    // Objekty, na které ukazují specifikace souborů se známými jmény (/F (factur-x.xml) … /EF << /F 12 0 R >>).
    var named = Object.create(null);
    var fs = /\/Type\s*\/Filespec/g, m;
    while ((m = fs.exec(text))) {
      var h = firstAtOrAfter(heads, m.index);
      var en = firstAtOrAfter(endobjs, m.index);
      if (h === 0 || en === endobjs.length) continue;
      var start = heads[h - 1], stop = endobjs[en];
      if (stop - start > 4000) continue;
      var dict = text.slice(start, stop).toLowerCase();
      if (!INVOICE_NAMES.some(function (nm) { return dict.indexOf(nm) >= 0; })) continue;
      var ef = /\/ef\s*<<[^>]*?\/(?:uf|f)\s+(\d+)\s+\d+\s+r/.exec(dict);
      if (ef) named[ef[1]] = true;
    }
    var cands = [];
    var sre = /stream\r?\n/g;
    while ((m = sre.exec(text))) {
      if (m.index >= 3 && text.slice(m.index - 3, m.index) === 'end') continue;  // „endstream“
      var lo = firstAtOrAfter(heads, m.index);
      if (lo === 0) continue;
      var objStart = heads[lo - 1];
      if (m.index - objStart > 8000) continue;
      var header = text.slice(objStart, m.index);
      if (SKIP_RE.test(header)) continue;
      var fm = /\/Filter\s*(\[[^\]]*\]|\/\w+)/.exec(header);
      var filters = fm ? fm[1] : '';
      if (filters && filters.replace(/[\[\]\s]|\/FlateDecode/g, '') !== '') continue;
      var dataStart = sre.lastIndex, dataEnd = -1;
      var len = /\/Length\s+(\d+)(\s+\d+\s+R)?/.exec(header);
      if (len && !len[2]) {
        var l = parseInt(len[1], 10);
        if (dataStart + l <= bytes.length && /^\s*endstream/.test(text.slice(dataStart + l, dataStart + l + 40))) {
          dataEnd = dataStart + l;
        }
      }
      if (dataEnd < 0) {
        var ix = firstAtOrAfter(ends, dataStart);
        if (ix === ends.length) continue;
        dataEnd = ends[ix];
        if (dataEnd > dataStart && bytes[dataEnd - 1] === 0x0A) dataEnd--;
        if (dataEnd > dataStart && bytes[dataEnd - 1] === 0x0D) dataEnd--;
      }
      if (dataEnd - dataStart > MAX_STREAM) continue;
      var num0 = /^(\d+)/.exec(header);
      var score = (/\/Type\s*\/EmbeddedFile/.test(header) ? 1 : 0) + (num0 && named[num0[1]] ? 2 : 0);
      cands.push({ score: score, order: cands.length, flate: filters.indexOf('FlateDecode') >= 0,
                   start: dataStart, end: dataEnd });
    }
    // Nejdřív nejpravděpodobnější proudy; při shodě v pořadí v souboru.
    cands.sort(function (a, b) { return b.score - a.score || a.order - b.order; });
    var budget = MAX_INFLATE_TOTAL, tries = MAX_INFLATE_COUNT, k = 0;
    function next() {
      if (k >= cands.length || budget <= 0) return Promise.resolve(null);
      var c = cands[k++];
      if (c.flate && --tries < 0) return Promise.resolve(null);
      var data = bytes.subarray(c.start, c.end);
      var p = c.flate ? inflateLimited(data, Math.min(MAX_STREAM, budget)) : Promise.resolve(data);
      return p.then(function (out) {
        if (!out) return next();
        if (c.flate) budget -= out.length;
        var s = decodeXmlBytes(out).replace(/^\s+/, '');
        if (s.charAt(0) !== '<' || !ROOT_RE.test(s.slice(0, 4000))) return next();
        return s;
      });
    }
    return next();
  }

  /** Přečte e-fakturu ze souboru (XML nebo PDF). Vrací Promise {invoice, xml, container: 'xml'|'pdf'}. */
  function readEInvoice(bytes) {
    return Promise.resolve().then(function () {
      if (bytes.length > MAX_FILE) throw new ReadError('too_large');
      if (isPdf(bytes)) {
        return extractInvoiceXmlFromPdf(bytes).then(function (xml) {
          if (xml == null) throw new ReadError('no_xml_in_pdf');
          return { invoice: parseEInvoiceXml(xml), xml: xml, container: 'pdf' };
        });
      }
      var xml = decodeXmlBytes(bytes);
      if (!/^\s*</.test(xml)) throw new ReadError('not_invoice');
      return { invoice: parseEInvoiceXml(xml), xml: xml, container: 'xml' };
    }).catch(function (err) {
      if (err instanceof ReadError) throw err;
      throw new ReadError('not_invoice');
    });
  }

  // Ukázková faktura (smyšlená firma, adresy jen @example.com, dokumentační IBAN).
  var SAMPLE = '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<rsm:CrossIndustryInvoice xmlns:rsm="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100" ' +
    'xmlns:ram="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100" ' +
    'xmlns:udt="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100">\n' +
    '  <rsm:ExchangedDocumentContext>\n' +
    '    <ram:BusinessProcessSpecifiedDocumentContextParameter><ram:ID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</ram:ID></ram:BusinessProcessSpecifiedDocumentContextParameter>\n' +
    '    <ram:GuidelineSpecifiedDocumentContextParameter><ram:ID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0</ram:ID></ram:GuidelineSpecifiedDocumentContextParameter>\n' +
    '  </rsm:ExchangedDocumentContext>\n' +
    '  <rsm:ExchangedDocument>\n' +
    '    <ram:ID>RE-2026-0042</ram:ID>\n' +
    '    <ram:TypeCode>380</ram:TypeCode>\n' +
    '    <ram:IssueDateTime><udt:DateTimeString format="102">20261120</udt:DateTimeString></ram:IssueDateTime>\n' +
    '    <ram:IncludedNote><ram:Content>Badsanierung</ram:Content></ram:IncludedNote>\n' +
    '    <ram:IncludedNote><ram:Content>Vielen Dank für Ihren Auftrag.</ram:Content></ram:IncludedNote>\n' +
    '  </rsm:ExchangedDocument>\n' +
    '  <rsm:SupplyChainTradeTransaction>\n' +
    ciiLine('1', 'Fliesen verlegen', '54.00', 'MTK', '12.5', '675.00') +
    ciiLine('2', 'Arbeitsstunde', '62.00', 'HUR', '3', '186.00') +
    ciiLine('3', 'Abbruch und Entsorgung', '480.00', 'LS', '1', '480.00') +
    '    <ram:ApplicableHeaderTradeAgreement>\n' +
    '      <ram:BuyerReference>04011000-12345-34</ram:BuyerReference>\n' +
    '      <ram:SellerTradeParty>\n' +
    '        <ram:Name>Muster Fliesen &amp; Bad</ram:Name>\n' +
    '        <ram:Description>Amtsgericht Musterstadt HRA 12345</ram:Description>\n' +
    '        <ram:DefinedTradeContact><ram:PersonName>Max Muster</ram:PersonName>' +
    '<ram:EmailURIUniversalCommunication><ram:URIID>rechnung@example.com</ram:URIID></ram:EmailURIUniversalCommunication></ram:DefinedTradeContact>\n' +
    '        <ram:PostalTradeAddress><ram:PostcodeCode>12345</ram:PostcodeCode><ram:LineOne>Musterstraße 1</ram:LineOne>' +
    '<ram:CityName>Musterstadt</ram:CityName><ram:CountryID>DE</ram:CountryID></ram:PostalTradeAddress>\n' +
    '        <ram:URIUniversalCommunication><ram:URIID schemeID="EM">rechnung@example.com</ram:URIID></ram:URIUniversalCommunication>\n' +
    '        <ram:SpecifiedTaxRegistration><ram:ID schemeID="VA">DE123456789</ram:ID></ram:SpecifiedTaxRegistration>\n' +
    '      </ram:SellerTradeParty>\n' +
    '      <ram:BuyerTradeParty>\n' +
    '        <ram:Name>Hausverwaltung Beispiel GmbH</ram:Name>\n' +
    '        <ram:PostalTradeAddress><ram:PostcodeCode>12345</ram:PostcodeCode><ram:LineOne>Beispielweg 5</ram:LineOne>' +
    '<ram:CityName>Musterstadt</ram:CityName><ram:CountryID>DE</ram:CountryID></ram:PostalTradeAddress>\n' +
    '        <ram:URIUniversalCommunication><ram:URIID schemeID="EM">eingang@example.com</ram:URIID></ram:URIUniversalCommunication>\n' +
    '      </ram:BuyerTradeParty>\n' +
    '    </ram:ApplicableHeaderTradeAgreement>\n' +
    '    <ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime>' +
    '<udt:DateTimeString format="102">20261118</udt:DateTimeString></ram:OccurrenceDateTime></ram:ActualDeliverySupplyChainEvent></ram:ApplicableHeaderTradeDelivery>\n' +
    '    <ram:ApplicableHeaderTradeSettlement>\n' +
    '      <ram:PaymentReference>RE-2026-0042</ram:PaymentReference>\n' +
    '      <ram:InvoiceCurrencyCode>EUR</ram:InvoiceCurrencyCode>\n' +
    '      <ram:SpecifiedTradeSettlementPaymentMeans><ram:TypeCode>58</ram:TypeCode><ram:PayeePartyCreditorFinancialAccount>' +
    '<ram:IBANID>DE89370400440532013000</ram:IBANID><ram:AccountName>Muster Fliesen &amp; Bad</ram:AccountName>' +
    '</ram:PayeePartyCreditorFinancialAccount></ram:SpecifiedTradeSettlementPaymentMeans>\n' +
    '      <ram:ApplicableTradeTax><ram:CalculatedAmount>254.79</ram:CalculatedAmount><ram:TypeCode>VAT</ram:TypeCode>' +
    '<ram:BasisAmount>1341.00</ram:BasisAmount><ram:CategoryCode>S</ram:CategoryCode><ram:RateApplicablePercent>19</ram:RateApplicablePercent></ram:ApplicableTradeTax>\n' +
    '      <ram:SpecifiedTradePaymentTerms><ram:Description>Zahlbar innerhalb von 14 Tagen ohne Abzug.</ram:Description>' +
    '<ram:DueDateDateTime><udt:DateTimeString format="102">20261204</udt:DateTimeString></ram:DueDateDateTime></ram:SpecifiedTradePaymentTerms>\n' +
    '      <ram:SpecifiedTradeSettlementHeaderMonetarySummation>\n' +
    '        <ram:LineTotalAmount>1341.00</ram:LineTotalAmount>\n' +
    '        <ram:TaxBasisTotalAmount>1341.00</ram:TaxBasisTotalAmount>\n' +
    '        <ram:TaxTotalAmount currencyID="EUR">254.79</ram:TaxTotalAmount>\n' +
    '        <ram:GrandTotalAmount>1595.79</ram:GrandTotalAmount>\n' +
    '        <ram:DuePayableAmount>1595.79</ram:DuePayableAmount>\n' +
    '      </ram:SpecifiedTradeSettlementHeaderMonetarySummation>\n' +
    '    </ram:ApplicableHeaderTradeSettlement>\n' +
    '  </rsm:SupplyChainTradeTransaction>\n' +
    '</rsm:CrossIndustryInvoice>\n';

  function ciiLine(id, name, price, unit, qty, total) {
    return '    <ram:IncludedSupplyChainTradeLineItem>\n' +
      '      <ram:AssociatedDocumentLineDocument><ram:LineID>' + id + '</ram:LineID></ram:AssociatedDocumentLineDocument>\n' +
      '      <ram:SpecifiedTradeProduct><ram:Name>' + name + '</ram:Name></ram:SpecifiedTradeProduct>\n' +
      '      <ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>' + price +
      '</ram:ChargeAmount></ram:NetPriceProductTradePrice></ram:SpecifiedLineTradeAgreement>\n' +
      '      <ram:SpecifiedLineTradeDelivery><ram:BilledQuantity unitCode="' + unit + '">' + qty +
      '</ram:BilledQuantity></ram:SpecifiedLineTradeDelivery>\n' +
      '      <ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:TypeCode>VAT</ram:TypeCode>' +
      '<ram:CategoryCode>S</ram:CategoryCode><ram:RateApplicablePercent>19</ram:RateApplicablePercent></ram:ApplicableTradeTax>' +
      '<ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>' + total +
      '</ram:LineTotalAmount></ram:SpecifiedTradeSettlementLineMonetarySummation></ram:SpecifiedLineTradeSettlement>\n' +
      '    </ram:IncludedSupplyChainTradeLineItem>\n';
  }

  // ------------------------------------------------------------------------------------------- zobrazení

  /** Vykreslovač čitelné faktury: makeRenderer(U, locale) vrací funkci (out, res, fileName), která do prvku out
      nakreslí fakturu res.invoice (res.container = 'xml'|'pdf'). Používá ho prohlížeč i generátor XRechnung
      (fixbill/xrechnung-gen.js). Nedůvěryhodný obsah jde do stránky jen jako text. */
  function makeRenderer(U, locale) {
    var C = { locale: locale };
    function el(tag, cls, text) {
      var x = document.createElement(tag);
      if (cls) x.className = cls;
      if (text != null && text !== '') x.textContent = text;  // nedůvěryhodný obsah jen jako text
      return x;
    }
    function add(parent, child) { if (child) parent.appendChild(child); return child; }
    function fill(s, map) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return map[k] != null ? map[k] : m; }); }

    function fmtDate(d) {
      if (!d) return '';
      var p = d.split('-');
      try {
        if (p.length === 2) {
          return new Intl.DateTimeFormat(C.locale, { year: 'numeric', month: 'long', timeZone: 'UTC' })
            .format(new Date(Date.UTC(+p[0], +p[1] - 1, 1)));
        }
        return new Intl.DateTimeFormat(C.locale, { year: 'numeric', month: '2-digit', day: '2-digit', timeZone: 'UTC' })
          .format(new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])));
      } catch (err) { return d; }
    }
    function fmtNum(v, maxFrac) {
      try { return new Intl.NumberFormat(C.locale, { maximumFractionDigits: maxFrac }).format(v); }
      catch (err) { return String(v); }
    }
    function fmtMoney(units, cur, minFrac, maxFrac) {
      try {
        return new Intl.NumberFormat(C.locale, { style: 'currency', currency: cur || 'EUR', minimumFractionDigits: minFrac,
                                                 maximumFractionDigits: maxFrac }).format(units);
      } catch (err) {
        return fmtNum(units, maxFrac) + (cur ? ' ' + cur : '');
      }
    }
    var CUR = 'EUR';
    function money(cents) { return fmtMoney(cents / 100, CUR, 2, 2); }
    function price(tenThousandths) { return fmtMoney(tenThousandths / 10000, CUR, 2, 4); }
    function pct(r) { return fill(U.pct || '{n} %', { n: fmtNum(r, 3) }); }
    function word(map, code) { return code && map[code] ? map[code] : ''; }
    function unitText(code, qty) {
      var w = U.units[code];
      if (!w) return code || '';
      if (Array.isArray(w)) return Math.abs(qty) === 1 ? w[0] : w[1];
      return w;
    }
    function catText(code) {
      var w = word(U.cats, code);
      return w ? w + ' (' + code + ')' : code || '';
    }
    function iban(s) { return /^[A-Z]{2}\d{2}[A-Z0-9]{8,30}$/.test(s) ? s.replace(/(.{4})/g, '$1 ').trim() : s; }

    // Strana faktury: jméno, adresa, identifikátory.
    function partyBlock(title, p) {
      var d = el('div');
      add(d, el('h3', null, title));
      if (!p.name && !p.line1 && !p.city) { add(d, el('p', 'ph', U.missing)); return d; }
      add(d, el('p', 'nm', p.name));
      var addr = [p.line1, p.line2, [p.zip, p.city].filter(Boolean).join(' '), p.country].filter(Boolean).join('\n');
      if (addr) add(d, el('p', 'pre', addr));
      var rows = [[U.vatId, p.vatId], [U.taxNo, p.taxNumber], [U.legalId, p.legalId], [U.partyId, p.id],
                  [U.legalInfo, p.additionalLegal], [U.contact, p.contactName], [U.phone, p.contactPhone],
                  [U.email, p.contactEmail], [U.eAddress, p.electronicAddress]];
      rows.forEach(function (r) { if (r[1]) add(d, el('p', 'ev-kv', r[0] + (U.sep || ': ') + r[1])); });
      return d;
    }

    function table(head, rows, cls) {
      var tb = el('table', 'd-items' + (cls ? ' ' + cls : ''));
      var tr = add(add(tb, el('thead')), el('tr'));
      head.forEach(function (h) { add(tr, el('th', null, h)); });
      var body = add(tb, el('tbody'));
      rows.forEach(function (r) {
        var row = add(body, el('tr'));
        r.forEach(function (c) {
          var td = add(row, el('td'));
          if (c && c.nodeType) td.appendChild(c);
          else td.textContent = c == null ? '' : String(c);
        });
      });
      return tb;
    }

    return function render(out, res, fileName) {
      var e = res.invoice;
      CUR = e.currency || 'EUR';
      out.textContent = '';
      var paper = add(out, el('div', 'paper ev-paper'));
      var credit = isCreditNote(e);
      var title = word(U.types, e.typeCode) || (credit ? U.types['381'] : U.types['380']);

      // Hlava: druh dokladu, číslo, data.
      var head = add(paper, el('div', 'd-head'));
      var left = add(head, el('div'));
      add(left, el('h2', 'd-title', title));
      add(left, el('p', 'd-no', U.number + ' ' + (e.number || U.missing)));
      var dl = add(head, el('dl', 'd-dates'));
      function dd(label, v) { if (v) { add(dl, el('dt', null, label)); add(dl, el('dd', null, v)); } }
      dd(U.issueDate, fmtDate(e.issueDate));
      dd(U.dueDate, fmtDate(e.dueDate));
      dd(U.deliveryDate, fmtDate(e.deliveryDate));
      if (e.periodStart || e.periodEnd) dd(U.period, fmtDate(e.periodStart) + ' - ' + fmtDate(e.periodEnd));
      dd(U.currency, e.currency);

      // Strany.
      var parties = add(paper, el('div', 'd-parties'));
      add(parties, partyBlock(U.seller, e.seller));
      add(parties, partyBlock(U.buyer, e.buyer));

      // Odkazy.
      var refs = [[U.buyerRef, e.buyerReference], [U.orderRef, e.orderReference],
                  [U.preceding, e.precedingNumber ? e.precedingNumber + (e.precedingDate ? ' (' + fmtDate(e.precedingDate) + ')' : '') : '']]
        .filter(function (r) { return r[1]; });
      if (refs.length) {
        var rb = add(paper, el('dl', 'd-pay ev-refs'));
        refs.forEach(function (r) { add(rb, el('dt', null, r[0])); add(rb, el('dd', null, r[1])); });
      }

      // Řádky.
      if (e.lines.length) {
        add(paper, el('p', 'd-sub', U.lines));
        add(paper, table([U.pos, U.desc, U.qty, U.price, U.vat, U.amount], e.lines.map(function (l, k) {
          var d = el('div');
          add(d, el('span', 'ev-name', l.name || U.missing));
          if (l.description) add(d, el('span', 'ev-small pre', l.description));
          if (l.note) add(d, el('span', 'ev-small pre', l.note));
          if (l.allowance) {
            add(d, el('span', 'ev-small', (l.allowance > 0 ? U.lineAllowance : U.lineCharge) + ': ' +
                                           money(Math.abs(l.allowance))));
          }
          return [l.id || String(k + 1), d, fmtNum(l.qty, 4) + ' ' + unitText(l.unitCode, l.qty), price(l.netPrice),
                  l.category === 'S' || l.rate ? pct(l.rate) : l.category, money(l.lineNet)];
        }), 'ev-lines'));
      } else {
        add(paper, el('p', 'ev-note', U.noLines));
      }

      // Slevy a příplatky za celý doklad.
      if (e.allowances.length) {
        add(paper, el('p', 'd-sub', U.allowCharge));
        add(paper, table([U.kind, U.reason, U.vat, U.amount], e.allowances.map(function (a) {
          var reason = a.reason || a.reasonCode || '';
          if (a.pct != null && a.base != null) reason += (reason ? ', ' : '') + pct(a.pct) + ' × ' + money(a.base);
          return [a.charge ? U.charge : U.allowance, reason, a.category === 'S' || a.rate ? pct(a.rate) : a.category,
                  (a.charge ? '' : '−') + money(a.amount)];
        }), 'ev-ac'));
      }

      // Rozpis DPH.
      if (e.vat.length) {
        add(paper, el('p', 'd-sub', U.vatBreakdown));
        add(paper, table([U.category, U.rate, U.basis, U.taxAmount], e.vat.map(function (v) {
          var c = el('div');
          add(c, el('span', null, catText(v.category)));
          if (v.exemptionReason || v.exemptionCode) {
            add(c, el('span', 'ev-small', [v.exemptionReason, v.exemptionCode].filter(Boolean).join(' · ')));
          }
          return [c, pct(v.rate), money(v.basis), money(v.tax)];
        }), 'ev-vat'));
      }

      // Součty.
      var tot = add(paper, el('div', 'd-tot'));
      function row(label, v, big) {
        var r = add(tot, el('div', big ? 'big' : null));
        add(r, el('span', null, label));
        add(r, el('span', null, v));
      }
      row(U.lineTotal, money(e.lineTotal));
      if (e.allowanceTotal) row(U.allowanceTotal, '−' + money(e.allowanceTotal));
      if (e.chargeTotal) row(U.chargeTotal, money(e.chargeTotal));
      row(U.taxBasis, money(e.taxBasis));
      row(U.taxTotal, money(e.taxTotal));
      if (e.taxTotalTaxCurrency != null && e.taxCurrency) {
        row(fill(U.taxInCurrency, { cur: e.taxCurrency }), fmtMoney(e.taxTotalTaxCurrency / 100, e.taxCurrency, 2, 2));
      }
      row(U.grandTotal, money(e.grandTotal));
      if (e.prepaid) row(U.prepaid, '−' + money(e.prepaid));
      if (e.rounding) row(U.rounding, money(e.rounding));
      row(credit ? U.dueCredit : U.duePayable, money(e.duePayable), true);

      // Platba.
      var pay = [[U.means, e.paymentMeansCode ? (word(U.means_codes, e.paymentMeansCode) || U.code + ' ' + e.paymentMeansCode) : ''],
                 [U.meansText, e.paymentMeansText], [U.iban, iban(e.iban)], [U.bic, e.bic],
                 [U.accountName, e.accountName], [U.payRef, e.paymentReference], [U.dueDate, fmtDate(e.dueDate)],
                 [U.terms, e.paymentTerms]].filter(function (r) { return r[1]; });
      if (pay.length) {
        add(paper, el('p', 'd-sub', U.payment));
        var pd = add(paper, el('dl', 'd-pay'));
        pay.forEach(function (r) { add(pd, el('dt', null, r[0])); add(pd, el('dd', null, r[1])); });
      }

      // Poznámky.
      if (e.notes.length) {
        add(paper, el('p', 'd-sub', U.notes));
        add(paper, el('p', 'd-notes', e.notes.join('\n')));
      }

      // Nesrovnalost v součtech: jen neutrální poznámka.
      var problems = checkArithmetic(e);
      if (problems.length) add(paper, el('p', 'ev-note warn', U.mismatch + ' (EN 16931: ' + problems.join(', ') + ')'));

      // Formát a upozornění, že jde jen o zobrazení.
      var prof = profileName(e.guideline);
      if (prof === 'EN 16931' && res.container === 'pdf') prof = 'Factur-X / ZUGFeRD EN 16931 (COMFORT)';
      var syntax = e.syntax === 'cii' ? 'UN/CEFACT CII' : 'UBL 2.1 ' + e.root;
      var fmt = add(paper, el('dl', 'd-pay ev-format'));
      [[U.format, (prof ? prof + ', ' : '') + syntax],
       [U.container, res.container === 'pdf' ? U.fromPdf : U.fromXml],
       [U.spec, e.guideline || U.missing], [U.file, fileName]].forEach(function (r) {
        if (r[1]) { add(fmt, el('dt', null, r[0])); add(fmt, el('dd', 'ev-break', r[1])); }
      });
      add(paper, el('p', 'd-made', U.disclaimer));
    };
  }

  var api = {
    readEInvoice: readEInvoice, parseEInvoiceXml: parseEInvoiceXml, parseXml: parseXml, innerText: innerText,
    extractInvoiceXmlFromPdf: extractInvoiceXmlFromPdf, inflateLimited: inflateLimited,
    checkArithmetic: checkArithmetic, profileName: profileName, isCreditNote: isCreditNote, ReadError: ReadError,
    makeRenderer: makeRenderer,
    SAMPLE: SAMPLE, MAX_FILE: MAX_FILE, MAX_STREAM: MAX_STREAM,
  };
  if (typeof module === 'object' && module && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;
  window.FixbillEInvoice = api;

  // ------------------------------------------------------------------------------------------- stránka

  var cfgEl = document.getElementById('ev-cfg');
  var box = document.getElementById('gen');
  if (!cfgEl || !box) return;
  var C = JSON.parse(cfgEl.textContent);
  var U = C.ui;
  var out = document.getElementById('gen-doc');
  var msg = document.getElementById('ev-msg');
  var input = document.getElementById('ev-file');
  var drop = document.getElementById('ev-drop');
  var rawBox = document.getElementById('ev-raw');
  var rawPre = document.getElementById('ev-raw-pre');
  var side = document.getElementById('ev-side');

  function setMsg(text, isError) {
    msg.textContent = text || '';
    msg.className = 'ev-msg' + (isError ? ' err' : '');
    msg.setAttribute('role', isError ? 'alert' : 'status');
  }

  function fill(s, map) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return map[k] != null ? map[k] : m; }); }
  var draw = makeRenderer(U, C.locale);

  function render(res, fileName) {
    draw(out, res, fileName);
    rawPre.textContent = res.xml.length > 2000000 ? res.xml.slice(0, 2000000) + '\n…' : res.xml;
    rawBox.hidden = false;
    side.hidden = false;
    setMsg(fill(U.shown, { name: fileName }), false);
  }

  function showError(err) {
    var code = err && err.code ? err.code : 'not_invoice';
    setMsg(U.errors[code] || U.errors.not_invoice, true);
    out.textContent = '';
    side.hidden = true;
    rawBox.hidden = true;
  }

  function openBytes(bytes, name) {
    setMsg(U.reading, false);
    readEInvoice(bytes).then(function (res) { render(res, name); }, showError);
  }

  function openFile(f) {
    if (!f) return;
    if (f.size > MAX_FILE) { showError(new ReadError('too_large')); return; }
    f.arrayBuffer().then(function (buf) { openBytes(new Uint8Array(buf), f.name); },
                         function () { showError(new ReadError('read_error')); });
  }

  input.addEventListener('change', function () { openFile(input.files && input.files[0]); input.value = ''; });
  document.getElementById('ev-pick').addEventListener('click', function () { input.click(); });
  // Ukázka: stránka může dodat vlastní (U.sample, např. nizozemská UBL), jinak vestavěná XRechnung.
  document.getElementById('ev-example').addEventListener('click', function () {
    openBytes(new TextEncoder().encode(U.sample || SAMPLE), U.exampleName);
  });
  Array.prototype.forEach.call(document.querySelectorAll('.ev-print'), function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
  ['dragenter', 'dragover'].forEach(function (ev) {
    drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('over'); });
  });
  ['dragleave', 'drop'].forEach(function (ev) {
    drop.addEventListener(ev, function () { drop.classList.remove('over'); });
  });
  drop.addEventListener('drop', function (e) {
    e.preventDefault();
    var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    openFile(f);
  });
  // Soubor puštěný mimo plochu nesmí prohlížeč otevřít místo stránky.
  window.addEventListener('dragover', function (e) { e.preventDefault(); });
  window.addEventListener('drop', function (e) {
    e.preventDefault();
    if (!drop.contains(e.target)) openFile(e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]);
  });
})();
