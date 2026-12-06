# Delivery note and payment receipt template pages (added 6 December 2026). Same page structure as
# texts_handover.py; the forms are the 'delivery' and 'receipt' kinds of fixbill/gen.js. Document titles, the
# confirmation sentence of the delivery note and the payment methods follow the Fixbill app (l10n/doc/*.json and
# l10n/app/*.json "receipt_note" in the fixbill worktree docs-150, version 1.5.0, not released yet).
#
# Search phrases: Google autocomplete (client=chrome, hl/gl per country), measured 6 December 2026.
#   de-DE  "quittung online" -> ausdrucken, erstellen, erstellen kostenlos, ausfüllen, pdf, schreiben, vorlage;
#          "quittung vorlage" -> pdf, pdf kostenlos, zum ausdrucken, pdf privat, word, privat, ohne mehrwertsteuer
#          pdf, ohne mwst; "quittungsvorlage" -> pdf, zum ausdrucken, word, kostenlos, online.
#          "lieferschein vorlage" -> pdf, blanko pdf, word, excel, zum ausfüllen, kleinunternehmer, privat;
#          "lieferschein online" -> erstellen, erstellen kostenlos, ausfüllen, vorlage online.
#   es-ES  "albaran online" -> gratis, hacer albaran online, crear albarán online gratis, plantilla albaran online;
#          "plantilla albarán" -> excel gratis, para rellenar, word, gratis, para imprimir, pdf.
#          "recibo de pago" -> ... para rellenar, pdf, de autonomo; "recibo de pago para rellenar" -> pdf, descargar
#          gratis, word, online, gratis, e imprimir; "hacer recibo" -> hacer recibo de pago, hacer recibo online.
#   it-IT  "ricevuta generica" -> non fiscale word, non fiscale, word, pdf, da stampare, editabile, come si compila;
#          "ricevuta di pagamento" -> pdf, tra privati pdf, word, da stampare; "ricevuta tra privati" -> fac simile,
#          senza partita iva, pagamento tra privati.
#          Delivery note: "ddt fac simile" -> excel, da compilare, ...; "documento di trasporto" -> pdf, editabile,
#          fac simile, da stampare, è obbligatorio. Demand exists, but NOT built: the DDT is a transport document
#          with tax effects (deferred invoicing), the app's own notes mark its required content as unverified, and
#          the primary source (DPR 472/1996) could not be opened and read today. Only the Italian receipt is built.
#   fr-FR  "bon de livraison" -> exemple, vierge, vierge pdf, word, vierge a imprimer, pdf; "bon de livraison
#          vierge" -> pdf, a imprimer, word, excel. "reçu de paiement" -> modèle, pdf gratuit, en espèces gratuit,
#          modèle word, modèle gratuit, simple.
#   en-GB  "delivery note template" -> word, excel, free download, uk, pdf, free, editable; "receipt of payment" ->
#          template, sample, format, pdf, form, template free; "payment receipt template" -> ..., uk.
#   en-US  "delivery receipt template" -> excel, editable free, free, free download, word, pdf (the app's US title
#          is "Delivery receipt"); "payment receipt template" -> word, free, pdf, excel, google docs; "cash receipt
#          template" -> free, word, pdf, free printable. Both US pages built.
#   cs-CZ  "dodací list" -> vzor, ke stažení, pdf, vzor excel, online zdarma, vzor word; "dodací list online" ->
#          zdarma, vzor. "příjmový doklad" -> vzor, ke stažení, pdf, word, tisk, k tisku, k vyplnění;
#          "potvrzení o přijetí platby" -> vzor, v hotovosti vzor, na účet vzor.
#   sk-SK  "dodací list" -> a4, online, online zdarma, vzor excel, na stiahnutie zadarmo, pdf, vzor; "príjmový
#          doklad" -> word, na vytlačenie, online, pdf, tlačivo, vzor; "potvrdenie o prijatí platby" -> v hotovosti,
#          v hotovosti vzor, vzor. Both Slovak pages built.
#   pl-PL  "dowód dostawy" -> wzór pdf, wzór, druk do pobrania, wzór word, druk, pdf; "pokwitowanie odbioru
#          pieniędzy" -> pdf, wzór, jak napisać, druk; "potwierdzenie zapłaty" -> gotówką, gotówką wzór, wzór. Both
#          Polish pages built.
#   nl-NL  "pakbon maken" -> gratis, in excel, in snelstart, exact online, online, e boekhouden, in word, pakbon
#          maker; "pakbon maken gratis" -> in word, pakbon online maken, pakbon maker; "pakbon voorbeeld" ->
#          downloaden, voorbeelden, excel, word; "pakbon template" -> excel, word. "pakbon maken online gratis" and
#          "pakbon invullen": no suggestions. "kwitantie maken" -> gratis, online, zonder kvk, online gratis, pdf,
#          zonder kvk voorbeeld, belastingdienst, in excel, belgie; "kwitantie voorbeeld" -> pdf, leeg, ...;
#          "kwitantie invullen" -> hoe kwitantie invullen, voorbeeld kwitantie invullen; "betalingsbewijs maken" ->
#          rabobank, particulier, pdf (bank statements, not a receipt to fill in). Both Dutch pages built as tool
#          pages without a Dutch language page (texts_lang.NL, TOOL_LANGS). Vocabulary from the app: l10n/doc/nl.json
#          (Pakbon, Leverdatum, Afleveradres, Referentie, the confirmation sentence, Voor ontvangst, Kwitantie,
#          Ontvangen van, Ontvangen bedrag, Betaalwijze, Contant, Bankoverschrijving, Pin of kaart) and
#          l10n/app/nl.json receipt_note ("Vervangt geen kassabon waar de wet die verplicht stelt.").
#
# Legal statements, each opened and read on 6 December 2026 in the statute text:
#   DE  § 368 BGB, sentence 1 (gesetze-im-internet.de/bgb/__368.html): "Der Gläubiger hat gegen Empfang der
#       Leistung auf Verlangen ein schriftliches Empfangsbekenntnis (Quittung) zu erteilen."
#       § 369 Abs. 1 BGB (gesetze-im-internet.de/bgb/__369.html): costs of the Quittung are borne by the debtor
#       unless the legal relationship between them says otherwise.
#       § 33 Satz 1 UStDV (gesetze-im-internet.de/ustdv_1980/__33.html): an invoice whose total does not exceed
#       250 euros must contain at least 1. full name and address of the supplier, 2. date of issue, 3. quantity
#       and kind of goods or scope and kind of the service, 4. the price and the tax on it in one sum and the tax
#       rate, or a note that an exemption applies. (Satz 3: not for §§ 3c, 6a, 13b UStG.)
#   CS  § 1949 odst. 1 a 2 zákona č. 89/2012 Sb., občanský zákoník, znění od 1. 1. 2026 (zakonyprolidi.cz):
#       kvitance on request; name of debtor and creditor, subject, place and time of payment; the debtor may
#       withhold payment if the creditor does not issue the kvitance at the same time.
#   IT  art. 1199 comma 1 Codice civile (brocardi.it, aggiornato al 31/10/2026): "Il creditore che riceve il
#       pagamento deve, a richiesta e a spese del debitore, rilasciare quietanza".
# Dutch: art. 6:48 BW (kwitantie) could not be read: wetten.overheid.nl answers automated requests with a browser
# check, which was not bypassed. The Dutch pages therefore make no legal statement; nor do they say anything about
# Belastingdienst requirements for a kwitantie or about invoicing without a KvK number.
# Candidates left out because they were not verified today: Italian stamp duty (marca da bollo) on receipts,
# Polish art. 462 Kodeksu cywilnego (the official PDF could not be read), the Slovak civil code (no rule on a
# receipt found in the text read), Spanish rules on the albarán and on receipts, French rules on receipts, cash
# payment limits in any country, record keeping rules for cash books, the Italian DDT. All delivery note pages
# and the es, fr, sk, pl and English receipt pages make no legal statements.
#
# DOCS_IN_APP switches the one sentence about the app on every page (`app`: today's wording, wording once the app
# makes delivery notes and receipts, version 1.5.0). While it is False the pages do not say that the app makes
# either document; today's sentence names what the released app does (quotes and invoices, plus job reports when
# texts_report.REPORT_IN_APP is True). No FAQ answer and no body text mentions the app. `body` is trusted HTML with
# one {example} marker (replaced by the filled-in example list); everything else is escaped. No long dashes.
import html

from texts_intent import DE, EN, ES, FR, GB, IT, PL
from texts_intent2 import CS_NABIDKA, SK_PONUKA
from texts_lang import NL_APP
from texts_report import REPORT_IN_APP

DOCS_IN_APP = False  # True once the released app makes delivery notes and payment receipts (Fixbill 1.5.0)


def _app(base, app):
    """The app box: one sentence that depends on DOCS_IN_APP, bullets and note reused from `base`."""
    if DOCS_IN_APP:
        h2, p = app['h2'][1], app['later']
    else:
        h2, p = app['h2'][0], app['now'].replace('{docs}', app['docs'][1 if REPORT_IN_APP else 0])
    return dict(h2=h2, p=p, bullets=base['app']['bullets'], note=base['app']['note'])


def _example(rows):
    items = '\n'.join(f'<li><b>{html.escape(k)}:</b> {html.escape(v)}</li>' for k, v in rows)
    return f'<ul class="example">\n{items}\n</ul>'


def _page(page, base, app, faq, example, group):
    page['app'] = _app(base, app)
    page['app_variants'] = app
    page['faq'] = faq
    page['body'] = page['body'].replace('{example}', _example(example))
    page['example'] = example
    page.setdefault('crumb', 'Fixbill')
    page.setdefault('hreflang_group', group)
    return page


def _ui(u, t):
    return dict(print=u['print'], reset=u['reset'], resetAsk=u['resetAsk'], preview=t['preview'],
                privacy=u['privacy'], noscript=t['noscript'], remove=u['remove'], sig_clear=u['sig_clear'],
                sig_hint=u['sig_hint'], pads=t['pads'])


def delivery(*, base, u, t, ex, app, faq, example, **page):
    """A delivery note page. `u` holds the labels shared by all pages of one language, `t` those of this page,
    `ex` the example lines, `base` a page in the same language whose app box (bullets and note) is reused."""
    il = t['items']
    groups = [
        (t['g_s'], [('s_name', t['s_name'][0], 'text', t['s_name'][1], '', None),
                    ('s_addr', u['addr'][0], 'area', u['addr'][1], '', None),
                    ('s_contact', u['contact'][0], 'text', u['contact'][1], '', None)]),
        (t['g_b'], [('b_name', t['b_name'][0], 'text', t['b_name'][1], '', None),
                    ('b_addr', u['addr'][0], 'area', u['addr'][1], '', None)]),
        (t['g_doc'], [('number', t['number'][0], 'text', t['number'][1], t['number'][1], None),
                      ('date', t['date'], 'date', '', '', 0),
                      ('oref', t['oref'][0], 'text', t['oref'][1], '', None),
                      ('site', t['site'][0], 'area', t['site'][1], '', None)]),
        ('list', 'items'),
        (t['g_end'], [('notes', t['notes'][0], 'area', t['notes'][1], '', None),
                      ('confirm', t['confirm'][0], 'area', '', t['confirm'][1], None),
                      ('signer', t['signer'][0], 'text', t['signer'][1], '', None),
                      ('rdate', t['rdate'], 'date', '', '', 0)]),
        ('sign', t['g_sig']),
    ]
    lists = [dict(key='items', legend=il[0], title=il[1], add=il[2], cols=['d', 'q', 'u'], labels=list(il[3:6]),
                  head=list(il[3:6]), ex=ex['items'])]
    page['gen'] = dict(
        kind='delivery', locale=u['locale'], currency=u['currency'], decComma=u['decComma'],
        sign=[['contr', t['sign_contr']], ['cust', t['sign_cust']]], made=u['made'],
        doc=dict(title=t['doc_title'], no=u['no'], seller=t['seller'], buyer=t['buyer'], nr=u['nr']),
        ui=_ui(u, t), groups=groups, lists=lists, tax=[],
    )
    return _page(page, base, app, faq, example, 'delivery')


def receipt(*, base, u, t, ex, app, faq, example, tax=None, **page):
    """A payment receipt page: like delivery(), no line list, one signature pad (the person who received the
    money). `tax` (only where a rule on tax in a receipt was verified) adds a tax choice: the amount then
    contains the tax and the receipt prints the rate and the tax amount."""
    pay = [('amount', t['amount'], 'text', ex['amount'], ex['amount'], None),
           ('cur', u['cur'][0], 'sel', '', u['currency'], u['cur'][1]),
           ('words', t['words'][0], 'text', t['words'][1], '', None)]
    if tax:
        pay.append(('tax', tax['label'], 'tax', '', '', None))
    pay += [('purpose', t['purpose'][0], 'area', t['purpose'][1], ex['purpose'], None),
            ('method', t['method'], 'radio', '', 'cash', [(k, t['pm'][k]) for k in ('cash', 'bank', 'card')]),
            ('balance', t['balance'][0], 'text', t['balance'][1], '', None)]
    groups = [
        (t['g_b'], [('b_name', t['b_name'][0], 'text', t['b_name'][1], '', None),
                    ('b_addr', u['addr'][0], 'area', u['addr'][1], '', None)]),
        (t['g_s'], [('s_name', t['s_name'][0], 'text', t['s_name'][1], '', None),
                    ('s_addr', u['addr'][0], 'area', u['addr'][1], '', None),
                    ('s_contact', u['contact'][0], 'text', u['contact'][1], '', None)]),
        (t['g_pay'], pay),
        (t['g_doc'], [('number', t['number'][0], 'text', t['number'][1], t['number'][1], None),
                      ('date', t['date'], 'date', '', '', 0),
                      ('place', t['place'][0], 'text', t['place'][1], '', None)]),
        (t['g_end'], [('notes', t['notes'][0], 'area', t['notes'][1], '', None),
                      ('confirm', t['confirm'][0], 'area', '', t['confirm'][1], None),
                      ('signer_c', t['signer_c'][0], 'text', t['signer_c'][1], '', None)]),
        ('sign', t['g_sig']),
    ]
    page['gen'] = dict(
        kind='receipt', locale=u['locale'], currency=u['currency'], decComma=u['decComma'],
        sign=[['contr', t['sign_contr']]], made=u['made'],
        doc=dict(title=t['doc_title'], no=u['no'], seller=t['seller'], buyer=t['buyer'], amountH=t['amount_h'],
                 wordsL=t['words_l'], taxIncl=(tax or {}).get('incl', ''), tax=(tax or {}).get('name', ''),
                 pm=t['pm']),
        ui=_ui(u, t), groups=groups, lists=[], tax=(tax or {}).get('opts', []),
    )
    return _page(page, base, app, faq, example, 'receipt')


# ================================================================================================ German

_DE = dict(
    locale='de-DE', currency='EUR', decComma=True, no='Nr.', nr='Pos.',
    cur=('Währung', [('EUR', 'Euro (EUR)'), ('CHF', 'Franken (CHF)')]),
    addr=('Anschrift', 'Straße und Hausnummer\nPLZ und Ort'), contact=('Telefon oder E-Mail', 'name@example.com'),
    made='Erstellt mit Fixbill · deriverge.com/fixbill',
    print='Drucken oder als PDF speichern', reset='Neu beginnen',
    resetAsk='Alle Eingaben und Unterschriften löschen und das Beispiel wiederherstellen?',
    privacy='Ihre Eingaben bleiben im Browser (für den nächsten Besuch auf diesem Gerät gespeichert). '
            'Unterschriften werden nicht gespeichert und verschwinden beim Neuladen der Seite. Als PDF speichern '
            'Sie im Druckdialog mit „Als PDF speichern“.',
    remove='Zeile entfernen', sig_clear='Löschen',
    sig_hint='Mit dem Finger oder der Maus in das Feld schreiben. Ohne Unterschrift bleibt im Ausdruck eine Linie '
             'frei.',
)
_DE_APP_DOCS = ('Angebote und Rechnungen', 'Angebote, Rechnungen und Arbeitsberichte mit Unterschrift')

