# German texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8).
# No prices (they come from the stores). Tapkasa has no TSE: every page says so plainly (audit/problemy_tapkasa.md,
# section 8.1). No long dashes.

T = dict(
    html_lang='de', hreflang='de', og_locale='de_DE', name='Deutsch', currency='EUR',
    gp_badge='badge-googleplay-en.png', as_alt='Laden im App Store', gp_alt='Jetzt bei Google Play',
    brand_sub='Kassieren mit dem Handy', menu='Sprache',
    try_btn='Im Browser ausprobieren',
    qr_alt='QR-Code zum Herunterladen der Tapkasa-App',
    qr_text='Handykamera auf den Code richten und Tapkasa laden.',
    note='Kostenlos für 10 bezahlte Bons pro Tag. Ohne Anmeldung.',
    sticky='Kassieren mit dem Handy',
    ld_desc='Kassen-App für Marktstand, Weihnachtsmarkt, Vereinsfest und Schulfest. Rechnet das Rückgeld aus, '
            'nummeriert Bestellungen, verwaltet Pfand und läuft ohne Internet und ohne Konto. '
            'Keine TSE.',
    offer='Kostenlos für 10 bezahlte Bons pro Tag. Tapkasa Pro ist ein Abo in der App (monatlich oder jährlich).',
    h_how='So funktioniert es',
    how=[
        ('Angebot eintippen', 'Jeder Artikel bekommt Namen, Preis und Farbe. Das dauert zu Hause ein paar Minuten, '
                              'oder Sie starten mit dem Beispielmenü.'),
        ('Karten antippen', 'Tippen fügt ein Stück hinzu, langes Drücken nimmt eines weg. Unten steht immer, was der '
                            'Kunde zahlt.'),
        ('Bar oder Karte', 'Bei Barzahlung rechnet Tapkasa das Rückgeld aus. Kartenzahlungen nehmen Sie am eigenen '
                           'Terminal an und markieren sie in Tapkasa nur.'),
    ],
    h_feat='Was Tapkasa kann',
    feats=[
        ('Rückgeld ohne Kopfrechnen', 'Sie tippen auf den Schein, den Sie bekommen haben, und sehen das Rückgeld.'),
        ('Bestellungen mit Nummer', 'Jeder bezahlte Bon bekommt eine Nummer und wartet in der Liste, bis Sie ihn als '
                                    'ausgegeben markieren.'),
        ('Kasse und Ausgabe auf zwei Handys', 'Das zweite Gerät zeigt die Bestellungen und kann sie vorlesen. Das '
                                              'Koppeln gehört zu Tapkasa Pro.'),
        ('Läuft ohne Netz', 'Alles läuft auf dem Handy. Zwei iPhones oder zwei Android-Handys verbinden sich auch '
                            'ohne Internet.'),
        ('Pfand', 'Pfand für Tasse oder Becher und die Pfandrückgabe als eigene Artikel, in der Übersicht getrennt '
                  'vom Umsatz.'),
        ('Ihre Daten bleiben bei Ihnen', 'Kein Konto nötig. Eine Sicherung speichern Sie als Datei, wo Sie '
                                         'möchten, oder Sie melden sich an und Ihre Geräte gleichen sich von '
                                         'selbst ab.'),
    ],
    h_shots='So sieht Tapkasa aus',
    shot_alts=['Verkaufsbildschirm von Tapkasa: farbige Artikelkarten mit Preisen und der zu zahlende Betrag',
               'Bestellliste mit Nummern auf dem zweiten Handy',
               'Rückgeld wird berechnet, dahinter die Umsatzübersicht des Tages'],
    h_not='Was Tapkasa nicht ist',
    nots=[
        'Tapkasa hat keine technische Sicherheitseinrichtung (TSE) und ist kein zertifiziertes Kassensystem im Sinne '
        'der Kassensicherungsverordnung (Deutschland) oder der Registrierkassensicherheitsverordnung (Österreich). '
        'Die Umsatzübersicht ist kein Kassenbeleg und keine Rechnung.',
        'Tapkasa wickelt keine Kartenzahlungen ab. Karten nehmen Sie am eigenen Terminal an, Tapkasa notiert nur den '
        'Verkauf.',
        'Tapkasa druckt keine Bons und keine Wertmarken.',
    ],
    not_p='Ob Sie Tapkasa bei Ihrer Veranstaltung einsetzen können, etwa als Rechenhilfe neben einer offenen '
          'Ladenkasse, klären Sie bitte mit Ihrer Steuerberatung oder dem Finanzamt. Diese Seite ist keine '
          'Steuerberatung.',
    h_price='Was Tapkasa kostet',
    price=[
        'Kostenlos: das ganze Angebot, Übersichten, Pfand und Datensicherung auf einem Gerät, dazu 10 bezahlte Bons '
        'pro Tag. Ein Bon, mit dem Sie nur Pfand zurückgeben, zählt nicht zum Limit.',
        'Tapkasa Pro: unbegrenzt viele Bons und das Koppeln von Kasse und Ausgabe. Es ist ein Monats- oder Jahresabo '
        'über den App Store oder Google Play, neue Abonnenten testen 14 Tage kostenlos. Den Preis in Ihrer Währung '
        'sehen Sie in der App vor dem Kauf, kündigen können Sie jederzeit in den Einstellungen des Stores.',
        'Für einen Stand reicht ein Abo: Das zweite Handy verbindet sich kostenlos mit dem Gerät, das Tapkasa Pro '
        'hat.',
    ],
    h_faq='Häufige Fragen',
    faq=[
        ('Ist Tapkasa kostenlos?',
         'Ja, bis 10 bezahlte Bons pro Tag auf einem Gerät. Unbegrenztes Kassieren und das Koppeln zweier Geräte '
         'schaltet das Abo Tapkasa Pro frei, das neue Abonnenten 14 Tage kostenlos testen können.'),
        ('Ist Tapkasa eine TSE-Kasse oder Registrierkasse?',
         'Nein. Tapkasa zählt und notiert Ihre Verkäufe, hat aber keine TSE, ist kein zertifiziertes Kassensystem '
         'und stellt keine Belege oder Rechnungen aus.'),
        ('Wo liegen meine Daten?',
         'Auf Ihrem Gerät. Tapkasa funktioniert ohne Konto: Eine Sicherung speichern Sie als Datei und laden sie '
         'auf einem neuen Handy wieder. Wenn Sie sich anmelden, was freiwillig ist, liegen die Daten zusätzlich '
         'auf unseren Servern in der EU, damit Ihre Geräte synchron bleiben.'),
        ('Welche Sprachen und Währungen gibt es?',
         'Neun Sprachen (Deutsch, Englisch, Französisch, Italienisch, Spanisch, Portugiesisch, Polnisch, Tschechisch '
         'und Slowakisch) und 33 Währungen, darunter Euro und Schweizer Franken.'),
    ],
    cta_h='Probieren Sie Tapkasa vor dem Fest aus',
    h_more='Weitere Anleitungen',
    f_support='Support', f_privacy='Datenschutz', f_terms='Nutzungsbedingungen', f_app='Tapkasa im Browser öffnen',
    f_langs='Sprachen', f_operator='Betreiber',
    pages=dict(
        stall=dict(
            path='de/', card='Kassen-App für den Marktstand',
            title='Kassen-App für den Marktstand: kassieren ohne Netz | Tapkasa',
            desc='Kassieren am Marktstand mit dem Handy: farbige Artikelkarten, Rückgeld wird berechnet, '
                 'Bestellungen mit Nummer auf dem zweiten Handy, Pfand. Läuft ohne Internet, ohne Anmeldung. Keine '
                 'TSE.',
            h1='Kassieren am Marktstand, mit dem Handy in der Tasche',
            eyebrow='Für iPhone, Android und Browser',
            lede='Sie tippen Ihr Angebot ein, tippen auf farbige Karten und Tapkasa rechnet: was zu zahlen ist, wie '
                 'viel Rückgeld es gibt und was heute eingenommen wurde. Ohne Anmeldung, ohne Zusatzgerät und ohne '
                 'Internet.',
            sections=[
                ('So läuft es am Stand',
                 '<p>Eine Kundin bestellt zwei Glühwein und eine Bratwurst. Sie tippen zweimal auf Glühwein, einmal '
                 'auf Bratwurst, unten steht der Betrag. Sie bekommen einen Zwanziger, tippen auf 20 und Tapkasa '
                 'zeigt das Rückgeld. Das dauert Sekunden, und niemand rechnet im Kopf, auch nicht die Aushilfe in '
                 'ihrer ersten Schicht.</p>'),
                ('Zwei Handys: Kasse und Ausgabe',
                 '<p>Wenn sich eine Schlange bildet, kassiert ein Handy und das andere zeigt die Bestellungen mit '
                 'Nummer. An der Ausgabe haken Sie ab, was fertig ist, und lassen sich neue Bestellungen vorlesen, '
                 'damit Sie mit vollen Händen nicht aufs Display schauen müssen. Zwei iPhones oder zwei '
                 'Android-Handys verbinden sich direkt und ohne Internet, iPhone und Android zusammen brauchen eine '
                 'Verbindung.</p>'),
                ('Pfand auf Tasse oder Becher',
                 '<p>Mit „+ Pfand hinzufügen“ legen Sie zwei Artikel an: Pfand und Pfandrückgabe. Die zurückgegebene '
                 'Tasse wird vom Bon abgezogen, und in der Übersicht stehen eingenommenes und zurückgegebenes Pfand '
                 'getrennt vom Umsatz.</p>'),
                ('Abends wissen Sie, was in der Kasse sein muss',
                 '<p>Die Übersicht zeigt den Gesamtumsatz, bar und Karte getrennt, und die verkauften Stückzahlen je '
                 'Artikel. Die Umsatzübersicht speichern Sie als PDF, zum Beispiel für die Buchhaltung.</p>'),
            ],
            faq=[
                ('Brauche ich eine Internetverbindung?',
                 'Nein. Verkauf, Übersichten und Datensicherung laufen direkt auf dem Handy. Internet brauchen Sie '
                 'nur zum Laden der App, für den Kauf von Tapkasa Pro und um ein iPhone mit einem Android-Gerät zu '
                 'koppeln.'),
                ('Kommt eine Aushilfe damit zurecht?',
                 'Ja. Ein Verkauf ist ein Tipp auf eine farbige Karte und die Wahl Bar oder Karte. Ein versehentlich '
                 'getippter Artikel verschwindet durch langes Drücken.'),
            ],
        ),
        xmas=dict(
            path='de/weihnachtsmarkt/', card='Kassieren auf dem Weihnachtsmarkt',
            title='Kasse für den Weihnachtsmarkt: Pfand und Rückgeld per App | Tapkasa',
            desc='Kassieren auf dem Weihnachtsmarkt mit dem Handy: Glühwein mit einem Tipp, Tassenpfand, Rückgeld '
                 'wird berechnet. Läuft ohne Netz und ohne Anmeldung, 10 Bons pro Tag kostenlos. Keine TSE-Kasse.',
            h1='Kassieren auf dem Weihnachtsmarkt: Glühwein, Punsch und Tassenpfand',
            eyebrow='Weihnachtsmarkt, Adventsmarkt, Adventsbasar',
            lede='Der Platz ist voll, das Netz bricht zusammen und vor der Bude steht eine Schlange. Tapkasa läuft '
                 'auf dem Handy auch ohne Internet, rechnet das Rückgeld aus und behält das Tassenpfand im Blick. '
                 'Eingerichtet ist es in ein paar Minuten.',
            sections=[
                ('Tassenpfand ohne Durcheinander',
                 '<p>Im Menü tippen Sie auf „+ Pfand hinzufügen“ und geben den Betrag ein, zum Beispiel 3 €. Tapkasa '
                 'legt zwei Artikel an: Pfand und Pfandrückgabe. Zum Glühwein tippen Sie das Pfand dazu, bei der '
                 'Rückgabe der Tasse tippen Sie die Pfandrückgabe und der Betrag wird abgezogen. Bringt jemand nur '
                 'die Tasse zurück, zeigt Tapkasa, was Sie auszahlen.</p>'
                 '<p>In der Übersicht stehen eingenommenes und zurückgegebenes Pfand getrennt. So wissen Sie abends, '
                 'wie viele Tassen noch unterwegs sind und wie hoch der eigentliche Umsatz war.</p>'),
                ('Wenn auf dem Markt das Netz weg ist',
                 '<p>Verkauf, Rückgeld und Umsatzübersicht laufen direkt auf dem Handy. Tapkasa meldet sich nirgends '
                 'an und prüft nichts online. Ein überlastetes Netz oder aufgebrauchtes Datenvolumen hält Sie mitten '
                 'im Andrang also nicht auf.</p>'),
                ('Schlange vor dem Glühweinstand',
                 '<p>Ein Handy kassiert, das zweite zeigt an der Ausgabe die Bestellungen mit Nummer und liest sie '
                 'vor. Der Gast bekommt eine Nummer, und niemand ruft quer durch die Bude, wer was bestellt hat. '
                 'Zwei iPhones oder zwei Android-Handys verbinden sich direkt, ohne WLAN und ohne mobile '
                 'Daten.</p>'),
                ('Tipps für kalte Tage',
                 '<ul><li>Runden Sie die Preise so, dass sich leicht herausgeben lässt: 3, 4, 5 €.</li>'
                 '<li>Legen Sie das Angebot zu Hause im Warmen an und setzen Sie die Renner nach oben.</li>'
                 '<li>Nehmen Sie eine Powerbank mit. Das Display bleibt beim Verkauf an, und in der Kälte hält der '
                 'Akku kürzer.</li>'
                 '<li>Speichern Sie vor dem ersten Markttag eine Datensicherung als Datei.</li></ul>'),
            ],
            faq=[
                ('Zählt die Pfandrückgabe zum kostenlosen Tageslimit?',
                 'Nein. Ein Bon, mit dem Sie nur Pfand zurückgeben, zählt nicht zu den 10 bezahlten Bons pro Tag.'),
                ('Reicht die kostenlose Version für den Weihnachtsmarkt?',
                 'Für einen kleinen Stand mit wenigen Verkäufen am Tag ja. Bei viel Betrieb lohnt sich Tapkasa Pro: '
                 'Neue Abonnenten testen 14 Tage kostenlos, das deckt zwei Adventswochenenden ab. Tapkasa weist '
                 'rechtzeitig darauf hin, wenn das Limit näher rückt.'),
            ],
        ),
        # Tuned 6 Dec 2026 to Google autocomplete de-DE (client=chrome): "kassen app verein" -> kassen app für vereine
        # kostenlos, kassen app für vereinsfeste; "kasse vereinsfest" -> vereinsfest kasse app, vereinsfest
        # kartenzahlung; "kasse für vereinsfest" -> kasse für vereinsfeste; "digitale kasse verein" -> digitale kasse
        # für vereine, digitales kassensystem verein; "kassen app kostenlos" -> kassen app für feste kostenlos, kassen
        # app ohne anmeldung; "bonkasse app" -> bonkasse software. Free and paid exactly as in `price` and the raffle
        # page (event pass). The two new FAQ entries only repeat what `nots`, `not_p` and `faq` already say: no prints,
        # no TSE, ask the tax adviser. Nothing about what the law requires or allows.
        club=dict(
            path='de/vereinsfest/', card='Kassieren beim Vereinsfest und Schulfest',
            title='Kassen-App für Vereinsfeste: kostenlos bis 10 Bons am Tag | Tapkasa',
            desc='Kassen-App für Vereine: Beim Vereinsfest, Schulfest oder Basar tippen Helfer die Artikel an, die App '
                 'rechnet das Rückgeld aus, der Kassenwart bekommt die Übersicht als PDF. Ohne Anmeldung, keine '
                 'TSE-Kasse.',
            h1='Kassen-App für Vereine: kassieren beim Vereinsfest und Schulfest',
            eyebrow='Vereinsfest, Schulfest, Basar, Feuerwehrfest',
            lede='An der Kasse wechseln sich Helfer ab, und am Abend will der Kassenwart wissen, was eingenommen '
                 'wurde. Tapkasa merkt sich auf dem Handy die Preise, rechnet das Rückgeld aus und zählt die '
                 'Einnahmen zusammen. Ohne Anmeldung und ohne Einweisung. Kostenlos für 10 bezahlte Bons pro Tag, '
                 'für mehr gibt es Tapkasa Pro.',
            sections=[
                ('Jeder Helfer kommt damit zurecht',
                 '<p>Die Artikel sind große farbige Karten. Niemand sucht in einer Liste oder rechnet im Kopf. Man '
                 'tippt an, was bestellt wurde, wählt Bar oder Karte und sieht bei Barzahlung das Rückgeld. Beim '
                 'Schichtwechsel wird einfach das Handy weitergegeben.</p>'),
                ('Abends eine genaue Übersicht für den Kassenwart',
                 '<p>Die Übersicht zeigt den Gesamtumsatz, bar und Karte getrennt, und was wie oft verkauft wurde. '
                 'Die Umsatzübersicht schicken Sie als PDF an den Kassenwart oder den Vorstand. Nach dem Fest '
                 'wählen Sie „Event abschließen“: Die Einnahmen wandern ins Archiv und beim nächsten Mal beginnen '
                 'Sie bei null.</p>'),
                ('Keine Anmeldung, keine Prüfung, keine Gebühren',
                 '<p>Tapkasa verlangt keine Registrierung, keine Vereinsunterlagen und keine Bankverbindung und '
                 'behält nichts von den Einnahmen ein. Das Geld liegt in Ihrer Kasse. Ohne Anmeldung bleiben die Daten auf dem '
                 'Handy, mit dem kassiert wird.</p>'),
                ('Größere Feste: Theke und Küche getrennt',
                 '<p>Beim Sommerfest oder Feuerwehrfest kann ein Handy an der Theke kassieren, während ein zweites '
                 'in der Küche die Bestellungen zeigt. Dafür genügt ein Abo Tapkasa Pro, das neue Abonnenten 14 Tage '
                 'kostenlos testen.</p>'),
            ],
            faq=[
                ('Ist die Kassen-App für Vereinsfeste kostenlos?',
                 'Für ein kleines Fest ja: 10 bezahlte Bons pro Tag sind kostenlos, auf einem Gerät und ohne '
                 'Anmeldung. Wenn Sie mehr Gäste erwarten, starten Sie vorher Tapkasa Pro; neue Abonnenten testen 14 '
                 'Tage kostenlos. Für ein einzelnes Fest gibt es auch den Event-Pass: ein einmaliger Kauf in der App, '
                 'der Pro auf diesem Gerät für 72 Stunden freischaltet.'),
                ('Muss sich der Verein registrieren?',
                 'Nein. Sie laden Tapkasa und öffnen die App. Sie müssen kein Konto anlegen, und es wird nichts geprüft.'),
                ('Ist Tapkasa eine Bonkasse? Druckt die App Bons?',
                 'Nein. Tapkasa druckt keine Bons und keine Wertmarken und stellt keine Belege aus. Statt eines '
                 'Bons mit Nummer kann ein zweites Handy an der Ausgabe die Bestellungen mit Nummer zeigen und '
                 'vorlesen (Tapkasa Pro). Die Umsatzübersicht für den Kassenwart speichern Sie als PDF; sie ist kein '
                 'Kassenbeleg und keine Rechnung.'),
                ('Hat Tapkasa eine TSE?',
                 'Nein. Tapkasa hat keine technische Sicherheitseinrichtung (TSE) und ist kein '
                 'zertifiziertes Kassensystem. Ob Sie Tapkasa bei Ihrer Veranstaltung einsetzen können, etwa als '
                 'Rechenhilfe neben einer offenen Ladenkasse, klären Sie bitte mit Ihrer Steuerberatung oder dem '
                 'Finanzamt.'),
            ],
        ),
        # Tombola from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.de.
        raffle=dict(
            path='de/tombola/', card='Tombola für Verein und Schulfest',
            title='Tombola-App für Verein und Schulfest: Losnummern und Ziehung | Tapkasa',
            desc='Tombola beim Vereinsfest, Ball oder Schulfest mit dem Handy: Lose verkaufen Sie wie jeden Artikel, '
                 'Tapkasa vergibt die Losnummern, zieht die Gewinner und behält die Gewinnausgabe im Blick.',
            h1='Tombola-App für Verein und Schulfest: Lose, Ziehung, Gewinnliste',
            eyebrow='Vereinsfest, Ball, Schulfest, Feuerwehrfest, Benefizabend',
            lede='Die Lose verkaufen Sie an derselben Kasse wie die Getränke. Tapkasa gibt jedem verkauften Los eine '
                 'Nummer, zieht die Gewinner Gewinn für Gewinn, zeigt die Nummer groß für den ganzen Saal und behält '
                 'im Blick, welche Gewinne schon abgeholt sind.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'Die Tombola in Tapkasa: verkaufte Lose, Gewinne und Ziehung'),
            sections=[
                ('Wofür die Tombola in Tapkasa da ist',
                 '<p>Beim Vereinsfest, Feuerwehrball, Schulfest oder Benefizabend läuft die Tombola immer gleich: '
                 'Spender bringen Gewinne, am Eingang oder an der Theke werden Papierlose verkauft, und später wird '
                 'gezogen. Tapkasa bringt Ordnung hinein. Die App weiß, wie viele Lose mit welchen Nummern verkauft '
                 'wurden, welche Gewinne noch gezogen werden und wer seinen Gewinn schon abgeholt hat.</p>'
                 '<p>Ein Los ist in Tapkasa ein ganz normaler Artikel. Es wird verkauft wie ein Getränk oder ein '
                 'Stück Kuchen und steht deshalb in den Einnahmen, in der Übersicht und in der Umsatzübersicht. Die '
                 'nummerierten Papierlose besorgen Sie selbst, Tapkasa druckt keine.</p>'),
                ('So läuft die Tombola mit Tapkasa',
                 '<ol><li>Tippen Sie im Menü auf Tombola und Tombola einschalten. Im Angebot erscheint der Artikel '
                 'Tombola-Los. Namen, Preis und erste Nummer ändern Sie in den Einstellungen der Tombola.</li>'
                 '<li>Gewinne eintragen: Name, Stückzahl und auf Wunsch der Spender. Mit Gewinnliste einfügen '
                 'übernehmen Sie die ganze Liste auf einmal. Eine Zeile pro Gewinn, die Stückzahl an den Anfang, der '
                 'Spender nach einem Semikolon, zum Beispiel „3x Kaffeegutschein; Café am Markt“. Den Hauptgewinn '
                 'markieren Sie mit dem Stern, er wird zuletzt gezogen.</li>'
                 '<li>Lose verkaufen. Nach dem Bezahlen zeigt Tapkasa die Nummern der verkauften Lose, etwa Nr. 1 bis '
                 '3, und Sie geben Papierlose mit denselben Nummern aus. Die Nummern laufen fortlaufend ab der ersten '
                 'Nummer, die Sie passend zu Ihrem Losblock einstellen.</li>'
                 '<li>Ziehen. Sie tippen auf Ziehen und Tapkasa zieht eine Nummer für den nächsten Gewinn. Die '
                 'Gewinne kommen in der Reihenfolge der Liste, der Hauptgewinn zum Schluss. Mit Für einen anderen '
                 'Gewinn ziehen ändern Sie die Reihenfolge. Jedes Los gewinnt höchstens einmal.</li>'
                 '<li>Meldet sich niemand, tippen Sie auf Gewinner nicht da, neu ziehen. Die Nummer bleibt als nicht '
                 'anwesend in den Ergebnissen und wird nicht noch einmal gezogen.</li>'
                 '<li>Große Nummer zeigen bringt die gezogene Nummer auf den ganzen Bildschirm, damit der Saal sie '
                 'sieht.</li>'
                 '<li>Los prüfen: Nummer eingeben, und Tapkasa sagt, ob und was das Los gewonnen hat und ob der '
                 'Gewinn schon ausgegeben ist.</li>'
                 '<li>Bei der Gewinnausgabe tippen Sie beim Gewinner auf Ausgeben. An der Gewinnliste sehen Sie, wie '
                 'viele Gewinne schon ausgegeben sind.</li>'
                 '<li>Zum Schluss teilen Sie die Gewinnliste als Text oder speichern sie als PDF zum Drucken, etwa '
                 'für den Aushang oder den Vorstand.</li></ol>'),
                ('Sofortgewinn: das Los gleich prüfen',
                 '<p>Statt einer Ziehung am Ende können Sie in den Einstellungen der Tombola Sofortgewinn wählen. '
                 'Sie geben die erste und die letzte Losnummer ein und tippen auf Gewinnnummern festlegen. Tapkasa '
                 'legt vorab für jeden Gewinn eine zufällige Gewinnnummer fest, aus dem ganzen Bereich, also auch aus '
                 'Losen, die erst noch verkauft werden. Vergibt Tapkasa die Losnummern, zeigt die App gleich nach dem '
                 'Bezahlen, ob eines der verkauften Lose gewinnt, und der Käufer holt den Gewinn sofort ab. Jedes '
                 'andere Los prüfen Sie über die Nummer.</p>'
                 '<p>Die Gewinnnummern lassen sich nur nach einer Bestätigung neu festlegen, und das ist nur vor dem '
                 'Aushang der Gewinnliste sinnvoll. Sobald Gewinner feststehen, lässt sich die Art der Tombola nicht '
                 'mehr ändern.</p>'),
                ('Vorgedruckte Losblöcke oder mehrere Kassen',
                 '<p>Losnummern vergibt nur ein Gerät, nämlich das, auf dem die Tombola läuft. Verkaufen Sie '
                 'vorgedruckte Losblöcke oder verkauft auch eine zweite Kasse Lose, schalten Sie die Vergabe in den '
                 'Einstellungen der Tombola aus. Vor der Ziehung geben Sie dann die verkauften Nummernbereiche ein, '
                 'zum Beispiel 1 bis 150 und 301 bis 342. Ohne Bereiche zieht Tapkasa ab der ersten Nummer, so viele '
                 'Lose wie auf den Bons stehen.</p>'),
                ('Was kostenlos ist',
                 '<p>Eine Tombola mit bis zu 10 Gewinnen ist kostenlos. Gezählt wird nach Stück, „3x Gutschein“ sind '
                 'also drei. Mit Tapkasa Pro oder einem laufenden Event-Pass tragen Sie so viele Gewinne ein, wie Sie '
                 'möchten. Ziehung, Losprüfung und Gewinnausgabe sperrt Tapkasa nie, die Grenze gilt nur fürs '
                 'Eintragen von Gewinnen.</p>'
                 '<p>Der Losverkauf ist ein normaler Bezahlvorgang und zählt in der kostenlosen Version zu den 10 '
                 'bezahlten Bons pro Tag. Ein Bon kann beliebig viele Lose enthalten. Für einen ganzen Abend '
                 'Losverkauf passt deshalb meist Tapkasa Pro, oder der Event-Pass: ein einmaliger Kauf in der App, '
                 'der Pro auf diesem Gerät für 72 Stunden freischaltet.</p>'),
                ('Was die Tombola in Tapkasa nicht macht',
                 '<ul><li>Losnummern vergibt nur ein Gerät. Ein zweites Gerät verkauft Lose, nummeriert sie aber '
                 'nicht. Der Tombola-Bildschirm weist darauf hin.</li>'
                 '<li>Die Tombola ist nur auf diesem Gerät gespeichert. Sie wird nicht synchronisiert und nicht auf '
                 'ein gekoppeltes Handy übertragen, ist aber Teil der Datensicherung.</li>'
                 '<li>Tapkasa hilft bei einer Tombola mit Papierlosen vor Ort. Die App verkauft keine Lose online, '
                 'druckt keine Lose, ist weder Veranstalter Ihrer Tombola noch Lotterieanbieter und zahlt nichts '
                 'aus. Gezogen wird um die Gewinne, die der Veranstalter vor Ort ausgibt.</li>'
                 '<li>Die Regeln für Tombolas unterscheiden sich je nach Land und Gemeinde. Für eine eventuelle '
                 'Anzeige oder Genehmigung ist der Veranstalter verantwortlich.</li></ul>'),
            ],
            faq=[
                ('Ab welcher Version hat Tapkasa die Tombola?',
                 '%AVAIL% Sie ist zunächst ausgeschaltet und wird im Menü eingeschaltet.'),
                ('Ist die Ziehung fair?',
                 'Tapkasa zieht mit dem kryptografischen Zufallszahlengenerator des Geräts, ohne einzelne Nummern '
                 'zu bevorzugen. Gezogen wird aus allen verkauften Losen, die noch nicht gewonnen haben oder '
                 'ausgeschieden sind. Jedes Los gewinnt höchstens einmal, und das Los eines abwesenden Gewinners wird '
                 'nicht erneut gezogen.'),
                ('Was, wenn ein Losverkauf rückgängig gemacht werden muss?',
                 'Öffnen Sie einen Bon mit Losen zum Bearbeiten oder löschen ihn, gehen die Nummern des letzten '
                 'Verkaufs zurück und werden wieder vergeben. Nummern aus einem früheren Verkauf werden ungültig und '
                 'fallen aus der Ziehung.'),
                ('Endet die Tombola mit dem Abschluss des Events?',
                 'Nein. Der Abschluss beendet die Tombola nicht; Losnummern, Gewinne und Gewinner bleiben. Wenn alles '
                 'erledigt ist, tippen Sie auf Tombola beenden. Tapkasa listet noch nicht gezogene oder nicht '
                 'ausgegebene Gewinne auf und löscht nach Ihrer Bestätigung die Tombola und den Los-Artikel. Bons '
                 'und Einnahmen bleiben.'),
                ('Brauchen wir eine Genehmigung für die Tombola?',
                 'Das beurteilt Tapkasa nicht. Die Regeln für Tombolas unterscheiden sich je nach Land und Gemeinde, '
                 'und für eine eventuelle Anzeige oder Genehmigung ist der Veranstalter verantwortlich. Fragen Sie '
                 'rechtzeitig bei Ihrer Gemeinde nach.'),
            ],
        ),
    ),
)

