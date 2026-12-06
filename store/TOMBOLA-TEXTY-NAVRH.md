# Tapkasa 1.4.0: návrh textů obchodů s tombolou

Stav: **návrh, nic není nahráno, odesláno ani založeno.** Sepsáno 6. 12. 2026 ve větvi `tapkasa-tombola-store`
(z `tapkasa-tombola`, f4c81dc). Zdroj textů je `store/meta/<jazyk>.mjs`, vlastní produktové stránky jsou
v `store/meta/cpp.mjs`, poznámky pro recenzi v `store/review-notes.md`. Počty znaků jsou po znacích (Unicode),
stejně jako v `store/tool/check-meta.mjs`; kontrola `node store/tool/check-meta.mjs` hlásí „Vše v pořádku.“

Všechna tvrzení o tombole odpovídají kódu v `tapkasa/index.html` (slovník `RF_I18N`, `RF_FREE = 10`,
`rfCanAdd`, `rfDraw`, `rfAfterSale`) a kapitole „Tombola (od 1.4.0)“ v `tapkasa/README.md`. Termíny jsou
převzaté z aplikace: tombola/los/slosování, raffle/ticket/draw, Tombola/Los/Ziehung, tombola/billet/tirage/lot,
rifa/papeleta/sorteo, lotteria/biglietto/estrazione, loteria fantowa/los/losowanie, rifa/bilhete/sorteio,
tombola/žreb/žrebovanie. Texty nic neříkají o zákonnosti, o účtu ani o synchronizaci.

## Co se mění (přehled)

1. **Popis**: v každém jazyce nová sekce o tombole za sekcí přehledu a uzávěrky. Uvádí limit zdarma (10 cen,
   s Tapkasa Pro nebo pasem na akci bez omezení) a jednu větu, že jde o pomůcku k papírovým losům na místě,
   která nic neprodává online a nic nevyplácí.
2. **Čeština navíc**: všechny tři změny z `store/EET-TEXTY-NAVRH.md` (sekce EET 2.0, nová odrážka v CO TAPKASA
   NENÍ, doplněná odrážka ve VAŠE DATA JSOU VAŠE). Český popis níže je tedy jediný společný návrh s EET
   i tombolou; `EET-TEXTY-NAVRH.md` tím pro popis a klíčová slova přestává platit.
3. **Klíčová slova App Store**: v každém locale tombolové výrazy místo nejslabších slov. Slova vlastních stránek,
   které už existují (`cs-spolky`: spolek, školní, ples, akce; `de-weihnachtsmarkt`: glühwein, punsch;
   `de-vereinsfest`: vereinsfest, festkasse, basar; `us-bake-sale`: fundraiser, concession, tally), zůstala,
   jinak by o ně stránky přišly.
4. **Propagační text** `promoBall` (plesová sezóna, leden až březen) vedle `promoXmas` a `promoYear`. Nahrává se
   přepínačem `--season ball` (doplněno do `store/meta/index.mjs`, `store/tool/asc-meta.mjs`
   a `store/tool/check-meta.mjs`); výchozí sezóna podle data se nemění, `ball` se volí jen ručně a až s 1.4.0
   v prodeji. Propagační text jde měnit bez nové verze.
5. **Čtyři vlastní produktové stránky** v `store/meta/cpp.mjs`, všechny s `minVersion: '1.4.0'`. V App Store
   Connect nejsou založené.
6. **Snímky** pro tyto stránky: průběh v `store/shots/cpp-data.mjs`, pomocné kroky v `store/shots/cpp-shots.mjs`.
7. **Poznámky pro recenzi**: anglický blok pro 1.4.0 v `store/review-notes.md`.

## Klíčová slova: zdůvodnění výměn

- **cs** (vychází z EET návrhu): přibyla `tombola`, `losy`, `losování` (tvary, které lidé hledají: „losy do tomboly“, „losování“); proti EET návrhu
  vypadla `svařák` (vánoční, v plesové sezóně nehledané), `záloha` a `výdej` (popisují funkce, ne to, co lidé
  hledají). Z EET návrhu zůstala `eet`, `evidence`, `tržeb`, `2027`, `zdarma`. `ples` zůstává stránce `cs-spolky`.
- **sk**: přibyla `tombola`, `žreb`, `žrebovanie`; vypadla `pohár` (zdvojuje `záloha`), `hody` a `burza`
  (úzké příležitosti), `bufet`.
