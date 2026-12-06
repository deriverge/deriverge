// Testy prohlížeče e-faktur (fixbill/einvoice-viewer.js) v Node 22 bez balíčků:
//   node fixbill/_build/test_einvoice_viewer.mjs [složka se vzorky]
// Vzorky: build/einvoice-samples z větve e-rechnung aplikace Fixbill (12 *.xrechnung.xml, 12 *.facturx.xml,
// 42 *.facturx.pdf, všechny prošly validátorem KoSIT a veraPDF). Cestu lze změnit argumentem nebo proměnnou
// EINVOICE_SAMPLES. Kontroluje se: každý vzorek se přečte, částka k úhradě a počet řádků odpovídají XML
// (spočteno nezávisle regulárním výrazem), PDF dává totéž co sesterské .facturx.xml, ruční UBL, CDATA a odkazy
// na znaky, a že nepřátelské vstupy skončí rychle (< 3 s) chybou bez rozbalování entit.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const V = require(path.join(here, '..', 'einvoice-viewer.js'));
const SAMPLES = process.argv[2] || process.env.EINVOICE_SAMPLES ||
  '/Users/davidcaganek/Projekty_ClaudeCode/fixbill/.claude/worktrees/e-rechnung/build/einvoice-samples';

let passed = 0, failed = 0;
async function test(name, fn) {
  try {
    await fn();
    passed++;
  } catch (err) {
    failed++;
    console.log('FAIL ' + name + '\n     ' + (err && err.stack ? err.stack.split('\n').slice(0, 3).join('\n     ') : err));
  }
}
const enc = (s) => new TextEncoder().encode(s);
async function code(p) {
  try {
    await p;
    return null;
  } catch (err) {
    return err && err.code ? err.code : 'THROWN ' + err;
  }
}
async function fast(name, bytes, expected, limitMs = 3000) {
  await test(name, async () => {
    const t0 = Date.now();
    const c = await code(V.readEInvoice(bytes));
    const ms = Date.now() - t0;
    assert.ok(ms < limitMs, `${name}: ${ms} ms`);
    if (Array.isArray(expected)) assert.ok(expected.includes(c), `${name}: code ${c}`);
    else assert.equal(c, expected, name);
  });
}

// Nezávislé čtení z textu XML (bez parseru): částka k úhradě a počet řádků.
function expectedFromXml(xml) {
  const cii = /CrossIndustryInvoice/.test(xml.slice(0, 600));
  const pay = cii ? /<(?:\w+:)?DuePayableAmount[^>]*>([^<]+)</.exec(xml) : /<(?:\w+:)?PayableAmount[^>]*>([^<]+)</.exec(xml);
  const lineRe = cii ? /<(?:\w+:)?IncludedSupplyChainTradeLineItem[\s>]/g : /<(?:\w+:)?(?:InvoiceLine|CreditNoteLine)[\s>]/g;
  return { cents: Math.round(parseFloat(pay[1]) * 100), lines: (xml.match(lineRe) || []).length };
}

// ------------------------------------------------------------------------------------------- vzorky

const files = fs.existsSync(SAMPLES) ? fs.readdirSync(SAMPLES).sort() : [];
const xmls = files.filter((f) => f.endsWith('.xrechnung.xml') || f.endsWith('.facturx.xml'));
const pdfs = files.filter((f) => f.endsWith('.facturx.pdf'));
await test('složka se vzorky', () => {
  assert.equal(files.filter((f) => f.endsWith('.xrechnung.xml')).length, 12, SAMPLES);
  assert.equal(files.filter((f) => f.endsWith('.facturx.xml')).length, 12);
  assert.equal(pdfs.length, 42);
});

const fromXml = {};
for (const f of xmls) {
  await test('XML ' + f, async () => {
    const raw = fs.readFileSync(path.join(SAMPLES, f), 'utf8');
    const r = await V.readEInvoice(new Uint8Array(fs.readFileSync(path.join(SAMPLES, f))));
    const ex = expectedFromXml(raw);
    assert.equal(r.container, 'xml');
    assert.equal(r.invoice.syntax, 'cii');
    assert.equal(r.invoice.duePayable, ex.cents, 'částka k úhradě');
    assert.equal(r.invoice.lines.length, ex.lines, 'počet řádků');
    assert.ok(r.invoice.number, 'číslo');
    assert.ok(r.invoice.seller.name, 'prodávající');
    assert.deepEqual(V.checkArithmetic(r.invoice), [], 'součty');
    assert.ok(V.profileName(r.invoice.guideline), 'profil ' + r.invoice.guideline);
    if (f.endsWith('.xrechnung.xml')) assert.match(V.profileName(r.invoice.guideline), /^XRechnung 3\.0/);
    if (f.endsWith('.facturx.xml')) fromXml[f.replace(/\.xml$/, '')] = r.invoice;
  });
}

let siblings = 0;
for (const f of pdfs) {
  await test('PDF ' + f, async () => {
    const t0 = Date.now();
    const r = await V.readEInvoice(new Uint8Array(fs.readFileSync(path.join(SAMPLES, f))));
    assert.ok(Date.now() - t0 < 3000, 'čas');
    assert.equal(r.container, 'pdf');
    const ex = expectedFromXml(r.xml);
    assert.equal(r.invoice.duePayable, ex.cents);
    assert.equal(r.invoice.lines.length, ex.lines);
    assert.deepEqual(V.checkArithmetic(r.invoice), []);
    const sib = fromXml[f.replace(/\.pdf$/, '')];
    if (sib) {
      assert.deepEqual(r.invoice, sib, 'PDF a sesterské XML se liší');
      siblings++;
    }
  });
}
await test('všech 12 PDF se sesterským XML porovnáno', () => assert.equal(siblings, 12));

