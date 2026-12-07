# Italian texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8).
# No prices, Tapkasa is not a "registratore telematico" and issues no fiscal documents. No long dashes.

T = dict(
    html_lang='it', hreflang='it', og_locale='it_IT', name='Italiano', currency='EUR',
    gp_badge='badge-googleplay-en.png', as_alt='Scarica su App Store', gp_alt='Disponibile su Google Play',
    brand_sub='La cassa in tasca', menu='Lingua',
    try_btn='Prova nel browser',
    qr_alt="Codice QR per scaricare l'app Tapkasa",
    qr_text='Inquadra il codice con la fotocamera del telefono per scaricare Tapkasa.',
    note='Gratis fino a 10 conti pagati al giorno. Senza registrazione.',
    sticky='La cassa in tasca',
    ld_desc='Una cassa semplice sul telefono per bancarelle, mercatini di Natale, sagre e feste della scuola. '
            'Calcola il resto, mette in coda gli ordini, gestisce le cauzioni e funziona senza internet e '
            'senza account.',
    offer="Gratis fino a 10 conti pagati al giorno. Tapkasa Pro è un abbonamento nell'app (mensile o annuale).",
    h_how='Come funziona',
    how=[
        ('Inserisci il menu', 'Ogni articolo ha un nome, un prezzo e un colore. Bastano pochi minuti a casa, oppure '
                              'parti dal menu di esempio.'),
        ('Tocca le schede', 'Un tocco aggiunge un pezzo, una pressione lunga lo toglie. In basso vedi sempre quanto '
                            'deve pagare il cliente.'),
        ('Contanti o carta', 'Con i contanti Tapkasa calcola il resto. La carta la incassi sul tuo POS e in Tapkasa '
                             'segni soltanto il pagamento.'),
    ],
    h_feat='Cosa fa Tapkasa',
    feats=[
        ('Il resto senza fare i conti', 'Tocchi la banconota che hai ricevuto e vedi quanto restituire.'),
        ('Coda degli ordini con i numeri', 'Ogni conto pagato riceve un numero e resta in coda finché non lo segni '
                                           'come consegnato.'),
        ('Cassa e banco su due telefoni', 'Il secondo dispositivo mostra gli ordini e può leggerli ad alta voce. Il '
                                          'collegamento fa parte di Tapkasa Pro.'),
        ('Funziona senza rete', 'Tutto gira sul telefono. Due iPhone o due telefoni Android si collegano anche senza '
                                'internet.'),
        ('Cauzioni', 'La cauzione per la tazza o il bicchiere e il suo reso sono articoli separati, distinti dalle '
                     'vendite nel riepilogo.'),
        ('I dati restano tuoi', 'Non serve un account. Salvi una copia di backup in un file, dove vuoi, oppure '
                                'accedi e i tuoi dispositivi si sincronizzano da soli.'),
    ],
    h_shots="Com'è fatta Tapkasa",
    shot_alts=['Schermata di vendita di Tapkasa: schede colorate degli articoli con i prezzi e il totale da pagare',
               'Coda degli ordini con i numeri sul secondo telefono',
               'Calcolo del resto e, dietro, il riepilogo delle vendite della giornata'],
    h_not='Cosa Tapkasa non è',
    nots=[
        "Non è un registratore telematico né un software fiscale certificato e non invia nulla all'Agenzia delle "
        'Entrate. Il riepilogo delle vendite non è uno scontrino, un documento commerciale o una fattura.',
        'Non gestisce i pagamenti con carta. La carta la incassi sul tuo POS, Tapkasa annota solo la vendita.',
        'Non stampa scontrini né buoni.',
    ],
    not_p="È adatta dove non c'è l'obbligo di memorizzazione telematica dei corrispettivi, oppure come aiuto accanto "
          'al registratore. Verifica i tuoi obblighi con il commercialista.',
    h_price='Quanto costa',
    price=[
        'Gratis: tutto il menu, i riepiloghi, le cauzioni e il backup dei dati su un dispositivo, con 10 conti '
        'pagati al giorno. Un conto che contiene solo il reso di una cauzione non rientra nel limite.',
        "Tapkasa Pro: conti illimitati e collegamento tra cassa e banco. È un abbonamento mensile o annuale tramite "
        "App Store o Google Play, con 14 giorni di prova gratuita per i nuovi abbonati. Il prezzo nella tua valuta "
        "lo vedi nell'app prima dell'acquisto e puoi disdire quando vuoi dalle impostazioni dello store.",
        'Per una bancarella basta un abbonamento: il secondo telefono si collega gratis al dispositivo con Tapkasa '
        'Pro.',
    ],
    h_faq='Domande frequenti',
    faq=[
        ('Tapkasa è gratis?',
         "Sì, fino a 10 conti pagati al giorno su un dispositivo. I conti illimitati e il collegamento di due "
         "dispositivi richiedono l'abbonamento Tapkasa Pro, che i nuovi abbonati possono provare gratis per 14 "
         "giorni."),
        ('È un registratore di cassa fiscale?',
         'No. Tapkasa conta e registra le vendite, ma non è un registratore telematico, non invia dati al fisco e '
         'non emette scontrini né fatture.'),
        ('Dove sono i miei dati?',
         "Sul tuo dispositivo. Tapkasa funziona senza account: puoi salvare un backup in un file e caricarlo su un "
         "telefono nuovo. Se accedi, ed è facoltativo, i dati vengono conservati anche sui nostri server nell'UE, "
         "così i tuoi dispositivi restano sincronizzati."),
        ('In quali lingue e valute funziona?',
         'In nove lingue (italiano, inglese, tedesco, francese, spagnolo, portoghese, polacco, ceco e slovacco) e in '
         '33 valute, tra cui euro e franco svizzero.'),
    ],
    cta_h="Prova Tapkasa prima dell'evento",
    h_more='Altre guide',
    f_support='Assistenza', f_privacy='Privacy', f_terms="Condizioni d'uso", f_app='Apri Tapkasa nel browser',
    f_langs='Lingue', f_operator='Gestore',
    pages=dict(
        stall=dict(
            path='it/', card='Cassa per bancarella',
            title='Cassa per bancarella sul telefono, anche senza rete | Tapkasa',
            desc='Una cassa semplice per la tua bancarella, sul telefono: schede colorate degli articoli, resto '
                 'calcolato, ordini numerati su un secondo telefono, cauzioni. Funziona senza internet.',
            h1='La cassa della bancarella che sta in tasca',
            eyebrow='Per iPhone, Android e browser',
            lede='Inserisci il menu, tocchi le schede colorate e Tapkasa fa i conti: quanto incassare, quanto resto '
                 'dare e quanto hai venduto oggi. Senza registrazione, senza altri apparecchi e senza internet.',
            sections=[
                ('Come va al banco',
                 '<p>Un cliente chiede due vin brulé e una crêpe. Tocchi due volte il vin brulé, una volta la crêpe '
                 'e in basso compare il totale. Ti dà una banconota da 20, tocchi 20 e Tapkasa mostra il resto. '
                 'Bastano pochi secondi e nessuno fa i conti a mente, nemmeno chi è al banco per la prima '
                 'volta.</p>'),
                ('Due telefoni: cassa e banco',
                 '<p>Quando si forma la fila, un telefono incassa e l’altro mostra gli ordini con il numero. Al '
                 'banco spunti quello che è pronto e puoi farti leggere i nuovi ordini ad alta voce, senza guardare '
                 'lo schermo con le mani occupate. Due iPhone o due telefoni Android si collegano direttamente, '
                 'senza internet. Un iPhone con un Android ha bisogno della connessione.</p>'),
                ('La cauzione per tazza o bicchiere',
                 '<p>Il pulsante «+ Aggiungere cauzione» crea due articoli: Cauzione e Reso cauzione. La tazza '
                 'restituita viene sottratta dal conto e nel riepilogo le cauzioni incassate e rese compaiono a '
                 'parte, senza mescolarsi alle vendite.</p>'),
                ('La sera sai quanto hai incassato',
                 '<p>Il riepilogo mostra il totale delle vendite, contanti e carta separati e i pezzi venduti per '
                 'articolo. Puoi salvare il riepilogo in PDF, per esempio per il commercialista.</p>'),
            ],
            faq=[
                ('Serve la connessione a internet?',
                 "No. Vendita, riepiloghi e backup funzionano sul telefono. Internet serve solo per scaricare l'app, "
                 'acquistare Tapkasa Pro e collegare un iPhone con un Android.'),
                ('Può usarla un aiutante o un volontario?',
                 'Sì. Una vendita è un tocco su una scheda colorata e la scelta Contanti o Carta. Un articolo '
                 'aggiunto per errore si toglie con una pressione lunga.'),
            ],
        ),
        xmas=dict(
            path='it/mercatino-di-natale/', card='Cassa per mercatino di Natale',
            title='Cassa per mercatino di Natale: cauzione tazza e resto | Tapkasa',
            desc='Una cassa sul telefono per il mercatino di Natale: vin brulé con un tocco, cauzione della tazza, '
                 'resto calcolato. Funziona senza rete e senza registrazione, 10 conti al giorno gratis.',
            h1='Una cassa per il mercatino di Natale: vin brulé, dolci e cauzione della tazza',
            eyebrow="Mercatini di Natale e dell'Avvento",
            lede='La piazza è piena, la rete non regge e davanti alla casetta c’è la fila. Tapkasa funziona sul '
                 'telefono anche senza internet, calcola il resto e tiene il conto delle cauzioni delle tazze. Si '
                 'prepara in pochi minuti.',
            sections=[
                ('La cauzione della tazza senza confusione',
                 '<p>Nel Menu tocca «+ Aggiungere cauzione» e inserisci l’importo, per esempio 2 €. Tapkasa crea due '
                 'articoli: Cauzione e Reso cauzione. Con il vin brulé aggiungi la cauzione, quando torna la tazza '
                 'tocchi il reso e l’importo viene sottratto dal conto. Se il cliente riporta soltanto la tazza, '
                 'Tapkasa mostra quanto restituirgli.</p>'
                 '<p>Nel riepilogo le cauzioni incassate e rese sono separate. La sera sai quante tazze sono ancora '
                 'in giro e qual è il vero incasso.</p>'),
                ('Quando in piazza cade la rete',
                 '<p>Vendita, resto e riepilogo girano direttamente sul telefono. Tapkasa non fa nessun accesso e '
                 'non controlla nulla online: una rete sovraccarica o i giga finiti non ti fermano nel momento di '
                 'punta.</p>'),
                ('La fila per il vin brulé',
                 '<p>Un telefono incassa, il secondo al banco mostra gli ordini con il numero e li legge ad alta '
                 'voce. Il cliente riceve un numero e nessuno deve gridare da una parte all’altra della casetta. '
                 'Due iPhone o due telefoni Android si collegano direttamente, senza Wi-Fi e senza dati.</p>'),
                ('Consigli per il freddo',
                 '<ul><li>Arrotonda i prezzi per dare il resto facilmente: 3, 4, 5 €.</li>'
                 '<li>Prepara il menu a casa, al caldo, e metti in alto gli articoli più venduti.</li>'
                 '<li>Porta un power bank. Lo schermo resta acceso durante la vendita e con il freddo la batteria '
                 'dura meno.</li>'
                 '<li>Salva un backup in un file prima del primo giorno di mercatino.</li></ul>'),
            ],
            faq=[
                ('Il reso della cauzione conta nel limite gratuito giornaliero?',
                 'No. Un conto che contiene solo il reso di una cauzione non rientra nei 10 conti pagati al '
                 'giorno.'),
                ('La versione gratuita basta per un mercatino di Natale?',
                 "Per una piccola bancarella con poche vendite al giorno, sì. Per un mercatino affollato conviene "
                 "Tapkasa Pro: i nuovi abbonati hanno 14 giorni gratis, cioè due fine settimana dell'Avvento. "
                 'Tapkasa avvisa in anticipo quando il limite si avvicina.'),
            ],
        ),
        club=dict(
            path='it/festa-della-scuola/', card='Cassa per festa della scuola e sagra',
            title='Cassa per festa della scuola, sagra e associazione | Tapkasa',
            desc="Una cassa sul telefono per la festa della scuola, la sagra o l'evento dell'associazione: i "
                 'volontari toccano gli articoli, il resto è calcolato, il tesoriere riceve il totale in PDF.',
            h1="Una cassa per la festa della scuola, la sagra e l'associazione",
            eyebrow='Feste della scuola, sagre, pro loco, oratori',
            lede='Alla cassa si alternano i volontari e la sera il tesoriere vuole sapere quanto è entrato. Tapkasa '
                 'ricorda i prezzi, calcola il resto e somma l’incasso su un telefono. Senza registrazione e senza '
                 'formazione.',
            sections=[
                ('La sa usare ogni volontario',
                 '<p>Gli articoli sono grandi schede colorate: nessuno cerca in un elenco o fa i conti a mente. Si '
                 'tocca quello che chiede il cliente, si sceglie Contanti o Carta e con i contanti lo schermo '
                 'mostra il resto. Per il cambio turno basta passare il telefono.</p>'),
                ('La sera un totale preciso per il tesoriere',
                 '<p>Il riepilogo mostra il totale delle vendite, contanti e carta separati e quanti pezzi sono '
                 'stati venduti. Invialo in PDF al tesoriere o al direttivo. Dopo la festa scegli «Chiudere '
                 'l’evento»: l’incasso va in archivio e la volta dopo riparti da zero.</p>'),
                ('Niente registrazione, niente verifiche, niente commissioni',
                 '<p>Tapkasa non chiede registrazione, codice fiscale dell’associazione o conto bancario e non '
                 'trattiene nulla dall’incasso. I soldi vanno nella vostra cassetta. Senza accedere, i dati restano sul telefono '
                 'usato alla cassa.</p>'),
                ('Eventi più grandi: bar e cucina separati',
                 '<p>A una sagra o a una festa di paese un telefono può incassare al bar mentre un altro mostra gli '
                 'ordini in cucina. Basta un solo abbonamento Tapkasa Pro, con 14 giorni di prova gratuita per i '
                 'nuovi abbonati.</p>'),
            ],
            faq=[
                ('La versione gratuita basta per la festa della scuola?',
                 'Per una festa piccola, sì: 10 conti pagati al giorno sono gratis. Se aspettate più persone, '
                 'attivate prima Tapkasa Pro; i nuovi abbonati hanno 14 giorni di prova gratuita.'),
                ("L'associazione deve registrarsi?",
                 'No. Si scarica Tapkasa e si apre. Non serve creare un account e non viene verificato nulla.'),
            ],
        ),
        # Lotteria (raffle) from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.it. Not
        # "tombola": in Italian that is the bingo-like family game, the app itself says "Lotteria".
        raffle=dict(
            path='it/lotteria-di-beneficenza/', card='Lotteria per feste e associazioni',
            title='Lotteria di beneficenza sul telefono: biglietti numerati ed estrazione | Tapkasa',
            desc="Lotteria di beneficenza alla festa della scuola, alla sagra o all'evento dell'associazione: i "
                 "biglietti si vendono come un articolo, Tapkasa li numera, estrae i vincitori e segue la consegna dei "
                 "premi.",
            h1='Lotteria di beneficenza sul telefono: biglietti, estrazione ed elenco dei vincitori',
            eyebrow='Feste della scuola, sagre, oratori, serate di beneficenza',
            lede='I biglietti si vendono alla stessa cassa del bar. Tapkasa dà un numero a ogni biglietto venduto, '
                 'estrae i vincitori premio per premio, mostra il numero in grande per tutta la sala e tiene traccia '
                 'dei premi già consegnati.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'La lotteria in Tapkasa: biglietti venduti, premi ed estrazione'),
            sections=[
                ('A cosa serve la lotteria in Tapkasa',
                 "<p>Alla festa della scuola, alla sagra, in oratorio o a una serata di beneficenza la lotteria va "
                 "sempre allo stesso modo: i donatori portano i premi, all'ingresso o al bar si vendono i biglietti "
                 "di carta e più tardi si fa l'estrazione. Tapkasa ci mette ordine. Sa quanti biglietti sono stati "
                 "venduti e con quali numeri, quali premi restano da estrarre e chi ha già ritirato il suo.</p>"
                 "<p>In Tapkasa il biglietto è un normale articolo del menu. Si vende come una bibita o una fetta di "
                 "torta, quindi compare nell'incasso, nel riepilogo e nel resoconto delle vendite. I biglietti di "
                 "carta numerati li procurate voi: Tapkasa non li stampa.</p>"),
                ("Com'è una lotteria con Tapkasa, passo per passo",
                 "<ol><li>Nel Menu tocca Lotteria e poi Attivare la lotteria. Nel menu compare l'articolo Biglietto "
                 "della lotteria. Nome, prezzo del biglietto e primo numero si cambiano nelle Impostazioni della "
                 "lotteria.</li>"
                 "<li>Inserisci i premi: nome, quantità e, se vuoi, il donatore. Con Incollare elenco premi entra "
                 "tutta la lista in una volta. Un premio per riga, la quantità all'inizio e il donatore dopo un punto "
                 "e virgola, per esempio «3x Buono caffè; Bar Centrale». La stella indica il primo premio, estratto "
                 "per ultimo.</li>"
                 "<li>Vendi i biglietti. Dopo il pagamento Tapkasa mostra i numeri dei biglietti venduti, per esempio "
                 "n. 1 a 3, e consegni i biglietti di carta con gli stessi numeri. I numeri vanno in ordine dal primo "
                 "numero, che imposti in base al tuo blocchetto.</li>"
                 "<li>Estrai. Tocchi Estrarre e Tapkasa estrae un numero per il premio successivo. I premi seguono "
                 "l'ordine dell'elenco con il primo premio alla fine, e con Estrarre un altro premio puoi cambiare "
                 "l'ordine. Ogni biglietto vince al massimo una volta.</li>"
                 "<li>Se il vincitore non si presenta, tocca Vincitore assente, estrarre di nuovo. Il numero resta "
                 "nei risultati come assente e non viene più estratto.</li>"
                 "<li>Mostrare il numero in grande porta il numero estratto a tutto schermo, così lo vede tutta la "
                 "sala.</li>"
                 "<li>Controllare un biglietto: scrivi il numero e Tapkasa dice se ha vinto, che cosa ha vinto e se "
                 "il premio è già stato consegnato.</li>"
                 "<li>Alla consegna dei premi tocchi Consegnare accanto al vincitore. L'elenco dei vincitori mostra "
                 "quanti premi sono già stati consegnati.</li>"
                 "<li>Alla fine condividi l'elenco dei vincitori come testo o salvalo come PDF da stampare, per la "
                 "bacheca o per il direttivo.</li></ol>"),
                ('Vincita immediata: il biglietto si controlla subito',
                 "<p>Invece dell'estrazione a fine serata puoi scegliere Vincita immediata nelle Impostazioni della "
                 "lotteria. Inserisci il primo e l'ultimo numero e tocchi Stabilire i numeri vincenti. Tapkasa "
                 "sorteggia in anticipo un numero vincente per ogni premio, su tutto l'intervallo, compresi i "
                 "biglietti non ancora venduti. Quando è Tapkasa a numerare i biglietti, subito dopo il pagamento "
                 "mostra se uno dei biglietti venduti vince, e chi compra ritira subito il premio. Ogni altro "
                 "biglietto si controlla dal numero.</p>"
                 "<p>I numeri vincenti si possono stabilire di nuovo solo dopo una conferma, e ha senso solo prima di "
                 "pubblicare l'elenco dei vincitori. Una volta stabiliti i vincitori, il tipo di lotteria non si può "
                 "più cambiare.</p>"),
                ('Blocchetti prestampati o più casse',
                 "<p>I numeri li assegna un solo dispositivo: quello su cui gira la lotteria. Se vendete blocchetti "
                 "prestampati, o se anche una seconda cassa vende biglietti, disattivate la numerazione nelle "
                 "Impostazioni della lotteria. Prima dell'estrazione inserite gli intervalli venduti, per esempio da "
                 "1 a 150 e da 301 a 342. Senza intervalli Tapkasa estrae dal primo numero in poi, in base ai "
                 "biglietti presenti nei conti.</p>"),
                ('Cosa è gratis',
                 "<p>Una lotteria con al massimo 10 premi è gratis. I premi si contano a pezzi, quindi «3x Buono» "
                 "sono tre. Con Tapkasa Pro o con un pass evento attivo aggiungi tutti i premi che vuoi. Tapkasa non "
                 "blocca mai l'estrazione, il controllo dei biglietti o la consegna dei premi: il limite riguarda "
                 "solo l'aggiunta di premi.</p>"
                 "<p>La vendita dei biglietti è un normale pagamento, quindi nella versione gratuita conta nei 10 "
                 "conti pagati al giorno. Un conto può contenere quanti biglietti vuoi. Per una serata intera di "
                 "vendita di solito conviene Tapkasa Pro, oppure il pass evento: un acquisto singolo nell'app che "
                 "sblocca Pro su questo dispositivo per 72 ore.</p>"),
                ('Cosa la lotteria di Tapkasa non fa',
                 "<ul><li>I numeri li assegna un solo dispositivo. Un secondo dispositivo vende i biglietti ma non li "
                 "numera, e la schermata della lotteria lo ricorda.</li>"
                 "<li>La lotteria è salvata solo su questo dispositivo. Non si sincronizza e non passa a un telefono "
                 "abbinato, ma fa parte del backup dei dati.</li>"
                 "<li>È un aiuto per lotterie con biglietti di carta sul posto. Tapkasa non vende biglietti online, "
                 "non li stampa, non è l'organizzatore della vostra lotteria né un gestore di lotterie e non paga "
                 "nulla. Si estraggono i premi che l'organizzatore consegna sul posto.</li>"
                 "<li>Le regole per le lotterie cambiano a seconda del paese e del comune. Eventuali comunicazioni o "
                 "autorizzazioni spettano all'organizzatore.</li></ul>"),
            ],
            faq=[
                ('Da quale versione Tapkasa ha la lotteria?',
                 "%AVAIL% All'inizio è disattivata e si attiva dal Menu."),
                ("L'estrazione è equa?",
                 "Tapkasa estrae con il generatore crittografico di numeri casuali del dispositivo, senza favorire "
                 "alcun numero. Estrae fra tutti i biglietti venduti che non hanno ancora vinto e non sono stati "
                 "esclusi. Ogni biglietto vince al massimo una volta e il biglietto di un vincitore assente non viene "
                 "estratto di nuovo."),
                ('E se una vendita di biglietti va annullata?',
                 "Se riapri per modificarlo o elimini un conto con dei biglietti, i numeri dell'ultima vendita "
                 "tornano disponibili e vengono riassegnati. I numeri di una vendita precedente vengono annullati ed "
                 "escono dall'estrazione."),
                ("La lotteria finisce con la chiusura dell'evento?",
                 "No. La chiusura non termina la lotteria; numeri, premi e vincitori restano. Per terminarla davvero, "
                 "toccate Chiudere la lotteria. Tapkasa elenca i premi non ancora estratti o non consegnati e, dopo "
                 "la conferma, elimina la lotteria e l'articolo del biglietto dal menu. Conti e incasso restano."),
                ('Serve un permesso per la lotteria?',
                 "Tapkasa non lo valuta. Le regole per le lotterie cambiano a seconda del paese e del comune, ed "
                 "eventuali comunicazioni o autorizzazioni spettano all'organizzatore. Informatevi per tempo presso "
                 "il vostro comune."),
            ],
        ),
    ),
)

