# E-invoice viewer pages (added 6 December 2026): open a received XRechnung, ZUGFeRD, Factur-X or UBL invoice
# (XML, or PDF with the XML embedded) in the browser and read it as a normal invoice. The tool is
# fixbill/einvoice-viewer.js ('viewer' kind in build.py, own stylesheet fixbill/einvoice-viewer.css); it reads
# the file locally, uploads nothing, and only DISPLAYS the content: it does not validate the invoice against
# EN 16931 or XRechnung. No page may say that the tool or the file is validated, certified or "geprüft".
#
# Search phrases: Google autocomplete, measured 6 December 2026.
#   de-DE  xrechnung viewer kostenlos / online / offline / lokal, xrechnung anzeigen online, xrechnung öffnen,
#          e rechnung öffnen kostenlos / online / mac, e rechnung xml öffnen, e rechnung zugferd öffnen,
#          xml rechnung in pdf umwandeln (kostenlos), xml rechnung lesbar machen, xml rechnung öffnen / viewer /
#          lesen, zugferd viewer online / kostenlos, zugferd xml viewer, xrechnung in pdf umwandeln.
#   fr-FR  factur-x viewer.
#   nl-NL  (client=chrome, hl=nl, gl=nl) "ubl factuur " -> voorbeeld, maken, verplicht, wat is dat, peppol,
#          viewer, exact online, openen, moneybird, lezen; "ubl viewer" -> online, free, offline, ubl invoice viewer,
#          ubl xml viewer, ubl pdf viewer, ubl factuur viewer; "ubl openen" -> ubl bestand openen, ubl factuur
#          openen; "ubl naar pdf" -> omzetten, omzetten naar pdf gratis, ubl pdf viewer; "xml factuur" -> maken,
#          voorbeeld, omzetten naar pdf, lezen, openen, peppol. "e-factuur openen" and "e factuur openen": no
#          suggestions. Built as a tool page without a Dutch language page (texts_lang.NL, TOOL_LANGS).
#
# Legal statements were checked on 6 December 2026 against these sources (read on that day):
#   DE  § 14 Abs. 1 und 2 UStG (gesetze-im-internet.de/ustg_1980/__14.html): e-invoice = structured electronic
#       format; obligation for supplies between domestic businesses, not for supplies exempt under § 4 Nr. 8
#       to 29.
#       § 27 Abs. 38 Nr. 1 bis 3 UStG (gesetze-im-internet.de/ustg_1980/__27.html): paper or other electronic
#       format (with consent) for supplies in 2025 and 2026 until 31 Dec 2026; for supplies in 2027 until
#       31 Dec 2027 only with previous-year total turnover up to 800 000 EUR; EDI until 31 Dec 2027.
#       § 33 UStDV (Kleinbetragsrechnung, total up to 250 EUR) and § 34a UStDV (Kleinunternehmer): may always be
#       sent as a sonstige Rechnung (gesetze-im-internet.de/ustdv_1980/__33.html, __34a.html).
#       BMF, FAQ E-Rechnung (bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html, Stand 30.11.2026):
#       receiving since 1 Jan 2025, an e-mail inbox is enough, Kleinunternehmer must be able to receive; a plain
#       PDF is not an e-invoice; ZUGFeRD from 2.0.1 except MINIMUM and BASIC WL meets the requirements; in hybrid
#       files the XML data prevail where they differ from the picture.
#   FR  impots.gouv.fr, "À partir de quand suis-je concerné par la réforme de la facturation électronique ?"
#       (modified 16/01/2026): all companies receive from 1 Sept 2026; large companies and ETI issue from
#       1 Sept 2026; PME and micro-entreprises from 1 Sept 2027.
#       impots.gouv.fr, "Je découvre la facturation électronique" (modified 26/05/2026): formats UBL, CII and a
#       mixed format (structured data plus image); a plain PDF or an invoice sent by e-mail is no longer
#       compliant; invoices between French businesses go through a plateforme agréée.
#       impots.gouv.fr, "Je passe à la facturation électronique" (modified 01/09/2026): in force since
#       1 Sept 2026.
#   NL  ondernemersplein.overheid.nl (published by RVO), "E-factureren aan de overheid"
#       (/wetten-en-regels/een-e-factuur-versturen-naar-de-overheid/): suppliers of the Rijksoverheid must send an
#       e-invoice; decentralised governments (gemeenten, provincies, waterschappen) sometimes require one; a PDF is
#       not an e-invoice. Same site, wetswijziging "E-factuur verplicht bij transactie tussen ondernemers"
#       (/wetswijzigingen/e-factuur-verplicht-bij-transactie-tussen-ondernemers/): e-invoices for transactions with
#       businesses in other EU countries from 1 July 2030; the cabinet wants them for domestic B2B too, expected
#       from 1 July 2030; it wants to exempt KOR participants; the Dutch rules for domestic transactions are not
#       final. Both read on 6 December 2026.
#   Not verified, therefore left out: retention and archiving rules (GoBD, art. L102 B LPF), penalties, the
#   e-reporting details, the KoSIT viewer, the Belgian rules, whether NLCIUS or Peppol is required for invoices to
#   Dutch public bodies (no official page read today names a format), the Dutch retention period, anything
#   about Austria or Switzerland.
#
# The Fixbill app does NOT create or open e-invoices yet. Each page has exactly one sentence about the app
# (`in_app`: today's wording, wording once the app has it); EINVOICE_IN_APP switches all of them. The app box
# reuses the bullets of an invoice page in the same language; its note (`note`) is switched with the flag too,
# because today's notes say plainly that Fixbill makes PDF invoices, not e-invoices. No FAQ answer mentions the
# app. `body` is trusted HTML; everything else is escaped. No long dashes.
from texts_intent2 import DE_RECHNUNG, EN_INVOICE, FR_FACTURE
from texts_lang import NL_APP

EINVOICE_IN_APP = False  # True once the released app creates or opens e-invoices: switches the app sentence


def viewer(*, base, ui, js, in_app, note, app_h2, faq, locale, **page):
    """An e-invoice viewer page. `ui` holds the strings of the static HTML, `js` the strings the script uses,
    `base` an invoice page in the same language whose app bullets are reused."""
    page['gen'] = dict(kind='viewer', locale=locale, currency='EUR', ui=ui, js=js)
    page['app'] = dict(h2=app_h2, p=in_app[1] if EINVOICE_IN_APP else in_app[0], bullets=base['app']['bullets'],
                       note=note[1] if EINVOICE_IN_APP else note[0])
    page['in_app'] = in_app
    page['faq'] = faq
    page.setdefault('crumb', 'Fixbill')
    page.setdefault('hreflang_group', 'einvoice')
    return page


# ------------------------------------------------------------------------------------------------ German

