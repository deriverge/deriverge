# Polish texts of the Tapkasa landing pages (impersonal style, nobody is addressed with "ty").
# Facts follow tapkasa/README.md and the app texts (version 1.0.8). No prices, Tapkasa is not a fiscal cash register.
# No long dashes.

T = dict(
    html_lang='pl', hreflang='pl', og_locale='pl_PL', name='Polski', currency='PLN',
    gp_badge='badge-googleplay-en.png', as_alt='Pobierz z App Store', gp_alt='Pobierz z Google Play',
    brand_sub='Kasa w kieszeni', menu='Język',
    try_btn='Tapkasa w przeglądarce',
    qr_alt='Kod QR do pobrania aplikacji Tapkasa',
    qr_text='Wystarczy skierować aparat telefonu na kod, aby pobrać Tapkasę.',
    note='Za darmo 10 opłaconych rachunków dziennie. Bez rejestracji.',
    sticky='Kasa w kieszeni',
    ld_desc='Prosta kasa w telefonie na stoisko, jarmark, kiermasz i festyn szkolny. Liczy resztę, ustawia '
            'zamówienia w kolejce, obsługuje kaucje zwrotne i działa bez internetu i bez konta. To '
            'nie jest kasa fiskalna.',
    offer='Za darmo 10 opłaconych rachunków dziennie. Tapkasa Pro to subskrypcja w aplikacji (miesięczna lub roczna).',
    h_how='Jak to działa',
    how=[
        ('Wpisanie menu', 'Każda pozycja ma nazwę, cenę i kolor. Zajmuje to kilka minut w domu, można też zacząć od '
                          'przykładowego menu.'),
        ('Stukanie w kafelki', 'Dotknięcie dodaje sztukę, przytrzymanie ją odejmuje. Na dole cały czas widać kwotę '
                               'do zapłaty.'),
        ('Gotówka albo karta', 'Przy gotówce Tapkasa liczy resztę. Kartę przyjmuje się na własnym terminalu, a '
                               'w Tapkasie płatność tylko się oznacza.'),
    ],
    h_feat='Co potrafi Tapkasa',
    feats=[
        ('Reszta bez liczenia w pamięci', 'Wystarczy dotknąć banknotu, który podał klient, i widać, ile wydać.'),
        ('Kolejka zamówień z numerami', 'Opłacony rachunek dostaje numer i czeka w kolejce, aż zostanie oznaczony '
                                        'jako wydany.'),
        ('Kasa i wydawka na dwóch telefonach', 'Drugie urządzenie pokazuje zamówienia i może czytać je na głos. '
                                               'Łączenie urządzeń jest częścią Tapkasa Pro.'),
        ('Działa bez internetu', 'Wszystko działa w telefonie. Dwa iPhone’y albo dwa telefony z Androidem łączą się '
                                 'nawet bez zasięgu.'),
        ('Kaucje zwrotne', 'Kaucja za kubek i jej zwrot jako osobne pozycje, w podsumowaniu pokazane oddzielnie od '
                           'utargu.'),
        ('Dane zostają na miejscu', 'Konto nie jest potrzebne. Kopię zapasową zapisuje się do pliku w dowolnym '
                                    'miejscu albo po zalogowaniu urządzenia synchronizują się same.'),
    ],
    h_shots='Jak wygląda Tapkasa',
    shot_alts=['Ekran sprzedaży Tapkasy: kolorowe kafelki pozycji z cenami i kwota do zapłaty',
               'Kolejka zamówień z numerami na drugim telefonie',
               'Obliczanie reszty, a w tle podsumowanie sprzedaży z całego dnia'],
    h_not='Czym Tapkasa nie jest',
    nots=[
        'To nie jest kasa fiskalna ani kasa wirtualna z homologacją. Tapkasa niczego nie wysyła do urzędów, a '
        'podsumowanie sprzedaży nie jest paragonem fiskalnym ani fakturą.',
        'Nie obsługuje płatności kartą. Kartę przyjmuje się na własnym terminalu, Tapkasa tylko zapisuje sprzedaż.',
        'Nie drukuje paragonów ani bloczków.',
    ],
    not_p='Sprawdza się tam, gdzie nie ma obowiązku ewidencji na kasie fiskalnej, albo jako pomoc obok niej. Jakie '
          'obowiązki dotyczą konkretnej sprzedaży, warto potwierdzić u księgowej lub w urzędzie skarbowym.',
    h_price='Ile kosztuje Tapkasa',
    price=[
        'Za darmo: całe menu, podsumowania, kaucje i kopia zapasowa na jednym urządzeniu oraz 10 opłaconych '
        'rachunków dziennie. Rachunek, którym tylko zwraca się kaucję, nie wlicza się do limitu.',
        'Tapkasa Pro: nieograniczona liczba rachunków i łączenie kasy z wydawką. To subskrypcja miesięczna lub '
        'roczna przez App Store albo Google Play, nowi subskrybenci mają 14 dni próby za darmo. Cenę w swojej '
        'walucie widać w aplikacji przed zakupem, a subskrypcję można anulować w każdej chwili w ustawieniach '
        'sklepu.',
        'Na jedno stoisko wystarczy jedna subskrypcja: drugi telefon łączy się z urządzeniem z Tapkasa Pro za '
        'darmo.',
    ],
    h_faq='Częste pytania',
    faq=[
        ('Czy Tapkasa jest darmowa?',
         'Tak, do 10 opłaconych rachunków dziennie na jednym urządzeniu. Nieograniczoną sprzedaż i łączenie dwóch '
         'urządzeń odblokowuje subskrypcja Tapkasa Pro, którą nowi subskrybenci mogą testować 14 dni za darmo.'),
        ('Czy to kasa fiskalna?',
         'Nie. Tapkasa liczy i zapisuje sprzedaż, ale nie jest kasą fiskalną, nie wysyła danych do urzędów i nie '
         'wystawia paragonów fiskalnych ani faktur.'),
        ('Gdzie są dane?',
         'W urządzeniu. Tapkasa działa bez konta: kopię zapasową można zapisać do pliku i wczytać na nowym '
         'telefonie. Po zalogowaniu, które jest dobrowolne, dane są też przechowywane na naszych serwerach w UE, '
         'żeby urządzenia były zsynchronizowane.'),
        ('W jakich językach i walutach działa?',
         'W dziewięciu językach (polski, angielski, niemiecki, czeski, słowacki, francuski, włoski, hiszpański '
         'i portugalski) oraz w 33 walutach, w tym w złotych i euro.'),
    ],
    cta_h='Warto wypróbować Tapkasę jeszcze przed imprezą',
    h_more='Więcej poradników',
    f_support='Pomoc', f_privacy='Prywatność', f_terms='Regulamin', f_app='Tapkasa w przeglądarce',
    f_langs='Języki', f_operator='Operator',
    pages=dict(
        stall=dict(
            path='pl/', card='Kasa na stoisko',
            title='Kasa na stoisko w telefonie: sprzedaż bez internetu | Tapkasa',
            desc='Prosta kasa na stoisko w telefonie: kolorowe kafelki z cenami, aplikacja liczy resztę, kolejka '
                 'zamówień na drugim telefonie i kaucje za kubki. Działa bez internetu. To nie jest kasa fiskalna.',
            h1='Kasa na stoisko, która mieści się w kieszeni',
            eyebrow='Na iPhone’a, Androida i do przeglądarki',
            lede='Menu wpisuje się raz, potem wystarczy stukać w kolorowe kafelki, a Tapkasa liczy: ile do zapłaty, '
                 'ile reszty i jaki był utarg z całego dnia. Bez rejestracji, bez dodatkowego sprzętu i bez '
                 'internetu.',
            sections=[
                ('Jak to wygląda na stoisku',
                 '<p>Klient prosi o dwa grzańce i oscypka. Dwa dotknięcia grzańca, jedno oscypka i na dole ekranu '
                 'jest kwota. Klient podaje stówę, wystarczy dotknąć 100 i Tapkasa pokazuje resztę. Trwa to kilka '
                 'sekund i nikt nie liczy w pamięci, nawet osoba, która stoi za ladą pierwszy raz.</p>'),
                ('Dwa telefony: kasa i wydawka',
                 '<p>Kiedy robi się kolejka, jeden telefon przyjmuje pieniądze, a drugi pokazuje zamówienia '
                 'z numerami. Na wydawce odhacza się gotowe pozycje, a nowe zamówienia aplikacja może czytać na '
                 'głos, więc nie trzeba patrzeć na ekran z zajętymi rękami. Dwa iPhone’y albo dwa telefony '
                 'z Androidem łączą się bezpośrednio, bez internetu. iPhone z Androidem potrzebuje połączenia '
                 'z siecią.</p>'),
                ('Kaucja za kubek',
                 '<p>Przycisk „+ Dodaj kaucję” dodaje do menu dwie pozycje: Kaucja i Zwrot kaucji. Zwrócony kubek '
                 'odejmuje się od rachunku, a w podsumowaniu kaucje pobrane i zwrócone są pokazane osobno, więc '
                 'nie mieszają się z utargiem.</p>'),
                ('Wieczorem wiadomo, ile wpadło do kasy',
                 '<p>Podsumowanie pokazuje utarg łącznie, osobno gotówkę i karty oraz liczbę sprzedanych sztuk '
                 'każdej pozycji. Zestawienie sprzedaży można zapisać jako PDF, na przykład dla księgowej.</p>'),
            ],
            faq=[
                ('Czy potrzebny jest internet?',
                 'Nie. Sprzedaż, podsumowania i kopia zapasowa działają w telefonie. Internet jest potrzebny tylko '
                 'do pobrania aplikacji, zakupu Tapkasa Pro i połączenia iPhone’a z Androidem.'),
                ('Czy poradzi sobie pomocnik albo wolontariusz?',
                 'Tak. Sprzedaż to dotknięcie kolorowego kafelka i wybór: Gotówka albo Karta. Pozycję dodaną przez '
                 'pomyłkę usuwa się przytrzymaniem kafelka.'),
            ],
        ),
        xmas=dict(
            path='pl/jarmark-bozonarodzeniowy/', card='Kasa na jarmark bożonarodzeniowy',
            title='Kasa na jarmark bożonarodzeniowy: kaucja za kubek | Tapkasa',
            desc='Kasa w telefonie na jarmark bożonarodzeniowy i kiermasz świąteczny: grzaniec jednym dotknięciem, '
                 'kaucja za kubek, aplikacja liczy resztę. Działa bez zasięgu. To nie jest kasa fiskalna.',
            h1='Kasa na jarmark bożonarodzeniowy: grzaniec, pierniki i kaucja za kubek',
            eyebrow='Jarmarki bożonarodzeniowe i kiermasze świąteczne',
            lede='Na rynku tłum, sieć ledwo działa, a przed stoiskiem stoi kolejka. Tapkasa działa w telefonie bez '
                 'internetu, liczy resztę i pilnuje kaucji za kubki. Przygotowanie zajmuje kilka minut.',
            sections=[
                ('Kaucja za kubek bez bałaganu',
                 '<p>W Menu wystarczy dotknąć „+ Dodaj kaucję” i wpisać kwotę, na przykład 10 zł. Tapkasa tworzy dwie '
                 'pozycje: Kaucja i Zwrot kaucji. Do grzańca dodaje się kaucję, przy oddaniu kubka dotyka się zwrotu '
                 'i kwota odejmuje się od rachunku. Jeśli klient tylko oddaje kubek, Tapkasa pokazuje, ile mu '
                 'wypłacić.</p>'
                 '<p>W podsumowaniu kaucje pobrane i zwrócone są osobno. Wieczorem wiadomo, ile kubków jest jeszcze '
                 'u klientów i jaki był prawdziwy utarg.</p>'),
                ('Kiedy na rynku pada zasięg',
                 '<p>Sprzedaż, wydawanie reszty i podsumowanie działają w samym telefonie. Tapkasa nigdzie się nie '
                 'loguje i niczego nie sprawdza w sieci, więc przeciążona sieć albo wyczerpany pakiet danych nie '
                 'zatrzymają sprzedaży w środku szczytu.</p>'),
                ('Kolejka po grzańca i zapiekanki',
                 '<p>Jeden telefon kasuje, drugi na wydawce pokazuje zamówienia z numerami i czyta je na głos. '
                 'Klient dostaje numer i nikt nie musi krzyczeć przez całe stoisko, kto co zamówił. Dwa iPhone’y '
                 'albo dwa telefony z Androidem łączą się bezpośrednio, bez Wi-Fi i bez danych komórkowych.</p>'),
                ('Wskazówki na mróz',
                 '<ul><li>Ceny warto zaokrąglić tak, żeby łatwo wydawać resztę: 10, 15, 20 zł.</li>'
                 '<li>Menu najlepiej przygotować w domu, w cieple, a najlepiej sprzedające się pozycje ustawić na '
                 'górze.</li>'
                 '<li>Przyda się powerbank. Ekran podczas sprzedaży nie gaśnie, a na mrozie bateria rozładowuje się '
                 'szybciej.</li>'
                 '<li>Przed pierwszą sobotą dobrze zapisać kopię zapasową do pliku.</li></ul>'),
            ],
            faq=[
                ('Czy zwrot kaucji wlicza się do dziennego limitu wersji darmowej?',
                 'Nie. Rachunek, którym tylko zwraca się kaucję, nie wlicza się do limitu 10 opłaconych rachunków '
                 'dziennie.'),
                ('Czy na jarmark wystarczy wersja darmowa?',
                 'Na małe stoisko z kilkoma sprzedażami dziennie tak. Przy dużym ruchu przyda się Tapkasa Pro: nowi '
                 'subskrybenci mają pierwsze 14 dni za darmo, co pokrywa dwa adwentowe weekendy. O zbliżającym się '
                 'limicie Tapkasa uprzedza wcześniej.'),
            ],
        ),
        club=dict(
            path='pl/festyn-szkolny/', card='Kasa na festyn szkolny i kiermasz',
            title='Kasa na festyn szkolny i kiermasz: obsłuży ją wolontariusz | Tapkasa',
            desc='Kasa w telefonie na festyn szkolny, kiermasz i imprezę stowarzyszenia: wolontariusz stuka '
                 'w kafelki, aplikacja liczy resztę, skarbnik dostaje podsumowanie w PDF. Bez rejestracji.',
            h1='Kasa na festyn szkolny, kiermasz i imprezę stowarzyszenia',
            eyebrow='Festyny, kiermasze, bale, imprezy OSP i rad rodziców',
            lede='Przy kasie zmieniają się wolontariusze, a wieczorem skarbnik chce wiedzieć, ile zebrano. Tapkasa '
                 'w telefonie pamięta ceny, liczy resztę i sama sumuje utarg. Bez rejestracji i bez szkolenia.',
            sections=[
                ('Kasę obsłuży każdy wolontariusz',
                 '<p>Pozycje to duże kolorowe kafelki, więc nikt nie szuka na liście ani nie liczy w pamięci. '
                 'Wystarczy dotknąć tego, o co prosi klient, wybrać Gotówka albo Karta i przy gotówce widać, ile '
                 'wydać reszty. Zmiana przy kasie to po prostu przekazanie telefonu.</p>'),
                ('Wieczorem dokładne podsumowanie dla skarbnika',
                 '<p>Podsumowanie pokazuje utarg łącznie, osobno gotówkę i karty oraz ile czego sprzedano. '
                 'Zestawienie sprzedaży można wysłać jako PDF skarbnikowi albo zarządowi. Po imprezie wybiera się '
                 '„Zamknięcie imprezy”: utarg trafia do archiwum, a następnym razem zaczyna się od zera.</p>'),
                ('Bez rejestracji, bez weryfikacji, bez prowizji',
                 '<p>Tapkasa nie wymaga rejestracji, numeru KRS ani konta bankowego i nie pobiera prowizji od '
                 'utargu. Pieniądze trafiają do własnej kasetki. Bez logowania dane zostają w telefonie używanym przy kasie.</p>'),
                ('Większa impreza: bufet i kuchnia osobno',
                 '<p>Na balu albo festynie jeden telefon może kasować przy bufecie, a drugi pokazywać zamówienia '
                 'w kuchni. Wystarczy do tego jedna subskrypcja Tapkasa Pro, którą nowi subskrybenci testują 14 dni '
                 'za darmo.</p>'),
            ],
            faq=[
                ('Czy na szkolny kiermasz wystarczy wersja darmowa?',
                 'Na małą imprezę tak: 10 opłaconych rachunków dziennie jest za darmo. Przy większej liczbie gości '
                 'warto wcześniej włączyć Tapkasa Pro, nowi subskrybenci mają 14 dni próby za darmo.'),
                ('Czy stowarzyszenie musi się rejestrować?',
                 'Nie. Tapkasę wystarczy pobrać i otworzyć. Nie trzeba zakładać konta i nic nie jest weryfikowane.'),
            ],
        ),
        # Loteria fantowa (raffle) from app version 1.4.0, see the note in texts_cs.py. Terms as in RF_I18N.pl.
        raffle=dict(
            path='pl/loteria-fantowa/', card='Loteria fantowa na festyn i bal',
            title='Loteria fantowa w telefonie: numery losów i losowanie nagród | Tapkasa',
            desc='Loteria fantowa na festyn szkolny, bal albo imprezę stowarzyszenia: losy sprzedaje się jak zwykłą '
                 'pozycję, Tapkasa nadaje im numery, losuje zwycięzców i pilnuje wydawania nagród.',
            h1='Loteria fantowa w telefonie: losy z numerami, losowanie i lista zwycięzców',
            eyebrow='Festyny szkolne, bale, imprezy OSP, kiermasze charytatywne',
            lede='Losy sprzedaje się przy tej samej kasie co bufet. Tapkasa nadaje każdemu sprzedanemu losowi numer, '
                 'losuje zwycięzców nagroda po nagrodzie, pokazuje numer dużymi cyframi dla całej sali i pilnuje, '
                 'które nagrody ktoś już odebrał.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'Loteria fantowa w Tapkasie: sprzedane losy, nagrody i losowanie'),
            sections=[
                ('Do czego służy loteria fantowa w Tapkasie',
                 '<p>Na festynie szkolnym, balu, imprezie OSP czy wieczorze charytatywnym loteria fantowa wygląda '
                 'zawsze podobnie: sponsorzy przynoszą fanty, przy wejściu albo przy bufecie sprzedaje się papierowe '
                 'losy, a później odbywa się losowanie. Tapkasa wprowadza w to porządek. Wie, ile losów sprzedano '
                 'i z jakimi numerami, które nagrody czekają jeszcze na losowanie i kto już odebrał wygraną.</p>'
                 '<p>Los to w Tapkasie zwykła pozycja menu. Sprzedaje się go tak jak napój albo ciasto, więc trafia '
                 'do utargu, podsumowania i zestawienia sprzedaży. Papierowe losy z numerami przygotowuje się samemu, '
                 'Tapkasa ich nie drukuje.</p>'),
                ('Jak przebiega loteria z Tapkasą',
                 '<ol><li>W Menu dotknąć Loteria fantowa i Włączyć loterię. W menu pojawi się pozycja Los na '
                 'loterię. Nazwę i cenę losu oraz pierwszy numer zmienia się w Ustawieniach loterii.</li>'
                 '<li>Wpisać nagrody: nazwę, liczbę sztuk i opcjonalnie fundatora. Przycisk Wkleić listę nagród '
                 'przyjmuje całą listę naraz. Każdy wiersz to jedna nagroda, liczbę sztuk wpisuje się na początku, '
                 'a fundatora po średniku, na przykład „3x Bon na kawę; Kawiarnia pod Lipą”. Gwiazdką oznacza się '
                 'nagrodę główną, losowaną na końcu.</li>'
                 '<li>Sprzedawać losy. Po zapłacie Tapkasa pokazuje numery sprzedanych losów, na przykład nr 1 do 3, '
                 'a sprzedający wydaje papierowe losy z tymi samymi numerami. Numery idą po kolei od pierwszego '
                 'numeru, który ustawia się zgodnie z bloczkiem losów.</li>'
                 '<li>Losować. Po dotknięciu Losuj Tapkasa losuje numer dla kolejnej nagrody. Nagrody idą '
                 'w kolejności listy, nagroda główna na końcu, a przyciskiem Losować inną nagrodę można kolejność '
                 'zmienić. Każdy los wygrywa najwyżej raz.</li>'
                 '<li>Gdy zwycięzca się nie zgłasza, wystarczy dotknąć Zwycięzcy nie ma, losuj ponownie. Jego numer '
                 'zostaje w wynikach jako nieobecny i nie jest losowany ponownie.</li>'
                 '<li>Pokazać duży numer wyświetla wylosowany numer na całym ekranie, żeby widziała go cała '
                 'sala.</li>'
                 '<li>Sprawdzić los: po wpisaniu numeru Tapkasa mówi, czy los wygrał, co wygrał i czy nagroda została '
                 'już wydana.</li>'
                 '<li>Przy wydawaniu nagród dotyka się Wydać przy zwycięzcy. Przy liście zwycięzców widać, ile '
                 'nagród już wydano.</li>'
                 '<li>Na koniec listę zwycięzców można udostępnić jako tekst albo zapisać jako PDF do druku, na '
                 'tablicę ogłoszeń albo dla zarządu.</li></ol>'),
                ('Wygrana od razu: los sprawdzony na miejscu',
                 '<p>Zamiast losowania na koniec imprezy można w Ustawieniach loterii wybrać Wygraną od razu. '
                 'Wpisuje się pierwszy i ostatni numer losu i dotyka Ustalić numery wygrywające. Tapkasa z góry '
                 'losuje numer wygrywający dla każdej nagrody, z całego zakresu, także spośród losów, które dopiero '
                 'zostaną sprzedane. Gdy numery nadaje Tapkasa, zaraz po zapłacie pokazuje, czy któryś ze '
                 'sprzedanych losów wygrywa, a kupujący od razu odbiera nagrodę. Każdy inny los sprawdza się po '
                 'numerze.</p>'
                 '<p>Numery wygrywające można ustalić od nowa tylko po potwierdzeniu i ma to sens tylko przed '
                 'ogłoszeniem listy zwycięzców. Gdy zwycięzcy są już ustaleni, rodzaju loterii nie można zmienić.</p>'),
                ('Gotowe bloczki losów albo kilka kas',
                 '<p>Numery losów nadaje tylko jedno urządzenie, to, na którym prowadzi się loterię. Przy '
                 'sprzedaży gotowych, wydrukowanych bloczków albo gdy losy sprzedaje też druga kasa, nadawanie '
                 'numerów należy wyłączyć w Ustawieniach loterii. Przed losowaniem wpisuje się wtedy sprzedane '
                 'zakresy numerów, na przykład 1 do 150 i 301 do 342. Bez zakresów Tapkasa losuje od pierwszego '
                 'numeru według liczby losów na rachunkach.</p>'),
                ('Co jest za darmo',
                 '<p>Loteria z najwyżej 10 sztukami nagród jest za darmo. Liczą się sztuki, więc „3x Bon” to trzy. '
                 'Z Tapkasa Pro albo z aktywnym karnetem na imprezę można dodać dowolnie wiele nagród. Losowania, '
                 'sprawdzania losów ani wydawania nagród Tapkasa nigdy nie blokuje, limit dotyczy tylko dodawania '
                 'nagród.</p>'
                 '<p>Sprzedaż losów to zwykła płatność, więc w wersji darmowej liczy się do 10 opłaconych rachunków '
                 'dziennie. Jeden rachunek może zawierać dowolnie wiele losów. Na cały wieczór sprzedaży losów '
                 'zwykle lepiej sprawdza się Tapkasa Pro albo karnet na imprezę: jednorazowy zakup w aplikacji, '
                 'który odblokowuje Pro na tym urządzeniu na 72 godziny.</p>'),
                ('Czego loteria w Tapkasie nie robi',
                 '<ul><li>Numery losów nadaje tylko jedno urządzenie. Drugie urządzenie sprzeda losy, ale nie nada '
                 'im numerów. Ekran loterii o tym przypomina.</li>'
                 '<li>Loteria jest zapisana tylko na tym urządzeniu. Nie synchronizuje się i nie przenosi na '
                 'sparowany telefon, ale jest częścią kopii zapasowej danych.</li>'
                 '<li>To pomoc przy loterii z papierowymi losami na miejscu. Tapkasa nie sprzedaje losów przez '
                 'internet, nie drukuje ich, nie jest organizatorem ani operatorem loterii i niczego nie '
                 'wypłaca. Losuje się nagrody, które organizator wydaje na miejscu.</li>'
                 '<li>Zasady loterii różnią się w zależności od kraju i gminy. Za ewentualne zgłoszenie lub '
                 'zezwolenie odpowiada organizator.</li></ul>'),
            ],
            faq=[
                ('Od której wersji Tapkasa ma loterię fantową?',
                 '%AVAIL% Domyślnie jest wyłączona i włącza się ją w Menu.'),
                ('Czy losowanie jest uczciwe?',
                 'Tapkasa losuje kryptograficznym generatorem liczb losowych urządzenia, bez faworyzowania '
                 'którychkolwiek numerów. Losuje spośród wszystkich sprzedanych losów, które jeszcze nie wygrały ani '
                 'nie odpadły. Każdy los wygrywa najwyżej raz, a los nieobecnego zwycięzcy nie jest losowany '
                 'ponownie.'),
                ('Co, jeśli sprzedaż losów trzeba cofnąć?',
                 'Gdy rachunek z losami zostanie otwarty do poprawy albo usunięty, numery z ostatniej sprzedaży '
                 'wracają i są nadawane ponownie. Numery ze starszej sprzedaży tracą ważność i odpadają '
                 'z losowania.'),
                ('Czy loteria kończy się z zamknięciem imprezy?',
                 'Nie. Zamknięcie imprezy nie kończy loterii; numery losów, nagrody i zwycięzcy zostają. Na koniec '
                 'wystarczy dotknąć Zakończyć loterię. Tapkasa wypisze nagrody jeszcze niewylosowane albo niewydane '
                 'i po potwierdzeniu usunie loterię razem z pozycją losu w menu. Rachunki i utarg zostają.'),
                ('Czy na loterię fantową potrzebne jest zgłoszenie?',
                 'Tapkasa tego nie ocenia. Zasady loterii różnią się w zależności od kraju i gminy, a za ewentualne '
                 'zgłoszenie lub zezwolenie odpowiada organizator. Warto sprawdzić to z wyprzedzeniem.'),
            ],
        ),
    ),
)