# Seite des Tombola-Los-Generators (tapkasa/raffle-tickets.js). Wörter nach den Google-Vorschlägen vom 7. 12. 2026,
# siehe RAFFLE-KEYWORDS.md. Aufbau wie in texts_en.py.
T['tickets'] = dict(
    path='de/tombola-lose-drucken/', card='Tombola-Lose drucken',
    title='Tombola-Lose drucken: kostenlose Vorlage mit Nummern als PDF | Tapkasa',
    desc='Tombola-Lose kostenlos selber drucken: Fest eintragen, Losnummern wählen, nummerierte Lose mit Abriss '
         'drucken oder als PDF speichern. Auch Lose mit Nieten. A4 und Letter, im Browser.',
    h1='Tombola-Lose selber drucken: nummeriert, mit Abriss, auch mit Nieten',
    lede='Tragen Sie den Namen Ihrer Tombola ein, wählen Sie die erste und die letzte Losnummer und drucken Sie. Jedes '
         'Los bekommt seine eigene Nummer, der Abriss wiederholt sie für die Ziehung. Kostenlos, ohne Anmeldung, und '
         'nichts verlässt Ihren Browser.',
    rules='Prüfen Sie vor dem Losverkauf die örtlichen Regeln für Tombolas.',
    form=dict(
        g_text='Text auf dem Los', ev='Fest oder Name der Tombola', org='Veranstalter (optional)',
        when='Datum und Ort (optional)', price='Lospreis (optional)', g_no='Losnummern',
        **{'from': 'Erste Nummer'}, to='Letzte Nummer', prefix='Präfix oder Serienbuchstabe (optional)',
        pad='Alle Nummern gleich lang (001, 002, 003)', g_layout='Aufteilung', layout='Lose pro Seite',
        layouts={5: '5 große Lose pro Seite', 10: '10 Lose pro Seite', 20: '20 kleine Lose pro Seite'},
        stub='Abriss mit derselben Nummer', lines='Zeilen für Name und Telefon auf dem Abriss',
        blanks='Nieten (Lose ohne Gewinn)',
        blanks_help='Für Tombolas, bei denen jedes Los gewinnt oder eine Niete ist: Die Nummern oben sind die '
                    'Gewinnlose, die Nieten werden danach gedruckt. Für eine normale Ziehung 0 lassen.',
        print='Drucken oder als PDF speichern', reset='Zurück zum Beispiel',
        noscript='Der Generator braucht JavaScript. Schalten Sie es ein, um Ihre Lose zu erstellen.',
        preview='Vorschau der ersten Seite',
        preview_note='Passt auf A4 und US Letter. Im Druckdialog die Skalierung auf 100 % lassen.'),
    ex=dict(ev='Tombola beim Sommerfest', org='Förderverein der Grundschule', when='12. Juni 2027, Schulhof',
            price='1 Los 1 €'),
    ui=dict(no='Nr.', name='Name', phone='Telefon', blank='Niete', status='Lose: {n} · Seiten: {p}',
            err_num='Bitte ganze Zahlen von 0 bis 999999 eingeben.',
            err_range='Die letzte Nummer darf nicht kleiner sein als die erste.',
            err_cap='Höchstens 2.000 Lose auf einmal, Nieten mitgezählt. Drucken Sie den Rest in einem zweiten '
                    'Durchgang, etwa ab 2001.'),
    sections=[
        ('So drucken und schneiden Sie die Lose',
         '<ul><li>Klicken Sie auf Drucken oder als PDF speichern. Der Browser druckt auf das Papier, das im '
         'Druckdialog eingestellt ist, A4 oder US Letter. Lassen Sie die Skalierung auf 100 % und schalten Sie '
         'An Seite anpassen aus.</li>'
         '<li>Für eine Datei wählen Sie als Drucker Als PDF speichern. Die können Sie später drucken oder in den '
         'Copyshop geben.</li>'
         '<li>Schneiden Sie entlang der gestrichelten Linien. Die gepunktete Linie trennt den Abriss: Vor dem Fest '
         'ein paarmal hin und her falzen, dann reißt er sauber ab.</li>'
         '<li>Dickeres Papier (120 bis 160 g/m²) liegt besser in der Hand, und eine eigene Papierfarbe pro Abend '
         'oder Lospreis verhindert Verwechslungen.</li>'
         '<li>Mehr als 2.000 Lose? Drucken Sie in Durchgängen: 1 bis 2000, dann 2001 bis 4000.</li></ul>'),
        ('Tombola-Lose mit Nieten',
         '<p>Bei vielen Tombolas gibt es keine Ziehung: Wer ein Los öffnet, sieht sofort, ob es gewinnt. Dafür '
         'tragen Sie die Gewinnlose als Nummernbereich ein, zum Beispiel 1 bis 60 für 60 Gewinne, und die Zahl der '
         'Nieten, zum Beispiel 440. Die Nieten tragen den Namen Ihres Festes und statt einer Nummer das Wort '
         '„Niete“, einen Abriss haben sie nicht. Schneiden und falten Sie alle Lose und mischen Sie sie gut in '
         'einer Kiste oder Lostrommel.</p>'),
    ],
    app=('Gedruckte Lose und die Tombola in Tapkasa',
         '<p>Tapkasa ist unsere Kassen-App für Stände, Schulfeste und Vereinsfeste. Sie kann auch Tombola: Sie '
         'verkaufen Lose an der Kasse wie jeden anderen Artikel, Tapkasa zieht die Gewinnnummern Gewinn für Gewinn '
         'und behält im Blick, welche Gewinne schon abgeholt sind. Lose druckt Tapkasa nicht, die auf Papier kommen '
         'von dieser Seite.</p>'
         '<p>Verkauf an einer Kasse: Stellen Sie in den Einstellungen der Tombola die erste Nummer auf die erste '
         'Nummer Ihrer gedruckten Lose. Nach jedem Bezahlen zeigt Tapkasa die Nummern der verkauften Lose, und Sie '
         'geben die Lose mit denselben Nummern aus. Vorverkauf oder mehrere Kassen: Schalten Sie die Vergabe in den '
         'Einstellungen der Tombola aus und geben Sie vor der Ziehung die verkauften Nummernbereiche ein, zum '
         'Beispiel 1 bis 150 und 301 bis 342. Lassen Sie das Präfix leer, wenn die Lose genau die Nummern tragen '
         'sollen, mit denen Tapkasa arbeitet.</p>'
         '<p>%AVAIL% <a href="%RAFFLE%">So funktioniert die Tombola in Tapkasa</a></p>'),
    faq=[
        ('Ist der Generator für Tombola-Lose kostenlos?',
         'Ja. Ohne Anmeldung und ohne Wasserzeichen. Die Lose entstehen in Ihrem Browser, hochgeladen wird nichts. '
         'Das Formular merkt sich nur dieser Browser, so können Sie später weitere Lose nachdrucken.'),
        ('Wie speichere ich die Tombola-Lose als PDF?',
         'Klicken Sie auf Drucken oder als PDF speichern und wählen Sie im Druckdialog als Drucker Als PDF speichern '
         '(unter Windows geht auch Microsoft Print to PDF).'),
        ('Passen die Lose auf A4 und US Letter?',
         'Ja. Jede Seite mit Losen misst 186 × 250 mm und passt damit auf A4 und auf das amerikanische Letter. Wählen '
         'Sie das Papier im Druckdialog und lassen Sie die Skalierung auf 100 %. Kein Los wird auf zwei Seiten '
         'geteilt.'),
        ('Wie viele Lose kann ich auf einmal drucken?',
         'Bis zu 2.000 Lose pro Durchgang, Nummern bis 999999. Für eine größere Tombola beginnen Sie den nächsten '
         'Durchgang mit der nächsten Nummer. Mit 20 kleinen Losen pro Seite brauchen die Lose 1 bis 1000 genau 50 '
         'Seiten.'),
        ('Kann der Käufer seinen Namen auf den Abriss schreiben?',
         'Ja. Schalten Sie die Zeilen für Name und Telefon ein, dann hat der Abriss zwei Zeilen zum Ausfüllen. '
         'Sammeln Sie die Abrisse in einer Kiste, dann wissen Sie, wen Sie anrufen, wenn ein Gewinner schon gegangen '
         'ist.'),
    ],
)
