# XRechnung generator page (added 6 December 2026): a German business fills in a form and downloads an
# XRechnung 3.0 file (CII syntax), built in the browser by fixbill/xrechnung-gen.js ('xrechnung' kind in build.py).
# The readable preview uses the renderer of the e-invoice viewer (fixbill/einvoice-viewer.js). German only, no
# hreflang partners. Nothing is uploaded; the form is kept in localStorage on the user's device and the page says
# so and offers "Eingaben löschen".
#
# Search phrases: Google autocomplete de-DE, measured 6 December 2026: xrechnung erstellen kostenlos, xrechnung
# erstellen online, e-rechnung erstellen kostenlos, e rechnung erstellen online kostenlos, e rechnung programm für
# handwerker.
#
# Scope (the page says what is not covered): invoice (380) in EUR, seller and buyer in Germany, 19 %, 7 % (S) and
# 0 % (Z) per line, or Kleinunternehmer (§ 19 UStG, category E with the exemption reason). No reverse charge, no
# discounts or surcharges, no prepayments, no credit notes, no partial or final invoices, no attachments.
#
# Wording: never say that the tool, the file or the invoice is validated, certified, tested, guaranteed, "geprüft",
# "zertifiziert", "validiert" or similar. The one sentence allowed (the run was clean on 6 Dec 2026, see
# fixbill/_build/test_xrechnung_gen.mjs): test invoices made with this tool were accepted by the KoSIT validator
# 1.6.3 with the XRechnung configuration 3.0.2 on 6 December 2026, no guarantee, the recipient's system decides.
#
# Statements on this page and their sources (read 6 December 2026):
#   Reused from texts_einvoice.py (sources listed there): obligation to receive since 1 Jan 2025 and an e-mail inbox
#   is enough (BMF FAQ), § 14 Abs. 2 UStG (domestic businesses, not private customers), § 27 Abs. 38 Nr. 1 and 2
#   UStG (transition until end of 2026 / 2027 with 800 000 EUR), § 33 UStDV and § 34a UStDV (Kleinbetrag and
#   Kleinunternehmer may always send a sonstige Rechnung), a plain PDF is not an e-invoice (BMF FAQ).
#   New:
#   BMF, FAQ E-Rechnung (bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html, page dated 30.11.2026),
#       question 7: in particular the formats XRechnung and ZUGFeRD customary in Germany meet the requirements.
#   xeinkauf.de/xrechnung/ (KoSIT): XRechnung is the standard for electronic invoices to public contracting
#       authorities in Germany, operated by KoSIT on behalf of the IT-Planungsrat; an XML data set; EN 16931
#       defines two syntaxes, UBL 2.1 and UN/CEFACT CII, XRechnung implements both; version 3.0 in force since
#       1 Feb 2024.
#   e-rechnung-bund.de/faq, section Leitweg-ID: the Leitweg-ID goes into the XRechnung field Käuferreferenz
#       (BT-10) and is needed to route invoices to the federal authorities; it is assigned to the public
#       contracting authorities, the buyer gives it to the supplier with the order, suppliers do not need their own.
#   ERechV (Verordnung über die elektronische Rechnungsstellung im öffentlichen Auftragswesen des Bundes),
#       gesetze-im-internet.de/erechv: § 3 Abs. 3 Nr. 1 (no obligation for invoices after a Direktauftrag up to
#       1 000 EUR), § 4 Abs. 1 (standard XRechnung, another standard if it meets EN 16931), § 4 Abs. 3
#       (transmission through a federal administrative portal after registering a user account), § 5 Abs. 1
#       (Leitweg-ID, bank details, payment terms, e-mail address of the issuer) and Abs. 2 (supplier number and
#       order number if given with the order).
#   XRechnung rules, official KoSIT validator configuration 3.0.2 (resources/xrechnung/3.0.2/xsl/
#       XRechnung-CII-validation.xsl, read locally): BR-DE-2, -5, -6, -7 (seller contact with name, phone and
#       e-mail, fatal), BR-DE-15 (buyer reference BT-10, fatal), PEPPOL-EN16931-R010 (buyer electronic address,
#       fatal). Used for the FAQ answer on why phone, e-mail, electronic address and Käuferreferenz are required.
#   Not verified, therefore left out: rules of the Länder and municipalities, Peppol, retention rules, penalties,
#   what a B2B buyer must put into BT-10, the meaning of EAS code 0204 beyond the label "Leitweg-ID" (the form only
#   offers it as an option and tells the user to ask the customer).
#
# The released Fixbill app does NOT create e-invoices yet: EINVOICE_IN_APP (texts_einvoice.py) switches the one
# sentence about the app and the note of the app box. `body` is trusted HTML, everything else is escaped. No long
# dashes. Example data is fictitious; the example IBAN is only a placeholder.
from texts_einvoice import DE_JS, EINVOICE_IN_APP
from texts_intent2 import DE_RECHNUNG