- **en-US**: přibyla `raffle`, `ticket`, `draw`, `prize`; vypadla `simple` a `tracker` (obecná, bez záměru),
  `order` a `queue` (funkce, ne hledaný výraz). `50/50` záměrně ne: 50/50 raffle je peněžní výhra z banku,
  aplikace nic nevyplácí a recenze by to mohla číst jako hazard.
- **en-GB**: přibyla `tombola`, `raffle`, `prize`, `draw` (britské „tombola“ a „prize draw“, `tombola` platí
  i pro Německo a Rakousko, kde se en-GB indexuje); vypadla `car` a `boot` (car boot sale, mimo sezónu),
  `register` (Britové říkají till), `kassieren` (nejslabší z německých slov).
- **de**: přibyla `tombola`, `los`, `ziehung`, `ball`; vypadla `kassa` (rakouský tvar, pokrývá ho `kasse`
  v názvu jen částečně), `kassen`, `app`, `einfache` (obecná výplňová slova).
- **fr**: přibyla `tombola`, `tirage`, `lot`; vypadla `gobelet` (pokrývá `consigne`), `commandes`, `club`.
- **es**: přibyla `rifa`, `sorteo`, `papeleta`; vypadla `pedidos`, `vasos`, `depósito`.
- **it**: přibyla `lotteria`, `estrazione`; vypadla `ordini`, `bicchiere` (pokrývá `cauzione`), `vendite`.
- **pl**: přibyla `loteria`, `fantowa`, `losowanie`; vypadla `zamówienia`, `kolejka`, `kubek` (pokrývá `kaucja`).
- **pt**: přibyla `rifa`, `sorteio`, `bilhete`; vypadla `venda` (zdvojuje `vendas`), `copo` (pokrývá `caução`),
  `tasquinha`.

## Co jsem z popisů vyškrtal (aby se vešla tombola)

- **cs** (po přidání EET a tomboly 4237 znaků): „• Špatně uložený účet vrátíte jedním ťuknutím zpět.“,
  „• V přehledu vidíte zvlášť zálohy vybrané a vrácené.“, „• Výdej umí nové objednávky číst nahlas.“ (říká už
  úvod), „• Výpadek signálu prodej nezastaví.“ (říká úvod i sekce EET) a ze ZDARMA A PRO věta „Když zrovna nemáte
  signál, rozpracovaný účet dokončíte i tak a jednou dostanete rezervu 10 plateb navíc.“
- **de** (4167): „• Falsch gespeichert? Ein Tipp macht den letzten Bon rückgängig.“, „• In der Übersicht stehen
  eingenommenes und ausgezahltes Pfand getrennt.“, „• Die Ausgabe kann neue Bestellungen vorlesen.“, „• Fällt
  das Netz aus, verkaufen Sie weiter.“
- **fr** (4310): „• Une erreur ? Un appui annule la dernière addition.“, „• Le bilan affiche séparément les consignes
  encaissées et celles rendues aux clients.“, „• Le comptoir peut lire les nouvelles commandes à voix haute.“,
  „• Une coupure de réseau n’arrête pas la vente.“ a v GRATUIT ET PRO věta o rezervě 10 plateb bez signálu.
- **pl** (4050): „• Wydawka może odczytywać nowe zamówienia na głos.“, „• Brak zasięgu nie zatrzymuje sprzedaży.“
- sk, en-US, en-GB, es, it, pt: bez škrtů. Pozor, es (3995/3997) a it (3985/3987) jsou těsně pod limitem,
  en-US má 3968: jakákoli další úprava tam potřebuje škrt.

## Vlastní produktové stránky (store/meta/cpp.mjs)

| klíč | locale | název (interní) | klíčová slova | propagační text |
|---|---|---|---|---|
| `cs-tombola-ples` | cs | Tombola na ples | tombola, losy, losování | 162 znaků |
| `de-tombola` | de-DE | Tombola für Ball und Verein | tombola, los, ziehung, ball | 162 |
| `us-raffle` | en-US | Raffle & fundraiser | raffle, ticket, draw, prize | 163 |
| `gb-tombola` | en-GB | Tombola & prize draw | tombola, raffle, prize, draw | 165 |

Každé slovo je jen na jedné stránce daného locale a je v poli klíčových slov z kroku výše. Apple ale dovolí
přiřadit jen slova z pole **poslední schválené verze**, takže klíčová slova těchto stránek půjdou přiřadit až po
schválení 1.4.0 (`minVersion` to v `asc-cpp.mjs` hlídá). Česká záloha stránek de, us a gb je `cs-tombola-ples`.
`fundraiser` u americké stránky není, patří stránce `us-bake-sale`; `vereinsfest` u německé také ne
(`de-vereinsfest`).

