# Handover protocol template pages (added 6 December 2026): the contractor hands finished work over, the customer
# accepts it without defects, accepts it with listed defects, or refuses acceptance, and both sign. Same page
# structure as texts_report.py; the form is the 'handover' kind of fixbill/gen.js (result choice, defects list,
# handed-over documents and items, signature pads). Scope: acceptance of work done by a contractor, not a flat or
# tenancy handover.
#
# Search phrases: Google autocomplete (client=chrome, hl/gl per country), measured 6 December 2026.
#   de-DE  "abnahmeprotokoll" -> abnahmeprotokoll vorlage pdf, abnahmeprotokoll bauleistungen, abnahmeprotokoll
#          vorlage, abnahmeprotokoll handwerker; "abnahmeprotokoll vorlage" -> ... vorlage vob, vorlage bau,
#          vorlage abnahmeprotokoll handwerker word, vorlage abnahmeprotokoll bauleistungen; "abnahmeprotokoll
#          handwerker" -> ... handwerker muster, handwerkerleistung, handwerker kostenlos. One page: Handwerker and
#          Bauleistungen are the same document under BGB or VOB/B, two pages would compete for "abnahmeprotokoll
#          vorlage" (the Regiebericht/Arbeitsbericht split was two different documents).
#   en-US  "job completion form" -> job completion form template (word, pdf, free), job completion certificate
#          template, work completion form; "punch list template" -> ... excel, word, construction, free.
#          "certificate of completion template" is dominated by course certificates, so it is not the target.
#   en-GB  "snag list template" -> ... with photos, pdf, word, construction, free; "job sign off sheet" -> job
#          completion sign off sheet, work completed sign off sheet. ("completion certificate" is a building
#          control document in the UK and is not used.)
#   cs-CZ  "předávací protokol" -> ... vzor, vzor ke stažení zdarma, stavby, stavby vzor; "předávací protokol
#          díla" -> ... díla vzor, o převzetí díla vzor; "protokol o předání a převzetí díla" -> ... vzor.
#   sk-SK  "preberací protokol diela" -> ... diela vzor; "protokol o odovzdaní a prevzatí diela" -> ... vzor;
#          "odovzdávací protokol" -> ... diela, stavby, stavby vzor.
#   pl-PL  "protokół odbioru" -> ... robót, prac, robót budowlanych, robót wzór word; "protokół odbioru robót
#          wzór" -> ... word, pdf, doc, końcowego robót wzór, wykonanych robót wzór.
#   fr-FR  "pv de réception" -> pv de réception de travaux, ... de travaux modèle gratuit, ... avec réserves;
#          "pv de réception de travaux modèle" -> ... modèle gratuit, modèle gratuit word, avec réserves.
#   es-ES  "acta de recepción" -> acta de recepción de obra, ... con reservas, ... de obra modelo; "acta de
#          recepción de obra" -> ... con reservas, modelo, terminada, pdf, con observaciones.
#   it-IT  "verbale di fine lavori" -> ... privati fac simile, fac simile, word, modello, e consegna; "verbale di
#          consegna lavori" -> ... privati fac simile; "fac simile verbale di accettazione lavori privati".
#   pt-BR  "termo de entrega de obra" -> ... modelo, word, pdf, de reforma, particular; "termo de recebimento de
#          obra" -> ... modelo, particular, definitivo.
#
# Legal statements were checked on 6 December 2026 against the statute text:
#   DE  § 634, § 634a, § 640, § 641, § 650g BGB (gesetze-im-internet.de); § 12 VOB/B (dejure.org).
#   CS  § 2604, § 2605, § 2610, § 2628, § 2629 zákona č. 89/2012 Sb., občanský zákoník (zakonyprolidi.cz).
#   SK  § 634 ods. 2, § 646 zákona č. 40/1964 Zb., Občiansky zákonník, aktuálne znenie (zakonypreludi.sk).
#   PL  art. 642 § 1, 643, 647, 654 Kodeksu cywilnego, tekst jednolity Dz.U. 2026 poz. 795 (api.sejm.gov.pl, PDF).
#   FR  art. 1792-6 Code civil, en vigueur depuis le 1er janvier 1979 (legifrance.gouv.fr).
#   ES  art. 6 Ley 38/1999 de Ordenación de la Edificación (boe.es).
#   IT  art. 1665, 1667 Codice civile (brocardi.it, aggiornato al 31/10/2026).
#   BR  art. 615, 616 Código Civil, Lei 10.406/2002 compilada (planalto.gov.br).
# The English and Dutch pages make no legal statements: nothing was verified for them.
# Dutch (added 6 December 2026, tool pages only, texts_lang.NL): autocomplete hl=nl, gl=nl, measured by the
# coordinator the same day: "opleverformulier" -> voorbeeld, bouw, huurwoning, woning, schilderwerk, woningborg,
# hovenier; "opleverrapport" -> huurwoning, voorbeeld, elektrische installatie, nieuwbouw, zonnepanelen; "proces
# verbaal van oplevering" -> voorbeeld, roz, huurwoning, bedrijfsruimte, pdf, nieuwbouw. The page is for a
# tradesperson handing finished work to a client and says plainly that it is not a rental handover form. It names
# no guarantee institution and says nothing about legal consequences of oplevering (hidden defects,
# onderhoudstermijn, depot): no official source was read. The app has no oplevering vocabulary; words are the
# usual trade terms (opleverpunten, opdrachtgever, opdrachtnemer).
#
# The Fixbill app does NOT make handover protocols. Each page has exactly one sentence about the app (`app_p`,
# what it does today: quotes and invoices; quotes only in pt-BR, as on PT_ORCAMENTO), in the app box reused from
# `base`. No FAQ answer mentions the app. `body` is trusted HTML; everything else is escaped. No long dashes.
from texts_intent import CS, DE, EN, ES, FR, GB, IT, PL
from texts_intent2 import CS_NABIDKA, PT_ORCAMENTO, SK_PONUKA
from texts_lang import NL_APP


def handover(*, base, t, ex, app_p, app_h2, faq, **page):
    """A handover protocol page. `t` holds the labels of one language, `ex` the example content, `base` a page in
    the same language whose app box (bullets and note) is reused."""
    dl, il = t['defl'], t['iteml']
    groups = [
        (t['g_s'], [('s_name', t['s_name'][0], 'text', t['s_name'][1], '', None),
                    ('s_addr', t['s_addr'][0], 'area', t['s_addr'][1], '', None),
                    ('s_contact', t['s_contact'][0], 'text', t['s_contact'][1], '', None)]),
        (t['g_b'], [('b_name', t['b_name'][0], 'text', t['b_name'][1], '', None),
                    ('b_addr', t['b_addr'][0], 'area', t['b_addr'][1], '', None)]),
        (t['g_job'], [('number', t['number'][0], 'text', t['number'][1], t['number'][1], None),
                      ('date', t['date'], 'date', '', '', 0),
                      ('job', t['job'][0], 'text', t['job'][1], '', None),
                      ('site', t['site'][0], 'area', t['site'][1], '', None)]),
        (t['g_what'], [('subject', t['subject'][0], 'area', t['subject'][1], ex['subject'], None)]),
        (t['g_result'], [('result', t['g_result'], 'radio', '', 'defects', t['res_opts']),
                         ('reason', t['reason'][0], 'area', t['reason'][1], '', None)]),
        ('list', 'defects', 'defects-only'), ('list', 'items'),
        (t['g_end'], [('notes', t['notes'][0], 'area', t['notes'][1], '', None),
                      ('signer', t['signer'][0], 'text', t['signer'][1], '', None),
                      ('signer_c', t['signer_c'][0], 'text', t['signer_c'][1], '', None)]),
        ('sign', t['g_sig']),
    ]
    lists = [
        dict(key='defects', legend=dl[0], title=dl[1], add=dl[2], cols=['d', 'w', 't'], labels=list(dl[3:6]),
             head=list(dl[3:6]), ex=ex['defects']),
        dict(key='items', legend=il[0], title=il[1], add=il[2], cols=['d', 'q'], labels=list(il[3:5]),
             head=list(il[3:5]), ex=ex['items']),
    ]
    page['gen'] = dict(
        kind='handover', result='defects', locale=t['locale'], currency=t['currency'], decComma=t['decComma'],
        sign=[['contr', t['sign_contr']], ['cust', t['sign_cust']]], made=t['made'],
        doc=dict(title=t['doc_title'], no=t['no'], seller=t['seller'], buyer=t['buyer'], resultH=t['result_h'],
                 res=dict(ok=t['res_ok'], defects=t['res_defects'], refused=t['res_refused']),
                 reserve=t['reserve'], reasonL=t['reason_l'], nr=t['nr']),
        ui=dict(print=t['print'], reset=t['reset'], resetAsk=t['resetAsk'], preview=t['preview'],
                privacy=t['privacy'], noscript=t['noscript'], remove=t['remove'], sig_clear=t['sig_clear'],
                sig_hint=t['sig_hint'], pads=[('cust', t['pad_cust']), ('contr', t['pad_contr'])]),
        groups=groups, lists=lists, tax=[],
    )
    page['app'] = dict(h2=app_h2, p=app_p, bullets=base['app']['bullets'], note=base['app']['note'])
    page['faq'] = faq
    page.setdefault('crumb', 'Fixbill')
    page.setdefault('hreflang_group', 'handover')
    return page


# ------------------------------------------------------------------------------------------------ German