DE_LIEFERSCHEIN = delivery(
    id='de-lieferschein', lang='de', html_lang='de', path='de/lieferschein-vorlage/',
    phrase='Lieferschein Vorlage, Lieferschein online erstellen kostenlos',
    title='Lieferschein Vorlage kostenlos: online ausfüllen, als PDF speichern',
    desc='Kostenlose Lieferschein Vorlage zum Ausfüllen im Browser: Lieferant, Empfänger, Positionen mit Menge und '
         'ohne Preise, Empfangsbestätigung mit Unterschrift auf dem Bildschirm. Drucken oder als PDF speichern.',
    h1='Lieferschein Vorlage: online ausfüllen und als PDF speichern',
    lede='Tragen Sie ein, was Sie liefern, lassen Sie den Empfänger auf dem Handy oder Tablet unterschreiben und '
         'speichern Sie den Lieferschein als PDF. Ohne Anmeldung, Ihre Eingaben bleiben auf Ihrem Gerät.',
    jump='Lieferschein ausfüllen',
    card='Lieferschein Vorlage', card_text='Lieferschein ohne Preise, mit Empfangsbestätigung und Unterschrift. '
                                           'Als PDF.',
    base=DE, u=_DE,
    t=dict(
        g_s='Lieferant', g_b='Empfänger', g_doc='Lieferung', g_end='Empfangsbestätigung',
        g_sig='Unterschriften auf dem Bildschirm',
        s_name=('Firma oder Name', 'Muster Haustechnik'), b_name=('Name oder Firma', 'Name des Empfängers'),
        number=('Lieferschein-Nr.', 'LS-2026-0001'), date='Lieferdatum',
        oref=('Ihre Referenz', 'z. B. Bestellung 4711 vom 2. 12.'),
        site=('Lieferanschrift', 'Nur wenn sie von der Anschrift des Empfängers abweicht'),
        items=('Gelieferte Ware', 'Gelieferte Ware', 'Position hinzufügen', 'Bezeichnung', 'Menge', 'Einheit'),
        notes=('Bemerkungen', 'z. B. Teillieferung, Rest folgt nächste Woche'),
        confirm=('Text über der Unterschrift',
                 'Mit seiner Unterschrift bestätigt der Kunde den Erhalt der oben genannten Waren.'),
        signer=('Name des Empfängers in Druckschrift', 'Vor- und Nachname'), rdate='Erhalten am',
        doc_title='Lieferschein', seller='Lieferant', buyer='Empfänger',
        sign_contr='Unterschrift Lieferant', sign_cust='Unterschrift Empfänger',
        pads=[('cust', 'Unterschrift Empfänger'), ('contr', 'Unterschrift Lieferant (freiwillig)')],
        preview='Vorschau des Lieferscheins',
        noscript='Für die Vorlage wird JavaScript benötigt. Was in einen Lieferschein gehört, finden Sie weiter '
                 'unten.'),
    ex=dict(items=[['Fliesenkleber flexibel C2, 25 kg', '12', 'Sack'],
                   ['Bodenfliese 60 x 60 cm, anthrazit', '18,5', 'm²'],
                   ['Sanitär-Silikon grau', '6', 'Kartusche']]),
    example=[('Lieferant', 'Muster Haustechnik, Musterweg 3, 12345 Musterstadt'),
             ('Empfänger', 'Familie Beispiel, Beispielstraße 8, 12345 Musterstadt'),
             ('Lieferschein-Nr. und Lieferdatum', 'LS-2026-0001, 4.12.2026'),
             ('Ihre Referenz', 'Angebot 2026-118 vom 3.11.2026'),
             ('Positionen', '12 Sack Fliesenkleber, 18,5 m² Bodenfliesen, 6 Kartuschen Silikon'),
             ('Bemerkungen', 'Teillieferung, die Wandfliesen folgen am 11.12.'),
             ('Empfangsbestätigung', 'Anna Beispiel, erhalten am 4.12.2026, Unterschrift')],
    app=dict(now='Den Lieferschein füllen Sie hier im Browser aus. In der App Fixbill schreiben Sie {docs}:',
             docs=_DE_APP_DOCS,
             later='In der App Fixbill schreiben Sie Lieferscheine mit Unterschrift des Empfängers und machen daraus '
                   'mit einem Tippen die Rechnung:',
             h2=('Angebot und Rechnung direkt vom Handy', 'Lieferschein und Rechnung direkt vom Handy')),
    body='''
<h2>Was auf einen Lieferschein gehört</h2>
<ul>
<li>Lieferant mit Anschrift und Kontakt,</li>
<li>Empfänger, und die Lieferanschrift, wenn die Ware woanders hingeht,</li>
<li>Lieferschein-Nummer und Lieferdatum,</li>
<li>die Referenz des Kunden: Bestellnummer, Auftrag oder Angebot,</li>
<li>jede Position mit Bezeichnung, Menge und Einheit,</li>
<li>Hinweise wie „Teillieferung, Rest folgt“,</li>
<li>Name in Druckschrift, Datum und Unterschrift des Empfängers.</li>
</ul>
<p>Preise stehen in dieser Vorlage nicht: Der Lieferschein zeigt, was angekommen ist, die Preise kommen in die Rechnung.</p>

<h2>So füllen Sie den Lieferschein aus</h2>
<ol>
<li>Tragen Sie Ihre Firma einmal ein. Der Browser merkt sie sich für den nächsten Lieferschein.</li>
<li>Empfänger, Lieferdatum und die Bestellnummer des Kunden eintragen.</li>
<li>Jede Position in eine eigene Zeile: was, wie viel, in welcher Einheit (Stück, m², Sack, Rolle).</li>
<li>Bei der Übergabe prüft der Empfänger die Ware, schreibt seinen Namen und unterschreibt auf dem Bildschirm.</li>
<li>Drucken oder als PDF speichern und dem Kunden eine Kopie geben.</li>
</ol>

<h2>Beispiel</h2>
{example}
<p>Das Formular oben ist mit den Positionen dieses Beispiels vorausgefüllt. Mit dem × neben einer Zeile entfernen Sie sie.</p>

<h2>Vom Lieferschein zur Rechnung</h2>
<p>Nennen Sie in der Rechnung die Nummer des Lieferscheins, dann lässt sich jede Lieferung zuordnen. Dafür gibt es die <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage</a>. Den Preis vorab legen Sie im <a href="/fixbill/de/kostenvoranschlag-vorlage/">Kostenvoranschlag</a> fest, Arbeit vor Ort halten Sie im <a href="/fixbill/de/arbeitsbericht-vorlage/">Arbeitsbericht</a> fest. Zahlt der Kunde bar, schreiben Sie eine <a href="/fixbill/de/quittung-vorlage/">Quittung</a>.</p>
''',
    fine='Diese Vorlage ist ein Formular, um eine Lieferung festzuhalten. Sie ist keine Rechts- oder Steuerberatung. '
         'Stand Dezember 2026.',
    faq=[
        ('Wie bekomme ich einen leeren Lieferschein zum Ausfüllen von Hand?',
         'Entfernen Sie die Beispielpositionen mit dem × und lassen Sie die Felder leer. Im Ausdruck stehen dann '
         'leere Zeilen für die Ware und eine freie Linie für die Unterschrift. Als PDF gespeichert haben Sie so '
         'einen blanko Lieferschein.'),
        ('Kann ich die Vorlage als Kleinunternehmer nutzen?',
         'Ja. Auf dem Lieferschein stehen keine Preise und keine Steuer, er sieht für Kleinunternehmer also genauso '
         'aus wie für alle anderen.'),
        ('Ist die Vorlage wirklich kostenlos?',
         'Ja. Die Vorlage ist ohne Anmeldung und ohne Einschränkung kostenlos. Ihre Eingaben und Unterschriften '
         'verlassen den Browser nicht.'),
    ],
)

DE_QUITTUNG = receipt(
    id='de-quittung', lang='de', html_lang='de', path='de/quittung-vorlage/',
    phrase='Quittung Vorlage, Quittung online erstellen kostenlos, Quittung online ausfüllen',
    title='Quittung Vorlage kostenlos: online ausfüllen und ausdrucken (PDF)',
    desc='Quittung online erstellen, kostenlos und ohne Anmeldung: Betrag, Betrag in Worten, Zahlungsgrund, '
         'Zahlungsart, Unterschrift auf dem Bildschirm. Mit oder ohne MwSt. Ausdrucken oder als PDF speichern.',
    h1='Quittung Vorlage: online ausfüllen, ausdrucken oder als PDF speichern',
    lede='Wer hat wie viel wofür bezahlt: eintragen, auf dem Bildschirm unterschreiben, als PDF speichern oder '
         'ausdrucken. Die Quittung bestätigt eine Zahlung. Einen Kassenbeleg ersetzt sie nicht, wo das Gesetz einen '
         'verlangt.',
    jump='Quittung ausfüllen',
    card='Quittung Vorlage', card_text='Quittung über eine Zahlung, mit Betrag in Worten und Unterschrift. Als PDF.',
    base=DE, u=_DE,
    tax=dict(label='Umsatzsteuer', name='Umsatzsteuer', incl='Darin enthalten',
             opts=[('none', 'Ohne Ausweis der Umsatzsteuer', '', ''), ('19', 'Betrag enthält 19 % Umsatzsteuer', '', ''),
                   ('7', 'Betrag enthält 7 % Umsatzsteuer', '', '')]),
    t=dict(
        g_b='Erhalten von', g_s='Zahlungsempfänger', g_pay='Zahlung', g_doc='Quittung', g_end='Bestätigung',
        g_sig='Unterschrift auf dem Bildschirm',
        b_name=('Name oder Firma', 'Wer hat bezahlt?'), s_name=('Name oder Firma', 'Wer hat das Geld erhalten?'),
        amount='Betrag', words=('Betrag in Worten (freiwillig)', 'z. B. zweihundertvierzig Euro'),
        purpose=('Verwendungszweck', 'Wofür wurde bezahlt?'),
        method='Zahlungsart', pm=dict(cash='Bar', bank='Überweisung', card='Karte'),
        balance=('Offener Betrag (freiwillig)', 'z. B. bei einer Anzahlung'),
        number=('Quittungs-Nr.', 'Q-2026-001'), date='Datum', place=('Ort', 'z. B. Musterstadt'),
        notes=('Bemerkungen', ''), confirm=('Text über der Unterschrift', 'Betrag dankend erhalten.'),
        signer_c=('Name des Zahlungsempfängers in Druckschrift', 'Vor- und Nachname'),
        doc_title='Quittung', seller='Zahlungsempfänger', buyer='Erhalten von', amount_h='Erhaltener Betrag',
        words_l='In Worten:', sign_contr='Unterschrift Zahlungsempfänger',
        pads=[('contr', 'Unterschrift Zahlungsempfänger')],
        preview='Vorschau der Quittung',
        noscript='Für die Vorlage wird JavaScript benötigt. Was in eine Quittung gehört, finden Sie weiter unten.'),
    ex=dict(amount='240,00', purpose='Anzahlung für das Angebot 2026-118, Badsanierung'),
    example=[('Erhalten von', 'Anna Beispiel, Beispielstraße 8, 12345 Musterstadt'),
             ('Zahlungsempfänger', 'Muster Haustechnik, Musterweg 3, 12345 Musterstadt'),
             ('Betrag', '240,00 €, in Worten: zweihundertvierzig Euro'),
             ('Verwendungszweck', 'Anzahlung für das Angebot 2026-118, Badsanierung'),
             ('Zahlungsart', 'Bar'), ('Offener Betrag', '1.960,00 €'),
             ('Ort und Datum', 'Musterstadt, 4.12.2026'),
             ('Unterschrift', 'Max Muster, Betrag dankend erhalten')],
    app=dict(now='Die Quittung füllen Sie hier im Browser aus. In der App Fixbill schreiben Sie {docs}:',
             docs=_DE_APP_DOCS,
             later='In der App Fixbill erstellen Sie zu jeder erfassten Zahlung einer Rechnung die Quittung als PDF, '
                   'dazu Angebote und Rechnungen:',
             h2=('Angebot und Rechnung direkt vom Handy', 'Rechnung und Quittung direkt vom Handy')),
    body='''
<h2>Was auf eine Quittung gehört</h2>
<ul>
<li>wer bezahlt hat und wer das Geld erhalten hat,</li>
<li>der Betrag mit Währung, auf Wunsch auch in Worten,</li>
<li>wofür bezahlt wurde, zum Beispiel die Rechnungs- oder Angebotsnummer,</li>
<li>Ort und Datum der Zahlung und die Zahlungsart,</li>
<li>bei einer Teilzahlung der Betrag, der noch offen ist,</li>
<li>Name und Unterschrift dessen, der das Geld erhalten hat.</li>
</ul>
<p>Die Quittung bestätigt, dass Geld geflossen ist. Sie ersetzt keinen Kassenbeleg, wo das Gesetz einen verlangt, und keine Rechnung.</p>

<h2>Was das Gesetz sagt</h2>
<p>Wer eine Zahlung erhält, muss auf Verlangen eine Quittung ausstellen: „Der Gläubiger hat gegen Empfang der Leistung auf Verlangen ein schriftliches Empfangsbekenntnis (Quittung) zu erteilen“ (§ 368 Satz 1 BGB). Die Kosten der Quittung trägt der Schuldner, sofern sich aus dem Rechtsverhältnis zwischen beiden nichts anderes ergibt (§ 369 Abs. 1 BGB).</p>

<h2>Quittung mit oder ohne MwSt.</h2>
<p>Zwischen Privatleuten wählen Sie „Ohne Ausweis der Umsatzsteuer“. Soll die Quittung zugleich als Rechnung über einen Kleinbetrag dienen, also mit einem Gesamtbetrag von höchstens 250 Euro, muss sie nach § 33 UStDV mindestens enthalten:</p>
<ul>
<li>den vollständigen Namen und die vollständige Anschrift des leistenden Unternehmers,</li>
<li>das Ausstellungsdatum,</li>
<li>Menge und Art der gelieferten Gegenstände oder Umfang und Art der Leistung,</li>
<li>das Entgelt und den Steuerbetrag in einer Summe und den Steuersatz, oder bei einer Steuerbefreiung einen Hinweis darauf.</li>
</ul>
<p>Wählen Sie dafür 19 % oder 7 %: Die Quittung zeigt dann den Bruttobetrag, den Steuersatz und die enthaltene Steuer. Eine Steuerbefreiung tragen Sie in die Bemerkungen ein. Ob Ihr Fall unter § 33 UStDV fällt, klären Sie mit Ihrem Steuerberater.</p>

<h2>So füllen Sie die Quittung aus</h2>
<ol>
<li>Wer bezahlt hat und wer das Geld erhält.</li>
<li>Betrag und Währung. Den Betrag in Worten schreiben Sie selbst, er wird nicht automatisch erzeugt.</li>
<li>Den Verwendungszweck so genau, dass man die Zahlung später zuordnen kann.</li>
<li>Zahlungsart, Ort und Datum, bei einer Anzahlung den offenen Betrag.</li>
<li>Unterschreiben, dann drucken oder als PDF speichern. Der Zahlende bekommt das Original.</li>
</ol>

<h2>Beispiel</h2>
{example}

<h2>Weitere Vorlagen</h2>
<p>Für die Rechnung gibt es die <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage</a>, für das Angebot den <a href="/fixbill/de/kostenvoranschlag-vorlage/">Kostenvoranschlag</a>, für Arbeit vor Ort den <a href="/fixbill/de/arbeitsbericht-vorlage/">Arbeitsbericht</a> und für Ware den <a href="/fixbill/de/lieferschein-vorlage/">Lieferschein</a>.</p>
''',
    fine='Diese Vorlage ist ein Formular, um eine Zahlung zu bestätigen. Sie ersetzt keinen Kassenbeleg, wo das '
         'Gesetz einen verlangt, und ist keine Rechts- oder Steuerberatung. Stand Dezember 2026.',
    faq=[
        ('Wie schreibe ich den Betrag in Worten?',
         'So, wie man ihn spricht, in einem Wort und klein: 240 Euro sind „zweihundertvierzig Euro“, Cent schreiben '
         'Sie dazu, zum Beispiel „zweihundertvierzig Euro und fünfzig Cent“. Die Vorlage übernimmt genau, was Sie '
         'eintippen.'),
        ('Kann ich die Quittung ohne MwSt. ausstellen?',
         'Ja. Wählen Sie „Ohne Ausweis der Umsatzsteuer“, dann steht auf der Quittung nur der Betrag. Das ist die '
         'übliche Quittung zwischen Privatleuten.'),
        ('Muss ich eine Quittung ausstellen?',
         'Wer eine Zahlung erhält, muss auf Verlangen eine schriftliche Quittung erteilen (§ 368 Satz 1 BGB).'),
        ('Ist die Vorlage wirklich kostenlos?',
         'Ja. Ohne Anmeldung und ohne Einschränkung. Ihre Eingaben und die Unterschrift verlassen den Browser '
         'nicht.'),
    ],
)

# ================================================================================================ Spanish

_ES = dict(
    locale='es-ES', currency='EUR', decComma=True, no='N.º', nr='N.º',
    cur=('Moneda', [('EUR', 'Euro (EUR)')]),
    addr=('Dirección', 'Calle y número\nCódigo postal y localidad'), contact=('Teléfono o e-mail', 'nombre@example.com'),
    made='Creado con Fixbill · deriverge.com/fixbill',
    print='Imprimir o guardar en PDF', reset='Empezar de nuevo',
    resetAsk='¿Borrar los datos y las firmas y volver al ejemplo?',
    privacy='Tus datos se quedan en el navegador (guardados para tu próxima visita en este dispositivo). Las firmas '
            'no se guardan y desaparecen al recargar la página. El PDF se guarda en el diálogo de impresión con '
            '«Guardar como PDF».',
    remove='Quitar línea', sig_clear='Borrar',
    sig_hint='Firma en el recuadro con el dedo o el ratón. Sin firma, el documento impreso deja una línea en '
             'blanco.',
)
_ES_APP_DOCS = ('presupuestos y facturas', 'presupuestos, facturas y partes de trabajo firmados')

ES_ALBARAN = delivery(
    id='es-albaran', lang='es', html_lang='es', path='es/albaran-online/',
    phrase='hacer albarán online gratis, crear albarán online gratis, plantilla albarán para rellenar',
    title='Hacer albarán online gratis: plantilla para rellenar e imprimir en PDF',
    desc='Crea un albarán online gratis en el navegador: proveedor, cliente, artículos con cantidad y sin precios, '
         'recibí conforme con firma en la pantalla. Imprímelo o guárdalo en PDF, sin registro.',
    h1='Hacer un albarán online gratis',
    lede='Escribe lo que entregas, deja que el cliente firme en el móvil o la tableta y guarda el albarán en PDF. '
         'Sin registro, tus datos se quedan en tu dispositivo.',
    jump='Rellenar el albarán',
    card='Albarán online', card_text='Albarán sin precios, con recibí conforme y firma del cliente. En PDF.',
    base=ES, u=_ES,
    t=dict(
        g_s='Proveedor', g_b='Cliente', g_doc='Entrega', g_end='Recibí conforme', g_sig='Firmas en la pantalla',
        s_name=('Empresa o nombre', 'Reformas García'), b_name=('Nombre o empresa', 'Nombre del cliente'),
        number=('N.º de albarán', 'ALB2026-0001'), date='Fecha de entrega',
        oref=('Referencia', 'Por ejemplo: pedido 4711 del 2 de diciembre'),
        site=('Dirección de entrega', 'Solo si no es la dirección del cliente'),
        items=('Mercancía entregada', 'Mercancía entregada', 'Añadir artículo', 'Descripción', 'Cantidad',
               'Unidad'),
        notes=('Observaciones', 'Por ejemplo: entrega parcial, el resto la semana que viene'),
        confirm=('Texto sobre la firma',
                 'Con su firma, el cliente confirma la recepción de la mercancía indicada arriba.'),
        signer=('Nombre de quien recibe', 'Nombre y apellidos'), rdate='Fecha de recepción',
        doc_title='Albarán', seller='Proveedor', buyer='Cliente',
        sign_contr='Firma del proveedor', sign_cust='Recibí conforme',
        pads=[('cust', 'Firma de quien recibe'), ('contr', 'Firma del proveedor (opcional)')],
        preview='Vista previa del albarán',
        noscript='La plantilla necesita JavaScript. Lo que debe llevar un albarán está más abajo.'),
    ex=dict(items=[['Cemento cola flexible C2, 25 kg', '12', 'saco'],
                   ['Baldosa porcelánica 60 x 60 cm, gris', '18,5', 'm²'],
                   ['Silicona sanitaria blanca', '6', 'cartucho']]),
    example=[('Proveedor', 'Reformas García, calle Mayor 3, 28001 Madrid'),
             ('Cliente', 'Laura Martín, calle del Sol 8, 28002 Madrid'),
             ('N.º de albarán y fecha', 'ALB2026-0001, 4 de diciembre de 2026'),
             ('Referencia', 'Presupuesto 2026-118 del 3 de noviembre'),
             ('Artículos', '12 sacos de cemento cola, 18,5 m² de baldosa, 6 cartuchos de silicona'),
             ('Observaciones', 'Entrega parcial, el azulejo de pared llega el 11 de diciembre'),
             ('Recibí conforme', 'Laura Martín, 4 de diciembre de 2026, firma')],
    app=dict(now='Este albarán se rellena aquí, en el navegador. En la app Fixbill haces {docs}:', docs=_ES_APP_DOCS,
             later='En la app Fixbill haces albaranes con la firma del cliente y los conviertes en factura con un '
                   'toque:',
             h2=('Presupuestos y facturas desde el móvil', 'Albaranes y facturas desde el móvil')),
    body='''
<h2>Qué lleva un albarán</h2>
<ul>
<li>el proveedor, con dirección y contacto,</li>
<li>el cliente y, si es otra, la dirección de entrega,</li>
<li>el número de albarán y la fecha de entrega,</li>
<li>la referencia del cliente: pedido, presupuesto u obra,</li>
<li>cada artículo con descripción, cantidad y unidad,</li>
<li>observaciones, como «entrega parcial»,</li>
<li>el nombre, la fecha y la firma de quien recibe la mercancía.</li>
</ul>
<p>Esta plantilla no lleva precios: el albarán dice qué se ha entregado, los precios van en la factura.</p>

<h2>Cómo rellenarlo</h2>
<ol>
<li>Escribe una vez los datos de tu empresa. El navegador los recuerda para el siguiente albarán.</li>
<li>Añade el cliente, la fecha de entrega y su número de pedido.</li>
<li>Un artículo por línea: qué, cuánto y en qué unidad (unidades, m², sacos, rollos).</li>
<li>Al entregar, el cliente revisa la mercancía, escribe su nombre y firma en la pantalla.</li>
<li>Imprime o guarda en PDF y dale una copia al cliente.</li>
</ol>

<h2>Ejemplo</h2>
{example}
<p>El formulario de arriba ya trae los artículos de este ejemplo. Con la × de cada línea la quitas.</p>

<h2>Del albarán a la factura</h2>
<p>Pon el número de albarán en la factura y cada entrega quedará localizada. Antes de empezar, el precio va en el <a href="/fixbill/es/modelo-presupuesto-obra/">presupuesto de obra</a>, y el trabajo del día en el <a href="/fixbill/es/parte-de-trabajo-plantilla/">parte de trabajo</a>. Si el cliente paga en efectivo, hazle un <a href="/fixbill/es/recibo-de-pago-para-rellenar/">recibo de pago</a>.</p>
''',
    fine='Esta plantilla es un formulario para dejar constancia de una entrega. No es asesoramiento jurídico ni '
         'fiscal. Actualizado en diciembre de 2026.',
    faq=[
        ('¿Puedo imprimir un albarán en blanco para rellenarlo a mano?',
         'Sí. Quita los artículos del ejemplo con la × y deja los campos vacíos. Al imprimir quedan líneas en '
         'blanco para la mercancía y una línea para la firma. Guardado en PDF, tienes una plantilla de albarán para '
         'imprimir.'),
        ('¿El albarán lleva precios?',
         'En esta plantilla no. El albarán sirve para confirmar qué mercancía se ha entregado; los precios van en la '
         'factura, donde puedes citar el número del albarán.'),
        ('¿Es gratis de verdad?',
         'Sí. Sin registro y sin límite, y lo que escribes y firmas no sale de tu navegador.'),
    ],
)

