# Czech texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8; EET 2.0
# from 1.2.0, checked in tapkasa/index.html). No prices (they come from the stores), no long dashes. `sections` bodies
# are trusted HTML. Legal facts on the eet page only with a link to the official source they were read from.


# Official sources of the eet page, all read on 6 December 2026. Every legal sentence on the page links one of them.
LAW = 'https://www.e-sbirka.cz/sb/2026/180'  # zákon č. 180/2026 Sb., o evidenci tržeb
EET = 'https://eet.gov.cz/'
EET_PLAN = 'https://eet.gov.cz/cs/o-eet/jaky-je-harmonogram-eet-2-0'
EET_WHO = 'https://eet.gov.cz/cs/koho-se-eet-tyka/kdo-musi-evidovat-trzby'
EET_EXEMPT = 'https://eet.gov.cz/cs/koho-se-eet-tyka/co-je-z-evidence-trzeb-vyjmuto'
EET_OFF = 'https://eet.gov.cz/cs/eet-off/jak-a-kdy-se-prihlasit-k-rezimu-eet-off'
EET_ERR = 'https://eet.gov.cz/cs/zacinam-s-eet/chyby-a-jejich-reseni'
EET_PRAXE = 'https://eet.gov.cz/cs/zacinam-s-eet/evidence-trzeb-v-praxi'
MOJE_EET = 'https://eet.gov.cz/cs/zacinam-s-eet/webova-aplikace-moje-eet'
HELP = 'https://podpora.mojedane.gov.cz/cs/seznam-okruhu/elektronicka-evidence-trzeb-2-0/'
DIS_ON = HELP + 'jak-aktivuji-elektronickou-evidenci-trze-4762'
DIS_UNIT = HELP + 'jak-zalozim-evidencni-jednotku-4764'
DIS_CERT = HELP + 'jak-vygeneruji-pokladni-certifikat-4766'


def src(href, text):
    return f'<a href="{href}" rel="noopener">{text}</a>'