Propagační texty stránek:

- cs: „Tombola na ples: losy prodáte u kasy, aplikace jim přidělí čísla a na konci vylosuje výherce cenu po ceně,
  hlavní cenu naposled. Výherní listinu vytisknete z PDF.“
- de: „Tombola beim Ball oder Vereinsfest: Lose an der Kasse verkaufen, die App vergibt die Nummern und zieht die
  Gewinner, den Hauptgewinn zuletzt. Gewinnliste als PDF.“
- en-US: „Raffle at your fundraiser? Sell paper tickets at the table, the app numbers them and draws the winners
  prize by prize. Winners list as text or PDF. Works offline.“
- en-GB: „Tombola, raffle or prize draw at the fete? Sell paper tickets at the till, the app numbers them and draws
  the winners prize by prize, main prize last. Works offline.“

## Snímky stránek

Pět obrazovek na stránku ze skutečné aplikace: losování s výherním číslem (`rf-draw`), čísla losů po zaplacení
(`rf-sold`), výherní listina s předáním (`rf-wins`), seznam cen s dárci (`rf-prizes`), velké číslo pro sál
(`rf-big`). Ukázková data: Hasičský ples (Kč), Feuerwehrball (EUR), Spring fundraiser (USD), Spring fair (GBP),
59 prodaných losů, 8 kusů cen, jednou „výherce tu není“, pět cen předaných. Výherní čísla jsou náhodná (losuje
skutečná aplikace), při každém nafocení jiná.

Nafoceno 6. 12. 2026 (snímky jsou jen v dočasné složce mimo repozitář, ne na T7). Sady pro iPhone 6,9" jsou
v pořádku ve všech čtyřech jazycích. **Sada pro iPad 13" se nedá použít**: aplikace má na širokém displeji chybu
rozložení, v seznamu cen se dárce zúží na pár písmen („Hig…“, „The…“) a prvky řádku se přeskládají, a velké
číslo pro sál není přes celou obrazovku, jen úzký sloupec uprostřed. Je to chyba v `tapkasa/index.html` (CSS
tomboly pro tablet), ne ve snímcích; před vydáním 1.4.0 ji opravit, jinak ji uvidí i uživatelé iPadů a tabletů.

Snímky vznikly bez playwright-core (na tomto Macu není a nic se nestahovalo): přes náhradní ovladač nainstalovaného
Google Chrome (DevTools protokol přes rouru, všechny síťové požadavky stránky blokované). Ovladač není součástí
repozitáře. Výchozí složka snímků je na disku T7, který při práci
nebyl připojený; snímky jsou proto mimo repozitář a pro nahrání je potřeba je nafotit znovu s připojeným T7
(`node store/shots/cpp-shots.mjs --pages cs-tombola-ples,de-tombola,us-raffle,gb-tombola`).

## Otázky pro Davida

1. **Souhlas s textem**: popisy, klíčová slova a poznámky pro recenzi se nahrávají jen s novou verzí, tedy
   s odesláním 1.4.0. Potřebuji větu se jménem aplikace a verzí, např. „Tapkasa 1.4.0: texty obchodů
   s tombolou a EET podle TOMBOLA-TEXTY-NAVRH.md ano“.
2. **Podtitul**: český podtitul v `meta/cs.mjs` je vánoční („Vánoční trh, jarmark, festival“), živý je podle
   EET návrhu „Kasa na trh, festival i bar“. Pro leden až březen by se hodil plesový (např. „Ples, tombola,
   jarmark, festival“, 29 znaků); podtitul se ale mění jen s verzí a pak by `ples`/`tombola` musely z klíčových
   slov ven. Nechávám beze změny, rozhodnutí na vás.
3. **Vánoční slova**: z češtiny vypadl `svařák`, ze slovenštiny ne (`varené`, `víno`). Před příštími Vánoci je
   bude potřeba vrátit novou verzí.
4. **Pas na akci**: tombola ho zmiňuje (stejně jako aplikace a Co je nového), sekce ZDARMA A PRO o pasu
   v žádném jazyce nic neříká. Doplnit jednou větou?
5. **`los` a `losy`**: v češtině jsem použil tvar z aplikace `los`; lidé spíš píšou „losy do tomboly“
   a „losování“. Chcete místo `los` a `slosování` tvary `losy` a `losování`? (Totéž `lot`/`lots` ve francouzštině.)
