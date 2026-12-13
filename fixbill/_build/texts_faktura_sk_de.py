# German page "Rechnung online erstellen" and Slovak page "faktúra online" (8 December 2026): the same generators as
# rechnung-kleinunternehmer (GiroCode) and sk/faktura-vzor (register RPO, PAY by square), with their own texts.
# Each shares its draft with the template page (gen 'store'), so the supplier is ready on both pages.
# Why these pages: Google autocomplete, see suggest_2026-12-08.md in this folder.
# Legal content stays on the template pages; these pages link there. `body` is trusted HTML, everything else is
# escaped. No long dashes anywhere. No competitors named.
import copy

from texts_intent2 import DE_RECHNUNG, SK_FAKTURA

DE_ONLINE = dict(
    id='de-rechnung-online', lang='de', html_lang='de', path='de/rechnung-online-erstellen/',
    phrase='Rechnung online erstellen kostenlos ohne Anmeldung',
    title='Rechnung online erstellen: kostenlos, ohne Anmeldung, mit GiroCode | Fixbill',
    desc='Rechnung online erstellen, kostenlos und ohne Anmeldung: im Browser ausfüllen, GiroCode für die Überweisung '
         'und sofort als PDF. Für Kleinunternehmer und mit Umsatzsteuer.',
    h1='Rechnung online erstellen, kostenlos und ohne Anmeldung',
    lede='Füllen Sie die Rechnung direkt hier auf der Seite aus und speichern Sie sie sofort als PDF. Wir fragen weder '
         'nach einer E-Mail-Adresse noch nach einer Anmeldung. Mit Ihrer IBAN kommt ein GiroCode auf die Rechnung, '
         'den Ihr Kunde mit der Banking-App scannen kann.',
    jump='Rechnung erstellen', crumb='Fixbill',
    card='Rechnung online erstellen',
    card_text='Rechnung ohne Anmeldung und ohne E-Mail: GiroCode für die Überweisung und sofort ein PDF.',
    gen=copy.deepcopy(DE_RECHNUNG['gen']),
    body='''
<h2>Was der Rechnungsgenerator kann</h2>
<ul>
<li><strong>Ohne Anmeldung und ohne E-Mail.</strong> Seite öffnen, Rechnung ausfüllen, speichern. Sie legen kein Konto an und bestätigen nichts.</li>
<li><strong>GiroCode für die Überweisung.</strong> Steht in der Bankverbindung Ihre IBAN, erscheint auf der Rechnung ein GiroCode (EPC-QR-Code) mit Ihrem Namen, der IBAN, dem Rechnungsbetrag und dem Verwendungszweck. In Banking-Apps, die GiroCode lesen, muss Ihr Kunde nichts abtippen. Die IBAN prüft der Generator vorher anhand der Prüfziffern.</li>
<li><strong>Kleinunternehmer oder mit Umsatzsteuer.</strong> Als Kleinunternehmer wählen Sie „Kleinunternehmer (§ 19 UStG)“, dann steht der Hinweis auf der Rechnung. Sonst wählen Sie 19 % oder 7 %, und die Rechnung weist Nettosumme, Umsatzsteuer und Rechnungsbetrag aus.</li>
<li><strong>Sofort als PDF.</strong> „Drucken oder als PDF speichern“ öffnet den Druckdialog, dort wählen Sie „Als PDF speichern“. Sie warten auf nichts und brauchen keinen Link per E-Mail.</li>
<li><strong>Nächste Rechnung mit einem Klick.</strong> Ihre Angaben, die Bankverbindung und die Umsatzsteuer bleiben, Kunde, Verwendungszweck und Positionen werden geleert, die Rechnungsnummer steigt um eins.</li>
</ul>

<h2>Wo Ihre Daten bleiben</h2>
<p>Alles, was Sie eintragen, bleibt in Ihrem Browser auf diesem Gerät, damit Sie Ihre Angaben beim nächsten Mal nicht neu tippen müssen. Wir senden nichts an unseren Server. Den GiroCode erzeugt die Seite selbst im Browser. Gespeicherte Angaben löschen Sie mit „Neu beginnen“.</p>

<h2>Rechnung in zwei Minuten</h2>
<ol>
<li>Tragen Sie Name, Anschrift und Steuernummer oder USt-IdNr. Ihres Betriebs ein.</li>
<li>Tragen Sie Name und Anschrift Ihres Kunden ein.</li>
<li>Prüfen Sie Rechnungsnummer, Rechnungsdatum, Leistungsdatum und das Datum unter „Zahlbar bis“.</li>
<li>Fügen Sie die Positionen hinzu und wählen Sie die Umsatzsteuer.</li>
<li>Tragen Sie unter Bankverbindung Ihre IBAN ein, dann erscheint der GiroCode.</li>
<li>Klicken Sie auf „Drucken oder als PDF speichern“.</li>
</ol>
<p>Welche Angaben auf die Rechnung eines Kleinunternehmers gehören, lesen Sie in der <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage für Kleinunternehmer</a>.</p>

<h2>PDF-Rechnung oder E-Rechnung?</h2>
<p>Der Generator erzeugt ein PDF oder einen Ausdruck, keine E-Rechnung. Was für Kleinunternehmer bei der E-Rechnung gilt, steht in der <a href="/fixbill/de/rechnung-kleinunternehmer/">Rechnungsvorlage für Kleinunternehmer</a>. Eine E-Rechnung im Format XRechnung erstellen Sie mit <a href="/fixbill/de/xrechnung-erstellen/">XRechnung erstellen</a>.</p>

<h2>Wenn Sie regelmäßig Rechnungen schreiben</h2>
<p>Für die gelegentliche Rechnung reicht der Generator. Wer jede Woche Rechnungen schreibt, hat es mit der <a href="/fixbill/de/">App Fixbill</a> auf dem Handy leichter: Sie sehen, welche Rechnung überfällig ist, und schicken die Zahlungserinnerung mit einem Tippen.</p>
''',
    fine='Der Generator ist eine allgemeine Hilfe und keine Rechts- oder Steuerberatung. Stand Dezember 2026. Im '
         'Zweifel fragen Sie Ihren Steuerberater.',
    faq=[
        ('Muss ich wirklich keine E-Mail-Adresse angeben?',
         'Nein. Sie füllen die Rechnung aus und speichern sie als PDF, ohne E-Mail-Adresse, ohne Anmeldung und ohne '
         'Konto.'),
        ('Was ist der GiroCode auf der Rechnung?',
         'Ein QR-Code für die SEPA-Überweisung nach der Richtlinie EPC069-12 des European Payments Council, auch '
         'EPC-QR-Code genannt. Er enthält Ihren Namen als Empfänger, Ihre IBAN, den Rechnungsbetrag in Euro und den '
         'Verwendungszweck. Er erscheint nur, wenn die IBAN die Prüfung besteht und die Rechnung in Euro ist.'),
        ('Was steht im Verwendungszweck?',
         'Das, was Sie im Feld Verwendungszweck eintragen. Lassen Sie es leer, steht dort „Rechnung“ und die '
         'Rechnungsnummer. Umlaute schreibt der GiroCode aus, aus „ü“ wird „ue“.'),
        ('Werden meine Daten gespeichert?',
         'Nur in Ihrem Browser auf diesem Gerät, damit sie für die nächste Rechnung bereitstehen. Sie löschen sie mit '
         '„Neu beginnen“ oder indem Sie die Browserdaten löschen.'),
        ('Ist der Generator kostenlos?',
         'Ja, ohne Begrenzung der Anzahl der Rechnungen. In der App Fixbill sind 5 Dokumente pro Monat kostenlos.'),
    ],
    app=dict(DE_RECHNUNG['app'],
             p='Mit Fixbill haben Sie Rechnungen, Angebote und Kunden zusammen auf dem Handy und dazu:'),
)