await test('ukázka na stránce', async () => {
  const r = await V.readEInvoice(enc(V.SAMPLE));
  assert.equal(r.invoice.number, 'RE-2026-0042');
  assert.equal(r.invoice.duePayable, 159579);
  assert.equal(r.invoice.lines.length, 3);
  assert.equal(r.invoice.seller.name, 'Muster Fliesen & Bad');
  assert.equal(r.invoice.buyerReference, '04011000-12345-34');
  assert.deepEqual(V.checkArithmetic(r.invoice), []);
  assert.equal(V.profileName(r.invoice.guideline), 'XRechnung 3.0');
  assert.ok(!/mueller|\+49/.test(V.SAMPLE), 'ukázka bez skutečných kontaktů');
});

// ------------------------------------------------------------------------------------------- ruční UBL a CII

const UBL_INVOICE = `<?xml version="1.0" encoding="UTF-8"?>
<ubl:Invoice xmlns:ubl="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0</cbc:CustomizationID>
  <cbc:ID>R-77</cbc:ID>
  <cbc:IssueDate>2026-10-01</cbc:IssueDate>
  <cbc:DueDate>2026-10-15</cbc:DueDate>
  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
  <cbc:Note>Danke</cbc:Note>
  <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
  <cbc:BuyerReference>991-12345-67</cbc:BuyerReference>
  <cac:AccountingSupplierParty><cac:Party>
    <cbc:EndpointID schemeID="EM">billing@example.com</cbc:EndpointID>
    <cac:PartyName><cbc:Name>Lieferant GmbH</cbc:Name></cac:PartyName>
    <cac:PostalAddress><cbc:StreetName>Weg 1</cbc:StreetName><cbc:CityName>Köln</cbc:CityName><cbc:PostalZone>50667</cbc:PostalZone><cac:Country><cbc:IdentificationCode>DE</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyTaxScheme><cbc:CompanyID>DE999999999</cbc:CompanyID><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:PartyTaxScheme>
    <cac:PartyLegalEntity><cbc:RegistrationName>Lieferant GmbH</cbc:RegistrationName></cac:PartyLegalEntity>
    <cac:Contact><cbc:Name>Buchhaltung</cbc:Name><cbc:Telephone>0221 123</cbc:Telephone><cbc:ElectronicMail>bh@example.com</cbc:ElectronicMail></cac:Contact>
  </cac:Party></cac:AccountingSupplierParty>
  <cac:AccountingCustomerParty><cac:Party>
    <cbc:EndpointID schemeID="EM">info@example.com</cbc:EndpointID>
    <cac:PostalAddress><cbc:CityName>Berlin</cbc:CityName><cbc:PostalZone>10969</cbc:PostalZone><cac:Country><cbc:IdentificationCode>DE</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyLegalEntity><cbc:RegistrationName>Muster Fliesen</cbc:RegistrationName></cac:PartyLegalEntity>
  </cac:Party></cac:AccountingCustomerParty>
  <cac:PaymentMeans><cbc:PaymentMeansCode>58</cbc:PaymentMeansCode><cbc:PaymentID>R-77</cbc:PaymentID><cac:PayeeFinancialAccount><cbc:ID>DE02120300000000202051</cbc:ID><cbc:Name>Lieferant GmbH</cbc:Name></cac:PayeeFinancialAccount></cac:PaymentMeans>
  <cac:TaxTotal><cbc:TaxAmount currencyID="EUR">19.00</cbc:TaxAmount>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">100.00</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">19.00</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>19</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal>
  </cac:TaxTotal>
  <cac:LegalMonetaryTotal><cbc:LineExtensionAmount currencyID="EUR">100.00</cbc:LineExtensionAmount><cbc:TaxExclusiveAmount currencyID="EUR">100.00</cbc:TaxExclusiveAmount><cbc:TaxInclusiveAmount currencyID="EUR">119.00</cbc:TaxInclusiveAmount><cbc:PayableAmount currencyID="EUR">119.00</cbc:PayableAmount></cac:LegalMonetaryTotal>
  <cac:InvoiceLine><cbc:ID>1</cbc:ID><cbc:InvoicedQuantity unitCode="HUR">2</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">100.00</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Wartung</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>19</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">50.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
</ubl:Invoice>`;

const UBL_CREDIT = `<CreditNote xmlns="urn:oasis:names:specification:ubl:schema:xsd:CreditNote-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
<cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:fdc:peppol.eu:2017:poacc:billing:3.0</cbc:CustomizationID>
<cbc:ID>G-1</cbc:ID><cbc:IssueDate>2026-09-30</cbc:IssueDate><cbc:CreditNoteTypeCode>381</cbc:CreditNoteTypeCode><cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
<cac:BillingReference><cac:InvoiceDocumentReference><cbc:ID>R-77</cbc:ID><cbc:IssueDate>2026-09-01</cbc:IssueDate></cac:InvoiceDocumentReference></cac:BillingReference>
<cac:LegalMonetaryTotal><cbc:PayableAmount currencyID="EUR">11.90</cbc:PayableAmount></cac:LegalMonetaryTotal>
<cac:CreditNoteLine><cbc:ID>1</cbc:ID><cbc:CreditedQuantity unitCode="C62">1</cbc:CreditedQuantity><cbc:LineExtensionAmount currencyID="EUR">10.00</cbc:LineExtensionAmount><cac:Item><cbc:Name>Rückgabe</cbc:Name></cac:Item></cac:CreditNoteLine>
</CreditNote>`;