6. **Propagační text `promoBall`**: nahrát až po vydání 1.4.0 (`node store/tool/asc-meta.mjs --promo-only
   --season ball --go`, jen s vaším ano) a koncem března vrátit `--season year`.
7. **Recenze, odstavec o účtu**: tvrdí, že přihlášení je na serveru vypnuté. Ověřil jsem jen kód, ne server
   (pracoval jsem offline). Před odesláním ověřit odpověď `/v1/config`.
8. **Krátký popis Google Play** zůstává sezónní (vánoční/celoroční), plesový jsem nedělal. Chcete i ten?

---

# Texty po jazycích

## cs (App Store cs)

Klíčová slova (100/100):

```
eet,evidence,tržeb,2027,tombola,losy,losování,spolek,školní,akce,ples,zdarma,offline,objednávky,punč
```

- Dnes (97): `kasa,mobilní,svařák,punč,záloha,spolek,školní,akce,bufet,výdej,objednávky,offline,tržba,trhy,ples`
- Přibyla: `eet`, `evidence`, `tržeb`, `2027`, `tombola`, `losy`, `losování`, `zdarma`
- Vypadla: `kasa`, `mobilní`, `svařák`, `záloha`, `bufet`, `výdej`, `tržba`, `trhy`

Propagační text na plesovou sezónu, `promoBall` (164/170):

> Ples, tombola a bar: losy prodáte jako běžnou položku, aplikace jim přidělí čísla a na konci vylosuje výherce, hlavní cenu naposled. Bez registrace i bez internetu.

Sekce popisu:

```
TOMBOLA NA PLES A SPOLKOVOU AKCI
• Losy prodáváte jako běžnou položku. Aplikace jim přidělí čísla a po zaplacení ukáže, které lístky podat.
• Na konci akce vylosuje výherce cenu po ceně, hlavní cenu naposled. Výherce v sále není? Losujete znovu.
• Výherní číslo ukáže velké pro celý sál.
• Umí i okamžitou výhru a kontrolu losu podle čísla.
• Předání cen odškrtáváte, výherní listinu sdílíte jako text nebo vytisknete z PDF.
• Zdarma až 10 cen, s Tapkasa Pro nebo pasem na akci bez omezení.
• Tapkasa je pomůcka pro tombolu s papírovými losy na místě. Losy neprodává online a nic nevyplácí.
```

Délka popisu: App Store 3005 → 3950, Google Play 3007 → 3952 (limit 4000).

## sk (App Store sk)

Klíčová slova (99/100):

```
kasa,punč,varené,víno,záloha,trhy,tombola,žreb,žrebovanie,výdaj,objednávky,offline,tržba,škola,ples
```

- Dnes (98): `kasa,punč,varené,víno,záloha,pohár,trhy,hody,burza,bufet,výdaj,objednávky,offline,tržba,škola,ples`
- Přibyla: `tombola`, `žreb`, `žrebovanie`
- Vypadla: `pohár`, `hody`, `burza`, `bufet`

Propagační text na plesovou sezónu, `promoBall` (164/170):

> Ples, tombola a bar: žreby predáte ako bežnú položku, aplikácia im pridelí čísla a na konci vyžrebuje výhercov, hlavnú cenu naposledy. Bez registrácie aj internetu.

Sekce popisu:

```
TOMBOLA NA PLES A SPOLKOVÚ AKCIU
• Žreby predávate ako bežnú položku. Aplikácia im pridelí čísla a po zaplatení ukáže, ktoré lístky podať.
• Na konci akcie vyžrebuje výhercov cenu po cene, hlavnú cenu naposledy. Výherca v sále nie je? Žrebujete znova.
• Výherné číslo ukáže veľké pre celú sálu.
• Zvláda aj okamžitú výhru a kontrolu žrebu podľa čísla.
• Odovzdanie cien odškrtávate, výhernú listinu zdieľate ako text alebo vytlačíte z PDF.
• Zadarmo do 10 cien, s Tapkasa Pro alebo pasom na akciu bez obmedzenia.
• Tapkasa je pomôcka pre tombolu s papierovými žrebmi na mieste. Žreby nepredáva online a nič nevypláca.
```

Délka popisu: App Store 3067 → 3686, Google Play 3069 → 3688 (limit 4000).

## en-US (App Store en-US)

Klíčová slova (98/100):

```
vendor,market,stall,concession,stand,farmers,pos,offline,fundraiser,tally,raffle,ticket,draw,prize
```