ES_RECIBO = receipt(
    id='es-recibo-pago', lang='es', html_lang='es', path='es/recibo-de-pago-para-rellenar/',
    phrase='recibo de pago para rellenar, hacer recibo online, recibo de pago pdf',
    title='Recibo de pago para rellenar online gratis: imprimir o guardar en PDF',
    desc='Haz un recibo de pago online, gratis y sin registro: importe, importe en letra, concepto, forma de pago y '
         'firma en la pantalla. Imprímelo o guárdalo en PDF.',
    h1='Recibo de pago para rellenar online',
    lede='Quién ha pagado, cuánto y por qué: rellénalo, fírmalo en la pantalla y guárdalo en PDF o imprímelo. El '
         'recibo confirma un pago. No sustituye a una factura ni a un ticket cuando la ley los exige.',
    jump='Rellenar el recibo',
    card='Recibo de pago', card_text='Recibo con importe en letra, concepto y firma. En PDF.',
    base=ES, u=_ES,
    t=dict(
        g_b='Recibido de', g_s='Quien cobra', g_pay='Pago', g_doc='Recibo', g_end='Confirmación',
        g_sig='Firma en la pantalla',
        b_name=('Nombre o empresa', '¿Quién ha pagado?'), s_name=('Nombre o empresa', '¿Quién ha cobrado?'),
        amount='Importe', words=('Importe en letra (opcional)', 'Por ejemplo: doscientos cuarenta euros'),
        purpose=('Concepto', '¿Qué se paga?'),
        method='Forma de pago', pm=dict(cash='Efectivo', bank='Transferencia bancaria', card='Tarjeta'),
        balance=('Pendiente (opcional)', 'Por ejemplo, tras un anticipo'),
        number=('N.º de recibo', 'R-2026-001'), date='Fecha', place=('Lugar', 'Por ejemplo: Madrid'),
        notes=('Observaciones', ''), confirm=('Texto sobre la firma', 'Recibí la cantidad indicada.'),
        signer_c=('Nombre de quien cobra', 'Nombre y apellidos'),
        doc_title='Recibo', seller='Quien cobra', buyer='Recibido de', amount_h='Importe recibido',
        words_l='Son:', sign_contr='Firma de quien cobra', pads=[('contr', 'Firma de quien cobra')],
        preview='Vista previa del recibo',
        noscript='La plantilla necesita JavaScript. Lo que debe llevar un recibo está más abajo.'),
    ex=dict(amount='240,00', purpose='Anticipo del presupuesto 2026-118, reforma del baño'),
    example=[('Recibido de', 'Laura Martín, calle del Sol 8, 28002 Madrid'),
             ('Quien cobra', 'Reformas García, calle Mayor 3, 28001 Madrid'),
             ('Importe', '240,00 €, son: doscientos cuarenta euros'),
             ('Concepto', 'Anticipo del presupuesto 2026-118, reforma del baño'),
             ('Forma de pago', 'Efectivo'), ('Pendiente', '1.960,00 €'),
             ('Lugar y fecha', 'Madrid, 4 de diciembre de 2026'),
             ('Firma', 'Javier García, recibí la cantidad indicada')],
    app=dict(now='Este recibo se rellena aquí, en el navegador. En la app Fixbill haces {docs}:', docs=_ES_APP_DOCS,
             later='En la app Fixbill sacas el recibo en PDF de cada pago registrado en una factura, además de '
                   'presupuestos y facturas:',
             h2=('Presupuestos y facturas desde el móvil', 'Facturas y recibos desde el móvil')),
    body='''
<h2>Qué lleva un recibo de pago</h2>
<ul>
<li>quién paga y quién cobra,</li>
<li>el importe con la moneda y, si quieres, en letra,</li>
<li>el concepto, por ejemplo el número de factura o de presupuesto,</li>
<li>el lugar, la fecha y la forma de pago,</li>
<li>si es un pago parcial, lo que queda pendiente,</li>
<li>el nombre y la firma de quien cobra.</li>
</ul>
<p>El recibo confirma que se ha pagado. No sustituye a una factura ni a un ticket cuando la ley los exige.</p>

<h2>Cómo rellenarlo</h2>
<ol>
<li>Quién paga y quién cobra.</li>
<li>El importe y la moneda. El importe en letra lo escribes tú, no se genera solo.</li>
<li>El concepto, con detalle suficiente para saber después qué se pagó.</li>
<li>Forma de pago, lugar y fecha, y lo pendiente si es un anticipo.</li>
<li>Firma, imprime o guarda en PDF. El original es para quien paga.</li>
</ol>

<h2>Ejemplo</h2>
{example}

<h2>Otras plantillas</h2>
<p>Para el precio de una obra está el <a href="/fixbill/es/modelo-presupuesto-obra/">presupuesto de obra</a>, para el trabajo del día el <a href="/fixbill/es/parte-de-trabajo-plantilla/">parte de trabajo</a> y para la mercancía el <a href="/fixbill/es/albaran-online/">albarán</a>.</p>
''',
    fine='Esta plantilla es un formulario para confirmar un pago. No sustituye a una factura ni a un ticket cuando '
         'la ley los exige, y no es asesoramiento jurídico ni fiscal. Actualizado en diciembre de 2026.',
    faq=[
        ('¿Cómo escribo el importe en letra?',
         'Como se dice en voz alta: 240 € son «doscientos cuarenta euros»; con céntimos, «doscientos cuarenta euros '
         'con cincuenta céntimos». La plantilla pone exactamente lo que escribes.'),
        ('¿Sirve para un pago en efectivo?',
         'Sí. Marca «Efectivo» como forma de pago. El recibo deja constancia del pago, pero no sustituye a una '
         'factura ni a un ticket cuando la ley los exige.'),
        ('¿Es gratis de verdad?',
         'Sí. Sin registro y sin límite, y lo que escribes y firmas no sale de tu navegador.'),
    ],
)

# ================================================================================================ Italian

_IT = dict(
    locale='it-IT', currency='EUR', decComma=True, no='N.', nr='N.',
    cur=('Valuta', [('EUR', 'Euro (EUR)'), ('CHF', 'Franco svizzero (CHF)')]),
    addr=('Indirizzo', 'Via e numero civico\nCAP e città'), contact=('Telefono o e-mail', 'nome@example.com'),
    made='Creato con Fixbill · deriverge.com/fixbill',
    print='Stampa o salva in PDF', reset='Ricomincia',
    resetAsk="Cancellare i dati inseriti e la firma e tornare all'esempio?",
    privacy='I dati restano nel tuo browser (salvati per la prossima visita su questo dispositivo). La firma non '
            'viene salvata e sparisce quando ricarichi la pagina. Il PDF si salva dalla finestra di stampa con '
            '«Salva come PDF».',
    remove='Rimuovi riga', sig_clear='Cancella',
    sig_hint='Firma nel riquadro con il dito o il mouse. Senza firma, nella stampa resta una riga vuota.',
)

IT_RICEVUTA = receipt(
    id='it-ricevuta', lang='it', html_lang='it', path='it/ricevuta-generica-non-fiscale/',
    phrase='ricevuta generica non fiscale, ricevuta di pagamento tra privati pdf, ricevuta da stampare',
    title='Ricevuta generica non fiscale: modello da compilare e stampare in PDF',
    desc='Ricevuta di pagamento generica, non fiscale, da compilare nel browser: importo, importo in lettere, causale, '
         'modalità di pagamento e firma sullo schermo. Gratis, da stampare o salvare in PDF.',
    h1='Ricevuta generica non fiscale da compilare',
    lede='Chi ha pagato, quanto e per cosa: compila, firma sullo schermo e salva in PDF o stampa. La ricevuta '
         'conferma un pagamento. Non sostituisce scontrino, documento commerciale o fattura dove la legge li '
         'richiede.',
    jump='Compila la ricevuta',
    card='Ricevuta di pagamento', card_text='Ricevuta generica non fiscale con importo in lettere e firma. In PDF.',
    base=IT, u=_IT,
    t=dict(
        g_b='Ricevuto da', g_s='Chi riceve il pagamento', g_pay='Pagamento', g_doc='Ricevuta', g_end='Conferma',
        g_sig='Firma sullo schermo',
        b_name=('Nome o ditta', 'Chi ha pagato?'), s_name=('Nome o ditta', 'Chi ha ricevuto il denaro?'),
        amount='Importo', words=('Importo in lettere (facoltativo)', 'Per esempio: duecentoquaranta euro'),
        purpose=('Causale', 'Per cosa è stato pagato?'),
        method='Modalità di pagamento', pm=dict(cash='Contanti', bank='Bonifico bancario', card='Carta'),
        balance=('Da pagare (facoltativo)', 'Per esempio dopo un acconto'),
        number=('Ricevuta n.', 'R-2026-001'), date='Data', place=('Luogo', 'Per esempio: Milano'),
        notes=('Note', ''), confirm=('Testo sopra la firma', "Per quietanza dell'importo indicato."),
        signer_c=('Nome di chi riceve il pagamento', 'Nome e cognome'),
        doc_title='Ricevuta di pagamento', seller='Chi riceve il pagamento', buyer='Ricevuto da',
        amount_h='Importo ricevuto', words_l='In lettere:', sign_contr='Firma di chi riceve il pagamento',
        pads=[('contr', 'Firma di chi riceve il pagamento')],
        preview='Anteprima della ricevuta',
        noscript='Il modello richiede JavaScript. Cosa scrivere nella ricevuta è descritto più sotto.'),
    ex=dict(amount='240,00', purpose='Acconto sul preventivo 2026-118, rifacimento bagno'),
    example=[('Ricevuto da', 'Laura Bianchi, via Roma 8, 20121 Milano'),
             ('Chi riceve il pagamento', 'Marco Rossi, via Verdi 3, 20122 Milano'),
             ('Importo', '240,00 €, in lettere: duecentoquaranta euro'),
             ('Causale', 'Acconto sul preventivo 2026-118, rifacimento bagno'),
             ('Modalità di pagamento', 'Contanti'), ('Da pagare', '1.960,00 €'),
             ('Luogo e data', 'Milano, 4 dicembre 2026'),
             ('Firma', "Marco Rossi, per quietanza dell'importo indicato")],
    app=dict(now="Questa ricevuta si compila qui, nel browser. Con l'app Fixbill fai {docs}:",
             docs=('preventivi e fatture', 'preventivi, fatture e rapportini firmati'),
             later="Con l'app Fixbill crei in PDF la ricevuta di ogni pagamento registrato su una fattura, oltre a "
                   "preventivi e fatture:",
             h2=('Preventivi e fatture dal telefono', 'Fatture e ricevute dal telefono')),
    body='''
<h2>Cosa scrivere nella ricevuta</h2>
<ul>
<li>chi paga e chi riceve il pagamento,</li>
<li>l'importo con la valuta e, se vuoi, in lettere,</li>
<li>la causale, per esempio il numero del preventivo o della fattura,</li>
<li>luogo, data e modalità di pagamento,</li>
<li>se è un acconto, quanto resta da pagare,</li>
<li>nome e firma di chi riceve il denaro.</li>
</ul>
<p>Questa ricevuta conferma che un pagamento è avvenuto. Non è un documento fiscale: non sostituisce scontrino, documento commerciale o fattura dove la legge li richiede.</p>

<h2>Cosa dice il Codice civile</h2>
<p>Chi riceve un pagamento deve rilasciare la ricevuta se il debitore la chiede: «Il creditore che riceve il pagamento deve, a richiesta e a spese del debitore, rilasciare quietanza» (art. 1199, primo comma, Codice civile).</p>

<h2>Come si compila</h2>
<ol>
<li>Chi paga e chi riceve.</li>
<li>Importo e valuta. L'importo in lettere lo scrivi tu, non viene generato in automatico.</li>
<li>La causale, abbastanza precisa da capire dopo a cosa si riferisce il pagamento.</li>
<li>Modalità di pagamento, luogo e data, e quanto resta da pagare se è un acconto.</li>
<li>Firma, poi stampa o salva in PDF. L'originale va a chi ha pagato.</li>
</ol>

<h2>Esempio</h2>
{example}

<h2>Altri modelli</h2>
<p>Per il prezzo dei lavori c'è il <a href="/fixbill/it/modello-preventivo-edile/">modello di preventivo</a>, per il lavoro del giorno il <a href="/fixbill/it/rapportino-di-lavoro-modello/">rapportino di lavoro</a> e per la consegna dei lavori il <a href="/fixbill/it/verbale-fine-lavori-fac-simile/">verbale di fine lavori</a>.</p>
''',
    fine='Questo modello è un modulo per confermare un pagamento. Non sostituisce scontrino, documento commerciale o '
         'fattura dove la legge li richiede, e non è una consulenza legale o fiscale. Aggiornato a dicembre 2026.',
    faq=[
        ('Va bene per un pagamento tra privati?',
         'Sì. Scrivi i due nomi, l’importo e la causale e firma. La ricevuta conferma il pagamento tra le due '
         'persone.'),
        ("Come scrivo l'importo in lettere?",
         'Come si legge: 240 € sono «duecentoquaranta euro»; con i centesimi, per esempio «duecentoquaranta euro e '
         'cinquanta centesimi» oppure «duecentoquaranta/50». Il modello riporta esattamente quello che scrivi.'),
        ('È davvero gratis?',
         'Sì. Senza registrazione e senza limiti, e quello che scrivi e firmi non esce dal tuo browser.'),
    ],
)

# ================================================================================================ French

_FR = dict(
    locale='fr-FR', currency='EUR', decComma=True, no='N°', nr='N°',
    cur=('Devise', [('EUR', 'Euro (EUR)'), ('CHF', 'Franc suisse (CHF)')]),
    addr=('Adresse', 'Rue et numéro\nCode postal et ville'), contact=('Téléphone ou e-mail', 'nom@example.com'),
    made='Créé avec Fixbill · deriverge.com/fixbill',
    print='Imprimer ou enregistrer en PDF', reset='Recommencer',
    resetAsk="Effacer les données saisies et les signatures et revenir à l'exemple ?",
    privacy='Vos données restent dans votre navigateur (gardées pour votre prochaine visite sur cet appareil). Les '
            'signatures ne sont pas enregistrées et disparaissent quand vous rechargez la page. Pour le PDF, '
            'choisissez « Enregistrer au format PDF » dans la fenêtre d\'impression.',
    remove='Supprimer la ligne', sig_clear='Effacer',
    sig_hint='Signez dans le cadre avec le doigt ou la souris. Sans signature, le document imprimé garde une ligne '
             'vide.',
)
_FR_APP_DOCS = ('vos devis et vos factures', "vos devis, vos factures et vos bons d'intervention signés")