DE_ABNAHME = handover(
    id='de-abnahmeprotokoll', lang='de', html_lang='de', path='de/abnahmeprotokoll-vorlage/',
    phrase='Abnahmeprotokoll Vorlage',
    title='Abnahmeprotokoll Vorlage für Handwerker und Bauleistungen: kostenlos, mit Unterschrift',
    desc='Abnahmeprotokoll Vorlage für Handwerkerleistungen und Bauleistungen (BGB und VOB/B): Mängel mit Frist, '
         'Vorbehalte, übergebene Unterlagen und Unterschrift beider Seiten auf dem Bildschirm. Als PDF speichern.',
    h1='Abnahmeprotokoll Vorlage für Handwerker und Bauleistungen',
    lede='Halten Sie fest, was übergeben wird, ob der Auftraggeber ohne Mängel, mit Mängeln oder gar nicht abnimmt, '
         'und welche Mängel bis wann beseitigt werden. Beide unterschreiben auf dem Handy oder Tablet, das Protokoll '
         'speichern Sie als PDF. Ihre Eingaben bleiben auf Ihrem Gerät.',
    jump='Abnahmeprotokoll ausfüllen',
    card='Abnahmeprotokoll Vorlage', card_text='Abnahme mit Mängelliste, Fristen und Unterschrift beider Seiten. '
                                               'Als PDF.',
    base=DE,
    t=dict(
        locale='de-DE', currency='EUR', decComma=True,
        g_s='Auftragnehmer', g_b='Auftraggeber', g_job='Abnahme', g_what='Gegenstand der Abnahme',
        g_result='Ergebnis der Abnahme', g_end='Bemerkungen und Unterschriften', g_sig='Unterschriften auf dem '
                                                                                       'Bildschirm',
        s_name=('Firma oder Name', 'Malerbetrieb Muster'), s_addr=('Anschrift', 'Straße und Hausnummer\nPLZ und Ort'),
        s_contact=('Telefon oder E-Mail', 'name@example.com'),
        b_name=('Name oder Firma', 'Name des Auftraggebers'), b_addr=('Anschrift', 'Straße und Hausnummer\nPLZ und Ort'),
        number=('Protokoll-Nr.', 'AP-2026-001'), date='Datum der Abnahme',
        job=('Auftrag oder Vertrag', 'z. B. Angebot 2026-118 vom 3. 11., Auftrag vom 10. 11.'),
        site=('Ort der Leistung', 'Straße und Hausnummer\nPLZ und Ort'),
        subject=('Abgenommene Leistung', 'Welche Arbeiten werden übergeben?'),
        res_opts=[('ok', 'Abgenommen, keine Mängel festgestellt'),
                  ('defects', 'Abgenommen mit den unten aufgeführten Mängeln (Vorbehalt)'),
                  ('refused', 'Abnahme verweigert')],
        reason=('Grund der Verweigerung', 'z. B. wesentliche Mängel, Leistung nicht fertiggestellt'),
        defl=('Mängel', 'Mängel', 'Mangel hinzufügen', 'Mangel', 'Ort', 'Frist zur Beseitigung'),
        iteml=('Übergebene Unterlagen und Gegenstände', 'Übergebene Unterlagen und Gegenstände',
               'Unterlage hinzufügen', 'Unterlage oder Gegenstand', 'Anzahl'),
        notes=('Bemerkungen und Vorbehalte', 'z. B. Vorbehalt der Vertragsstrafe, Einwendungen des Auftragnehmers'),
        signer=('Name in Druckschrift (Auftraggeber)', 'Vor- und Nachname'),
        signer_c=('Name in Druckschrift (Auftragnehmer)', 'Vor- und Nachname'),
        doc_title='Abnahmeprotokoll', no='Nr.', seller='Auftragnehmer', buyer='Auftraggeber',
        result_h='Ergebnis der Abnahme', nr='Nr.',
        res_ok='Die Leistung wird abgenommen. Mängel wurden nicht festgestellt.',
        res_defects='Die Leistung wird mit den nachstehend aufgeführten Mängeln abgenommen.',
        reserve='Der Auftraggeber behält sich seine Rechte wegen dieser Mängel vor. Der Auftragnehmer beseitigt '
                'sie innerhalb der angegebenen Fristen.',
        res_refused='Die Abnahme wird verweigert.', reason_l='Grund:',
        sign_contr='Datum, Unterschrift Auftragnehmer', sign_cust='Datum, Unterschrift Auftraggeber',
        made='Erstellt mit Fixbill · deriverge.com/fixbill',
        print='Drucken oder als PDF speichern', reset='Neu beginnen',
        resetAsk='Alle Eingaben und Unterschriften löschen und das Beispiel wiederherstellen?',
        preview='Vorschau des Abnahmeprotokolls',
        privacy='Ihre Eingaben bleiben im Browser (für den nächsten Besuch auf diesem Gerät gespeichert). '
                'Unterschriften werden nicht gespeichert und verschwinden beim Neuladen der Seite. Als PDF speichern '
                'Sie im Druckdialog mit „Als PDF speichern“.',
        noscript='Für die Vorlage wird JavaScript benötigt. Was ins Abnahmeprotokoll gehört, finden Sie weiter unten.',
        remove='Zeile entfernen', sig_clear='Löschen',
        sig_hint='Mit dem Finger oder der Maus in das Feld schreiben. Ohne Unterschrift bleibt im Ausdruck eine Linie '
                 'frei.',
        pad_cust='Unterschrift Auftraggeber', pad_contr='Unterschrift Auftragnehmer'),
    ex=dict(subject='Badsanierung im Obergeschoss laut Angebot: Wand- und Bodenfliesen, Dusche bodengleich mit '
                    'Glasabtrennung, Waschtisch, WC, Heizkörper.',
            defects=[['Silikonfuge an der Duschwanne nicht durchgehend', 'Bad, Dusche links', 'in 1 Woche'],
                     ['Fliese mit Kantenabplatzung', 'Bad, Wand hinter WC', 'in 2 Wochen']],
            items=[['Bedienungsanleitung Thermostat-Armatur', '1'], ['Garantiekarte Duschabtrennung', '1'],
                   ['Wohnungsschlüssel zurückgegeben', '2']]),
    app_p='Das Abnahmeprotokoll füllen Sie hier im Browser aus. In der App Fixbill schreiben Sie Angebote und '
          'Rechnungen:',
    app_h2='Angebot und Rechnung direkt vom Handy',
    body='''
<h2>Was in ein Abnahmeprotokoll gehört</h2>
<ul>
<li>Auftragnehmer und Auftraggeber mit Anschrift,</li>
<li>der Auftrag oder Vertrag, auf den sich die Abnahme bezieht, und der Ort der Leistung,</li>
<li>das Datum der Abnahme,</li>
<li>was genau abgenommen wird, bei Teilabnahmen auch, welcher Teil,</li>
<li>das Ergebnis: abgenommen, abgenommen mit Mängeln oder verweigert, mit Grund,</li>
<li>jeder Mangel einzeln: was, wo, und bis wann er beseitigt wird,</li>
<li>Vorbehalte, etwa wegen einer vereinbarten Vertragsstrafe, und Einwendungen des Auftragnehmers,</li>
<li>übergebene Unterlagen und Gegenstände: Bedienungsanleitungen, Garantiekarten, Prüfprotokolle, Schlüssel,</li>
<li>Namen in Druckschrift und die Unterschriften beider Seiten.</li>
</ul>
<p>Das Protokoll hält fest, was die Beteiligten bei der Abnahme festgestellt und vereinbart haben. Es ersetzt weder den Vertrag noch eine rechtliche Prüfung.</p>

<h2>Abnahme nach BGB</h2>
<p>Für den Werkvertrag regelt das BGB die Abnahme in § 640. Diese Punkte sollten Sie kennen:</p>
<ul>
<li>Der Besteller ist verpflichtet, das vertragsmäßig hergestellte Werk abzunehmen. Wegen unwesentlicher Mängel kann er die Abnahme nicht verweigern (§ 640 Abs. 1 BGB).</li>
<li>Setzt der Unternehmer nach Fertigstellung eine angemessene Frist zur Abnahme und verweigert der Besteller sie nicht innerhalb dieser Frist unter Angabe mindestens eines Mangels, gilt das Werk als abgenommen. Bei einem Verbraucher gilt das nur, wenn er zusammen mit der Aufforderung in Textform auf diese Folgen hingewiesen wurde (§ 640 Abs. 2 BGB).</li>
<li>Nimmt der Besteller ab, obwohl er einen Mangel kennt, stehen ihm die Rechte auf Nacherfüllung, Selbstvornahme, Rücktritt und Minderung wegen dieses Mangels nur zu, wenn er sie sich bei der Abnahme vorbehält (§ 640 Abs. 3 BGB). Deshalb gehört jeder bekannte Mangel ins Protokoll.</li>
<li>Die Vergütung ist bei der Abnahme zu entrichten (§ 641 Abs. 1 BGB). Wegen eines Mangels kann der Besteller einen angemessenen Teil zurückhalten, in der Regel das Doppelte der Kosten für die Beseitigung (§ 641 Abs. 3 BGB).</li>
<li>Die Verjährung der Mängelansprüche beginnt mit der Abnahme: zwei Jahre bei Herstellung, Wartung oder Veränderung einer Sache, fünf Jahre bei einem Bauwerk (§ 634a BGB).</li>
</ul>
<p>Verweigert der Besteller bei einem Bauvertrag die Abnahme unter Angabe von Mängeln, muss er auf Verlangen des Unternehmers an einer gemeinsamen Feststellung des Zustands mitwirken. Sie soll das Datum tragen und von beiden unterschrieben werden (§ 650g Abs. 1 BGB). Auch dafür lässt sich die Vorlage nutzen: Ergebnis „Abnahme verweigert“, Mängel in die Liste.</p>

<h2>Förmliche Abnahme nach VOB/B</h2>
<p>Haben Sie die VOB/B vereinbart, gilt § 12 VOB/B:</p>
<ul>
<li>Verlangt der Auftragnehmer nach der Fertigstellung die Abnahme, hat der Auftraggeber sie binnen 12 Werktagen durchzuführen, wenn nichts anderes vereinbart ist (Abs. 1).</li>
<li>Wegen wesentlicher Mängel kann die Abnahme bis zur Beseitigung verweigert werden (Abs. 3).</li>
<li>Eine förmliche Abnahme findet statt, wenn eine Partei es verlangt. Der Befund wird in gemeinsamer Verhandlung schriftlich niedergelegt. In die Niederschrift gehören Vorbehalte wegen bekannter Mängel und wegen Vertragsstrafen und Einwendungen des Auftragnehmers. Jede Partei erhält eine Ausfertigung (Abs. 4).</li>
<li>Wird keine Abnahme verlangt, gilt die Leistung mit Ablauf von 12 Werktagen nach schriftlicher Mitteilung über die Fertigstellung als abgenommen, bei Benutzung nach 6 Werktagen, wenn nichts anderes vereinbart ist. Vorbehalte muss der Auftraggeber spätestens zu diesen Zeitpunkten geltend machen (Abs. 5).</li>
</ul>
<p>Tragen Sie Vorbehalte wegen einer Vertragsstrafe und Einwendungen des Auftragnehmers in die Bemerkungen ein. Speichern Sie das PDF und geben Sie dem Auftraggeber eine Kopie.</p>

<h2>Mängel so beschreiben, dass man sie wiederfindet</h2>
<p>Schreiben Sie jeden Mangel in eine eigene Zeile, mit Raum und Stelle, und vereinbaren Sie eine konkrete Frist. „Fliesen nicht in Ordnung“ hilft niemandem, „Fliese mit Kantenabplatzung, Bad, Wand hinter WC, zweite Reihe von unten“ schon. Sind die Mängel beseitigt, halten Sie das mit Datum und Unterschrift fest, zum Beispiel mit einem neuen Protokoll, das auf die Nummer des ersten verweist.</p>
<p>Danach folgt die Schlussrechnung. Dafür gibt es die <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage</a>, und Stundenlohnarbeiten weisen Sie mit dem <a href="/fixbill/de/regiebericht-vorlage/">Regiebericht</a> nach.</p>

<h2>Typische Fehler</h2>
<ul>
<li>Bekannte Mängel mündlich besprechen, aber nicht ins Protokoll schreiben.</li>
<li>Keine Frist für die Mängelbeseitigung vereinbaren.</li>
<li>Unterschrift ohne lesbaren Namen oder von jemandem, der nicht für den Auftraggeber handeln darf.</li>
<li>Bedienungsanleitungen und Garantiekarten übergeben, ohne es festzuhalten.</li>
</ul>
''',
    fine='Diese Vorlage ist ein Formular, um festzuhalten, was die Beteiligten bei der Abnahme vereinbart haben. Sie '
         'ist keine Rechtsberatung und sagt nichts über die rechtliche Wirkung im Einzelfall. Stand Dezember 2026. Im '
         'Zweifel fragen Sie Ihren Anwalt oder Ihre Handwerkskammer.',
    faq=[
        ('Kann der Auftraggeber die Abnahme wegen jedes kleinen Mangels verweigern?',
         'Nach § 640 Abs. 1 BGB kann die Abnahme wegen unwesentlicher Mängel nicht verweigert werden. Ist die VOB/B '
         'vereinbart, kann sie wegen wesentlicher Mängel bis zur Beseitigung verweigert werden (§ 12 Abs. 3 VOB/B). '
         'Ob ein Mangel wesentlich ist, hängt vom Einzelfall ab.'),
        ('Warum sollen bekannte Mängel ins Protokoll?',
         'Wer ein Werk trotz bekannten Mangels abnimmt, behält die Rechte auf Nacherfüllung, Selbstvornahme, '
         'Rücktritt und Minderung wegen dieses Mangels nur, wenn er sie sich bei der Abnahme vorbehält '
         '(§ 640 Abs. 3 BGB). Das Protokoll macht den Vorbehalt nachweisbar.'),
        ('Ist die Vorlage wirklich kostenlos?',
         'Ja. Die Vorlage ist ohne Anmeldung und ohne Einschränkung kostenlos. Ihre Eingaben und Unterschriften '
         'verlassen den Browser nicht.'),
    ],
)

# ------------------------------------------------------------------------------------------------ English (US)

_EN = dict(
    locale='en-US', currency='USD', decComma=False,
    g_s='Contractor', g_b='Customer', g_job='Job', g_what='Work completed', g_result='Result',
    g_end='Notes and sign-off', g_sig='Signatures on screen',
    s_name=('Business name', 'Smith Remodeling LLC'), s_addr=('Address', 'Street\nCity, State ZIP'),
    s_contact=('Phone or e-mail', 'name@example.com'),
    b_name=('Customer name', 'Customer name'), b_addr=('Customer address', 'Street\nCity, State ZIP'),
    number=('Form number', 'JC-1001'), date='Completion date',
    job=('Contract or estimate', 'For example: Estimate EST-1001 dated Nov 3'),
    site=('Job address', 'Street\nCity, State ZIP'),
    subject=('Description of work completed', 'What is being handed over?'),
    res_opts=[('ok', 'Accepted as complete, no open items'),
              ('defects', 'Accepted, subject to the punch list below'),
              ('refused', 'Not accepted')],
    reason=('Reason the work is not accepted', 'For example: work not finished, major defect'),
    defl=('Punch list', 'Punch list', 'Add an item', 'Item to complete or correct', 'Location', 'Complete by'),
    iteml=('Documents and items handed over', 'Documents and items handed over', 'Add a document or item',
           'Document or item', 'Qty'),
    notes=('Notes', 'For example: change orders, items the customer disputes'),
    signer=('Customer printed name', 'Printed name'),
    signer_c=('Contractor printed name', 'Printed name'),
    doc_title='Job Completion Form', no='No.', seller='Contractor', buyer='Customer', result_h='Result',
    nr='#',
    res_ok='The customer accepts the work as complete. No items remain open.',
    res_defects='The customer accepts the work, subject to the punch list items below.',
    reserve='The contractor will complete or correct each item within the time shown.',
    res_refused='The customer does not accept the work.', reason_l='Reason:',
    sign_contr='Contractor signature and date', sign_cust='Customer signature and date',
    made='Created with Fixbill · deriverge.com/fixbill',
    print='Print or save as PDF', reset='Start over',
    resetAsk='Clear what you typed and the signatures, and bring back the example?',
    preview='Job completion form preview',
    privacy='Your details stay in your browser (kept for your next visit on this device). Signatures are never '
            'saved and disappear when you reload the page. To get a PDF, choose “Save as PDF” in the print dialog.',
    noscript='The template needs JavaScript. What to put on a job completion form is listed below.',
    remove='Remove line', sig_clear='Clear',
    sig_hint='Sign in the box with a finger or the mouse. Without a signature, the printout keeps an empty line.',
    pad_cust='Customer signature', pad_contr='Contractor signature',
)