- Dnes (100): `simple,vendor,market,stall,concession,stand,farmers,tracker,pos,offline,order,queue,fundraiser,tally`
- Přibyla: `raffle`, `ticket`, `draw`, `prize`
- Vypadla: `simple`, `tracker`, `order`, `queue`

Propagační text na plesovou sezónu, `promoBall` (161/170):

> School fundraiser, club night or gala? Sell raffle tickets as an item: the app numbers them and draws the winners prize by prize, main prize last. Works offline.

Sekce popisu:

```
RAFFLE
• Sell raffle tickets as a normal item. The app numbers them and shows which tickets to hand over after payment.
• At the end of the event it draws the winners prize by prize, the main prize last. Winner not here? Draw again.
• Show the winning number big for the whole room.
• Instant win mode and a ticket check by number.
• Tick off each prize as it is handed over; share the winners list as text or print it as a PDF.
• Free for up to 10 prizes, unlimited with Tapkasa Pro or an event pass.
• Tapkasa is a helper for raffles with paper tickets on site. It sells no tickets online and pays nothing out.
```

Délka popisu: App Store 3354 → 3968, Google Play 3352 → 3966 (limit 4000).

## en-GB (App Store en-GB)

Klíčová slova (97/100):

```
cash,pos,fete,bake,sale,school,tombola,raffle,prize,draw,vereinskasse,wechselgeld,rückgeldrechner
```

- Dnes (99): `cash,register,pos,fete,bake,sale,car,boot,school,vereinskasse,wechselgeld,rückgeldrechner,kassieren`
- Přibyla: `tombola`, `raffle`, `prize`, `draw`
- Vypadla: `register`, `car`, `boot`, `kassieren`

Propagační text na plesovou sezónu, `promoBall` (167/170):

> Ball, quiz night or school fete? Sell raffle or tombola tickets at the till: the app numbers them and draws the winners prize by prize, main prize last. Works offline.

Sekce popisu:

```
RAFFLE, TOMBOLA OR PRIZE DRAW
• Sell raffle tickets as a normal item. The app numbers them and shows which tickets to hand over after payment.
• At the end of the event it draws the winners prize by prize, the main prize last. Winner not here? Draw again.
• Show the winning number big for the whole room.
• Instant win mode and a ticket check by number.
• Tick off each prize as it is handed over; share the winners list as text or print it as a PDF.
• Free for up to 10 prizes, unlimited with Tapkasa Pro or an event pass.
• Tapkasa is a helper for raffles with paper tickets on site. It sells no tickets online and pays nothing out.
```

Délka popisu: App Store 3190 → 3827, Google Play 3188 → 3825 (limit 4000).

## de (App Store de-DE)

Klíčová slova (98/100):

```
festkasse,vereinsfest,marktstand,glühwein,basar,flohmarkt,rückgeld,punsch,tombola,los,ziehung,ball
```

- Dnes (99): `festkasse,vereinsfest,marktstand,glühwein,basar,flohmarkt,rückgeld,kassa,punsch,kassen,app,einfache`
- Přibyla: `tombola`, `los`, `ziehung`, `ball`
- Vypadla: `kassa`, `kassen`, `app`, `einfache`

Propagační text na plesovou sezónu, `promoBall` (169/170):

> Ball, Fasching oder Vereinsfest: Lose wie einen Artikel verkaufen, die App nummeriert sie und zieht am Ende die Gewinner, den Hauptgewinn zuletzt. Ohne Konto, ohne Netz.

Sekce popisu:

```
TOMBOLA FÜR BALL UND VEREINSFEST
• Lose verkaufen Sie wie einen normalen Artikel. Die App nummeriert sie und zeigt nach dem Bezahlen, welche Lose Sie ausgeben.
• Am Ende zieht sie die Gewinner Gewinn für Gewinn, den Hauptgewinn zuletzt. Gewinner nicht da? Neu ziehen.
• Die Gewinnnummer zeigen Sie groß für den ganzen Saal.
• Auch Sofortgewinn und Losprüfung nach Nummer.
• Die Gewinnausgabe haken Sie ab, die Gewinnliste teilen Sie als Text oder drucken sie als PDF.
• Kostenlos bis 10 Gewinne, mit Tapkasa Pro oder Event-Pass ohne Grenze.
• Tapkasa ist eine Hilfe für eine Tombola mit Papierlosen vor Ort. Die App verkauft keine Lose online und zahlt nichts aus.
```