FR_BON_LIVRAISON = delivery(
    id='fr-bon-livraison', lang='fr', html_lang='fr', path='fr/bon-de-livraison-vierge/',
    phrase='bon de livraison vierge, bon de livraison vierge pdf, bon de livraison exemple',
    title='Bon de livraison vierge gratuit : à remplir en ligne, imprimer ou PDF',
    desc='Bon de livraison gratuit à remplir dans le navigateur : fournisseur, client, articles avec quantité et '
         'sans prix, reçu conforme signé sur l\'écran. À imprimer ou enregistrer en PDF, vierge ou rempli.',
    h1='Bon de livraison vierge à remplir en ligne',
    lede='Notez ce que vous livrez, faites signer le client sur le téléphone ou la tablette et enregistrez le bon '
         'de livraison en PDF. Sans inscription, vos données restent sur votre appareil.',
    jump='Remplir le bon de livraison',
    card='Bon de livraison vierge', card_text='Bon de livraison sans prix, avec reçu conforme et signature. En PDF.',
    base=FR, u=_FR,
    t=dict(
        g_s='Fournisseur', g_b='Client', g_doc='Livraison', g_end='Reçu conforme', g_sig="Signatures sur l'écran",
        s_name=('Entreprise ou nom', 'Martin Rénovation'), b_name=('Nom ou entreprise', 'Nom du client'),
        number=('N° de bon de livraison', 'BL2026-0001'), date='Date de livraison',
        oref=('Référence', 'Par exemple : commande 4711 du 2 décembre'),
        site=('Adresse de livraison', "Seulement si ce n'est pas l'adresse du client"),
        items=('Marchandises livrées', 'Marchandises livrées', 'Ajouter un article', 'Désignation', 'Quantité',
               'Unité'),
        notes=('Remarques', 'Par exemple : livraison partielle, le reste la semaine prochaine'),
        confirm=('Texte au-dessus de la signature',
                 'Par sa signature, le client confirme la réception des marchandises indiquées ci-dessus.'),
        signer=('Nom de la personne qui reçoit', 'Prénom et nom'), rdate='Reçu le',
        doc_title='Bon de livraison', seller='Fournisseur', buyer='Client',
        sign_contr='Signature du fournisseur', sign_cust='Reçu conforme',
        pads=[('cust', 'Signature de la personne qui reçoit'), ('contr', 'Signature du fournisseur (facultatif)')],
        preview='Aperçu du bon de livraison',
        noscript='Le modèle a besoin de JavaScript. Le contenu d\'un bon de livraison est décrit plus bas.'),
    ex=dict(items=[['Mortier colle C2, sac de 25 kg', '12', 'sac'],
                   ['Carrelage grès cérame 60 x 60 cm, anthracite', '18,5', 'm²'],
                   ['Silicone sanitaire gris', '6', 'cartouche']]),
    example=[('Fournisseur', 'Martin Rénovation, 3 rue des Lilas, 69001 Lyon'),
             ('Client', 'Claire Durand, 8 avenue Foch, 69006 Lyon'),
             ('N° et date de livraison', 'BL2026-0001, 4 décembre 2026'),
             ('Référence', 'Devis 2026-118 du 3 novembre'),
             ('Articles', '12 sacs de mortier colle, 18,5 m² de carrelage, 6 cartouches de silicone'),
             ('Remarques', 'Livraison partielle, la faïence arrive le 11 décembre'),
             ('Reçu conforme', 'Claire Durand, 4 décembre 2026, signature')],
    app=dict(now="Ce bon de livraison se remplit ici, dans le navigateur. L'application Fixbill fait {docs} :",
             docs=_FR_APP_DOCS,
             later="L'application Fixbill fait vos bons de livraison signés par le client et les transforme en "
                   "facture d'un geste :",
             h2=('Devis et factures depuis votre téléphone', 'Bons de livraison et factures depuis votre téléphone')),
    body='''
<h2>Ce que contient un bon de livraison</h2>
<ul>
<li>le fournisseur, avec adresse et contact,</li>
<li>le client et, si elle est différente, l'adresse de livraison,</li>
<li>le numéro du bon et la date de livraison,</li>
<li>la référence du client : commande, devis ou chantier,</li>
<li>chaque article avec désignation, quantité et unité,</li>
<li>les remarques, par exemple « livraison partielle »,</li>
<li>le nom, la date et la signature de la personne qui reçoit.</li>
</ul>
<p>Ce modèle ne contient pas de prix : le bon de livraison dit ce qui a été livré, les prix figurent sur la facture.</p>

<h2>Comment le remplir</h2>
<ol>
<li>Saisissez une fois votre entreprise. Le navigateur la garde pour le prochain bon.</li>
<li>Ajoutez le client, la date de livraison et son numéro de commande.</li>
<li>Un article par ligne : quoi, combien, dans quelle unité (pièce, m², sac, rouleau).</li>
<li>À la livraison, le client vérifie la marchandise, écrit son nom et signe sur l'écran.</li>
<li>Imprimez ou enregistrez en PDF et donnez une copie au client.</li>
</ol>

<h2>Exemple</h2>
{example}
<p>Le formulaire plus haut est déjà rempli avec les articles de cet exemple. La × de chaque ligne la supprime.</p>

<h2>Du bon de livraison à la facture</h2>
<p>Reportez le numéro du bon de livraison sur la facture. Pour la facture, il y a le <a href="/fixbill/fr/facture-auto-entrepreneur/">modèle de facture</a>, pour le prix avant les travaux le <a href="/fixbill/fr/modele-devis-artisan/">modèle de devis</a>, et pour le travail sur place le <a href="/fixbill/fr/bon-intervention-modele/">bon d'intervention</a>. Si le client paie en espèces, faites-lui un <a href="/fixbill/fr/recu-de-paiement-modele/">reçu de paiement</a>.</p>
''',
    fine='Ce modèle est un formulaire pour garder une trace d\'une livraison. Ce n\'est pas un conseil juridique ou '
         'fiscal. Mis à jour en décembre 2026.',
    faq=[
        ('Comment obtenir un bon de livraison vierge à imprimer ?',
         'Supprimez les articles de l\'exemple avec la × et laissez les champs vides. Le document imprimé garde '
         'alors des lignes vides pour les articles et une ligne pour la signature. Enregistré en PDF, vous avez un bon de '
         'livraison vierge.'),
        ('Le bon de livraison doit-il indiquer les prix ?',
         'Pas dans ce modèle. Il sert à confirmer ce qui a été livré ; les prix vont sur la facture, qui peut '
         'reprendre le numéro du bon.'),
        ('Le modèle est-il vraiment gratuit ?',
         'Oui. Sans inscription et sans limite, et ce que vous saisissez et signez ne quitte pas votre navigateur.'),
    ],
)

FR_RECU = receipt(
    id='fr-recu-paiement', lang='fr', html_lang='fr', path='fr/recu-de-paiement-modele/',
    phrase='reçu de paiement modèle gratuit, reçu de paiement pdf gratuit, reçu de paiement en espèces',
    title='Reçu de paiement : modèle gratuit à remplir, imprimer ou PDF',
    desc='Modèle de reçu de paiement gratuit à remplir dans le navigateur : montant, montant en lettres, objet, mode '
         'de paiement, espèces ou virement, signature sur l\'écran. À imprimer ou enregistrer en PDF.',
    h1='Reçu de paiement : modèle gratuit à remplir',
    lede='Qui a payé, combien et pour quoi : remplissez, signez sur l\'écran, enregistrez en PDF ou imprimez. Le '
         'reçu confirme un paiement. Il ne remplace pas une facture ni un ticket de caisse lorsque la loi en exige '
         'un.',
    jump='Remplir le reçu',
    card='Reçu de paiement modèle', card_text='Reçu avec montant en lettres, objet du paiement et signature. En PDF.',
    base=FR, u=_FR,
    t=dict(
        g_b='Reçu de', g_s='Bénéficiaire du paiement', g_pay='Paiement', g_doc='Reçu', g_end='Confirmation',
        g_sig="Signature sur l'écran",
        b_name=('Nom ou entreprise', 'Qui a payé ?'), s_name=('Nom ou entreprise', "Qui a reçu l'argent ?"),
        amount='Montant', words=('Montant en lettres (facultatif)', 'Par exemple : deux cent quarante euros'),
        purpose=('Objet du paiement', 'Pour quoi ce paiement ?'),
        method='Mode de paiement', pm=dict(cash='Espèces', bank='Virement bancaire', card='Carte'),
        balance=('Reste à payer (facultatif)', 'Par exemple après un acompte'),
        number=('N° de reçu', 'R-2026-001'), date='Date', place=('Lieu', 'Par exemple : Lyon'),
        notes=('Remarques', ''), confirm=('Texte au-dessus de la signature', 'Pour acquit de la somme indiquée.'),
        signer_c=('Nom du bénéficiaire', 'Prénom et nom'),
        doc_title='Reçu de paiement', seller='Bénéficiaire du paiement', buyer='Reçu de', amount_h='Montant reçu',
        words_l='En lettres :', sign_contr='Signature du bénéficiaire', pads=[('contr', 'Signature du bénéficiaire')],
        preview='Aperçu du reçu',
        noscript='Le modèle a besoin de JavaScript. Le contenu d\'un reçu de paiement est décrit plus bas.'),
    ex=dict(amount='240,00', purpose='Acompte sur le devis 2026-118, rénovation de salle de bains'),
    example=[('Reçu de', 'Claire Durand, 8 avenue Foch, 69006 Lyon'),
             ('Bénéficiaire', 'Martin Rénovation, 3 rue des Lilas, 69001 Lyon'),
             ('Montant', '240,00 €, en lettres : deux cent quarante euros'),
             ('Objet', 'Acompte sur le devis 2026-118, rénovation de salle de bains'),
             ('Mode de paiement', 'Espèces'), ('Reste à payer', '1 960,00 €'),
             ('Lieu et date', 'Lyon, 4 décembre 2026'),
             ('Signature', 'Paul Martin, pour acquit de la somme indiquée')],
    app=dict(now="Ce reçu se remplit ici, dans le navigateur. L'application Fixbill fait {docs} :",
             docs=_FR_APP_DOCS,
             later="L'application Fixbill crée en PDF le reçu de chaque paiement enregistré sur une facture, en plus "
                   "de vos devis et factures :",
             h2=('Devis et factures depuis votre téléphone', 'Factures et reçus depuis votre téléphone')),
    body='''
<h2>Ce que contient un reçu de paiement</h2>
<ul>
<li>qui paie et qui reçoit l'argent,</li>
<li>le montant avec la devise et, si vous voulez, en lettres,</li>
<li>l'objet du paiement, par exemple le numéro du devis ou de la facture,</li>
<li>le lieu, la date et le mode de paiement : espèces, virement ou carte,</li>
<li>pour un acompte, ce qui reste à payer,</li>
<li>le nom et la signature de la personne qui reçoit l'argent.</li>
</ul>
<p>Le reçu confirme qu'un paiement a eu lieu. Il ne remplace pas une facture ni un ticket de caisse lorsque la loi en exige un.</p>

<h2>Comment le remplir</h2>
<ol>
<li>Qui paie et qui reçoit.</li>
<li>Le montant et la devise. Le montant en lettres, vous l'écrivez vous-même : il n'est pas généré.</li>
<li>L'objet du paiement, assez précis pour savoir plus tard à quoi il correspond.</li>
<li>Le mode de paiement, le lieu et la date, et le reste à payer pour un acompte.</li>
<li>Signez, puis imprimez ou enregistrez en PDF. L'original va à la personne qui a payé.</li>
</ol>

<h2>Exemple</h2>
{example}

<h2>Autres modèles</h2>
<p>Pour la facture, il y a le <a href="/fixbill/fr/facture-auto-entrepreneur/">modèle de facture</a>, pour le prix des travaux le <a href="/fixbill/fr/modele-devis-artisan/">modèle de devis</a>, pour le travail sur place le <a href="/fixbill/fr/bon-intervention-modele/">bon d'intervention</a> et pour la marchandise le <a href="/fixbill/fr/bon-de-livraison-vierge/">bon de livraison</a>.</p>
''',
    fine='Ce modèle est un formulaire pour confirmer un paiement. Il ne remplace pas une facture ni un ticket de '
         'caisse lorsque la loi en exige un, et ce n\'est pas un conseil juridique ou fiscal. Mis à jour en décembre '
         '2026.',
    faq=[
        ('Peut-on faire un reçu pour un paiement en espèces ?',
         'Oui. Choisissez « Espèces » comme mode de paiement. Le reçu garde une trace du paiement, mais il ne '
         'remplace pas une facture ni un ticket de caisse lorsque la loi en exige un.'),
        ('Comment écrire le montant en lettres ?',
         'Comme on le dit : 240 € font « deux cent quarante euros » ; avec des centimes, « deux cent quarante euros '
         'et cinquante centimes ». Le modèle reprend exactement ce que vous tapez.'),
        ('Le modèle est-il vraiment gratuit ?',
         'Oui. Sans inscription et sans limite, et ce que vous saisissez et signez ne quitte pas votre navigateur.'),
    ],
)

# ================================================================================================ English (UK)

_GB = dict(
    locale='en-GB', currency='GBP', decComma=False, no='No.', nr='#',
    cur=('Currency', [('GBP', 'Pound (GBP)'), ('EUR', 'Euro (EUR)')]),
    addr=('Address', 'Street\nTown and postcode'), contact=('Phone or e-mail', 'name@example.com'),
    made='Created with Fixbill · deriverge.com/fixbill',
    print='Print or save as PDF', reset='Start again',
    resetAsk='Clear what you typed and the signatures, and bring back the example?',
    privacy='Your details stay in your browser (kept for your next visit on this device). Signatures are never '
            'saved and disappear when you reload the page. To get a PDF, choose “Save as PDF” in the print dialog.',
    remove='Remove line', sig_clear='Clear',
    sig_hint='Sign in the box with a finger or the mouse. Without a signature, the printout keeps an empty line.',
)
_GB_APP_DOCS = ('quotes and invoices', 'quotes, invoices and signed job sheets')