DE_JS = dict(
    number='Nr.', missing='nicht angegeben', issueDate='Rechnungsdatum', dueDate='Fällig am',
    deliveryDate='Lieferdatum', period='Leistungszeitraum', currency='Währung',
    seller='Verkäufer', buyer='Käufer', vatId='USt-IdNr.', taxNo='Steuernummer', legalId='Registernummer',
    partyId='Kennung', legalInfo='Weitere rechtliche Angaben', contact='Kontakt', phone='Telefon', email='E-Mail',
    eAddress='Elektronische Adresse',
    buyerRef='Käuferreferenz (Leitweg-ID)', orderRef='Bestellnummer', preceding='Bezug auf Rechnung',
    lines='Positionen', pos='Pos.', desc='Bezeichnung', qty='Menge', price='Einzelpreis netto', vat='USt.',
    amount='Betrag netto', lineAllowance='Nachlass auf die Position', lineCharge='Zuschlag auf die Position',
    noLines='Die Datei enthält keine Rechnungspositionen.',
    allowCharge='Nachlässe und Zuschläge', kind='Art', reason='Grund', charge='Zuschlag', allowance='Nachlass',
    vatBreakdown='Umsatzsteuer', category='Kategorie', rate='Satz', basis='Bemessungsgrundlage',
    taxAmount='Steuerbetrag',
    lineTotal='Summe der Positionen', allowanceTotal='Nachlässe', chargeTotal='Zuschläge',
    taxBasis='Gesamtbetrag netto', taxTotal='Umsatzsteuer', taxInCurrency='Umsatzsteuer in {cur}',
    grandTotal='Gesamtbetrag brutto', prepaid='Bereits gezahlt', rounding='Rundung',
    duePayable='Zu zahlender Betrag', dueCredit='Gutschriftsbetrag',
    payment='Zahlung', means='Zahlungsart', meansText='Hinweis zur Zahlung', code='Code', iban='IBAN', bic='BIC',
    accountName='Kontoinhaber', payRef='Verwendungszweck', terms='Zahlungsbedingungen', notes='Bemerkungen',
    mismatch='Hinweis: Die Beträge in dieser Datei ergeben rechnerisch nicht genau die angegebenen Summen. '
             'Angezeigt wird, was in der Datei steht. Fragen Sie im Zweifel beim Rechnungssteller nach.',
    format='Format', container='Datei', fromPdf='PDF mit eingebetteter XML-Datei (ZUGFeRD / Factur-X)',
    fromXml='XML-Datei', spec='Spezifikationskennung (BT-24)', file='Dateiname',
    disclaimer='Angezeigt mit dem E-Rechnung Viewer auf deriverge.com/fixbill. Die Ansicht gibt den Inhalt der '
               'Datei wieder. Die Rechnung wurde dabei nicht auf Normkonformität untersucht.',
    shown='Angezeigt: {name}', reading='Datei wird gelesen …', exampleName='Beispiel-XRechnung.xml',
    errors=dict(
        too_large='Die Datei ist größer als 50 MB. Eine E-Rechnung ist normalerweise viel kleiner.',
        not_invoice='Das ist keine E-Rechnung, die der Viewer lesen kann. Unterstützt werden XRechnung, '
                    'ZUGFeRD und Factur-X (CII) sowie UBL 2.1 als XML-Datei oder als PDF mit eingebetteter XML.',
        no_xml_in_pdf='In diesem PDF steckt keine E-Rechnung. Es ist vermutlich eine normale PDF-Rechnung, die Sie '
                      'mit jedem PDF-Programm öffnen können.',
        encrypted='Dieses PDF ist verschlüsselt. Der Viewer kann die eingebettete Rechnung darin nicht lesen.',
        bad_xml='Die XML-Datei ist beschädigt oder unvollständig und lässt sich nicht lesen.',
        dtd='Die XML-Datei enthält eine DTD oder Entitätsdeklarationen. Aus Sicherheitsgründen öffnet der Viewer '
            'solche Dateien nicht; in E-Rechnungen kommen sie nicht vor.',
        zugferd1='Das ist eine Rechnung im alten Format ZUGFeRD 1.0. Der Viewer liest ZUGFeRD ab Version 2.',
        read_error='Die Datei konnte nicht gelesen werden.'),
    types={'380': 'Rechnung', '381': 'Gutschrift (Rechnungskorrektur)', '384': 'Korrigierte Rechnung',
           '389': 'Gutschrift (Abrechnung durch den Leistungsempfänger)', '326': 'Teilrechnung',
           '386': 'Vorauszahlungsrechnung', '875': 'Abschlagsrechnung (Bauleistung)',
           '876': 'Teilschlussrechnung (Bauleistung)', '877': 'Schlussrechnung (Bauleistung)',
           '261': 'Storno einer Gutschrift', '751': 'Rechnungsinformation für Buchungszwecke'},
    units={'C62': ['Stück', 'Stück'], 'H87': ['Stück', 'Stück'], 'EA': ['Stück', 'Stück'],
           'HUR': ['Stunde', 'Stunden'], 'MIN': ['Minute', 'Minuten'], 'DAY': ['Tag', 'Tage'],
           'WEE': ['Woche', 'Wochen'], 'MON': ['Monat', 'Monate'], 'ANN': ['Jahr', 'Jahre'],
           'MTK': 'm²', 'MTQ': 'm³', 'MTR': 'm', 'KMT': 'km', 'CMT': 'cm', 'MMT': 'mm', 'KGM': 'kg', 'GRM': 'g',
           'TNE': 't', 'LTR': 'l', 'MLT': 'ml', 'KWH': 'kWh', 'LS': 'pauschal', 'SET': ['Satz', 'Sätze'],
           'PR': ['Paar', 'Paar'], 'XPK': ['Packung', 'Packungen'], 'P1': '%'},
    cats={'S': 'steuerpflichtig', 'Z': 'Nullsatz', 'E': 'steuerbefreit',
          'AE': 'Steuerschuldnerschaft des Leistungsempfängers', 'K': 'innergemeinschaftliche Lieferung',
          'G': 'Ausfuhr', 'O': 'nicht steuerbar', 'L': 'IGIC (Kanaren)', 'M': 'IPSI (Ceuta und Melilla)'},
    means_codes={'1': 'nicht festgelegt', '10': 'Bargeld', '20': 'Scheck', '30': 'Überweisung',
                 '42': 'Zahlung auf ein Bankkonto', '48': 'Bankkarte', '49': 'Lastschrift', '57': 'Dauerauftrag',
                 '58': 'SEPA-Überweisung', '59': 'SEPA-Lastschrift', '97': 'Verrechnung'},
)