Délka popisu: App Store 3501 → 3938, Google Play 3499 → 3936 (limit 4000).

## fr (App Store fr-FR)

Klíčová slova (96/100):

```
buvette,association,enregistreuse,brocante,vide-grenier,consigne,monnaie,fête,tombola,tirage,lot
```

- Dnes (100): `buvette,association,enregistreuse,brocante,vide-grenier,consigne,gobelet,commandes,monnaie,fête,club`
- Přibyla: `tombola`, `tirage`, `lot`
- Vypadla: `gobelet`, `commandes`, `club`

Propagační text na plesovou sezónu, `promoBall` (167/170):

> Bal, soirée d’association ou kermesse : vendez les billets de tombola comme un article, l’app les numérote et tire les gagnants, le gros lot en dernier. Sans internet.

Sekce popisu:

```
TOMBOLA
• Les billets se vendent comme un article normal. L’application les numérote et indique après le paiement quels billets remettre.
• En fin de soirée, elle tire les gagnants lot par lot, le gros lot en dernier. Gagnant absent ? Tirez à nouveau.
• Le numéro gagnant s’affiche en grand pour toute la salle.
• Gain immédiat et vérification d’un billet par numéro.
• La remise des lots se coche, la liste des gagnants se partage en texte ou s’imprime en PDF.
• Gratuit jusqu’à 10 lots, sans limite avec Tapkasa Pro ou un pass événement.
• Tapkasa est une aide pour les tombolas avec billets papier sur place : aucun billet vendu en ligne, rien n’est versé.
```

Délka popisu: App Store 3649 → 3917, Google Play 3649 → 3917 (limit 4000).

## es (App Store es-ES)

Klíčová slova (94/100):

```
registradora,mercadillo,navideño,feria,fiestas,barra,caseta,cobrar,cambio,rifa,sorteo,papeleta
```

- Dnes (96): `registradora,mercadillo,navideño,feria,fiestas,barra,caseta,cobrar,cambio,pedidos,vasos,depósito`
- Přibyla: `rifa`, `sorteo`, `papeleta`
- Vypadla: `pedidos`, `vasos`, `depósito`

Propagační text na plesovou sezónu, `promoBall` (158/170):

> ¿Baile o fiesta del AMPA con rifa? Venda las papeletas como un artículo: la app las numera y sortea los ganadores, el premio principal al final. Sin internet.

Sekce popisu:

```
RIFA
• Las papeletas se venden como un artículo normal. La app las numera y, tras el pago, indica qué papeletas entregar.
• Al final del evento sortea los ganadores premio a premio, el premio principal al final. ¿El ganador no está? Sortee de nuevo.
• El número ganador se muestra en grande para toda la sala.
• También premio al instante y comprobación de papeletas por número.
• Marque la entrega de cada premio; comparta la lista de ganadores como texto o imprímala en PDF.
• Gratis hasta 10 premios, sin límite con Tapkasa Pro o un pase de evento.
• Tapkasa es una ayuda para rifas con papeletas de papel en persona: no vende papeletas por internet ni paga nada.
```

Délka popisu: App Store 3327 → 3995, Google Play 3329 → 3997 (limit 4000).

## it (App Store it)

Klíčová slova (95/100):

```
registratore,mercatino,sagra,festa,chiosco,resto,cauzione,incassi,fiera,bar,lotteria,estrazione
```

- Dnes (100): `registratore,mercatino,sagra,festa,chiosco,ordini,resto,cauzione,bicchiere,vendite,incassi,fiera,bar`
- Přibyla: `lotteria`, `estrazione`
- Vypadla: `ordini`, `bicchiere`, `vendite`

Propagační text na plesovou sezónu, `promoBall` (167/170):

> Ballo, carnevale o festa della scuola? Vendete i biglietti della lotteria come un articolo: l’app li numera ed estrae i vincitori, il primo premio per ultimo. Offline.

Sekce popisu:

```
LOTTERIA
• I biglietti si vendono come un articolo normale. L’app li numera e dopo il pagamento indica quali consegnare.
• A fine evento estrae i vincitori premio per premio, il primo premio per ultimo. Vincitore assente? Si estrae di nuovo.
• Il numero vincente si mostra in grande per tutta la sala.
• C’è anche la vincita immediata, con controllo del biglietto per numero.
• Segnate la consegna dei premi; l’elenco dei vincitori si condivide come testo o si stampa in PDF.
• Gratis fino a 10 premi, senza limiti con Tapkasa Pro o un pass evento.
• Tapkasa è un aiuto per lotterie con biglietti cartacei sul posto: non vende biglietti online e non paga nulla.
```