# Strona generatora losów (tapkasa/raffle-tickets.js). Słowa według podpowiedzi Google z 7.12.2026, zob.
# RAFFLE-KEYWORDS.md. Budowa jak w texts_en.py.
T['tickets'] = dict(
    path='pl/losy-na-loterie-do-druku/', card='Losy na loterię fantową do druku',
    title='Losy na loterię fantową do druku: z numerami, PDF za darmo | Tapkasa',
    desc='Losy na loterię fantową za darmo: wpisz nazwę imprezy, wybierz numery i wydrukuj numerowane losy '
         'z odcinkiem albo zapisz je jako PDF. A4 i Letter, prosto w przeglądarce.',
    h1='Losy na loterię fantową do druku: z numerami i odcinkiem',
    lede='Wpisz nazwę loterii, wybierz pierwszy i ostatni numer i drukuj. Każdy los dostaje własny numer, a odcinek '
         'powtarza go do losowania. Za darmo, bez rejestracji i nic nie opuszcza przeglądarki.',
    rules='Przed sprzedażą losów sprawdź lokalne zasady dotyczące loterii fantowych.',
    form=dict(
        g_text='Tekst na losie', ev='Nazwa imprezy lub loterii', org='Organizator (opcjonalnie)',
        when='Data i miejsce (opcjonalnie)', price='Cena losu (opcjonalnie)', g_no='Numery',
        **{'from': 'Pierwszy numer'}, to='Ostatni numer', prefix='Prefiks lub litera serii (opcjonalnie)',
        pad='Wszystkie numery tej samej długości (001, 002, 003)', g_layout='Układ', layout='Losów na stronę',
        layouts={5: '5 dużych losów na stronę', 10: '10 losów na stronę', 20: '20 małych losów na stronę'},
        stub='Odcinek z tym samym numerem', lines='Linie na imię i telefon na odcinku',
        blanks='Puste losy (bez wygranej)',
        blanks_help='Do loterii, w której każdy los wygrywa albo jest pusty: numery powyżej to losy wygrywające, '
                    'a puste drukują się po nich. Przy zwykłym losowaniu zostaw 0.',
        print='Drukuj lub zapisz jako PDF', reset='Wróć do przykładu',
        noscript='Generator potrzebuje JavaScriptu. Włącz go, żeby przygotować losy.',
        preview='Podgląd pierwszej strony',
        preview_note='Pasuje na A4 i US Letter. W oknie drukowania zostaw skalę 100%.'),
    ex=dict(ev='Loteria fantowa na festynie szkolnym', org='Rada Rodziców', when='5 czerwca 2027, boisko szkolne',
            price='Cena losu 5 zł'),
    ui=dict(no='nr', name='Imię', phone='Telefon', blank='Pusty los', status='Losy: {n} · Strony: {p}',
            err_num='Wpisz liczby całkowite od 0 do 999999.',
            err_range='Ostatni numer nie może być mniejszy niż pierwszy.',
            err_cap='Najwyżej 2000 losów naraz, razem z pustymi. Resztę wydrukuj w kolejnej partii, na przykład '
                    'od 2001.'),
    sections=[
        ('Jak wydrukować i pociąć losy',
         '<ul><li>Kliknij Drukuj lub zapisz jako PDF. Przeglądarka drukuje na papierze wybranym w oknie drukowania, '
         'A4 albo US Letter. Zostaw skalę 100% i wyłącz dopasowanie do strony.</li>'
         '<li>Potrzebujesz pliku? Jako drukarkę wybierz Zapisz jako PDF. Wydrukujesz go później albo zaniesiesz do '
         'punktu ksero.</li>'
         '<li>Tnij wzdłuż linii przerywanych. Linia kropkowana oddziela odcinek: przegnij ją kilka razy przed '
         'imprezą, a odcinek ładnie się oderwie.</li>'
         '<li>Grubszy papier (120 do 160 g/m²) lepiej leży w dłoni, a inny kolor papieru na każdy wieczór lub cenę '
         'losu zapobiega pomyłkom.</li>'
         '<li>Potrzebujesz ponad 2000 losów? Drukuj partiami: 1 do 2000, potem 2001 do 4000.</li></ul>'),
        ('Losy na loterię fantową z pustymi losami',
         '<p>Na wielu loteriach fantowych nie ma losowania: kupujący rozwija los i od razu widzi, czy wygrał. Wtedy '
         'wpisz losy wygrywające jako zakres numerów, na przykład 1 do 60 dla 60 fantów, oraz liczbę pustych losów, '
         'na przykład 440. Puste losy mają nazwę imprezy i zamiast numeru napis „Pusty los”, bez odcinka. Wszystkie '
         'losy potnij, złóż i dobrze wymieszaj w pudełku albo w bębnie.</p>'),
    ],
    app=('Wydrukowane losy a loteria w Tapkasie',
         '<p>Tapkasa to nasza aplikacja kasowa na stoiska, festyny szkolne i imprezy stowarzyszeń. Prowadzi też '
         'loterię fantową: losy sprzedaje się przy kasie jak każdą inną pozycję, Tapkasa losuje zwycięskie numery '
         'nagroda po nagrodzie i pilnuje, które nagrody zostały już odebrane. Losów Tapkasa nie drukuje, papierowe '
         'przygotujesz na tej stronie.</p>'
         '<p>Sprzedaż przy jednej kasie: w Ustawieniach loterii ustaw pierwszy numer na pierwszy numer '
         'wydrukowanych losów. Po każdej płatności Tapkasa pokazuje numery sprzedanych losów, a Ty wydajesz losy '
         'z tymi samymi numerami. Sprzedaż wcześniej albo przy kilku kasach: wyłącz nadawanie numerów '
         'w Ustawieniach loterii i przed losowaniem wpisz sprzedane zakresy numerów, na przykład 1 do 150 i 301 do '
         '342. Zostaw prefiks pusty, jeśli losy mają mieć dokładnie te numery, z którymi pracuje Tapkasa.</p>'
         '<p>%AVAIL% <a href="%RAFFLE%">Jak działa loteria fantowa w Tapkasie</a></p>'),
    faq=[
        ('Czy generator losów jest darmowy?',
         'Tak. Bez rejestracji i bez znaku wodnego. Losy powstają w Twojej przeglądarce i nic nie jest wysyłane. '
         'Formularz zapamiętuje tylko ta przeglądarka, więc możesz wrócić i dodrukować kolejne.'),
        ('Jak zapisać losy jako PDF?',
         'Kliknij Drukuj lub zapisz jako PDF i w oknie drukowania wybierz jako drukarkę Zapisz jako PDF (w Windows '
         'działa też Microsoft Print to PDF).'),
        ('Czy losy zmieszczą się na A4 i na Letter?',
         'Tak. Każda strona losów ma 186 × 250 mm, więc mieści się na A4 i na amerykańskim formacie Letter. Papier '
         'wybierz w oknie drukowania, a skalę zostaw na 100%. Żaden los nie jest dzielony na dwie strony.'),
        ('Ile losów wydrukuję naraz?',
         'Do 2000 losów w jednej partii, numery do 999999. Przy większej loterii zacznij kolejną partię od '
         'następnego numeru. Przy 20 małych losach na stronę zakres 1 do 1000 zajmuje 50 stron.'),
        ('Czy kupujący może wpisać na odcinku swoje imię?',
         'Tak. Włącz linie na imię i telefon, a odcinek dostanie dwie linie do wypełnienia. Odcinki trzymaj '
         'w pudełku, a będziesz wiedzieć, do kogo zadzwonić, gdy zwycięzca poszedł już do domu.'),
    ],
)