T = dict(
    html_lang='cs', hreflang='cs', og_locale='cs_CZ', name='Čeština', currency='CZK',
    gp_badge='badge-googleplay-cs.png', as_alt='Stáhnout v App Store', gp_alt='Nyní na Google Play',
    brand_sub='Pokladna do kapsy', menu='Jazyk',
    try_btn='Vyzkoušet v prohlížeči',
    qr_alt='QR kód ke stažení aplikace Tapkasa',
    qr_text='Namiřte fotoaparát telefonu na kód a stáhněte si Tapkasu.',
    note='Zdarma 10 zaplacených účtů denně. Bez registrace.',
    sticky='Pokladna do kapsy',
    ld_desc='Pokladna do mobilu pro stánky, trhy, jarmarky a spolkové akce. Počítá vrácení, řadí objednávky do '
            'fronty, eviduje vratné zálohy a funguje bez internetu i bez účtu.',
    offer='Zdarma 10 zaplacených účtů denně. Tapkasa Pro je předplatné v aplikaci (měsíční nebo roční).',
    h_how='Jak to funguje',
    how=[
        ('Naťukejte si menu', 'Každá položka má název, cenu a barvu. Zabere to pár minut doma, nebo začněte '
                              's ukázkovým menu.'),
        ('Ťukejte na karty', 'Ťuknutí přidá kus, podržení ho odebere. Dole pořád vidíte, kolik má zákazník zaplatit.'),
        ('Hotově, nebo kartou', 'U hotovosti Tapkasa spočítá vrácení. Kartu vezmete na vlastním terminálu a '
                                'v Tapkase platbu jen označíte.'),
    ],
    h_feat='Co Tapkasa umí',
    feats=[
        ('Vrácení bez počítání', 'Ťuknete na bankovku, kterou jste dostali, a vidíte, kolik vrátit.'),
        ('Fronta objednávek s čísly', 'Zaplacený účet dostane číslo a čeká ve frontě, dokud ho neoznačíte jako vydaný.'),
        ('Kasa a výdej na dvou telefonech', 'Druhé zařízení ukazuje objednávky a umí je číst nahlas. Propojení je '
                                            'součástí Tapkasa Pro.'),
        ('Funguje bez internetu', 'Všechno běží v telefonu. Dva iPhony nebo dva telefony s Androidem se spojí i bez '
                                  'signálu.'),
        ('Vratné zálohy', 'Záloha na hrnek nebo kelímek a její vrácení jako samostatné položky, v přehledu zvlášť.'),
        ('Data zůstávají u vás', 'Účet není potřeba. Zálohu dat si uložíte do souboru, kam chcete, nebo se '
                                 'přihlásíte a zařízení se synchronizují sama.'),
    ],
    h_shots='Jak Tapkasa vypadá',
    shot_alts=['Prodejní obrazovka Tapkasy: barevné karty položek s cenami a částka k zaplacení',
               'Fronta objednávek s čísly na druhém telefonu',
               'Souhrn tržeb s rozpisem DPH'],
    h_not='Co Tapkasa není',
    nots=[
        'Nevystavuje daňové doklady a souhrn tržeb z Tapkasy daňový doklad není. Úřadům posílá tržby jen tehdy, '
        'když si v Menu zapnete EET 2.0.',
        'Nezpracovává platby kartou. Kartu berete na vlastním terminálu, Tapkasa si prodej jen zapíše.',
        'Netiskne účtenky ani lístky.',
    ],
    not_p='Na stánky, jarmarky a příležitostný prodej to obvykle stačí. Jaké povinnosti máte právě vy, si ověřte '
          'u účetní nebo na finančním úřadě.',
    h_price='Kolik Tapkasa stojí',
    price=[
        'Zdarma: celé menu, přehledy, vratné zálohy i záloha dat na jednom zařízení a 10 zaplacených účtů denně. '
        'Účet, kterým jen vracíte zálohu, se do limitu nepočítá.',
        'Tapkasa Pro: neomezený počet účtů a propojení kasy s výdejem. Je to předplatné na měsíc nebo na rok přes '
        'App Store nebo Google Play a noví předplatitelé mají 14 dní na zkoušku zdarma. Cenu ve své měně uvidíte '
        'v aplikaci před nákupem, zrušit ho můžete kdykoli v nastavení obchodu.',
        'Stánku stačí jedno předplatné: druhý telefon se k zařízení s Tapkasa Pro připojí zdarma.',
    ],
    h_faq='Časté otázky',
    faq=[
        ('Je Tapkasa zdarma?',
         'Ano, do 10 zaplacených účtů denně na jednom zařízení. Neomezené účtování a propojení dvou zařízení odemyká '
         'předplatné Tapkasa Pro, které si noví předplatitelé mohou 14 dní vyzkoušet zdarma.'),
        ('Umí Tapkasa EET 2.0?',
         'Ano, od verze 1.2.0 a jen v korunách. EET je vypnuté, dokud ho v Menu nezapnete a nenahrajete pokladní '
         'certifikát z DIS+. Bez zapnutí Tapkasa úřadům nic neposílá. Daňové doklady nevystavuje.'),
        ('Kde jsou moje data?',
         'Ve vašem zařízení. Tapkasa funguje bez účtu: zálohu si uložíte do souboru a na novém telefonu ji '
         'načtete. Když se přihlásíte, což je dobrovolné, ukládají se data i na naše servery v EU, aby se vaše '
         'zařízení synchronizovala. Se zapnutým EET jdou z telefonu finanční správě jen údaje o tržbě.'),
        ('V jakých jazycích a měnách funguje?',
         'V devíti jazycích (čeština, slovenština, angličtina, němčina, polština, francouzština, italština, '
         'španělština a portugalština) a ve 33 měnách včetně korun a eur.'),
    ],
    cta_h='Vyzkoušejte Tapkasu ještě před akcí',
    h_more='Další návody',
    f_support='Podpora', f_privacy='Soukromí', f_terms='Podmínky', f_app='Otevřít Tapkasu v prohlížeči',
    f_langs='Jazyky', f_operator='Provozovatel',
    pages=dict(
        stall=dict(
            path='pokladna.html', card='Pokladna na stánek',
            title='Pokladna na stánek do mobilu: prodej i bez internetu | Tapkasa',
            desc='Pokladna na stánek v telefonu: barevné karty položek, vrácení spočítá aplikace, fronta objednávek '
                 'na druhém telefonu a vratné zálohy. Funguje bez internetu, 10 účtů denně zdarma.',
            h1='Pokladna na stánek, která se vejde do kapsy',
            eyebrow='Pro iPhone, Android i prohlížeč',
            lede='Naťukáte menu, ťukáte na barevné karty a Tapkasa počítá: kolik zaplatit, kolik vrátit a kolik jste '
                 'za den utržili. Bez registrace, bez terminálu a bez internetu.',
            sections=[
                ('Jak to vypadá na stánku',
                 '<p>Zákazník si řekne dva svařáky a trdelník. Ťuknete dvakrát na svařák, jednou na trdelník a dole '
                 'svítí částka. Dá vám pětistovku, ťuknete na 500 a Tapkasa ukáže, kolik vrátit. Trvá to pár vteřin '
                 'a nikdo nepočítá z hlavy, ani brigádník, který stojí u kasy poprvé.</p>'),
                ('Dva telefony: kasa a výdej',
                 '<p>Když se tvoří fronta, jeden telefon účtuje a druhý ukazuje objednávky s čísly. Výdej odškrtává '
                 'hotové kusy a umí si objednávky nechat číst nahlas, takže se nemusíte dívat na displej s rukama '
                 'od těsta. Dva iPhony nebo dva telefony s Androidem se spojí napřímo i bez internetu, iPhone '
                 's Androidem potřebuje připojení.</p>'),
                ('Vratná záloha na hrnek nebo kelímek',
                 '<p>Tlačítkem „+ Přidat zálohu“ si do menu přidáte položky Záloha a Vrácení zálohy. Vrácený hrnek '
                 'se z účtu odečte a v přehledu vidíte zálohy vybrané a vrácené zvlášť, takže se nepletou do '
                 'tržby.</p>'),
                ('Večer víte, kolik jste utržili',
                 '<p>Přehled ukáže tržbu celkem, hotovost a karty zvlášť a prodané kusy po položkách. Souhrn tržeb '
                 'si uložíte jako PDF, třeba pro účetní.</p>'),
                ('EET 2.0 od 1. ledna 2027',
                 '<p>Pokud vaše tržby podléhají evidenci, Tapkasa je umí posílat do EET 2.0 sama, přímo z telefonu. '
                 'Zapíná se v Menu a funguje jen v korunách. Co k tomu potřebujete, popisujeme na stránce '
                 '<a href="/tapkasa/eet-pokladna.html">EET pokladna v mobilu</a>.</p>'),
            ],
            faq=[
                ('Musím být připojený k internetu?',
                 'Ne. Prodej, přehledy i záloha dat běží přímo v telefonu. Internet potřebujete jen ke stažení '
                 'aplikace, k nákupu Tapkasa Pro a ke spojení iPhonu s Androidem.'),
                ('Zvládne pokladnu brigádník nebo dobrovolník?',
                 'Ano. Prodej je ťuknutí na barevnou kartu a volba Hotově nebo Kartou. Omylem přidaný kus se odebere '
                 'podržením karty.'),
            ],
        ),
        xmas=dict(
            path='pokladna-na-vanocni-trh.html', card='Pokladna na vánoční trhy',
            title='Pokladna na vánoční trhy: záloha na hrnek i bez signálu | Tapkasa',
            desc='Pokladna do mobilu na vánoční trhy a adventní jarmarky: svařák na jedno ťuknutí, vratná záloha na '
                 'hrnek, vrácení spočítá aplikace. Funguje bez signálu, 10 účtů denně zdarma.',
            h1='Pokladna na vánoční trhy: svařák, punč a záloha na hrnek',
            eyebrow='Vánoční trhy a adventní jarmarky',
            lede='Na náměstí je plno, signál padá a u stánku stojí fronta. Tapkasa běží v telefonu i bez internetu, '
                 'spočítá vrácení a ohlídá zálohy na hrnky. Připravenou ji máte za pár minut.',
            sections=[
                ('Záloha na hrnek bez zmatku',
                 '<p>V Menu ťukněte na „+ Přidat zálohu“ a zadejte částku, třeba 50 Kč. Tapkasa vytvoří dvě položky: '
                 'Zálohu a Vrácení zálohy. Ke svařáku ťuknete zálohu, při vrácení hrnku ťuknete vrácení a částka se '
                 'z účtu odečte. Když zákazník jen vrací hrnek, Tapkasa ukáže, kolik mu dát zpátky.</p>'
                 '<p>V přehledu jsou zálohy vybrané a vrácené zvlášť. Večer tak víte, kolik hrnků je ještě venku '
                 'a kolik je skutečná tržba.</p>'),
                ('Když na náměstí spadne signál',
                 '<p>Prodej, vracení i přehled tržeb běží přímo v telefonu. Tapkasa se nikam nepřihlašuje a nic '
                 'neověřuje, takže vás uprostřed špičky nezastaví přetížená síť ani vyčerpaná data.</p>'),
                ('Fronta na svařák a langoše',
                 '<p>Jeden telefon účtuje, druhý u výdeje ukazuje objednávky s čísly a čte je nahlas. Zákazník '
                 'dostane číslo a vy nemusíte přes stánek křičet, kdo co chtěl. Dva iPhony nebo dva telefony '
                 's Androidem se spojí napřímo, bez Wi-Fi i bez dat.</p>'),
                ('Tipy do mrazu',
                 '<ul><li>Ceny zaokrouhlete tak, ať se dobře vrací: 50, 60, 80 Kč.</li>'
                 '<li>Menu nachystejte doma v teple a nejprodávanější položky dejte nahoru.</li>'
                 '<li>Vezměte powerbanku. Displej při prodeji nezhasíná a v mrazu baterie ubývá rychleji.</li>'
                 '<li>Před první sobotou si uložte zálohu dat do souboru.</li></ul>'),
            ],
            faq=[
                ('Počítá se vrácení zálohy do denního limitu zdarma?',
                 'Ne. Účet, kterým jen vracíte zálohu, se do limitu 10 zaplacených účtů denně nepočítá.'),
                ('Stačí na vánoční trh verze zdarma?',
                 'Na malý stánek s pár prodeji denně ano. Na rušný trh se hodí Tapkasa Pro: noví předplatitelé ho '
                 'mají prvních 14 dní zdarma, což pokryje dva adventní víkendy. Na blížící se limit Tapkasa '
                 'upozorní předem.'),
            ],
        ),
        club=dict(
            path='pokladna-pro-spolek.html', card='Pokladna pro spolek a školní akci',
            title='Pokladna pro spolek a školní akci: zvládne ji dobrovolník | Tapkasa',
            desc='Pokladna do mobilu pro spolky, školy, hasiče a farnosti: prodej na ťuknutí, vrácení spočítá '
                 'aplikace, večer přesná tržba a souhrn v PDF pro pokladníka. Bez registrace.',
            h1='Pokladna pro spolek a školní akci',
            eyebrow='Plesy, dětské dny, hasičské zábavy, školní jarmarky',
            lede='U kasy se střídají dobrovolníci a večer chce pokladník vědět, kolik se vybralo. Tapkasa v telefonu '
                 'hlídá ceny, počítá vrácení a tržbu sečte sama. Bez registrace a bez zaučování.',
            sections=[
                ('Kasu zvládne každý dobrovolník',
                 '<p>Položky jsou velké barevné karty, takže obsluha nehledá v seznamu ani nepočítá z hlavy. Ťukne, '
                 'co si zákazník řekl, zvolí Hotově nebo Kartou a u hotovosti vidí, kolik vrátit. Střídání u kasy '
                 'znamená jen předat telefon.</p>'),
                ('Večer přesná tržba pro pokladníka',
                 '<p>Přehled ukáže tržbu celkem, hotovost a karty zvlášť a kolik se čeho prodalo. Souhrn tržeb '
                 'pošlete jako PDF pokladníkovi nebo výboru. Po akci zvolíte Uzavřít akci, tržba se uloží do '
                 'archivu a příště začínáte od nuly.</p>'),
                ('Bez registrace, bez ověřování, bez poplatků',
                 '<p>Tapkasa nechce registraci, IČO ani bankovní účet a z tržby si nic nebere. Peníze jdou do vaší '
                 'kasičky. Bez přihlášení data zůstávají v telefonu, který u kasy používáte.</p>'),
                ('Větší akce: bar a kuchyň zvlášť',
                 '<p>Na plese nebo hasičské zábavě může jeden telefon účtovat u baru a druhý ukazovat objednávky '
                 'v kuchyni. Stačí na to jedno předplatné Tapkasa Pro, které mají noví předplatitelé 14 dní na '
                 'zkoušku zdarma.</p>'),
            ],
            faq=[
                ('Stačí na školní jarmark verze zdarma?',
                 'Na menší akci ano: zdarma je 10 zaplacených účtů denně. Když čekáte víc zákazníků, zapněte si '
                 'předem Tapkasa Pro, noví předplatitelé mají 14 dní na zkoušku zdarma.'),
                ('Potřebuje spolek registraci nebo ověření?',
                 'Ne. Tapkasu jen stáhnete a otevřete. Účet zakládat nemusíte a nic se neověřuje.'),
            ],
        ),
        festival=dict(
            path='pokladna-na-festival.html', card='Pokladna na festival',
            title='Pokladna na festival: fronta objednávek a dva telefony | Tapkasa',
            desc='Pokladna do mobilu pro stánek na festivalu: rychlé účtování, fronta objednávek s čísly, kasa a '
                 'výdej na dvou telefonech i bez internetu. Vyzkoušejte ji hned v prohlížeči.',
            h1='Pokladna na festival: ať fronta ubývá',
            eyebrow='Festivaly, food trucky, koncerty',
            lede='Na festivalu rozhoduje rychlost. Tapkasa zkrátí účtování na pár ťuknutí, zaplacené objednávky '
                 'řadí do fronty s čísly a kasu s výdejem propojí i tam, kde není signál.',
            sections=[
                ('Objednávka za pár vteřin',
                 '<p>Menu máte na barevných kartách, nejprodávanější položky nahoře. Ťuknete, co si zákazník řekl, '
                 'a dole vidíte částku. U hotovosti ťuknete na bankovku a Tapkasa ukáže vrácení.</p>'),
                ('Čísla místo křičení',
                 '<p>Každý zaplacený účet dostane číslo. Výdej na druhém telefonu vidí, co má připravit, odškrtává '
                 'hotové kusy a nové objednávky si může nechat číst nahlas.</p>'),
                ('Louka bez signálu',
                 '<p>Dva iPhony nebo dva telefony s Androidem se propojí napřímo, bez Wi-Fi a bez dat. Kombinace '
                 'iPhonu s Androidem potřebuje internet, počítejte s tím při výběru zařízení.</p>'),
                ('Kelímky na zálohu',
                 '<p>Zálohu na kelímek a její vrácení si přidáte jako dvě položky tlačítkem „+ Přidat zálohu“. '
                 'Vrácení se z účtu odečte a v přehledu jsou zálohy vedené zvlášť od tržby.</p>'),
            ],
            faq=[
                ('Funguje propojení dvou telefonů bez internetu?',
                 'Mezi dvěma iPhony nebo dvěma zařízeními s Androidem ano, napřímo. iPhone s Androidem se spojí jen '
                 'přes internet.'),
                ('Můžu brát platby kartou?',
                 'Ano, na vlastním terminálu. V Tapkase platbu jen označíte jako Kartou, aby v přehledu seděla '
                 'hotovost i karty.'),
            ],
        ),
        fair=dict(
            path='pokladna-na-jarmark.html', card='Pokladna na jarmark a farmářský trh',
            title='Pokladna na jarmark a farmářský trh do mobilu | Tapkasa',
            desc='Pokladna do mobilu na jarmark, farmářský nebo řemeslný trh: vlastní položky i jiná částka, vrácení '
                 'spočítá aplikace, večer tržba po položkách. Bez internetu a bez registrace.',
            h1='Pokladna na jarmark a farmářský trh',
            eyebrow='Řemeslné jarmarky, farmářské a bleší trhy',
            lede='Prodáváte med, keramiku nebo koláče a nechcete tahat pokladnu ani platit paušál. Tapkasa '
                 'v telefonu si pamatuje ceny, spočítá vrácení a večer ukáže, co se prodávalo nejvíc.',
            sections=[
                ('Vlastní zboží i jiná částka',
                 '<p>Nejčastější zboží si uložte jako barevné karty. Na kus, který v menu není, je tlačítko „+ Jiná '
                 'částka“: naťukáte cenu a účtujete dál.</p>'),
                ('Víte, co se prodává',
                 '<p>Přehled ukáže prodané kusy po položkách. Po pár trzích vidíte, čeho vzít víc a co zůstává '
                 'ležet.</p>'),
                ('Hotově i kartou',
                 '<p>U hotovosti ťuknete na bankovku, kterou jste dostali, a vidíte, kolik vrátit. Pokud máte '
                 'vlastní terminál, platbu kartou v Tapkase jen označíte a v přehledu ji uvidíte zvlášť.</p>'),
                ('Jeden trh, jedna uzávěrka',
                 '<p>Tlačítkem Uzavřít akci tržbu uložíte do archivu a na dalším trhu začínáte od nuly. Souhrn '
                 'tržeb za zvolené období vytvoříte jako PDF.</p>'),
            ],
            faq=[
                ('Vyplatí se Tapkasa i na jeden trh do roka?',
                 'Ano. Verze zdarma nic nestojí a nemá žádný paušál, 10 zaplacených účtů denně malému stánku často '
                 'stačí.'),
                ('Umí Tapkasa DPH?',
                 'Souhrn tržeb v PDF obsahuje údaje prodejce a rozpis DPH. Není to ale daňový doklad ani účtenka pro '
                 'zákazníka.'),
            ],
        ),
        eet=dict(
            path='eet-pokladna.html', card='EET pokladna v mobilu',
            title='EET pokladna v mobilu: aplikace pro EET 2.0 od roku 2027 | Tapkasa',
            desc='Tapkasa posílá tržby do EET 2.0 přímo z telefonu: certifikát z DIS+, podpis v telefonu, bez signálu '
                 'tržby počkají a odejdou samy. Funguje i ve verzi zdarma. Co EET 2.0 je a koho se týká.',
            h1='EET pokladna v mobilu: Tapkasa a EET 2.0',
            eyebrow='EET 2.0 od 1. ledna 2027',
            lede='Od ledna 2027 se v Česku znovu evidují tržby. Tapkasa umí každý zaplacený účet poslat do EET sama, '
                 'přímo z telefonu. Když není signál, tržba počká v telefonu a odešle se, až se spojení vrátí.',
            sections=[
                ('Co je EET 2.0 a od kdy platí',
                 '<p>EET 2.0 je evidence tržeb podle ' + src(LAW, 'zákona č. 180/2026 Sb.') + ' Běžný provoz začíná '
                 '1. ledna 2027. V lednu poběží podle finanční správy pilotní režim, půjde ale už o standardní '
                 'evidenci (' + src(EET_PLAN, 'harmonogram na eet.gov.cz') + ').</p>'
                 '<p>Tržbu evidujete nejpozději ve chvíli, kdy ji přijmete: pokladna pošle údaje finanční správě '
                 'zprávou podepsanou pokladním certifikátem (§ 16 zákona). Finanční správa odpoví potvrzovacím kódem '
                 '(POK). Ten podle finanční správy nemusí být na účtence a účtenky tisknout nemusíte '
                 '(' + src(EET_PRAXE, 'evidence tržeb v praxi') + ', ' + src(EET, 'eet.gov.cz') + ').</p>'),
                ('Koho se EET týká',
                 '<p>Evidovat tržby musí poplatníci daně z příjmů, kteří přijímají platby za zboží nebo služby. '
                 'Evidovat se musí každá kontaktní platba, která je rozhodným příjmem: v hotovosti, platební kartou, '
                 'QR kódem, převodem a dalšími způsoby. Hotovostní platba se eviduje vždy '
                 '(' + src(EET_WHO, 'kdo musí evidovat tržby') + ').</p>'
                 '<p>Rozhodným příjmem je příjem z činnosti, která je podnikáním. Nepatří sem mimo jiné příjem, který '
                 'je z hlediska obvykle přijímaných tržeb ojedinělý (§ 7 zákona). Vrácení nebo oprava tržby se '
                 'eviduje jako záporná tržba (§ 8 zákona).</p>'),
                ('Hlavní výjimky',
                 '<ul><li>Paušalisté přihlášení k režimu EET OFF. Přihlásit se může poplatník v prvním pásmu '
                 'paušálního režimu s příjmy do 1 mil. Kč. Pro rok 2027 je třeba oznámení podat do 11. ledna 2027, '
                 'oznámení po lhůtě je neúčinné (' + src(EET_OFF, 'EET OFF na eet.gov.cz') + ').</li>'
                 '<li>Tržby z drobné vedlejší podnikatelské činnosti veřejně prospěšných poplatníků (§ 12 '
                 'zákona).</li>'
                 '<li>Stravování a ubytování dětí, žáků a studentů ve školách a školských zařízeních (§ 12 '
                 'zákona).</li>'
                 '<li>Tržby státu, krajů, obcí, příspěvkových organizací a dalších subjektů vyjmenovaných v § 11 '
                 'zákona.</li>'
                 '<li>Prodej sladkovodních ryb od 18. do 24. prosince v provozovně, kde se v tu dobu prodávají jen '
                 'ryby a související služby (§ 13 zákona).</li></ul>'
                 '<p>Úplný výčet je v ' + src(LAW, 'zákoně') + ' a na stránce ' + src(EET_EXEMPT, 'Co je z evidence '
                 'tržeb vyjmuto') + '. Tato stránka není daňové ani právní poradenství. Jestli a v jakém rozsahu se vás '
                 'evidence týká, si ověřte na ' + src(EET, 'eet.gov.cz') + ' nebo na finančním úřadě.</p>'),
                ('Když na stánku není signál',
                 '<p>Mezní dobu odezvy si nastavuje podnikatel, nejméně 2 sekundy. Když potvrzení v této době '
                 'nepřijde, musíte údaje o tržbě poslat bezodkladně, jakmile příčina pomine, nejpozději do 48 hodin '
                 'od tržby (§ 19 a § 20 ' + src(LAW, 'zákona') + ', ' + src(EET_ERR, 'chyby a jejich řešení') +
                 ').</p>'
                 '<p>Tapkasa nabízí mezní dobu 2, 5 nebo 10 sekund. Když potvrzení nepřijde, prodej se nezastaví: '
                 'tržba zůstane ve frontě v telefonu a Tapkasa ji zkouší poslat znovu, nejdřív po 15 sekundách a pak '
                 's delší prodlevou, nejvýš po 5 minutách. Hned to zkusí také po spuštění aplikace, po návratu do '
                 'ní a po návratu signálu. Posílá jen tehdy, když je aplikace otevřená. Po 36 hodinách na čekající '
                 'tržby upozorní, po 48 hodinách červeně.</p>'),
                ('Státní aplikace MOJE eet',
                 '<p>Finanční správa nabízí bezplatnou webovou aplikaci MOJE eet, určenou hlavně pro nejmenší '
                 'podnikatele. Neinstaluje se, otevírá se v prohlížeči na zařízení připojeném k internetu. Pracuje '
                 'nejvýš se dvěma evidenčními jednotkami, se čtyřmi pověřenými pracovníky a se 42 položkami '
                 'v katalogu. Plátcům DPH ji finanční správa jako standardní pokladní řešení nedoporučuje '
                 '(' + src(MOJE_EET, 'MOJE eet na eet.gov.cz') + '). Pokud vám stačí, je to dobrá volba.</p>'
                 '<p>Tapkasa je aplikace v telefonu, která účtuje i bez signálu, počítá vrácení, řadí objednávky '
                 'do fronty a tržby do EET posílá sama, jakmile to jde.</p>'),
                ('Jak EET řeší Tapkasa',
                 '<ul><li>Jen v korunách a jen na telefonu v roli Kasa. Výdej do EET nic neposílá, tržby eviduje '
                 'kasa.</li>'
                 '<li>EET je vypnuté, dokud ho v Menu nezapnete. Kdo EET nepotřebuje, zvolí „EET se mě netýká“ '
                 'a nic se neposílá.</li>'
                 '<li>Pokladní certifikát (soubor .p12 z DIS+) nahrajete do telefonu s heslem. Každou zprávu '
                 'Tapkasa podepíše přímo v telefonu a pošle ji rovnou finanční správě, přes žádný náš server. '
                 'Soukromý klíč zůstává jen v telefonu, není v záloze dat a heslo se neukládá.</li>'
                 '<li>Posílá se každý zaplacený účet, hotově, kartou i QR platbou. Do EET jde částka, kterou jste '
                 'skutečně dostali: zboží, připočtená daň i spropitné. Vratná záloha je součást tržby, její vrácení '
                 'jde jako záporná tržba.</li>'
                 '<li>Vrácení účtu k úpravě, smazání účtenky nebo objednávky jde do EET jako storno, tedy záporná '
                 'tržba.</li>'
                 '<li>U účtenky, která šla do EET, vidíte v Přehledu EET ✓, EET čeká nebo EET chyba a po ťuknutí '
                 'i potvrzovací kód POK. Hlavička ukazuje, kolik tržeb čeká na odeslání.</li>'
                 '<li>Každý telefon, který v jedné provozovně účtuje, potřebuje jiné označení pokladny. Tapkasa '
                 'navrhne vlastní ve tvaru TK a čtyři znaky.</li>'
                 '<li>Tapkasa ukazuje, do kdy certifikát platí. Měsíc předem upozorní v Menu, dva týdny předem i na '
                 'prodejní obrazovce. Obnovit ho zkusí tlačítkem Obnovit certifikát a když to nevyjde, poradí, jak '
                 'vytvořit nový v DIS+.</li></ul>'),
                ('Co máme ověřené',
                 '<p>Odesílání tržeb z Tapkasy jsme vyzkoušeli proti oficiálnímu testovacímu prostředí EET '
                 '(Playground). Ostré prostředí a iPhone jsme zatím nezkoušeli. Naostro se tržby začnou '
                 'evidovat se zákonem od 1. ledna 2027. Tlačítkem Vyzkoušet spojení si spojení ověříte sami: pošle '
                 'zkušební zprávu, která nic neeviduje.</p>'),
                ('Jak EET v Tapkase zapnout',
                 '<ol><li>Přihlaste se do Daňové informační schránky (DIS+) na portálu MOJE daně a aktivujte '
                 'evidenci tržeb tlačítkem AKTIVOVAT EET (' + src(DIS_ON, 'návod finanční správy') + ').</li>'
                 '<li>Na záložce EVIDENCE TRŽEB v části Správa evidenčních jednotek založte evidenční jednotku. Druh '
                 'vyberete ze seznamu, třeba Pevná provozovna nebo Mobilní provozovna '
                 '(' + src(DIS_UNIT, 'návod') + ').</li>'
                 '<li>V části Pokladní certifikáty vytvořte nový pokladní certifikát. Stáhne se jako soubor .p12. '
                 'Uložte si ho do telefonu a poznamenejte si heslo, které DIS+ ukáže (' + src(DIS_CERT, 'návod') +
                 ').</li>'
                 '<li>V Tapkase otevřete Menu a u EET 2.0 ťukněte na Nastavit EET. Část EET 2.0 se ukáže, jen když '
                 'máte nastavenou měnu Kč a telefon je v roli Kasa.</li>'
                 '<li>Vyplňte Číslo evidenční jednotky (provozovny), jen číslice, jak je přidělila DIS+. Zkontrolujte '
                 'Označení pokladny.</li>'
                 '<li>Ťukněte na Vybrat soubor .p12, zadejte Heslo k certifikátu a ťukněte na Nahrát '
                 'certifikát.</li>'
                 '<li>Zvolte Mezní dobu odezvy a ťukněte na Zapnout EET. Pak v Menu ťukněte na Vyzkoušet '
                 'spojení.</li></ol>'),
            ],
            faq=[
                ('Potřebuji na EET Tapkasa Pro?',
                 'Ne. EET funguje i ve verzi zdarma, ve které je 10 zaplacených účtů denně. Tapkasa Pro přidá '
                 'neomezené účtování a propojení kasy s výdejem.'),
                ('Co když na stánku nebude signál?',
                 'Tapkasa tržbu uloží v telefonu a odešle ji, jakmile je spojení zpátky a aplikace je otevřená. '
                 'Zákon na dodatečné odeslání dává nejvýš 48 hodin od tržby (§ 20 zákona č. 180/2026 Sb.). Po 36 '
                 'hodinách vás Tapkasa na čekající tržby upozorní.'),
                ('Musím zákazníkovi tisknout účtenku?',
                 'Podle finanční správy účtenky tisknout nemusíte a potvrzovací kód na účtence být nemusí. Tapkasa '
                 'účtenky netiskne. Potvrzovací kód každé tržby najdete v aplikaci u účtenky.'),
                ('Týká se EET spolku, který pořádá ples nebo jarmark?',
                 'Zákon u právnických osob váže evidenci na příjem z činnosti, která je podnikáním, a vyjímá tržby '
                 'z drobné vedlejší podnikatelské činnosti veřejně prospěšných poplatníků. Jak to platí pro vaši '
                 'akci, si ověřte na eet.gov.cz nebo na finančním úřadě. Kdo EET nepotřebuje, zvolí v Tapkase „EET '
                 'se mě netýká“.'),
                ('Jaké údaje Tapkasa do EET posílá?',
                 'Evidenční identifikační číslo z certifikátu, číslo evidenční jednotky, označení pokladny, pořadové '
                 'číslo, datum a čas a částku tržby. Položky účtu se neposílají. Zprávy jdou z telefonu přímo '
                 'finanční správě.'),
            ],
        ),
        # Raffle (tombola) from app version 1.4.0: facts from tapkasa/README.md "Tombola (od 1.4.0)" and RF_I18N in
        # tapkasa/index.html, button names as the app shows them. %AVAIL% is filled in by build.py (RAFFLE_IN_STORES).
        # No laws, no thresholds, no cash prizes: the organiser handles permits.
        raffle=dict(
            path='tombola-na-ples.html', card='Tombola na ples a spolkovou akci',
            title='Tombola na ples: losy s čísly, slosování a výherní listina | Tapkasa',
            desc='Tombola na ples, hasičskou zábavu nebo školní akci v mobilu: losy prodáte jako běžnou položku, '
                 'Tapkasa jim přidělí čísla, vylosuje výherce a pohlídá výdej cen. Výherní listina v PDF.',
            h1='Tombola na ples v mobilu: losy, slosování i výherní listina',
            eyebrow='Plesy, hasičské a myslivecké zábavy, školní akce, benefice',
            lede='Losy prodáváte u stejné kasy jako občerstvení. Tapkasa každému prodanému losu přidělí číslo, '
                 'vylosuje výherce cenu po ceně, ukáže číslo velkým písmem pro celý sál a pohlídá, které ceny si už '
                 'někdo odnesl.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'Obrazovka tomboly v Tapkase: prodané losy, ceny a losování'),
            sections=[
                ('K čemu tombola v Tapkase je',
                 '<p>Na plese, hasičské nebo myslivecké zábavě, školní akci či benefici probíhá tombola pořád '
                 'stejně: dárci přinesou ceny, u vchodu nebo u baru se prodávají papírové losy a večer se losuje. '
                 'Tapkasa do toho vnese pořádek. Ví, kolik losů se prodalo a s jakými čísly, které ceny ještě čekají '
                 'na losování a kdo si výhru už vyzvedl.</p>'
                 '<p>Los je v Tapkase obyčejná položka menu. Prodává se stejně jako pivo nebo chlebíček, takže je '
                 'v tržbě, v přehledu i v souhrnu tržeb. Se zapnutou EET se eviduje jako každá jiná tržba. Papírové '
                 'lístky s čísly si chystáte sami, Tapkasa je netiskne.</p>'),
                ('Jak probíhá tombola s Tapkasou',
                 '<ol><li>V Menu ťukněte na Tombola a Zapnout tombolu. Do menu přibude položka Los do tomboly. '
                 'Název a cenu losu i první číslo změníte v Nastavení tomboly.</li>'
                 '<li>Zadejte ceny: název, počet kusů a nepovinně dárce. Celý seznam vložíte najednou tlačítkem '
                 'Vložit seznam cen. Každý řádek je jedna cena, počet kusů napíšete na začátek a dárce za středník, '
                 'třeba „3x Poukaz na kávu; Kavárna U Lípy“. Hvězdičkou označíte hlavní cenu, ta se losuje '
                 'naposled.</li>'
                 '<li>Prodávejte losy. Po zaplacení Tapkasa ukáže čísla prodaných losů, třeba č. 1 až 3, a vy podáte '
                 'papírové lístky se stejnými čísly. Čísla jdou po sobě od prvního čísla, které si nastavíte podle '
                 'svého bloku lístků.</li>'
                 '<li>Losujte. Ťuknete na Losovat a Tapkasa vylosuje číslo pro další cenu. Ceny jdou v pořadí '
                 'seznamu a hlavní cena nakonec, tlačítkem Losovat o jinou cenu můžete pořadí změnit. Každý los '
                 'vyhraje nejvýš jednou.</li>'
                 '<li>Když se výherce nehlásí, ťukněte na Výherce tu není, losovat znovu. Jeho číslo zůstane ve '
                 'výsledcích jako nepřítomný a znovu se nelosuje.</li>'
                 '<li>Ukázat velké číslo zobrazí vylosované číslo přes celou obrazovku, aby ho viděl celý sál.</li>'
                 '<li>Zkontrolovat los: napíšete číslo a Tapkasa řekne, jestli vyhrál, co vyhrál a jestli už cena '
                 'byla předána.</li>'
                 '<li>Při výdeji cen ťuknete u výherce na Předat. U výherní listiny vidíte, kolik cen už je '
                 'předáno.</li>'
                 '<li>Výherní listinu nakonec sdílíte jako text nebo uložíte jako PDF k tisku, třeba na nástěnku '
                 'nebo pro výbor.</li></ol>'),
                ('Okamžitá výhra: los zkontrolujete hned',
                 '<p>Místo slosování na konci večera můžete v Nastavení tomboly zvolit Okamžitou výhru. Zadáte první '
                 'a poslední číslo losu a ťuknete na Určit výherní čísla. Tapkasa předem náhodně určí výherní číslo '
                 'pro každou cenu, a to z celého rozsahu, tedy i z losů, které se teprve prodají. Když čísla losů '
                 'přiděluje Tapkasa, ukáže hned po zaplacení, jestli některý z prodaných losů vyhrává. Kupující si '
                 'pak výhru rovnou vyzvedne. Ostatní losy zkontrolujete podle čísla.</p>'
                 '<p>Výherní čísla jde určit znovu jen s potvrzením a hodí se to jen před zveřejněním výherní '
                 'listiny. Jakmile jsou výherci určení, způsob tomboly už změnit nejde.</p>'),
                ('Předtištěné bloky nebo víc pokladen',
                 '<p>Čísla losů přiděluje jen jedno zařízení, to, na kterém tombolu vedete. Pokud prodáváte '
                 'předtištěné bloky lístků nebo losy prodává i druhá kasa, přidělování čísel v Nastavení tomboly '
                 'vypněte. Před losováním pak zadáte prodané rozsahy čísel, třeba 1 až 150 a 301 až 342. Bez '
                 'zadaných rozsahů Tapkasa losuje od prvního čísla podle počtu losů na účtenkách.</p>'),
                ('Co je zdarma',
                 '<p>Tombola s nejvýš 10 kusy cen je zdarma. Počítají se kusy, takže „3x Poukaz“ jsou tři. '
                 'S Tapkasa Pro nebo s běžícím pasem na akci můžete přidat cen, kolik chcete. Losování, kontrolu '
                 'losů ani výdej cen Tapkasa neblokuje nikdy, hlídá jen přidávání cen.</p>'
                 '<p>Prodej losů je běžné placení, takže se ve verzi zdarma počítá do 10 zaplacených účtů denně. '
                 'Jeden účet může obsahovat libovolný počet losů. Na ples, kde se losy prodávají celý večer, se '
                 'proto obvykle hodí Tapkasa Pro, nebo pas na akci: jednorázový nákup v aplikaci, který na tomto '
                 'zařízení odemkne Pro na 72 hodin.</p>'),
                ('Co tombola v Tapkase neumí',
                 '<ul><li>Čísla losů přiděluje jen jedno zařízení. Druhé zařízení losy prodá, ale čísla jim '
                 'nepřidělí. Obrazovka tomboly to připomene.</li>'
                 '<li>Tombola je uložená jen v tomto zařízení. Nesynchronizuje se a do spárovaného telefonu se '
                 'nepřenáší. Je ale součástí zálohy dat.</li>'
                 '<li>Je to pomůcka pro papírové losy na místě. Tapkasa losy neprodává online, lístky netiskne, '
                 'není pořadatelem tomboly ani provozovatelem loterie a nic nevyplácí. Losuje se o ceny, které '
                 'pořadatel na místě předá.</li>'
                 '<li>Pravidla pro tomboly se liší podle země i obce. Za případné ohlášení nebo povolení odpovídá '
                 'pořadatel.</li></ul>'),
            ],
            faq=[
                ('Od které verze Tapkasa tombolu umí?',
                 '%AVAIL% Ve výchozím stavu je vypnutá a zapíná se v Menu.'),
                ('Je losování spravedlivé?',
                 'Tapkasa losuje kryptografickým generátorem náhodných čísel v zařízení, bez zvýhodnění některých '
                 'čísel. Losuje se ze všech prodaných losů, které ještě nevyhrály ani nevypadly. Každý los vyhraje '
                 'nejvýš jednou a los nepřítomného výherce se znovu nelosuje.'),
                ('Co když se prodej losů musí vrátit?',
                 'Když účtenku s losy vrátíte k úpravě nebo smažete, čísla z posledního prodeje se vrátí a použijí '
                 'se znovu. Čísla ze staršího prodeje se zneplatní a z losování vypadnou.'),
                ('Skončí tombola s uzavřením akce?',
                 'Ne. Uzávěrka tombolu neukončí, čísla losů, ceny i výherci zůstanou. Až je hotovo, ťuknete na '
                 'Ukončit tombolu. Tapkasa vypíše nevylosované nebo nepředané ceny a po potvrzení smaže tombolu '
                 'i položku losu z menu. Účtenky a tržba zůstávají.'),
                ('Potřebujeme na tombolu povolení?',
                 'To Tapkasa neposuzuje. Pravidla pro tomboly se liší podle země i obce a za případné ohlášení nebo '
                 'povolení odpovídá pořadatel. Ověřte si to včas u obce, kde akci pořádáte.'),
            ],
        ),
    ),
)