Délka popisu: App Store 3322 → 3985, Google Play 3324 → 3987 (limit 4000).

## pl (App Store pl)

Klíčová slova (99/100):

```
mobilna,stragan,targ,festyn,sprzedaż,reszta,kaucja,grzaniec,utarg,offline,loteria,fantowa,losowanie
```

- Dnes (98): `mobilna,stragan,targ,festyn,sprzedaż,zamówienia,kolejka,reszta,kaucja,kubek,grzaniec,utarg,offline`
- Přibyla: `loteria`, `fantowa`, `losowanie`
- Vypadla: `zamówienia`, `kolejka`, `kubek`

Propagační text na plesovou sezónu, `promoBall` (170/170):

> Bal, studniówka czy festyn? Losy na loterię fantową sprzedaje się jak zwykłą pozycję, aplikacja nadaje numery i losuje zwycięzców, nagrodę główną na końcu. Bez internetu.

Sekce popisu:

```
LOTERIA FANTOWA
• Losy sprzedaje się jak zwykłą pozycję. Aplikacja nadaje im numery i po zapłacie pokazuje, które losy wydać.
• Na koniec imprezy losuje zwycięzców nagroda po nagrodzie, nagrodę główną na końcu. Zwycięzcy nie ma? Losuje się ponownie.
• Zwycięski numer można pokazać w dużym formacie dla całej sali.
• Jest też wygrana od razu i sprawdzanie losu po numerze.
• Wydanie nagród się odhacza, a listę zwycięzców wysyła jako tekst lub drukuje z PDF.
• Za darmo do 10 nagród, bez limitu z Tapkasa Pro lub karnetem na imprezę.
• Tapkasa to pomoc przy loterii fantowej z papierowymi losami na miejscu: nie sprzedaje losów przez internet i niczego nie wypłaca.
```

Délka popisu: App Store 3383 → 3958, Google Play 3385 → 3960 (limit 4000).

## pt (App Store pt-PT)

Klíčová slova (98/100):

```
registadora,pos,vendas,feiras,festival,pedidos,troco,caução,quermesse,arraial,rifa,sorteio,bilhete
```

- Dnes (98): `registadora,pos,venda,vendas,feiras,festival,pedidos,troco,caução,copo,quermesse,arraial,tasquinha`
- Přibyla: `rifa`, `sorteio`, `bilhete`
- Vypadla: `venda`, `copo`, `tasquinha`

Propagační text na plesovou sezónu, `promoBall` (167/170):

> Baile, jantar solidário ou festa da escola? Venda os bilhetes da rifa como um artigo: a app numera-os e sorteia os vencedores, o prémio principal no fim. Sem internet.

Sekce popisu:

```
RIFA
• Os bilhetes vendem-se como um artigo normal. A app numera-os e, após o pagamento, mostra que bilhetes entregar.
• No fim do evento sorteia os vencedores prémio a prémio, o prémio principal por último. O vencedor não está? Sorteie de novo.
• O número vencedor aparece em grande para toda a sala.
• Também há prémio imediato e verificação do bilhete pelo número.
• Assinale a entrega de cada prémio; partilhe a lista de vencedores como texto ou imprima-a em PDF.
• Grátis até 10 prémios, sem limite com Tapkasa Pro ou um passe de evento.
• A Tapkasa é uma ajuda para rifas com bilhetes de papel no local: não vende bilhetes online nem paga nada.
```

Délka popisu: App Store 3260 → 3912, Google Play 3262 → 3914 (limit 4000).


## Celé navržené znění českého popisu (App Store)