DE_VIEWER = viewer(
    id='de-e-rechnung-viewer', lang='de', html_lang='de', path='de/e-rechnung-viewer/', locale='de-DE',
    phrase='XRechnung Viewer kostenlos',
    title='E-Rechnung Viewer kostenlos: XRechnung und ZUGFeRD online öffnen',
    desc='XRechnung, ZUGFeRD und Factur-X kostenlos öffnen: XML- oder PDF-Datei hineinziehen, die E-Rechnung '
         'lesen und als PDF speichern. Ohne Upload, die Datei bleibt auf Ihrem Gerät.',
    h1='E-Rechnung Viewer: XRechnung und ZUGFeRD kostenlos öffnen',
    lede='Sie haben eine Rechnung als XML-Datei bekommen und sehen nur Code? Ziehen Sie die Datei hierher. Der '
         'Viewer zeigt XRechnung, ZUGFeRD und Factur-X als lesbare Rechnung, die Sie drucken oder als PDF speichern '
         'können. Die Datei wird nicht hochgeladen, alles passiert in Ihrem Browser.',
    jump='E-Rechnung öffnen',
    card='E-Rechnung Viewer', card_text='XRechnung und ZUGFeRD lesbar machen, drucken oder als PDF speichern. '
                                        'Ohne Upload.',
    base=DE_RECHNUNG,
    ui=dict(drop_h='E-Rechnung hierher ziehen', drop_p='XML-Datei (XRechnung, UBL) oder PDF mit eingebetteter '
                                                       'Rechnung (ZUGFeRD, Factur-X), höchstens 50 MB.',
            pick='Datei auswählen', example='Beispiel ansehen', print='Drucken oder als PDF speichern',
            preview='Lesbare Ansicht der E-Rechnung', raw='XML-Quelltext anzeigen',
            privacy='Die Datei wird nur in Ihrem Browser gelesen. Sie wird weder hochgeladen noch gespeichert. Der '
                    'Viewer zeigt den Inhalt an und untersucht nicht, ob die Rechnung den Vorgaben entspricht.',
            noscript='Der Viewer braucht JavaScript. Ohne JavaScript können Sie die XML-Datei nur als Text in einem '
                     'Editor öffnen.'),
    js=DE_JS,
    in_app=('Angebote und Rechnungen schreiben Sie mit der App Fixbill direkt auf dem Handy:',
            'Mit der App Fixbill schreiben Sie Angebote und Rechnungen auf dem Handy und öffnen auch E-Rechnungen '
            'unterwegs:'),
    note=(DE_RECHNUNG['app']['note'], 'Kostenlos für 5 Dokumente pro Monat. Ihre Daten bleiben auf dem Handy.'),
    app_h2='Angebot und Rechnung direkt vom Handy',
    body='''
<h2>So öffnen Sie eine E-Rechnung</h2>
<ol>
<li>Speichern Sie den Anhang aus der E-Mail: eine Datei mit der Endung .xml oder ein PDF.</li>
<li>Ziehen Sie die Datei auf das Feld oben oder tippen Sie auf „Datei auswählen“. Das geht am Computer, auf dem Mac, auf dem iPhone und auf Android.</li>
<li>Lesen Sie die Rechnung: Verkäufer, Käufer, Positionen, Umsatzsteuer, Summen und Bankverbindung stehen dort, wo Sie sie von einer Papierrechnung kennen.</li>
<li>Mit „Drucken oder als PDF speichern“ und der Option „Als PDF speichern“ im Druckdialog machen Sie aus der XML-Rechnung ein PDF für die Ablage oder die Freigabe im Büro.</li>
</ol>
<p>Ist die Seite einmal geladen, funktioniert der Viewer auch ohne Internetverbindung. Die Datei verlässt Ihr Gerät nicht.</p>

<h2>Was der Viewer anzeigt</h2>
<ul>
<li>Art und Nummer des Dokuments: Rechnung, Gutschrift, Teil- oder Schlussrechnung,</li>
<li>Rechnungsdatum, Fälligkeit, Lieferdatum oder Leistungszeitraum,</li>
<li>Verkäufer und Käufer mit Anschrift, USt-IdNr., Steuernummer und Kontakt,</li>
<li>die Käuferreferenz, bei Rechnungen an Behörden die Leitweg-ID, und die Bestellnummer,</li>
<li>alle Positionen mit Menge, Einheit, Einzelpreis und Steuersatz, Nachlässe und Zuschläge,</li>
<li>die Umsatzsteuer nach Steuersätzen, Netto- und Bruttosumme, Anzahlungen und den Zahlbetrag,</li>
<li>Zahlungsbedingungen, IBAN und BIC, bei Gutschriften die Nummer der ursprünglichen Rechnung,</li>
<li>das Format (zum Beispiel XRechnung 3.0 oder ZUGFeRD EN 16931) und auf Wunsch den XML-Quelltext.</li>
</ul>
<p>Einheiten wie C62, HUR oder MTK und Steuerkategorien wie AE erscheinen als Wörter: Stück, Stunden, m², Steuerschuldnerschaft des Leistungsempfängers.</p>

<h2>Was der Viewer nicht tut</h2>
<p>Der Viewer zeigt an, was in der Datei steht. Er untersucht nicht, ob die Rechnung der Norm EN 16931 oder den Regeln der XRechnung entspricht, und er sagt nichts darüber, ob die Rechnung inhaltlich stimmt. Passen die Beträge rechnerisch nicht zu den angegebenen Summen, sehen Sie einen sachlichen Hinweis. Ob Sie eine Rechnung bezahlen und wie Sie sie verbuchen, entscheiden Sie oder Ihre Buchhaltung.</p>

<h2>XRechnung, ZUGFeRD, Factur-X: was ist der Unterschied?</h2>
<p>Eine <strong>XRechnung</strong> ist eine reine XML-Datei ohne Bild. Ohne Viewer sieht man darin nur Code. Es gibt sie in zwei Schreibweisen, CII und UBL; der Viewer liest beide.</p>
<p><strong>ZUGFeRD</strong> und das französische <strong>Factur-X</strong> sind PDF-Dateien, in die die Rechnungsdaten als XML-Datei eingebettet sind. Das PDF können Sie mit jedem PDF-Programm ansehen, die eingebettete XML zeigt dieser Viewer. Weichen die XML-Daten vom Bild ab, sind nach Auskunft des Bundesfinanzministeriums die XML-Daten maßgeblich. Ein Vergleich lohnt sich also.</p>
<p>Eine gewöhnliche PDF-Rechnung ohne eingebettete XML ist keine E-Rechnung.</p>

<h2>Seit wann gilt die E-Rechnungspflicht?</h2>
<ul>
<li>Seit dem 1. Januar 2025 müssen Unternehmen in Deutschland E-Rechnungen empfangen können. Dafür genügt ein E-Mail-Postfach. Das gilt auch für Kleinunternehmer.</li>
<li>Die Pflicht betrifft Leistungen zwischen Unternehmern, die beide im Inland ansässig sind. Rechnungen an Privatkunden sind nicht betroffen (§ 14 Abs. 2 UStG).</li>
<li>Für Umsätze in den Jahren 2025 und 2026 dürfen Rechnungen bis zum 31. Dezember 2026 noch auf Papier oder, mit Zustimmung des Empfängers, in einem anderen elektronischen Format ausgestellt werden (§ 27 Abs. 38 Nr. 1 UStG).</li>
<li>Für Umsätze im Jahr 2027 gilt das bis Ende 2027 nur noch, wenn der Gesamtumsatz des Rechnungsstellers im Vorjahr höchstens 800 000 Euro betragen hat (§ 27 Abs. 38 Nr. 2 UStG). Wer mehr Umsatz hatte, stellt also ab dem 1. Januar 2027 E-Rechnungen aus, alle anderen spätestens ab dem 1. Januar 2028.</li>
<li>Kleinbetragsrechnungen bis 250 Euro (§ 33 UStDV) und Rechnungen von Kleinunternehmern (§ 34a UStDV) dürfen immer als sonstige Rechnung übermittelt werden, also auch auf Papier oder als PDF.</li>
</ul>
<p>Eine eigene XRechnung erstellen Sie kostenlos mit <a href="/fixbill/de/xrechnung-erstellen/">XRechnung erstellen</a>. Eigene Rechnungen als PDF erstellen Sie mit der <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage für Kleinunternehmer</a>.</p>
''',
    fine='Der Viewer gibt den Inhalt einer E-Rechnung lesbar wieder. Er untersucht die Rechnung nicht auf Richtigkeit '
         'oder Normkonformität und ist keine Steuerberatung. Rechtsstand: Dezember 2026. Im Zweifel fragen Sie Ihren '
         'Steuerberater.',
    faq=[
        ('Wird meine Rechnung hochgeladen?',
         'Nein. Die Datei wird in Ihrem Browser gelesen und angezeigt. Sie wird nicht an deriverge oder an andere '
         'gesendet und nirgends gespeichert. Ist die Seite einmal geladen, funktioniert der Viewer auch offline.'),
        ('Wie wandle ich eine XRechnung in ein PDF um?',
         'Öffnen Sie die XML-Datei hier, tippen Sie auf „Drucken oder als PDF speichern“ und wählen Sie im '
         'Druckdialog „Als PDF speichern“. Gedruckt wird nur die Rechnung. Das PDF ist eine lesbare Kopie, keine '
         'E-Rechnung: Heben Sie die XML-Datei selbst ebenfalls auf.'),
        ('Prüft der Viewer, ob die E-Rechnung gültig ist?',
         'Nein. Der Viewer zeigt den Inhalt an. Ob die Datei der Norm EN 16931 oder den Regeln der XRechnung '
         'entspricht, untersucht er nicht. Er weist nur darauf hin, wenn die Beträge rechnerisch nicht zu den '
         'angegebenen Summen passen.'),
        ('Welche Formate kann ich öffnen?',
         'XRechnung in beiden Schreibweisen (CII und UBL), ZUGFeRD ab Version 2 und Factur-X als XML-Datei oder als '
         'PDF mit eingebetteter XML sowie UBL-Rechnungen und -Gutschriften, wie sie zum Beispiel über Peppol '
         'verschickt werden. Das alte ZUGFeRD 1.0 wird nicht unterstützt.'),
        ('Funktioniert der Viewer auf dem Mac und auf dem Handy?',
         'Ja, in aktuellen Versionen von Safari, Chrome, Firefox und Edge, auf Windows, Mac, iPhone, iPad und '
         'Android. Sie müssen nichts installieren.'),
        ('Muss ich E-Rechnungen schon empfangen können?',
         'Ja. Seit dem 1. Januar 2025 müssen Unternehmen in Deutschland E-Rechnungen empfangen können, auch '
         'Kleinunternehmer. Nach Auskunft des Bundesfinanzministeriums genügt dafür ein E-Mail-Postfach.'),
    ],
)

# ------------------------------------------------------------------------------------------------ English

EN_JS = dict(
    number='No.', missing='not given', pct='{n}%', issueDate='Invoice date', dueDate='Due date', deliveryDate='Delivery date',
    period='Billing period', currency='Currency',
    seller='Seller', buyer='Buyer', vatId='VAT ID', taxNo='Tax number', legalId='Company registration',
    partyId='Identifier', legalInfo='Additional legal information', contact='Contact', phone='Phone',
    email='E-mail', eAddress='Electronic address',
    buyerRef='Buyer reference', orderRef='Purchase order', preceding='Refers to invoice',
    lines='Invoice lines', pos='#', desc='Description', qty='Quantity', price='Unit price (net)', vat='VAT',
    amount='Net amount', lineAllowance='Line discount', lineCharge='Line charge',
    noLines='The file contains no invoice lines.',
    allowCharge='Discounts and charges', kind='Type', reason='Reason', charge='Charge', allowance='Discount',
    vatBreakdown='VAT breakdown', category='Category', rate='Rate', basis='Taxable amount', taxAmount='VAT amount',
    lineTotal='Sum of lines', allowanceTotal='Discounts', chargeTotal='Charges', taxBasis='Total net',
    taxTotal='VAT', taxInCurrency='VAT in {cur}', grandTotal='Total incl. VAT', prepaid='Already paid',
    rounding='Rounding', duePayable='Amount due', dueCredit='Credit amount',
    payment='Payment', means='Payment method', meansText='Payment note', code='Code', iban='IBAN', bic='BIC',
    accountName='Account holder', payRef='Payment reference', terms='Payment terms', notes='Notes',
    mismatch='Note: the amounts in this file do not add up exactly to the totals it states. What you see is what '
             'the file contains. If in doubt, ask the sender.',
    format='Format', container='File', fromPdf='PDF with embedded XML (ZUGFeRD / Factur-X)', fromXml='XML file',
    spec='Specification identifier (BT-24)', file='File name',
    disclaimer='Shown with the e-invoice viewer at deriverge.com/fixbill. This view reproduces the content of the '
               'file. The invoice has not been checked for compliance with any standard.',
    shown='Showing {name}', reading='Reading the file …', exampleName='example-xrechnung.xml',
    errors=dict(
        too_large='The file is larger than 50 MB. An e-invoice is usually much smaller.',
        not_invoice='This is not an e-invoice the viewer can read. It reads XRechnung, ZUGFeRD and Factur-X (CII) '
                    'and UBL 2.1, as an XML file or as a PDF with the XML embedded.',
        no_xml_in_pdf='There is no e-invoice inside this PDF. It is probably an ordinary PDF invoice that any PDF '
                      'reader can open.',
        encrypted='This PDF is encrypted, so the viewer cannot read the invoice embedded in it.',
        bad_xml='The XML file is damaged or incomplete and cannot be read.',
        dtd='The XML file contains a DTD or entity declarations. For safety the viewer does not open such files; '
            'e-invoices never contain them.',
        zugferd1='This invoice uses the old ZUGFeRD 1.0 format. The viewer reads ZUGFeRD 2 and later.',
        read_error='The file could not be read.'),
    types={'380': 'Invoice', '381': 'Credit note', '384': 'Corrected invoice', '389': 'Self-billed invoice',
           '326': 'Partial invoice', '386': 'Prepayment invoice', '875': 'Partial construction invoice',
           '876': 'Partial final construction invoice', '877': 'Final construction invoice',
           '261': 'Self-billed credit note', '751': 'Invoice information for accounting purposes'},
    units={'C62': ['piece', 'pieces'], 'H87': ['piece', 'pieces'], 'EA': ['each', 'each'],
           'HUR': ['hour', 'hours'], 'MIN': ['minute', 'minutes'], 'DAY': ['day', 'days'],
           'WEE': ['week', 'weeks'], 'MON': ['month', 'months'], 'ANN': ['year', 'years'],
           'MTK': 'm²', 'MTQ': 'm³', 'MTR': 'm', 'KMT': 'km', 'CMT': 'cm', 'MMT': 'mm', 'KGM': 'kg', 'GRM': 'g',
           'TNE': 't', 'LTR': 'l', 'MLT': 'ml', 'KWH': 'kWh', 'LS': 'lump sum', 'SET': ['set', 'sets'],
           'PR': ['pair', 'pairs'], 'XPK': ['pack', 'packs'], 'P1': '%'},
    cats={'S': 'taxable', 'Z': 'zero rated', 'E': 'exempt', 'AE': 'reverse charge',
          'K': 'intra-community supply', 'G': 'export outside the EU', 'O': 'outside the scope of VAT',
          'L': 'IGIC (Canary Islands)', 'M': 'IPSI (Ceuta and Melilla)'},
    means_codes={'1': 'not specified', '10': 'cash', '20': 'cheque', '30': 'credit transfer',
                 '42': 'payment to bank account', '48': 'bank card', '49': 'direct debit', '57': 'standing order',
                 '58': 'SEPA credit transfer', '59': 'SEPA direct debit', '97': 'clearing between partners'},
)