GB_DELIVERY = delivery(
    id='en-gb-delivery-note', lang='en-gb', html_lang='en-GB', path='en-gb/delivery-note-template/',
    phrase='delivery note template (free, uk, pdf, editable)',
    title='Delivery Note Template (UK): Free, Editable, Save as PDF',
    desc='Free delivery note template you fill in in the browser: supplier, customer, items with quantity and no '
         'prices, received by name, date and signature on screen. Print it or save it as a PDF.',
    h1='Delivery note template, free and editable',
    lede='List what you deliver, let the customer sign on your phone or tablet and save the delivery note as a '
         'PDF. No sign-up, your details stay on your device.',
    jump='Fill in the delivery note',
    card='Delivery note template (UK)', card_text='Delivery note without prices, with a signed “received by” block. '
                                                  'Save as a PDF.',
    base=GB, u=_GB,
    t=dict(
        g_s='Supplier', g_b='Customer', g_doc='Delivery', g_end='Received by', g_sig='Signatures on screen',
        s_name=('Your name or business name', 'J. Smith Building Supplies'),
        b_name=('Customer name', 'Customer name'),
        number=('Delivery note number', 'DN-2026-0001'), date='Delivery date',
        oref=('Your reference', 'For example: order 4711 of 2 December'),
        site=('Delivery address', 'Only if it is not the customer address'),
        items=('Goods delivered', 'Goods delivered', 'Add an item', 'Description', 'Qty', 'Unit'),
        notes=('Notes', 'For example: part delivery, the rest follows next week'),
        confirm=('Text above the signature', 'By signing, the customer confirms receipt of the goods listed above.'),
        signer=('Received by (printed name)', 'Printed name'), rdate='Date received',
        doc_title='Delivery note', seller='Supplier', buyer='Customer',
        sign_contr='Supplier signature', sign_cust='Received by',
        pads=[('cust', 'Customer signature'), ('contr', 'Supplier signature (optional)')],
        preview='Delivery note preview',
        noscript='The template needs JavaScript. What to put on a delivery note is listed below.'),
    ex=dict(items=[['Flexible tile adhesive, 20 kg', '12', 'bag'],
                   ['Porcelain floor tile 600 x 600 mm, grey', '18.5', 'm²'],
                   ['Sanitary silicone, white', '6', 'tube']]),
    example=[('Supplier', 'J. Smith Building Supplies, 3 Mill Lane, Leeds LS1 4AB'),
             ('Customer', 'Sarah Jones, 8 Park Road, Leeds LS6 2CD'),
             ('Delivery note number and date', 'DN-2026-0001, 4 December 2026'),
             ('Your reference', 'Quote Q-0118 of 3 November'),
             ('Items', '12 bags of tile adhesive, 18.5 m² of floor tiles, 6 tubes of silicone'),
             ('Notes', 'Part delivery, wall tiles to follow on 11 December'),
             ('Received by', 'Sarah Jones, 4 December 2026, signature')],
    app=dict(now='This delivery note runs in your browser. The Fixbill app writes your {docs}:', docs=_GB_APP_DOCS,
             later='The Fixbill app writes delivery notes signed by the customer and turns them into the invoice '
                   'with one tap:',
             h2=('Quotes and invoices from your phone', 'Delivery notes and invoices from your phone')),
    body='''
<h2>What to put on a delivery note</h2>
<ul>
<li>your business name, address and contact details,</li>
<li>the customer and, if different, the delivery address,</li>
<li>a delivery note number and the delivery date,</li>
<li>the customer's reference: order number, quote or job,</li>
<li>each item with a description, quantity and unit,</li>
<li>notes such as “part delivery, rest to follow”,</li>
<li>the printed name, date and signature of the person who receives the goods.</li>
</ul>
<p>This template has no prices: the delivery note shows what arrived, and the prices go on the invoice.</p>

<h2>How to fill it in</h2>
<ol>
<li>Enter your business once. The browser remembers it for the next delivery note.</li>
<li>Add the customer, the delivery date and their order number.</li>
<li>One item per line: what, how many, which unit (each, m², bag, roll).</li>
<li>On delivery the customer checks the goods, prints their name and signs on the screen.</li>
<li>Print it or save it as a PDF and give the customer a copy.</li>
</ol>

<h2>Example</h2>
{example}
<p>The form above already holds the items of this example. Remove a line with the × next to it.</p>

<h2>From delivery note to invoice</h2>
<p>Put the delivery note number on the invoice so every delivery can be traced. For the invoice there is the <a href="/fixbill/en-gb/tradesman-invoice-template/">tradesman invoice template</a>, for the price up front the <a href="/fixbill/en-gb/builders-quote-template/">builders quote template</a>, and work on site goes on a <a href="/fixbill/en-gb/job-sheet-template/">job sheet</a>. When a customer pays you in cash, give them a <a href="/fixbill/en-gb/receipt-of-payment-template/">receipt of payment</a>.</p>
''',
    fine='This template is a form to record a delivery. It is general information, not legal or tax advice. Last '
         'checked December 2026.',
    faq=[
        ('Can I print a blank delivery note to fill in by hand?',
         'Yes. Remove the example items with the × and leave the fields empty. The printout then keeps empty lines '
         'for the goods and a line for the signature. Saved as a PDF, that is your blank delivery note.'),
        ('Should a delivery note show prices?',
         'Not in this template. It confirms what was delivered; the prices go on the invoice, which can quote the '
         'delivery note number.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

GB_RECEIPT = receipt(
    id='en-gb-receipt', lang='en-gb', html_lang='en-GB', path='en-gb/receipt-of-payment-template/',
    phrase='receipt of payment template, payment receipt template uk',
    title='Receipt of Payment Template (UK): Free, Fill In Online, Save as PDF',
    desc='Free receipt of payment template you fill in online: amount, amount in words, what it is for, cash, bank '
         'transfer or card, and a signature on screen. Print it or save it as a PDF.',
    h1='Receipt of payment template',
    lede='Who paid, how much and what for: fill it in, sign on the screen, then print it or save it as a PDF. The '
         'receipt confirms a payment. It does not replace an invoice or a till receipt where the law requires one.',
    jump='Fill in the receipt',
    card='Receipt of payment template (UK)', card_text='Payment receipt with amount in words and signature. Save as '
                                                       'a PDF.',
    base=GB, u=_GB,
    t=dict(
        g_b='Received from', g_s='Received by', g_pay='Payment', g_doc='Receipt', g_end='Confirmation',
        g_sig='Signature on screen',
        b_name=('Name or business name', 'Who paid?'), s_name=('Name or business name', 'Who received the money?'),
        amount='Amount', words=('Amount in words (optional)', 'For example: two hundred and forty pounds'),
        purpose=('Payment for', 'What is the payment for?'),
        method='Payment method', pm=dict(cash='Cash', bank='Bank transfer', card='Card'),
        balance=('Balance still due (optional)', 'For example after a deposit'),
        number=('Receipt number', 'R-2026-001'), date='Date', place=('Place', 'For example: Leeds'),
        notes=('Notes', ''), confirm=('Text above the signature', 'Received with thanks.'),
        signer_c=('Received by (printed name)', 'Printed name'),
        doc_title='Payment receipt', seller='Received by', buyer='Received from', amount_h='Amount received',
        words_l='In words:', sign_contr='Signature', pads=[('contr', 'Signature of the person who received the money')],
        preview='Receipt preview',
        noscript='The template needs JavaScript. What to put on a receipt of payment is listed below.'),
    ex=dict(amount='240.00', purpose='Deposit for quote Q-0118, bathroom refit'),
    example=[('Received from', 'Sarah Jones, 8 Park Road, Leeds LS6 2CD'),
             ('Received by', 'J. Smith Building, 3 Mill Lane, Leeds LS1 4AB'),
             ('Amount', '£240.00, in words: two hundred and forty pounds'),
             ('Payment for', 'Deposit for quote Q-0118, bathroom refit'),
             ('Payment method', 'Cash'), ('Balance still due', '£1,960.00'),
             ('Place and date', 'Leeds, 4 December 2026'),
             ('Signature', 'John Smith, received with thanks')],
    app=dict(now='This receipt runs in your browser. The Fixbill app writes your {docs}:', docs=_GB_APP_DOCS,
             later='The Fixbill app makes a PDF receipt for every payment you record on an invoice, next to your '
                   'quotes and invoices:',
             h2=('Quotes and invoices from your phone', 'Invoices and receipts from your phone')),
    body='''
<h2>What to put on a receipt of payment</h2>
<ul>
<li>who paid and who received the money,</li>
<li>the amount with the currency and, if you like, in words,</li>
<li>what the payment is for, for example the invoice or quote number,</li>
<li>the place, the date and how it was paid: cash, bank transfer or card,</li>
<li>for a deposit or part payment, the balance still due,</li>
<li>the printed name and signature of the person who received the money.</li>
</ul>
<p>The receipt confirms that a payment was made. It does not replace an invoice or a till receipt where the law requires one.</p>

<h2>How to fill it in</h2>
<ol>
<li>Who paid and who received the money.</li>
<li>The amount and currency. You type the amount in words yourself, it is not generated.</li>
<li>What the payment is for, precise enough to match it later.</li>
<li>Payment method, place and date, and the balance still due after a deposit.</li>
<li>Sign, then print or save as a PDF. The person who paid keeps the original.</li>
</ol>

<h2>Example</h2>
{example}

<h2>Other templates</h2>
<p>For the invoice there is the <a href="/fixbill/en-gb/tradesman-invoice-template/">tradesman invoice template</a>, for the price up front the <a href="/fixbill/en-gb/builders-quote-template/">builders quote template</a>, for work on site the <a href="/fixbill/en-gb/job-sheet-template/">job sheet</a> and for goods the <a href="/fixbill/en-gb/delivery-note-template/">delivery note</a>.</p>
''',
    fine='This template is a form to confirm a payment. It does not replace an invoice or a till receipt where the '
         'law requires one. It is general information, not legal or tax advice. Last checked December 2026.',
    faq=[
        ('Can I use it for a cash payment?',
         'Yes. Choose “Cash” as the payment method. The receipt records the payment, but it does not replace an '
         'invoice or a till receipt where the law requires one.'),
        ('How do I write the amount in words?',
         'As you would say it: £240 is “two hundred and forty pounds”, £240.50 is “two hundred and forty pounds and '
         'fifty pence”. The template prints exactly what you type.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

# ================================================================================================ English (US)

_US = dict(_GB, locale='en-US', currency='USD', cur=('Currency', [('USD', 'US dollar (USD)'),
                                                                  ('CAD', 'Canadian dollar (CAD)')]),
           addr=('Address', 'Street\nCity, State ZIP'), reset='Start over')
_US_APP_DOCS = ('estimates and invoices', 'estimates, invoices and signed work orders')

EN_DELIVERY = delivery(
    id='en-delivery-receipt', lang='en', html_lang='en', path='delivery-receipt-template/',
    phrase='delivery receipt template (editable, free, word, pdf)',
    title='Free Delivery Receipt Template: Editable, Signed on Screen, PDF',
    desc='Free editable delivery receipt template: supplier, customer, items with quantity and no prices, and the '
         'customer signs on your screen. Print it or save it as a PDF. Nothing is uploaded.',
    h1='Delivery receipt template, free and editable',
    lede='List what you deliver, have the customer sign on your phone or tablet and save the delivery receipt as a '
         'PDF. No sign-up, your details stay on your device.',
    jump='Fill in the delivery receipt',
    card='Delivery receipt template', card_text='Delivery receipt without prices, signed by the customer. Save as '
                                                'PDF.',
    base=EN, u=_US, x_default=True,
    t=dict(
        g_s='Supplier', g_b='Customer', g_doc='Delivery', g_end='Received by', g_sig='Signatures on screen',
        s_name=('Business name', 'Smith Supply LLC'), b_name=('Customer name', 'Customer name'),
        number=('Delivery receipt number', 'DN-2026-0001'), date='Delivery date',
        oref=('Customer PO or reference', 'For example: PO 4711 dated Dec 2'),
        site=('Delivery address', 'Only if it is not the customer address'),
        items=('Goods delivered', 'Goods delivered', 'Add an item', 'Description', 'Qty', 'Unit'),
        notes=('Notes', 'For example: partial delivery, balance ships next week'),
        confirm=('Text above the signature', 'By signing, the client confirms receipt of the goods listed above.'),
        signer=('Received by (printed name)', 'Printed name'), rdate='Date received',
        doc_title='Delivery receipt', seller='Supplier', buyer='Client',
        sign_contr='Supplier signature', sign_cust='Received by',
        pads=[('cust', 'Customer signature'), ('contr', 'Supplier signature (optional)')],
        preview='Delivery receipt preview',
        noscript='The template needs JavaScript. What to put on a delivery receipt is listed below.'),
    ex=dict(items=[['Drywall sheet 1/2 in, 4 x 8 ft', '24', 'sheet'],
                   ['Joint compound, 4.5 gal', '3', 'bucket'],
                   ['Drywall screws 1-1/4 in, 5 lb box', '2', 'box']]),
    example=[('Supplier', 'Smith Supply LLC, 3 Main Street, Springfield, IL 62701'),
             ('Customer', 'Emily Clark, 8 Oak Avenue, Springfield, IL 62704'),
             ('Delivery receipt number and date', 'DN-2026-0001, December 4, 2026'),
             ('Customer PO or reference', 'Estimate EST-1001 dated November 3'),
             ('Items', '24 drywall sheets, 3 buckets of joint compound, 2 boxes of screws'),
             ('Notes', 'Partial delivery, corner bead ships December 11'),
             ('Received by', 'Emily Clark, December 4, 2026, signature')],
    app=dict(now='This delivery receipt runs in your browser. The Fixbill app writes your {docs}:',
             docs=_US_APP_DOCS,
             later='The Fixbill app writes delivery receipts signed by the client and turns them into the invoice '
                   'with one tap:',
             h2=('Estimates and invoices from your phone', 'Delivery receipts and invoices from your phone')),
    body='''
<h2>What goes on a delivery receipt</h2>
<ul>
<li>your business name, address and contact details,</li>
<li>the customer and, if different, the delivery address,</li>
<li>a delivery receipt number and the delivery date,</li>
<li>the customer's PO number or other reference,</li>
<li>each item with a description, quantity and unit,</li>
<li>notes such as “partial delivery, balance to follow”,</li>
<li>the printed name, date and signature of the person who receives the goods.</li>
</ul>
<p>This template has no prices: the delivery receipt shows what arrived, and the prices go on the invoice.</p>

<h2>How to fill it in</h2>
<ol>
<li>Enter your business once. The browser remembers it for the next delivery.</li>
<li>Add the customer, the delivery date and their PO number.</li>
<li>One item per line: what, how many, which unit (each, sheet, box, roll).</li>
<li>On delivery the customer checks the goods, prints their name and signs on the screen.</li>
<li>Print it or save it as a PDF and give the customer a copy.</li>
</ol>

<h2>Example</h2>
{example}
<p>The form above already holds the items of this example. Remove a line with the × next to it.</p>

<h2>From delivery to invoice</h2>
<p>Put the delivery receipt number on the <a href="/fixbill/invoice-template/">invoice</a> so every delivery can be traced. The price up front goes on the <a href="/fixbill/estimate-template/">estimate</a>, and hours and materials on site go on a <a href="/fixbill/work-order-template/">work order</a>. When a customer pays in cash, give them a <a href="/fixbill/payment-receipt-template/">payment receipt</a>.</p>
''',
    fine='This template is a form to record a delivery. It is general information, not legal or tax advice. Last '
         'checked December 2026.',
    faq=[
        ('Can I print a blank delivery receipt to fill in by hand?',
         'Yes. Remove the example items with the × and leave the fields empty. The printout then keeps empty lines '
         'for the goods and a line for the signature.'),
        ('Can the customer sign on my phone?',
         'Yes. The customer signs in the box with a finger and the signature appears in the PDF. It is not saved '
         'anywhere: reload the page and it is gone, so save the PDF first.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

EN_RECEIPT = receipt(
    id='en-payment-receipt', lang='en', html_lang='en', path='payment-receipt-template/',
    phrase='payment receipt template (free, pdf), cash receipt template',
    title='Free Payment Receipt Template: Fill In Online, Print or Save as PDF',
    desc='Free payment receipt template for cash, check or card payments: amount, amount in words, what it is for, '
         'balance due and a signature on screen. Print it or save it as a PDF.',
    h1='Payment receipt template',
    lede='Who paid, how much and what for: fill it in, sign on the screen, then print it or save it as a PDF. The '
         'receipt confirms a payment. It does not replace an invoice or a sales receipt where the law requires one.',
    jump='Fill in the receipt',
    card='Payment receipt template', card_text='Cash or card payment receipt with signature. Save as PDF.',
    base=EN, u=_US, x_default=True,
    t=dict(
        g_b='Received from', g_s='Received by', g_pay='Payment', g_doc='Receipt', g_end='Confirmation',
        g_sig='Signature on screen',
        b_name=('Name or business name', 'Who paid?'), s_name=('Name or business name', 'Who received the money?'),
        amount='Amount', words=('Amount in words (optional)', 'For example: two hundred forty dollars'),
        purpose=('Payment for', 'What is the payment for?'),
        method='Payment method', pm=dict(cash='Cash', bank='Bank transfer', card='Card'),
        balance=('Balance due (optional)', 'For example after a deposit'),
        number=('Receipt number', 'R-2026-001'), date='Date', place=('Place', 'For example: Springfield, IL'),
        notes=('Notes', 'For example: check number'), confirm=('Text above the signature', 'Received with thanks.'),
        signer_c=('Received by (printed name)', 'Printed name'),
        doc_title='Payment receipt', seller='Received by', buyer='Received from', amount_h='Amount received',
        words_l='In words:', sign_contr='Signature', pads=[('contr', 'Signature of the person who received the money')],
        preview='Receipt preview',
        noscript='The template needs JavaScript. What to put on a payment receipt is listed below.'),
    ex=dict(amount='240.00', purpose='Deposit for estimate EST-1001, bathroom remodel'),
    example=[('Received from', 'Emily Clark, 8 Oak Avenue, Springfield, IL 62704'),
             ('Received by', 'Smith Remodeling LLC, 3 Main Street, Springfield, IL 62701'),
             ('Amount', '$240.00, in words: two hundred forty dollars'),
             ('Payment for', 'Deposit for estimate EST-1001, bathroom remodel'),
             ('Payment method', 'Cash'), ('Balance due', '$1,960.00'),
             ('Place and date', 'Springfield, IL, December 4, 2026'),
             ('Signature', 'John Smith, received with thanks')],
    app=dict(now='This receipt runs in your browser. The Fixbill app writes your {docs}:', docs=_US_APP_DOCS,
             later='The Fixbill app makes a PDF receipt for every payment you record on an invoice, next to your '
                   'estimates and invoices:',
             h2=('Estimates and invoices from your phone', 'Invoices and receipts from your phone')),
    body='''
<h2>What goes on a payment receipt</h2>
<ul>
<li>who paid and who received the money,</li>
<li>the amount with the currency and, if you like, in words,</li>
<li>what the payment is for, for example the invoice or estimate number,</li>
<li>the place, the date and how it was paid: cash, bank transfer or card (write a check number in the notes),</li>
<li>for a deposit or partial payment, the balance due,</li>
<li>the printed name and signature of the person who received the money.</li>
</ul>
<p>The receipt confirms that a payment was made. It does not replace an invoice or a sales receipt where the law requires one.</p>

<h2>How to fill it in</h2>
<ol>
<li>Who paid and who received the money.</li>
<li>The amount and currency. You type the amount in words yourself, it is not generated.</li>
<li>What the payment is for, precise enough to match it later.</li>
<li>Payment method, place and date, and the balance due after a deposit.</li>
<li>Sign, then print or save as a PDF. The person who paid keeps the original.</li>
</ol>

<h2>Example</h2>
{example}

<h2>Other templates</h2>
<p>For the bill there is the <a href="/fixbill/invoice-template/">invoice template</a>, for the price up front the <a href="/fixbill/estimate-template/">estimate template</a>, for work on site the <a href="/fixbill/work-order-template/">work order</a> and for goods the <a href="/fixbill/delivery-receipt-template/">delivery receipt</a>.</p>
''',
    fine='This template is a form to confirm a payment. It does not replace an invoice or a sales receipt where the '
         'law requires one. It is general information, not legal or tax advice. Last checked December 2026.',
    faq=[
        ('Can I use it as a cash receipt?',
         'Yes. Choose “Cash” as the payment method. The receipt records the payment, but it does not replace an '
         'invoice or a sales receipt where the law requires one.'),
        ('How do I write the amount in words?',
         'As you would write it on a check: $240.50 is “two hundred forty and 50/100 dollars”. The template prints '
         'exactly what you type.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

# ================================================================================================ Czech

_CS = dict(
    locale='cs-CZ', currency='CZK', decComma=True, no='č.', nr='č.',
    cur=('Měna', [('CZK', 'Kč (CZK)'), ('EUR', 'Euro (EUR)')]),
    addr=('Adresa', 'Ulice a číslo\nPSČ a obec'), contact=('E-mail nebo telefon', 'name@example.com'),
    made='Vytvořeno ve Fixbill · deriverge.com/fixbill',
    print='Vytisknout nebo uložit PDF', reset='Začít znovu',
    resetAsk='Smazat vyplněné údaje i podpisy a vrátit ukázku?',
    privacy='Údaje zůstávají jen ve vašem prohlížeči (uloží se pro příští návštěvu na tomto zařízení). Podpisy se '
            'neukládají a po obnovení stránky zmizí. PDF uložíte v dialogu tisku volbou „Uložit jako PDF“.',
    remove='Odebrat řádek', sig_clear='Smazat',
    sig_hint='Podepište se prstem nebo myší do rámečku. Bez podpisu zůstane ve výtisku prázdná linka.',
)
_CS_APP_DOCS = ('nabídky a faktury', 'nabídky, faktury a podepsané výkazy práce')

CS_DODACI = delivery(
    id='cs-dodaci-list', lang='cs', html_lang='cs', path='cs/dodaci-list-vzor/',
    phrase='dodací list vzor, dodací list online zdarma, dodací list pdf',
    title='Dodací list vzor zdarma: vyplnění online, tisk a PDF',
    desc='Vzor dodacího listu zdarma k vyplnění v prohlížeči: dodavatel, odběratel, položky s množstvím bez cen, '
         'potvrzení převzetí s podpisem na displeji. Vytisknete nebo uložíte jako PDF.',
    h1='Dodací list vzor: vyplnění online zdarma',
    lede='Zapište, co dodáváte, nechte odběratele podepsat na telefonu nebo tabletu a dodací list uložte jako PDF. '
         'Bez registrace, údaje zůstávají ve vašem zařízení.',
    jump='Vyplnit dodací list',
    card='Dodací list vzor', card_text='Dodací list bez cen, s potvrzením převzetí a podpisem. Do PDF.',
    base=CS_NABIDKA, u=_CS,
    t=dict(
        g_s='Dodavatel', g_b='Odběratel', g_doc='Dodávka', g_end='Potvrzení převzetí', g_sig='Podpisy na displeji',
        s_name=('Jméno nebo firma', 'Jan Novák, obklady'), b_name=('Jméno nebo firma', 'Jméno odběratele'),
        number=('Číslo dodacího listu', 'DL260001'), date='Datum dodání',
        oref=('Vaše značka', 'Například: objednávka 4711 ze dne 2. 12.'),
        site=('Místo dodání', 'Jen když se liší od adresy odběratele'),
        items=('Dodané zboží', 'Dodané zboží', 'Přidat položku', 'Popis', 'Množství', 'Jednotka'),
        notes=('Poznámka', 'Například: částečná dodávka, zbytek příští týden'),
        confirm=('Text nad podpisem', 'Podpisem zákazník potvrzuje převzetí výše uvedeného zboží.'),
        signer=('Převzal (jméno čitelně)', 'Jméno a příjmení'), rdate='Datum převzetí',
        doc_title='Dodací list', seller='Dodavatel', buyer='Odběratel',
        sign_contr='Podpis dodavatele', sign_cust='Potvrzení převzetí',
        pads=[('cust', 'Podpis odběratele'), ('contr', 'Podpis dodavatele (nepovinný)')],
        preview='Náhled dodacího listu',
        noscript='Vzor potřebuje zapnutý JavaScript. Co má dodací list obsahovat, najdete níže.'),
    ex=dict(items=[['Flexibilní lepidlo na obklady C2, 25 kg', '12', 'pytel'],
                   ['Dlažba 60 x 60 cm, antracit', '18,5', 'm²'],
                   ['Sanitární silikon šedý', '6', 'kartuše']]),
    example=[('Dodavatel', 'Jan Novák, obklady, Polní 3, 602 00 Brno'),
             ('Odběratel', 'Petra Svobodová, Lipová 8, 602 00 Brno'),
             ('Číslo a datum dodání', 'DL260001, 4. 12. 2026'),
             ('Vaše značka', 'nabídka N2026-014 ze dne 3. 11.'),
             ('Položky', '12 pytlů lepidla, 18,5 m² dlažby, 6 kartuší silikonu'),
             ('Poznámka', 'Částečná dodávka, obklad přijde 11. 12.'),
             ('Převzal', 'Petra Svobodová, 4. 12. 2026, podpis')],
    app=dict(now='Dodací list vyplníte tady v prohlížeči. V aplikaci Fixbill píšete {docs}:', docs=_CS_APP_DOCS,
             later='V aplikaci Fixbill vystavíte dodací list s podpisem odběratele a jedním klepnutím z něj uděláte '
                   'fakturu:',
             h2=('Nabídky a faktury rovnou z telefonu', 'Dodací listy a faktury rovnou z telefonu')),
    body='''
<h2>Co do dodacího listu patří</h2>
<ul>
<li>dodavatel s adresou a kontaktem,</li>
<li>odběratel, a místo dodání, když je jiné než jeho adresa,</li>
<li>číslo dodacího listu a datum dodání,</li>
<li>značka odběratele: číslo objednávky, nabídky nebo zakázky,</li>
<li>každá položka s popisem, množstvím a jednotkou,</li>
<li>poznámka, například „částečná dodávka“,</li>
<li>čitelné jméno, datum a podpis toho, kdo zboží převzal.</li>
</ul>
<p>Ceny v tomto vzoru nejsou: dodací list říká, co bylo dodáno, ceny patří do faktury.</p>

<h2>Jak dodací list vyplnit</h2>
<ol>
<li>Jednou zapište svou firmu. Prohlížeč si ji zapamatuje pro další dodací list.</li>
<li>Doplňte odběratele, datum dodání a číslo jeho objednávky.</li>
<li>Každou položku na samostatný řádek: co, kolik a v jaké jednotce (ks, m², pytel, role).</li>
<li>Při předání odběratel zboží zkontroluje, napíše své jméno a podepíše se na displeji.</li>
<li>Vytiskněte nebo uložte jako PDF a odběrateli dejte kopii.</li>
</ol>

<h2>Příklad</h2>
{example}
<p>Formulář nahoře je vyplněný položkami z tohoto příkladu. Křížkem u řádku položku odeberete.</p>

<h2>Od dodacího listu k faktuře</h2>
<p>Číslo dodacího listu uveďte na faktuře, ať se každá dodávka dá dohledat. Vzor faktury najdete na stránce <a href="/fixbill/cs/faktura-vzor/">faktura vzor</a>, cenu předem dáte do <a href="/fixbill/cs/cenova-nabidka-vzor/">cenové nabídky</a> a práci u zákazníka zapíšete do <a href="/fixbill/cs/vykaz-prace-vzor/">výkazu práce</a>. Když zákazník platí hotově, vystavte mu <a href="/fixbill/cs/prijmovy-doklad-vzor/">potvrzení o přijetí platby</a>.</p>
''',
    fine='Vzor je formulář, do kterého zapíšete dodávku. Není to právní ani daňová rada. Stav k prosinci 2026.',
    faq=[
        ('Jak získám prázdný dodací list k vyplnění rukou?',
         'Odeberte položky z ukázky křížkem a pole nechte prázdná. Ve výtisku pak zůstanou prázdné řádky na zboží '
         'a linka na podpis. Uložený jako PDF máte prázdný dodací list ke stažení.'),
        ('Patří na dodací list ceny?',
         'V tomto vzoru ne. Dodací list potvrzuje, co bylo dodáno; ceny patří do faktury, na které můžete uvést '
         'číslo dodacího listu.'),
        ('Je vzor opravdu zdarma?',
         'Ano. Vzor je zdarma bez registrace a bez omezení. Údaje ani podpisy neopouštějí váš prohlížeč.'),
    ],
)

CS_PRIJMOVY = receipt(
    id='cs-prijmovy-doklad', lang='cs', html_lang='cs', path='cs/prijmovy-doklad-vzor/',
    phrase='příjmový doklad vzor, příjmový doklad k vyplnění, potvrzení o přijetí platby v hotovosti vzor',
    title='Příjmový doklad vzor: potvrzení o přijetí platby k vyplnění a tisku',
    desc='Vzor potvrzení o přijetí platby (příjmového dokladu) k vyplnění v prohlížeči: částka, částka slovy, za co, '
         'hotově nebo převodem, podpis na displeji. Vytisknete nebo uložíte jako PDF.',
    h1='Příjmový doklad vzor: potvrzení o přijetí platby',
    lede='Kdo platil, kolik a za co: vyplňte, podepište na displeji a uložte jako PDF nebo vytiskněte. Potvrzení '
         'dokládá přijetí platby. Nenahrazuje účtenku tam, kde ji vyžaduje zákon.',
    jump='Vyplnit potvrzení o platbě',
    card='Příjmový doklad vzor', card_text='Potvrzení o přijetí platby s částkou slovy a podpisem. Do PDF.',
    base=CS_NABIDKA, u=_CS,
    t=dict(
        g_b='Přijato od', g_s='Příjemce platby', g_pay='Platba', g_doc='Potvrzení', g_end='Podpis',
        g_sig='Podpis na displeji',
        b_name=('Jméno nebo firma', 'Kdo platil?'), s_name=('Jméno nebo firma', 'Kdo peníze přijal?'),
        amount='Částka', words=('Částka slovy (nepovinné)', 'Například: dva tisíce čtyři sta korun českých'),
        purpose=('Účel platby', 'Za co se platí?'),
        method='Způsob platby', pm=dict(cash='Hotově', bank='Bankovní převod', card='Kartou'),
        balance=('Zbývá uhradit (nepovinné)', 'Například po záloze'),
        number=('Číslo dokladu', 'PD2026-001'), date='Datum', place=('Místo', 'Například: Brno'),
        notes=('Poznámka', ''), confirm=('Text nad podpisem', 'Uvedenou částku jsem přijal(a).'),
        signer_c=('Přijal(a) (jméno čitelně)', 'Jméno a příjmení'),
        doc_title='Potvrzení o přijetí platby', seller='Příjemce platby', buyer='Přijato od',
        amount_h='Přijatá platba', words_l='Slovy:', sign_contr='Podpis příjemce platby',
        pads=[('contr', 'Podpis příjemce platby')],
        preview='Náhled potvrzení o platbě',
        noscript='Vzor potřebuje zapnutý JavaScript. Co má potvrzení o platbě obsahovat, najdete níže.'),
    ex=dict(amount='2 400', purpose='Záloha na nabídku N2026-014, rekonstrukce koupelny'),
    example=[('Přijato od', 'Petra Svobodová, Lipová 8, 602 00 Brno'),
             ('Příjemce platby', 'Jan Novák, obklady, Polní 3, 602 00 Brno'),
             ('Částka', '2 400 Kč, slovy: dva tisíce čtyři sta korun českých'),
             ('Účel platby', 'Záloha na nabídku N2026-014, rekonstrukce koupelny'),
             ('Způsob platby', 'Hotově'), ('Zbývá uhradit', '19 600 Kč'),
             ('Místo a datum', 'Brno, 4. 12. 2026'),
             ('Podpis', 'Jan Novák, uvedenou částku jsem přijal')],
    app=dict(now='Potvrzení o platbě vyplníte tady v prohlížeči. V aplikaci Fixbill píšete {docs}:',
             docs=_CS_APP_DOCS,
             later='V aplikaci Fixbill vytvoříte potvrzení ke každé zaznamenané platbě faktury jako PDF, vedle '
                   'nabídek a faktur:',
             h2=('Nabídky a faktury rovnou z telefonu', 'Faktury a potvrzení o platbě rovnou z telefonu')),
    body='''
<h2>Co do potvrzení o přijetí platby patří</h2>
<ul>
<li>kdo platil a kdo peníze přijal,</li>
<li>částka s měnou, podle potřeby i slovy,</li>
<li>za co se platí, například číslo faktury nebo nabídky,</li>
<li>místo a datum platby a způsob platby,</li>
<li>u zálohy nebo částečné platby, kolik ještě zbývá uhradit,</li>
<li>čitelné jméno a podpis toho, kdo peníze přijal.</li>
</ul>
<p>Potvrzení dokládá, že platba proběhla. Nenahrazuje účtenku tam, kde ji vyžaduje zákon, ani fakturu. Pokud vedete účetnictví nebo pokladní knihu, zeptejte se své účetní, jaký příjmový pokladní doklad potřebuje; tento vzor slouží jako potvrzení pro toho, kdo platil.</p>

<h2>Co říká občanský zákoník</h2>
<p>Kdo přijímá plnění, vydá dlužníkovi na jeho žádost potvrzení o splnění dluhu (kvitanci). V kvitanci vyznačí jméno dlužníka i věřitele, předmět plnění a místo a čas, kde a kdy byl dluh splněn (§ 1949 odst. 1 občanského zákoníku). Dlužník může plnění odepřít, nevydá-li mu věřitel zároveň kvitanci (§ 1949 odst. 2). Proto má vzor pole pro místo a datum.</p>

<h2>Jak potvrzení vyplnit</h2>
<ol>
<li>Kdo platil a kdo peníze přijal.</li>
<li>Částka a měna. Částku slovy napíšete sami, vzor ji netvoří.</li>
<li>Účel platby, tak přesně, aby šlo platbu později přiřadit.</li>
<li>Způsob platby, místo a datum, u zálohy i zbývající částka.</li>
<li>Podepište, pak vytiskněte nebo uložte jako PDF. Originál patří tomu, kdo platil.</li>
</ol>

<h2>Příklad</h2>
{example}

<h2>Další vzory</h2>
<p>Pro fakturu je tu <a href="/fixbill/cs/faktura-vzor/">faktura vzor</a>, pro cenu předem <a href="/fixbill/cs/cenova-nabidka-vzor/">cenová nabídka</a>, pro práci u zákazníka <a href="/fixbill/cs/vykaz-prace-vzor/">výkaz práce</a> a pro zboží <a href="/fixbill/cs/dodaci-list-vzor/">dodací list</a>.</p>
''',
    fine='Vzor je formulář, kterým potvrdíte přijetí platby. Nenahrazuje účtenku tam, kde ji vyžaduje zákon. Není to '
         'právní ani daňová rada. Stav k prosinci 2026.',
    faq=[
        ('Musím potvrzení o zaplacení vydat?',
         'Kdo přijímá plnění, vydá dlužníkovi na jeho žádost potvrzení o splnění dluhu, tedy kvitanci '
         '(§ 1949 odst. 1 občanského zákoníku).'),
        ('Hodí se vzor pro platbu v hotovosti?',
         'Ano. Jako způsob platby zvolte „Hotově“. Potvrzení dokládá platbu, ale nenahrazuje účtenku tam, kde ji '
         'vyžaduje zákon.'),
        ('Je vzor opravdu zdarma?',
         'Ano. Vzor je zdarma bez registrace a bez omezení. Údaje ani podpis neopouštějí váš prohlížeč.'),
    ],
)

# ================================================================================================ Slovak

_SK = dict(
    locale='sk-SK', currency='EUR', decComma=True, no='č.', nr='č.',
    cur=('Mena', [('EUR', 'Euro (EUR)'), ('CZK', 'Česká koruna (CZK)')]),
    addr=('Adresa', 'Ulica a číslo\nPSČ a obec'), contact=('E-mail alebo telefón', 'name@example.com'),
    made='Vytvorené vo Fixbill · deriverge.com/fixbill',
    print='Vytlačiť alebo uložiť PDF', reset='Začať odznova',
    resetAsk='Vymazať vyplnené údaje aj podpisy a vrátiť ukážku?',
    privacy='Údaje zostávajú len vo vašom prehliadači (uložia sa pre ďalšiu návštevu na tomto zariadení). Podpisy sa '
            'neukladajú a po obnovení stránky zmiznú. PDF uložíte v dialógu tlače voľbou „Uložiť ako PDF“.',
    remove='Odstrániť riadok', sig_clear='Vymazať',
    sig_hint='Podpíšte sa prstom alebo myšou do rámčeka. Bez podpisu zostane vo výtlačku prázdna čiara.',
)
_SK_APP_DOCS = ('ponuky a faktúry', 'ponuky, faktúry a podpísané výkazy práce')

SK_DODACI = delivery(
    id='sk-dodaci-list', lang='sk', html_lang='sk', path='sk/dodaci-list-vzor/',
    phrase='dodací list online zdarma, dodací list vzor, dodací list pdf',
    title='Dodací list vzor: online zdarma, na vytlačenie aj do PDF',
    desc='Dodací list online zdarma: dodávateľ, odberateľ, položky s množstvom bez cien, potvrdenie prevzatia s '
         'podpisom na displeji. Vytlačíte alebo uložíte ako PDF, bez registrácie.',
    h1='Dodací list online zdarma: vzor na vyplnenie',
    lede='Zapíšte, čo dodávate, nechajte odberateľa podpísať na telefóne alebo tablete a dodací list uložte ako PDF. '
         'Bez registrácie, údaje zostávajú vo vašom zariadení.',
    jump='Vyplniť dodací list',
    card='Dodací list vzor', card_text='Dodací list bez cien, s potvrdením prevzatia a podpisom. Do PDF.',
    base=SK_PONUKA, u=_SK,
    t=dict(
        g_s='Dodávateľ', g_b='Odberateľ', g_doc='Dodávka', g_end='Potvrdenie prevzatia', g_sig='Podpisy na displeji',
        s_name=('Meno alebo firma', 'Ján Novák, obklady'), b_name=('Meno alebo firma', 'Meno odberateľa'),
        number=('Číslo dodacieho listu', 'DL260001'), date='Dátum dodania',
        oref=('Vaša značka', 'Napríklad: objednávka 4711 zo dňa 2. 12.'),
        site=('Miesto dodania', 'Len ak sa líši od adresy odberateľa'),
        items=('Dodaný tovar', 'Dodaný tovar', 'Pridať položku', 'Popis', 'Množstvo', 'Jednotka'),
        notes=('Poznámka', 'Napríklad: čiastočná dodávka, zvyšok budúci týždeň'),
        confirm=('Text nad podpisom', 'Podpisom zákazník potvrdzuje prevzatie uvedeného tovaru.'),
        signer=('Prevzal (meno čitateľne)', 'Meno a priezvisko'), rdate='Dátum prevzatia',
        doc_title='Dodací list', seller='Dodávateľ', buyer='Odberateľ',
        sign_contr='Podpis dodávateľa', sign_cust='Potvrdenie prevzatia',
        pads=[('cust', 'Podpis odberateľa'), ('contr', 'Podpis dodávateľa (nepovinný)')],
        preview='Náhľad dodacieho listu',
        noscript='Vzor potrebuje zapnutý JavaScript. Čo má dodací list obsahovať, nájdete nižšie.'),
    ex=dict(items=[['Flexibilné lepidlo na obklady C2, 25 kg', '12', 'vrece'],
                   ['Dlažba 60 x 60 cm, antracit', '18,5', 'm²'],
                   ['Sanitárny silikón sivý', '6', 'kartuša']]),
    example=[('Dodávateľ', 'Ján Novák, obklady, Poľná 3, 811 01 Bratislava'),
             ('Odberateľ', 'Petra Kováčová, Lipová 8, 811 02 Bratislava'),
             ('Číslo a dátum dodania', 'DL260001, 4. 12. 2026'),
             ('Vaša značka', 'ponuka P2026-014 zo dňa 3. 11.'),
             ('Položky', '12 vriec lepidla, 18,5 m² dlažby, 6 kartuší silikónu'),
             ('Poznámka', 'Čiastočná dodávka, obklad príde 11. 12.'),
             ('Prevzal', 'Petra Kováčová, 4. 12. 2026, podpis')],
    app=dict(now='Dodací list vyplníte tu v prehliadači. V aplikácii Fixbill píšete {docs}:', docs=_SK_APP_DOCS,
             later='V aplikácii Fixbill vystavíte dodací list s podpisom odberateľa a jedným ťuknutím z neho spravíte '
                   'faktúru:',
             h2=('Ponuky a faktúry rovno z telefónu', 'Dodacie listy a faktúry rovno z telefónu')),
    body='''
<h2>Čo do dodacieho listu patrí</h2>
<ul>
<li>dodávateľ s adresou a kontaktom,</li>
<li>odberateľ, a miesto dodania, ak je iné ako jeho adresa,</li>
<li>číslo dodacieho listu a dátum dodania,</li>
<li>značka odberateľa: číslo objednávky, ponuky alebo zákazky,</li>
<li>každá položka s popisom, množstvom a jednotkou,</li>
<li>poznámka, napríklad „čiastočná dodávka“,</li>
<li>čitateľné meno, dátum a podpis toho, kto tovar prevzal.</li>
</ul>
<p>Ceny v tomto vzore nie sú: dodací list hovorí, čo bolo dodané, ceny patria do faktúry.</p>

<h2>Ako dodací list vyplniť</h2>
<ol>
<li>Raz zapíšte svoju firmu. Prehliadač si ju zapamätá pre ďalší dodací list.</li>
<li>Doplňte odberateľa, dátum dodania a číslo jeho objednávky.</li>
<li>Každú položku na samostatný riadok: čo, koľko a v akej jednotke (ks, m², vrece, rola).</li>
<li>Pri odovzdaní odberateľ tovar skontroluje, napíše svoje meno a podpíše sa na displeji.</li>
<li>Vytlačte alebo uložte ako PDF a odberateľovi dajte kópiu.</li>
</ol>

<h2>Príklad</h2>
{example}
<p>Formulár hore je vyplnený položkami z tohto príkladu. Krížikom pri riadku položku odstránite.</p>

<h2>Od dodacieho listu k faktúre</h2>
<p>Číslo dodacieho listu uveďte na faktúre, aby sa dala každá dodávka dohľadať. Vzor faktúry nájdete na stránke <a href="/fixbill/sk/faktura-vzor/">faktúra vzor</a>, cenu vopred dáte do <a href="/fixbill/sk/cenova-ponuka-vzor/">cenovej ponuky</a> a prácu u zákazníka zapíšete do <a href="/fixbill/sk/vykaz-prace-vzor/">výkazu práce</a>. Keď zákazník platí v hotovosti, vystavte mu <a href="/fixbill/sk/prijmovy-doklad-vzor/">potvrdenie o prijatí platby</a>.</p>
''',
    fine='Vzor je formulár, do ktorého zapíšete dodávku. Nie je to právna ani daňová rada. Stav k decembru 2026.',
    faq=[
        ('Ako získam prázdny dodací list na vyplnenie rukou?',
         'Odstráňte položky z ukážky krížikom a polia nechajte prázdne. Vo výtlačku potom zostanú prázdne riadky na '
         'tovar a čiara na podpis. Uložený ako PDF máte prázdny dodací list na stiahnutie.'),
        ('Patria na dodací list ceny?',
         'V tomto vzore nie. Dodací list potvrdzuje, čo bolo dodané; ceny patria do faktúry, na ktorej môžete uviesť '
         'číslo dodacieho listu.'),
        ('Je vzor naozaj zadarmo?',
         'Áno. Vzor je zadarmo bez registrácie a bez obmedzenia. Údaje ani podpisy neopúšťajú váš prehliadač.'),
    ],
)

SK_PRIJMOVY = receipt(
    id='sk-prijmovy-doklad', lang='sk', html_lang='sk', path='sk/prijmovy-doklad-vzor/',
    phrase='príjmový doklad online, príjmový doklad na vytlačenie, potvrdenie o prijatí platby v hotovosti vzor',
    title='Príjmový doklad vzor: potvrdenie o prijatí platby online a na vytlačenie',
    desc='Vzor potvrdenia o prijatí platby (príjmového dokladu) online: suma, suma slovom, za čo, v hotovosti alebo '
         'prevodom, podpis na displeji. Vytlačíte alebo uložíte ako PDF.',
    h1='Príjmový doklad vzor: potvrdenie o prijatí platby',
    lede='Kto platil, koľko a za čo: vyplňte, podpíšte na displeji a uložte ako PDF alebo vytlačte. Potvrdenie '
         'dokladá prijatie platby. Nenahrádza pokladničný doklad tam, kde ho vyžaduje zákon.',
    jump='Vyplniť potvrdenie o platbe',
    card='Príjmový doklad vzor', card_text='Potvrdenie o prijatí platby so sumou slovom a podpisom. Do PDF.',
    base=SK_PONUKA, u=_SK,
    t=dict(
        g_b='Prijaté od', g_s='Príjemca platby', g_pay='Platba', g_doc='Potvrdenie', g_end='Podpis',
        g_sig='Podpis na displeji',
        b_name=('Meno alebo firma', 'Kto platil?'), s_name=('Meno alebo firma', 'Kto peniaze prijal?'),
        amount='Suma', words=('Suma slovom (nepovinné)', 'Napríklad: dvestoštyridsať eur'),
        purpose=('Účel platby', 'Za čo sa platí?'),
        method='Spôsob platby', pm=dict(cash='V hotovosti', bank='Bankový prevod', card='Kartou'),
        balance=('Zostáva uhradiť (nepovinné)', 'Napríklad po zálohe'),
        number=('Číslo dokladu', 'PD2026-001'), date='Dátum', place=('Miesto', 'Napríklad: Bratislava'),
        notes=('Poznámka', ''), confirm=('Text nad podpisom', 'Uvedenú sumu som prijal(a).'),
        signer_c=('Prijal(a) (meno čitateľne)', 'Meno a priezvisko'),
        doc_title='Potvrdenie o prijatí platby', seller='Príjemca platby', buyer='Prijaté od',
        amount_h='Prijatá platba', words_l='Slovom:', sign_contr='Podpis príjemcu platby',
        pads=[('contr', 'Podpis príjemcu platby')],
        preview='Náhľad potvrdenia o platbe',
        noscript='Vzor potrebuje zapnutý JavaScript. Čo má potvrdenie o platbe obsahovať, nájdete nižšie.'),
    ex=dict(amount='240,00', purpose='Záloha na ponuku P2026-014, rekonštrukcia kúpeľne'),
    example=[('Prijaté od', 'Petra Kováčová, Lipová 8, 811 02 Bratislava'),
             ('Príjemca platby', 'Ján Novák, obklady, Poľná 3, 811 01 Bratislava'),
             ('Suma', '240,00 €, slovom: dvestoštyridsať eur'),
             ('Účel platby', 'Záloha na ponuku P2026-014, rekonštrukcia kúpeľne'),
             ('Spôsob platby', 'V hotovosti'), ('Zostáva uhradiť', '1 960,00 €'),
             ('Miesto a dátum', 'Bratislava, 4. 12. 2026'),
             ('Podpis', 'Ján Novák, uvedenú sumu som prijal')],
    app=dict(now='Potvrdenie o platbe vyplníte tu v prehliadači. V aplikácii Fixbill píšete {docs}:',
             docs=_SK_APP_DOCS,
             later='V aplikácii Fixbill vytvoríte potvrdenie ku každej zaznamenanej platbe faktúry ako PDF, vedľa '
                   'ponúk a faktúr:',
             h2=('Ponuky a faktúry rovno z telefónu', 'Faktúry a potvrdenia o platbe rovno z telefónu')),
    body='''
<h2>Čo do potvrdenia o prijatí platby patrí</h2>
<ul>
<li>kto platil a kto peniaze prijal,</li>
<li>suma s menou, podľa potreby aj slovom,</li>
<li>za čo sa platí, napríklad číslo faktúry alebo ponuky,</li>
<li>miesto a dátum platby a spôsob platby,</li>
<li>pri zálohe alebo čiastočnej platbe, koľko ešte zostáva uhradiť,</li>
<li>čitateľné meno a podpis toho, kto peniaze prijal.</li>
</ul>
<p>Potvrdenie dokladá, že platba prebehla. Nenahrádza pokladničný doklad tam, kde ho vyžaduje zákon, ani faktúru. Ak vediete účtovníctvo alebo pokladničnú knihu, opýtajte sa svojej účtovníčky, aký príjmový pokladničný doklad potrebuje; tento vzor slúži ako potvrdenie pre toho, kto platil.</p>

<h2>Ako potvrdenie vyplniť</h2>
<ol>
<li>Kto platil a kto peniaze prijal.</li>
<li>Suma a mena. Sumu slovom napíšete sami, vzor ju nevytvára.</li>
<li>Účel platby, tak presne, aby sa platba dala neskôr priradiť.</li>
<li>Spôsob platby, miesto a dátum, pri zálohe aj zostávajúca suma.</li>
<li>Podpíšte, potom vytlačte alebo uložte ako PDF. Originál patrí tomu, kto platil.</li>
</ol>

<h2>Príklad</h2>
{example}

<h2>Ďalšie vzory</h2>
<p>Pre faktúru je tu <a href="/fixbill/sk/faktura-vzor/">faktúra vzor</a>, pre cenu vopred <a href="/fixbill/sk/cenova-ponuka-vzor/">cenová ponuka</a>, pre prácu u zákazníka <a href="/fixbill/sk/vykaz-prace-vzor/">výkaz práce</a> a pre tovar <a href="/fixbill/sk/dodaci-list-vzor/">dodací list</a>.</p>
''',
    fine='Vzor je formulár, ktorým potvrdíte prijatie platby. Nenahrádza pokladničný doklad tam, kde ho vyžaduje '
         'zákon. Nie je to právna ani daňová rada. Stav k decembru 2026.',
    faq=[
        ('Hodí sa vzor na platbu v hotovosti?',
         'Áno. Ako spôsob platby zvoľte „V hotovosti“. Potvrdenie dokladá platbu, ale nenahrádza pokladničný '
         'doklad tam, kde ho vyžaduje zákon.'),
        ('Ako napíšem sumu slovom?',
         'Tak, ako ju vyslovíte: 240 € je „dvestoštyridsať eur“. Vzor prevezme presne to, čo napíšete.'),
        ('Je vzor naozaj zadarmo?',
         'Áno. Vzor je zadarmo bez registrácie a bez obmedzenia. Údaje ani podpis neopúšťajú váš prehliadač.'),
    ],
)

# ================================================================================================ Polish

_PL = dict(
    locale='pl-PL', currency='PLN', decComma=True, no='nr', nr='Lp.',
    cur=('Waluta', [('PLN', 'Złoty (PLN)'), ('EUR', 'Euro (EUR)')]),
    addr=('Adres', 'Ulica i numer\nKod pocztowy i miejscowość'), contact=('E-mail lub telefon', 'name@example.com'),
    made='Utworzono w Fixbill · deriverge.com/fixbill',
    print='Drukuj lub zapisz PDF', reset='Zacznij od nowa',
    resetAsk='Usunąć wpisane dane i podpisy oraz przywrócić przykład?',
    privacy='Dane zostają w przeglądarce (zapisane na następną wizytę na tym urządzeniu). Podpisy nie są zapisywane '
            'i znikają po odświeżeniu strony. PDF zapiszesz w oknie drukowania, wybierając „Zapisz jako PDF”.',
    remove='Usuń wiersz', sig_clear='Wyczyść',
    sig_hint='Podpis palcem lub myszką w ramce. Bez podpisu na wydruku zostaje pusta linia.',
)
_PL_APP_DOCS = ('wyceny i faktury', 'wyceny, faktury i podpisane protokoły wykonania prac')

PL_DOWOD = delivery(
    id='pl-dowod-dostawy', lang='pl', html_lang='pl', path='pl/dowod-dostawy-wzor/',
    phrase='dowód dostawy wzór, dowód dostawy wzór pdf, dowód dostawy druk do pobrania',
    title='Dowód dostawy wzór: wypełnij online, wydrukuj lub zapisz PDF',
    desc='Darmowy wzór dowodu dostawy do wypełnienia w przeglądarce: dostawca, odbiorca, pozycje z ilością bez cen, '
         'potwierdzenie odbioru z podpisem na ekranie. Druk lub PDF do pobrania.',
    h1='Dowód dostawy wzór do wypełnienia online',
    lede='Wpisz, co dostarczasz, daj odbiorcy podpisać na telefonie lub tablecie i zapisz dowód dostawy jako PDF. '
         'Bez rejestracji, dane zostają na Twoim urządzeniu.',
    jump='Wypełnij dowód dostawy',
    card='Dowód dostawy wzór', card_text='Dowód dostawy bez cen, z potwierdzeniem odbioru i podpisem. W PDF.',
    base=PL, u=_PL,
    t=dict(
        g_s='Dostawca', g_b='Odbiorca', g_doc='Dostawa', g_end='Potwierdzenie odbioru', g_sig='Podpisy na ekranie',
        s_name=('Firma lub imię i nazwisko', 'Jan Kowalski Usługi Remontowe'),
        b_name=('Imię i nazwisko lub firma', 'Nazwa odbiorcy'),
        number=('Numer dowodu dostawy', 'WZ/001/12/2026'), date='Data dostawy',
        oref=('Dotyczy', 'Na przykład: zamówienie 4711 z 2 grudnia'),
        site=('Miejsce dostawy', 'Tylko jeśli inne niż adres odbiorcy'),
        items=('Dostarczony towar', 'Dostarczony towar', 'Dodaj pozycję', 'Nazwa', 'Ilość', 'Jedn.'),
        notes=('Uwagi', 'Na przykład: dostawa częściowa, reszta w przyszłym tygodniu'),
        confirm=('Tekst nad podpisem', 'Podpisem klient potwierdza odbiór wymienionego wyżej towaru.'),
        signer=('Odebrał (imię i nazwisko czytelnie)', 'Imię i nazwisko'), rdate='Data odbioru',
        doc_title='Dowód dostawy', seller='Dostawca', buyer='Odbiorca',
        sign_contr='Podpis dostawcy', sign_cust='Potwierdzenie odbioru',
        pads=[('cust', 'Podpis odbiorcy'), ('contr', 'Podpis dostawcy (opcjonalnie)')],
        preview='Podgląd dowodu dostawy',
        noscript='Wzór wymaga JavaScriptu. Co powinien zawierać dowód dostawy, opisujemy niżej.'),
    ex=dict(items=[['Klej elastyczny do płytek C2, 25 kg', '12', 'worek'],
                   ['Płytki gresowe 60 x 60 cm, antracyt', '18,5', 'm²'],
                   ['Silikon sanitarny szary', '6', 'kartusz']]),
    example=[('Dostawca', 'Jan Kowalski Usługi Remontowe, ul. Polna 3, 00-001 Warszawa'),
             ('Odbiorca', 'Anna Nowak, ul. Lipowa 8, 00-002 Warszawa'),
             ('Numer i data dostawy', 'WZ/001/12/2026, 4 grudnia 2026'),
             ('Dotyczy', 'wycena 2026/014 z 3 listopada'),
             ('Pozycje', '12 worków kleju, 18,5 m² płytek, 6 kartuszy silikonu'),
             ('Uwagi', 'Dostawa częściowa, płytki ścienne 11 grudnia'),
             ('Odebrał', 'Anna Nowak, 4 grudnia 2026, podpis')],
    app=dict(now='Dowód dostawy wypełnia się tutaj, w przeglądarce. W aplikacji Fixbill powstają {docs}:',
             docs=_PL_APP_DOCS,
             later='W aplikacji Fixbill wystawisz dowód dostawy z podpisem odbiorcy i jednym dotknięciem zrobisz z '
                   'niego fakturę:',
             h2=('Wyceny i faktury prosto z telefonu', 'Dowody dostawy i faktury prosto z telefonu')),
    body='''
<h2>Co powinien zawierać dowód dostawy</h2>
<ul>
<li>dostawcę z adresem i kontaktem,</li>
<li>odbiorcę oraz miejsce dostawy, jeśli jest inne niż jego adres,</li>
<li>numer dokumentu i datę dostawy,</li>
<li>czego dotyczy: numer zamówienia, wyceny albo zlecenia,</li>
<li>każdą pozycję z nazwą, ilością i jednostką,</li>
<li>uwagi, na przykład „dostawa częściowa”,</li>
<li>czytelne imię i nazwisko, datę i podpis osoby, która odebrała towar.</li>
</ul>
<p>W tym wzorze nie ma cen: dowód dostawy pokazuje, co dotarło, a ceny są na fakturze.</p>

<h2>Jak go wypełnić</h2>
<ol>
<li>Raz wpisz swoją firmę. Przeglądarka zapamięta ją na następny raz.</li>
<li>Dodaj odbiorcę, datę dostawy i numer jego zamówienia.</li>
<li>Każda pozycja w osobnym wierszu: co, ile i w jakiej jednostce (szt., m², worek, rolka).</li>
<li>Przy odbiorze odbiorca sprawdza towar, wpisuje imię i nazwisko i podpisuje się na ekranie.</li>
<li>Wydrukuj lub zapisz jako PDF i daj odbiorcy kopię.</li>
</ol>

<h2>Przykład</h2>
{example}
<p>Formularz wyżej jest wypełniony pozycjami z tego przykładu. Krzyżykiem przy wierszu usuniesz pozycję.</p>

<h2>Od dowodu dostawy do faktury</h2>
<p>Podaj numer dowodu dostawy na fakturze, żeby każdą dostawę dało się odnaleźć. Cenę z góry ustalisz w <a href="/fixbill/pl/kosztorys-wzor/">kosztorysie</a>, a pracę u klienta zapiszesz w <a href="/fixbill/pl/protokol-wykonania-prac-wzor/">protokole wykonania prac</a>. Gdy klient płaci gotówką, wystaw mu <a href="/fixbill/pl/pokwitowanie-odbioru-pieniedzy-wzor/">pokwitowanie odbioru pieniędzy</a>.</p>
''',
    fine='Wzór jest formularzem do zapisania dostawy. Nie jest poradą prawną ani podatkową. Stan na grudzień 2026.',
    faq=[
        ('Jak wydrukować pusty druk dowodu dostawy?',
         'Usuń pozycje z przykładu krzyżykiem i zostaw pola puste. Na wydruku zostaną puste wiersze na towar '
         'i linia na podpis. Zapisany jako PDF to Twój druk do pobrania.'),
        ('Czy na dowodzie dostawy są ceny?',
         'W tym wzorze nie. Dowód dostawy potwierdza, co dostarczono; ceny są na fakturze, na której możesz podać '
         'numer dowodu dostawy.'),
        ('Czy wzór jest naprawdę darmowy?',
         'Tak. Bez rejestracji i bez limitu, a to, co wpiszesz i podpiszesz, nie opuszcza przeglądarki.'),
    ],
)

PL_POKWITOWANIE = receipt(
    id='pl-pokwitowanie', lang='pl', html_lang='pl', path='pl/pokwitowanie-odbioru-pieniedzy-wzor/',
    phrase='pokwitowanie odbioru pieniędzy wzór, pokwitowanie odbioru pieniędzy pdf, potwierdzenie zapłaty gotówką '
           'wzór',
    title='Pokwitowanie odbioru pieniędzy wzór: wypełnij online i zapisz PDF',
    desc='Wzór pokwitowania odbioru pieniędzy (potwierdzenia zapłaty) do wypełnienia online: kwota, kwota słownie, '
         'tytuł płatności, gotówka lub przelew, podpis na ekranie. Druk lub PDF.',
    h1='Pokwitowanie odbioru pieniędzy: wzór potwierdzenia zapłaty',
    lede='Kto zapłacił, ile i za co: wypełnij, podpisz na ekranie i zapisz jako PDF albo wydrukuj. Pokwitowanie '
         'potwierdza zapłatę. Nie zastępuje paragonu fiskalnego ani faktury tam, gdzie wymaga ich prawo.',
    jump='Wypełnij pokwitowanie',
    card='Pokwitowanie odbioru pieniędzy wzór', card_text='Potwierdzenie zapłaty z kwotą słownie i podpisem. W PDF.',
    base=PL, u=_PL,
    t=dict(
        g_b='Otrzymano od', g_s='Odbiorca pieniędzy', g_pay='Płatność', g_doc='Pokwitowanie', g_end='Podpis',
        g_sig='Podpis na ekranie',
        b_name=('Imię i nazwisko lub firma', 'Kto zapłacił?'),
        s_name=('Imię i nazwisko lub firma', 'Kto otrzymał pieniądze?'),
        amount='Kwota', words=('Kwota słownie (opcjonalnie)', 'Na przykład: dwieście czterdzieści złotych'),
        purpose=('Tytułem', 'Za co jest płatność?'),
        method='Forma płatności', pm=dict(cash='Gotówka', bank='Przelew', card='Karta'),
        balance=('Pozostało do zapłaty (opcjonalnie)', 'Na przykład po zaliczce'),
        number=('Numer', 'KP/001/2026'), date='Data', place=('Miejscowość', 'Na przykład: Warszawa'),
        notes=('Uwagi', ''), confirm=('Tekst nad podpisem', 'Kwotę powyższą otrzymałem/otrzymałam.'),
        signer_c=('Otrzymał(a) (imię i nazwisko czytelnie)', 'Imię i nazwisko'),
        doc_title='Potwierdzenie zapłaty', seller='Odbiorca pieniędzy', buyer='Otrzymano od',
        amount_h='Otrzymana kwota', words_l='Słownie:', sign_contr='Podpis odbiorcy pieniędzy',
        pads=[('contr', 'Podpis odbiorcy pieniędzy')],
        preview='Podgląd pokwitowania',
        noscript='Wzór wymaga JavaScriptu. Co powinno zawierać pokwitowanie, opisujemy niżej.'),
    ex=dict(amount='1 000,00', purpose='Zaliczka na wycenę 2026/014, remont łazienki'),
    example=[('Otrzymano od', 'Anna Nowak, ul. Lipowa 8, 00-002 Warszawa'),
             ('Odbiorca pieniędzy', 'Jan Kowalski Usługi Remontowe, ul. Polna 3, 00-001 Warszawa'),
             ('Kwota', '1 000,00 zł, słownie: jeden tysiąc złotych'),
             ('Tytułem', 'Zaliczka na wycenę 2026/014, remont łazienki'),
             ('Forma płatności', 'Gotówka'), ('Pozostało do zapłaty', '8 000,00 zł'),
             ('Miejscowość i data', 'Warszawa, 4 grudnia 2026'),
             ('Podpis', 'Jan Kowalski, kwotę powyższą otrzymałem')],
    app=dict(now='Pokwitowanie wypełnia się tutaj, w przeglądarce. W aplikacji Fixbill powstają {docs}:',
             docs=_PL_APP_DOCS,
             later='W aplikacji Fixbill utworzysz w PDF potwierdzenie każdej zapisanej płatności faktury, obok wycen '
                   'i faktur:',
             h2=('Wyceny i faktury prosto z telefonu', 'Faktury i potwierdzenia zapłaty prosto z telefonu')),
    body='''
<h2>Co powinno zawierać pokwitowanie</h2>
<ul>
<li>kto zapłacił i kto otrzymał pieniądze,</li>
<li>kwotę z walutą, w razie potrzeby także słownie,</li>
<li>tytuł płatności, na przykład numer faktury albo wyceny,</li>
<li>miejscowość, datę i formę płatności,</li>
<li>przy zaliczce lub części zapłaty: ile jeszcze zostało do zapłaty,</li>
<li>czytelne imię i nazwisko oraz podpis osoby, która otrzymała pieniądze.</li>
</ul>
<p>Pokwitowanie potwierdza, że zapłata nastąpiła. Nie zastępuje paragonu fiskalnego ani faktury tam, gdzie wymaga ich prawo. Jeśli prowadzisz księgi lub kasę, zapytaj księgową, jakiego dowodu KP potrzebuje; ten wzór jest potwierdzeniem dla osoby, która płaciła.</p>

<h2>Jak napisać pokwitowanie</h2>
<ol>
<li>Kto płaci i kto otrzymuje pieniądze.</li>
<li>Kwota i waluta. Kwotę słownie wpisujesz sam, wzór jej nie tworzy.</li>
<li>Tytuł płatności, na tyle dokładnie, żeby później wiedzieć, czego dotyczyła.</li>
<li>Forma płatności, miejscowość i data, a przy zaliczce kwota pozostała do zapłaty.</li>
<li>Podpisz, potem wydrukuj lub zapisz jako PDF. Oryginał dostaje osoba, która zapłaciła.</li>
</ol>

<h2>Przykład</h2>
{example}

<h2>Inne wzory</h2>
<p>Na cenę z góry jest <a href="/fixbill/pl/kosztorys-wzor/">kosztorys</a>, na pracę u klienta <a href="/fixbill/pl/protokol-wykonania-prac-wzor/">protokół wykonania prac</a>, na odbiór robót <a href="/fixbill/pl/protokol-odbioru-robot-wzor/">protokół odbioru</a>, a na towar <a href="/fixbill/pl/dowod-dostawy-wzor/">dowód dostawy</a>.</p>
''',
    fine='Wzór jest formularzem do potwierdzenia zapłaty. Nie zastępuje paragonu fiskalnego ani faktury tam, gdzie '
         'wymaga ich prawo. Nie jest poradą prawną ani podatkową. Stan na grudzień 2026.',
    faq=[
        ('Czy wzór nadaje się do zapłaty gotówką?',
         'Tak. Jako formę płatności wybierz „Gotówka”. Pokwitowanie potwierdza zapłatę, ale nie zastępuje paragonu '
         'fiskalnego ani faktury tam, gdzie wymaga ich prawo.'),
        ('Jak wpisać kwotę słownie?',
         'Tak, jak się ją czyta: 1 000 zł to „jeden tysiąc złotych”, z groszami na przykład „jeden tysiąc złotych '
         '50/100”. Wzór przenosi dokładnie to, co wpiszesz.'),
        ('Czy wzór jest naprawdę darmowy?',
         'Tak. Bez rejestracji i bez limitu, a to, co wpiszesz i podpiszesz, nie opuszcza przeglądarki.'),
    ],
)

# ================================================================================================ Dutch
# Tool pages only (no Dutch language page). Formal "u". Dates are drawn by gen.js with Intl nl-NL (4-12-2026),
# amounts as € 1.234,56.

_NL = dict(
    locale='nl-NL', currency='EUR', decComma=True, no='Nr.', nr='Nr.',
    cur=('Valuta', [('EUR', 'Euro (EUR)')]),
    addr=('Adres', 'Straat en huisnummer\nPostcode en plaats'), contact=('Telefoon of e-mail', 'naam@example.com'),
    made='Gemaakt met Fixbill · deriverge.com/fixbill',
    print='Printen of opslaan als PDF', reset='Opnieuw beginnen',
    resetAsk='Alle ingevulde gegevens en handtekeningen wissen en het voorbeeld terugzetten?',
    privacy='Uw gegevens blijven in de browser (bewaard voor uw volgende bezoek op dit apparaat). Handtekeningen '
            'worden niet bewaard en verdwijnen als u de pagina opnieuw laadt. Een PDF slaat u op in het printvenster '
            'met ‘Opslaan als PDF’.',
    remove='Regel verwijderen', sig_clear='Wissen',
    sig_hint='Teken met uw vinger of de muis in het vak. Zonder handtekening blijft er op de afdruk een lege lijn '
             'staan.',
)
_NL_APP_DOCS = ('offertes en facturen', 'offertes, facturen en getekende werkbonnen')

NL_PAKBON = delivery(
    id='nl-pakbon', lang='nl', html_lang='nl', path='nl/pakbon-maken/',
    phrase='pakbon maken, pakbon maken gratis, pakbon online maken, pakbon voorbeeld',
    title='Pakbon maken online gratis: invullen, laten tekenen, PDF',
    desc='Maak gratis een pakbon in uw browser: leverancier, klant, geleverde goederen met aantal en zonder prijzen, '
         'ontvangst bevestigd met een handtekening op het scherm. Printen of opslaan als PDF, zonder account.',
    h1='Pakbon maken: online invullen en als PDF opslaan',
    lede='Vul in wat u levert, laat de klant op uw telefoon of tablet tekenen voor ontvangst en sla de pakbon op als '
         'PDF. Zonder account, uw gegevens blijven op uw apparaat.',
    jump='Pakbon invullen',
    card='Pakbon maken', card_text='Pakbon zonder prijzen, met handtekening voor ontvangst. Als PDF.',
    base=NL_APP, u=_NL,
    t=dict(
        g_s='Leverancier', g_b='Klant', g_doc='Levering', g_end='Voor ontvangst', g_sig='Handtekeningen op het scherm',
        s_name=('Bedrijfsnaam of naam', 'Bouwmaterialen Jansen'), b_name=('Naam of bedrijf', 'Naam van de klant'),
        number=('Pakbonnummer', 'PB-2026-0001'), date='Leverdatum',
        oref=('Referentie', 'Bijvoorbeeld order 4711 van 2 december'),
        site=('Afleveradres', 'Alleen als het afwijkt van het adres van de klant'),
        items=('Geleverde goederen', 'Geleverde goederen', 'Regel toevoegen', 'Omschrijving', 'Aantal', 'Eenheid'),
        notes=('Opmerkingen', 'Bijvoorbeeld deellevering, de rest volgt volgende week'),
        confirm=('Tekst boven de handtekening',
                 'Met zijn handtekening bevestigt de klant de ontvangst van de bovenstaande goederen.'),
        signer=('Naam van de ontvanger', 'Voor- en achternaam'), rdate='Ontvangen op',
        doc_title='Pakbon', seller='Leverancier', buyer='Klant',
        sign_contr='Handtekening leverancier', sign_cust='Voor ontvangst',
        pads=[('cust', 'Handtekening ontvanger'), ('contr', 'Handtekening leverancier (niet verplicht)')],
        preview='Voorbeeld van de pakbon',
        noscript='Voor dit formulier is JavaScript nodig. Wat er op een pakbon hoort, leest u hieronder.'),
    ex=dict(items=[['Flexibele tegellijm C2, 25 kg', '12', 'zak'],
                   ['Vloertegel 60 x 60 cm, antraciet', '18,5', 'm²'],
                   ['Sanitairkit grijs', '6', 'koker']]),
    example=[('Leverancier', 'Bouwmaterialen Jansen, Dorpsstraat 3, 3511 AB Utrecht'),
             ('Klant', 'Familie de Vries, Kerkweg 8, 3512 CD Utrecht'),
             ('Pakbonnummer en leverdatum', 'PB-2026-0001, 4-12-2026'),
             ('Referentie', 'Offerte 2026-118 van 3-11-2026'),
             ('Goederen', '12 zakken tegellijm, 18,5 m² vloertegels, 6 kokers kit'),
             ('Opmerkingen', 'Deellevering, de wandtegels volgen op 11-12-2026'),
             ('Voor ontvangst', 'Anna de Vries, ontvangen op 4-12-2026, handtekening')],
    app=dict(now='Deze pakbon vult u hier in de browser in. Met de app Fixbill maakt u {docs}:', docs=_NL_APP_DOCS,
             later='Met de app Fixbill maakt u pakbonnen die de klant voor ontvangst tekent, en met één tik maakt u '
                   'er een factuur van:',
             h2=('Offertes en facturen vanaf uw telefoon', 'Pakbon en factuur vanaf uw telefoon')),
    body='''
<h2>Wat er op een pakbon staat</h2>
<ul>
<li>de leverancier, met adres en contactgegevens,</li>
<li>de klant en, als dat ergens anders is, het afleveradres,</li>
<li>het pakbonnummer en de leverdatum,</li>
<li>de referentie van de klant: ordernummer, opdracht of offerte,</li>
<li>elke regel met omschrijving, aantal en eenheid,</li>
<li>opmerkingen, zoals ‘deellevering, rest volgt’,</li>
<li>naam, datum en handtekening van wie de goederen in ontvangst neemt.</li>
</ul>
<p>Op deze pakbon staan geen prijzen: de pakbon laat zien wat er is geleverd, de prijzen staan op de factuur.</p>

<h2>Zo vult u de pakbon in</h2>
<ol>
<li>Vul uw bedrijfsgegevens één keer in. De browser onthoudt ze voor de volgende pakbon.</li>
<li>Vul de klant, de leverdatum en het ordernummer van de klant in.</li>
<li>Zet elke regel apart: wat, hoeveel en in welke eenheid (stuks, m², zakken, rollen).</li>
<li>Bij de levering controleert de klant de goederen, vult zijn naam in en tekent op het scherm.</li>
<li>Print de pakbon of sla hem op als PDF en geef de klant een kopie.</li>
</ol>

<h2>Voorbeeld</h2>
{example}
<p>Het formulier hierboven is al ingevuld met de regels van dit voorbeeld. Met het × naast een regel verwijdert u die.</p>

<h2>Van pakbon naar factuur</h2>
<p>Zet het pakbonnummer op de factuur, dan is elke levering terug te vinden. Betaalt de klant contant, geef dan een <a href="/fixbill/nl/kwitantie-maken/">kwitantie</a>. Krijgt u zelf een factuur als XML-bestand, dan opent u die met de <a href="/fixbill/nl/ubl-factuur-viewer/">UBL factuur viewer</a>.</p>
''',
    fine='Dit formulier is bedoeld om een levering vast te leggen. Het is geen juridisch of fiscaal advies. Stand van '
         'zaken: december 2026.',
    faq=[
        ('Hoe maak ik een lege pakbon om met de hand in te vullen?',
         'Verwijder de voorbeeldregels met het × en laat de velden leeg. Op de afdruk staan dan lege regels voor de '
         'goederen en een lege lijn voor de handtekening. Opgeslagen als PDF hebt u zo een blanco pakbon.'),
        ('Staan er prijzen op de pakbon?',
         'Op deze pakbon niet. De pakbon bevestigt welke goederen zijn geleverd; de prijzen staan op de factuur, '
         'waarop u het pakbonnummer kunt vermelden.'),
        ('Is het echt gratis?',
         'Ja. Zonder account en zonder limiet, en wat u invult en tekent, verlaat uw browser niet.'),
    ],
)

NL_KWITANTIE = receipt(
    id='nl-kwitantie', lang='nl', html_lang='nl', path='nl/kwitantie-maken/',
    phrase='kwitantie maken, kwitantie maken online gratis, kwitantie maken pdf, kwitantie maken zonder kvk',
    title='Kwitantie maken online gratis: invullen, tekenen en printen',
    desc='Maak gratis een kwitantie in uw browser, zonder account: bedrag, bedrag in letters, omschrijving, '
         'betaalwijze en handtekening op het scherm. Printen of opslaan als PDF.',
    h1='Kwitantie maken: online invullen, printen of als PDF opslaan',
    lede='Wie heeft hoeveel betaald, en waarvoor: vul het in, teken op het scherm en sla de kwitantie op als PDF of '
         'print hem. Een kwitantie bevestigt een betaling. Ze vervangt geen factuur, en geen kassabon waar de wet die '
         'verplicht stelt.',
    jump='Kwitantie invullen',
    card='Kwitantie maken', card_text='Kwitantie met bedrag in letters, omschrijving en handtekening. Als PDF.',
    base=NL_APP, u=_NL,
    t=dict(
        g_b='Ontvangen van', g_s='Ontvangen door', g_pay='Betaling', g_doc='Kwitantie', g_end='Bevestiging',
        g_sig='Handtekening op het scherm',
        b_name=('Naam of bedrijf', 'Wie heeft betaald?'), s_name=('Naam of bedrijf', 'Wie heeft het geld ontvangen?'),
        amount='Bedrag', words=('Bedrag in letters (niet verplicht)', 'Bijvoorbeeld tweehonderdveertig euro'),
        purpose=('Omschrijving', 'Waarvoor is betaald?'),
        method='Betaalwijze', pm=dict(cash='Contant', bank='Bankoverschrijving', card='Pin of kaart'),
        balance=('Nog te betalen (niet verplicht)', 'Bijvoorbeeld na een aanbetaling'),
        number=('Kwitantienummer', 'K-2026-001'), date='Datum', place=('Plaats', 'Bijvoorbeeld Utrecht'),
        notes=('Opmerkingen', ''), confirm=('Tekst boven de handtekening', 'Bedrag in goede orde ontvangen.'),
        signer_c=('Naam van de ontvanger van het geld', 'Voor- en achternaam'),
        doc_title='Kwitantie', seller='Ontvangen door', buyer='Ontvangen van', amount_h='Ontvangen bedrag',
        words_l='Zegge:', sign_contr='Handtekening ontvanger', pads=[('contr', 'Handtekening ontvanger')],
        preview='Voorbeeld van de kwitantie',
        noscript='Voor dit formulier is JavaScript nodig. Wat er op een kwitantie hoort, leest u hieronder.'),
    ex=dict(amount='240,00', purpose='Aanbetaling offerte 2026-118, verbouwing badkamer'),
    example=[('Ontvangen van', 'Anna de Vries, Kerkweg 8, 3512 CD Utrecht'),
             ('Ontvangen door', 'Klusbedrijf Jansen, Dorpsstraat 3, 3511 AB Utrecht'),
             ('Bedrag', '€ 240,00, zegge: tweehonderdveertig euro'),
             ('Omschrijving', 'Aanbetaling offerte 2026-118, verbouwing badkamer'),
             ('Betaalwijze', 'Contant'), ('Nog te betalen', '€ 1.960,00'),
             ('Plaats en datum', 'Utrecht, 4-12-2026'),
             ('Handtekening', 'Peter Jansen, bedrag in goede orde ontvangen')],
    app=dict(now='Deze kwitantie vult u hier in de browser in. Met de app Fixbill maakt u {docs}:', docs=_NL_APP_DOCS,
             later='Met de app Fixbill maakt u van elke geregistreerde betaling op een factuur een kwitantie als PDF, '
                   'naast offertes en facturen:',
             h2=('Offertes en facturen vanaf uw telefoon', 'Factuur en kwitantie vanaf uw telefoon')),
    body='''
<h2>Wat er op een kwitantie staat</h2>
<ul>
<li>wie betaalt en wie het geld ontvangt,</li>
<li>het bedrag met de valuta en, als u wilt, in letters,</li>
<li>waarvoor is betaald, bijvoorbeeld het nummer van de factuur of de offerte,</li>
<li>plaats, datum en betaalwijze,</li>
<li>bij een aanbetaling het bedrag dat nog openstaat,</li>
<li>naam en handtekening van wie het geld heeft ontvangen.</li>
</ul>
<p>De kwitantie bevestigt dat er is betaald. Ze vervangt geen factuur, en geen kassabon waar de wet die verplicht stelt.</p>

<h2>Zo vult u de kwitantie in</h2>
<ol>
<li>Wie heeft betaald en wie het geld ontvangt.</li>
<li>Bedrag en valuta. Het bedrag in letters schrijft u zelf, het wordt niet automatisch ingevuld.</li>
<li>De omschrijving, zo precies dat later duidelijk is waarvoor de betaling was.</li>
<li>Betaalwijze, plaats en datum, en bij een aanbetaling het bedrag dat nog openstaat.</li>
<li>Tekenen, dan printen of opslaan als PDF. Wie betaald heeft, krijgt het origineel.</li>
</ol>

<h2>Voorbeeld</h2>
{example}

<h2>Andere hulpmiddelen</h2>
<p>Voor geleverde goederen is er de <a href="/fixbill/nl/pakbon-maken/">pakbon</a>, voor een ontvangen e-factuur de <a href="/fixbill/nl/ubl-factuur-viewer/">UBL factuur viewer</a>.</p>
''',
    fine='Dit formulier is bedoeld om een betaling te bevestigen. Het vervangt geen factuur, en geen kassabon waar de '
         'wet die verplicht stelt. Het is geen juridisch of fiscaal advies. Stand van zaken: december 2026.',
    faq=[
        ('Hoe schrijf ik het bedrag in letters?',
         'Zoals u het uitspreekt, aan elkaar en met kleine letters: € 240 is ‘tweehonderdveertig euro’, met centen '
         'bijvoorbeeld ‘tweehonderdveertig euro en vijftig cent’. Het formulier neemt precies over wat u typt.'),
        ('Kan ik een kwitantie maken zonder KvK-nummer?',
         'Het formulier vraagt geen KvK-nummer: u vult alleen namen, adressen, het bedrag en de omschrijving in. Of '
         'u in uw situatie een factuur moet maken in plaats van een kwitantie, vraagt u bij twijfel aan uw '
         'boekhouder.'),
        ('Is het geschikt voor een contante betaling?',
         'Ja. Kies ‘Contant’ als betaalwijze. De kwitantie legt de betaling vast, maar vervangt geen factuur, en geen '
         'kassabon waar de wet die verplicht stelt.'),
        ('Is het echt gratis?',
         'Ja. Zonder account en zonder limiet, en wat u invult en tekent, verlaat uw browser niet.'),
    ],
)

DELIVERY_PAGES = [EN_DELIVERY, GB_DELIVERY, CS_DODACI, SK_DODACI, DE_LIEFERSCHEIN, FR_BON_LIVRAISON, ES_ALBARAN,
                  PL_DOWOD, NL_PAKBON]
RECEIPT_PAGES = [EN_RECEIPT, GB_RECEIPT, CS_PRIJMOVY, SK_PRIJMOVY, DE_QUITTUNG, FR_RECU, ES_RECIBO, IT_RICEVUTA,
                 PL_POKWITOWANIE, NL_KWITANTIE]
DOC_PAGES = DELIVERY_PAGES + RECEIPT_PAGES