```
Pokladna na stánek, vánoční trh, jarmark, festival i spolkovou akci. Naťukáte menu a za dvě minuty prodáváte: bez registrace, bez účtu a bez internetu.

Tapkasa prodej počítá a eviduje, platby nezpracovává. Proto vám nic nezmrazí, nic neověřuje a nebere žádné poplatky z plateb. Hotovost jde do kasírky, karta přes váš vlastní terminál.

Druhý telefon ukáže frontu objednávek s čísly a přečte je nahlas. Vratná záloha na hrnek nebo kelímek je na jedno ťuknutí. Zdarma 10 plateb denně, na celý trh si Tapkasu Pro vyzkoušíte 14 dní zdarma.

PRODEJ NA TŘI ŤUKNUTÍ
• Každá položka je barevná karta. Obsluha ji pozná dřív, než přečte název.
• Ťuknutím přidáte kus na účet, podržením karty jeden kus zase uberete.
• „+ Jiná částka“ vyřeší cokoli mimo menu.

HOTOVĚ I KARTOU
• U hotovosti naťukáte, kolik vám zákazník podal, a Tapkasa spočítá, kolik vrátit.
• U karty účtujete na svém vlastním terminálu a v pokladně částku jen potvrdíte.

VRATNÉ ZÁLOHY
• Záloha na hrnek na svařák nebo na kelímek je karta jako každá jiná, vrácení zálohy je karta se zápornou cenou.
• Vrácení se od účtu odečte. Účet jen s vrácením se nepočítá do denního limitu a ve frontě se nepřipravuje.

FRONTA OBJEDNÁVEK A VÝDEJ
• Zaplacený účet se zařadí do fronty jako objednávka s číslem.
• Druhý telefon nebo tablet přepnete do role Výdej: objednávky se na něm objeví samy, položky odškrtáváte a „Vydáno“ objednávku uzavře.
• Dva iPhony nebo dva telefony s Androidem (13 a novějším) se propojí i bez internetu. iPhone s Androidem k propojení internet potřebuje.

PŘEHLED A UZÁVĚRKA
• Tržba celkem, hotově a kartou, prodané kusy po položkách.
• Souhrn tržeb za zvolené období jako PDF s vašimi údaji a rozpisem DPH.
• Více akcí vedle sebe, uzávěrka akce s archivem.
• 9 jazyků a 33 měn.

TOMBOLA NA PLES A SPOLKOVOU AKCI
• Losy prodáváte jako běžnou položku. Aplikace jim přidělí čísla a po zaplacení ukáže, které lístky podat.
• Na konci akce vylosuje výherce cenu po ceně, hlavní cenu naposled. Výherce v sále není? Losujete znovu.
• Výherní číslo ukáže velké pro celý sál.
• Umí i okamžitou výhru a kontrolu losu podle čísla.
• Předání cen odškrtáváte, výherní listinu sdílíte jako text nebo vytisknete z PDF.
• Zdarma až 10 cen, s Tapkasa Pro nebo pasem na akci bez omezení.
• Tapkasa je pomůcka pro tombolu s papírovými losy na místě. Losy neprodává online a nic nevyplácí.

EET 2.0 OD 1. LEDNA 2027
• Tapkasa umí každý zaplacený účet poslat do EET 2.0 sama, přímo z telefonu. Jen v korunách a jen když EET zapnete v Menu.
• Stačí pokladní certifikát (soubor .p12) z DIS+. Zprávy se podepisují v telefonu a soukromý klíč telefon neopustí.
• Bez signálu tržby počkají v telefonu a odešlou se, jakmile je zase spojení a aplikace je otevřená. Na tržby, které čekají dlouho, aplikace upozorní.
• Vrácený nebo smazaný účet jde do EET jako storno. Potvrzovací kód (POK) najdete u účtenky.
• Funguje i ve verzi zdarma. Výdej na druhém telefonu do EET nic neposílá.

VAŠE DATA JSOU VAŠE
• Všechno zůstává ve vašem zařízení. Žádné účty, žádná analytika, žádné reklamy. Se zapnutým EET jdou finanční správě jen údaje o tržbě.
• Zálohu dat uložíte zdarma do souboru a kdykoli z ní pokladnu obnovíte, třeba na novém telefonu.

ZDARMA A PRO
Zdarma: celá pokladna na jednom zařízení, 10 zaplacených účtů denně. Na blížící se limit aplikace upozorní předem.
Tapkasa Pro (předplatné): neomezené účtování a propojení s druhým zařízením. Stánku stačí jedno předplatné, výdej se připojí zdarma. Nový předplatitel má 14 dní na vyzkoušení zdarma. Předplatné se účtuje přes App Store a zrušíte ho kdykoli v nastavení účtu.

CO TAPKASA NENÍ
• Nezpracovává platby a není platební terminál.
• Nevystavuje daňové doklady. Tržby do EET 2.0 posílá jen tehdy, když si EET v Menu zapnete. Zda se vás evidence týká, si ověřte na eet.gov.cz.
• Nevede sklad ani účetnictví.

Podmínky použití: https://www.deriverge.com/tapkasa/terms.html
Zásady ochrany soukromí: https://www.deriverge.com/tapkasa/privacy.html
```