EN_VIEWER = viewer(
    id='en-e-invoice-viewer', lang='en', html_lang='en', path='e-invoice-viewer/', locale='en-GB',
    phrase='e-invoice viewer', x_default=True,
    title='E-Invoice Viewer: Open XRechnung, ZUGFeRD, Factur-X and UBL Files Free',
    desc='Open an e-invoice in your browser: drop an XRechnung, ZUGFeRD, Factur-X or UBL file (XML or PDF), read '
         'it as a normal invoice and save it as a PDF. Nothing is uploaded.',
    h1='E-invoice viewer for XRechnung, ZUGFeRD, Factur-X and UBL',
    lede='Got an invoice as an XML file and all you see is code? Drop the file here. The viewer turns XRechnung, '
         'ZUGFeRD, Factur-X and UBL invoices into a readable invoice you can print or save as a PDF. The file is not '
         'uploaded: everything happens in your browser.',
    jump='Open an e-invoice',
    card='E-invoice viewer', card_text='Read XRechnung, ZUGFeRD, Factur-X and UBL invoices, print them or save a '
                                       'PDF. Nothing is uploaded.',
    base=EN_INVOICE,
    ui=dict(drop_h='Drop your e-invoice here', drop_p='An XML file (XRechnung, UBL, Peppol) or a PDF with the invoice '
                                                     'embedded (ZUGFeRD, Factur-X), up to 50 MB.',
            pick='Choose a file', example='See an example', print='Print or save as PDF',
            preview='Readable view of the e-invoice', raw='Show the XML source',
            privacy='The file is read in your browser only. It is not uploaded or stored anywhere. The viewer shows '
                    'the content; it does not check whether the invoice meets any standard.',
            noscript='The viewer needs JavaScript. Without it you can only open the XML file as text in an editor.'),
    js=EN_JS,
    in_app=('Fixbill is an app for writing your own estimates and invoices on your phone:',
            'With the Fixbill app you write estimates and invoices on your phone and open e-invoices on the go:'),
    note=(EN_INVOICE['app']['note'], EN_INVOICE['app']['note']),
    app_h2='Estimates and invoices from your phone',
    body='''
<h2>How to open an e-invoice</h2>
<ol>
<li>Save the attachment from the e-mail: a file ending in .xml, or a PDF.</li>
<li>Drop the file on the box above or tap “Choose a file”. This works on Windows, Mac, iPhone and Android.</li>
<li>Read the invoice: seller, buyer, lines, VAT, totals and bank details appear where you would expect them on a paper invoice.</li>
<li>To keep a readable copy, tap “Print or save as PDF” and pick “Save as PDF” in the print dialog.</li>
</ol>
<p>Once the page has loaded, the viewer also works offline. Your file never leaves your device.</p>

<h2>What the viewer shows</h2>
<ul>
<li>document type and number: invoice, credit note, partial or final invoice,</li>
<li>invoice date, due date, delivery date or billing period,</li>
<li>seller and buyer with address, VAT ID, tax number and contact details,</li>
<li>the buyer reference (the Leitweg-ID on invoices to German public bodies) and the purchase order number,</li>
<li>every line with quantity, unit, unit price and VAT rate, plus discounts and charges,</li>
<li>the VAT breakdown by rate, net and gross totals, prepayments and the amount due,</li>
<li>payment terms, IBAN and BIC, and for credit notes the number of the original invoice,</li>
<li>the format (for example XRechnung 3.0, Factur-X EN 16931 or Peppol BIS Billing 3.0) and, if you want, the raw XML.</li>
</ul>
<p>Unit codes such as C62, HUR or MTK and VAT categories such as AE are shown as words: pieces, hours, m², reverse charge.</p>

<h2>What the viewer does not do</h2>
<p>The viewer shows what is in the file. It does not check whether the invoice meets EN 16931, XRechnung or Peppol rules, and it cannot tell you whether the invoice is correct. If the amounts do not add up to the totals stated in the file, you see a neutral note. Whether to pay and how to book the invoice is up to you or your accountant.</p>

<h2>XRechnung, ZUGFeRD, Factur-X and UBL</h2>
<p><strong>XRechnung</strong> is the German e-invoice: a pure XML file with no picture, written in one of two syntaxes, CII or UBL. <strong>ZUGFeRD</strong> (Germany) and <strong>Factur-X</strong> (France) are PDF files with the invoice data embedded as XML: any PDF reader shows the picture, this viewer shows the data. <strong>UBL</strong> invoices are common in the Netherlands, Belgium and the Nordic countries and on the Peppol network. A plain PDF invoice with no XML inside is not an e-invoice.</p>

<h2>Where e-invoices are already required</h2>
<ul>
<li>Germany: since 1 January 2025 every business must be able to receive e-invoices from other domestic businesses. Issuing them becomes mandatory step by step, from 1 January 2027 for businesses with more than 800,000 euros of turnover in the previous year, and from 1 January 2028 for the rest. Small-amount invoices up to 250 euros and invoices from businesses under the small business scheme (Kleinunternehmer) are exempt from issuing.</li>
<li>France: since 1 September 2026 every business must be able to receive e-invoices, and large and mid-sized companies must issue them. Small businesses and micro-enterprises follow on 1 September 2027.</li>
</ul>
<p>To write your own invoice as a PDF, use the <a href="/fixbill/invoice-template/">free invoice template</a>.</p>
''',
    fine='The viewer displays the content of an e-invoice. It does not check the invoice for accuracy or compliance and '
         'is not tax advice. Last checked December 2026. When in doubt, ask your accountant.',
    faq=[
        ('Is my invoice uploaded?',
         'No. The file is read and displayed in your browser. It is not sent to deriverge or anyone else and is not '
         'stored anywhere. Once the page has loaded, the viewer works offline too.'),
        ('How do I turn an XML invoice into a PDF?',
         'Open the XML file here, tap “Print or save as PDF” and choose “Save as PDF” in the print dialog. Only the '
         'invoice is printed. The PDF is a readable copy, not an e-invoice, so keep the XML file as well.'),
        ('Does the viewer check whether the e-invoice is valid?',
         'No. It shows the content and does not check whether the file meets EN 16931, XRechnung or Peppol rules. '
         'It only tells you when the amounts do not add up to the totals stated in the file.'),
        ('Which formats can I open?',
         'XRechnung in both syntaxes (CII and UBL), ZUGFeRD 2 and later, and Factur-X, as an XML file or as a PDF '
         'with the XML embedded, plus UBL 2.1 invoices and credit notes such as those sent over Peppol. The old '
         'ZUGFeRD 1.0 format is not supported.'),
        ('Does it work on a Mac and on my phone?',
         'Yes, in current versions of Safari, Chrome, Firefox and Edge on Windows, Mac, iPhone, iPad and Android. '
         'There is nothing to install.'),
    ],
)

# ------------------------------------------------------------------------------------------------ French