EN_COMPLETION = handover(
    id='en-job-completion', lang='en', html_lang='en', path='job-completion-form/',
    phrase='job completion form template',
    title='Free Job Completion Form Template with Punch List and Customer Sign-Off',
    desc='Free job completion form for contractors: what was done, a punch list with dates, documents handed over '
         'and both signatures on screen. Save as PDF or print. Nothing is uploaded.',
    h1='Job completion form template with punch list',
    lede='Write down what you finished, let the customer accept it as complete or with a punch list, and get both '
         'signatures right on your phone or tablet. Save the form as a PDF. Your details stay on your device.',
    jump='Fill in the completion form',
    card='Job completion form', card_text='Customer sign-off with a punch list and dates. Save as PDF.',
    base=EN, x_default=True, t=_EN,
    ex=dict(subject='Kitchen remodel per estimate: new base and wall cabinets, quartz countertop, tile backsplash, '
                    'sink and faucet installed, under-cabinet lights.',
            defects=[['Touch up paint on filler panel', 'Left of refrigerator', 'within 1 week'],
                     ['Adjust cabinet door alignment', 'Upper cabinet over sink', 'within 2 weeks']],
            items=[['Faucet manual and warranty card', '1'], ['Cabinet hinge spare parts', '1 bag'],
                   ['House key returned', '1']]),
    app_p='This completion form runs in your browser. The Fixbill app writes your estimates and invoices:',
    app_h2='Estimates and invoices from your phone',
    body='''
<h2>What goes on a job completion form</h2>
<ul>
<li>your business name and contact details, and the customer's name,</li>
<li>the job address and the contract or estimate the work belongs to,</li>
<li>the completion date,</li>
<li>a plain description of the work you are handing over,</li>
<li>the result: accepted as complete, accepted with a punch list, or not accepted and why,</li>
<li>a punch list: each open item with its location and the date you will finish it,</li>
<li>documents and items you hand over: manuals, warranty cards, paint codes, keys,</li>
<li>printed names and signatures of the customer and the contractor.</li>
</ul>
<p>The form records what you and the customer agreed when the job was handed over. It does not replace your contract and it is not legal advice.</p>

<h2>How to write a punch list</h2>
<p>One item per line, specific enough that someone else could find it: not “touch-ups”, but “touch up paint on the filler panel left of the refrigerator”. Put a date on every item. When an item is done, note it on a new form that refers to the number of this one, or have the customer initial it.</p>
<p>A short punch list is normal on most jobs. Writing it down at the walkthrough keeps it short: the customer sees that every point is listed and has a date, and you know exactly what to bring on the return visit.</p>

<h2>Estimate, work order, completion form, invoice</h2>
<p>The <a href="/fixbill/estimate-template/">estimate</a> sets the price before you start. A <a href="/fixbill/work-order-template/">work order</a> records hours and materials on the day. The completion form closes the job with the customer's sign-off, and the <a href="/fixbill/invoice-template/">invoice</a> asks for the final payment. Put the completion form number on the final invoice.</p>

<h2>Common mistakes</h2>
<ul>
<li>Walking the job with the customer but writing nothing down.</li>
<li>Punch list items without a date.</li>
<li>A signature nobody can read and no printed name.</li>
<li>Handing over manuals and warranty cards without noting it.</li>
</ul>
''',
    fine='This template is a form to record what the parties agreed. It is general information, not legal advice. '
         'Last checked December 2026.',
    faq=[
        ('What is the difference between a punch list and a job completion form?',
         'The punch list is the list of items still to finish or correct. The job completion form is the whole '
         'sign-off: what was done, whether the customer accepts it, the punch list and both signatures.'),
        ('Can the customer sign on my phone?',
         'Yes. The customer signs in the box with a finger and the signature appears in the PDF. It is not saved '
         'anywhere: reload the page and it is gone, so save the PDF first.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

# ------------------------------------------------------------------------------------------------ English (UK)

GB_SNAG = handover(
    id='en-gb-snag-list', lang='en-gb', html_lang='en-GB', path='en-gb/snag-list-template/',
    phrase='snag list template',
    title='Snag List Template and Job Sign-Off Sheet (UK): Free, Signed on Screen',
    desc='Free snag list template with a job sign-off sheet for tradesmen: what was done, each snag with location '
         'and date, documents handed over and both signatures on screen. Save as a PDF.',
    h1='Snag list template with job sign-off',
    lede='List the work you are handing over, note any snags with a date to put them right, and let the customer '
         'sign off on your phone or tablet. Save it as a PDF. Your details stay on your device.',
    jump='Fill in the snag list',
    card='Snag list and sign-off sheet (UK)', card_text='Job sign-off with snags, dates and both signatures. Save '
                                                        'as a PDF.',
    base=GB,
    t=dict(_EN, locale='en-GB', currency='GBP',
           g_s='Tradesman or contractor', g_what='Work completed',
           s_name=('Your name or business name', 'J. Smith Building'), s_addr=('Address', 'Street\nTown and postcode'),
           b_addr=('Customer address', 'Street\nTown and postcode'),
           number=('Sheet number', 'SO-0001'), date='Date of sign-off',
           job=('Job or quote', 'For example: Quote Q-0001, kitchen extension'),
           site=('Job address', 'Street\nTown and postcode'),
           res_opts=[('ok', 'Work signed off as complete, no snags'),
                     ('defects', 'Signed off subject to the snags listed below'),
                     ('refused', 'Not signed off')],
           reason=('Reason the work is not signed off', 'For example: work not finished, leak found'),
           defl=('Snag list', 'Snag list', 'Add a snag', 'Snag', 'Location', 'Put right by'),
           iteml=('Documents and items handed over', 'Documents and items handed over', 'Add a document or item',
                  'Document or item', 'Qty'),
           notes=('Notes', 'For example: extras agreed on site, anything the customer disputes'),
           doc_title='Job Completion and Sign-Off', result_h='Sign-off',
           res_ok='The customer has inspected the work and signs it off as complete. No snags were found.',
           res_defects='The customer signs off the work subject to the snags listed below.',
           reserve='The contractor will put each snag right within the time shown.',
           res_refused='The customer does not sign off the work.',
           sign_contr='Contractor signature and date',
           preview='Sign-off sheet preview', reset='Start again',
           noscript='The template needs JavaScript. What to put on a snag list is listed below.'),
    ex=dict(subject='Single storey rear extension as quoted: blockwork and roof, two windows and bifold doors, '
                    'plastering, first and second fix electrics, decoration.',
            defects=[['Paint run on skirting board', 'Kitchen, by the bifold doors', 'within 1 week'],
                     ['Window handle loose', 'Left window', 'within 1 week']],
            items=[['Electrical installation certificate', '1'], ['Window and door warranty', '1'],
                   ['Spare keys for bifold doors', '2']]),
    app_p='This snag list runs in your browser. The Fixbill app writes your quotes and invoices:',
    app_h2='Quotes and invoices from your phone',
    body='''
<h2>What to put on a snag list and sign-off sheet</h2>
<ul>
<li>your name or business name and how to reach you, and the customer's name,</li>
<li>the job address and the quote or job it belongs to,</li>
<li>the date you walk round the job with the customer,</li>
<li>what you are handing over, in words the customer understands,</li>
<li>the result: signed off, signed off with snags, or not signed off and why,</li>
<li>each snag on its own line, with where it is and the date you will put it right,</li>
<li>documents and items you hand over: certificates, manuals, warranties, spare keys,</li>
<li>printed names and signatures of the customer and you.</li>
</ul>
<p>The sheet records what you and the customer agreed at handover. It does not replace your contract, and it is not a building control document.</p>

<h2>Walk round the job together</h2>
<p>Do the snagging with the customer in daylight, room by room, before you take the last tools away. Write each snag down while you are standing in front of it, with a location precise enough that whoever comes back can find it: not “paint”, but “paint run on skirting board, kitchen, by the bifold doors”. Put a date on each one.</p>
<p>When the snags are done, write it down again: a new sheet that refers to the number of this one, signed by the customer, closes the job.</p>

<h2>From sign-off to final invoice</h2>
<p>Send the final invoice once the job is signed off and put the sheet number on it. For the invoice there is the <a href="/fixbill/en-gb/tradesman-invoice-template/">tradesman invoice template</a>, and day-to-day work is recorded on a <a href="/fixbill/en-gb/job-sheet-template/">job sheet</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li>Agreeing snags on the doorstep and writing nothing down.</li>
<li>Snags without a date to put them right.</li>
<li>Vague snags like “touch-ups” that nobody can check later.</li>
<li>Handing over certificates and keys without noting it.</li>
</ul>
''',
    fine='This template is a form to record what the parties agreed. It is general information, not legal advice. '
         'Last checked December 2026.',
    faq=[
        ('What is a snag?',
         'A snag is a small fault or unfinished detail found at the end of a job: a paint run, a loose handle, a '
         'missing bit of sealant. The snag list puts them all in one place with a date to fix each one.'),
        ('Can the customer sign on my phone?',
         'Yes. The customer signs in the box with a finger and the signature appears in the PDF. It is not saved '
         'anywhere: reload the page and it is gone, so save the PDF first.'),
        ('Is the template really free?',
         'Yes. The template is free with no sign-up and no limit, and what you type and sign never leaves your '
         'browser.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Czech

CS_PREDANI = handover(
    id='cs-predavaci-protokol', lang='cs', html_lang='cs', path='cs/predavaci-protokol-dila-vzor/',
    phrase='předávací protokol díla vzor',
    title='Předávací protokol díla vzor: předání a převzetí díla i stavby, s podpisy',
    desc='Vzor předávacího protokolu o předání a převzetí díla: převzetí bez výhrad, s výhradami nebo odmítnutí, '
         'soupis vad a nedodělků s termíny, předané doklady a podpisy obou stran na displeji. Uložení do PDF.',
    h1='Předávací protokol o předání a převzetí díla: vzor',
    lede='Zapište, co předáváte, jestli objednatel dílo přebírá bez výhrad, s výhradami, nebo ho nepřebírá, a do kdy '
         'odstraníte vady a nedodělky. Obě strany se podepíšou na telefonu nebo tabletu a protokol uložíte jako PDF. '
         'Všechno zůstává ve vašem prohlížeči.',
    jump='Vyplnit předávací protokol',
    card='Předávací protokol díla vzor', card_text='Předání a převzetí díla se soupisem vad, termíny a podpisy obou '
                                                   'stran.',
    base=CS_NABIDKA,
    t=dict(
        locale='cs-CZ', currency='CZK', decComma=True,
        g_s='Zhotovitel', g_b='Objednatel', g_job='Předání', g_what='Předmět předání',
        g_result='Výsledek převzetí', g_end='Poznámky a podpisy', g_sig='Podpisy na displeji',
        s_name=('Jméno nebo firma', 'Jan Novák, stavební práce'), s_addr=('Adresa', 'Ulice a číslo\nPSČ a obec'),
        s_contact=('E-mail nebo telefon', 'name@example.com'),
        b_name=('Jméno nebo firma', 'Jméno objednatele'), b_addr=('Adresa', 'Ulice a číslo\nPSČ a obec'),
        number=('Číslo protokolu', 'PP2026-001'), date='Datum předání a převzetí',
        job=('Smlouva nebo objednávka', 'Například: smlouva o dílo ze dne 3. 11. 2026, nabídka N2026-014'),
        site=('Místo provedení díla', 'Ulice a číslo\nPSČ a obec'),
        subject=('Předávané dílo', 'Co se předává?'),
        res_opts=[('ok', 'Dílo převzato bez výhrad'),
                  ('defects', 'Dílo převzato s výhradami, vady a nedodělky níže'),
                  ('refused', 'Dílo nepřevzato')],
        reason=('Důvod nepřevzetí', 'Například: dílo není dokončené, vada brání užívání'),
        defl=('Vady a nedodělky', 'Soupis vad a nedodělků', 'Přidat vadu', 'Vada nebo nedodělek', 'Místo',
              'Termín odstranění'),
        iteml=('Předané doklady a věci', 'Předané doklady a věci', 'Přidat doklad', 'Doklad nebo věc', 'Počet'),
        notes=('Poznámky a výhrady', 'Například: vícepráce, námitky zhotovitele k výhradám'),
        signer=('Jméno a příjmení čitelně (objednatel)', 'Jméno a příjmení'),
        signer_c=('Jméno a příjmení čitelně (zhotovitel)', 'Jméno a příjmení'),
        doc_title='Předávací protokol', no='č.', seller='Zhotovitel', buyer='Objednatel',
        result_h='Výsledek převzetí díla', nr='č.',
        res_ok='Objednatel dílo přebírá bez výhrad.',
        res_defects='Objednatel dílo přebírá s výhradami uvedenými v soupisu vad a nedodělků.',
        reserve='Zhotovitel vady a nedodělky odstraní v uvedených termínech.',
        res_refused='Objednatel dílo nepřebírá.', reason_l='Důvod:',
        sign_contr='Datum a podpis zhotovitele', sign_cust='Datum a podpis objednatele',
        made='Vytvořeno ve Fixbill · deriverge.com/fixbill',
        print='Vytisknout nebo uložit PDF', reset='Začít znovu',
        resetAsk='Smazat vyplněné údaje i podpisy a vrátit ukázku?', preview='Náhled předávacího protokolu',
        privacy='Údaje zůstávají jen ve vašem prohlížeči (uloží se pro příští návštěvu na tomto zařízení). Podpisy se '
                'neukládají a po obnovení stránky zmizí. PDF uložíte v dialogu tisku volbou „Uložit jako PDF“.',
        noscript='Vzor potřebuje zapnutý JavaScript. Co má předávací protokol obsahovat, najdete níže.',
        remove='Odebrat řádek', sig_clear='Smazat',
        sig_hint='Podepište se prstem nebo myší do rámečku. Bez podpisu zůstane ve výtisku prázdná linka.',
        pad_cust='Podpis objednatele', pad_contr='Podpis zhotovitele'),
    ex=dict(subject='Rekonstrukce koupelny podle smlouvy o dílo: obklady a dlažba, sprchový kout se zástěnou, '
                    'umyvadlo, WC, otopný žebřík, elektroinstalace.',
            defects=[['Silikonová spára u sprchové vaničky není souvislá', 'Koupelna, sprchový kout', 'do 7 dnů'],
                     ['Odštípnutá hrana obkladačky', 'Koupelna, stěna za WC', 'do 14 dnů']],
            items=[['Návod k termostatické baterii', '1'], ['Záruční list sprchové zástěny', '1'],
                   ['Vrácené klíče od bytu', '2']]),
    app_p='Předávací protokol vyplníte tady v prohlížeči. V aplikaci Fixbill píšete nabídky a faktury:',
    app_h2='Nabídky a faktury rovnou z telefonu',
    body='''
<h2>Co do předávacího protokolu patří</h2>
<ul>
<li>zhotovitel a objednatel, jejich adresy,</li>
<li>smlouva nebo objednávka, ke které dílo patří, a místo, kde bylo provedeno,</li>
<li>datum předání a převzetí,</li>
<li>co přesně se předává, při předání po částech i která část,</li>
<li>výsledek: převzato bez výhrad, převzato s výhradami, nebo nepřevzato a proč,</li>
<li>soupis vad a nedodělků: co, kde a do kdy se odstraní,</li>
<li>předané doklady a věci: návody, záruční listy, revizní zprávy, klíče,</li>
<li>čitelná jména a podpisy obou stran.</li>
</ul>
<p>Protokol zachycuje, co strany při předání zjistily a na čem se dohodly. Nenahrazuje smlouvu o dílo ani právní posouzení.</p>

<h2>Co říká občanský zákoník</h2>
<ul>
<li>Dílo je provedeno, je-li dokončeno a předáno (§ 2604). Dokončeno je, je-li předvedena jeho způsobilost sloužit svému účelu (§ 2605 odst. 1).</li>
<li>Objednatel převezme dokončené dílo s výhradami, nebo bez výhrad (§ 2605 odst. 1). Převezme-li ho bez výhrad, nepřizná mu soud právo ze zjevné vady díla, namítne-li zhotovitel, že právo nebylo uplatněno včas (§ 2605 odst. 2). Proto patří každá vada, kterou při předání vidíte, do soupisu.</li>
<li>Právo na zaplacení ceny díla vzniká provedením díla, pokud se strany nedohodly jinak; je-li dílo přejímáno po částech, vzniká za každou část při jejím provedení (§ 2610).</li>
<li>U stavby nemá objednatel právo odmítnout převzetí pro ojedinělé drobné vady, které samy o sobě ani ve spojení s jinými nebrání užívání stavby funkčně nebo esteticky, ani ho podstatně neomezují (§ 2628).</li>
<li>Skrytou vadu stavby má objednatel vytknout bez zbytečného odkladu poté, co ji mohl při dostatečné péči zjistit, nejpozději do pěti let od převzetí stavby (§ 2629 odst. 1).</li>
</ul>

<h2>Jak popsat vady a nedodělky</h2>
<p>Každou vadu napište na samostatný řádek s místem, kde je, a s termínem odstranění. „Obklady nejsou v pořádku“ nikomu nepomůže, „odštípnutá hrana obkladačky, koupelna, stěna za WC, druhá řada odspodu“ ano. Až vady odstraníte, zapište to znovu, například novým protokolem s odkazem na číslo prvního, a nechte ho objednatele podepsat.</p>
<p>Na převzaté dílo navazuje faktura. Vzor najdete na stránce <a href="/fixbill/cs/faktura-vzor/">faktura vzor</a>, průběžnou práci u zákazníka zachytíte <a href="/fixbill/cs/vykaz-prace-vzor/">výkazem práce</a>.</p>

<h2>Časté chyby</h2>
<ul>
<li>Vady se probrat ústně a nezapsat je.</li>
<li>Nedohodnout termín odstranění.</li>
<li>Podpis bez čitelného jména nebo od někoho, kdo za objednatele nemůže jednat.</li>
<li>Předat záruční listy a revizní zprávy, ale nezapsat to.</li>
</ul>
''',
    fine='Vzor je formulář, do kterého zapíšete, na čem se strany při předání dohodly. Není to právní rada a neříká '
         'nic o právních účincích v konkrétním případě. Stav k prosinci 2026. Ve sporných případech se obraťte na '
         'advokáta.',
    faq=[
        ('Jaký je rozdíl mezi převzetím s výhradami a bez výhrad?',
         'S výhradami objednatel dílo přebírá, ale do protokolu zapíše vady, které vidí. Převezme-li dílo bez '
         'výhrad, nepřizná mu soud právo ze zjevné vady, namítne-li zhotovitel, že ho neuplatnil včas '
         '(§ 2605 odst. 2 občanského zákoníku).'),
        ('Může objednatel odmítnout převzetí stavby kvůli drobnostem?',
         'U stavby ne kvůli ojedinělým drobným vadám, které samy o sobě ani ve spojení s jinými nebrání užívání '
         'stavby funkčně nebo esteticky, ani ho podstatně neomezují (§ 2628). Takové vady se zapíší do soupisu '
         's termínem odstranění.'),
        ('Je vzor opravdu zdarma?',
         'Ano. Vzor je zdarma bez registrace a bez omezení. Údaje ani podpisy neopouštějí váš prohlížeč.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Slovak

SK_PREBERACI = handover(
    id='sk-preberaci-protokol', lang='sk', html_lang='sk', path='sk/preberaci-protokol-diela-vzor/',
    phrase='preberací protokol diela vzor',
    title='Preberací protokol diela vzor: odovzdanie a prevzatie diela s podpismi',
    desc='Vzor protokolu o odovzdaní a prevzatí diela: prevzatie bez výhrad, s výhradami alebo odmietnutie, súpis '
         'vád a nedorobkov s termínmi, odovzdané doklady a podpisy oboch strán na displeji. Uloženie do PDF.',
    h1='Preberací protokol diela: vzor odovzdania a prevzatia',
    lede='Zapíšte, čo odovzdávate, či objednávateľ dielo preberá bez výhrad, s výhradami, alebo ho nepreberá, a do '
         'kedy odstránite vady a nedorobky. Obe strany sa podpíšu na telefóne alebo tablete a protokol uložíte ako '
         'PDF. Všetko zostáva vo vašom prehliadači.',
    jump='Vyplniť preberací protokol',
    card='Preberací protokol diela vzor', card_text='Odovzdanie a prevzatie diela so súpisom vád, termínmi a '
                                                    'podpismi oboch strán.',
    base=SK_PONUKA,
    t=dict(
        locale='sk-SK', currency='EUR', decComma=True,
        g_s='Zhotoviteľ', g_b='Objednávateľ', g_job='Odovzdanie', g_what='Predmet odovzdania',
        g_result='Výsledok prevzatia', g_end='Poznámky a podpisy', g_sig='Podpisy na displeji',
        s_name=('Meno alebo firma', 'Ján Novák, stavebné práce'), s_addr=('Adresa', 'Ulica a číslo\nPSČ a obec'),
        s_contact=('E-mail alebo telefón', 'name@example.com'),
        b_name=('Meno alebo firma', 'Meno objednávateľa'), b_addr=('Adresa', 'Ulica a číslo\nPSČ a obec'),
        number=('Číslo protokolu', 'PP2026-001'), date='Dátum odovzdania a prevzatia',
        job=('Zmluva alebo objednávka', 'Napríklad: zmluva o dielo zo dňa 3. 11. 2026, ponuka P2026-014'),
        site=('Miesto vykonania diela', 'Ulica a číslo\nPSČ a obec'),
        subject=('Odovzdávané dielo', 'Čo sa odovzdáva?'),
        res_opts=[('ok', 'Dielo prevzaté bez výhrad'),
                  ('defects', 'Dielo prevzaté s výhradami, vady a nedorobky nižšie'),
                  ('refused', 'Dielo neprevzaté')],
        reason=('Dôvod neprevzatia', 'Napríklad: dielo nie je dokončené, vada bráni užívaniu'),
        defl=('Vady a nedorobky', 'Súpis vád a nedorobkov', 'Pridať vadu', 'Vada alebo nedorobok', 'Miesto',
              'Termín odstránenia'),
        iteml=('Odovzdané doklady a veci', 'Odovzdané doklady a veci', 'Pridať doklad', 'Doklad alebo vec',
               'Počet'),
        notes=('Poznámky a výhrady', 'Napríklad: viacpráce, námietky zhotoviteľa k výhradám'),
        signer=('Meno a priezvisko čitateľne (objednávateľ)', 'Meno a priezvisko'),
        signer_c=('Meno a priezvisko čitateľne (zhotoviteľ)', 'Meno a priezvisko'),
        doc_title='Preberací protokol', no='č.', seller='Zhotoviteľ', buyer='Objednávateľ',
        result_h='Výsledok prevzatia diela', nr='č.',
        res_ok='Objednávateľ dielo preberá bez výhrad.',
        res_defects='Objednávateľ dielo preberá s výhradami uvedenými v súpise vád a nedorobkov.',
        reserve='Zhotoviteľ vady a nedorobky odstráni v uvedených termínoch.',
        res_refused='Objednávateľ dielo nepreberá.', reason_l='Dôvod:',
        sign_contr='Dátum a podpis zhotoviteľa', sign_cust='Dátum a podpis objednávateľa',
        made='Vytvorené vo Fixbill · deriverge.com/fixbill',
        print='Vytlačiť alebo uložiť PDF', reset='Začať odznova',
        resetAsk='Vymazať vyplnené údaje aj podpisy a vrátiť ukážku?', preview='Náhľad preberacieho protokolu',
        privacy='Údaje zostávajú len vo vašom prehliadači (uložia sa pre ďalšiu návštevu na tomto zariadení). '
                'Podpisy sa neukladajú a po obnovení stránky zmiznú. PDF uložíte v dialógu tlače voľbou „Uložiť ako '
                'PDF“.',
        noscript='Vzor potrebuje zapnutý JavaScript. Čo má preberací protokol obsahovať, nájdete nižšie.',
        remove='Odstrániť riadok', sig_clear='Vymazať',
        sig_hint='Podpíšte sa prstom alebo myšou do rámčeka. Bez podpisu zostane vo výtlačku prázdna čiara.',
        pad_cust='Podpis objednávateľa', pad_contr='Podpis zhotoviteľa'),
    ex=dict(subject='Rekonštrukcia kúpeľne podľa zmluvy o dielo: obklady a dlažba, sprchový kút so zástenou, '
                    'umývadlo, WC, vykurovací rebrík, elektroinštalácia.',
            defects=[['Silikónová škára pri sprchovej vaničke nie je súvislá', 'Kúpeľňa, sprchový kút', 'do 7 dní'],
                     ['Odštiepnutá hrana obkladačky', 'Kúpeľňa, stena za WC', 'do 14 dní']],
            items=[['Návod k termostatickej batérii', '1'], ['Záručný list sprchovej zásteny', '1'],
                   ['Vrátené kľúče od bytu', '2']]),
    app_p='Preberací protokol vyplníte tu v prehliadači. V aplikácii Fixbill píšete ponuky a faktúry:',
    app_h2='Ponuky a faktúry rovno z telefónu',
    body='''
<h2>Čo do preberacieho protokolu patrí</h2>
<ul>
<li>zhotoviteľ a objednávateľ a ich adresy,</li>
<li>zmluva alebo objednávka, ku ktorej dielo patrí, a miesto, kde bolo vykonané,</li>
<li>dátum odovzdania a prevzatia,</li>
<li>čo presne sa odovzdáva, pri odovzdaní po častiach aj ktorá časť,</li>
<li>výsledok: prevzaté bez výhrad, prevzaté s výhradami, alebo neprevzaté a prečo,</li>
<li>súpis vád a nedorobkov: čo, kde a do kedy sa odstráni,</li>
<li>odovzdané doklady a veci: návody, záručné listy, revízne správy, kľúče,</li>
<li>čitateľné mená a podpisy oboch strán.</li>
</ul>
<p>Protokol zachytáva, čo strany pri odovzdaní zistili a na čom sa dohodli. Nenahrádza zmluvu o dielo ani právne posúdenie.</p>

<h2>Čo hovorí Občiansky zákonník</h2>
<p>Pri zmluve o dielo podľa Občianskeho zákonníka sa cena platí až po skončení diela, ak nie je dohodnuté inak (§ 634 ods. 2). Pri zhotovení veci na zákazku zodpovedá zhotoviteľ za vady, ktoré má vec pri jej prevzatí objednávateľom (§ 646 ods. 1). Pri zhotovení stavby zodpovedá aj za vady, ktoré sa vyskytnú po prevzatí v záručnej dobe, a tá je tri roky odo dňa, keď si mal objednávateľ stavbu prevziať (§ 646 ods. 3). Dátum prevzatia v protokole je preto dôležitý.</p>
<p>Medzi podnikateľmi sa zmluva o dielo často spravuje Obchodným zákonníkom a vlastnými podmienkami zmluvy. Čo z nich vyplýva pre prevzatie, si overte v zmluve.</p>

<h2>Ako opísať vady a nedorobky</h2>
<p>Každú vadu napíšte na samostatný riadok s miestom, kde je, a s termínom odstránenia. „Obklady nie sú v poriadku“ nikomu nepomôže, „odštiepnutá hrana obkladačky, kúpeľňa, stena za WC, druhý rad odspodu“ áno. Keď vady odstránite, zapíšte to znova, napríklad novým protokolom s odkazom na číslo prvého, a dajte ho objednávateľovi podpísať.</p>
<p>Na prevzaté dielo nadväzuje faktúra. Vzor nájdete na stránke <a href="/fixbill/sk/faktura-vzor/">faktúra vzor</a>, priebežnú prácu u zákazníka zachytíte <a href="/fixbill/sk/vykaz-prace-vzor/">výkazom práce</a>.</p>

<h2>Časté chyby</h2>
<ul>
<li>Vady prebrať ústne a nezapísať ich.</li>
<li>Nedohodnúť termín odstránenia.</li>
<li>Podpis bez čitateľného mena alebo od niekoho, kto za objednávateľa nemôže konať.</li>
<li>Odovzdať záručné listy a revízne správy, ale nezapísať to.</li>
</ul>
''',
    fine='Vzor je formulár, do ktorého zapíšete, na čom sa strany pri odovzdaní dohodli. Nie je to právna rada a '
         'nehovorí nič o právnych účinkoch v konkrétnom prípade. Stav k decembru 2026. V sporných prípadoch sa '
         'obráťte na advokáta.',
    faq=[
        ('Prečo zapisovať dátum prevzatia?',
         'Pri zhotovení stavby podľa Občianskeho zákonníka plynie záručná doba tri roky odo dňa, keď si mal '
         'objednávateľ stavbu prevziať (§ 646 ods. 3). Protokol s dátumom a podpismi tento deň zachytí.'),
        ('Môže sa objednávateľ podpísať na mojom telefóne?',
         'Áno. Podpíše sa prstom do rámčeka a podpis sa objaví v PDF. Nikam sa neukladá: po obnovení stránky '
         'zmizne, preto si PDF najprv uložte.'),
        ('Je vzor naozaj zadarmo?',
         'Áno. Vzor je zadarmo bez registrácie a bez obmedzenia. Údaje ani podpisy neopúšťajú váš prehliadač.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Polish

PL_ODBIOR = handover(
    id='pl-protokol-odbioru', lang='pl', html_lang='pl', path='pl/protokol-odbioru-robot-wzor/',
    phrase='protokół odbioru robót wzór',
    title='Protokół odbioru robót wzór: odbiór prac z usterkami i podpisami, PDF',
    desc='Darmowy wzór protokołu odbioru robót i prac: odbiór bez zastrzeżeń, z zastrzeżeniami lub odmowa, wykaz '
         'wad i usterek z terminami, przekazane dokumenty i podpisy obu stron na ekranie. Zapis do PDF.',
    h1='Protokół odbioru robót: wzór z wykazem usterek',
    lede='Wystarczy wpisać, co jest przekazywane, czy zamawiający odbiera prace bez zastrzeżeń, z zastrzeżeniami, '
         'czy odmawia odbioru, oraz do kiedy zostaną usunięte wady i usterki. Obie strony podpisują się na telefonie '
         'lub tablecie, a protokół zapisuje się jako PDF. Dane zostają na tym urządzeniu.',
    jump='Formularz protokołu odbioru',
    card='Protokół odbioru robót wzór', card_text='Odbiór prac z wykazem usterek, terminami i podpisami obu stron.',
    base=PL,
    t=dict(
        locale='pl-PL', currency='PLN', decComma=True,
        g_s='Wykonawca', g_b='Zamawiający', g_job='Odbiór', g_what='Przedmiot odbioru',
        g_result='Wynik odbioru', g_end='Uwagi i podpisy', g_sig='Podpisy na ekranie',
        s_name=('Imię i nazwisko lub nazwa firmy', 'Usługi Remontowe Kowalski'),
        s_addr=('Adres', 'Ulica i numer\nKod pocztowy i miejscowość'),
        s_contact=('Telefon lub e-mail', 'name@example.com'),
        b_name=('Imię i nazwisko lub nazwa', 'Dane zamawiającego'),
        b_addr=('Adres', 'Ulica i numer\nKod pocztowy i miejscowość'),
        number=('Numer protokołu', 'PO/2026/001'), date='Data odbioru',
        job=('Umowa lub zlecenie', 'Na przykład: umowa z dnia 3.11.2026, wycena K/2026/014'),
        site=('Miejsce wykonania robót', 'Ulica i numer\nKod pocztowy i miejscowość'),
        subject=('Odbierane roboty', 'Jakie prace są odbierane?'),
        res_opts=[('ok', 'Odbiór bez zastrzeżeń'),
                  ('defects', 'Odbiór z zastrzeżeniami, wady i usterki poniżej'),
                  ('refused', 'Odmowa odbioru')],
        reason=('Przyczyna odmowy odbioru', 'Na przykład: roboty niezakończone, wada uniemożliwiająca użytkowanie'),
        defl=('Wady i usterki', 'Wykaz wad i usterek', 'Dodaj usterkę', 'Wada lub usterka', 'Miejsce',
              'Termin usunięcia'),
        iteml=('Przekazane dokumenty i rzeczy', 'Przekazane dokumenty i rzeczy', 'Dodaj dokument',
               'Dokument lub rzecz', 'Ilość'),
        notes=('Uwagi i zastrzeżenia', 'Na przykład: roboty dodatkowe, stanowisko wykonawcy wobec zastrzeżeń'),
        signer=('Imię i nazwisko czytelnie (zamawiający)', 'Imię i nazwisko'),
        signer_c=('Imię i nazwisko czytelnie (wykonawca)', 'Imię i nazwisko'),
        doc_title='Protokół odbioru robót', no='nr', seller='Wykonawca', buyer='Zamawiający',
        result_h='Wynik odbioru', nr='Lp.',
        res_ok='Zamawiający dokonuje odbioru robót bez zastrzeżeń.',
        res_defects='Zamawiający dokonuje odbioru robót z zastrzeżeniami wymienionymi w wykazie wad i usterek.',
        reserve='Wykonawca usunie wady i usterki w podanych terminach.',
        res_refused='Zamawiający odmawia dokonania odbioru robót.', reason_l='Przyczyna:',
        sign_contr='Data i podpis wykonawcy', sign_cust='Data i podpis zamawiającego',
        made='Utworzono w Fixbill · deriverge.com/fixbill',
        print='Drukuj lub zapisz PDF', reset='Zacznij od nowa',
        resetAsk='Usunąć wpisane dane i podpisy oraz przywrócić przykład?', preview='Podgląd protokołu odbioru',
        privacy='Dane zostają w przeglądarce (zapisane na następną wizytę na tym urządzeniu). Podpisy nie są '
                'zapisywane i znikają po odświeżeniu strony. PDF zapisuje się w oknie drukowania opcją „Zapisz jako '
                'PDF”.',
        noscript='Wzór wymaga JavaScriptu. Co powinien zawierać protokół odbioru, opisujemy niżej.',
        remove='Usuń wiersz', sig_clear='Wyczyść',
        sig_hint='Podpis palcem lub myszką w ramce. Bez podpisu na wydruku zostaje pusta linia.',
        pad_cust='Podpis zamawiającego', pad_contr='Podpis wykonawcy'),
    ex=dict(subject='Remont łazienki zgodnie z umową: płytki ścienne i podłogowe, kabina prysznicowa ze ścianką, '
                    'umywalka, WC podwieszane, grzejnik drabinkowy, instalacja elektryczna.',
            defects=[['Nieciągła fuga silikonowa przy brodziku', 'Łazienka, kabina prysznicowa', 'w ciągu 7 dni'],
                     ['Wyszczerbiona krawędź płytki', 'Łazienka, ściana za WC', 'w ciągu 14 dni']],
            items=[['Instrukcja baterii termostatycznej', '1'], ['Karta gwarancyjna kabiny prysznicowej', '1'],
                   ['Zwrócone klucze do mieszkania', '2']]),
    app_p='Protokół odbioru wypełnia się tutaj, w przeglądarce. W aplikacji Fixbill powstają wyceny i faktury:',
    app_h2='Wyceny i faktury prosto z telefonu',
    body='''
<h2>Co powinien zawierać protokół odbioru</h2>
<ul>
<li>dane wykonawcy i zamawiającego,</li>
<li>umowę lub zlecenie, którego dotyczy odbiór, oraz miejsce wykonania robót,</li>
<li>datę odbioru,</li>
<li>co dokładnie jest odbierane, a przy odbiorze częściowym także którą część,</li>
<li>wynik: odbiór bez zastrzeżeń, z zastrzeżeniami albo odmowa odbioru z podaniem przyczyny,</li>
<li>wykaz wad i usterek: co, gdzie i do kiedy zostanie usunięte,</li>
<li>przekazane dokumenty i rzeczy: instrukcje, karty gwarancyjne, protokoły pomiarów, klucze,</li>
<li>czytelne imiona i nazwiska oraz podpisy obu stron.</li>
</ul>
<p>Protokół zapisuje to, co strony stwierdziły i uzgodniły przy odbiorze. Nie zastępuje umowy ani porady prawnej. Nie zastępuje też formularzy z programów dotacyjnych: jeśli prace są rozliczane z dotacji, trzeba użyć wzoru, którego wymaga dany program.</p>

<h2>Odbiór w Kodeksie cywilnym</h2>
<ul>
<li>Przy umowie o dzieło zamawiający jest obowiązany odebrać dzieło, które przyjmujący zamówienie wydaje mu zgodnie ze swym zobowiązaniem (art. 643 k.c.).</li>
<li>W braku odmiennej umowy wynagrodzenie należy się w chwili oddania dzieła (art. 642 § 1 k.c.).</li>
<li>Przy umowie o roboty budowlane inwestor zobowiązuje się m.in. do odebrania obiektu i zapłaty umówionego wynagrodzenia (art. 647 k.c.).</li>
<li>W braku odmiennego postanowienia umowy inwestor jest obowiązany na żądanie wykonawcy przyjmować wykonane roboty częściowo, w miarę ich ukończenia, za zapłatą odpowiedniej części wynagrodzenia (art. 654 k.c.). Przy odbiorze częściowym warto więc w protokole napisać, której części dotyczy.</li>
</ul>

<h2>Jak opisać wady i usterki</h2>
<p>Każdą usterkę warto wpisać w osobnym wierszu, z miejscem i terminem usunięcia. „Płytki do poprawy” niczego nie wyjaśnia, „wyszczerbiona krawędź płytki, łazienka, ściana za WC, drugi rząd od dołu” już tak. Po usunięciu usterek dobrze jest to potwierdzić, na przykład nowym protokołem z odwołaniem do numeru pierwszego, podpisanym przez zamawiającego.</p>
<p>Po odbiorze przychodzi czas na fakturę. Do kolejnego zlecenia przyda się <a href="/fixbill/pl/kosztorys-wzor/">wzór kosztorysu</a>, a bieżące prace u klienta zapisuje <a href="/fixbill/pl/protokol-wykonania-prac-wzor/">protokół wykonania prac</a>.</p>

<h2>Najczęstsze błędy</h2>
<ul>
<li>Omówienie usterek ustnie, bez wpisania ich do protokołu.</li>
<li>Brak terminu usunięcia usterek.</li>
<li>Nieczytelny podpis bez imienia i nazwiska.</li>
<li>Przekazanie kart gwarancyjnych i kluczy bez odnotowania tego w protokole.</li>
</ul>
''',
    fine='Wzór jest formularzem do zapisania tego, co strony uzgodniły przy odbiorze. Nie jest poradą prawną i nie '
         'przesądza o skutkach prawnych w konkretnej sprawie. Stan na grudzień 2026. W razie wątpliwości warto '
         'zapytać prawnika.',
    faq=[
        ('Czym różni się odbiór z zastrzeżeniami od odmowy odbioru?',
         'Przy odbiorze z zastrzeżeniami zamawiający odbiera prace, a wady i usterki wpisuje do protokołu z '
         'terminem usunięcia. Przy odmowie odbioru nie odbiera ich wcale i podaje przyczynę. Co z tego wynika, '
         'zależy od umowy i okoliczności.'),
        ('Czy można odebrać roboty częściowo?',
         'Tak. W braku odmiennego postanowienia umowy inwestor jest obowiązany na żądanie wykonawcy przyjmować '
         'wykonane roboty częściowo, w miarę ich ukończenia (art. 654 k.c.). W protokole wystarczy opisać, której '
         'części dotyczy odbiór.'),
        ('Czy wzór jest naprawdę darmowy?',
         'Tak. Wzór jest darmowy, bez rejestracji i bez ograniczeń. Wpisane dane i podpisy nie opuszczają '
         'przeglądarki.'),
    ],
)

# ------------------------------------------------------------------------------------------------ French

FR_RECEPTION = handover(
    id='fr-pv-reception', lang='fr', html_lang='fr', path='fr/pv-reception-travaux-modele/',
    phrase='PV de réception de travaux modèle',
    title='PV de réception de travaux : modèle gratuit avec ou sans réserves, signé en ligne',
    desc="Modèle gratuit de procès-verbal de réception de travaux : réception sans réserve, avec réserves ou refus, "
         "liste des réserves avec délais, documents remis et signature des deux parties sur l'écran. En PDF.",
    h1='PV de réception de travaux : modèle avec ou sans réserves',
    lede="Indiquez les travaux réceptionnés, si le maître d'ouvrage les accepte sans réserve, avec réserves ou refuse "
         "la réception, et le délai pour lever chaque réserve. Les deux parties signent sur le téléphone ou la "
         "tablette et vous enregistrez le PV en PDF. Vos données restent sur votre appareil.",
    jump='Remplir le PV de réception',
    card='PV de réception de travaux modèle', card_text='Réception avec ou sans réserves, délais et signatures des '
                                                        'deux parties.',
    base=FR,
    t=dict(
        locale='fr-FR', currency='EUR', decComma=True,
        g_s='Entreprise', g_b="Maître d'ouvrage", g_job='Réception', g_what='Travaux réceptionnés',
        g_result='Décision', g_end='Observations et signatures', g_sig="Signatures sur l'écran",
        s_name=('Nom ou raison sociale', 'Martin Rénovation'), s_addr=('Adresse', 'Rue\nCode postal et ville'),
        s_contact=('Téléphone ou e-mail', 'name@example.com'),
        b_name=('Nom', "Nom du maître d'ouvrage"), b_addr=('Adresse', 'Rue\nCode postal et ville'),
        number=('Numéro du PV', 'PVR-2026-001'), date='Date de la réception',
        job=('Marché, devis ou contrat', 'Par exemple : devis D-2026-014 accepté le 3 novembre 2026'),
        site=('Adresse du chantier', 'Rue\nCode postal et ville'),
        subject=('Travaux réceptionnés', 'Quels travaux sont réceptionnés ?'),
        res_opts=[('ok', 'Réception sans réserve'),
                  ('defects', 'Réception avec les réserves ci-dessous'),
                  ('refused', 'Refus de réception')],
        reason=('Motif du refus', 'Par exemple : travaux inachevés, désordre important'),
        defl=('Réserves', 'Liste des réserves', 'Ajouter une réserve', 'Réserve', 'Emplacement', 'Délai de levée'),
        iteml=('Documents et objets remis', 'Documents et objets remis', 'Ajouter un document',
               'Document ou objet', 'Qté'),
        notes=('Observations', "Par exemple : travaux supplémentaires, observations de l'entreprise sur les "
                               "réserves"),
        signer=("Nom du signataire (maître d'ouvrage)", 'Nom et prénom'),
        signer_c=("Nom du signataire (entreprise)", 'Nom et prénom'),
        doc_title='Procès-verbal de réception des travaux', no='n°', seller='Entreprise',
        buyer="Maître d'ouvrage", result_h='Décision du maître d\'ouvrage', nr='n°',
        res_ok='La réception des travaux est prononcée sans réserve.',
        res_defects='La réception des travaux est prononcée avec les réserves énumérées ci-dessous.',
        reserve="L'entreprise s'engage à lever ces réserves dans les délais indiqués.",
        res_refused='La réception des travaux est refusée.', reason_l='Motif :',
        sign_contr="Date et signature de l'entreprise", sign_cust="Date et signature du maître d'ouvrage",
        made='Créé avec Fixbill · deriverge.com/fixbill',
        print='Imprimer ou enregistrer en PDF', reset='Recommencer',
        resetAsk="Effacer les données saisies et les signatures et revenir à l'exemple ?",
        preview='Aperçu du PV de réception',
        privacy='Vos données restent dans votre navigateur (gardées pour votre prochaine visite sur cet appareil). '
                'Les signatures ne sont jamais enregistrées et disparaissent quand vous rechargez la page. Pour un '
                "PDF, choisissez « Enregistrer au format PDF » dans la fenêtre d'impression.",
        noscript="Le modèle a besoin de JavaScript. Le contenu d'un PV de réception est décrit plus bas.",
        remove='Supprimer la ligne', sig_clear='Effacer',
        sig_hint="Signez dans le cadre avec le doigt ou la souris. Sans signature, le document imprimé garde une "
                 "ligne vide.",
        pad_cust="Signature du maître d'ouvrage", pad_contr="Signature de l'entreprise"),
    ex=dict(subject='Rénovation de la salle de bains selon devis : faïence et carrelage, douche à l\'italienne '
                    'avec paroi, meuble vasque, WC suspendu, sèche-serviettes.',
            defects=[['Joint silicone discontinu au receveur de douche', 'Salle de bains, douche', 'sous 7 jours'],
                     ['Carreau ébréché', 'Salle de bains, mur derrière le WC', 'sous 15 jours']],
            items=[['Notice du mitigeur thermostatique', '1'], ['Certificat de garantie de la paroi de douche', '1'],
                   ['Clés du logement rendues', '2']]),
    app_p="Ce PV de réception se remplit ici, dans le navigateur. L'application Fixbill fait vos devis et vos "
          "factures :",
    app_h2='Devis et factures depuis votre téléphone',
    body='''
<h2>Ce que doit contenir le PV de réception</h2>
<ul>
<li>l'entreprise et le maître d'ouvrage, avec leurs coordonnées,</li>
<li>le devis ou le marché concerné et l'adresse du chantier,</li>
<li>la date de la réception,</li>
<li>les travaux réceptionnés, et en cas de réception partielle, la partie concernée,</li>
<li>la décision : réception sans réserve, avec réserves, ou refus motivé,</li>
<li>la liste des réserves : quoi, où, et dans quel délai elles seront levées,</li>
<li>les documents et objets remis : notices, garanties, attestations, clés,</li>
<li>les noms et les signatures des deux parties.</li>
</ul>
<p>Le PV consigne ce que les parties ont constaté et convenu lors de la réception. Il ne remplace ni le contrat ni un conseil juridique.</p>

<h2>Ce que dit le Code civil</h2>
<p>L'article 1792-6 du Code civil définit la réception comme l'acte par lequel le maître de l'ouvrage déclare accepter l'ouvrage avec ou sans réserves. Elle intervient à la demande de la partie la plus diligente, à l'amiable ou, à défaut, judiciairement, et elle est dans tous les cas prononcée contradictoirement.</p>
<p>Le même article prévoit la garantie de parfait achèvement : pendant un an à compter de la réception, l'entrepreneur doit réparer les désordres signalés par le maître de l'ouvrage, soit par des réserves mentionnées au procès-verbal de réception, soit par notification écrite pour ceux révélés après. Les délais des travaux de réparation sont fixés d'un commun accord. À défaut d'accord ou en cas d'inexécution dans le délai fixé, les travaux peuvent, après mise en demeure restée infructueuse, être exécutés aux frais et risques de l'entrepreneur. La garantie ne s'étend pas aux travaux nécessaires pour remédier à l'usure normale ou à l'usage.</p>
<p>D'où l'intérêt d'écrire chaque réserve dans le PV, avec un délai convenu.</p>

<h2>Bien rédiger les réserves</h2>
<p>Une réserve par ligne, avec l'emplacement et un délai. « Carrelage à reprendre » ne dit rien, « carreau ébréché, salle de bains, mur derrière le WC, deuxième rang en partant du bas » permet de le retrouver. Une fois les réserves levées, consignez-le à nouveau, par exemple dans un nouveau PV qui renvoie au numéro du premier, signé par le maître d'ouvrage.</p>
<p>Ensuite vient la facture de solde. Pour la facture, il y a le <a href="/fixbill/fr/facture-auto-entrepreneur/">modèle de facture auto-entrepreneur</a>, et les interventions courantes se notent sur un <a href="/fixbill/fr/bon-intervention-modele/">bon d'intervention</a>.</p>

<h2>Erreurs fréquentes</h2>
<ul>
<li>Discuter des défauts sur place sans les écrire dans le PV.</li>
<li>Des réserves sans délai de levée.</li>
<li>Une signature illisible, sans nom.</li>
<li>Remettre les notices et les garanties sans le noter.</li>
</ul>
''',
    fine="Ce modèle est un formulaire pour consigner ce que les parties ont convenu. Il ne constitue pas un conseil "
         "juridique et ne préjuge pas des effets juridiques dans un cas donné. État au mois de décembre 2026.",
    faq=[
        ('Quelle différence entre une réception avec réserves et un refus de réception ?',
         "Avec réserves, le maître d'ouvrage accepte l'ouvrage et liste les défauts constatés, que l'entreprise "
         "doit lever. En cas de refus, il n'accepte pas l'ouvrage et indique le motif."),
        ('Combien de temps dure la garantie de parfait achèvement ?',
         "Un an à compter de la réception, selon l'article 1792-6 du Code civil. Elle couvre les désordres signalés "
         "par des réserves au PV ou par notification écrite pour ceux révélés après la réception."),
        ('Le modèle est-il vraiment gratuit ?',
         "Oui. Le modèle est gratuit, sans inscription et sans limite. Vos données et les signatures ne quittent "
         "pas votre navigateur."),
    ],
)

# ------------------------------------------------------------------------------------------------ Spanish

ES_RECEPCION = handover(
    id='es-acta-recepcion', lang='es', html_lang='es', path='es/acta-recepcion-obra-modelo/',
    phrase='acta de recepción de obra modelo',
    title='Acta de recepción de obra: modelo gratis con o sin reservas, firmado en pantalla',
    desc='Modelo gratuito de acta de recepción de obra: recepción sin reservas, con reservas o rechazo, lista de '
         'defectos con plazos, documentación entregada y firma de las dos partes en la pantalla. En PDF.',
    h1='Acta de recepción de obra: modelo con o sin reservas',
    lede='Apunta qué se entrega, si el cliente recibe la obra sin reservas, con reservas o la rechaza, y en qué plazo '
         'se subsanan los defectos. Las dos partes firman en el móvil o la tablet y guardas el acta en PDF. Tus datos '
         'se quedan en tu dispositivo.',
    jump='Rellenar el acta de recepción',
    card='Acta de recepción de obra modelo', card_text='Recepción con o sin reservas, plazos y firmas de las dos '
                                                       'partes.',
    base=ES,
    t=dict(
        locale='es-ES', currency='EUR', decComma=True,
        g_s='Constructor o empresa', g_b='Promotor o cliente', g_job='Recepción', g_what='Obra que se entrega',
        g_result='Resultado de la recepción', g_end='Observaciones y firmas', g_sig='Firmas en pantalla',
        s_name=('Nombre o razón social', 'Reformas García'),
        s_addr=('Domicilio', 'Calle y número\nCódigo postal y localidad'),
        s_contact=('Teléfono o correo', 'name@example.com'),
        b_name=('Nombre', 'Nombre del cliente'), b_addr=('Domicilio', 'Calle y número\nCódigo postal y localidad'),
        number=('Número de acta', 'AR-2026-001'), date='Fecha de recepción',
        job=('Contrato o presupuesto', 'Por ejemplo: presupuesto P-2026-014 aceptado el 3 de noviembre de 2026'),
        site=('Dirección de la obra', 'Calle y número\nCódigo postal y localidad'),
        subject=('Obra o trabajos que se reciben', '¿Qué se entrega?'),
        res_opts=[('ok', 'Recibida sin reservas'),
                  ('defects', 'Recibida con las reservas indicadas abajo'),
                  ('refused', 'Recepción rechazada')],
        reason=('Motivo del rechazo', 'Por ejemplo: obra sin terminar, defecto grave'),
        defl=('Reservas', 'Defectos observados', 'Añadir defecto', 'Defecto', 'Lugar', 'Plazo para subsanar'),
        iteml=('Documentación y objetos entregados', 'Documentación y objetos entregados', 'Añadir documento',
               'Documento u objeto', 'Cant.'),
        notes=('Observaciones', 'Por ejemplo: trabajos adicionales, garantías acordadas'),
        signer=('Nombre de quien firma (cliente)', 'Nombre y apellidos'),
        signer_c=('Nombre de quien firma (empresa)', 'Nombre y apellidos'),
        doc_title='Acta de recepción de obra', no='n.º', seller='Constructor', buyer='Promotor o cliente',
        result_h='Resultado de la recepción', nr='n.º',
        res_ok='La obra se recibe sin reservas.',
        res_defects='La obra se recibe con las reservas que se indican a continuación.',
        reserve='Los defectos observados deberán quedar subsanados en los plazos indicados.',
        res_refused='Se rechaza la recepción de la obra.', reason_l='Motivo:',
        sign_contr='Fecha y firma del constructor', sign_cust='Fecha y firma del promotor o cliente',
        made='Creado con Fixbill · deriverge.com/fixbill',
        print='Imprimir o guardar en PDF', reset='Empezar de nuevo',
        resetAsk='¿Borrar los datos y las firmas y volver al ejemplo?', preview='Vista previa del acta',
        privacy='Tus datos se quedan en el navegador (guardados para tu próxima visita en este dispositivo). Las '
                'firmas no se guardan y desaparecen al recargar la página. Para el PDF, elige «Guardar como PDF» en '
                'la ventana de impresión.',
        noscript='La plantilla necesita JavaScript. Lo que debe llevar un acta de recepción está más abajo.',
        remove='Quitar línea', sig_clear='Borrar',
        sig_hint='Firma en el recuadro con el dedo o el ratón. Sin firma, el documento impreso deja una línea en '
                 'blanco.',
        pad_cust='Firma del cliente', pad_contr='Firma del constructor'),
    ex=dict(subject='Reforma del baño según presupuesto: alicatado y solado, plato de ducha con mampara, mueble de '
                    'lavabo, inodoro suspendido, radiador toallero.',
            defects=[['Junta de silicona discontinua en el plato de ducha', 'Baño, ducha', '7 días'],
                     ['Azulejo desconchado', 'Baño, pared detrás del inodoro', '15 días']],
            items=[['Manual del grifo termostático', '1'], ['Garantía de la mampara', '1'],
                   ['Llaves de la vivienda devueltas', '2']]),
    app_p='Esta acta se rellena aquí, en el navegador. En la app Fixbill haces presupuestos y facturas:',
    app_h2='Presupuestos y facturas desde el móvil',
    body='''
<h2>Qué debe llevar el acta de recepción</h2>
<ul>
<li>los datos del constructor o la empresa y del promotor o cliente,</li>
<li>el contrato o presupuesto al que corresponde y la dirección de la obra,</li>
<li>la fecha de recepción,</li>
<li>qué se recibe y, si es una recepción parcial, qué fase,</li>
<li>el resultado: sin reservas, con reservas o rechazo motivado,</li>
<li>los defectos observados: qué, dónde y en qué plazo se subsanan,</li>
<li>la documentación y los objetos entregados: manuales, garantías, certificados, llaves,</li>
<li>los nombres y las firmas de las dos partes.</li>
</ul>
<p>El acta deja constancia de lo que las partes comprobaron y acordaron en la entrega. No sustituye al contrato ni a un asesoramiento legal.</p>

<h2>La recepción en la Ley de Ordenación de la Edificación</h2>
<p>Si tu obra está sujeta a la Ley 38/1999 de Ordenación de la Edificación (LOE), su artículo 6 regula la recepción:</p>
<ul>
<li>Es el acto por el cual el constructor, una vez concluida la obra, la entrega al promotor y este la acepta. Puede hacerse con o sin reservas (art. 6.1).</li>
<li>Debe consignarse en un acta firmada, al menos, por el promotor y el constructor, que recoge, entre otras cosas, las partes, la declaración de recepción con o sin reservas, especificadas de manera objetiva, y el plazo en que deberán quedar subsanados los defectos observados. Una vez subsanados, se hace constar en un acta aparte (art. 6.2).</li>
<li>El promotor puede rechazar la recepción si considera que la obra no está terminada o no se adecua a las condiciones contractuales. El rechazo debe motivarse por escrito en el acta, que fija un nuevo plazo para la recepción (art. 6.3).</li>
<li>Salvo pacto en contrario, la recepción tiene lugar dentro de los treinta días siguientes a la terminación, y se entiende tácitamente producida si en ese plazo el promotor no pone de manifiesto reservas o rechazo motivado por escrito (art. 6.4).</li>
<li>Los plazos de responsabilidad y garantía de la ley se cuentan desde la fecha del acta de recepción (art. 6.5).</li>
</ul>
<p>El acta de la LOE incluye además datos que esta plantilla no cubre, como el certificado final de obra y el coste final de la ejecución material. En reformas y trabajos más pequeños, el acta sirve igualmente para dejar por escrito lo que se acordó en la entrega.</p>

<h2>Cómo describir los defectos</h2>
<p>Un defecto por línea, con el lugar y el plazo. «Alicatado mal» no dice nada; «azulejo desconchado, baño, pared detrás del inodoro, segunda fila desde abajo» sí. Cuando estén subsanados, déjalo por escrito en un acta nueva que haga referencia al número de la primera, firmada por el cliente.</p>
<p>Después llega la factura final. Para el siguiente encargo tienes la <a href="/fixbill/es/modelo-presupuesto-obra/">plantilla de presupuesto de obra</a>, y el trabajo diario se apunta en el <a href="/fixbill/es/parte-de-trabajo-plantilla/">parte de trabajo</a>.</p>

<h2>Errores habituales</h2>
<ul>
<li>Hablar de los defectos en la obra y no apuntarlos en el acta.</li>
<li>Reservas sin plazo para subsanarlas.</li>
<li>Una firma ilegible, sin nombre.</li>
<li>Entregar manuales y garantías sin dejar constancia.</li>
</ul>
''',
    fine='Esta plantilla es un formulario para dejar constancia de lo que acordaron las partes. No es asesoramiento '
         'legal ni dice nada sobre los efectos jurídicos en un caso concreto. Revisada en diciembre de 2026. Si '
         'tienes dudas, consulta a un abogado.',
    faq=[
        ('¿Qué diferencia hay entre recibir con reservas y rechazar la recepción?',
         'Con reservas, el cliente acepta la obra y anota los defectos que deben subsanarse en un plazo. Si la '
         'rechaza, no la acepta y debe indicar el motivo. En las obras sujetas a la LOE, el rechazo se motiva por '
         'escrito en el acta, que fija un nuevo plazo para la recepción (art. 6.3).'),
        ('¿Puede el cliente firmar en mi móvil?',
         'Sí. Firma con el dedo en el recuadro y la firma aparece en el PDF. No se guarda en ningún sitio: al '
         'recargar la página desaparece, así que guarda antes el PDF.'),
        ('¿La plantilla es gratis de verdad?',
         'Sí. Es gratis, sin registro y sin límite, y lo que escribes y firmas no sale de tu navegador.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Italian

IT_FINE_LAVORI = handover(
    id='it-verbale-fine-lavori', lang='it', html_lang='it', path='it/verbale-fine-lavori-fac-simile/',
    phrase='verbale di fine lavori fac simile',
    title='Verbale di fine lavori fac simile per lavori privati: consegna e accettazione',
    desc="Fac simile di verbale di fine lavori e consegna per lavori privati: accettazione senza riserve, con "
         "riserve o rifiuto, elenco dei vizi con termini, documenti consegnati e firme sullo schermo. In PDF.",
    h1='Verbale di fine lavori e consegna: fac simile',
    lede="Scrivi cosa consegni, se il committente accetta l'opera senza riserve, con riserve o non la accetta, ed "
         "entro quando verranno eliminati i vizi. Firmate entrambi su telefono o tablet e salva il verbale in PDF. "
         "I dati restano sul tuo dispositivo.",
    jump='Compila il verbale',
    card='Verbale di fine lavori fac simile', card_text='Consegna e accettazione con riserve, termini e firme di '
                                                        'entrambe le parti.',
    base=IT,
    t=dict(
        locale='it-IT', currency='EUR', decComma=True,
        g_s='Impresa', g_b='Committente', g_job='Consegna', g_what="Opera consegnata",
        g_result='Esito', g_end='Note e firme', g_sig='Firme sullo schermo',
        s_name=('Ragione sociale o nome', 'Edilizia Rossi'), s_addr=('Sede', 'Via e numero\nCAP e comune'),
        s_contact=('Telefono o e-mail', 'name@example.com'),
        b_name=('Nome', 'Nome del committente'), b_addr=('Indirizzo', 'Via e numero\nCAP e comune'),
        number=('Numero del verbale', 'VFL-2026-001'), date='Data di consegna',
        job=('Contratto o preventivo', 'Ad esempio: preventivo 2026/014 accettato il 3 novembre 2026'),
        site=('Indirizzo del cantiere', 'Via e numero\nCAP e comune'),
        subject=('Lavori eseguiti e consegnati', 'Cosa viene consegnato?'),
        res_opts=[('ok', 'Opera accettata senza riserve'),
                  ('defects', 'Opera accettata con le riserve indicate sotto'),
                  ('refused', 'Opera non accettata')],
        reason=('Motivo della mancata accettazione', 'Ad esempio: lavori non ultimati, vizio grave'),
        defl=('Riserve', 'Vizi e difformità', 'Aggiungi vizio', 'Vizio o difformità', 'Posizione',
              'Termine per eliminarlo'),
        iteml=('Documenti e oggetti consegnati', 'Documenti e oggetti consegnati', 'Aggiungi documento',
               'Documento o oggetto', 'Q.tà'),
        notes=('Note', "Ad esempio: lavori extra, osservazioni dell'impresa sulle riserve"),
        signer=('Nome di chi firma (committente)', 'Nome e cognome'),
        signer_c=("Nome di chi firma (impresa)", 'Nome e cognome'),
        doc_title='Verbale di fine lavori e consegna', no='n.', seller='Impresa', buyer='Committente',
        result_h='Esito della verifica', nr='n.',
        res_ok="Il committente accetta l'opera senza riserve.",
        res_defects="Il committente accetta l'opera con le riserve indicate di seguito.",
        reserve="L'impresa elimina i vizi e le difformità entro i termini indicati.",
        res_refused="Il committente non accetta l'opera.", reason_l='Motivo:',
        sign_contr="Data e firma dell'impresa", sign_cust='Data e firma del committente',
        made='Creato con Fixbill · deriverge.com/fixbill',
        print='Stampa o salva in PDF', reset='Ricomincia',
        resetAsk="Cancellare i dati inseriti e le firme e tornare all'esempio?", preview='Anteprima del verbale',
        privacy='I dati restano nel tuo browser (salvati per la prossima visita su questo dispositivo). Le firme non '
                'vengono salvate e spariscono quando ricarichi la pagina. Per il PDF scegli «Salva come PDF» nella '
                'finestra di stampa.',
        noscript='Il modello richiede JavaScript. Cosa scrivere nel verbale è descritto più sotto.',
        remove='Rimuovi riga', sig_clear='Cancella',
        sig_hint='Firma nel riquadro con il dito o il mouse. Senza firma, nella stampa resta una riga vuota.',
        pad_cust='Firma del committente', pad_contr="Firma dell'impresa"),
    ex=dict(subject='Ristrutturazione del bagno come da preventivo: rivestimenti e pavimento, doccia a filo '
                    'pavimento con box, mobile lavabo, WC sospeso, scaldasalviette.',
            defects=[['Fuga in silicone non continua sul piatto doccia', 'Bagno, doccia', 'entro 7 giorni'],
                     ['Piastrella scheggiata', 'Bagno, parete dietro il WC', 'entro 15 giorni']],
            items=[['Libretto del miscelatore termostatico', '1'], ['Garanzia del box doccia', '1'],
                   ["Chiavi dell'appartamento restituite", '2']]),
    app_p="Questo verbale si compila qui, nel browser. Con l'app Fixbill fai preventivi e fatture:",
    app_h2='Preventivi e fatture dal telefono',
    body='''
<h2>Cosa scrivere nel verbale</h2>
<ul>
<li>i dati dell'impresa e del committente,</li>
<li>il contratto o il preventivo di riferimento e l'indirizzo del cantiere,</li>
<li>la data di consegna,</li>
<li>quali lavori vengono consegnati e, in caso di consegna parziale, quale parte,</li>
<li>l'esito: accettazione senza riserve, con riserve oppure mancata accettazione con il motivo,</li>
<li>l'elenco di vizi e difformità: cosa, dove ed entro quando verranno eliminati,</li>
<li>i documenti e gli oggetti consegnati: libretti, garanzie, dichiarazioni di conformità, chiavi,</li>
<li>i nomi e le firme di entrambe le parti.</li>
</ul>
<p>Il verbale registra quello che le parti hanno constatato e concordato alla consegna. Non sostituisce il contratto né una consulenza legale, e non è la comunicazione di fine lavori da presentare al Comune.</p>

<h2>Cosa dice il Codice civile</h2>
<ul>
<li>Il committente, prima di ricevere la consegna, ha diritto di verificare l'opera compiuta. La verifica va fatta appena l'appaltatore lo mette in condizione di eseguirla (art. 1665 c.c.).</li>
<li>Se, nonostante l'invito dell'appaltatore, il committente tralascia la verifica senza giusti motivi o non ne comunica il risultato entro un breve termine, l'opera si considera accettata. Se riceve senza riserve la consegna, l'opera si considera accettata anche se la verifica non è stata fatta (art. 1665 c.c.).</li>
<li>Salvo diversa pattuizione o uso contrario, l'appaltatore ha diritto al pagamento quando l'opera è accettata (art. 1665 c.c.).</li>
<li>La garanzia per vizi e difformità non è dovuta se il committente ha accettato l'opera e i vizi erano da lui conosciuti o riconoscibili, purché non siano stati taciuti in malafede dall'appaltatore. I vizi vanno denunciati entro sessanta giorni dalla scoperta e l'azione si prescrive in due anni dalla consegna (art. 1667 c.c.).</li>
</ul>
<p>Per questo conviene scrivere nel verbale ogni vizio visibile al momento della consegna, come riserva.</p>

<h2>Come descrivere i vizi</h2>
<p>Un vizio per riga, con la posizione e un termine. «Piastrelle da sistemare» non dice nulla, «piastrella scheggiata, bagno, parete dietro il WC, seconda fila dal basso» sì. Quando i vizi sono eliminati, mettilo per iscritto in un nuovo verbale che richiama il numero del primo, firmato dal committente.</p>
<p>Poi arriva la fattura a saldo. Per il prossimo lavoro c'è il <a href="/fixbill/it/modello-preventivo-edile/">modello di preventivo per lavori edili</a>, e il lavoro di ogni giorno si annota nel <a href="/fixbill/it/rapportino-di-lavoro-modello/">rapportino di lavoro</a>.</p>

<h2>Errori frequenti</h2>
<ul>
<li>Parlare dei difetti in cantiere senza scriverli nel verbale.</li>
<li>Riserve senza un termine per eliminarle.</li>
<li>Una firma illeggibile, senza nome.</li>
<li>Consegnare libretti e garanzie senza annotarlo.</li>
</ul>
''',
    fine="Questo modello è un modulo per registrare ciò che le parti hanno concordato. Non è una consulenza legale e "
         "non dice nulla sugli effetti giuridici nel singolo caso. Aggiornato a dicembre 2026.",
    faq=[
        ('Che differenza c’è tra accettare con riserve e non accettare?',
         "Con riserve il committente accetta l'opera e scrive nel verbale i vizi che vanno eliminati entro un "
         "termine. Se non la accetta, lo indica con il motivo. Se riceve la consegna senza riserve, l'opera si "
         "considera accettata (art. 1665 c.c.)."),
        ('Il committente può firmare sul mio telefono?',
         'Sì. Firma con il dito nel riquadro e la firma compare nel PDF. Non viene salvata da nessuna parte: '
         'ricaricando la pagina sparisce, quindi salva prima il PDF.'),
        ('Il modello è davvero gratis?',
         'Sì. È gratuito, senza registrazione e senza limiti, e i dati e le firme non escono dal browser.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Portuguese (BR)

PT_ENTREGA = handover(
    id='pt-termo-entrega-obra', lang='pt', html_lang='pt-BR', path='pt/termo-de-entrega-de-obra-modelo/',
    phrase='termo de entrega de obra modelo',
    title='Termo de entrega de obra: modelo grátis com ressalvas e assinatura na tela',
    desc='Modelo de termo de entrega e recebimento de obra: recebimento sem ressalvas, com ressalvas ou recusa, '
         'lista de pendências com prazos, documentos entregues e assinatura das duas partes na tela. Em PDF.',
    h1='Modelo de termo de entrega e recebimento de obra',
    lede='Anote o que está sendo entregue, se o contratante recebe a obra sem ressalvas, com ressalvas ou recusa o '
         'recebimento, e o prazo para corrigir cada pendência. As duas partes assinam no celular ou no tablet e você '
         'salva o termo em PDF. Seus dados ficam no seu aparelho.',
    jump='Preencher o termo de entrega',
    card='Termo de entrega de obra modelo', card_text='Recebimento com ou sem ressalvas, prazos e assinaturas das '
                                                      'duas partes.',
    base=PT_ORCAMENTO,
    t=dict(
        locale='pt-BR', currency='BRL', decComma=True,
        g_s='Contratada', g_b='Contratante', g_job='Entrega', g_what='Obra ou serviço entregue',
        g_result='Resultado', g_end='Observações e assinaturas', g_sig='Assinaturas na tela',
        s_name=('Nome ou razão social', 'Silva Reformas'), s_addr=('Endereço', 'Rua e número\nCEP, cidade e UF'),
        s_contact=('Telefone ou e-mail', 'name@example.com'),
        b_name=('Nome', 'Nome do contratante'), b_addr=('Endereço', 'Rua e número\nCEP, cidade e UF'),
        number=('Número do termo', 'TE-2026-001'), date='Data da entrega',
        job=('Contrato ou orçamento', 'Por exemplo: orçamento ORC-2026-014 aprovado em 3/11/2026'),
        site=('Endereço da obra', 'Rua e número\nCEP, cidade e UF'),
        subject=('Serviços entregues', 'O que está sendo entregue?'),
        res_opts=[('ok', 'Obra recebida sem ressalvas'),
                  ('defects', 'Obra recebida com as ressalvas abaixo'),
                  ('refused', 'Recebimento recusado')],
        reason=('Motivo da recusa', 'Por exemplo: obra não concluída, defeito grave'),
        defl=('Pendências', 'Pendências e ressalvas', 'Adicionar pendência', 'Pendência', 'Local',
              'Prazo para correção'),
        iteml=('Documentos e itens entregues', 'Documentos e itens entregues', 'Adicionar documento',
               'Documento ou item', 'Qtd.'),
        notes=('Observações', 'Por exemplo: serviços extras, garantia combinada'),
        signer=('Nome de quem assina (contratante)', 'Nome completo'),
        signer_c=('Nome de quem assina (contratada)', 'Nome completo'),
        doc_title='Termo de Entrega e Recebimento de Obra', no='nº', seller='Contratada', buyer='Contratante',
        result_h='Resultado do recebimento', nr='nº',
        res_ok='O contratante recebe a obra sem ressalvas.',
        res_defects='O contratante recebe a obra com as ressalvas relacionadas abaixo.',
        reserve='A contratada corrigirá as pendências nos prazos indicados.',
        res_refused='O contratante recusa o recebimento da obra.', reason_l='Motivo:',
        sign_contr='Assinatura da contratada e data', sign_cust='Assinatura do contratante e data',
        made='Criado com o Fixbill · deriverge.com/fixbill',
        print='Imprimir ou salvar em PDF', reset='Começar de novo',
        resetAsk='Apagar o que você preencheu e as assinaturas e voltar ao exemplo?',
        preview='Prévia do termo de entrega',
        privacy='Seus dados ficam no navegador (guardados para a próxima visita neste aparelho). As assinaturas não '
                'são guardadas e somem quando você recarrega a página. Para gerar o PDF, escolha “Salvar como PDF” '
                'na janela de impressão.',
        noscript='O modelo precisa de JavaScript. O que colocar no termo de entrega está descrito abaixo.',
        remove='Remover linha', sig_clear='Limpar',
        sig_hint='Assine no quadro com o dedo ou o mouse. Sem assinatura, a impressão deixa uma linha em branco.',
        pad_cust='Assinatura do contratante', pad_contr='Assinatura da contratada'),
    ex=dict(subject='Reforma do banheiro conforme orçamento: revestimento e piso, box de vidro, gabinete com cuba, '
                    'vaso sanitário, chuveiro elétrico.',
            defects=[['Rejunte de silicone falhado no box', 'Banheiro, box', 'em 7 dias'],
                     ['Azulejo lascado', 'Banheiro, parede atrás do vaso', 'em 15 dias']],
            items=[['Manual do chuveiro', '1'], ['Termo de garantia do box', '1'],
                   ['Chaves do imóvel devolvidas', '2']]),
    app_p='Este termo é preenchido aqui, no navegador. No aplicativo Fixbill você faz seus orçamentos:',
    app_h2='Orçamentos direto do celular',
    body='''
<h2>O que colocar no termo de entrega</h2>
<ul>
<li>os dados da contratada e do contratante,</li>
<li>o contrato ou orçamento a que a obra se refere e o endereço da obra,</li>
<li>a data da entrega,</li>
<li>o que está sendo entregue e, na entrega parcial, qual etapa,</li>
<li>o resultado: recebida sem ressalvas, com ressalvas ou recusada, com o motivo,</li>
<li>as pendências: o quê, onde e em que prazo serão corrigidas,</li>
<li>os documentos e itens entregues: manuais, termos de garantia, notas, chaves,</li>
<li>os nomes e as assinaturas das duas partes.</li>
</ul>
<p>O termo registra o que as partes verificaram e combinaram na entrega. Não substitui o contrato nem orientação jurídica. Este modelo é para obras e serviços particulares; obras públicas seguem regras e modelos próprios.</p>

<h2>O que diz o Código Civil</h2>
<ul>
<li>Concluída a obra de acordo com o ajuste, ou o costume do lugar, o dono é obrigado a recebê-la. Pode, porém, rejeitá-la se o empreiteiro se afastou das instruções recebidas e dos planos dados, ou das regras técnicas em trabalhos de tal natureza (art. 615).</li>
<li>Nesses casos, quem encomendou a obra pode, em vez de rejeitá-la, recebê-la com abatimento no preço (art. 616).</li>
</ul>
<p>Por isso vale escrever no termo cada problema que se vê na entrega, com o prazo para corrigir.</p>

<h2>Como descrever as pendências</h2>
<p>Uma pendência por linha, com o local e o prazo. “Azulejo com problema” não diz nada; “azulejo lascado, banheiro, parede atrás do vaso, segunda fileira de baixo” diz. Quando tudo estiver corrigido, registre isso em um novo termo que cite o número do primeiro, assinado pelo contratante.</p>
<p>Para o próximo serviço há o <a href="/fixbill/pt/modelo-orcamento-servico/">modelo de orçamento</a>, e o trabalho do dia a dia vai na <a href="/fixbill/pt/modelo-ordem-de-servico/">ordem de serviço</a>.</p>

<h2>Erros comuns</h2>
<ul>
<li>Conversar sobre os problemas na obra e não anotar no termo.</li>
<li>Pendências sem prazo para correção.</li>
<li>Assinatura ilegível e sem nome.</li>
<li>Entregar manuais e garantias sem registrar.</li>
</ul>
''',
    fine='Este modelo é um formulário para registrar o que as partes combinaram. Não é orientação jurídica e não diz '
         'nada sobre os efeitos jurídicos em um caso concreto. Situação em dezembro de 2026. Em caso de dúvida, fale '
         'com um advogado.',
    faq=[
        ('Qual a diferença entre receber com ressalvas e recusar?',
         'Com ressalvas, o contratante recebe a obra e anota as pendências, com prazo para correção. Na recusa, '
         'ele não recebe a obra e informa o motivo.'),
        ('O cliente pode assinar no meu celular?',
         'Pode. Ele assina com o dedo no quadro e a assinatura aparece no PDF. Ela não fica guardada em lugar '
         'nenhum: some quando você recarrega a página, então salve o PDF antes.'),
        ('O modelo é grátis mesmo?',
         'Sim. É grátis, sem cadastro e sem limite, e o que você digita e assina não sai do seu navegador.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Dutch

NL_OPLEVER = handover(
    id='nl-opleverformulier', lang='nl', html_lang='nl', path='nl/opleverformulier/',
    phrase='opleverformulier, opleverformulier voorbeeld, opleverformulier bouw, opleverformulier schilderwerk',
    title='Opleverformulier voor bouw en klussen: gratis invullen en tekenen',
    desc='Gratis opleverformulier voor vakmensen: wat er is opgeleverd, opleverpunten met plaats en hersteltermijn, '
         'overgedragen documenten en de handtekening van beide partijen op het scherm. Opslaan als PDF.',
    h1='Opleverformulier: de oplevering van uw werk vastleggen',
    lede='Leg vast wat u oplevert, of de opdrachtgever het werk accepteert, met of zonder opleverpunten, en wanneer '
         'elk punt is hersteld. Beide partijen tekenen op uw telefoon of tablet, u slaat het formulier op als PDF. '
         'Voor vakmensen die werk opleveren aan een klant, niet voor de oplevering van een huurwoning.',
    jump='Opleverformulier invullen',
    card='Opleverformulier', card_text='Oplevering van werk met opleverpunten, termijnen en twee handtekeningen. '
                                       'Als PDF.',
    base=NL_APP,
    t=dict(
        locale='nl-NL', currency='EUR', decComma=True,
        g_s='Opdrachtnemer', g_b='Opdrachtgever', g_job='Oplevering', g_what='Wat wordt opgeleverd',
        g_result='Resultaat van de oplevering', g_end='Opmerkingen en handtekeningen',
        g_sig='Handtekeningen op het scherm',
        s_name=('Bedrijfsnaam of naam', 'Schildersbedrijf Jansen'),
        s_addr=('Adres', 'Straat en huisnummer\nPostcode en plaats'),
        s_contact=('Telefoon of e-mail', 'naam@example.com'),
        b_name=('Naam of bedrijf', 'Naam van de opdrachtgever'),
        b_addr=('Adres', 'Straat en huisnummer\nPostcode en plaats'),
        number=('Nummer', 'OP-2026-001'), date='Datum van oplevering',
        job=('Opdracht of offerte', 'Bijvoorbeeld offerte 2026-118 van 3 november'),
        site=('Adres van het werk', 'Straat en huisnummer\nPostcode en plaats'),
        subject=('Opgeleverd werk', 'Welke werkzaamheden worden opgeleverd?'),
        res_opts=[('ok', 'Opgeleverd, geen gebreken geconstateerd'),
                  ('defects', 'Opgeleverd met de opleverpunten hieronder'),
                  ('refused', 'Niet geaccepteerd')],
        reason=('Reden', 'Bijvoorbeeld werk niet af, ernstig gebrek'),
        defl=('Opleverpunten', 'Opleverpunten', 'Punt toevoegen', 'Opleverpunt', 'Plaats', 'Hersteld binnen'),
        iteml=('Overgedragen documenten en zaken', 'Overgedragen documenten en zaken', 'Document of zaak toevoegen',
               'Document of zaak', 'Aantal'),
        notes=('Opmerkingen', 'Bijvoorbeeld meerwerk dat ter plaatse is afgesproken, punten waarover u het niet eens '
                              'bent'),
        signer=('Naam opdrachtgever', 'Voor- en achternaam'),
        signer_c=('Naam opdrachtnemer', 'Voor- en achternaam'),
        doc_title='Opleverformulier', no='Nr.', seller='Opdrachtnemer', buyer='Opdrachtgever',
        result_h='Resultaat van de oplevering', nr='Nr.',
        res_ok='De opdrachtgever heeft het werk gecontroleerd en accepteert het. Er zijn geen gebreken geconstateerd.',
        res_defects='De opdrachtgever accepteert het werk met de opleverpunten hieronder.',
        reserve='De opdrachtnemer herstelt elk punt binnen de genoemde termijn.',
        res_refused='De opdrachtgever accepteert het werk niet.', reason_l='Reden:',
        sign_contr='Datum, handtekening opdrachtnemer', sign_cust='Datum, handtekening opdrachtgever',
        made='Gemaakt met Fixbill · deriverge.com/fixbill',
        print='Printen of opslaan als PDF', reset='Opnieuw beginnen',
        resetAsk='Alle ingevulde gegevens en handtekeningen wissen en het voorbeeld terugzetten?',
        preview='Voorbeeld van het opleverformulier',
        privacy='Uw gegevens blijven in de browser (bewaard voor uw volgende bezoek op dit apparaat). Handtekeningen '
                'worden niet bewaard en verdwijnen als u de pagina opnieuw laadt. Een PDF slaat u op in het '
                'printvenster met ‘Opslaan als PDF’.',
        noscript='Voor dit formulier is JavaScript nodig. Wat er op een opleverformulier hoort, leest u hieronder.',
        remove='Regel verwijderen', sig_clear='Wissen',
        sig_hint='Teken met uw vinger of de muis in het vak. Zonder handtekening blijft er op de afdruk een lege lijn '
                 'staan.',
        pad_cust='Handtekening opdrachtgever', pad_contr='Handtekening opdrachtnemer'),
    ex=dict(subject='Schilderwerk binnen volgens offerte: wanden en plafonds van woonkamer en hal gesausd, kozijnen '
                    'en binnendeuren gelakt.',
            defects=[['Verfdruppel op de plint', 'Woonkamer, bij de schuifpui', 'binnen 1 week'],
                     ['Kale plek op het kozijn bijwerken', 'Hal, voordeur', 'binnen 1 week']],
            items=[['Kleurcodes en restant verf', '1'], ['Reservesleutel teruggegeven', '1']]),
    app_p='Dit opleverformulier vult u hier in de browser in. Met de app Fixbill maakt u offertes en facturen:',
    app_h2='Offertes en facturen vanaf uw telefoon',
    body='''
<h2>Voor wie dit opleverformulier is</h2>
<p>Dit formulier is voor vakmensen die klaar werk opleveren aan hun klant: een schilder, tegelzetter, installateur, hovenier of aannemer bij een verbouwing. Het is niet bedoeld voor de oplevering van een huurwoning of bedrijfsruimte aan het einde van de huur, en het is geen ROZ-model. Zoekt u een checklist voor een huurwoning, dan is dit niet het juiste formulier.</p>

<h2>Wat er op een opleverformulier staat</h2>
<ul>
<li>opdrachtnemer en opdrachtgever, met adres,</li>
<li>de opdracht of offerte waar het werk bij hoort, en het adres van het werk,</li>
<li>de datum van oplevering,</li>
<li>wat er precies wordt opgeleverd,</li>
<li>het resultaat: opgeleverd zonder punten, opgeleverd met opleverpunten, of niet geaccepteerd en waarom,</li>
<li>elk opleverpunt apart: wat, waar en binnen welke termijn het wordt hersteld,</li>
<li>overgedragen documenten en zaken: handleidingen, garantiebewijzen, kleurcodes, sleutels,</li>
<li>namen en handtekeningen van beide partijen.</li>
</ul>
<p>Het formulier legt vast wat u en de opdrachtgever bij de oplevering hebben vastgesteld en afgesproken. Het vervangt uw afspraken of contract niet en is geen juridisch advies.</p>

<h2>Samen het werk doorlopen</h2>
<p>Loop het werk samen met de opdrachtgever na, bij daglicht en ruimte voor ruimte, voordat u het laatste gereedschap meeneemt. Schrijf elk punt op terwijl u ervoor staat, zo precies dat wie terugkomt het kan vinden: niet ‘verf’, maar ‘verfdruppel op de plint, woonkamer, bij de schuifpui’. Zet bij elk punt een termijn.</p>
<p>Zijn de punten hersteld, leg dat dan opnieuw vast: een nieuw formulier dat naar het nummer van dit formulier verwijst en door de opdrachtgever is getekend, sluit de klus af.</p>

<h2>Van oplevering naar eindfactuur</h2>
<p>Stuur de eindfactuur als het werk is opgeleverd en vermeld het nummer van het opleverformulier. Uren en materiaal op de dag zelf legt u vast met de <a href="/fixbill/nl/werkbon-maken/">werkbon</a>, een betaling met een <a href="/fixbill/nl/kwitantie-maken/">kwitantie</a>.</p>

<h2>Veelgemaakte fouten</h2>
<ul>
<li>Opleverpunten mondeling bespreken en niets opschrijven.</li>
<li>Opleverpunten zonder termijn.</li>
<li>Vage punten zoals ‘bijwerken’ die later niemand kan controleren.</li>
<li>Sleutels en garantiebewijzen overdragen zonder het te noteren.</li>
</ul>
''',
    fine='Dit formulier legt vast wat de partijen bij de oplevering hebben afgesproken. Het is een algemeen '
         'hulpmiddel, geen juridisch advies, en zegt niets over de juridische gevolgen van de oplevering. Stand van '
         'zaken: december 2026.',
    faq=[
        ('Wat zijn opleverpunten?',
         'Opleverpunten zijn kleine gebreken of onafgemaakte details die bij de oplevering worden gevonden: een '
         'verfdruppel, een losse deurkruk, een ontbrekende kitnaad. Op het formulier staat elk punt met de plaats en '
         'een termijn voor herstel.'),
        ('Is dit een opleverformulier voor een huurwoning?',
         'Nee. Dit formulier is voor de oplevering van werk door een vakman aan een opdrachtgever. Voor de oplevering '
         'van een huurwoning of bedrijfsruimte aan het einde van de huur is een ander formulier nodig.'),
        ('Kan de opdrachtgever op mijn telefoon tekenen?',
         'Ja. De opdrachtgever tekent met een vinger in het vak en de handtekening staat in de PDF. Ze wordt nergens '
         'bewaard: laadt u de pagina opnieuw, dan is ze weg. Sla de PDF dus eerst op.'),
        ('Is het echt gratis?',
         'Ja. Zonder account en zonder limiet, en wat u invult en tekent, verlaat uw browser niet.'),
    ],
)

HANDOVER_PAGES = [EN_COMPLETION, GB_SNAG, CS_PREDANI, SK_PREBERACI, DE_ABNAHME, FR_RECEPTION, ES_RECEPCION,
                  IT_FINE_LAVORI, PL_ODBIOR, PT_ENTREGA, NL_OPLEVER]