const CII_PREFIXES = `<a:CrossIndustryInvoice xmlns:a="urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100" xmlns:b="urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100" xmlns:c="urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100">
<a:ExchangedDocument><b:ID>F-9</b:ID><b:TypeCode>380</b:TypeCode><b:IssueDateTime><c:DateTimeString format="102">20260102</c:DateTimeString></b:IssueDateTime></a:ExchangedDocument>
<a:SupplyChainTradeTransaction><b:ApplicableHeaderTradeAgreement><b:SellerTradeParty><b:Name>Société Dupont</b:Name></b:SellerTradeParty></b:ApplicableHeaderTradeAgreement>
<b:ApplicableHeaderTradeSettlement><b:InvoiceCurrencyCode>EUR</b:InvoiceCurrencyCode><b:SpecifiedTradeSettlementHeaderMonetarySummation><b:GrandTotalAmount>120.00</b:GrandTotalAmount><b:DuePayableAmount>120.00</b:DuePayableAmount></b:SpecifiedTradeSettlementHeaderMonetarySummation></b:ApplicableHeaderTradeSettlement>
</a:SupplyChainTradeTransaction></a:CrossIndustryInvoice>`;

// UBL bez prefixů s CDATA, komentáři, instrukcí pro zpracování a číselnými odkazy na znaky (NL, Peppol).
const UBL_NL = `<?xml version="1.0" encoding="UTF-8"?>
<!-- factuur van een fictieve leverancier -->
<?xml-stylesheet type="text/xsl" href="x.xsl"?>
<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:fdc:nen.nl:nlcius:v1.0</cbc:CustomizationID>
  <cbc:ID>NL-2026-7</cbc:ID>
  <cbc:IssueDate>2026-11-02</cbc:IssueDate>
  <cbc:Note><![CDATA[Levering <volgens> offerte & afspraak]]></cbc:Note>
  <cbc:Note>Caf&#233; &#x2603; &amp; co</cbc:Note>
  <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
  <cac:AccountingSupplierParty><cac:Party><cac:PartyName><cbc:Name>Voorbeeld B.V.</cbc:Name></cac:PartyName></cac:Party></cac:AccountingSupplierParty>
  <cac:AllowanceCharge><cbc:ChargeIndicator>false</cbc:ChargeIndicator><cbc:AllowanceChargeReason>Korting</cbc:AllowanceChargeReason><cbc:MultiplierFactorNumeric>10</cbc:MultiplierFactorNumeric><cbc:Amount currencyID="EUR">20.00</cbc:Amount><cbc:BaseAmount currencyID="EUR">200.00</cbc:BaseAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent></cac:TaxCategory></cac:AllowanceCharge>
  <cac:TaxTotal><cbc:TaxAmount currencyID="EUR">37.80</cbc:TaxAmount>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">180.00</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">37.80</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent></cac:TaxCategory></cac:TaxSubtotal>
  </cac:TaxTotal>
  <cac:LegalMonetaryTotal><cbc:LineExtensionAmount currencyID="EUR">200.00</cbc:LineExtensionAmount><cbc:TaxExclusiveAmount currencyID="EUR">180.00</cbc:TaxExclusiveAmount><cbc:TaxInclusiveAmount currencyID="EUR">217.80</cbc:TaxInclusiveAmount><cbc:AllowanceTotalAmount currencyID="EUR">20.00</cbc:AllowanceTotalAmount><cbc:PayableAmount currencyID="EUR">217.80</cbc:PayableAmount></cac:LegalMonetaryTotal>
  <cac:InvoiceLine><cbc:ID>1</cbc:ID><cbc:InvoicedQuantity unitCode="H87">4</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">200.00</cbc:LineExtensionAmount><cac:Item><cbc:Name>Stoel</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent></cac:ClassifiedTaxCategory></cac:Item><cac:Price><cbc:PriceAmount currencyID="EUR">50.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
</Invoice>`;

await test('UBL Invoice (XRechnung UBL)', async () => {
  const r = await V.readEInvoice(enc(UBL_INVOICE));
  const e = r.invoice;
  assert.equal(e.syntax, 'ubl');
  assert.equal(e.number, 'R-77');
  assert.equal(e.issueDate, '2026-10-01');
  assert.equal(e.dueDate, '2026-10-15');
  assert.equal(e.seller.name, 'Lieferant GmbH');
  assert.equal(e.seller.vatId, 'DE999999999');
  assert.equal(e.seller.contactPhone, '0221 123');
  assert.equal(e.buyer.name, 'Muster Fliesen');
  assert.equal(e.buyerReference, '991-12345-67');
  assert.equal(e.iban, 'DE02120300000000202051');
  assert.equal(e.lines.length, 1);
  assert.equal(e.lines[0].unitCode, 'HUR');
  assert.equal(e.lines[0].netPrice, 500000);
  assert.equal(e.duePayable, expectedFromXml(UBL_INVOICE).cents);
  assert.deepEqual(V.checkArithmetic(e, 0), []);
  assert.equal(V.profileName(e.guideline), 'XRechnung 3.0');
});