FR_JS = dict(
    number='N°', missing='non indiqué', sep=' : ', issueDate='Date de facture', dueDate="Date d'échéance",
    deliveryDate='Date de livraison', period='Période de facturation', currency='Devise',
    seller='Vendeur', buyer='Acheteur', vatId='N° de TVA', taxNo='Numéro fiscal', legalId='SIREN / immatriculation',
    partyId='Identifiant', legalInfo='Autres mentions légales', contact='Contact', phone='Téléphone',
    email='E-mail', eAddress='Adresse électronique',
    buyerRef="Référence de l'acheteur", orderRef='Bon de commande', preceding='Facture concernée',
    lines='Lignes de la facture', pos='N°', desc='Désignation', qty='Quantité', price='Prix unitaire HT',
    vat='TVA', amount='Montant HT', lineAllowance='Remise sur la ligne', lineCharge='Majoration sur la ligne',
    noLines='Le fichier ne contient aucune ligne de facture.',
    allowCharge='Remises et majorations', kind='Type', reason='Motif', charge='Majoration', allowance='Remise',
    vatBreakdown='Détail de la TVA', category='Catégorie', rate='Taux', basis='Base HT', taxAmount='Montant de TVA',
    lineTotal='Total des lignes HT', allowanceTotal='Remises', chargeTotal='Majorations', taxBasis='Total HT',
    taxTotal='TVA', taxInCurrency='TVA en {cur}', grandTotal='Total TTC', prepaid='Déjà payé', rounding='Arrondi',
    duePayable='Net à payer', dueCredit="Montant de l'avoir",
    payment='Paiement', means='Moyen de paiement', meansText='Information de paiement', code='Code', iban='IBAN',
    bic='BIC', accountName='Titulaire du compte', payRef='Référence du paiement', terms='Conditions de paiement',
    notes='Remarques',
    mismatch='Remarque : les montants de ce fichier ne donnent pas exactement les totaux indiqués. Vous voyez ce que '
             "contient le fichier. En cas de doute, adressez-vous à l'émetteur de la facture.",
    format='Format', container='Fichier', fromPdf='PDF avec fichier XML intégré (Factur-X / ZUGFeRD)',
    fromXml='Fichier XML', spec='Identifiant de spécification (BT-24)', file='Nom du fichier',
    disclaimer='Affiché avec le lecteur de factures électroniques de deriverge.com/fixbill. Cet affichage reprend le '
               "contenu du fichier. La conformité de la facture aux normes n'a pas été contrôlée.",
    shown='Affiché : {name}', reading='Lecture du fichier…', exampleName='exemple-xrechnung.xml',
    errors=dict(
        too_large='Le fichier dépasse 50 Mo. Une facture électronique est en général bien plus petite.',
        not_invoice="Ce fichier n'est pas une facture électronique que le lecteur sait lire. Il lit Factur-X, "
                    'ZUGFeRD et XRechnung (CII) ainsi que UBL 2.1, en fichier XML ou en PDF avec le XML intégré.',
        no_xml_in_pdf="Ce PDF ne contient pas de facture électronique. C'est sans doute une facture PDF ordinaire, "
                      "lisible avec n'importe quel lecteur PDF.",
        encrypted='Ce PDF est chiffré : le lecteur ne peut pas lire la facture qui y est intégrée.',
        bad_xml='Le fichier XML est endommagé ou incomplet et ne peut pas être lu.',
        dtd="Le fichier XML contient une DTD ou des déclarations d'entités. Par sécurité, le lecteur n'ouvre pas ces "
            "fichiers ; une facture électronique n'en contient jamais.",
        zugferd1="Cette facture est au format ancien ZUGFeRD 1.0. Le lecteur lit ZUGFeRD à partir de la version 2.",
        read_error="Le fichier n'a pas pu être lu."),
    types={'380': 'Facture', '381': 'Avoir', '384': 'Facture rectificative', '389': 'Autofacture',
           '326': 'Facture partielle', '386': "Facture d'acompte", '875': 'Situation de travaux',
           '876': 'Situation de travaux partielle finale', '877': 'Décompte final de travaux',
           '261': "Avoir d'autofacturation", '751': 'Information de facture pour la comptabilité'},
    units={'C62': ['pièce', 'pièces'], 'H87': ['pièce', 'pièces'], 'EA': ['unité', 'unités'],
           'HUR': ['heure', 'heures'], 'MIN': ['minute', 'minutes'], 'DAY': ['jour', 'jours'],
           'WEE': ['semaine', 'semaines'], 'MON': ['mois', 'mois'], 'ANN': ['an', 'ans'],
           'MTK': 'm²', 'MTQ': 'm³', 'MTR': 'm', 'KMT': 'km', 'CMT': 'cm', 'MMT': 'mm', 'KGM': 'kg', 'GRM': 'g',
           'TNE': 't', 'LTR': 'l', 'MLT': 'ml', 'KWH': 'kWh', 'LS': 'forfait', 'SET': ['lot', 'lots'],
           'PR': ['paire', 'paires'], 'XPK': ['paquet', 'paquets'], 'P1': '%'},
    cats={'S': 'soumis à la TVA', 'Z': 'taux zéro', 'E': 'exonéré', 'AE': 'autoliquidation',
          'K': 'livraison intracommunautaire', 'G': "exportation hors de l'UE", 'O': 'hors champ de la TVA',
          'L': 'IGIC (Canaries)', 'M': 'IPSI (Ceuta et Melilla)'},
    means_codes={'1': 'non précisé', '10': 'espèces', '20': 'chèque', '30': 'virement', '42': 'paiement sur compte bancaire',
                 '48': 'carte bancaire', '49': 'prélèvement', '57': 'virement permanent', '58': 'virement SEPA',
                 '59': 'prélèvement SEPA', '97': 'compensation'},
)

