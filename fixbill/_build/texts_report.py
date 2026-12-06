# Job report template pages (added 6 December 2026): a signed on-site work report in local formats
# (Regiebericht, Arbeitsbericht, work order, job sheet, výkaz práce, protokół wykonania prac, parte de trabajo,
# bon d'intervention, rapportino, ordem de serviço). Same page structure as texts_intent.py; the form is the
# 'report' kind of fixbill/gen.js (lines for labour, material and travel, optional prices, signature pads).
#
# Search phrases: Google autocomplete (client=chrome, hl/gl per country), 6 December 2026.
# Legal statements were checked on 6 December 2026 against: VOB/B § 2 Abs. 10 and § 15 (dejure.org),
# § 35a Abs. 5 EStG (gesetze-im-internet.de), § 2604 and § 2605 občanského zákoníku (zakonyprolidi.cz),
# art. 643 and 647 Kodeksu cywilnego (tekst jednolity Dz.U. 2026 poz. 795, api.sejm.gov.pl),
# art. 34.9 Estatuto de los Trabajadores (boe.es), art. 39 VI and 40 Código de Defesa do Consumidor (planalto.gov.br).
# The Slovak, French, Italian, English and Dutch pages make no legal statements: nothing was verified for them.
# Dutch (added 6 December 2026, tool pages only, texts_lang.NL): autocomplete hl=nl, gl=nl, measured by the
# coordinator the same day: "werkbon maken" -> in excel, gratis, in word, digitale werkbon maken, zelf werkbon
# maken; "werkbon voorbeeld" -> excel, word, pdf, gratis, bouw, installatietechniek, garage; "werkbon template" ->
# excel, word; "werkbon app" -> gratis, zzp, bouw, digitale werkbon app. Vocabulary from the app (l10n/doc/nl.json
# report, workDate, workDone, reportConfirm, contractor, reportCustomer; l10n/app/nl.json line_labour,
# line_material, line_travel, work_done_hint, sp_callout).
#
# The Fixbill app does not make job reports yet. Each page has exactly one sentence that names the app next to
# the report (`in_app`: today's wording, wording once the app has it); REPORT_IN_APP switches all of them.
# Everything else about the app stays limited to quotes and invoices. `body` is trusted HTML; everything else is
# escaped. No long dashes anywhere.
from texts_intent import CS, DE, EN, ES, FR, GB, IT, PL
from texts_intent2 import CS_NABIDKA, PT_ORCAMENTO, SK_PONUKA
from texts_lang import NL_APP

REPORT_IN_APP = False  # True once the app can create job reports: switches the one app sentence on every page


def report(*, base, t, ex, tax=None, taxrate=None, in_app, app_h2, faq, **page):
    """A job report page. `t` holds the labels of one language, `ex` the example content, `base` a page in the
    same language whose app box (bullets and note) is reused."""
    lab, mat, trav = t['lab'], t['mat'], t['trav']
    tax_fields = []
    if tax:
        tax_fields.append(('tax', t['tax'], 'tax', '', '', None))
        if taxrate:
            tax_fields.append(('taxrate', taxrate[0], 'text', taxrate[1], '', None))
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
        (t['g_work'], [('work', t['work'][0], 'area', t['work'][1], ex['work'], None)]),
        ('list', 'labour'), ('list', 'material'), ('list', 'travel'),
        (t['g_prices'], [('prices', t['prices'], 'check', '', '', None)]),
    ]
    if tax_fields:
        groups.append((t['g_tax'], tax_fields, 'prices-only'))
    groups += [
        (t['g_end'], [('notes', t['notes'][0], 'area', t['notes'][1], '', None),
                      ('confirm', t['confirm'][0], 'area', '', t['confirm'][1], None),
                      ('signer', t['signer'][0], 'text', t['signer'][1], '', None)]),
        ('sign', t['g_sig']),
    ]
    lists = [
        dict(key='labour', legend=lab[0], title=lab[1], add=lab[2], cols=['d', 'q', 'p'],
             labels=[lab[3], lab[4], lab[5]], head=[lab[3], lab[4], lab[5]], ex=ex['labour']),
        dict(key='material', legend=mat[0], title=mat[1], add=mat[2], cols=['d', 'q', 'u', 'p'],
             labels=list(mat[3:7]), head=list(mat[3:7]), ex=ex['material']),
        dict(key='travel', legend=trav[0], title=trav[1], add=trav[2], cols=['d', 'q', 'u', 'p'],
             labels=list(trav[3:7]), head=list(trav[3:7]), ex=ex['travel']),
    ]
    page['gen'] = dict(
        kind='report', locale=t['locale'], currency=t['currency'], decComma=t['decComma'],
        sign=[['contr', t['sign_contr']], ['cust', t['sign_cust']]], made=t['made'],
        doc=dict(title=t['doc_title'], no=t['no'], seller=t['seller'], buyer=t['buyer'], amount=t['amount'],
                 hoursTotal=t['hours_total'], net=t['net'], tax=t['taxname'], total=t['total']),
        ui=dict(print=t['print'], reset=t['reset'], resetAsk=t['resetAsk'], preview=t['preview'],
                privacy=t['privacy'], noscript=t['noscript'], remove=t['remove'], sig_clear=t['sig_clear'],
                sig_hint=t['sig_hint'], pads=[('cust', t['pad_cust']), ('contr', t['pad_contr'])]),
        groups=groups, lists=lists, tax=tax or [],
    )
    page['app'] = dict(h2=app_h2, p=in_app[1] if REPORT_IN_APP else in_app[0],
                       bullets=base['app']['bullets'], note=base['app']['note'])
    page['in_app'] = in_app
    page['faq'] = faq
    page.setdefault('crumb', 'Fixbill')
    page.setdefault('hreflang_group', 'report')
    return page


# ------------------------------------------------------------------------------------------------ German

_DE = dict(
    locale='de-DE', currency='EUR', decComma=True,
    g_s='Ihr Betrieb', g_b='Auftraggeber', g_job='Bericht', g_work='Ausgeführte Arbeiten', g_prices='Preise',
    g_tax='Umsatzsteuer', g_end='Bestätigung', g_sig='Unterschriften auf dem Bildschirm',
    s_name=('Firma oder Name', 'Elektro Muster'), s_addr=('Anschrift', 'Straße und Hausnummer\nPLZ und Ort'),
    s_contact=('Telefon oder E-Mail', 'name@example.com'),
    b_name=('Name oder Firma', 'Name des Auftraggebers'), b_addr=('Anschrift', 'Straße und Hausnummer\nPLZ und Ort'),
    number=('Nummer', 'RB-2026-001'), date='Datum',
    job=('Bauvorhaben oder Auftrag', 'z. B. Umbau EG, Auftrag 2026-118'),
    site=('Ort der Ausführung', 'Straße und Hausnummer\nPLZ und Ort'),
    work=('Beschreibung der Arbeiten', 'Was wurde wo gemacht?'),
    lab=('Arbeitszeit', 'Arbeitszeit', 'Person hinzufügen', 'Name', 'Stunden', 'Stundensatz'),
    mat=('Material und Geräte', 'Material und Geräte', 'Position hinzufügen', 'Material oder Gerät', 'Menge',
         'Einheit', 'Einzelpreis'),
    trav=('Anfahrt', 'Anfahrt', 'Fahrt hinzufügen', 'Fahrt', 'Menge', 'Einheit', 'Preis'),
    prices='Preise anzeigen (sonst ohne Preise und Summen)', tax='Umsatzsteuer',
    notes=('Bemerkungen', 'z. B. offene Punkte, Behinderungen, Wartezeiten'),
    confirm=('Bestätigungstext über den Unterschriften', ''),
    signer=('Name des Unterzeichners (Auftraggeber)', 'Vor- und Nachname in Druckschrift'),
    doc_title='', no='Nr.', seller='Auftragnehmer', buyer='Auftraggeber', amount='Betrag',
    hours_total='Stunden gesamt', net='Summe netto', taxname='USt.', total='Gesamtbetrag',
    sign_contr='Datum, Unterschrift Auftragnehmer', sign_cust='Datum, Unterschrift Auftraggeber',
    made='Erstellt mit Fixbill · deriverge.com/fixbill',
    print='Drucken oder als PDF speichern', reset='Neu beginnen',
    resetAsk='Alle Eingaben und Unterschriften löschen und das Beispiel wiederherstellen?', preview='Vorschau',
    privacy='Ihre Eingaben bleiben im Browser (für den nächsten Besuch auf diesem Gerät gespeichert). '
            'Unterschriften werden nicht gespeichert und verschwinden beim Neuladen der Seite. Als PDF speichern Sie '
            'im Druckdialog mit „Als PDF speichern“.',
    noscript='Für die Vorlage wird JavaScript benötigt. Was in den Bericht gehört, finden Sie weiter unten.',
    remove='Zeile entfernen', sig_clear='Löschen',
    sig_hint='Mit dem Finger oder der Maus in das Feld schreiben. Ohne Unterschrift bleibt im Ausdruck eine Linie '
             'frei.',
    pad_cust='Unterschrift Auftraggeber', pad_contr='Unterschrift Auftragnehmer',
)
_DE_TAX = [('none', 'Ohne Umsatzsteuer ausweisen', '', ''), ('19', '19 % Umsatzsteuer', '', ''),
           ('7', '7 % Umsatzsteuer', '', ''),
           ('none-k', 'Kleinunternehmer (§ 19 UStG)', 'Gemäß § 19 UStG wird keine Umsatzsteuer berechnet.', '')]