SK_ONLINE = dict(
    id='sk-faktura-online', lang='sk', html_lang='sk', path='sk/faktura-online/', phrase='faktúra online zadarmo',
    title='Faktúra online zadarmo bez registrácie, s PAY by square | Fixbill',
    desc='Vystavte faktúru online zadarmo, bez registrácie a bez e-mailu: firma z registra podľa IČO, PAY by square na '
         'faktúre a PDF hneď. Pre neplatiteľov aj platiteľov DPH.',
    h1='Faktúra online zadarmo, bez registrácie',
    lede='Vyplňte faktúru priamo tu na stránke a hneď ju uložte ako PDF. Nechceme e-mail ani registráciu. Firmu '
         'dodávateľa aj odberateľa načítate z registra právnických osôb podľa IČO a z IBAN sa na faktúru pridá QR kód '
         'PAY by square.',
    jump='Vystaviť faktúru', crumb='Fixbill',
    card='Faktúra online',
    card_text='Faktúra online bez registrácie a bez e-mailu: firma z registra, PAY by square a PDF hneď.',
    gen=copy.deepcopy(SK_FAKTURA['gen']),
    body='''
<h2>Čo generátor faktúr vie</h2>
<ul>
<li><strong>Bez registrácie a bez e-mailu.</strong> Stránku otvoríte, faktúru vyplníte a uložíte. Nikam sa neprihlasujete a nič nepotvrdzujete.</li>
<li><strong>Firma z registra.</strong> Zadajte IČO a kliknite na Načítať z registra. Doplní sa meno alebo obchodné meno, adresa a pri dodávateľovi aj register s číslom zápisu. Údaje pochádzajú z registra právnických osôb, podnikateľov a orgánov verejnej moci, ktorý vedie Štatistický úrad SR. DIČ a IČ DPH register neuvádza, tie doplníte sami.</li>
<li><strong>PAY by square.</strong> Keď vyplníte IBAN, na faktúre sa objaví QR kód PAY by square so sumou na úhradu, variabilným symbolom a dátumom splatnosti. Zákazník ho naskenuje v bankovej aplikácii a nič neprepisuje. IBAN generátor najprv skontroluje podľa kontrolných číslic.</li>
<li><strong>Neplatiteľ aj platiteľ DPH.</strong> Neplatiteľ zvolí „Neplatiteľ DPH“, platiteľ sadzbu 23 %, 19 % alebo 5 % a faktúra spočíta základ dane, DPH a sumu na úhradu.</li>
<li><strong>PDF hneď.</strong> Tlačidlo Vytlačiť alebo uložiť PDF otvorí tlač, tam zvolíte „Uložiť ako PDF“. Na nič nečakáte a odkaz e-mailom nepotrebujete.</li>
<li><strong>Ďalšia faktúra jedným kliknutím.</strong> Vaše údaje, IBAN a nastavenie DPH zostanú, odberateľ a položky sa vymažú a číslo faktúry sa zvýši o jedna.</li>
</ul>

<h2>Kde zostávajú vaše údaje</h2>
<p>Všetko, čo vyplníte, zostáva vo vašom prehliadači na tomto zariadení, aby ste nabudúce nemuseli svoje údaje písať znova. Na náš server nič neposielame. Jediná výnimka je tlačidlo Načítať z registra: po kliknutí sa stránka opýta registra právnických osôb Štatistického úradu SR na zadané IČO, nič iné sa neposiela. QR kód PAY by square vytvorí stránka sama vo vašom prehliadači. Uložené údaje vymažete tlačidlom Začať odznova.</p>

<h2>Faktúra za dve minúty</h2>
<ol>
<li>Zadajte svoje IČO a načítajte údaje z registra, alebo ich vypíšte ručne.</li>
<li>Rovnako doplňte odberateľa.</li>
<li>Skontrolujte číslo faktúry, dátum vyhotovenia, dátum dodania a splatnosť.</li>
<li>Pridajte položky a zvoľte režim DPH.</li>
<li>Vyplňte IBAN, na faktúre sa objaví QR kód PAY by square.</li>
<li>Kliknite na Vytlačiť alebo uložiť PDF.</li>
</ol>
<p>Čo všetko musí byť na faktúre neplatiteľa a čo navyše u platiteľa DPH, nájdete vo <a href="/fixbill/sk/faktura-vzor/">vzore faktúry s povinnými údajmi</a>.</p>

<h2>PDF alebo elektronická faktúra?</h2>
<p>Generátor vytvorí PDF alebo výtlačok, nie elektronickú faktúru v štruktúrovanom formáte. Pre koho je elektronická faktúra od roku 2027 povinná, si prečítajte vo <a href="/fixbill/sk/faktura-vzor/">vzore faktúry</a>.</p>

<h2>Keď fakturujete pravidelne</h2>
<p>Na občasnú faktúru generátor stačí. Kto fakturuje každý týždeň, ocení <a href="/fixbill/sk/">aplikáciu Fixbill</a> v telefóne: vidí, ktorá faktúra je po splatnosti, a upomienku pošle jedným ťuknutím.</p>
''',
    fine='Generátor je všeobecná pomôcka, nie právne ani daňové poradenstvo. Stav k decembru 2026. V sporných '
         'prípadoch sa obráťte na účtovníčku alebo daňového poradcu.',
    faq=[
        ('Naozaj nemusím zadávať e-mail?',
         'Nie. Faktúru vyplníte a uložíte ako PDF bez e-mailu, bez registrácie a bez prihlásenia.'),
        ('Odkiaľ sa berú údaje z registra?',
         'Z registra právnických osôb, podnikateľov a orgánov verejnej moci (RPO), ktorý vedie Štatistický úrad SR a '
         'sprístupňuje pod licenciou CC BY 4.0. Po kliknutí na Načítať z registra sa stránka opýta na zadané IČO a '
         'vyplní meno alebo obchodné meno, adresu a pri dodávateľovi register s číslom zápisu. Údaje pred uložením '
         'skontrolujte.'),
        ('Ako funguje PAY by square na faktúre?',
         'QR kód nesie IBAN, sumu na úhradu v eurách, variabilný symbol, dátum splatnosti, poznámku s číslom faktúry '
         'a vaše meno ako príjemcu vo formáte PAY by square, ktorý Slovenská banková asociácia prijala ako štandard '
         'pre QR platby. Objaví sa, len keď IBAN prejde kontrolou a faktúra je v eurách.'),
        ('Uložia sa moje údaje?',
         'Len vo vašom prehliadači na tomto zariadení, aby boli pripravené na ďalšiu faktúru. Vymažete ich tlačidlom '
         'Začať odznova alebo vymazaním údajov prehliadača.'),
        ('Je generátor zadarmo?',
         'Áno, bez obmedzenia počtu faktúr. V aplikácii Fixbill je zadarmo 5 dokladov mesačne.'),
    ],
    app=dict(SK_FAKTURA['app'],
             p='V aplikácii Fixbill máte faktúry, ponuky aj zákazníkov pokope v telefóne a k tomu:'),
)