FR_VIEWER = viewer(
    id='fr-lecteur-factur-x', lang='fr', html_lang='fr', path='fr/lecteur-factur-x/', locale='fr-FR',
    phrase='factur-x viewer',
    title='Lecteur Factur-X gratuit : lire une facture électronique en ligne',
    desc='Ouvrez une facture Factur-X, UBL ou CII dans votre navigateur : déposez le fichier XML ou PDF, lisez la '
         'facture et enregistrez-la en PDF. Rien n\'est envoyé, le fichier reste sur votre appareil.',
    h1='Lecteur Factur-X : ouvrir une facture électronique gratuitement',
    lede='Vous avez reçu une facture en XML et vous ne voyez que du code ? Déposez le fichier ici. Le lecteur affiche '
         'les factures Factur-X, UBL, CII, ZUGFeRD et XRechnung sous forme de facture lisible, à imprimer ou à '
         "enregistrer en PDF. Le fichier n'est pas envoyé : tout se passe dans votre navigateur.",
    jump='Ouvrir une facture électronique',
    card='Lecteur Factur-X', card_text='Lire une facture électronique Factur-X ou UBL, l\'imprimer ou l\'enregistrer '
                                       'en PDF. Rien n\'est envoyé.',
    base=FR_FACTURE,
    ui=dict(drop_h='Déposez votre facture électronique ici',
            drop_p='Un fichier XML (UBL, CII) ou un PDF avec la facture intégrée (Factur-X, ZUGFeRD), 50 Mo au '
                   'maximum.',
            pick='Choisir un fichier', example="Voir un exemple", print='Imprimer ou enregistrer en PDF',
            preview='Affichage lisible de la facture électronique', raw='Afficher le code XML',
            privacy="Le fichier est lu uniquement dans votre navigateur. Il n'est ni envoyé ni enregistré. Le lecteur "
                    "affiche le contenu ; il ne contrôle pas la conformité de la facture.",
            noscript="Le lecteur a besoin de JavaScript. Sans JavaScript, vous ne pouvez ouvrir le fichier XML que "
                     "comme texte dans un éditeur."),
    js=FR_JS,
    in_app=('Avec l\'application Fixbill, vous faites vos devis et vos factures directement sur votre téléphone :',
            'Avec l\'application Fixbill, vous faites vos devis et vos factures sur votre téléphone et vous ouvrez '
            'aussi les factures électroniques :'),
    note=(FR_FACTURE['app']['note'], 'Gratuit pour 5 documents par mois. Vos données restent sur votre téléphone.'),
    app_h2='Devis et factures depuis votre téléphone',
    body='''
<h2>Comment ouvrir une facture électronique</h2>
<ol>
<li>Enregistrez la pièce jointe de l'e-mail ou le fichier téléchargé depuis votre plateforme : un fichier .xml ou un PDF.</li>
<li>Déposez le fichier dans le cadre ci-dessus ou touchez « Choisir un fichier ». Cela fonctionne sur Windows, Mac, iPhone et Android.</li>
<li>Lisez la facture : vendeur, acheteur, lignes, TVA, totaux et coordonnées bancaires sont à leur place habituelle.</li>
<li>Pour garder une copie lisible, touchez « Imprimer ou enregistrer en PDF » puis choisissez « Enregistrer au format PDF » dans la fenêtre d'impression.</li>
</ol>
<p>Une fois la page chargée, le lecteur fonctionne aussi hors connexion. Votre fichier ne quitte pas votre appareil.</p>

<h2>Ce que le lecteur affiche</h2>
<ul>
<li>le type et le numéro du document : facture, avoir, facture d'acompte, situation de travaux,</li>
<li>la date de facture, l'échéance, la date de livraison ou la période facturée,</li>
<li>le vendeur et l'acheteur avec adresse, numéro de TVA, SIREN et contact,</li>
<li>la référence de l'acheteur et le numéro de bon de commande,</li>
<li>chaque ligne avec quantité, unité, prix unitaire et taux de TVA, ainsi que les remises et majorations,</li>
<li>le détail de la TVA par taux, les totaux HT et TTC, les acomptes et le net à payer,</li>
<li>les conditions de paiement, l'IBAN et le BIC, et pour un avoir le numéro de la facture d'origine,</li>
<li>le format (par exemple Factur-X EN 16931 ou XRechnung 3.0) et, si vous le souhaitez, le code XML.</li>
</ul>
<p>Les codes d'unité comme C62, HUR ou MTK et les catégories de TVA comme AE s'affichent en clair : pièces, heures, m², autoliquidation.</p>

<h2>Ce que le lecteur ne fait pas</h2>
<p>Le lecteur affiche ce que contient le fichier. Il ne contrôle pas la conformité de la facture à la norme EN 16931 ni aux règles de la réforme, et il ne dit pas si la facture est juste. Si les montants ne correspondent pas aux totaux indiqués, une remarque neutre s'affiche. Payer la facture et la comptabiliser reste votre décision ou celle de votre comptable.</p>

<h2>Factur-X, UBL, CII : quelle différence ?</h2>
<p><strong>Factur-X</strong> est un PDF dans lequel les données de la facture sont intégrées en XML : n'importe quel lecteur PDF affiche l'image, ce lecteur affiche les données. C'est l'équivalent français de ZUGFeRD. <strong>UBL</strong> et <strong>CII</strong> sont des fichiers XML purs, sans image. Ce sont, avec le format mixte, les formats cités par l'administration fiscale pour la réforme. Une facture PDF ordinaire ou un document envoyé par e-mail ne sera plus conforme.</p>

<h2>Le calendrier de la réforme</h2>
<ul>
<li>Depuis le 1er septembre 2026, toutes les entreprises, quelle que soit leur taille, doivent pouvoir recevoir des factures électroniques.</li>
<li>Depuis la même date, les grandes entreprises et les entreprises de taille intermédiaire (ETI) doivent en émettre.</li>
<li>Les PME et les micro-entreprises doivent en émettre à partir du 1er septembre 2027.</li>
<li>Les factures entre entreprises établies en France passent par une plateforme agréée.</li>
</ul>
<p>Pour faire vos propres factures en PDF, utilisez le <a href="/fixbill/fr/facture-auto-entrepreneur/">modèle de facture auto-entrepreneur</a>.</p>
''',
    fine="Le lecteur affiche le contenu d'une facture électronique. Il ne contrôle ni son exactitude ni sa conformité "
         "et ne constitue pas un conseil fiscal. État au mois de décembre 2026. En cas de doute, renseignez-vous "
         "auprès de votre comptable ou sur impots.gouv.fr.",
    faq=[
        ('Ma facture est-elle envoyée sur internet ?',
         "Non. Le fichier est lu et affiché dans votre navigateur. Il n'est envoyé ni à deriverge ni à personne "
         "d'autre et n'est enregistré nulle part. Une fois la page chargée, le lecteur fonctionne aussi hors "
         "connexion."),
        ('Comment transformer une facture XML en PDF ?',
         "Ouvrez le fichier XML ici, touchez « Imprimer ou enregistrer en PDF » et choisissez « Enregistrer au "
         "format PDF » dans la fenêtre d'impression. Seule la facture est imprimée. Ce PDF est une copie lisible, pas "
         "une facture électronique : conservez aussi le fichier XML."),
        ('Le lecteur vérifie-t-il que la facture électronique est conforme ?',
         "Non. Il affiche le contenu et ne contrôle pas la conformité du fichier à la norme EN 16931. Il signale "
         "seulement les montants qui ne correspondent pas aux totaux indiqués."),
        ('Quels formats puis-je ouvrir ?',
         "Factur-X et ZUGFeRD (à partir de la version 2) en PDF ou en XML, les factures CII comme XRechnung, et les "
         "factures et avoirs UBL 2.1, par exemple ceux envoyés par le réseau Peppol. L'ancien format ZUGFeRD 1.0 "
         "n'est pas pris en charge."),
        ('Depuis quand dois-je pouvoir recevoir des factures électroniques ?',
         "Depuis le 1er septembre 2026, toutes les entreprises, quelle que soit leur taille, doivent pouvoir "
         "recevoir des factures électroniques. L'obligation d'émettre s'applique depuis cette date aux grandes "
         "entreprises et aux ETI, et à partir du 1er septembre 2027 aux PME et aux micro-entreprises."),
    ],
)


# ------------------------------------------------------------------------------------------------ Dutch
# Vocabulary from the Fixbill app (l10n/app/nl.json einv_* and l10n/doc/nl.json in the docs-150 worktree):
# Verkoper, Koper, Btw-id, Fiscaal nummer, Referentie koper, Bestelreferentie, Oorspronkelijke factuur,
# Btw-specificatie, Totaal excl. btw, Al betaald, Afronding, Toeslag. Formal "u".

NL_JS = dict(
    number='Nr.', missing='niet vermeld', pct='{n}%', issueDate='Factuurdatum', dueDate='Vervaldatum',
    deliveryDate='Leverdatum', period='Factuurperiode', currency='Valuta',
    seller='Verkoper', buyer='Koper', vatId='Btw-id', taxNo='Fiscaal nummer', legalId='Registratienummer (KvK)',
    partyId='Identificatie', legalInfo='Overige wettelijke gegevens', contact='Contactpersoon', phone='Telefoon',
    email='E-mail', eAddress='Elektronisch adres',
    buyerRef='Referentie koper', orderRef='Bestelreferentie', preceding='Oorspronkelijke factuur',
    lines='Factuurregels', pos='Nr.', desc='Omschrijving', qty='Aantal', price='Prijs per eenheid excl. btw',
    vat='Btw', amount='Bedrag excl. btw', lineAllowance='Korting op de regel', lineCharge='Toeslag op de regel',
    noLines='Het bestand bevat geen factuurregels.',
    allowCharge='Kortingen en toeslagen', kind='Soort', reason='Reden', charge='Toeslag', allowance='Korting',
    vatBreakdown='Btw-specificatie', category='Categorie', rate='Tarief', basis='Grondslag', taxAmount='Btw-bedrag',
    lineTotal='Totaal van de regels', allowanceTotal='Kortingen', chargeTotal='Toeslagen', taxBasis='Totaal excl. btw',
    taxTotal='Btw', taxInCurrency='Btw in {cur}', grandTotal='Totaal incl. btw', prepaid='Al betaald',
    rounding='Afronding', duePayable='Te betalen', dueCredit='Te crediteren bedrag',
    payment='Betaling', means='Betaalwijze', meansText='Toelichting bij de betaling', code='Code', iban='IBAN',
    bic='BIC', accountName='Rekeninghouder', payRef='Betalingskenmerk', terms='Betalingsvoorwaarden',
    notes='Opmerkingen',
    mismatch='Let op: de bedragen in dit bestand tellen niet precies op tot de totalen die erin staan. U ziet wat '
             'er in het bestand staat. Vraag het bij twijfel na bij de afzender van de factuur.',
    format='Formaat', container='Bestand', fromPdf='PDF met ingesloten XML-bestand (ZUGFeRD / Factur-X)',
    fromXml='XML-bestand', spec='Specificatie-ID (BT-24)', file='Bestandsnaam',
    disclaimer='Weergegeven met de e-factuur viewer op deriverge.com/fixbill. Deze weergave toont de inhoud van het '
               'bestand. De factuur is daarbij niet getoetst aan een norm.',
    shown='Weergegeven: {name}', reading='Bestand wordt gelezen …', exampleName='voorbeeld-factuur-nlcius.xml',
    errors=dict(
        too_large='Het bestand is groter dan 50 MB. Een e-factuur is meestal veel kleiner.',
        not_invoice='Dit is geen e-factuur die de viewer kan lezen. De viewer leest UBL 2.1 (ook NLCIUS en Peppol) '
                    'en XRechnung, ZUGFeRD en Factur-X (CII), als XML-bestand of als PDF met ingesloten XML.',
        no_xml_in_pdf='In deze PDF zit geen e-factuur. Het is waarschijnlijk een gewone PDF-factuur, die u met elk '
                      'PDF-programma kunt openen.',
        encrypted='Deze PDF is versleuteld. De viewer kan de ingesloten factuur niet lezen.',
        bad_xml='Het XML-bestand is beschadigd of onvolledig en kan niet worden gelezen.',
        dtd='Het XML-bestand bevat een DTD of entiteitsdeclaraties. Om veiligheidsredenen opent de viewer zulke '
            'bestanden niet; in e-facturen komen ze niet voor.',
        zugferd1='Deze factuur gebruikt het oude formaat ZUGFeRD 1.0. De viewer leest ZUGFeRD vanaf versie 2.',
        read_error='Het bestand kon niet worden gelezen.'),
    types={'380': 'Factuur', '381': 'Creditfactuur', '384': 'Gecorrigeerde factuur',
           '389': 'Factuur opgesteld door de afnemer (self-billing)', '326': 'Deelfactuur', '386': 'Voorschotfactuur',
           '875': 'Termijnfactuur (bouw)', '876': 'Deeleindfactuur (bouw)', '877': 'Eindfactuur (bouw)',
           '261': 'Creditfactuur bij self-billing', '751': 'Factuurinformatie voor de boekhouding'},
    units={'C62': ['stuk', 'stuks'], 'H87': ['stuk', 'stuks'], 'EA': ['stuk', 'stuks'],
           'HUR': ['uur', 'uur'], 'MIN': ['minuut', 'minuten'], 'DAY': ['dag', 'dagen'],
           'WEE': ['week', 'weken'], 'MON': ['maand', 'maanden'], 'ANN': ['jaar', 'jaar'],
           'MTK': 'm²', 'MTQ': 'm³', 'MTR': 'm', 'KMT': 'km', 'CMT': 'cm', 'MMT': 'mm', 'KGM': 'kg', 'GRM': 'g',
           'TNE': 't', 'LTR': 'l', 'MLT': 'ml', 'KWH': 'kWh', 'LS': 'vast bedrag', 'SET': ['set', 'sets'],
           'PR': ['paar', 'paar'], 'XPK': ['pak', 'pakken'], 'P1': '%'},
    cats={'S': 'belast', 'Z': 'nultarief', 'E': 'vrijgesteld', 'AE': 'btw verlegd',
          'K': 'intracommunautaire levering', 'G': 'uitvoer buiten de EU', 'O': 'buiten de reikwijdte van de btw',
          'L': 'IGIC (Canarische Eilanden)', 'M': 'IPSI (Ceuta en Melilla)'},
    means_codes={'1': 'niet gespecificeerd', '10': 'contant', '20': 'cheque', '30': 'overboeking',
                 '42': 'betaling op bankrekening', '48': 'bankkaart', '49': 'automatische incasso',
                 '57': 'doorlopende opdracht', '58': 'SEPA-overboeking', '59': 'SEPA-incasso', '97': 'verrekening'},
)