await test('UBL CreditNote s odkazem na fakturu', async () => {
  const e = V.parseEInvoiceXml(UBL_CREDIT);
  assert.ok(V.isCreditNote(e));
  assert.equal(e.root, 'CreditNote');
  assert.equal(e.lines.length, 1);
  assert.equal(e.lines[0].qty, 1);
  assert.equal(e.duePayable, 1190);
  assert.equal(e.precedingNumber, 'R-77');
  assert.equal(e.precedingDate, '2026-09-01');
  assert.equal(V.profileName(e.guideline), 'Peppol BIS Billing 3.0');
});

await test('CII s cizími prefixy', async () => {
  const e = V.parseEInvoiceXml(CII_PREFIXES);
  assert.equal(e.number, 'F-9');
  assert.equal(e.issueDate, '2026-01-02');
  assert.equal(e.seller.name, 'Société Dupont');
  assert.equal(e.duePayable, 12000);
});

await test('UBL NL: CDATA, komentář, PI, číselné odkazy, sleva za doklad', async () => {
  const e = V.parseEInvoiceXml(UBL_NL);
  assert.equal(e.notes[0], 'Levering <volgens> offerte & afspraak');
  assert.equal(e.notes[1], 'Café ☃ & co');
  assert.equal(e.allowances.length, 1);
  assert.equal(e.allowances[0].pct, 10);
  assert.equal(e.allowances[0].base, 20000);
  assert.equal(e.duePayable, 21780);
  assert.deepEqual(V.checkArithmetic(e), []);
  assert.equal(V.profileName(e.guideline), 'NLCIUS (SI-UBL 2.0)');
});

await test('nesedící součty: kontrola je najde, tolerance daně ±1', async () => {
  const bad = UBL_INVOICE.replace('<cbc:PayableAmount currencyID="EUR">119.00', '<cbc:PayableAmount currencyID="EUR">118.00');
  assert.deepEqual(V.checkArithmetic(V.parseEInvoiceXml(bad)), ['BR-CO-16']);
  const tax = UBL_INVOICE.replaceAll('19.00</cbc:TaxAmount>', '19.80</cbc:TaxAmount>')
    .replace('119.00</cbc:TaxInclusiveAmount>', '119.80</cbc:TaxInclusiveAmount>')
    .replace('119.00</cbc:PayableAmount>', '119.80</cbc:PayableAmount>');
  const e = V.parseEInvoiceXml(tax);
  assert.deepEqual(V.checkArithmetic(e), []);
  assert.deepEqual(V.checkArithmetic(e, 0), ['BR-CO-17']);
});

await test('UTF-16 a ISO-8859-1', async () => {
  const le = Buffer.concat([Buffer.from([0xFF, 0xFE]), Buffer.from(CII_PREFIXES, 'utf16le')]);
  assert.equal((await V.readEInvoice(new Uint8Array(le))).invoice.seller.name, 'Société Dupont');
  const l1 = Buffer.from('<?xml version="1.0" encoding="ISO-8859-1"?>' + CII_PREFIXES, 'latin1');
  assert.equal((await V.readEInvoice(new Uint8Array(l1))).invoice.seller.name, 'Société Dupont');
});