# Pagina del generatore di biglietti della lotteria (tapkasa/raffle-tickets.js). Parole secondo i suggerimenti di
# Google del 7 dicembre 2026, vedi RAFFLE-KEYWORDS.md. Stessa struttura di texts_en.py.
T['tickets'] = dict(
    path='it/biglietti-lotteria-da-stampare/', card='Biglietti della lotteria da stampare',
    title='Biglietti lotteria da stampare gratis: numerati, con matrice, PDF | Tapkasa',
    desc='Biglietti della lotteria gratis: scrivi il nome della festa, scegli i numeri e stampa biglietti numerati '
         'con matrice, oppure salvali in PDF. A4 o Letter, nel browser.',
    h1='Biglietti della lotteria da stampare: numerati e con matrice',
    lede="Scrivi il nome della lotteria, scegli il primo e l'ultimo numero e stampa. Ogni biglietto ha il suo numero "
         "e la matrice lo ripete per l'estrazione. Gratis, senza registrazione, e niente esce dal tuo browser.",
    rules='Prima di vendere i biglietti verifica le regole locali sulle lotterie.',
    form=dict(
        g_text='Testo del biglietto', ev='Nome della festa o della lotteria', org='Organizzatore (facoltativo)',
        when='Data e luogo (facoltativo)', price='Prezzo del biglietto (facoltativo)', g_no='Numeri',
        **{'from': 'Primo numero'}, to='Ultimo numero', prefix='Prefisso o lettera di serie (facoltativo)',
        pad='Tutti i numeri della stessa lunghezza (001, 002, 003)', g_layout='Impaginazione',
        layout='Biglietti per pagina',
        layouts={5: '5 biglietti grandi per pagina', 10: '10 biglietti per pagina',
                 20: '20 biglietti piccoli per pagina'},
        stub='Matrice staccabile con lo stesso numero', lines='Righe per nome e telefono sulla matrice',
        blanks='Biglietti non vincenti',
        blanks_help="Per lotterie in cui ogni biglietto vince oppure no: i numeri sopra sono i biglietti vincenti, "
                    "quelli non vincenti si stampano dopo. Per un'estrazione normale lascia 0.",
        print='Stampa o salva in PDF', reset="Torna all'esempio",
        noscript='Il generatore ha bisogno di JavaScript. Attivalo per creare i biglietti.',
        preview='Anteprima della prima pagina',
        preview_note='Va bene per A4 e US Letter. Nella finestra di stampa lascia la scala al 100%.'),
    ex=dict(ev='Lotteria della festa di primavera', org='Associazione genitori', when='23 maggio 2027, oratorio',
            price='1 biglietto 2 €'),
    ui=dict(no='N.', name='Nome', phone='Telefono', blank='Non vincente', status='Biglietti: {n} · Pagine: {p}',
            err_num='Inserisci numeri interi da 0 a 999999.',
            err_range="L'ultimo numero non può essere minore del primo.",
            err_cap='Al massimo 2.000 biglietti alla volta, compresi i non vincenti. Stampa il resto in un secondo '
                    'giro, per esempio dal 2001.'),
    sections=[
        ('Come stampare e ritagliare i biglietti',
         "<ul><li>Clicca su Stampa o salva in PDF. Il browser stampa sulla carta scelta nella finestra di stampa, A4 "
         "o US Letter. Lascia la scala al 100% e disattiva Adatta alla pagina.</li>"
         "<li>Per avere un file scegli Salva come PDF come stampante. Puoi stamparlo più tardi o portarlo in "
         "copisteria.</li>"
         "<li>Ritaglia lungo le linee tratteggiate. La linea a puntini separa la matrice: piegala avanti e indietro "
         "qualche volta prima della festa e si stacca bene.</li>"
         "<li>Una carta più spessa (da 120 a 160 g/m²) si maneggia meglio, e un colore di carta diverso per ogni "
         "serata o prezzo evita confusioni.</li>"
         "<li>Più di 2.000 biglietti? Stampali in più giri: da 1 a 2000, poi da 2001 a 4000.</li></ul>"),
        ('Biglietti della lotteria con biglietti non vincenti',
         "<p>Alcune lotterie, come molte pesche di beneficenza, non hanno estrazione: chi compra apre il biglietto e "
         "vede subito se ha vinto. In questo caso inserisci i biglietti vincenti come intervallo di numeri, per "
         "esempio da 1 a 60 per 60 premi, e il numero di biglietti non vincenti, per esempio 440. I non vincenti "
         "riportano il nome della festa e «Non vincente» al posto del numero, senza matrice. Ritaglia, piega e "
         "mescola bene tutti i biglietti in una scatola o in un'urna.</p>"),
    ],
    app=('Biglietti stampati e la lotteria in Tapkasa',
         "<p>Tapkasa è la nostra app di cassa per bancarelle, feste della scuola e associazioni. Gestisce anche la "
         "lotteria: i biglietti si vendono alla cassa come qualsiasi altro articolo, Tapkasa estrae i numeri vincenti "
         "premio per premio e segue la consegna dei premi. Tapkasa non stampa biglietti: quelli di carta li fai con "
         "questa pagina.</p>"
         "<p>Vendita a una sola cassa: nelle Impostazioni della lotteria imposta come primo numero il primo numero "
         "dei biglietti stampati. Dopo ogni pagamento Tapkasa mostra i numeri dei biglietti venduti e tu consegni i "
         "biglietti con gli stessi numeri. Vendita in anticipo o a più casse: disattiva la numerazione nelle "
         "Impostazioni della lotteria e prima dell'estrazione inserisci gli intervalli venduti, per esempio da 1 a 150 "
         "e da 301 a 342. Lascia vuoto il prefisso se i biglietti devono riportare esattamente i numeri con cui "
         "lavora Tapkasa.</p>"
         '<p>%AVAIL% <a href="%RAFFLE%">Come funziona la lotteria in Tapkasa</a></p>'),
    faq=[
        ('Il generatore di biglietti della lotteria è gratis?',
         'Sì. Senza registrazione e senza filigrana. I biglietti nascono nel tuo browser e non viene inviato nulla. '
         'Il modulo lo ricorda solo questo browser, così puoi tornare e stamparne altri.'),
        ('Come salvo i biglietti della lotteria in PDF?',
         'Clicca su Stampa o salva in PDF e nella finestra di stampa scegli Salva come PDF come stampante (su '
         'Windows funziona anche Microsoft Print to PDF).'),
        ('I biglietti vanno bene per A4 e US Letter?',
         'Sì. Ogni pagina di biglietti misura 186 × 250 mm, quindi sta su A4 e sul formato americano Letter. Scegli '
         'la carta nella finestra di stampa e lascia la scala al 100%. Nessun biglietto viene diviso tra due pagine.'),
        ('Quanti biglietti posso stampare alla volta?',
         'Fino a 2.000 biglietti per giro, con numeri fino a 999999. Per una lotteria più grande inizia il giro '
         'successivo dal numero seguente. Con 20 biglietti piccoli per pagina, da 1 a 1000 servono 50 pagine.'),
        ('Chi compra può scrivere il nome sulla matrice?',
         'Sì. Attiva le righe per nome e telefono e la matrice avrà due righe da compilare. Tieni le matrici in una '
         'scatola e saprai chi chiamare se un vincitore è già andato via.'),
    ],
)