# Example behind "Voorbeeld bekijken" on the Dutch page (U.sample in einvoice-viewer.js), shipped inline in the page
# config so the page works offline once loaded. A fictional tiler invoices a fictional housing company: NLCIUS
# (SI-UBL 2.0), 21 % and 9 % btw, KvK numbers, btw-ids, a fictional IBAN with a valid check digit (bank code TEST,
# no real bank), payment terms. Addresses only @example.com. The totals add up (checked in test_einvoice_viewer.mjs).
NL_SAMPLE = """<?xml version="1.0" encoding="UTF-8"?>
<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">
  <cbc:CustomizationID>urn:cen.eu:en16931:2017#compliant#urn:fdc:nen.nl:nlcius:v1.0</cbc:CustomizationID>
  <cbc:ProfileID>urn:fdc:peppol.eu:2017:poacc:billing:01:1.0</cbc:ProfileID>
  <cbc:ID>2026-0142</cbc:ID>
  <cbc:IssueDate>2026-12-04</cbc:IssueDate>
  <cbc:DueDate>2027-01-03</cbc:DueDate>
  <cbc:InvoiceTypeCode>380</cbc:InvoiceTypeCode>
  <cbc:Note>Badkamer en toilet, Kerkweg 8, Voorbeeldstad</cbc:Note>
  <cbc:DocumentCurrencyCode>EUR</cbc:DocumentCurrencyCode>
  <cbc:BuyerReference>PO-7781</cbc:BuyerReference>
  <cac:OrderReference><cbc:ID>PO-7781</cbc:ID></cac:OrderReference>
  <cac:AccountingSupplierParty><cac:Party>
    <cbc:EndpointID schemeID="0106">12345678</cbc:EndpointID>
    <cac:PartyName><cbc:Name>Tegelzetbedrijf Voorbeeld</cbc:Name></cac:PartyName>
    <cac:PostalAddress><cbc:StreetName>Dorpsstraat 3</cbc:StreetName><cbc:CityName>Voorbeeldstad</cbc:CityName><cbc:PostalZone>1234 AB</cbc:PostalZone><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyTaxScheme><cbc:CompanyID>NL001234567B01</cbc:CompanyID><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:PartyTaxScheme>
    <cac:PartyLegalEntity><cbc:RegistrationName>Tegelzetbedrijf Voorbeeld B.V.</cbc:RegistrationName><cbc:CompanyID schemeID="0106">12345678</cbc:CompanyID></cac:PartyLegalEntity>
    <cac:Contact><cbc:Name>Administratie</cbc:Name><cbc:ElectronicMail>factuur@example.com</cbc:ElectronicMail></cac:Contact>
  </cac:Party></cac:AccountingSupplierParty>
  <cac:AccountingCustomerParty><cac:Party>
    <cbc:EndpointID schemeID="0106">87654321</cbc:EndpointID>
    <cac:PartyName><cbc:Name>Woningbeheer Voorbeeld B.V.</cbc:Name></cac:PartyName>
    <cac:PostalAddress><cbc:StreetName>Kerkweg 8</cbc:StreetName><cbc:CityName>Voorbeeldstad</cbc:CityName><cbc:PostalZone>1234 CD</cbc:PostalZone><cac:Country><cbc:IdentificationCode>NL</cbc:IdentificationCode></cac:Country></cac:PostalAddress>
    <cac:PartyTaxScheme><cbc:CompanyID>NL009876543B01</cbc:CompanyID><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:PartyTaxScheme>
    <cac:PartyLegalEntity><cbc:RegistrationName>Woningbeheer Voorbeeld B.V.</cbc:RegistrationName><cbc:CompanyID schemeID="0106">87654321</cbc:CompanyID></cac:PartyLegalEntity>
    <cac:Contact><cbc:ElectronicMail>inkoop@example.com</cbc:ElectronicMail></cac:Contact>
  </cac:Party></cac:AccountingCustomerParty>
  <cac:PaymentMeans><cbc:PaymentMeansCode>30</cbc:PaymentMeansCode><cbc:PaymentID>2026-0142</cbc:PaymentID><cac:PayeeFinancialAccount><cbc:ID>NL13TEST0123456789</cbc:ID><cbc:Name>Tegelzetbedrijf Voorbeeld B.V.</cbc:Name></cac:PayeeFinancialAccount></cac:PaymentMeans>
  <cac:PaymentTerms><cbc:Note>Betaling binnen 30 dagen onder vermelding van het factuurnummer.</cbc:Note></cac:PaymentTerms>
  <cac:TaxTotal><cbc:TaxAmount currencyID="EUR">292.28</cbc:TaxAmount>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">1027.50</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">215.78</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal>
    <cac:TaxSubtotal><cbc:TaxableAmount currencyID="EUR">850.00</cbc:TaxableAmount><cbc:TaxAmount currencyID="EUR">76.50</cbc:TaxAmount><cac:TaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>9</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:TaxCategory></cac:TaxSubtotal>
  </cac:TaxTotal>
  <cac:LegalMonetaryTotal><cbc:LineExtensionAmount currencyID="EUR">1877.50</cbc:LineExtensionAmount><cbc:TaxExclusiveAmount currencyID="EUR">1877.50</cbc:TaxExclusiveAmount><cbc:TaxInclusiveAmount currencyID="EUR">2169.78</cbc:TaxInclusiveAmount><cbc:PayableAmount currencyID="EUR">2169.78</cbc:PayableAmount></cac:LegalMonetaryTotal>
  <cac:InvoiceLine><cbc:ID>1</cbc:ID><cbc:InvoicedQuantity unitCode="HUR">12</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">540.00</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Tegelwerk badkamer</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">45.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
  <cac:InvoiceLine><cbc:ID>2</cbc:ID><cbc:InvoicedQuantity unitCode="MTK">15</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">487.50</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Wandtegels 30 x 60 cm, wit</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>21</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">32.50</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
  <cac:InvoiceLine><cbc:ID>3</cbc:ID><cbc:InvoicedQuantity unitCode="LS">1</cbc:InvoicedQuantity><cbc:LineExtensionAmount currencyID="EUR">850.00</cbc:LineExtensionAmount>
    <cac:Item><cbc:Name>Schilderwerk toilet en gang, woning</cbc:Name><cac:ClassifiedTaxCategory><cbc:ID>S</cbc:ID><cbc:Percent>9</cbc:Percent><cac:TaxScheme><cbc:ID>VAT</cbc:ID></cac:TaxScheme></cac:ClassifiedTaxCategory></cac:Item>
    <cac:Price><cbc:PriceAmount currencyID="EUR">850.00</cbc:PriceAmount></cac:Price></cac:InvoiceLine>
</Invoice>
"""