# Form groups: (legend, [(name, label, kind, placeholder, hint, extra)]). kind: text, email, tel, date (extra =
# days from today for the default), area, check, sel (extra = options), lines (the line list), info (a fixed note).
XR_GROUPS = [
    ('Ihr Unternehmen', [
        ('s_name', 'Name oder Firma', 'text', 'Muster GmbH', '', None),
        ('s_street', 'Straße und Hausnummer', 'text', 'Musterstraße 1', '', None),
        ('s_zip', 'PLZ', 'text', '12345', '', None),
        ('s_city', 'Ort', 'text', 'Musterstadt', '', None),
        ('s_vat', 'USt-IdNr.', 'text', 'DE123456789', '', None),
        ('s_taxno', 'Steuernummer', 'text', '12/345/67890', '', None),
        ('info', 'USt-IdNr. oder Steuernummer: mindestens eines von beiden. Land: Deutschland.', 'info', '', '', None),
        ('s_contact', 'Ansprechpartner', 'text', 'Max Muster', '', None),
        ('s_phone', 'Telefon', 'tel', '+49 30 1234567', '', None),
        ('s_email', 'E-Mail', 'email', 'rechnung@example.com', '', None),
        ('s_eaddr', 'Elektronische Adresse für E-Rechnungen (freiwillig)', 'email', 'rechnung@example.com',
         'Leer lassen, dann gilt die E-Mail-Adresse oben.', None),
        ('s_legal', 'Weitere rechtliche Angaben (freiwillig)', 'text', 'Amtsgericht Musterstadt HRB 12345', '', None),
        ('ku', 'Kleinunternehmer nach § 19 UStG: keine Umsatzsteuer ausweisen', 'check', '', '', None),
    ]),
    ('Kunde', [
        ('b_name', 'Name oder Firma', 'text', 'Beispiel GmbH', '', None),
        ('b_street', 'Straße und Hausnummer', 'text', 'Beispielweg 5', '', None),
        ('b_zip', 'PLZ', 'text', '54321', '', None),
        ('b_city', 'Ort', 'text', 'Beispielstadt', '', None),
        ('b_vat', 'USt-IdNr. des Kunden (freiwillig)', 'text', 'DE987654321', '', None),
        ('b_escheme', 'Art der elektronischen Adresse', 'sel', '', '',
         [('EM', 'E-Mail-Adresse'), ('0204', 'Leitweg-ID (Schema 0204)')]),
        ('b_eaddr', 'Elektronische Adresse des Kunden', 'text', 'eingang@example.com',
         'Die Adresse, an die Ihr Kunde E-Rechnungen empfängt. Fragen Sie im Zweifel Ihren Kunden.', None),
        ('info', 'Land: Deutschland.', 'info', '', '', None),
    ]),
    ('Rechnung', [
        ('b_ref', 'Käuferreferenz oder Leitweg-ID', 'text', 'Leitweg-ID oder Referenz des Kunden',
         'Bei öffentlichen Auftraggebern die Leitweg-ID aus dem Auftrag. Bei anderen Kunden eine Referenz, die '
         'Sie mit dem Kunden absprechen, zum Beispiel eine Projekt- oder Kundennummer.', None),
        ('b_order', 'Bestellnummer (freiwillig)', 'text', '4500012345', '', None),
        ('number', 'Rechnungsnummer', 'text', '2026-001', '', None),
        ('issue', 'Rechnungsdatum', 'date', '', '', 0),
        ('supply', 'Leistungsdatum', 'date', '', '', 0),
        ('notes', 'Bemerkung (freiwillig)', 'area', 'Zum Beispiel: Badsanierung, Musterstraße 1', '', None),
    ]),
    ('Positionen', 'lines'),
    ('Zahlung', [
        ('iban', 'IBAN', 'text', 'DE89 3704 0044 0532 0130 00', '', None),
        ('bic', 'BIC (freiwillig)', 'text', '8 oder 11 Zeichen', '', None),
        ('holder', 'Kontoinhaber (freiwillig)', 'text', 'Muster GmbH',
         'Leer lassen, dann gilt der Name Ihres Unternehmens.', None),
        ('due', 'Fällig am', 'date', '', '', 14),
        ('terms', 'Zahlungsbedingungen', 'area', 'Zahlbar innerhalb von 14 Tagen ohne Abzug.',
         'Fälligkeitsdatum oder Zahlungsbedingungen, gern beides.', None),
    ]),
]