DE_REGIE = report(
    id='de-regiebericht', lang='de', html_lang='de', path='de/regiebericht-vorlage/', phrase='Regiebericht Vorlage',
    title='Regiebericht Vorlage kostenlos: online ausfüllen, unterschreiben, PDF',
    desc='Regiebericht Vorlage für Handwerk und Bau: Stunden, Material und Anfahrt eintragen, vom Auftraggeber auf '
         'dem Bildschirm unterschreiben lassen und als PDF speichern. Mit Hinweisen zu § 15 VOB/B.',
    h1='Regiebericht Vorlage zum Ausfüllen und Unterschreiben',
    lede='Tragen Sie Stunden, Material und Anfahrt ein, lassen Sie den Auftraggeber direkt auf dem Handy oder Tablet '
         'unterschreiben und speichern Sie den Regiebericht als PDF. Preise blenden Sie nur bei Bedarf ein. Ihre '
         'Eingaben bleiben auf Ihrem Gerät.',
    jump='Regiebericht ausfüllen',
    card='Regiebericht Vorlage', card_text='Stundenlohnarbeiten auf der Baustelle nachweisen und vor Ort '
                                           'unterschreiben lassen.',
    base=DE, tax=_DE_TAX,
    t=dict(_DE, doc_title='Regiebericht',
           confirm=('Bestätigungstext über den Unterschriften',
                    'Die oben aufgeführten Stunden, Materialien und Leistungen wurden im Stundenlohn ausgeführt. '
                    'Der Auftraggeber bestätigt Art und Umfang.')),
    ex=dict(work='Zusätzliche Steckdosen und Leitungen im Büro 1.04 nach Anweisung der Bauleitung verlegt.\n'
                 'Wandschlitze hergestellt und wieder verschlossen.',
            labour=[['Monteur', '6,5', '58'], ['Helfer', '6,5', '42']],
            material=[['NYM-J 3x1,5 mm²', '40', 'm', '1,35'], ['Schalterdose', '6', 'Stück', '0,90'],
                      ['Mauernutfräse', '1', 'Tag', '45']],
            travel=[['Anfahrt', '1', 'pauschal', '35']]),
    in_app=('Den Regiebericht erstellen Sie hier im Browser. In der App Fixbill schreiben Sie Angebote und '
            'Rechnungen:',
            'Den Regiebericht gibt es jetzt auch in der App Fixbill, zusammen mit Angeboten und Rechnungen:'),
    app_h2='Angebot und Rechnung direkt vom Handy',
    body='''
<h2>Was in einen Regiebericht gehört</h2>
<p>Ein Regiebericht, auch Regiezettel oder Stundenlohnzettel genannt, weist Arbeiten nach, die nicht zum Pauschal- oder Einheitspreis vereinbart sind, sondern nach Aufwand bezahlt werden. Damit der Auftraggeber ihn prüfen und abzeichnen kann, sollten diese Angaben drinstehen:</p>
<ul>
<li>Bauvorhaben, Auftraggeber und Ort der Ausführung,</li>
<li>Datum und eine fortlaufende Nummer,</li>
<li>eine Beschreibung der Arbeiten, die man prüfen kann: was, wo, auf wessen Anweisung,</li>
<li>für jede Person die geleisteten Stunden,</li>
<li>Material und Geräte mit Menge und Einheit,</li>
<li>Anfahrt, wenn sie gesondert berechnet wird,</li>
<li>Datum, Unterschrift und Name des Auftraggebers oder seines Bauleiters.</li>
</ul>
<p>Preise müssen nicht auf dem Regiebericht stehen. Viele Betriebe lassen nur Stunden und Mengen bestätigen und rechnen später ab. In der Vorlage sind Preise deshalb ausgeschaltet, bis Sie sie einblenden.</p>

<h2>Stundenlohnarbeiten nach VOB/B</h2>
<p>Haben Sie die VOB/B vereinbart, regelt sie Stundenlohnarbeiten genau:</p>
<ul>
<li>Stundenlohnarbeiten werden nur vergütet, wenn sie als solche vor ihrem Beginn ausdrücklich vereinbart worden sind (§ 2 Abs. 10 VOB/B).</li>
<li>Dem Auftraggeber ist die Ausführung vor Beginn anzuzeigen (§ 15 Abs. 3 VOB/B).</li>
<li>Über die Stunden und den besonders zu vergütenden Aufwand für Material, Geräte und Maschinen, Fracht und Sonderkosten reichen Sie, wenn nichts anderes vereinbart ist, je nach Verkehrssitte werktäglich oder wöchentlich Stundenlohnzettel ein.</li>
<li>Der Auftraggeber hat die bescheinigten Stundenlohnzettel unverzüglich, spätestens innerhalb von 6 Werktagen nach Zugang, zurückzugeben. Einwendungen kann er auf den Zetteln oder gesondert schriftlich erheben. Nicht fristgemäß zurückgegebene Stundenlohnzettel gelten als anerkannt.</li>
<li>Stundenlohnrechnungen sind alsbald nach Abschluss der Stundenlohnarbeiten einzureichen, längstens in Abständen von 4 Wochen (§ 15 Abs. 4 VOB/B).</li>
</ul>
<p>Kommen die Zettel nicht rechtzeitig und gibt es deshalb Zweifel am Umfang, kann der Auftraggeber verlangen, dass nur ein wirtschaftlich vertretbarer Aufwand vergütet wird (§ 15 Abs. 5 VOB/B). Legen Sie Regieberichte also zeitnah vor, am besten am selben Tag. Gilt die VOB/B in Ihrem Vertrag nicht, halten Sie sich an das, was Sie mit dem Auftraggeber vereinbart haben.</p>

<h2>Wer unterschreibt und wann</h2>
<p>Lassen Sie den Regiebericht am Ende des Arbeitstags abzeichnen, solange sich alle an die Arbeiten erinnern. Unterschreiben sollte jemand, der für den Auftraggeber handeln darf, zum Beispiel der Bauherr oder sein Bauleiter. Tragen Sie den Namen in Druckschrift ein, damit die Unterschrift später zuzuordnen ist.</p>
<p>In der Vorlage unterschreibt der Auftraggeber direkt auf dem Bildschirm, mit dem Finger oder der Maus, und die Unterschrift steht im PDF. Ohne Unterschrift bleibt im Ausdruck eine Linie frei, dann wird auf Papier unterschrieben. Schicken Sie dem Auftraggeber eine Kopie, damit Sie den Zugang belegen können.</p>

<h2>Vom Regiebericht zur Rechnung</h2>
<p>Der Regiebericht ist der Nachweis, die Rechnung die Zahlungsaufforderung. Übernehmen Sie Stunden und Material aus den abgezeichneten Berichten, nennen Sie in der Rechnung die Nummern der Berichte und legen Sie Kopien bei. Für Arbeiten, die nicht im Stundenlohn laufen, etwa Reparaturen beim Privatkunden, passt der <a href="/fixbill/de/arbeitsbericht-vorlage/">Arbeitsbericht</a> besser.</p>

<h2>Typische Fehler</h2>
<ul>
<li>„Diverse Arbeiten, 8 Stunden“: zu allgemein, um es zu prüfen. Schreiben Sie, was wo gemacht wurde.</li>
<li>Regieberichte sammeln und erst mit der Schlussrechnung vorlegen.</li>
<li>Unterschrift ohne lesbaren Namen oder von jemandem, der nicht für den Auftraggeber handeln darf.</li>
<li>Material ohne Menge und Einheit.</li>
<li>Arbeiten im Stundenlohn abrechnen, die schon zum vereinbarten Leistungsumfang gehören. Klären Sie vorher, was Regie ist.</li>
</ul>
''',
    fine='Diese Vorlage ist eine allgemeine Hilfe und keine Rechtsberatung. Stand Dezember 2026. Im Zweifel fragen '
         'Sie Ihren Anwalt oder Ihre Handwerkskammer.',
    faq=[
        ('Was passiert, wenn der Regiebericht nicht unterschrieben zurückkommt?',
         'Ist die VOB/B vereinbart, gelten Stundenlohnzettel, die der Auftraggeber nicht innerhalb von 6 Werktagen '
         'nach Zugang zurückgibt, als anerkannt (§ 15 Abs. 3 VOB/B). Sie sollten deshalb belegen können, wann er den '
         'Bericht erhalten hat. Ohne VOB/B gilt, was im Vertrag steht.'),
        ('Gehören Preise auf den Regiebericht?',
         'Nein, das ist nicht nötig. Meist werden nur Stunden, Material und Geräte bestätigt und erst in der '
         'Rechnung bepreist. Wenn Sie Preise zeigen wollen, schalten Sie sie in der Vorlage ein.'),
        ('Ist die Vorlage wirklich kostenlos?',
         'Ja. Die Vorlage auf dieser Seite ist ohne Einschränkung kostenlos, Ihre Eingaben und Unterschriften '
         'verlassen den Browser nicht. In der App Fixbill sind 5 Dokumente pro Monat kostenlos.'),
    ],
)

DE_ARBEIT = report(
    id='de-arbeitsbericht', lang='de', html_lang='de', path='de/arbeitsbericht-vorlage/',
    phrase='Arbeitsbericht Vorlage',
    title='Arbeitsbericht Vorlage für Handwerker: kostenlos, mit Unterschrift, PDF',
    desc='Arbeitsbericht Vorlage für Kundendienst, Wartung und Reparatur: Arbeitszeit, Material und Anfahrt '
         'eintragen, vom Kunden unterschreiben lassen und als PDF speichern. Kostenlos, ohne Anmeldung.',
    h1='Arbeitsbericht Vorlage für Handwerker',
    lede='Halten Sie nach dem Einsatz fest, was gemacht wurde, wie lange es gedauert hat und welches Material '
         'verbaut ist. Der Kunde unterschreibt auf dem Bildschirm, Sie speichern den Bericht als PDF. Ihre Eingaben '
         'bleiben auf Ihrem Gerät.',
    jump='Arbeitsbericht ausfüllen',
    card='Arbeitsbericht Vorlage', card_text='Arbeitszeit, Material und Anfahrt beim Kunden festhalten und '
                                             'unterschreiben lassen.',
    base=DE, tax=_DE_TAX, hreflang_group=None,
    t=dict(_DE, doc_title='Arbeitsbericht', g_b='Kunde', buyer='Kunde', number=('Nummer', 'AB-2026-001'),
           b_name=('Name oder Firma', 'Name des Kunden'),
           job=('Auftrag oder Anlass', 'z. B. Wartung Gastherme, Kundenauftrag vom 2. 12.'),
           site=('Einsatzort (falls anders als Anschrift)', 'Straße und Hausnummer\nPLZ und Ort'),
           lab=('Arbeitszeit', 'Arbeitszeit', 'Person hinzufügen', 'Name', 'Stunden', 'Stundensatz'),
           mat=('Material', 'Material', 'Material hinzufügen', 'Material', 'Menge', 'Einheit', 'Einzelpreis'),
           notes=('Bemerkungen', 'z. B. Empfehlung, nächster Termin, Mängel an der Anlage'),
           confirm=('Bestätigungstext über den Unterschriften',
                    'Die beschriebenen Arbeiten wurden ausgeführt. Arbeitszeit und Material habe ich geprüft.'),
           signer=('Name des Unterzeichners (Kunde)', 'Vor- und Nachname in Druckschrift'),
           sign_cust='Datum, Unterschrift Kunde', pad_cust='Unterschrift Kunde'),
    ex=dict(work='Jährliche Wartung der Gastherme: Brenner und Wärmetauscher gereinigt, Zündelektrode erneuert, '
                 'Abgasmessung durchgeführt, Anlage auf Dichtheit geprüft.\nAnlage läuft störungsfrei.',
            labour=[['Kundendienstmonteur', '1,5', '68']],
            material=[['Zündelektrode', '1', 'Stück', '24,90'], ['Dichtungssatz', '1', 'Satz', '12,40']],
            travel=[['Anfahrt', '1', 'pauschal', '29']]),
    in_app=('Den Arbeitsbericht erstellen Sie hier im Browser. In der App Fixbill schreiben Sie Angebote und '
            'Rechnungen:',
            'Den Arbeitsbericht gibt es jetzt auch in der App Fixbill, zusammen mit Angeboten und Rechnungen:'),
    app_h2='Angebot und Rechnung direkt vom Handy',
    body='''
<h2>Wofür ein Arbeitsbericht da ist</h2>
<p>Beim Kundendienst, bei Wartung und Reparatur ist der Arbeitsbericht das Protokoll des Einsatzes: Was war das Problem, was haben Sie gemacht, wie lange hat es gedauert und welches Material ist verbaut. Unterschreibt der Kunde noch vor Ort, ist später klar, worauf sich die Rechnung stützt. Manche sagen dazu Stundenzettel oder Stundennachweis; der Arbeitsbericht enthält aber mehr als die Zeit.</p>
<p>Für Stundenlohnarbeiten auf der Baustelle, die der Bauleiter abzeichnet, nutzen Sie die <a href="/fixbill/de/regiebericht-vorlage/">Regiebericht Vorlage</a>.</p>

<h2>Was in den Arbeitsbericht gehört</h2>
<ul>
<li>Ihr Betrieb und der Kunde mit Anschrift, und der Einsatzort, wenn er abweicht,</li>
<li>Datum und eine Nummer, auf die Sie in der Rechnung verweisen können,</li>
<li>der Anlass, zum Beispiel „Heizung fällt aus“ oder „jährliche Wartung“,</li>
<li>die ausgeführten Arbeiten in ganzen Sätzen, mit Messwerten oder Prüfergebnissen, wenn es welche gibt,</li>
<li>Arbeitszeit je Person,</li>
<li>Material und Ersatzteile mit Menge und Einheit,</li>
<li>Anfahrt, wenn Sie sie berechnen,</li>
<li>Hinweise an den Kunden, etwa Mängel an der Anlage oder eine Empfehlung,</li>
<li>Unterschrift des Kunden und Ihre eigene.</li>
</ul>

<h2>Arbeitskosten für Privatkunden getrennt ausweisen</h2>
<p>Privatkunden können für Handwerkerleistungen im Haushalt eine Steuerermäßigung nutzen. Sie gilt nur für Arbeitskosten, und Voraussetzung ist, dass der Kunde eine Rechnung erhalten hat und auf Ihr Konto gezahlt hat (§ 35a Abs. 5 EStG). Der Arbeitsbericht ersetzt die Rechnung also nicht. Er hilft aber, Arbeitszeit und Material von Anfang an getrennt festzuhalten, sodass Sie sie in der Rechnung getrennt ausweisen können.</p>

<h2>Vom Arbeitsbericht zur Rechnung</h2>
<p>Schreiben Sie die Rechnung aus dem unterschriebenen Bericht und nennen Sie seine Nummer. Ob Sie im Bericht schon Preise zeigen, entscheiden Sie: Ausgeschaltet steht nur drin, was gemacht und verbraucht wurde, eingeschaltet sieht der Kunde sofort, was ungefähr auf ihn zukommt. Für die Rechnung selbst gibt es die <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage</a>.</p>

<h2>Typische Fehler</h2>
<ul>
<li>Den Bericht erst im Büro schreiben, wenn der Kunde nicht mehr da ist.</li>
<li>„Reparatur durchgeführt“ ohne zu sagen, was repariert wurde.</li>
<li>Ersatzteile vergessen, die aus dem Fahrzeuglager kamen.</li>
<li>Keine Kopie für den Kunden: Speichern Sie das PDF und schicken Sie es ihm noch am selben Tag.</li>
</ul>
''',
    fine='Diese Vorlage ist eine allgemeine Hilfe und keine Rechts- oder Steuerberatung. Stand Dezember 2026. Im '
         'Zweifel fragen Sie Ihren Steuerberater oder Ihre Handwerkskammer.',
    faq=[
        ('Muss der Kunde den Arbeitsbericht unterschreiben?',
         'Die Unterschrift ist Ihr Nachweis, dass der Kunde Arbeiten, Zeit und Material gesehen hat. Ohne sie haben '
         'Sie es im Streit schwerer. Unterschreibt der Kunde nicht, notieren Sie das mit Datum und Grund in den '
         'Bemerkungen.'),
        ('Was ist der Unterschied zwischen Arbeitsbericht und Stundenzettel?',
         'Ein Stundenzettel hält vor allem die Arbeitszeit fest, oft für die Lohnabrechnung. Der Arbeitsbericht '
         'beschreibt zusätzlich, was beim Kunden gemacht und welches Material verbraucht wurde, und wird vom Kunden '
         'bestätigt.'),
        ('Ist die Vorlage wirklich kostenlos?',
         'Ja. Die Vorlage auf dieser Seite ist ohne Einschränkung kostenlos, Ihre Eingaben und Unterschriften '
         'verlassen den Browser nicht. In der App Fixbill sind 5 Dokumente pro Monat kostenlos.'),
    ],
)

# ------------------------------------------------------------------------------------------------ English (US)