# Stránka generátoru lístků do tomboly (tapkasa/raffle-tickets.js). Slova podle našeptávače Googlu ze 7. 12. 2026, viz
# RAFFLE-KEYWORDS.md. `form` popisuje pole, `ex` plní ukázku, `ui` jde do skriptu (tiskne se na lístky a do hlášek),
# `app` vysvětluje, jak vytištěné lístky sedí na tombolu v Tapkase (%AVAIL% doplní build.py).
T['tickets'] = dict(
    path='listky-do-tomboly.html', card='Lístky do tomboly k vytištění',
    title='Lístky do tomboly k vytištění zdarma: číslované, PDF | Tapkasa',
    desc='Lístky do tomboly zdarma: napíšete název akce, zvolíte čísla a vytisknete číslované losy s ústřižkem, nebo '
         'je uložíte jako PDF. Na A4 i Letter, přímo v prohlížeči.',
    h1='Lístky do tomboly k vytištění: číslované, s ústřižkem, i v PDF',
    lede='Napište název tomboly, zvolte první a poslední číslo a tiskněte. Každý los dostane své číslo a ústřižek ho '
         'opakuje pro losování. Zdarma, bez registrace a nic neopustí váš prohlížeč.',
    rules='Než začnete losy prodávat, ověřte si místní pravidla pro tomboly.',
    form=dict(
        g_text='Text na lístku', ev='Název akce nebo tomboly', org='Pořadatel (nepovinné)',
        when='Datum a místo (nepovinné)', price='Cena losu (nepovinné)', g_no='Čísla', **{'from': 'První číslo'},
        to='Poslední číslo', prefix='Předpona nebo písmeno série (nepovinné)',
        pad='Všechna čísla stejně dlouhá (001, 002, 003)', g_layout='Rozvržení', layout='Lístků na stránku',
        layouts={5: '5 velkých lístků na stránku', 10: '10 lístků na stránku', 20: '20 malých lístků na stránku'},
        stub='Ústřižek se stejným číslem', lines='Řádky na jméno a telefon na ústřižku',
        blanks='Nevýherní lístky (bez výhry)',
        blanks_help='Pro tombolu, kde každý los buď vyhrává, nebo je prázdný: čísla výše jsou výherní losy '
                    'a nevýherní lístky se vytisknou za nimi. Pro běžné losování nechte 0.',
        print='Vytisknout nebo uložit jako PDF', reset='Zpět na ukázku',
        noscript='Generátor potřebuje JavaScript. Zapněte ho a lístky si vytvoříte.',
        preview='Náhled první stránky',
        preview_note='Sedí na A4 i US Letter. V okně tisku nechte měřítko 100 %.'),
    ex=dict(ev='Tombola hasičského plesu', org='Sbor dobrovolných hasičů', when='16. ledna 2027, sokolovna',
            price='Cena losu 20 Kč'),
    ui=dict(no='č.', name='Jméno', phone='Telefon', blank='Bez výhry', status='Lístků: {n} · Stránek: {p}',
            err_num='Zadejte celá čísla od 0 do 999999.',
            err_range='Poslední číslo nesmí být menší než první.',
            err_cap='Najednou nejvýš 2 000 lístků i s nevýherními. Zbytek vytiskněte v dalším běhu, třeba od '
                    'čísla 2001.'),
    sections=[
        ('Jak lístky vytisknout a nastříhat',
         '<ul><li>Klikněte na Vytisknout nebo uložit jako PDF. Prohlížeč tiskne na papír zvolený v okně tisku, A4 '
         'nebo US Letter. Měřítko nechte na 100 % a přizpůsobení stránce vypněte.</li>'
         '<li>Chcete soubor? Jako tiskárnu zvolte Uložit jako PDF. Vytisknete ho později, nebo ho odnesete do '
         'copy centra.</li>'
         '<li>Stříhejte podél čárkovaných čar. Tečkovaná čára odděluje ústřižek: když ji před akcí několikrát '
         'přehnete, ústřižek se pěkně odtrhne.</li>'
         '<li>Silnější papír (120 až 160 g/m²) se lépe drží a jiná barva papíru pro každý večer nebo cenu losu '
         'zabrání záměně.</li>'
         '<li>Potřebujete víc než 2 000 lístků? Tiskněte po částech: 1 až 2000, pak 2001 až 4000.</li></ul>'),
        ('Lístky do tomboly s nevýherními losy',
         '<p>Některé tomboly se obejdou bez losování: kupující los rozbalí a hned vidí, jestli vyhrál. Pro takovou '
         'tombolu zadejte výherní losy jako rozsah čísel, třeba 1 až 60 pro 60 cen, a počet nevýherních lístků, '
         'třeba 440. Nevýherní lístky nesou název akce a místo čísla „Bez výhry“, ústřižek nemají. Všechny lístky '
         'nastříhejte, přeložte a dobře promíchejte v krabici nebo v osudí.</p>'),
    ],
    app=('Vytištěné lístky a tombola v Tapkase',
         '<p>Tapkasa je naše pokladní aplikace pro stánky, školní akce a plesy. Umí i tombolu: losy prodáváte na '
         'pokladně jako každou jinou položku, Tapkasa losuje výherní čísla cenu po ceně a hlídá, které ceny už si '
         'někdo vyzvedl. Lístky Tapkasa netiskne, ty papírové vám udělá tahle stránka.</p>'
         '<p>Prodej na jedné pokladně: v Nastavení tomboly nastavte první číslo na první číslo vytištěných lístků. '
         'Po každém zaplacení Tapkasa ukáže čísla prodaných losů a vy podáte lístky se stejnými čísly. Prodej předem '
         'nebo na víc pokladnách: přidělování čísel v Nastavení tomboly vypněte a před losováním zadejte prodané '
         'rozsahy čísel, třeba 1 až 150 a 301 až 342. Předponu nechte prázdnou, pokud mají lístky nést přesně ta '
         'čísla, se kterými pracuje Tapkasa.</p>'
         '<p>%AVAIL% <a href="%RAFFLE%">Jak funguje tombola v Tapkase</a></p>'),
    faq=[
        ('Je generátor lístků do tomboly zdarma?',
         'Ano. Bez registrace a bez vodoznaku. Lístky vznikají ve vašem prohlížeči a nic se nikam nenahrává. '
         'Formulář si pamatuje jen tento prohlížeč, takže se můžete vrátit a dotisknout další.'),
        ('Jak uložím lístky do tomboly jako PDF?',
         'Klikněte na Vytisknout nebo uložit jako PDF a v okně tisku zvolte jako tiskárnu Uložit jako PDF (ve '
         'Windows funguje i Microsoft Print to PDF).'),
        ('Vejdou se lístky na A4 i na Letter?',
         'Ano. Každá stránka lístků měří 186 × 250 mm, takže se vejde na A4 i na americký formát Letter. Papír zvolte '
         'v okně tisku a měřítko nechte na 100 %. Žádný lístek se nerozdělí na dvě stránky.'),
        ('Kolik lístků vytisknu najednou?',
         'Až 2 000 lístků v jednom běhu, čísla až do 999999. Na větší tombolu začněte další běh dalším číslem. '
         'Při 20 malých lístcích na stránku zabere 1 až 1000 celkem 50 stránek.'),
        ('Může kupující napsat na ústřižek své jméno?',
         'Ano. Zapněte řádky na jméno a telefon a ústřižek dostane dva řádky k vyplnění. Ústřižky schovejte do '
         'krabice a budete vědět, komu zavolat, když výherce už odešel domů.'),
    ],
)