XR_CFG = dict(
    locale='de-DE',
    units=[('C62', 'Stück'), ('HUR', 'Stunde'), ('MTK', 'm²'), ('MTR', 'm'), ('LS', 'pauschal'), ('KGM', 'kg'),
           ('DAY', 'Tag')],
    rates=[('19', '19 %'), ('7', '7 %'), ('0', '0 %')],
    labels=dict(
        s_name='Name Ihres Unternehmens', s_street='Straße Ihres Unternehmens', s_zip='PLZ Ihres Unternehmens',
        s_city='Ort Ihres Unternehmens', s_tax='USt-IdNr. oder Steuernummer Ihres Unternehmens',
        s_vat='Ihre USt-IdNr.', s_taxno='Ihre Steuernummer', s_contact='Ansprechpartner', s_phone='Ihre Telefonnummer',
        s_email='Ihre E-Mail-Adresse', s_eaddr='Ihre elektronische Adresse', b_name='Name des Kunden',
        b_street='Straße des Kunden', b_zip='PLZ des Kunden', b_city='Ort des Kunden', b_vat='USt-IdNr. des Kunden',
        b_eaddr='Elektronische Adresse des Kunden', b_ref='Käuferreferenz oder Leitweg-ID', number='Rechnungsnummer',
        issue='Rechnungsdatum', supply='Leistungsdatum', due='Fälligkeitsdatum', lines='Positionen', iban='IBAN',
        bic='BIC', pay_terms='Fälligkeitsdatum oder Zahlungsbedingungen'),
    lineLabels=dict(name='Bezeichnung', qty='Menge', unit='Einheit', price='Einzelpreis netto', rate='Umsatzsteuer'),
    codes=dict(
        missing='', zip='fünf Ziffern', email='keine gültige E-Mail-Adresse', phone='mindestens drei Ziffern',
        vat='Ländercode und Nummer, zum Beispiel DE und neun Ziffern', taxno='10 bis 13 Ziffern',
        leitweg='nur Ziffern, Buchstaben und Bindestriche', date='kein gültiges Datum',
        due_before='liegt vor dem Rechnungsdatum', no_lines='mindestens eine Position', too_many='höchstens 500',
        num='keine gültige Zahl', decimals='höchstens vier Nachkommastellen', too_big='Zahl zu groß',
        zero='muss größer als 0 sein', iban='Format stimmt nicht',
        iban_check='Prüfziffer stimmt nicht, bitte auf Tippfehler achten', bic='8 oder 11 Zeichen'),
    ui=dict(pos='Position {n}', desc='Bezeichnung', qty='Menge', unit='Einheit', price='Einzelpreis netto',
            rate='USt.', remove='Position {n} entfernen',
            count1='Noch 1 offene Angabe, siehe „Es fehlt noch“.',
            count='Noch {n} offene Angaben, siehe „Es fehlt noch“.',
            resetAsk='Alle Eingaben auf dieser Seite und die auf diesem Gerät gespeicherten Daten löschen?'),
    view=dict(DE_JS, deliveryDate='Leistungsdatum',
              disclaimer='Vorschau der XRechnung, die Sie herunterladen können, erstellt auf deriverge.com/fixbill. '
                         'Die Vorschau zeigt den Inhalt der XML-Datei lesbar an.'),
)

XR_UI = dict(
    add='Position hinzufügen', download='XRechnung herunterladen (XML)', reset='Eingaben löschen',
    missing_h='Es fehlt noch:', ready='Alle Angaben, die dieses Werkzeug für eine XRechnung verlangt, sind '
                                      'ausgefüllt. Sehen Sie sich die Vorschau an und laden Sie die Datei herunter.',
    preview='Vorschau der XRechnung',
    privacy='Ihre Eingaben werden nur in Ihrem Browser verarbeitet und nicht hochgeladen. Damit Sie beim nächsten '
            'Besuch nicht alles neu eingeben müssen, speichert der Browser sie auf diesem Gerät (localStorage). Mit '
            '„Eingaben löschen“ entfernen Sie sie.',
    noscript='Dieses Werkzeug braucht JavaScript. Ohne JavaScript kann die XRechnung nicht erstellt werden.',
    lines_hint='Einzelpreise netto in Euro, bis zu vier Nachkommastellen. Mengen mit Komma, zum Beispiel 12,5.',
)