// ------------------------------------------------------------------------------------------- Dutch UBL (page nl/ubl-factuur-viewer/)
// Two small UBL 2.1 invoices with Dutch parties (fictitious companies, KvK numbers and btw-ids, documentation IBAN,
// addresses only @example.com): NLCIUS with 21 % and 9 % btw, and Peppol BIS from a KOR supplier (exempt, E) with a
// prepayment. Read by the parser, then drawn by the page renderer with the Dutch labels of the built page.
const UBL_NL_NLCIUS = `<?xml version="1.0" encoding="UTF-8"?>
<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:fdc:nen.nl:nlcius:v1.0</cbc:CustomizationID>
  <cbc:ProfileID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</cbc:ProfileID>
  <cbc:ID>2026-0142</cbc:ID>
  <cbc:IssueDate>2026-12-04</cbc:IssueDate>
  <cbc:DueDate>2027-01-03</cbc:DueDate>
  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
  <cbc:Note>Verbouwing badkamer, Kerkweg 8</cbc:Note>
  <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
  <cbc:BuyerReference>PO-7781</cbc:BuyerReference>
  <cac:OrderReference><cbc:ID>PO-7781</cbc:ID></cac:OrderReference>
  <cac:AccountingSupplierParty><cac:Party>
    <cbc:EndpointID schemeID="0106">12345678</cbc:EndpointID>
    <cac:PartyName><cbc:Name>Klusbedrijf Voorbeeld</cbc:Name></cac:PartyName>
    <cac:PostalAddress><cbc:StreetName>Dorpsstraat 3</cbc:StreetName><cbc:CityName>Utrecht</cbc:CityName><cbc:PostalZone>3511 AB</cbc:PostalZone><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyTaxScheme><cbc:CompanyID>NL001234567B01</cbc:CompanyID><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:PartyTaxScheme>
    <cac:PartyLegalEntity><cbc:RegistrationName>Klusbedrijf Voorbeeld B.V.</cbc:RegistrationName><cbc:CompanyID schemeID="0106">12345678</cbc:CompanyID></cac:PartyLegalEntity>
    <cac:Contact><cbc:Name>Administratie</cbc:Name><cbc:ElectronicMail>factuur@example.com</cbc:ElectronicMail></cac:Contact>
  </cac:Party></cac:AccountingSupplierParty>
  <cac:AccountingCustomerParty><cac:Party>
    <cbc:EndpointID schemeID="0106">87654321</cbc:EndpointID>
    <cac:PartyName><cbc:Name>Vastgoed Voorbeeld B.V.</cbc:Name></cac:PartyName>
    <cac:PostalAddress><cbc:StreetName>Kerkweg 8</cbc:StreetName><cbc:CityName>Utrecht</cbc:CityName><cbc:PostalZone>3512 CD</cbc:PostalZone><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyTaxScheme><cbc:CompanyID>NL009876543B01</cbc:CompanyID><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:PartyTaxScheme>
    <cac:PartyLegalEntity><cbc:RegistrationName>Vastgoed Voorbeeld B.V.</cbc:RegistrationName><cbc:CompanyID schemeID="0106">87654321</cbc:CompanyID></cac:PartyLegalEntity>
  </cac:Party></cac:AccountingCustomerParty>
  <cac:PaymentMeans><cbc:PaymentMeansCode>30</cbc:PaymentMeansCode><cbc:PaymentID>2026-0142</cbc:PaymentID><cac:PayeeFinancialAccount><cbc:ID>NL91ABNA0417164300</cbc:ID><cbc:Name>Klusbedrijf Voorbeeld B.V.</cbc:Name></cac:PayeeFinancialAccount></cac:PaymentMeans>
  <cac:PaymentTerms><cbc:Note>Betaling binnen 30 dagen</cbc:Note></cac:PaymentTerms>
  <cac:TaxTotal><cbc:TaxAmount currencyID="EUR">292.28</cbc:TaxAmount>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">1027.50</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">215.78</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">850.00</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">76.50</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>9</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal>
  </cac:TaxTotal>
  <cac:LegalMonetaryTotal><cbc:LineExtensionAmount currencyID="EUR">1877.50</cbc:LineExtensionAmount><cbc:TaxExclusiveAmount currencyID="EUR">1877.50</cbc:TaxExclusiveAmount><cbc:TaxInclusiveAmount currencyID="EUR">2169.78</cbc:TaxInclusiveAmount><cbc:PayableAmount currencyID="EUR">2169.78</cbc:PayableAmount></cac:LegalMonetaryTotal>
  <cac:InvoiceLine><cbc:ID>1</cbc:ID><cbc:InvoicedQuantity unitCode="HUR">12</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">540.00</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Tegelwerk badkamer</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">45.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
  <cac:InvoiceLine><cbc:ID>2</cbc:ID><cbc:InvoicedQuantity unitCode="MTK">15</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">487.50</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Wandtegels 30 x 60 cm</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">32.50</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
  <cac:InvoiceLine><cbc:ID>3</cbc:ID><cbc:InvoicedQuantity unitCode="LS">1</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">850.00</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Schilderwerk woning</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>9</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">850.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
</Invoice>`;

const UBL_NL_PEPPOL_KOR = `<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
<cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:fdc:peppol.eu:2017:poacc:billing:3.0</cbc:CustomizationID>
<cbc:ID>F-17</cbc:ID><cbc:IssueDate>2026-11-28</cbc:IssueDate><cbc:DueDate>2026-12-12</cbc:DueDate><cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode><cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
<cac:AccountingSupplierParty><cac:Party><cbc:EndpointID schemeID="0106">11223344</cbc:EndpointID><cac:PostalAddress><cbc:CityName>Zwolle</cbc:CityName><cbc:PostalZone>8011 AA</cbc:PostalZone><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress><cac:PartyLegalEntity><cbc:RegistrationName>Tuinonderhoud Voorbeeld</cbc:RegistrationName><cbc:CompanyID schemeID="0106">11223344</cbc:CompanyID></cac:PartyLegalEntity></cac:Party></cac:AccountingSupplierParty>
<cac:AccountingCustomerParty><cac:Party><cac:PostalAddress><cbc:CityName>Zwolle</cbc:CityName><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress><cac:PartyLegalEntity><cbc:RegistrationName>Stichting Voorbeeld</cbc:RegistrationName></cac:PartyLegalEntity></cac:Party></cac:AccountingCustomerParty>
<cac:TaxTotal><cbc:TaxAmount currencyID="EUR">0.00</cbc:TaxAmount><cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">180.00</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">0.00</cbc:TaxAmount><cac:TaxCategory><cbc:ID>E</cbc:ID><cbc:Percent>0</cbc:Percent><cbc:TaxExemptionReason>Vrijgesteld van btw (KOR)</cbc:TaxExemptionReason><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal></cac:TaxTotal>
<cac:LegalMonetaryTotal><cbc:LineExtensionAmount currencyID="EUR">180.00</cbc:LineExtensionAmount><cbc:TaxExclusiveAmount currencyID="EUR">180.00</cbc:TaxExclusiveAmount><cbc:TaxInclusiveAmount currencyID="EUR">180.00</cbc:TaxInclusiveAmount><cbc:PrepaidAmount currencyID="EUR">50.00</cbc:PrepaidAmount><cbc:PayableAmount currencyID="EUR">130.00</cbc:PayableAmount></cac:LegalMonetaryTotal>
<cac:InvoiceLine><cbc:ID>1</cbc:ID><cbc:InvoicedQuantity unitCode="HUR">3</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">180.00</cbc:LineExtensionAmount><cac:Item><cbc:Name>Heg snoeien</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>E</cbc:ID><cbc:Percent>0</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item><cac:Price><cbc:PriceAmount currencyID="EUR">60.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
</Invoice>`;