_EN = dict(
    locale='en-US', currency='USD', decComma=False,
    g_s='Your business', g_b='Customer', g_job='Work order', g_work='Work performed', g_prices='Prices',
    g_tax='Sales tax', g_end='Sign-off', g_sig='Signatures on screen',
    s_name=('Business name', 'Smith Plumbing LLC'), s_addr=('Address', 'Street\nCity, State ZIP'),
    s_contact=('Phone or e-mail', 'name@example.com'),
    b_name=('Customer name', 'Customer name'), b_addr=('Customer address', 'Street\nCity, State ZIP'),
    number=('Work order number', 'WO-1001'), date='Date',
    job=('Job or reference', 'For example: Estimate EST-1001, kitchen leak'),
    site=('Job address (if different)', 'Street\nCity, State ZIP'),
    work=('Description of work', 'What was done, and where?'),
    lab=('Labor', 'Labor', 'Add a worker', 'Name', 'Hours', 'Hourly rate'),
    mat=('Materials', 'Materials', 'Add material', 'Material', 'Qty', 'Unit', 'Unit price'),
    trav=('Trip charge', 'Trip charge', 'Add a trip', 'Trip', 'Qty', 'Unit', 'Price'),
    prices='Show prices (off: no prices or totals on the work order)', tax='Sales tax',
    notes=('Notes', 'For example: follow-up needed, parts on order'),
    confirm=('Sign-off text above the signatures',
             'The work described above has been completed. I have reviewed the labor hours and materials.'),
    signer=('Signed by (customer)', 'Printed name'),
    doc_title='Work Order', no='No.', seller='Contractor', buyer='Customer', amount='Amount',
    hours_total='Total hours', net='Subtotal', taxname='Sales tax', total='Total',
    sign_contr='Technician signature and date', sign_cust='Customer signature and date',
    made='Created with Fixbill · deriverge.com/fixbill',
    print='Print or save as PDF', reset='Start over',
    resetAsk='Clear what you typed and the signatures, and bring back the example?', preview='Work order preview',
    privacy='Your details stay in your browser (kept for your next visit on this device). Signatures are never '
            'saved and disappear when you reload the page. To get a PDF, choose “Save as PDF” in the print dialog.',
    noscript='The template needs JavaScript. What to put on a work order is listed below.',
    remove='Remove line', sig_clear='Clear',
    sig_hint='Sign in the box with a finger or the mouse. Without a signature, the printout keeps an empty line.',
    pad_cust='Customer signature', pad_contr='Technician signature',
)

EN_WO = report(
    id='en-work-order', lang='en', html_lang='en', path='work-order-template/', phrase='work order template',
    title='Free Work Order Template: Fill In Online, Sign on Screen, Save as PDF',
    desc='Free work order template for contractors and service techs: labor hours, materials, trip charge and a '
         'customer signature on screen. Prices optional. Save as PDF or print. Nothing is uploaded.',
    h1='Free work order template with customer signature',
    lede='Write down the work, the hours and the materials, have the customer sign right on your phone or tablet, '
         'and save the work order as a PDF. Prices stay hidden unless you switch them on. Your details stay on your '
         'device.',
    jump='Fill in the work order',
    card='Work order template', card_text='Labor, materials and a customer signature on screen. Save as PDF.',
    base=EN, tax=[('none', 'No sales tax', '', ''), ('custom', 'Add sales tax', '', '')],
    taxrate=('Tax rate in %', '8.25'), x_default=True,
    t=_EN,
    ex=dict(work='Replaced leaking supply line and shut-off valve under the kitchen sink.\n'
                 'Checked for leaks, cleaned up the work area.',
            labour=[['Technician', '1.5', '95']],
            material=[['Braided supply line 3/8 in.', '1', 'ea', '14.50'], ['Quarter-turn shut-off valve', '1',
                                                                            'ea', '18.90']],
            travel=[['Trip charge', '1', 'flat', '49']]),
    in_app=('This work order template runs in your browser. The Fixbill app writes your estimates and invoices:',
            'Work orders are now in the Fixbill app too, next to your estimates and invoices:'),
    app_h2='Estimates and invoices from your phone',
    body='''
<h2>What goes on a work order</h2>
<ul>
<li>your business name and contact details,</li>
<li>the customer's name and the job address,</li>
<li>a work order number and the date, plus the estimate or job number it belongs to,</li>
<li>a plain description of the work performed, specific enough that someone else could check it,</li>
<li>labor: who worked and for how many hours,</li>
<li>materials and parts with quantity and unit,</li>
<li>a trip charge if you bill one,</li>
<li>notes for the customer, such as a follow-up visit or parts on order,</li>
<li>a sign-off sentence and the customer's signature with a printed name.</li>
</ul>
<p>Prices are optional. Many contractors have the customer sign off on hours and materials only and price them on the invoice. In this template prices stay off until you switch them on.</p>

<h2>Estimate, work order, invoice</h2>
<p>The <a href="/fixbill/estimate-template/">estimate</a> says what the job should cost before you start. The work order records what was actually done once you are on site. The <a href="/fixbill/invoice-template/">invoice</a> asks for payment. When the work order matches the estimate, the invoice is simple. When it doesn't, the signed work order shows the customer saw the extra hours or parts before you left.</p>

<h2>Get it signed before you leave</h2>
<p>The best moment for a signature is right after the job, with the customer standing next to the finished work. In this template the customer signs on the screen with a finger or the mouse and the signature appears in the PDF. If nobody signs, the printout keeps an empty line for a signature on paper. Send the customer a copy the same day.</p>
<p>If the job grows while you are there, write the extra work down and get it approved before you do it, not after.</p>

<h2>Common mistakes</h2>
<ul>
<li>“Repaired plumbing, 3 hours”: too vague to check. Say what you fixed and where.</li>
<li>Filling in the work order back at the shop, after the customer is gone.</li>
<li>Forgetting parts that came from the truck.</li>
<li>A signature nobody can read and no printed name.</li>
</ul>
''',
    fine='This template is general information, not legal advice. Last checked December 2026.',
    faq=[
        ('Should a work order show prices?',
         'It can, but it doesn’t have to. Many contractors have the customer confirm hours and materials and '
         'put the prices on the invoice. Switch prices on in the template if you want the customer to see the total '
         'on the spot.'),
        ('Is a signed work order the same as an invoice?',
         'No. The work order records the work and the customer’s sign-off. The invoice is the bill. Put the '
         'work order number on the invoice so the two match up.'),
        ('Is the template really free?',
         'Yes. The template on this page is free with no limit, and what you type and sign never leaves your '
         'browser. In the Fixbill app, 5 documents a month are free.'),
    ],
)

# ------------------------------------------------------------------------------------------------ English (UK)