DE_XRECHNUNG = dict(
    id='de-xrechnung-erstellen', lang='de', html_lang='de', path='de/xrechnung-erstellen/', crumb='Fixbill',
    phrase='XRechnung erstellen kostenlos',
    title='XRechnung erstellen kostenlos: E-Rechnung online als XML',
    desc='XRechnung kostenlos online erstellen: Rechnung ausfüllen, sehen, welche Angaben noch fehlen, und die '
         'E-Rechnung als XML-Datei herunterladen. Ohne Anmeldung, nichts wird hochgeladen.',
    h1='XRechnung erstellen: E-Rechnung kostenlos im Browser',
    lede='Füllen Sie die Rechnung aus. Die Liste „Es fehlt noch“ zeigt, welche Angaben für die XRechnung noch '
         'fehlen. Sobald alles da ist, laden Sie die E-Rechnung als XML-Datei herunter. Alles passiert in Ihrem '
         'Browser, nichts wird hochgeladen.',
    jump='Rechnung ausfüllen',
    card='XRechnung erstellen', card_text='E-Rechnung im Format XRechnung ausfüllen und als XML-Datei herunterladen. '
                                          'Ohne Upload.',
    gen=dict(kind='xrechnung', locale='de-DE', currency='EUR', groups=XR_GROUPS, cfg=XR_CFG, ui=XR_UI),
    app=dict(h2='Angebot und Rechnung direkt vom Handy',
             p=('Mit der App Fixbill schreiben Sie Angebote und Rechnungen auf dem Handy und erstellen daraus auch '
                'E-Rechnungen:') if EINVOICE_IN_APP else
               'Angebote und Rechnungen schreiben Sie mit der App Fixbill direkt auf dem Handy:',
             bullets=DE_RECHNUNG['app']['bullets'],
             note='Kostenlos für 5 Dokumente pro Monat. Ihre Daten bleiben auf dem Handy.' if EINVOICE_IN_APP
             else DE_RECHNUNG['app']['note']),
    body='''
<h2>So erstellen Sie eine XRechnung</h2>
<ol>
<li>Tragen Sie Ihr Unternehmen, Ihren Kunden und die Rechnungsdaten ein. Ihre eigenen Angaben bleiben auf diesem Gerät gespeichert, beim nächsten Mal tragen Sie nur noch den Kunden und die Positionen ein.</li>
<li>Geben Sie die Käuferreferenz ein. Bei öffentlichen Auftraggebern ist das die Leitweg-ID, die Ihnen der Auftraggeber mit dem Auftrag nennt.</li>
<li>Erfassen Sie die Positionen mit Menge, Einheit, Einzelpreis netto und Umsatzsteuersatz.</li>
<li>Arbeiten Sie die Liste „Es fehlt noch“ ab. Ein Tipp auf einen Eintrag springt zum passenden Feld.</li>
<li>Sehen Sie sich die Vorschau an und tippen Sie auf „XRechnung herunterladen (XML)“. Die Datei heißt zum Beispiel XRechnung-2026-001.xml.</li>
<li>Senden Sie die Datei an Ihren Kunden, zum Beispiel als Anhang einer E-Mail, oder laden Sie sie im Rechnungsportal hoch, das Ihr Auftraggeber nennt.</li>
</ol>

<h2>Was das Werkzeug kann und was nicht</h2>
<p>Es erstellt eine XRechnung in der Version 3.0 in der Schreibweise CII für:</p>
<ul>
<li>Rechnungen von Unternehmen in Deutschland an Kunden in Deutschland, in Euro,</li>
<li>Positionen mit 19 %, 7 % oder 0 % Umsatzsteuer, auch gemischt in einer Rechnung,</li>
<li>Rechnungen von Kleinunternehmern nach § 19 UStG ohne Umsatzsteuer, mit dem Hinweis „Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.“,</li>
<li>Zahlung per Überweisung auf Ihr Konto (IBAN), mit Fälligkeitsdatum oder Zahlungsbedingungen.</li>
</ul>
<p>Nicht abgedeckt sind: Steuerschuldnerschaft des Leistungsempfängers (Reverse Charge), Kunden oder Unternehmen außerhalb Deutschlands, andere Währungen, Rabatte, Zuschläge und Skonto als eigene Angabe, Abschlags-, Teil- und Schlussrechnungen, Anzahlungen, Gutschriften und Rechnungskorrekturen, Anhänge sowie ZUGFeRD (PDF mit eingebetteten Daten). Dafür brauchen Sie ein anderes Programm.</p>
<p>Testrechnungen, die mit diesem Werkzeug erstellt wurden, hat der Validator der KoSIT (Version 1.6.3 mit der XRechnung-Konfiguration 3.0.2) am 6. Dezember 2026 akzeptiert. Das ist keine Garantie für Ihre eigene Rechnung: Ob eine Rechnung angenommen wird, entscheidet das System des Empfängers. Ob die Rechnung inhaltlich stimmt, also Beträge, Steuersätze und Angaben, untersucht das Werkzeug nicht.</p>

<h2>Was ist eine XRechnung?</h2>
<p>Die XRechnung ist der Standard für elektronische Rechnungen an öffentliche Auftraggeber in Deutschland. Betrieben wird er von der Koordinierungsstelle für IT-Standards (KoSIT) im Auftrag des IT-Planungsrats. Eine XRechnung ist eine reine XML-Datei ohne Bild. Es gibt sie in zwei Schreibweisen, UBL und CII; dieses Werkzeug schreibt CII. Aktuell ist die Version 3.0, gültig seit dem 1. Februar 2024.</p>
<p>Auch zwischen Unternehmen kann die XRechnung verwendet werden: Nach Auskunft des Bundesfinanzministeriums erfüllen insbesondere die in Deutschland üblichen Formate XRechnung und ZUGFeRD die Anforderungen an eine E-Rechnung. Eine gewöhnliche PDF-Rechnung ist keine E-Rechnung.</p>
<p>Eine erhaltene XRechnung lesen Sie mit dem <a href="/fixbill/de/e-rechnung-viewer/">E-Rechnung Viewer</a>. Dort können Sie auch die hier erstellte Datei öffnen und als PDF für Ihre Ablage speichern.</p>

<h2>Was ist die Leitweg-ID?</h2>
<p>Die Leitweg-ID sorgt dafür, dass eine Rechnung an eine Behörde bei der richtigen Stelle ankommt. In der XRechnung steht sie im Feld Käuferreferenz (BT-10). Vergeben wird sie an die öffentlichen Auftraggeber; Ihr Auftraggeber nennt sie Ihnen bei der Bestellung. Eine eigene Leitweg-ID brauchen Sie als Rechnungssteller nicht.</p>
<p>Für Rechnungen im öffentlichen Auftragswesen des Bundes gilt die E-Rechnungsverordnung (ERechV). Danach muss die Rechnung neben den Angaben nach dem Umsatzsteuergesetz mindestens die Leitweg-ID, die Bankverbindung, die Zahlungsbedingungen und die E-Mail-Adresse des Rechnungsstellers enthalten (§ 5 Abs. 1 ERechV). Lieferantennummer und Bestellnummer gehören dazu, wenn der Auftraggeber sie Ihnen bei der Bestellung genannt hat (§ 5 Abs. 2 ERechV). Übermittelt wird die Rechnung über ein Verwaltungsportal des Bundes, für das Sie sich mit einem Nutzerkonto registrieren (§ 4 Abs. 3 ERechV). Für Rechnungen nach einem Direktauftrag bis 1.000 Euro gilt die Pflicht nicht (§ 3 Abs. 3 Nr. 1 ERechV). Welche Vorgaben andere öffentliche Auftraggeber machen, erfahren Sie vom jeweiligen Auftraggeber.</p>

<h2>Seit wann gilt die E-Rechnungspflicht?</h2>
<ul>
<li>Seit dem 1. Januar 2025 müssen Unternehmen in Deutschland E-Rechnungen empfangen können. Dafür genügt ein E-Mail-Postfach. Das gilt auch für Kleinunternehmer.</li>
<li>Die Pflicht betrifft Leistungen zwischen Unternehmern, die beide im Inland ansässig sind. Rechnungen an Privatkunden sind nicht betroffen (§ 14 Abs. 2 UStG).</li>
<li>Für Umsätze in den Jahren 2025 und 2026 dürfen Rechnungen bis zum 31. Dezember 2026 noch auf Papier oder, mit Zustimmung des Empfängers, in einem anderen elektronischen Format ausgestellt werden (§ 27 Abs. 38 Nr. 1 UStG).</li>
<li>Für Umsätze im Jahr 2027 gilt das bis Ende 2027 nur noch, wenn der Gesamtumsatz des Rechnungsstellers im Vorjahr höchstens 800 000 Euro betragen hat (§ 27 Abs. 38 Nr. 2 UStG). Wer mehr Umsatz hatte, stellt also ab dem 1. Januar 2027 E-Rechnungen aus, alle anderen spätestens ab dem 1. Januar 2028.</li>
<li>Kleinbetragsrechnungen bis 250 Euro (§ 33 UStDV) und Rechnungen von Kleinunternehmern (§ 34a UStDV) dürfen immer als sonstige Rechnung übermittelt werden, also auch auf Papier oder als PDF.</li>
</ul>
<p>Eine Rechnung als PDF erstellen Sie mit der <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage für Kleinunternehmer</a>.</p>
''',
    fine='Dieses Werkzeug erstellt aus Ihren Angaben eine XRechnung. Es untersucht nicht, ob die Rechnung inhaltlich '
         'richtig ist, und ist keine Rechts- oder Steuerberatung. Rechtsstand: Dezember 2026. Im Zweifel fragen Sie '
         'Ihren Steuerberater.',
    faq=[
        ('Ist das wirklich kostenlos?',
         'Ja. Sie brauchen kein Konto und keine Anmeldung, und es gibt keine Begrenzung der Anzahl der Rechnungen.'),
        ('Werden meine Daten hochgeladen?',
         'Nein. Die XRechnung entsteht in Ihrem Browser, die Seite sendet Ihre Eingaben nirgendwohin. Damit Sie nicht '
         'alles neu eingeben müssen, speichert der Browser die Eingaben auf diesem Gerät. Mit „Eingaben löschen“ '
         'entfernen Sie sie.'),
        ('Wie verschicke ich die XRechnung?',
         'Die Datei verschicken Sie selbst, zum Beispiel als Anhang einer E-Mail an die Adresse, die Ihr Kunde für '
         'Rechnungen nennt. Öffentliche Auftraggeber nennen Ihnen ihr Rechnungsportal; bei Stellen des Bundes läuft '
         'die Übermittlung über ein Verwaltungsportal des Bundes.'),
        ('Kann ich die XRechnung auch als PDF bekommen?',
         'Eine XRechnung ist eine reine XML-Datei. Für Ihre Ablage öffnen Sie die Datei im E-Rechnung Viewer auf '
         'dieser Website und speichern die Ansicht als PDF. Dieses PDF ist eine lesbare Kopie, keine E-Rechnung: '
         'Heben Sie die XML-Datei ebenfalls auf.'),
        ('Was ist der Unterschied zwischen XRechnung und ZUGFeRD?',
         'Eine XRechnung ist eine reine XML-Datei. ZUGFeRD ist ein PDF, in das die Rechnungsdaten als XML eingebettet '
         'sind. Nach Auskunft des Bundesfinanzministeriums erfüllen beide Formate die Anforderungen an eine '
         'E-Rechnung. Dieses Werkzeug erstellt nur XRechnungen.'),
        ('Brauche ich als Kleinunternehmer eine E-Rechnung?',
         'Rechnungen von Kleinunternehmern dürfen nach § 34a UStDV immer als sonstige Rechnung übermittelt werden, '
         'also auch auf Papier oder als PDF. Verlangt ein Auftraggeber trotzdem eine XRechnung, setzen Sie das '
         'Häkchen „Kleinunternehmer“: Die Datei enthält dann keine Umsatzsteuer und den Hinweis auf § 19 UStG.'),
        ('Warum verlangt das Werkzeug Telefonnummer und E-Mail-Adresse?',
         'Die Regeln der XRechnung verlangen beim Rechnungssteller einen Ansprechpartner mit Telefonnummer und '
         'E-Mail-Adresse, beim Kunden eine elektronische Adresse und bei jeder Rechnung eine Käuferreferenz. Ohne '
         'diese Angaben wäre die Datei keine vollständige XRechnung.'),
    ],
)

XRECHNUNG_PAGES = [DE_XRECHNUNG]