// Minimal DOM for the renderer: createElement, className, textContent, appendChild.
class FakeEl {
  constructor(tag) { this.tagName = tag.toUpperCase(); this.children = []; this.className = ''; this._t = ''; this.nodeType = 1; }
  appendChild(c) { this.children.push(c); return c; }
  set textContent(v) { this.children = []; this._t = String(v); }
  get textContent() { return this._t + this.children.map((c) => c.textContent).join(''); }
  lines() { return [this.children.length ? this._t : this._t, ...this.children.flatMap((c) => c.lines())].filter(Boolean); }
}
function nlRender(xml, name) {
  const page = fs.readFileSync(path.join(here, '..', 'nl', 'ubl-factuur-viewer', 'index.html'), 'utf8');
  const raw = /<script type="application\/json" id="ev-cfg">([\s\S]*?)<\/script>/.exec(page)[1].replace(/<\\\//g, '</');
  const cfg = JSON.parse(raw);
  globalThis.document = { createElement: (t) => new FakeEl(t) };
  try {
    const out = new FakeEl('div');
    return V.readEInvoice(enc(xml)).then((res) => {
      V.makeRenderer(cfg.ui, cfg.locale)(out, res, name);
      return { cfg, res, text: out.textContent.replace(/[  ]/g, ' '), parts: out.lines().map((s) => s.replace(/[  ]/g, ' ')) };
    });
  } finally { /* the renderer creates elements synchronously inside then(); document stays until the next test */ }
}

await test('NL: NLCIUS-factuur met 21 % en 9 % btw, KvK en btw-id', async () => {
  const e = V.parseEInvoiceXml(UBL_NL_NLCIUS);
  assert.equal(e.syntax, 'ubl');
  assert.equal(V.profileName(e.guideline), 'NLCIUS (SI-UBL 2.0)');
  assert.equal(e.seller.vatId, 'NL001234567B01');
  assert.equal(e.seller.legalId, '12345678');
  assert.equal(e.seller.legalScheme, '0106');
  assert.equal(e.buyer.vatId, 'NL009876543B01');
  assert.equal(e.buyer.legalId, '87654321');
  assert.equal(e.lines.length, 3);
  assert.deepEqual(e.vat.map((v) => [v.rate, v.basis, v.tax]), [[21, 102750, 21578], [9, 85000, 7650]]);
  assert.equal(e.duePayable, 216978);
  assert.equal(e.duePayable, expectedFromXml(UBL_NL_NLCIUS).cents);
  assert.deepEqual(V.checkArithmetic(e), []);
});

await test('NL: Peppol-factuur van een KOR-ondernemer (vrijgesteld, aanbetaling)', async () => {
  const e = V.parseEInvoiceXml(UBL_NL_PEPPOL_KOR);
  assert.equal(V.profileName(e.guideline), 'Peppol BIS Billing 3.0');
  assert.equal(e.seller.name, 'Tuinonderhoud Voorbeeld');
  assert.equal(e.vat[0].category, 'E');
  assert.equal(e.vat[0].exemptionReason, 'Vrijgesteld van btw (KOR)');
  assert.equal(e.prepaid, 5000);
  assert.equal(e.duePayable, 13000);
  assert.deepEqual(V.checkArithmetic(e), []);
});

await test('NL: de pagina toont de NLCIUS-factuur in het Nederlands', async () => {
  const r = await nlRender(UBL_NL_NLCIUS, 'factuur-2026-0142.xml');
  assert.equal(r.cfg.locale, 'nl-NL');
  const has = (s) => assert.ok(r.parts.includes(s), 'missing: ' + s + '\n' + JSON.stringify(r.parts));
  has('Factuur'); has('Nr. 2026-0142'); has('Factuurdatum'); has('04-12-2026'); has('Vervaldatum'); has('03-01-2027');
  has('Verkoper'); has('Koper'); has('Klusbedrijf Voorbeeld');
  has('Btw-id: NL001234567B01'); has('Registratienummer (KvK): 12345678'); has('Elektronisch adres: 12345678');
  has('Btw-id: NL009876543B01'); has('Registratienummer (KvK): 87654321');
  has('Referentie koper'); has('PO-7781'); has('Factuurregels');
  has('12 uur'); has('15 m²'); has('1 vast bedrag'); has('21%'); has('9%');
  has('€ 45,00'); has('€ 487,50'); has('€ 850,00');
  has('Btw-specificatie'); has('belast (S)'); has('€ 1.027,50'); has('€ 215,78'); has('€ 76,50');
  has('Totaal excl. btw'); has('€ 1.877,50'); has('Totaal incl. btw'); has('Te betalen'); has('€ 2.169,78');
  has('Betaalwijze'); has('overboeking'); has('NL91 ABNA 0417 1643 00'); has('Betalingskenmerk'); has('Betaling binnen 30 dagen');
  has('NLCIUS (SI-UBL 2.0), UBL 2.1 Invoice'); has('XML-bestand'); has('factuur-2026-0142.xml');
  assert.ok(!r.text.includes(r.cfg.ui.mismatch), 'no mismatch note');
  assert.ok(r.text.includes(r.cfg.ui.disclaimer), 'display-only disclaimer');
});

await test('NL: de pagina toont de KOR-factuur met vrijstelling en aanbetaling', async () => {
  const r = await nlRender(UBL_NL_PEPPOL_KOR, 'F-17.xml');
  const has = (s) => assert.ok(r.parts.includes(s), 'missing: ' + s + '\n' + JSON.stringify(r.parts));
  has('vrijgesteld (E)'); has('Vrijgesteld van btw (KOR)'); has('3 uur'); has('Al betaald'); has('−€ 50,00');
  has('Te betalen'); has('€ 130,00'); has('Peppol BIS Billing 3.0, UBL 2.1 Invoice');
});

await test('NL: niet-kloppende bedragen geven een Nederlandse melding', async () => {
  const bad = UBL_NL_NLCIUS.replace('<cbc:PayableAmount currencyID="EUR">2169.78', '<cbc:PayableAmount currencyID="EUR">2196.78');
  const r = await nlRender(bad, 'x.xml');
  assert.ok(r.text.includes('Let op: de bedragen in dit bestand tellen niet precies op') && r.text.includes('BR-CO-16'));
});

// ------------------------------------------------------------------------------------------- example button per page
// The page script runs in a vm with a fake DOM; a click on "example" must open the page's own sample (ui.sample) on the
// Dutch page and the built-in XRechnung SAMPLE on the German, English and French pages.
const VIEWER_SRC = fs.readFileSync(path.join(here, '..', 'einvoice-viewer.js'), 'utf8');
function pageCfg(rel) {
  const h = fs.readFileSync(path.join(here, '..', rel, 'index.html'), 'utf8');
  return /<script type="application\/json" id="ev-cfg">([\s\S]*?)<\/script>/.exec(h)[1];
}
async function clickExample(rel) {
  const ids = {};
  const mk = (id) => { const e = new FakeEl('div'); e.listeners = {}; e.addEventListener = (t, f) => { (e.listeners[t] = e.listeners[t] || []).push(f); };
    e.setAttribute = () => {}; e.classList = { add() {}, remove() {} }; e.contains = () => true; ids[id] = e; return e; };
  ['gen', 'gen-doc', 'ev-msg', 'ev-file', 'ev-drop', 'ev-raw', 'ev-raw-pre', 'ev-side', 'ev-pick', 'ev-example'].forEach(mk);
  const cfg = mk('ev-cfg'); cfg._t = pageCfg(rel).replace(/<\\\//g, '</');
  const document = { getElementById: (id) => ids[id] || null, createElement: (t) => new FakeEl(t), querySelectorAll: () => [] };
  const window = { addEventListener() {}, print() {} };
  vm.runInNewContext(VIEWER_SRC, { document, window, TextEncoder, TextDecoder, console, Uint8Array, Promise });
  ids['ev-example'].listeners.click.forEach((f) => f());
  for (let i = 0; i < 50 && !ids['gen-doc'].children.length; i++) await new Promise((r) => setTimeout(r, 5));
  return { doc: ids['gen-doc'].textContent.replace(/[  ]/g, ' '), raw: ids['ev-raw-pre'].textContent, msg: ids['ev-msg'].textContent,
    cfg: JSON.parse(cfg._t) };
}

await test('NL: the Dutch example is an NLCIUS invoice whose totals add up', async () => {
  const cfg = JSON.parse(pageCfg('nl/ubl-factuur-viewer').replace(/<\\\//g, '</'));
  assert.ok(cfg.ui.sample, 'ui.sample on the Dutch page');
  const r = await V.readEInvoice(enc(cfg.ui.sample));
  const e = r.invoice;
  assert.equal(V.profileName(e.guideline), 'NLCIUS (SI-UBL 2.0)');
  assert.deepEqual(V.checkArithmetic(e), [], 'totals add up');
  assert.deepEqual(V.checkArithmetic(e, 0), [], 'even with zero tax tolerance');
  assert.deepEqual(e.vat.map((v) => v.rate), [21, 9]);
  assert.match(e.seller.vatId, /^NL\d{9}B\d{2}$/);
  assert.match(e.seller.legalId, /^\d{8}$/);
  assert.equal(e.seller.legalScheme, '0106');
  assert.ok(e.paymentTerms && e.iban, 'payment terms and IBAN');
  // IBAN: valid check digits (mod 97), fictional bank code
  const ib = e.iban.slice(4) + e.iban.slice(0, 4);
  assert.equal(BigInt([...ib].map((c) => parseInt(c, 36)).join('')) % 97n, 1n, 'IBAN check digits');
  assert.match(e.iban, /^NL\d{2}TEST/);
  assert.ok(!/\+31|@(?!example\.com)/.test(cfg.ui.sample), 'no real contact data');
  assert.equal(cfg.ui.exampleName, 'voorbeeld-factuur-nlcius.xml');
});

await test('example button: Dutch page opens its own UBL sample', async () => {
  const r = await clickExample('nl/ubl-factuur-viewer');
  assert.equal(r.raw, r.cfg.ui.sample);
  assert.ok(r.doc.includes('Tegelzetbedrijf Voorbeeld') && r.doc.includes('€ 2.169,78') && r.doc.includes('NLCIUS (SI-UBL 2.0)'));
  assert.ok(!r.doc.includes(r.cfg.ui.mismatch), 'no mismatch warning');
  assert.ok(r.msg.includes('voorbeeld-factuur-nlcius.xml'));
});

for (const rel of ['de/e-rechnung-viewer', 'e-invoice-viewer', 'fr/lecteur-factur-x']) {
  await test(`example button: ${rel} still opens the built-in sample`, async () => {
    const r = await clickExample(rel);
    assert.equal(r.cfg.ui.sample, undefined, 'no page sample');
    assert.equal(r.raw, V.SAMPLE);
    assert.ok(r.doc.includes('RE-2026-0042') && r.doc.includes('Muster Fliesen & Bad'));
    assert.ok(r.msg.includes(r.cfg.ui.exampleName));
  });
}

// ------------------------------------------------------------------------------------------- vadné a nepřátelské vstupy

await fast('HTML není faktura', enc('<html><body>nope</body></html>'), 'not_invoice');
await fast('nesmysl <<<<', enc('<<<<'), ['bad_xml', 'not_invoice']);
await fast('binární smetí', new Uint8Array([0, 1, 2, 255, 254]), 'not_invoice');
await fast('prázdný soubor', new Uint8Array(0), 'not_invoice');
await fast('ZUGFeRD 1.0', enc('<rsm:CrossIndustryDocument xmlns:rsm="urn:ferd:CrossIndustryDocument:invoice:1p0"/>'), 'zugferd1');
await fast('neuzavřený prvek', enc(UBL_INVOICE.slice(0, 2000)), 'bad_xml');
await fast('neznámá entita bez DTD', enc(UBL_INVOICE.replace('Danke', '&lol;')), 'bad_xml');

const LAUGHS = '<?xml version="1.0"?>\n<!DOCTYPE lolz [\n <!ENTITY lol "lol">\n' +
  Array.from({ length: 9 }, (_, k) => ` <!ENTITY lol${k + 1} "${('&lol' + (k || '') + ';').repeat(10)}">`).join('\n') +
  '\n]>\n<lolz>&lol9;</lolz>';
await fast('billion laughs (DTD)', enc(LAUGHS), 'dtd', 100);
await fast('externí entita', enc('<?xml version="1.0"?><!DOCTYPE x [<!ENTITY e SYSTEM "file:///etc/passwd">]>' +
  '<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2">&e;</Invoice>'), 'dtd', 100);
await fast('DTD uvnitř faktury', enc(UBL_INVOICE.replace('<ubl:Invoice', '<!DOCTYPE ubl:Invoice SYSTEM "http://example.com/x.dtd">\n<ubl:Invoice')), 'dtd', 100);
await fast('hluboké vnoření', enc('<a>'.repeat(200000) + '</a>'.repeat(200000)), 'bad_xml');
await fast('obrovský odkaz na znak', enc('<Invoice xmlns="ubl">&#99999999999;</Invoice>'), 'bad_xml');

await fast('příliš velký soubor', new Uint8Array(V.MAX_FILE + 1), 'too_large', 500);
await fast('„stream“ bez objektů (40 MB)', enc('%PDF-1.7\n' + 'stream\n'.repeat(5_700_000)), 'no_xml_in_pdf');
await fast('„obj stream“ s krátkými proudy', enc('%PDF-1.7\n' + '1 0 obj <<>> stream\nx\nendstream endobj\n'.repeat(400_000)), 'no_xml_in_pdf');
await fast('dlouhá řada číslic', enc('%PDF-1.7\n' + '1'.repeat(30_000_000) + ' 0 obj stream\n'), 'no_xml_in_pdf');
await fast('„/Type /Filespec“ bez objektů', enc('%PDF-1.7\n' + '/Type /Filespec (factur-x.xml) '.repeat(1_000_000)), 'no_xml_in_pdf');
const tiny = zlib.deflateSync(Buffer.from('<p/>'));
await fast('200 000 malých proudů FlateDecode', new Uint8Array(Buffer.concat([Buffer.from('%PDF-1.7\n'),
  ...Array.from({ length: 200_000 }, (_, k) => Buffer.concat([Buffer.from(`${k + 1} 0 obj <</Filter/FlateDecode/Length ${tiny.length}>>stream\n`),
    tiny, Buffer.from('\nendstream endobj\n')]))])), 'no_xml_in_pdf');
await fast('šifrované PDF', enc('%PDF-1.7\ntrailer << /Encrypt 5 0 R >>\n'), 'encrypted');

// Zip bomba: 64 MB nul zabalených do pár desítek kilobajtů jako vložený soubor.
const bomb = zlib.deflateSync(Buffer.alloc(64 * 1024 * 1024), { level: 9 });
const bombPdf = Buffer.concat([Buffer.from('%PDF-1.7\n7 0 obj\n<</Type/EmbeddedFile/Filter/FlateDecode/Length ' +
  bomb.length + '>>stream\n'), bomb, Buffer.from('\nendstream\nendobj\n')]);
await fast('zip bomba ve vloženém souboru', new Uint8Array(bombPdf), 'no_xml_in_pdf');
await test('rozbalení se zastaví na limitu', async () => {
  assert.equal(await V.inflateLimited(new Uint8Array(bomb), 1024 * 1024), null);
  const small = zlib.deflateSync(Buffer.from('<x/>'));
  assert.equal(Buffer.from(await V.inflateLimited(new Uint8Array(small), 100)).toString(), '<x/>');
});

if (pdfs.length) {
  const whole = fs.readFileSync(path.join(SAMPLES, 'standard-19.facturx.pdf'));
  for (const frac of [0.1, 0.3, 0.5, 0.7, 0.9, 0.99]) {
    await fast(`useknuté PDF (${Math.round(frac * 100)} %)`, new Uint8Array(whole.subarray(0, Math.floor(whole.length * frac))),
      [null, 'no_xml_in_pdf', 'bad_xml', 'not_invoice']);
  }
  // Useknuté uprostřed vloženého XML: buď se přečte, nebo čistá chyba, nikdy pád.
  const xmlOnly = fs.readFileSync(path.join(SAMPLES, 'standard-19.facturx.xml'));
  await fast('useknuté XML', new Uint8Array(xmlOnly.subarray(0, xmlOnly.length >> 1)), 'bad_xml');
}

console.log(`${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