GB_JOB = report(
    id='en-gb-job-sheet', lang='en-gb', html_lang='en-GB', path='en-gb/job-sheet-template/',
    phrase='job sheet template',
    title='Job Sheet Template (UK): Free, Fill In Online, Customer Signs on Screen',
    desc='Free job sheet template for tradesmen: hours, materials, travel and the customer’s signature on '
         'screen. Prices optional. Save as a PDF or print it. Nothing is uploaded.',
    h1='Free job sheet template for tradesmen',
    lede='Note the work, the hours and the materials, let the customer sign on your phone or tablet, and save the '
         'job sheet as a PDF. Prices stay hidden unless you switch them on. Your details stay on your device.',
    jump='Fill in the job sheet',
    card='Job sheet template (UK)', card_text='Hours, materials and the customer’s signature on screen. Save '
                                              'as a PDF.',
    base=GB, tax=GB['gen']['tax'],
    t=dict(_EN, locale='en-GB', currency='GBP',
           s_name=('Your name or business name', 'J. Smith Electrical'), s_addr=('Address', 'Street\nTown and '
                                                                                            'postcode'),
           b_addr=('Customer address', 'Street\nTown and postcode'), g_job='Job sheet',
           number=('Job sheet number', 'JS-0001'),
           job=('Job or reference', 'For example: Quote Q-0001, rewire first floor'),
           site=('Job address (if different)', 'Street\nTown and postcode'),
           lab=('Labour', 'Labour', 'Add a worker', 'Name', 'Hours', 'Hourly rate'),
           trav=('Travel', 'Travel', 'Add travel', 'Travel', 'Qty', 'Unit', 'Price'),
           g_tax='VAT', tax='VAT', taxname='VAT', net='Subtotal (excl. VAT)', total='Total',
           prices='Show prices (off: no prices or totals on the job sheet)',
           notes=('Notes', 'For example: return visit needed, parts on order'),
           confirm=('Sign-off text above the signatures',
                    'The work described above has been completed to my satisfaction. I have checked the hours and '
                    'materials.'),
           doc_title='Job Sheet', seller='From', buyer='Customer', hours_total='Total hours',
           sign_contr='Engineer signature and date', sign_cust='Customer signature and date',
           pad_contr='Engineer signature',
           resetAsk='Clear what you typed and the signatures, and bring back the example?',
           preview='Job sheet preview', print='Print or save as PDF', reset='Start again',
           noscript='The template needs JavaScript. What to put on a job sheet is listed below.'),
    ex=dict(work='Replaced faulty RCD in consumer unit, tested all circuits.\nFitted two additional double sockets '
                 'in the kitchen.',
            labour=[['Electrician', '4', '48'], ['Apprentice', '4', '22']],
            material=[['RCD 63A 30mA', '1', 'item', '38.50'], ['Double socket', '2', 'item', '6.80'],
                      ['Twin and earth cable 2.5mm²', '15', 'm', '1.10']],
            travel=[['Travel and parking', '1', 'item', '15']]),
    in_app=('This job sheet template runs in your browser. The Fixbill app writes your quotes and invoices:',
            'Job sheets are now in the Fixbill app too, next to your quotes and invoices:'),
    app_h2='Quotes and invoices from your phone',
    body='''
<h2>What to put on a job sheet</h2>
<ul>
<li>your name or business name and how to reach you,</li>
<li>the customer's name, address and the job address if it is somewhere else,</li>
<li>a job sheet number and the date, and the quote it belongs to,</li>
<li>what you did, in words the customer understands, with test results if you took any,</li>
<li>labour: who was on the job and for how many hours,</li>
<li>materials and parts with quantity and unit,</li>
<li>travel or parking if you charge for it,</li>
<li>anything the customer needs to know: a return visit, a fault you found, parts on order,</li>
<li>the customer's signature and printed name, and yours.</li>
</ul>
<p>You don't need prices on a job sheet. Lots of tradesmen get the hours and materials signed off and price them on the invoice. Prices in this template stay off until you switch them on.</p>

<h2>Day rate, price work and extras</h2>
<p>On a fixed price job the job sheet shows that the work is done. On day rate or time and materials it is the record your bill rests on, so fill it in every day. And when a fixed price job grows, write the extras on a job sheet and get them signed before you start on them, so there is no argument when the invoice arrives.</p>

<h2>From job sheet to invoice</h2>
<p>Write the invoice from the signed job sheet and put the job sheet number on it. For the invoice itself there is the <a href="/fixbill/en-gb/tradesman-invoice-template/">tradesman invoice template</a>, and for pricing the next job the <a href="/fixbill/en-gb/builders-quote-template/">builders quote template</a>.</p>

<h2>Common mistakes</h2>
<ul>
<li>“Electrical work, 6 hours”: nobody can check that. Say what you did and where.</li>
<li>Writing the job sheet up in the van after the customer has gone inside.</li>
<li>Forgetting parts from the van stock.</li>
<li>No copy for the customer: save the PDF and send it the same day.</li>
</ul>
''',
    fine='This template is general information, not legal advice. Last checked December 2026.',
    faq=[
        ('Does a job sheet need prices on it?',
         'No. Most job sheets only record the work, the hours and the materials, and the prices go on the invoice. '
         'Switch prices on in the template if the customer wants to see the cost on the day.'),
        ('Can the customer sign on my phone?',
         'Yes. The customer signs in the box with a finger and the signature appears in the PDF. It is not saved '
         'anywhere: reload the page and it is gone, so save the PDF first.'),
        ('Is the template really free?',
         'Yes. The template on this page is free with no limit, and what you type and sign never leaves your '
         'browser. In the Fixbill app, 5 documents a month are free.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Czech

_CS = dict(
    locale='cs-CZ', currency='CZK', decComma=True,
    g_s='Zhotovitel (vy)', g_b='Zákazník', g_job='Výkaz', g_work='Provedené práce', g_prices='Ceny',
    g_tax='DPH', g_end='Potvrzení', g_sig='Podpisy na displeji',
    s_name=('Jméno nebo firma', 'Jan Novák'), s_addr=('Adresa', 'Ulice a číslo\nPSČ a obec'),
    s_contact=('E-mail nebo telefon', 'name@example.com'),
    b_name=('Jméno nebo firma', 'Jméno zákazníka'), b_addr=('Adresa', 'Ulice a číslo\nPSČ a obec'),
    number=('Číslo výkazu', 'V2026-001'), date='Datum',
    job=('Zakázka', 'Například: nabídka N2026-014, rekonstrukce koupelny'),
    site=('Místo provedení (pokud se liší)', 'Ulice a číslo\nPSČ a obec'),
    work=('Popis provedených prací', 'Co se kde udělalo?'),
    lab=('Práce', 'Odpracované hodiny', 'Přidat pracovníka', 'Jméno', 'Hodiny', 'Sazba za hodinu'),
    mat=('Materiál', 'Materiál', 'Přidat materiál', 'Materiál', 'Množství', 'Jednotka', 'Cena za jedn.'),
    trav=('Doprava', 'Doprava', 'Přidat dopravu', 'Doprava', 'Množství', 'Jednotka', 'Cena'),
    prices='Zobrazit ceny (jinak výkaz bez cen a součtů)', tax='Režim DPH',
    notes=('Poznámky', 'Například: zbývající práce, závady, čekání na materiál'),
    confirm=('Text potvrzení nad podpisy',
             'Potvrzuji, že práce popsané výše byly provedeny, a souhlasím s uvedenými hodinami a materiálem.'),
    signer=('Jméno podepisujícího (zákazník)', 'Jméno a příjmení čitelně'),
    doc_title='Výkaz práce', no='č.', seller='Zhotovitel', buyer='Zákazník', amount='Částka',
    hours_total='Hodin celkem', net='Základ daně', taxname='DPH', total='Celkem',
    sign_contr='Datum a podpis zhotovitele', sign_cust='Datum a podpis zákazníka',
    made='Vytvořeno ve Fixbill · deriverge.com/fixbill',
    print='Vytisknout nebo uložit PDF', reset='Začít znovu',
    resetAsk='Smazat vyplněné údaje i podpisy a vrátit ukázku?', preview='Náhled výkazu',
    privacy='Údaje zůstávají jen ve vašem prohlížeči (uloží se pro příští návštěvu na tomto zařízení). Podpisy se '
            'neukládají a po obnovení stránky zmizí. PDF uložíte v dialogu tisku volbou „Uložit jako PDF“.',
    noscript='Vzor potřebuje zapnutý JavaScript. Co má výkaz obsahovat, najdete níže.',
    remove='Odebrat řádek', sig_clear='Smazat',
    sig_hint='Podepište se prstem nebo myší do rámečku. Bez podpisu zůstane ve výtisku prázdná linka.',
    pad_cust='Podpis zákazníka', pad_contr='Podpis zhotovitele',
)

CS_VYKAZ = report(
    id='cs-vykaz-prace', lang='cs', html_lang='cs', path='cs/vykaz-prace-vzor/', phrase='výkaz práce vzor',
    title='Výkaz práce vzor zdarma: montážní a servisní list s podpisem zákazníka',
    desc='Vzor výkazu práce pro řemeslníky: hodiny, materiál a doprava, podpis zákazníka přímo na displeji a uložení '
         'do PDF. Slouží i jako montážní nebo servisní list. Nic se nikam neodesílá.',
    h1='Výkaz práce vzor s podpisem zákazníka',
    lede='Zapište, co jste udělali, kolik hodin to trvalo a jaký materiál jste použili. Zákazník se podepíše prstem '
         'na telefonu nebo tabletu a výkaz uložíte jako PDF. Ceny zapnete, jen když je chcete ukázat. Všechno '
         'zůstává ve vašem prohlížeči.',
    jump='Vyplnit výkaz práce',
    card='Výkaz práce vzor', card_text='Montážní a servisní list s hodinami, materiálem a podpisem zákazníka.',
    base=CS_NABIDKA, tax=CS['gen']['tax'],
    t=_CS,
    ex=dict(work='Výměna baterie a sifonu u kuchyňské linky, oprava kapajícího ventilu v koupelně.\n'
                 'Zkouška těsnosti, úklid pracoviště.',
            labour=[['Instalatér', '2,5', '650']],
            material=[['Dřezová baterie', '1', 'ks', '1890'], ['Sifon', '1', 'ks', '320'],
                      ['Těsnění a drobný materiál', '1', 'soubor', '90']],
            travel=[['Doprava', '18', 'km', '12']]),
    in_app=('Výkaz práce vyplníte tady v prohlížeči. V aplikaci Fixbill píšete nabídky a faktury:',
            'Výkaz práce teď najdete i v aplikaci Fixbill, vedle nabídek a faktur:'),
    app_h2='Nabídky a faktury rovnou z telefonu',
    body='''
<h2>K čemu je výkaz práce pro zákazníka</h2>
<p>Výkaz práce zachycuje, co jste u zákazníka udělali, kolik hodin to trvalo a jaký materiál jste spotřebovali. V montážních a servisních firmách se mu říká montážní list nebo servisní list. Když ho zákazník podepíše ještě na místě, máte podklad pro fakturu, o kterém se později nevede spor.</p>
<p>Hledáte výkaz odpracovaných hodin zaměstnance nebo pro dohodu o provedení práce? To je jiný dokument, tento vzor slouží pro práci u zákazníka.</p>

<h2>Co do výkazu patří</h2>
<ul>
<li>vaše jméno nebo firma a kontakt, jméno a adresa zákazníka,</li>
<li>místo, kde se pracovalo, pokud se liší od adresy zákazníka,</li>
<li>datum, číslo výkazu a zakázka nebo nabídka, ke které patří,</li>
<li>popis provedených prací tak, aby ho mohl zkontrolovat i někdo, kdo u toho nebyl,</li>
<li>odpracované hodiny po jednotlivých pracovnících,</li>
<li>materiál s množstvím a jednotkou,</li>
<li>doprava, pokud ji účtujete,</li>
<li>poznámky: co zbývá dodělat, jaké závady jste našli,</li>
<li>věta, co zákazník podpisem potvrzuje, jeho podpis a čitelné jméno.</li>
</ul>
<p>Ceny ve výkazu být nemusí. Často zákazník potvrdí jen hodiny a materiál a ceny jsou až na faktuře. Ve vzoru jsou proto ceny vypnuté, dokud je nezapnete.</p>

<h2>Výkaz jako předání hotové práce</h2>
<p>Pokud výkazem zároveň předáváte hotovou práci, napište to do textu potvrzení a nechte zákazníka uvést případné výhrady do poznámek. Občanský zákoník počítá s tím, že objednatel převezme dokončené dílo s výhradami, nebo bez výhrad (§ 2605). Převezme-li ho bez výhrad, nepřizná mu soud právo ze zjevné vady díla, namítne-li zhotovitel, že ho neuplatnil včas. Dílo je provedeno, je-li dokončeno a předáno (§ 2604).</p>

<h2>Od výkazu k faktuře</h2>
<p>Fakturu napište z podepsaného výkazu a uveďte na ní jeho číslo. Hodiny a materiál pak sedí a zákazník nemá co rozporovat. Vzor faktury najdete na stránce <a href="/fixbill/cs/faktura-vzor/">faktura vzor</a>, pro další zakázku se hodí <a href="/fixbill/cs/cenova-nabidka-vzor/">cenová nabídka</a>.</p>

<h2>Časté chyby</h2>
<ul>
<li>„Instalatérské práce, 3 hodiny“: to nikdo nezkontroluje. Napište, co a kde jste dělali.</li>
<li>Výkazy sbírat celý měsíc a nechat je podepsat najednou.</li>
<li>Zapomenout na materiál z auta.</li>
<li>Podpis bez čitelného jména nebo od někoho, kdo za zákazníka nemůže jednat.</li>
</ul>
''',
    fine='Vzor je obecná pomůcka, ne právní rada. Stav k prosinci 2026. Ve sporných případech se obraťte na advokáta.',
    faq=[
        ('Musí být ve výkazu práce ceny?',
         'Nemusí. Většinou zákazník potvrzuje jen hodiny a materiál a ceny jsou na faktuře. Pokud chcete, aby '
         'zákazník viděl částku hned, zapněte ve vzoru ceny.'),
        ('Může se zákazník podepsat na mém telefonu?',
         'Ano. Podepíše se prstem do rámečku a podpis se objeví v PDF. Nikam se neukládá: po obnovení stránky '
         'zmizí, proto si PDF nejdřív uložte.'),
        ('Je vzor opravdu zdarma?',
         'Ano. Vzor na této stránce je zdarma bez omezení a údaje ani podpisy neopouštějí váš prohlížeč. V aplikaci '
         'Fixbill je zdarma 5 dokladů měsíčně.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Slovak

SK_VYKAZ = report(
    id='sk-vykaz-prace', lang='sk', html_lang='sk', path='sk/vykaz-prace-vzor/', phrase='výkaz práce vzor',
    title='Výkaz práce vzor zadarmo: montážny a servisný list s podpisom zákazníka',
    desc='Vzor výkazu práce pre remeselníkov: hodiny, materiál a doprava, podpis zákazníka priamo na displeji a '
         'uloženie do PDF. Poslúži aj ako montážny alebo servisný list. Nič sa nikam neodosiela.',
    h1='Výkaz práce vzor s podpisom zákazníka',
    lede='Zapíšte, čo ste urobili, koľko hodín to trvalo a aký materiál ste použili. Zákazník sa podpíše prstom na '
         'telefóne alebo tablete a výkaz uložíte ako PDF. Ceny zapnete, len keď ich chcete ukázať. Všetko zostáva vo '
         'vašom prehliadači.',
    jump='Vyplniť výkaz práce',
    card='Výkaz práce vzor', card_text='Montážny a servisný list s hodinami, materiálom a podpisom zákazníka.',
    base=SK_PONUKA, tax=SK_PONUKA['gen']['tax'],
    t=dict(_CS, locale='sk-SK', currency='EUR',
           g_s='Zhotoviteľ (vy)', g_b='Zákazník', g_job='Výkaz', g_work='Vykonané práce', g_prices='Ceny',
           g_tax='DPH', g_end='Potvrdenie', g_sig='Podpisy na displeji',
           s_name=('Meno alebo firma', 'Ján Novák'), s_addr=('Adresa', 'Ulica a číslo\nPSČ a obec'),
           s_contact=('E-mail alebo telefón', 'name@example.com'),
           b_name=('Meno alebo firma', 'Meno zákazníka'), b_addr=('Adresa', 'Ulica a číslo\nPSČ a obec'),
           number=('Číslo výkazu', 'V2026-001'), date='Dátum',
           job=('Zákazka', 'Napríklad: ponuka P2026-014, rekonštrukcia kúpeľne'),
           site=('Miesto vykonania (ak sa líši)', 'Ulica a číslo\nPSČ a obec'),
           work=('Popis vykonaných prác', 'Čo sa kde urobilo?'),
           lab=('Práca', 'Odpracované hodiny', 'Pridať pracovníka', 'Meno', 'Hodiny', 'Sadzba za hodinu'),
           mat=('Materiál', 'Materiál', 'Pridať materiál', 'Materiál', 'Množstvo', 'Jednotka', 'Cena za jedn.'),
           trav=('Doprava', 'Doprava', 'Pridať dopravu', 'Doprava', 'Množstvo', 'Jednotka', 'Cena'),
           prices='Zobraziť ceny (inak výkaz bez cien a súčtov)', tax='Režim DPH',
           notes=('Poznámky', 'Napríklad: zostávajúce práce, chyby, čakanie na materiál'),
           confirm=('Text potvrdenia nad podpismi',
                    'Potvrdzujem, že práce opísané vyššie boli vykonané, a súhlasím s uvedenými hodinami a '
                    'materiálom.'),
           signer=('Meno podpisujúceho (zákazník)', 'Meno a priezvisko čitateľne'),
           doc_title='Výkaz práce', no='č.', seller='Zhotoviteľ', buyer='Zákazník', amount='Suma',
           hours_total='Hodín spolu', net='Základ dane', taxname='DPH', total='Spolu',
           sign_contr='Dátum a podpis zhotoviteľa', sign_cust='Dátum a podpis zákazníka',
           made='Vytvorené vo Fixbill · deriverge.com/fixbill',
           print='Vytlačiť alebo uložiť PDF', reset='Začať odznova',
           resetAsk='Vymazať vyplnené údaje aj podpisy a vrátiť ukážku?', preview='Náhľad výkazu',
           privacy='Údaje zostávajú len vo vašom prehliadači (uložia sa pre ďalšiu návštevu na tomto zariadení). '
                   'Podpisy sa neukladajú a po obnovení stránky zmiznú. PDF uložíte v dialógu tlače voľbou „Uložiť '
                   'ako PDF“.',
           noscript='Vzor potrebuje zapnutý JavaScript. Čo má výkaz obsahovať, nájdete nižšie.',
           remove='Odstrániť riadok', sig_clear='Vymazať',
           sig_hint='Podpíšte sa prstom alebo myšou do rámčeka. Bez podpisu zostane vo výtlačku prázdna čiara.',
           pad_cust='Podpis zákazníka', pad_contr='Podpis zhotoviteľa'),
    ex=dict(work='Výmena batérie a sifónu pri kuchynskej linke, oprava kvapkajúceho ventilu v kúpeľni.\n'
                 'Skúška tesnosti, upratanie pracoviska.',
            labour=[['Inštalatér', '2,5', '28']],
            material=[['Drezová batéria', '1', 'ks', '74,90'], ['Sifón', '1', 'ks', '12,50'],
                      ['Tesnenia a drobný materiál', '1', 'súbor', '4']],
            travel=[['Doprava', '18', 'km', '0,50']]),
    in_app=('Výkaz práce vyplníte tu v prehliadači. V aplikácii Fixbill píšete ponuky a faktúry:',
            'Výkaz práce teraz nájdete aj v aplikácii Fixbill, vedľa ponúk a faktúr:'),
    app_h2='Ponuky a faktúry rovno z telefónu',
    body='''
<h2>Na čo je výkaz práce pre zákazníka</h2>
<p>Výkaz práce zachytáva, čo ste u zákazníka urobili, koľko hodín to trvalo a aký materiál ste spotrebovali. V montážnych a servisných firmách sa mu hovorí montážny list alebo servisný list. Keď ho zákazník podpíše ešte na mieste, máte podklad k faktúre, o ktorý sa neskôr nikto nebude hádať.</p>
<p>Hľadáte pracovný výkaz zamestnanca alebo výkaz k dohode o vykonaní práce? To je iný dokument, tento vzor slúži na prácu u zákazníka.</p>

<h2>Čo do výkazu patrí</h2>
<ul>
<li>vaše meno alebo firma a kontakt, meno a adresa zákazníka,</li>
<li>miesto, kde sa pracovalo, ak sa líši od adresy zákazníka,</li>
<li>dátum, číslo výkazu a zákazka alebo ponuka, ku ktorej patrí,</li>
<li>popis vykonaných prác tak, aby ho skontroloval aj niekto, kto pri tom nebol,</li>
<li>odpracované hodiny podľa jednotlivých pracovníkov,</li>
<li>materiál s množstvom a jednotkou,</li>
<li>doprava, ak ju účtujete,</li>
<li>poznámky: čo zostáva dorobiť, aké chyby ste našli,</li>
<li>veta, čo zákazník podpisom potvrdzuje, jeho podpis a čitateľné meno.</li>
</ul>
<p>Ceny vo výkaze byť nemusia. Často zákazník potvrdí len hodiny a materiál a ceny sú až na faktúre. Vo vzore sú preto ceny vypnuté, kým ich nezapnete.</p>

<h2>Súpis vykonaných prác a faktúra</h2>
<p>Pri väčších stavebných zákazkách sa práce za obdobie spisujú do súpisu vykonaných prác s cenami, ktorý je prílohou faktúry. Výkaz práce je jednoduchší: zachytí jeden deň alebo jeden výjazd. Z podpísaných výkazov potom ľahko zostavíte súpis aj faktúru. Uveďte na faktúre čísla výkazov. Vzor faktúry nájdete na stránke <a href="/fixbill/sk/faktura-vzor/">faktúra vzor</a>, na ďalšiu zákazku sa hodí <a href="/fixbill/sk/cenova-ponuka-vzor/">cenová ponuka</a>.</p>

<h2>Časté chyby</h2>
<ul>
<li>„Inštalatérske práce, 3 hodiny“: to nikto neskontroluje. Napíšte, čo a kde ste robili.</li>
<li>Zbierať výkazy celý mesiac a nechať ich podpísať naraz.</li>
<li>Zabudnúť na materiál z auta.</li>
<li>Podpis bez čitateľného mena alebo od niekoho, kto za zákazníka nemôže konať.</li>
</ul>
''',
    fine='Vzor je všeobecná pomôcka, nie právna rada. Stav k decembru 2026. V sporných prípadoch sa obráťte na '
         'advokáta.',
    faq=[
        ('Musia byť vo výkaze práce ceny?',
         'Nemusia. Väčšinou zákazník potvrdzuje len hodiny a materiál a ceny sú na faktúre. Ak chcete, aby zákazník '
         'videl sumu hneď, zapnite vo vzore ceny.'),
        ('Môže sa zákazník podpísať na mojom telefóne?',
         'Áno. Podpíše sa prstom do rámčeka a podpis sa objaví v PDF. Nikam sa neukladá: po obnovení stránky zmizne, '
         'preto si PDF najprv uložte.'),
        ('Je vzor naozaj zadarmo?',
         'Áno. Vzor na tejto stránke je zadarmo bez obmedzenia a údaje ani podpisy neopúšťajú váš prehliadač. '
         'V aplikácii Fixbill je zadarmo 5 dokladov mesačne.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Polish

PL_PROTOKOL = report(
    id='pl-protokol-wykonania', lang='pl', html_lang='pl', path='pl/protokol-wykonania-prac-wzor/',
    phrase='protokół wykonania prac wzór',
    title='Protokół wykonania prac wzór z podpisem klienta, online i w PDF',
    desc='Darmowy wzór protokołu wykonania prac i usługi: roboczogodziny, materiały, dojazd i podpis klienta na '
         'ekranie. Ceny opcjonalnie. Zapis do PDF, dane nie są nigdzie wysyłane.',
    h1='Protokół wykonania prac: wzór z podpisem klienta',
    lede='Wystarczy wpisać wykonane prace, godziny i materiały, a klient podpisuje się palcem na telefonie lub '
         'tablecie. Protokół zapisuje się jako PDF. Ceny pojawiają się tylko po ich włączeniu. Dane zostają na tym '
         'urządzeniu.',
    jump='Formularz protokołu',
    card='Protokół wykonania prac wzór', card_text='Prace, godziny, materiały i podpis klienta na ekranie. Zapis '
                                                   'do PDF.',
    base=PL, tax=PL['gen']['tax'],
    t=dict(locale='pl-PL', currency='PLN', decComma=True,
           g_s='Wykonawca', g_b='Zamawiający', g_job='Protokół', g_work='Wykonane prace', g_prices='Ceny',
           g_tax='VAT', g_end='Potwierdzenie', g_sig='Podpisy na ekranie',
           s_name=('Imię i nazwisko lub nazwa firmy', 'Usługi Remontowe Kowalski'),
           s_addr=('Adres', 'Ulica i numer\nKod pocztowy i miejscowość'),
           s_contact=('Telefon lub e-mail', 'name@example.com'),
           b_name=('Imię i nazwisko lub nazwa', 'Dane klienta'),
           b_addr=('Adres', 'Ulica i numer\nKod pocztowy i miejscowość'),
           number=('Numer protokołu', 'PWP/2026/001'), date='Data',
           job=('Zlecenie lub umowa', 'Na przykład: wycena K/2026/014, remont łazienki'),
           site=('Adres wykonania prac (jeśli inny)', 'Ulica i numer\nKod pocztowy i miejscowość'),
           work=('Opis wykonanych prac', 'Co i gdzie zostało zrobione?'),
           lab=('Robocizna', 'Robocizna', 'Dodaj pracownika', 'Imię i nazwisko', 'Godziny', 'Stawka za godzinę'),
           mat=('Materiały', 'Materiały', 'Dodaj materiał', 'Materiał', 'Ilość', 'J.m.', 'Cena jedn.'),
           trav=('Dojazd', 'Dojazd', 'Dodaj dojazd', 'Dojazd', 'Ilość', 'J.m.', 'Cena'),
           prices='Pokaż ceny (bez tego protokół nie ma cen ani sum)', tax='Stawka VAT',
           notes=('Uwagi', 'Na przykład: prace do dokończenia, zastrzeżenia klienta'),
           confirm=('Tekst potwierdzenia nad podpisami',
                    'Potwierdzam wykonanie opisanych wyżej prac oraz liczbę godzin i ilość materiałów.'),
           signer=('Imię i nazwisko podpisującego (zamawiający)', 'Czytelnie'),
           doc_title='Protokół wykonania prac', no='nr', seller='Wykonawca', buyer='Zamawiający', amount='Wartość',
           hours_total='Razem godzin', net='Razem netto', taxname='VAT', total='Razem',
           sign_contr='Data i podpis wykonawcy', sign_cust='Data i podpis zamawiającego',
           made='Utworzono w Fixbill · deriverge.com/fixbill',
           print='Drukuj lub zapisz PDF', reset='Zacznij od nowa',
           resetAsk='Usunąć wpisane dane i podpisy oraz przywrócić przykład?', preview='Podgląd protokołu',
           privacy='Dane zostają w przeglądarce (zapisane na następną wizytę na tym urządzeniu). Podpisy nie są '
                   'zapisywane i znikają po odświeżeniu strony. PDF zapisuje się w oknie drukowania opcją „Zapisz '
                   'jako PDF”.',
           noscript='Wzór wymaga JavaScriptu. Co powinien zawierać protokół, opisujemy niżej.',
           remove='Usuń wiersz', sig_clear='Wyczyść',
           sig_hint='Podpis palcem lub myszką w ramce. Bez podpisu na wydruku zostaje pusta linia.',
           pad_cust='Podpis zamawiającego', pad_contr='Podpis wykonawcy'),
    ex=dict(work='Wymiana baterii i syfonu przy zlewie kuchennym, naprawa cieknącego zaworu w łazience.\n'
                 'Próba szczelności, uprzątnięcie miejsca pracy.',
            labour=[['Hydraulik', '2,5', '120']],
            material=[['Bateria zlewozmywakowa', '1', 'szt.', '349'], ['Syfon', '1', 'szt.', '59'],
                      ['Uszczelki i drobne materiały', '1', 'kpl.', '25']],
            travel=[['Dojazd', '1', 'ryczałt', '60']]),
    in_app=('Protokół wypełnia się tutaj, w przeglądarce. W aplikacji Fixbill powstają wyceny i faktury:',
            'Protokół wykonania prac jest teraz także w aplikacji Fixbill, obok wycen i faktur:'),
    app_h2='Wyceny i faktury prosto z telefonu',
    body='''
<h2>Do czego służy protokół wykonania prac</h2>
<p>Protokół wykonania prac (albo protokół wykonania usługi) zapisuje, co wykonawca zrobił u klienta, ile trwało i jakie materiały zużył. Podpisany na miejscu przez zamawiającego jest podstawą do wystawienia faktury i dowodem, że klient widział zakres prac.</p>
<p>Ten wzór nie zastępuje formularzy z programów dotacyjnych. Jeśli prace są rozliczane z dotacji, trzeba użyć wzoru protokołu, którego wymaga dany program.</p>

<h2>Co powinien zawierać protokół</h2>
<ul>
<li>dane wykonawcy i zamawiającego oraz adres wykonania prac,</li>
<li>datę, numer protokołu oraz zlecenie, umowę lub wycenę, której dotyczy,</li>
<li>opis wykonanych prac na tyle dokładny, by mógł go sprawdzić ktoś, kogo przy tym nie było,</li>
<li>roboczogodziny poszczególnych osób,</li>
<li>materiały z ilością i jednostką miary,</li>
<li>dojazd, jeśli jest liczony osobno,</li>
<li>uwagi i ewentualne zastrzeżenia zamawiającego,</li>
<li>zdanie, co zamawiający potwierdza podpisem, oraz czytelne podpisy obu stron.</li>
</ul>
<p>Ceny w protokole nie są konieczne. Często klient potwierdza tylko godziny i materiały, a ceny pojawiają się na fakturze. We wzorze ceny są więc wyłączone, dopóki się ich nie włączy.</p>

<h2>Protokół wykonania a odbiór prac</h2>
<p>Przy umowie o dzieło zamawiający jest obowiązany odebrać dzieło, które przyjmujący zamówienie wydaje mu zgodnie ze swym zobowiązaniem (art. 643 k.c.). Przy umowie o roboty budowlane inwestor zobowiązuje się m.in. do odebrania obiektu (art. 647 k.c.). Jeśli protokół ma być jednocześnie protokołem odbioru, warto to napisać wprost w tekście potwierdzenia, a zastrzeżenia klienta wpisać w uwagach.</p>

<h2>Od protokołu do faktury</h2>
<p>Fakturę najlepiej wystawić na podstawie podpisanego protokołu i podać na niej jego numer. Do kolejnego zlecenia przyda się <a href="/fixbill/pl/kosztorys-wzor/">wzór kosztorysu</a>.</p>

<h2>Najczęstsze błędy</h2>
<ul>
<li>„Prace hydrauliczne, 3 godziny”: tego nie da się sprawdzić. Lepiej napisać, co i gdzie zostało zrobione.</li>
<li>Zbieranie protokołów przez cały miesiąc i podpisywanie wszystkich naraz.</li>
<li>Pominięcie materiałów z samochodu.</li>
<li>Nieczytelny podpis bez imienia i nazwiska.</li>
</ul>
''',
    fine='Wzór jest ogólną pomocą, a nie poradą prawną. Stan na grudzień 2026. W razie wątpliwości warto zapytać '
         'prawnika.',
    faq=[
        ('Czy protokół wykonania prac musi zawierać ceny?',
         'Nie. Zwykle zamawiający potwierdza zakres prac, godziny i materiały, a ceny są na fakturze. Jeśli klient '
         'ma od razu zobaczyć kwotę, ceny można włączyć we wzorze.'),
        ('Czy klient może podpisać protokół na telefonie?',
         'Tak. Podpis palcem w ramce pojawia się w PDF. Nie jest nigdzie zapisywany i znika po odświeżeniu strony, '
         'dlatego najpierw warto zapisać PDF.'),
        ('Czy wzór jest naprawdę darmowy?',
         'Tak. Wzór na tej stronie jest darmowy bez ograniczeń, a wpisane dane i podpisy nie opuszczają '
         'przeglądarki. W aplikacji Fixbill za darmo jest 5 dokumentów miesięcznie.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Spanish

ES_PARTE = report(
    id='es-parte-trabajo', lang='es', html_lang='es', path='es/parte-de-trabajo-plantilla/',
    phrase='parte de trabajo plantilla',
    title='Parte de trabajo plantilla gratis: rellenar online y firmar en pantalla',
    desc='Plantilla de parte de trabajo para instaladores y reformas: horas, materiales, desplazamiento y firma del '
         'cliente en la pantalla. Precios opcionales. Guárdalo en PDF, no se envía nada.',
    h1='Plantilla de parte de trabajo con firma del cliente',
    lede='Apunta el trabajo, las horas y los materiales, deja que el cliente firme con el dedo en el móvil o la '
         'tablet y guarda el parte en PDF. Los precios solo aparecen si los activas. Tus datos se quedan en tu '
         'dispositivo.',
    jump='Rellenar el parte',
    card='Parte de trabajo plantilla', card_text='Horas, materiales y firma del cliente en pantalla. En PDF.',
    base=ES, tax=ES['gen']['tax'],
    t=dict(locale='es-ES', currency='EUR', decComma=True,
           g_s='Tu empresa', g_b='Cliente', g_job='Parte', g_work='Trabajos realizados', g_prices='Precios',
           g_tax='Impuestos', g_end='Conformidad', g_sig='Firmas en pantalla',
           s_name=('Nombre o razón social', 'Instalaciones García'),
           s_addr=('Domicilio', 'Calle y número\nCódigo postal y localidad'),
           s_contact=('Teléfono o correo', 'name@example.com'),
           b_name=('Nombre', 'Nombre del cliente'), b_addr=('Domicilio', 'Calle y número\nCódigo postal y localidad'),
           number=('Número de parte', 'PT-2026-001'), date='Fecha',
           job=('Obra o encargo', 'Por ejemplo: presupuesto P-2026-014, reforma de baño'),
           site=('Dirección del trabajo (si es otra)', 'Calle y número\nCódigo postal y localidad'),
           work=('Descripción de los trabajos', '¿Qué se hizo y dónde?'),
           lab=('Mano de obra', 'Mano de obra', 'Añadir operario', 'Operario', 'Horas', 'Precio por hora'),
           mat=('Materiales', 'Materiales', 'Añadir material', 'Material', 'Cant.', 'Ud.', 'Precio unitario'),
           trav=('Desplazamiento', 'Desplazamiento', 'Añadir desplazamiento', 'Desplazamiento', 'Cant.', 'Ud.',
                 'Precio'),
           prices='Mostrar precios (si no, el parte sale sin precios ni totales)', tax='Tipo de IVA',
           notes=('Observaciones', 'Por ejemplo: trabajos pendientes, averías detectadas'),
           confirm=('Texto de conformidad encima de las firmas',
                    'El cliente da su conformidad a los trabajos realizados, las horas y los materiales indicados.'),
           signer=('Nombre de quien firma (cliente)', 'Nombre y apellidos'),
           doc_title='Parte de trabajo', no='n.º', seller='Empresa', buyer='Cliente', amount='Importe',
           hours_total='Total horas', net='Base imponible', taxname='IVA', total='Total',
           sign_contr='Fecha y firma del operario', sign_cust='Fecha y firma del cliente',
           made='Creado con Fixbill · deriverge.com/fixbill',
           print='Imprimir o guardar en PDF', reset='Empezar de nuevo',
           resetAsk='¿Borrar los datos y las firmas y volver al ejemplo?', preview='Vista previa del parte',
           privacy='Tus datos se quedan en el navegador (guardados para tu próxima visita en este dispositivo). Las '
                   'firmas no se guardan y desaparecen al recargar la página. Para el PDF, elige «Guardar como PDF» '
                   'en la ventana de impresión.',
           noscript='La plantilla necesita JavaScript. Lo que debe llevar un parte de trabajo está más abajo.',
           remove='Quitar línea', sig_clear='Borrar',
           sig_hint='Firma en el recuadro con el dedo o el ratón. Sin firma, el documento impreso deja una línea en '
                    'blanco.',
           pad_cust='Firma del cliente', pad_contr='Firma del operario'),
    ex=dict(work='Sustitución del grifo y del sifón del fregadero, reparación de la llave de paso del baño.\n'
                 'Prueba de estanqueidad y limpieza de la zona de trabajo.',
            labour=[['Fontanero', '2,5', '35']],
            material=[['Grifo monomando de fregadero', '1', 'ud', '68,90'], ['Sifón', '1', 'ud', '9,50'],
                      ['Juntas y pequeño material', '1', 'ud', '4']],
            travel=[['Desplazamiento', '1', 'ud', '25']]),
    in_app=('Este parte de trabajo se rellena aquí, en el navegador. En la app Fixbill haces presupuestos y '
            'facturas:',
            'El parte de trabajo ya está también en la app Fixbill, junto a tus presupuestos y facturas:'),
    app_h2='Presupuestos y facturas desde el móvil',
    body='''
<h2>Para qué sirve el parte de trabajo</h2>
<p>El parte de trabajo recoge qué se hizo en casa del cliente o en la obra, cuántas horas llevó y qué material se usó. Si el cliente lo firma en el momento, tienes la base de la factura y una prueba de que vio el trabajo terminado. Cuando hay averías o trabajos imprevistos, el parte firmado evita discusiones.</p>

<h2>Qué debe llevar un parte de trabajo</h2>
<ul>
<li>tus datos y los del cliente, y la dirección del trabajo si es otra,</li>
<li>la fecha, un número de parte y la obra o el presupuesto al que corresponde,</li>
<li>la descripción de lo que se hizo, clara para alguien que no estuvo allí,</li>
<li>las horas de cada operario,</li>
<li>los materiales con cantidad y unidad,</li>
<li>el desplazamiento, si lo cobras,</li>
<li>observaciones: trabajos pendientes, averías detectadas,</li>
<li>una frase de conformidad, la firma del cliente y su nombre.</li>
</ul>
<p>Los precios no son obligatorios en el parte. Muchas veces el cliente solo firma horas y materiales y los precios van en la factura. Por eso en la plantilla están desactivados hasta que los actives.</p>

<h2>Parte de trabajo y registro de jornada no son lo mismo</h2>
<p>El parte de trabajo es para el cliente. El registro diario de jornada de tus trabajadores es otra obligación: el Estatuto de los Trabajadores exige que la empresa registre el horario concreto de inicio y fin de la jornada de cada trabajador y conserve esos registros durante cuatro años (art. 34.9). Un parte firmado por el cliente no sustituye ese registro.</p>

<h2>Del parte a la factura</h2>
<p>Haz la factura a partir del parte firmado y pon en ella el número del parte. Si el trabajo se amplía sobre la marcha, apunta los extras en el parte y que el cliente los apruebe antes de hacerlos. Para el siguiente encargo tienes la <a href="/fixbill/es/modelo-presupuesto-obra/">plantilla de presupuesto de obra</a>.</p>

<h2>Errores habituales</h2>
<ul>
<li>«Trabajos de fontanería, 3 horas»: así no se puede comprobar. Escribe qué hiciste y dónde.</li>
<li>Rellenar el parte en la furgoneta, cuando el cliente ya no está.</li>
<li>Olvidar el material que salió de la furgoneta.</li>
<li>Una firma ilegible sin nombre.</li>
</ul>
''',
    fine='Esta plantilla es una ayuda general, no asesoramiento legal. Revisada en diciembre de 2026. Si tienes '
         'dudas, consulta a tu gestor o asesor laboral.',
    faq=[
        ('¿El parte de trabajo tiene que llevar precios?',
         'No. Normalmente el cliente firma el trabajo, las horas y los materiales, y los precios van en la factura. '
         'Si quieres que vea el importe en el momento, activa los precios en la plantilla.'),
        ('¿Puede el cliente firmar en mi móvil?',
         'Sí. Firma con el dedo en el recuadro y la firma aparece en el PDF. No se guarda en ningún sitio: al '
         'recargar la página desaparece, así que guarda antes el PDF.'),
        ('¿La plantilla es gratis de verdad?',
         'Sí. La plantilla de esta página es gratis y sin límite, y lo que escribes y firmas no sale de tu '
         'navegador. En la app Fixbill son gratis 5 documentos al mes.'),
    ],
)

# ------------------------------------------------------------------------------------------------ French

FR_BON = report(
    id='fr-bon-intervention', lang='fr', html_lang='fr', path='fr/bon-intervention-modele/',
    phrase="bon d'intervention modèle",
    title="Bon d'intervention : modèle gratuit à remplir et faire signer en ligne",
    desc="Modèle de bon d'intervention pour artisans et dépanneurs : heures, fournitures, déplacement et signature "
         "du client sur l'écran. Prix en option. Enregistrez-le en PDF, rien n'est envoyé.",
    h1="Modèle de bon d'intervention avec signature du client",
    lede="Notez les travaux, les heures et les fournitures, faites signer le client du bout du doigt sur votre "
         "téléphone ou votre tablette et enregistrez le bon en PDF. Les prix n'apparaissent que si vous les activez. "
         "Vos données restent sur votre appareil.",
    jump="Remplir le bon d'intervention",
    card="Bon d'intervention modèle", card_text="Heures, fournitures et signature du client sur l'écran. En PDF.",
    base=FR, tax=FR['gen']['tax'],
    t=dict(locale='fr-FR', currency='EUR', decComma=True,
           g_s='Votre entreprise', g_b='Client', g_job='Intervention', g_work='Travaux réalisés', g_prices='Prix',
           g_tax='TVA', g_end='Validation', g_sig="Signatures sur l'écran",
           s_name=('Nom ou raison sociale', 'Martin Plomberie'), s_addr=('Adresse', 'Rue\nCode postal et ville'),
           s_contact=('Téléphone ou e-mail', 'name@example.com'),
           b_name=('Nom', 'Nom du client'), b_addr=('Adresse', 'Rue\nCode postal et ville'),
           number=('Numéro du bon', 'BI-2026-001'), date="Date de l'intervention",
           job=('Motif ou référence', 'Par exemple : fuite sous évier, devis D-2026-014'),
           site=("Lieu d'intervention (si différent)", 'Rue\nCode postal et ville'),
           work=('Description des travaux', "Qu'est-ce qui a été fait, et où ?"),
           lab=("Main-d'œuvre", "Main-d'œuvre", 'Ajouter un intervenant', 'Intervenant', 'Heures', 'Taux horaire'),
           mat=('Fournitures', 'Fournitures', 'Ajouter une fourniture', 'Fourniture', 'Qté', 'Unité',
                'Prix unitaire'),
           trav=('Déplacement', 'Déplacement', 'Ajouter un déplacement', 'Déplacement', 'Qté', 'Unité', 'Prix'),
           prices="Afficher les prix (sinon le bon n'a ni prix ni totaux)", tax='Taux de TVA',
           notes=('Observations', 'Par exemple : travaux à prévoir, pièce commandée'),
           confirm=('Texte de validation au-dessus des signatures',
                    'Le client reconnaît que les travaux décrits ci-dessus ont été réalisés et valide les heures et '
                    'les fournitures indiquées.'),
           signer=('Nom du signataire (client)', 'Nom et prénom'),
           doc_title="Bon d'intervention", no='n°', seller='Entreprise', buyer='Client', amount='Montant',
           hours_total='Total heures', net='Total HT', taxname='TVA', total='Total',
           sign_contr="Date et signature de l'intervenant", sign_cust='Date et signature du client',
           made='Créé avec Fixbill · deriverge.com/fixbill',
           print='Imprimer ou enregistrer en PDF', reset='Recommencer',
           resetAsk="Effacer les données saisies et les signatures et revenir à l'exemple ?",
           preview="Aperçu du bon d'intervention",
           privacy='Vos données restent dans votre navigateur (gardées pour votre prochaine visite sur cet '
                   'appareil). Les signatures ne sont jamais enregistrées et disparaissent quand vous rechargez la '
                   "page. Pour un PDF, choisissez « Enregistrer au format PDF » dans la fenêtre d'impression.",
           noscript="Le modèle a besoin de JavaScript. Le contenu d'un bon d'intervention est décrit plus bas.",
           remove='Supprimer la ligne', sig_clear='Effacer',
           sig_hint="Signez dans le cadre avec le doigt ou la souris. Sans signature, le document imprimé garde une "
                    "ligne vide.",
           pad_cust='Signature du client', pad_contr="Signature de l'intervenant"),
    ex=dict(work="Remplacement du mitigeur et du siphon de l'évier, réparation du robinet d'arrêt de la salle de "
                 "bains.\nContrôle d'étanchéité, nettoyage du poste de travail.",
            labour=[['Plombier', '2,5', '55']],
            material=[["Mitigeur d'évier", '1', 'u', '79'], ['Siphon', '1', 'u', '12,50'],
                      ['Joints et petites fournitures', '1', 'forfait', '6']],
            travel=[['Déplacement', '1', 'forfait', '35']]),
    in_app=("Ce bon d'intervention se remplit ici, dans le navigateur. L'application Fixbill fait vos devis et vos "
            "factures :",
            "Le bon d'intervention est maintenant aussi dans l'application Fixbill, à côté de vos devis et "
            "factures :"),
    app_h2='Devis et factures depuis votre téléphone',
    body='''
<h2>À quoi sert le bon d'intervention</h2>
<p>Le bon d'intervention, qu'on appelle aussi fiche d'intervention ou rapport d'intervention, garde la trace de ce que vous avez fait chez le client : le motif, les travaux réalisés, le temps passé et les fournitures posées. Signé par le client à la fin de l'intervention, il sert de base à la facture et montre qu'il a vu le travail terminé.</p>

<h2>Ce que doit contenir le bon</h2>
<ul>
<li>vos coordonnées et celles du client, et le lieu d'intervention s'il est différent,</li>
<li>la date, un numéro de bon et le devis ou le motif d'appel,</li>
<li>la description des travaux, assez précise pour être vérifiée par quelqu'un qui n'était pas là,</li>
<li>les heures de chaque intervenant,</li>
<li>les fournitures avec quantité et unité,</li>
<li>le déplacement, si vous le facturez,</li>
<li>les observations : travaux à prévoir, défauts constatés, pièce commandée,</li>
<li>une phrase de validation, la signature du client et son nom.</li>
</ul>
<p>Les prix ne sont pas indispensables sur le bon. Souvent, le client valide les heures et les fournitures, et les prix figurent sur la facture. Dans le modèle, les prix restent donc masqués tant que vous ne les activez pas.</p>

<h2>Quand faire signer</h2>
<p>Faites signer à la fin de l'intervention, devant le travail fini, tant que tout le monde se souvient de ce qui a été fait. Dans ce modèle, le client signe directement sur l'écran et sa signature apparaît dans le PDF. Sans signature, le document imprimé garde une ligne vide pour une signature sur papier. Envoyez une copie au client le jour même.</p>
<p>Si des travaux non prévus s'ajoutent sur place, notez-les et faites-les accepter avant de les réaliser.</p>

<h2>Du bon d'intervention à la facture</h2>
<p>Établissez la facture à partir du bon signé et reportez-y son numéro. Pour la facture, il y a le <a href="/fixbill/fr/facture-auto-entrepreneur/">modèle de facture auto-entrepreneur</a>, et pour le prochain chantier le <a href="/fixbill/fr/modele-devis-artisan/">modèle de devis artisan</a>.</p>

<h2>Erreurs fréquentes</h2>
<ul>
<li>« Travaux de plomberie, 3 heures » : impossible à vérifier. Écrivez ce que vous avez fait et où.</li>
<li>Remplir le bon dans le camion, une fois le client parti.</li>
<li>Oublier les pièces prises dans le stock du véhicule.</li>
<li>Une signature illisible, sans nom.</li>
</ul>
''',
    fine="Ce modèle est une aide générale, pas un conseil juridique. État au mois de décembre 2026.",
    faq=[
        ("Faut-il mettre les prix sur le bon d'intervention ?",
         "Ce n'est pas indispensable. Le plus souvent, le client valide les travaux, les heures et les fournitures, "
         "et les prix sont sur la facture. Si vous voulez qu'il voie le montant tout de suite, activez les prix dans "
         "le modèle."),
        ('Le client peut-il signer sur mon téléphone ?',
         "Oui. Il signe du doigt dans le cadre et la signature apparaît dans le PDF. Elle n'est enregistrée nulle "
         "part : elle disparaît si vous rechargez la page, alors enregistrez d'abord le PDF."),
        ('Le modèle est-il vraiment gratuit ?',
         "Oui. Le modèle de cette page est gratuit sans limite, et vos données comme les signatures ne quittent pas "
         "votre navigateur. Dans l'application Fixbill, 5 documents par mois sont gratuits."),
    ],
)

# ------------------------------------------------------------------------------------------------ Italian

IT_RAPPORTINO = report(
    id='it-rapportino', lang='it', html_lang='it', path='it/rapportino-di-lavoro-modello/',
    phrase='rapportino di lavoro modello',
    title='Rapportino di lavoro: modello gratis da compilare online e firmare',
    desc='Modello di rapportino di lavoro e di intervento: ore, materiali, trasferta e firma del cliente sullo '
         'schermo. Prezzi facoltativi. Salva in PDF, nessun dato inviato.',
    h1='Rapportino di lavoro con firma del cliente',
    lede="Scrivi il lavoro fatto, le ore e i materiali, fai firmare il cliente con il dito su telefono o tablet e "
         "salva il rapportino in PDF. I prezzi compaiono solo se li attivi. I dati restano sul tuo dispositivo.",
    jump='Compila il rapportino',
    card='Rapportino di lavoro modello', card_text='Ore, materiali e firma del cliente sullo schermo. In PDF.',
    base=IT, tax=IT['gen']['tax'],
    t=dict(locale='it-IT', currency='EUR', decComma=True,
           g_s='La tua impresa', g_b='Cliente', g_job='Rapportino', g_work='Lavori eseguiti', g_prices='Prezzi',
           g_tax='IVA', g_end='Conferma', g_sig='Firme sullo schermo',
           s_name=('Ragione sociale o nome', 'Idraulica Rossi'), s_addr=('Sede', 'Via e numero\nCAP e comune'),
           s_contact=('Telefono o e-mail', 'name@example.com'),
           b_name=('Nome', 'Nome del cliente'), b_addr=('Indirizzo', 'Via e numero\nCAP e comune'),
           number=('Numero', 'R-2026-001'), date='Data',
           job=('Commessa o riferimento', 'Ad esempio: preventivo 2026/014, perdita sotto il lavello'),
           site=("Luogo dell'intervento (se diverso)", 'Via e numero\nCAP e comune'),
           work=('Descrizione dei lavori', 'Cosa è stato fatto, e dove?'),
           lab=('Manodopera', 'Manodopera', 'Aggiungi operaio', 'Operaio', 'Ore', 'Costo orario'),
           mat=('Materiali', 'Materiali', 'Aggiungi materiale', 'Materiale', 'Q.tà', 'U.m.', 'Prezzo unitario'),
           trav=('Trasferta', 'Trasferta', 'Aggiungi trasferta', 'Trasferta', 'Q.tà', 'U.m.', 'Prezzo'),
           prices='Mostra i prezzi (altrimenti il rapportino è senza prezzi e totali)', tax='Aliquota IVA',
           notes=('Note', 'Ad esempio: lavori da completare, guasti rilevati'),
           confirm=('Testo di conferma sopra le firme',
                    'Il cliente conferma che i lavori descritti sono stati eseguiti e approva le ore e i materiali '
                    'indicati.'),
           signer=('Nome di chi firma (cliente)', 'Nome e cognome'),
           doc_title='Rapportino di lavoro', no='n.', seller='Impresa', buyer='Cliente', amount='Importo',
           hours_total='Totale ore', net='Totale imponibile', taxname='IVA', total='Totale',
           sign_contr="Data e firma dell'operatore", sign_cust='Data e firma del cliente',
           made='Creato con Fixbill · deriverge.com/fixbill',
           print='Stampa o salva in PDF', reset='Ricomincia',
           resetAsk="Cancellare i dati inseriti e le firme e tornare all'esempio?",
           preview='Anteprima del rapportino',
           privacy='I dati restano nel tuo browser (salvati per la prossima visita su questo dispositivo). Le firme '
                   'non vengono salvate e spariscono quando ricarichi la pagina. Per il PDF scegli «Salva come PDF» '
                   'nella finestra di stampa.',
           noscript='Il modello richiede JavaScript. Cosa scrivere nel rapportino è descritto più sotto.',
           remove='Rimuovi riga', sig_clear='Cancella',
           sig_hint='Firma nel riquadro con il dito o il mouse. Senza firma, nella stampa resta una riga vuota.',
           pad_cust='Firma del cliente', pad_contr="Firma dell'operatore"),
    ex=dict(work='Sostituzione del miscelatore e del sifone del lavello, riparazione del rubinetto di arresto del '
                 'bagno.\nProva di tenuta e pulizia della zona di lavoro.',
            labour=[['Idraulico', '2,5', '35']],
            material=[['Miscelatore lavello', '1', 'pz', '69'], ['Sifone', '1', 'pz', '11,50'],
                      ['Guarnizioni e minuteria', '1', 'a corpo', '5']],
            travel=[['Uscita', '1', 'a corpo', '30']]),
    in_app=("Questo rapportino si compila qui, nel browser. Con l'app Fixbill fai preventivi e fatture:",
            "Il rapportino di lavoro adesso è anche nell'app Fixbill, insieme ai preventivi e alle fatture:"),
    app_h2='Preventivi e fatture dal telefono',
    body='''
<h2>A cosa serve il rapportino di lavoro</h2>
<p>Il rapportino di lavoro, o rapportino di intervento, registra cosa hai fatto dal cliente o in cantiere, quante ore ci sono volute e quali materiali hai usato. Firmato dal cliente alla fine dell'intervento, è la base per la fattura e la prova che il cliente ha visto il lavoro finito.</p>

<h2>Cosa scrivere nel rapportino</h2>
<ul>
<li>i dati della tua impresa e del cliente, e il luogo dell'intervento se è diverso,</li>
<li>la data, un numero e la commessa o il preventivo di riferimento,</li>
<li>la descrizione dei lavori, chiara anche per chi non era presente,</li>
<li>le ore di ciascun operaio,</li>
<li>i materiali con quantità e unità di misura,</li>
<li>la trasferta o l'uscita, se la fai pagare,</li>
<li>le note: lavori da completare, guasti rilevati, pezzi ordinati,</li>
<li>una frase di conferma, la firma del cliente e il suo nome.</li>
</ul>
<p>I prezzi nel rapportino non sono necessari. Spesso il cliente firma solo ore e materiali e i prezzi vanno in fattura. Per questo nel modello i prezzi restano nascosti finché non li attivi.</p>

<h2>Quando far firmare</h2>
<p>Fai firmare alla fine dell'intervento, davanti al lavoro finito, quando tutti ricordano cosa è stato fatto. In questo modello il cliente firma sullo schermo e la firma compare nel PDF. Senza firma, nella stampa resta una riga vuota per firmare su carta. Manda una copia al cliente il giorno stesso.</p>
<p>Se in corso d'opera si aggiungono lavori non previsti, scrivili nel rapportino e falli approvare prima di eseguirli.</p>

<h2>Dal rapportino alla fattura</h2>
<p>Prepara la fattura partendo dal rapportino firmato e riporta il suo numero. Per il prossimo lavoro c'è il <a href="/fixbill/it/modello-preventivo-edile/">modello di preventivo per lavori edili</a>.</p>

<h2>Errori frequenti</h2>
<ul>
<li>«Lavori idraulici, 3 ore»: così non si può controllare. Scrivi cosa hai fatto e dove.</li>
<li>Compilare il rapportino in furgone, quando il cliente non c'è più.</li>
<li>Dimenticare il materiale preso dal furgone.</li>
<li>Una firma illeggibile, senza nome.</li>
</ul>
''',
    fine='Questo modello è un aiuto generale, non una consulenza legale. Aggiornato a dicembre 2026.',
    faq=[
        ('Il rapportino deve contenere i prezzi?',
         'No. Di solito il cliente firma lavori, ore e materiali, e i prezzi vanno in fattura. Se vuoi che veda '
         "subito l'importo, attiva i prezzi nel modello."),
        ('Il cliente può firmare sul mio telefono?',
         'Sì. Firma con il dito nel riquadro e la firma compare nel PDF. Non viene salvata da nessuna parte: '
         'ricaricando la pagina sparisce, quindi salva prima il PDF.'),
        ('Il modello è davvero gratis?',
         'Sì. Il modello di questa pagina è gratuito senza limiti e i dati e le firme non escono dal browser. '
         "Nell'app Fixbill sono gratuiti 5 documenti al mese."),
    ],
)

# ------------------------------------------------------------------------------------------------ Portuguese (BR)

PT_OS = report(
    id='pt-ordem-servico', lang='pt', html_lang='pt-BR', path='pt/modelo-ordem-de-servico/',
    phrase='modelo de ordem de serviço',
    title='Modelo de ordem de serviço grátis com assinatura do cliente na tela',
    desc='Modelo de ordem de serviço para prestação de serviço e manutenção: horas, materiais, deslocamento e '
         'assinatura do cliente na tela. Valores opcionais. Salve em PDF, nada é enviado.',
    h1='Modelo de ordem de serviço com assinatura do cliente',
    lede='Anote o serviço feito, as horas e os materiais, peça para o cliente assinar com o dedo no celular ou no '
         'tablet e salve a ordem de serviço em PDF. Os valores só aparecem se você ativar. Seus dados ficam no seu '
         'aparelho.',
    jump='Preencher a ordem de serviço',
    card='Modelo de ordem de serviço', card_text='Horas, materiais e assinatura do cliente na tela. Em PDF.',
    base=PT_ORCAMENTO, tax=None,
    t=dict(locale='pt-BR', currency='BRL', decComma=True,
           g_s='Sua empresa', g_b='Cliente', g_job='Ordem de serviço', g_work='Serviços executados',
           g_prices='Valores', g_tax='', g_end='Aceite', g_sig='Assinaturas na tela',
           s_name=('Nome ou razão social', 'Silva Manutenção'), s_addr=('Endereço', 'Rua e número\nCEP, cidade e UF'),
           s_contact=('Telefone ou e-mail', 'name@example.com'),
           b_name=('Nome', 'Nome do cliente'), b_addr=('Endereço', 'Rua e número\nCEP, cidade e UF'),
           number=('Número da OS', 'OS-2026-001'), date='Data',
           job=('Orçamento ou referência', 'Por exemplo: orçamento ORC-2026-014, vazamento na cozinha'),
           site=('Local do serviço (se for outro)', 'Rua e número\nCEP, cidade e UF'),
           work=('Descrição do serviço', 'O que foi feito, e onde?'),
           lab=('Mão de obra', 'Mão de obra', 'Adicionar profissional', 'Profissional', 'Horas', 'Valor da hora'),
           mat=('Materiais', 'Materiais', 'Adicionar material', 'Material', 'Qtd.', 'Un.', 'Valor unitário'),
           trav=('Deslocamento', 'Deslocamento', 'Adicionar deslocamento', 'Deslocamento', 'Qtd.', 'Un.', 'Valor'),
           prices='Mostrar valores (sem isso a OS sai sem valores nem totais)', tax='',
           notes=('Observações', 'Por exemplo: serviço pendente, peça encomendada'),
           confirm=('Texto de aceite acima das assinaturas',
                    'O cliente declara que o serviço descrito acima foi executado e confere as horas e os materiais '
                    'informados.'),
           signer=('Nome de quem assina (cliente)', 'Nome completo'),
           doc_title='Ordem de Serviço', no='nº', seller='Prestador', buyer='Cliente', amount='Total',
           hours_total='Total de horas', net='Subtotal', taxname='Imposto', total='Valor total',
           sign_contr='Assinatura do prestador e data', sign_cust='Assinatura do cliente e data',
           made='Criado com o Fixbill · deriverge.com/fixbill',
           print='Imprimir ou salvar em PDF', reset='Começar de novo',
           resetAsk='Apagar o que você preencheu e as assinaturas e voltar ao exemplo?',
           preview='Prévia da ordem de serviço',
           privacy='Seus dados ficam no navegador (guardados para a próxima visita neste aparelho). As assinaturas '
                   'não são guardadas e somem quando você recarrega a página. Para gerar o PDF, escolha “Salvar como '
                   'PDF” na janela de impressão.',
           noscript='O modelo precisa de JavaScript. O que colocar na ordem de serviço está descrito abaixo.',
           remove='Remover linha', sig_clear='Limpar',
           sig_hint='Assine no quadro com o dedo ou o mouse. Sem assinatura, a impressão deixa uma linha em branco.',
           pad_cust='Assinatura do cliente', pad_contr='Assinatura do prestador'),
    ex=dict(work='Troca da torneira e do sifão da pia da cozinha, conserto do registro do banheiro.\n'
                 'Teste de vazamento e limpeza do local.',
            labour=[['Encanador', '2,5', '80']],
            material=[['Torneira de pia', '1', 'un', '189'], ['Sifão', '1', 'un', '35'],
                      ['Vedações e material miúdo', '1', 'un', '15']],
            travel=[['Deslocamento', '1', 'un', '50']]),
    in_app=('Esta ordem de serviço é preenchida aqui, no navegador. No aplicativo Fixbill você faz seus orçamentos:',
            'A ordem de serviço agora também está no aplicativo Fixbill, junto com seus orçamentos:'),
    app_h2='Orçamentos direto do celular',
    body='''
<h2>Para que serve a ordem de serviço</h2>
<p>A ordem de serviço registra o que você fez na casa ou na empresa do cliente, quanto tempo levou e quais materiais usou. Assinada pelo cliente no fim do atendimento, ela é a prova de que ele viu o serviço pronto e a base para a cobrança.</p>
<p>Este modelo é para o serviço prestado ao cliente. Se você procura a ordem de serviço de segurança do trabalho para empregados, este não é o modelo certo.</p>

<h2>O que colocar na ordem de serviço</h2>
<ul>
<li>os dados da sua empresa e do cliente, e o local do serviço se for outro,</li>
<li>a data, o número da OS e o orçamento a que ela se refere,</li>
<li>a descrição do serviço, clara para quem não estava lá,</li>
<li>as horas de cada profissional,</li>
<li>os materiais com quantidade e unidade,</li>
<li>o deslocamento, se você cobra,</li>
<li>observações: serviço pendente, defeitos encontrados, peça encomendada,</li>
<li>uma frase de aceite, a assinatura do cliente e o nome dele.</li>
</ul>
<p>Os valores não precisam estar na OS. Muitas vezes o cliente confere só as horas e os materiais. Por isso, no modelo, os valores ficam ocultos até você ativar.</p>

<h2>Orçamento antes, ordem de serviço depois</h2>
<p>O Código de Defesa do Consumidor proíbe executar serviços sem orçamento prévio e sem autorização expressa do consumidor, ressalvadas as práticas anteriores entre as partes (art. 39, VI). Depois de aprovado, o orçamento obriga as duas partes e só pode ser alterado por livre negociação entre elas (art. 40, § 2º). Na prática: indique na OS o número do <a href="/fixbill/pt/modelo-orcamento-servico/">orçamento</a> aprovado e, se surgir um serviço extra no local, peça a aprovação do cliente antes de fazer.</p>

<h2>Ordem de serviço não é nota fiscal</h2>
<p>A OS registra o serviço; a nota fiscal segue as regras do seu município e do seu regime. Este modelo e o aplicativo Fixbill não emitem nota fiscal.</p>

<h2>Erros comuns</h2>
<ul>
<li>“Serviço hidráulico, 3 horas”: assim ninguém consegue conferir. Escreva o que foi feito e onde.</li>
<li>Preencher a OS no carro, depois que o cliente já saiu.</li>
<li>Esquecer o material que saiu do estoque do carro.</li>
<li>Assinatura ilegível e sem nome.</li>
</ul>
''',
    fine='Este modelo é uma ajuda geral e não substitui orientação jurídica ou contábil. Situação em dezembro de '
         '2026. Em caso de dúvida, fale com seu contador ou com o Procon.',
    faq=[
        ('A ordem de serviço precisa ter valores?',
         'Não. Muitas vezes o cliente confere o serviço, as horas e os materiais, e os valores ficam no orçamento e '
         'na cobrança. Se quiser que ele veja o total na hora, ative os valores no modelo.'),
        ('O cliente pode assinar no meu celular?',
         'Pode. Ele assina com o dedo no quadro e a assinatura aparece no PDF. Ela não fica guardada em lugar '
         'nenhum: some quando você recarrega a página, então salve o PDF antes.'),
        ('O modelo é grátis mesmo?',
         'Sim. O modelo desta página é grátis, sem limite, e o que você digita e assina não sai do seu navegador. No '
         'aplicativo Fixbill, 5 documentos por mês são grátis.'),
    ],
)

# ------------------------------------------------------------------------------------------------ Dutch

NL_WERKBON = report(
    id='nl-werkbon', lang='nl', html_lang='nl', path='nl/werkbon-maken/',
    phrase='werkbon maken, werkbon maken gratis, werkbon voorbeeld, digitale werkbon maken',
    title='Werkbon maken gratis: online invullen, laten tekenen, als PDF',
    desc='Maak gratis een werkbon in uw browser: uren, materiaal en reiskosten invullen, de klant laten tekenen op '
         'het scherm en opslaan als PDF. Prijzen alleen als u dat wilt. Zonder account, zonder Excel of Word.',
    h1='Werkbon maken: invullen, laten tekenen en als PDF opslaan',
    lede='Noteer wat u hebt gedaan, hoeveel uur het kostte en welk materiaal u hebt gebruikt. De klant tekent direct '
         'op uw telefoon of tablet en u slaat de werkbon op als PDF. Prijzen tonen is een keuze. Uw gegevens blijven '
         'op uw apparaat.',
    jump='Werkbon invullen',
    card='Werkbon maken', card_text='Uren, materiaal en reiskosten met handtekening van de klant. Als PDF.',
    base=NL_APP, tax=[('none', 'Zonder btw', '', ''), ('21', '21% btw', '', ''), ('9', '9% btw', '', '')],
    t=dict(
        locale='nl-NL', currency='EUR', decComma=True,
        g_s='Uw bedrijf', g_b='Klant', g_job='Werkbon', g_work='Uitgevoerde werkzaamheden', g_prices='Prijzen',
        g_tax='Btw', g_end='Akkoord klant', g_sig='Handtekeningen op het scherm',
        s_name=('Bedrijfsnaam of naam', 'Installatiebedrijf Jansen'),
        s_addr=('Adres', 'Straat en huisnummer\nPostcode en plaats'),
        s_contact=('Telefoon of e-mail', 'naam@example.com'),
        b_name=('Naam of bedrijf', 'Naam van de klant'), b_addr=('Adres', 'Straat en huisnummer\nPostcode en plaats'),
        number=('Werkbonnummer', 'WB-2026-001'), date='Datum uitvoering',
        job=('Opdracht of referentie', 'Bijvoorbeeld offerte 2026-118, storing cv-ketel'),
        site=('Werkadres (als het afwijkt)', 'Straat en huisnummer\nPostcode en plaats'),
        work=('Omschrijving van de werkzaamheden', 'Wat is gedaan, bevindingen, adviezen'),
        lab=('Arbeid', 'Arbeid', 'Medewerker toevoegen', 'Naam', 'Uren', 'Uurtarief'),
        mat=('Materiaal', 'Materiaal', 'Materiaal toevoegen', 'Materiaal', 'Aantal', 'Eenheid', 'Prijs per eenheid'),
        trav=('Reiskosten', 'Reiskosten', 'Rit toevoegen', 'Rit', 'Aantal', 'Eenheid', 'Prijs'),
        prices='Prijzen tonen (anders zonder prijzen en totalen)', tax='Btw',
        notes=('Opmerkingen', 'Bijvoorbeeld vervolgafspraak, onderdelen besteld, advies aan de klant'),
        confirm=('Tekst boven de handtekeningen',
                 'Met zijn handtekening bevestigt de klant dat de bovenstaande werkzaamheden zijn uitgevoerd en de '
                 'materialen zijn geleverd.'),
        signer=('Naam van de klant', 'Voor- en achternaam'),
        doc_title='Werkbon', no='Nr.', seller='Uitvoerder', buyer='Klant', amount='Bedrag',
        hours_total='Totaal uren', net='Totaal excl. btw', taxname='Btw', total='Totaal',
        sign_contr='Datum, handtekening uitvoerder', sign_cust='Datum, akkoord klant',
        made='Gemaakt met Fixbill · deriverge.com/fixbill',
        print='Printen of opslaan als PDF', reset='Opnieuw beginnen',
        resetAsk='Alle ingevulde gegevens en handtekeningen wissen en het voorbeeld terugzetten?',
        preview='Voorbeeld van de werkbon',
        privacy='Uw gegevens blijven in de browser (bewaard voor uw volgende bezoek op dit apparaat). Handtekeningen '
                'worden niet bewaard en verdwijnen als u de pagina opnieuw laadt. Een PDF slaat u op in het '
                'printvenster met ‘Opslaan als PDF’.',
        noscript='Voor dit formulier is JavaScript nodig. Wat er op een werkbon hoort, leest u hieronder.',
        remove='Regel verwijderen', sig_clear='Wissen',
        sig_hint='Teken met uw vinger of de muis in het vak. Zonder handtekening blijft er op de afdruk een lege lijn '
                 'staan.',
        pad_cust='Handtekening klant', pad_contr='Handtekening uitvoerder'),
    ex=dict(work='Jaarlijks onderhoud cv-ketel: brander en warmtewisselaar gereinigd, ontstekingselektrode '
                 'vervangen, rookgasmeting uitgevoerd, installatie gecontroleerd op lekkage.\nKetel werkt zonder '
                 'storing.',
            labour=[['Monteur', '1,5', '62']],
            material=[['Ontstekingselektrode', '1', 'st.', '24,90'], ['Pakkingset', '1', 'set', '12,40']],
            travel=[['Voorrijkosten', '1', 'vast', '35']]),
    in_app=('Deze werkbon vult u hier in de browser in. Met de app Fixbill maakt u offertes en facturen:',
            'Werkbonnen maakt u nu ook in de app Fixbill, naast offertes en facturen:'),
    app_h2='Offertes en facturen vanaf uw telefoon',
    body='''
<h2>Wat er op een werkbon staat</h2>
<ul>
<li>uw bedrijf en de klant, met adres, en het werkadres als dat ergens anders is,</li>
<li>de datum en een werkbonnummer waar u op de factuur naar kunt verwijzen,</li>
<li>de opdracht of aanleiding, bijvoorbeeld ‘storing cv-ketel’ of ‘jaarlijks onderhoud’,</li>
<li>de uitgevoerde werkzaamheden in gewone zinnen, met meetwaarden of bevindingen als die er zijn,</li>
<li>de gewerkte uren per persoon,</li>
<li>materiaal en onderdelen met aantal en eenheid,</li>
<li>reiskosten of voorrijkosten, als u die rekent,</li>
<li>opmerkingen voor de klant, zoals een advies of een vervolgafspraak,</li>
<li>de naam en handtekening van de klant, en uw eigen handtekening.</li>
</ul>
<p>Prijzen hoeven niet op de werkbon. Veel vakmensen laten alleen uren en materiaal aftekenen en zetten de prijzen op de factuur. In dit formulier staan prijzen daarom uit, tot u ze aanzet.</p>

<h2>Werkbon, offerte en factuur</h2>
<p>De offerte zegt vooraf wat de klus kost. De werkbon legt vast wat er op de dag echt is gedaan. De factuur vraagt om betaling. Zet het werkbonnummer op de factuur, dan ziet de klant waar elke regel vandaan komt. Klopt de werkbon met de offerte, dan is de factuur eenvoudig. Komt er werk bij, dan laat de getekende werkbon zien dat de klant de extra uren of onderdelen heeft gezien.</p>

<h2>Laat tekenen voordat u weggaat</h2>
<p>Het beste moment voor een handtekening is direct na het werk, met de klant naast het resultaat. In dit formulier tekent de klant op het scherm met een vinger of de muis, en de handtekening staat in de PDF. Tekent er niemand, dan blijft op de afdruk een lege lijn voor een handtekening op papier. Stuur de klant dezelfde dag een kopie.</p>

<h2>Werkbon in Excel of Word?</h2>
<p>Een werkbon in Excel of Word moet u op de klus nog invullen, printen of mailen. Hier vult u hem in op uw telefoon, de klant tekent op het scherm en u hebt meteen een PDF. Wilt u toch een papieren werkbon, verwijder dan de voorbeeldregels en print het lege formulier.</p>

<h2>Veelgemaakte fouten</h2>
<ul>
<li>‘Reparatie uitgevoerd, 3 uur’: te vaag om te controleren. Schrijf op wat u hebt gerepareerd en waar.</li>
<li>De werkbon pas op kantoor invullen, als de klant er niet meer bij is.</li>
<li>Onderdelen uit de bus vergeten.</li>
<li>Een handtekening zonder leesbare naam.</li>
</ul>
<p>Levert u goederen zonder werk, gebruik dan de <a href="/fixbill/nl/pakbon-maken/">pakbon</a>. Is de klus helemaal klaar, leg de oplevering dan vast met het <a href="/fixbill/nl/opleverformulier/">opleverformulier</a>.</p>
''',
    fine='Dit formulier is een algemeen hulpmiddel en geen juridisch of fiscaal advies. Stand van zaken: december '
         '2026.',
    faq=[
        ('Moeten er prijzen op een werkbon?',
         'Nee, dat hoeft niet. Vaak tekent de klant alleen voor uren en materiaal en komen de prijzen op de factuur. '
         'Wilt u dat de klant meteen ziet wat het ongeveer kost, zet de prijzen dan aan in het formulier.'),
        ('Is een getekende werkbon hetzelfde als een factuur?',
         'Nee. De werkbon legt het werk en het akkoord van de klant vast, de factuur is de rekening. Zet het '
         'werkbonnummer op de factuur, dan horen ze bij elkaar.'),
        ('Kan ik een lege werkbon printen?',
         'Ja. Verwijder de voorbeeldregels met het × en laat de velden leeg. Op de afdruk staan dan lege regels en '
         'een lege lijn voor de handtekening.'),
        ('Is het echt gratis?',
         'Ja. Zonder account en zonder limiet, en wat u invult en tekent, verlaat uw browser niet.'),
    ],
)

REPORT_PAGES = [EN_WO, GB_JOB, CS_VYKAZ, SK_VYKAZ, DE_REGIE, DE_ARBEIT, FR_BON, ES_PARTE, IT_RAPPORTINO, PL_PROTOKOL,
                PT_OS, NL_WERKBON]