NL_VIEWER = viewer(
    id='nl-ubl-factuur-viewer', lang='nl', html_lang='nl', path='nl/ubl-factuur-viewer/', locale='nl-NL',
    phrase='ubl factuur viewer, ubl factuur openen, ubl naar pdf omzetten',
    title='UBL factuur viewer: UBL-factuur gratis openen en als PDF opslaan',
    desc='Open een UBL-factuur gratis in uw browser: sleep het XML-bestand hierheen, lees de e-factuur als gewone '
         'factuur en sla hem op als PDF. Zonder upload, het bestand blijft op uw apparaat.',
    h1='UBL factuur openen: gratis viewer voor e-facturen',
    lede='Hebt u een factuur als XML-bestand gekregen en ziet u alleen code? Sleep het bestand hierheen. De viewer '
         'toont UBL-facturen (NLCIUS en Peppol) als leesbare factuur die u kunt printen of als PDF kunt opslaan. '
         'Het bestand wordt niet geüpload: alles gebeurt in uw browser.',
    jump='UBL-factuur openen',
    card='UBL factuur viewer', card_text='UBL-facturen leesbaar maken, printen of als PDF opslaan. Zonder upload.',
    base=NL_APP,
    ui=dict(drop_h='Sleep uw e-factuur hierheen',
            drop_p='Een XML-bestand (UBL, NLCIUS, Peppol, XRechnung) of een PDF met ingesloten factuur (ZUGFeRD, '
                   'Factur-X), maximaal 50 MB.',
            pick='Bestand kiezen', example='Voorbeeld bekijken', print='Printen of opslaan als PDF',
            preview='Leesbare weergave van de e-factuur', raw='XML-broncode tonen',
            privacy='Het bestand wordt alleen in uw browser gelezen. Het wordt niet geüpload en nergens opgeslagen. De '
                    'viewer toont de inhoud en controleert niet of de factuur aan een norm voldoet.',
            noscript='De viewer heeft JavaScript nodig. Zonder JavaScript kunt u het XML-bestand alleen als tekst in '
                     'een editor openen.'),
    js=dict(NL_JS, sample=NL_SAMPLE),
    in_app=('Met de app Fixbill maakt u uw eigen offertes en facturen direct op uw telefoon:',
            'Met de app Fixbill maakt u offertes en facturen op uw telefoon en opent u onderweg ook e-facturen:'),
    note=(NL_APP['app']['note'], NL_APP['app']['note']),
    app_h2='Offertes en facturen vanaf uw telefoon',
    body='''
<h2>Zo opent u een UBL-factuur</h2>
<ol>
<li>Sla de bijlage uit de e-mail of het bestand uit uw portaal op: een bestand dat eindigt op .xml, of een PDF.</li>
<li>Sleep het bestand naar het vak hierboven of tik op ‘Bestand kiezen’. Dat werkt op Windows, Mac, iPhone en Android.</li>
<li>Lees de factuur: verkoper, koper, factuurregels, btw, totalen en bankgegevens staan waar u ze van een papieren factuur kent.</li>
<li>Wilt u een leesbare kopie bewaren, tik dan op ‘Printen of opslaan als PDF’ en kies ‘Opslaan als PDF’ in het printvenster.</li>
</ol>
<p>Is de pagina eenmaal geladen, dan werkt de viewer ook zonder internetverbinding. Het bestand verlaat uw apparaat niet.</p>

<h2>Wat de viewer laat zien</h2>
<ul>
<li>soort en nummer van het document: factuur, creditfactuur, voorschotfactuur of eindfactuur,</li>
<li>factuurdatum, vervaldatum, leverdatum of factuurperiode,</li>
<li>verkoper en koper met adres, btw-id, KvK-nummer, contactpersoon en elektronisch adres,</li>
<li>de referentie van de koper en de bestelreferentie,</li>
<li>elke factuurregel met aantal, eenheid, prijs per eenheid en btw-tarief, zoals 21%, 9% of 0%, en kortingen en toeslagen,</li>
<li>de btw-specificatie per tarief, de totalen excl. en incl. btw, wat al betaald is en het bedrag dat u moet betalen,</li>
<li>betalingsvoorwaarden, IBAN, BIC en betalingskenmerk, en bij een creditfactuur het nummer van de oorspronkelijke factuur,</li>
<li>het formaat (bijvoorbeeld NLCIUS of Peppol BIS Billing 3.0) en, als u wilt, de XML-broncode.</li>
</ul>
<p>Codes voor eenheden zoals C62, HUR of MTK en btw-categorieën zoals AE verschijnen als woorden: stuks, uur, m², btw verlegd.</p>

<h2>Wat de viewer niet doet</h2>
<p>De viewer toont wat er in het bestand staat. Hij controleert niet of de factuur voldoet aan de Europese norm EN 16931, aan NLCIUS of aan de regels van Peppol, en hij zegt niets over de vraag of de factuur inhoudelijk klopt. Tellen de bedragen niet op tot de totalen in het bestand, dan ziet u een zakelijke melding. Of u de factuur betaalt en hoe u hem boekt, beslist u of uw boekhouder.</p>

<h2>UBL, NLCIUS, Peppol: wat is wat?</h2>
<p><strong>UBL</strong> (Universal Business Language) is een XML-formaat voor facturen zonder afbeelding: zonder viewer ziet u alleen code. <strong>NLCIUS</strong>, ook SI-UBL 2.0 genoemd, is de Nederlandse uitwerking van de Europese norm EN 16931 in UBL. <strong>Peppol BIS Billing 3.0</strong> is de UBL-variant van het Peppol-netwerk, waarover veel e-facturen tussen boekhoudpakketten worden verstuurd. De viewer leest alle drie.</p>
<p>Ook Duitse en Franse e-facturen kunt u hier openen: <strong>XRechnung</strong> (een XML-bestand), en <strong>ZUGFeRD</strong> en <strong>Factur-X</strong>, PDF-bestanden met de factuurgegevens als XML erin. Een gewone PDF-factuur zonder XML is geen e-factuur.</p>

<h2>Wanneer is een e-factuur verplicht?</h2>
<ul>
<li>Levert u goederen of diensten aan de Rijksoverheid, dan moet u een e-factuur sturen. Gemeenten, provincies en waterschappen eisen soms ook een e-factuur.</li>
<li>Een pdf is geen e-factuur.</li>
<li>Voor transacties met ondernemers in andere EU-landen worden e-facturen verplicht vanaf 1 juli 2030.</li>
<li>Het kabinet wil e-facturen ook verplicht stellen bij zakelijke transacties binnen Nederland, naar verwachting ook vanaf 1 juli 2030. Ondernemers die meedoen aan de kleineondernemersregeling (KOR) wil het kabinet daarvan vrijstellen. De Nederlandse regels voor binnenlandse transacties zijn nog niet definitief.</li>
</ul>
<p>Bron: Ondernemersplein van de overheid (RVO), ‘E-factureren aan de overheid’ en ‘E-factuur verplicht bij transactie tussen ondernemers’, geraadpleegd in december 2026.</p>
<p>Een pakbon of kwitantie maakt u gratis met <a href="/fixbill/nl/pakbon-maken/">Pakbon maken</a> en <a href="/fixbill/nl/kwitantie-maken/">Kwitantie maken</a>.</p>
''',
    fine='De viewer geeft de inhoud van een e-factuur leesbaar weer. Hij controleert de factuur niet op juistheid of '
         'op een norm en is geen belastingadvies. Stand van zaken: december 2026. Vraag bij twijfel uw boekhouder.',
    faq=[
        ('Wordt mijn factuur geüpload?',
         'Nee. Het bestand wordt in uw browser gelezen en getoond. Het gaat niet naar deriverge of iemand anders en '
         'wordt nergens opgeslagen. Is de pagina eenmaal geladen, dan werkt de viewer ook offline.'),
        ('Hoe zet ik een UBL-factuur om naar PDF?',
         'Open het XML-bestand hier, tik op ‘Printen of opslaan als PDF’ en kies ‘Opslaan als PDF’ in het '
         'printvenster. Alleen de factuur wordt geprint. De PDF is een leesbare kopie, geen e-factuur: bewaar het '
         'XML-bestand dus ook.'),
        ('Controleert de viewer of de e-factuur geldig is?',
         'Nee. De viewer toont de inhoud en controleert niet of het bestand voldoet aan EN 16931, NLCIUS of Peppol. '
         'Hij meldt alleen als de bedragen niet optellen tot de totalen in het bestand.'),
        ('Welke formaten kan ik openen?',
         'UBL 2.1-facturen en -creditfacturen, waaronder NLCIUS (SI-UBL 2.0) en Peppol BIS Billing 3.0, en verder '
         'XRechnung, ZUGFeRD vanaf versie 2 en Factur-X, als XML-bestand of als PDF met ingesloten XML. Het oude '
         'ZUGFeRD 1.0 wordt niet ondersteund.'),
        ('Werkt de viewer op een Mac en op mijn telefoon?',
         'Ja, in actuele versies van Safari, Chrome, Firefox en Edge, op Windows, Mac, iPhone, iPad en Android. U '
         'hoeft niets te installeren.'),
        ('Is een pdf-factuur een e-factuur?',
         'Nee. Volgens Ondernemersplein van de overheid is een pdf geen e-factuur. Een e-factuur bevat gestructureerde '
         'gegevens die software automatisch kan inlezen, zoals een UBL-bestand.'),
    ],
)

EINVOICE_PAGES = [EN_VIEWER, DE_VIEWER, FR_VIEWER, NL_VIEWER]
