# Tapkasa, pokladna do kapsy

Pokladna pro prodej na stánku, trhu nebo akci, barevné karty položek, platba
hotově, kartou nebo QR převodem, fronta objednávek, přehled tržby. Jeden soubor, registrace
není potřeba; nepovinný účet se synchronizací viz kapitola Účet a synchronizace. Dřívější „Kasa na stánek“, rozšířená na produkt pro App Store
a Google Play (nativní obal je v `../mobile/`, podklady pro obchody v `../store/`).

Webová verze běží na `https://www.deriverge.com/tapkasa/`. Aktuální verze
aplikace: **1.5.0**.

## První spuštění

Nová instalace projde dvoukrokovým úvodem: výběr jazyka (9 jazyků: čeština,
slovenština, angličtina, němčina, francouzština, španělština, italština,
polština, portugalština) a měny (33 měn, každá s vlastními bankovkami pro
vracení a počtem desetinných míst). Druhý krok vysvětlí ovládání a nabídne
ukázkové menu (kavárna), ukázkové menu z vánočního trhu (svařák, punč,
trdelník nebo místní obdoba, horká čokoláda, klobása, záloha na hrnek a její
vrácení; názvy podle jazyka, ceny podle měny), nebo prázdný start. U dolaru
(USD, CAD) nabídne jednou větou daň připočtenou při placení, výchozí zůstává
cena včetně daně. Jazyk i měnu jde kdykoliv změnit v Menu; existující
instalace úvod nikdy neuvidí.

## Tarify

- **Zdarma**: všechno na jednom zařízení, 10 zaplacených účtů denně.
  Počítadlo je v prodejní liště; o půlnoci se nuluje. Po vyčerpání jde
  rozpracovaný účet dokončit: se signálem jednou denně tento jeden účet,
  bez signálu (nebo když nákup selže) poprvé s rezervou +10 plateb na ten
  den (jednou za instalaci), potom jeden účet denně.
- **Tapkasa Pro** (předplatné přes App Store / Google Play): neomezené platby
  a párování více zařízení. Kód smí *vytvořit* jen Pro; *připojit se* může
  zařízení zdarma, objednávky ale začne brát až po pozdravu od zařízení s Pro
  (platí 30 dní, každý další pozdrav ho prodlouží). Stánku tak stačí jedno
  předplatné a dvě zařízení zdarma se spolu nespárují.
- **Pas na akci** (od 1.3.0): jednorázový spotřebovatelný nákup
  `tapkasa.pass.event72` (99 Kč / 3,99 € / 2,99 $), viz kapitola níže.
- **Tombola** (od 1.4.0): zdarma až 10 kusů cen, s Pro nebo běžícím pasem
  na akci bez omezení (`isPro()`, paywall s důvodem `raffle`). Losování
  ani předání se nikdy neblokuje, hlídá se jen přidávání cen. Žádný nový
  nákup.
- Paywall ukazuje 14denní zkušební dobu jen tomu, kdo na ni má nárok
  (z RevenueCat, viz `../mobile/billing.js`).
- Instalace z doby před tarify (mají prodeje, archiv nebo párování) dostávají
  Pro trvale zdarma, nikomu nic nebereme.
- Nákup obstarává nativní most (`__kasaBuy`/`__kasaRestore`/`__kasaEntitlement`,
  ceníky `__KASA_PRICES__`, implementuje `../mobile/billing.js` přes
  RevenueCat). Na webu tlačítka jen odkáží do aplikace.

## Jak se to ovládá

1. **Prodej**: klepnutím na kartu přidáte kus, podržením jeden kus uberete
   (karta při držení plní pruh). `+ Jiná částka` otevře klávesnici, u měn
   s haléři/centy se ťuká v setinách (125 → 1,25 €). Souhrn dole rozbalí účet.
2. **Zaplatit**: částka a dvě tlačítka (s nastaveným účtem pro QR platby
   tři, viz QR platba převodem). U *Hotově* naťukáte přijaté peníze
   (bankovky podle zvolené měny) a aplikace spočítá vrácení; nedoplatek chce
   druhé, výslovné potvrzení. Částka k vrácení zůstane i v hlášce po zaplacení.
   S připočtenou daní ukáže účet i okno placení mezisoučet, daň a celkem.
   Se zapnutým spropitným nabídne Bez spropitného, 10, 15, 20 % (s částkou)
   a Jinou částku; počítá se z ceny zboží bez připočtené daně a bez záloh
   (americká etiketa radí z částky před daní) a u hotovosti se přičte
   k částce k zaplacení i k výpočtu vrácení. U dolaru se platba hotově
   zaokrouhlí na nejbližších 5 centů (od 1.2.0, v Menu jde vypnout,
   kartou zůstává přesná); rozdíl nese účet v poli `rnd` a přehled, text
   souhrnu, PDF i uzavřená akce ho ukazují zvlášť, tržba za zboží se nemění.
3. **Objednávky**: zaplacený účet se zařadí do fronty s číslem; položky se
   odškrtávají, `Vydáno` uzavře, od dvou čekajících jde `Vydat vše`. V hlavičce
   je pořád vidět počet čekajících. Kdo vydává zboží hned při placení, frontu
   v Menu vypne (jen kasa bez spárovaného výdeje) a účty se ukládají rovnou
   jako vydané.
4. **Přehled**: tržba, rozpad hotově/kartou (a QR převodem, když nějaký byl), prodané kusy, účtenky (posledních
   100, starší na tlačítko; z jiného dne s datem), `Uzavřít akci` archivuje
   a vynuluje. `Souhrn tržeb (PDF)` sestaví souhrn
   za zvolené období (s údaji prodejce a rozpisem DPH; jde poslat e-mailem,
   sdílet, uložit nebo zkopírovat). Není to daňový doklad ani účtenka pro
   zákazníka, Tapkasa není fiskální pokladna. Tržba je zboží včetně daně;
   připočtená daň a spropitné (mimo tržbu, hotově a kartou zvlášť) mají
   v přehledu, textu souhrnu, PDF i v uzavřené akci vlastní řádek.
   **Doklady** (od 1.6.0, jen kasa) ukážou všechny účtenky na jednom místě,
   z otevřených akcí i ze všech uzavřených dnů a akcí, od nejnovější po 50
   kusech; hledá se číslem, částkou, zbožím nebo odběratelem a dá se vybrat
   den. Uzávěrky ze starších verzí bez uložených účtenek tam nejsou (jedna
   věta to řekne). List účtenky má tlačítka QR kód, Poslat, Uložit jako PDF
   (jedna stránka A4, dlouhá pokračuje) a Na firmu: odběratel (jméno, IČO,
   DIČ, adresa; u koruny načtení z ARES, posledních osm na jedno ťuknutí).
   Odběratel se drží v `state.buyers` podle id účtenky (strop 5 000), ne
   v účtence samotné; na účet jde jako kolekce `b`, se zálohou jde celý.
   Česká účtenka v korunách s odběratelem má nadpis „Faktura“ (plátce s DIČ
   „Faktura, daňový doklad“ s datem uskutečnění plnění); v ostatních
   jazycích zůstává účtenkou s blokem Odběratel. Jádro: `DOCS:CORE`, test
   `store/test/docs.test.mjs`.
5. **Menu**: na kase nejdřív název akce a položky (ceny podle měny, nová
   položka dostane první volnou ze 14 barev, nebo vlastní barva z kolečka;
   Enter vede z názvu na cenu a na další řádek), pak fronta, údaje prodejce,
   daň, spropitné, role zařízení (Kasa/Výdej) s párováním a hlasem, jazyk,
   měna, záloha dat; u koruny a eura účet pro QR platby. Daň: „Ceny zahrnují daň“ (výchozí; plátce DPH zadává
   sazby u položek a souhrn rozpočítá základ a daň), nebo „Daň se připočte
   při placení“ s jednou sazbou na zařízení (až tři desetinná místa); u položky
   jde daň vypnout tlačítkem vedle ceny, vratné zálohy se nedaní, dokud je
   někdo nezapne. Daň se počítá z celého účtu a zaokrouhluje jednou na
   desetinná místa měny, polovina nahoru. Spropitné je výchozí vypnuté.
   Ukázkové menu z vánočního trhu jde nahrát i tady.
   Poděkování nahlas na kase a čtení objednávek na výdeji mají každé vlastní
   přepínač; poděkování je u nové instalace vypnuté.

Angličtina s dolarem dostane americké výrazy (Register, sales tax, color,
ZIP code, booth); jinak platí britský slovník. Čas se píše podle jazyka
zařízení (v USA „4:27 PM“).

## Dvě zařízení

Role se přepíná v Menu: **Kasa** účtuje, **Výdej** jen odškrtává frontu.
Se spárovaným druhým zařízením má role v hlavičce tečku: zelená, když se
protějšek ozývá, červená, když objednávky teď nikam nedojdou.
Když se výdej přepne zpátky na kasu, účtenky cizí kasy se odloží stranou
(`state.held`) a do tržby se nepočítají; při návratu na výdej se vrátí do fronty.

Párovací kód (od 1.0.6) má 8 znaků s kontrolním znakem, zobrazuje se jako
`ABCD-EFGH`. Z kódu se přes PBKDF2 odvodí klíč AES-GCM, název tématu
přeposílače (`tk2-…`) a jméno pro nativní hledání (`T2…`), takže přeposílač
ani zařízení v okolí kód nevidí a obsah nepřečtou. Připojit jde jen ke kódu
stejného tvaru. Starší kódy (5 znaků) fungují dál po staru, bez šifrování;
starší verze aplikace se s novým kódem nespojí a aplikace radí aktualizovat
druhé zařízení. Kopii menu a údajů prodejce musí odesílající zařízení
potvrdit. Objednávky se přenášejí:

- **na webu** delta-protokolem přes dvojici veřejných ntfy přeposílačů
  (`ntfy.sh` + `ntfy.envs.net`; posílá se na oba, poslouchá na obou, duplicity
  se zahazují podle id). SSE s adaptivním dopolováním, prezenční „hello“,
  poctivý stav spojení a vestavěný test přeposílače v Menu. Vlastní server
  je v `../server/`, nasazený se zapne přes `window.__KASA_RELAY__`
  (čárkami oddělený seznam základních adres).
- **v nativní aplikaci** navíc Multipeer Connectivity napřímo, bez internetu
  (`../mobile/ios-plugin/`).

Sloučení podle `id` a novějšího `updatedAt`, na pořadí zpráv nezáleží,
výpadek se dorovná. Výdej má díky tomu kopii prodejů (záloha mimo iPad).

Od 1.1.0 nese účtenka volitelná pole `tax`, `taxRate`, `taxBase` (připočtená
daň) a `tip` (spropitné), řádek `tx` (0 bez daně, 1 s daní); převzetí menu
nese `taxAdd`, `taxRate`, `tips` a `tx` u položek. Starší verze je ignorují
a `total` (zboží s daní, bez spropitného) jim sedí; když účtenku po
odškrtnutí vrátí, kasa o daň ani spropitné nepřijde, a od starší verze
převzaté menu nechá vlastní nastavení daně a spropitného.

## EET 2.0 (Česko, od 1.2.0)

Evidence tržeb podle zákona č. 180/2026 Sb. Jen u měny CZK a jen na kase;
jinde se nic nezobrazuje a bez zapnutí se nic neposílá. V Menu jde EET
zapnout, nebo zvolit „EET se mě netýká“ (krátký přehled výjimek a odkaz na
eet.gov.cz). Průvodce vede přes DIS+ (MOJE daně): evidenční jednotka,
pokladní certifikát `.p12` s heslem, označení pokladny (výchozí `TK-xxxx`,
každé účtující zařízení jiné), mezní doba odezvy 2, 5 nebo 10 s.
Testovací certifikát (vydavatel „playground“) posílá do testovacího
prostředí, ostrý do produkčního.

- **Podpis v telefonu, bez serveru.** Formát podle „Popisu datového
  rozhraní“ v1.2 a XSD 4.1: SOAP 1.1, WS-Security, exc-c14n, SHA-256,
  RSA-SHA256 (WebCrypto). `.p12` od CA EET je ve starém tvaru (klíč
  3DES, certifikáty RC2-40, MAC HMAC-SHA1); čte ho vlastní kód v `EETX`
  (DER, SHA-1, PKCS#12 KDF, DES, RC2, PBES2 přes WebCrypto). Služba EET
  povoluje CORS, posílá se přímo z WebView.
- **Klíč** je v IndexedDB `tapkasa-eet` jako neexportovatelný CryptoKey,
  vedle něj zašifrovaný `.p12` (i v localStorage `tapkasa.eet.p12`) pro
  odemčení heslem, kdyby klíč zmizel. Heslo se neukládá; stav ani záloha
  dat klíč nenesou (jen veřejný certifikát).
- **Fronta** `state.eet.q`: každý zaplacený účet dostane záznam s vlastním
  pořadovým číslem zařízení, časem a částkou (zboží, připočtená daň
  i spropitné; vratná záloha je v tržbě, její vrácení je záporná tržba;
  účet za nulu jde jako dvě zprávy). Data se už nemění, opakované zaslání
  má novou hlavičku (`prvni_zaslani=false`). Odesílá se hned, pak
  s prodlevou 15 s až 5 min, hned po startu, po návratu do popředí
  a po návratu signálu. Potvrzené (POK) jdou do `state.eet.log` (posledních
  400). Hlavička ukazuje počet neodeslaných, Přehled odeslané a čekající,
  účtenka svůj stav a POK. Upozornění po 36 a 48 hodinách.
- **Storno**: vrácení účtu k úpravě, smazání účtenky nebo objednávky
  a smazání účtu z druhého zařízení pošle zápornou tržbu s časem vrácení.
  Účet nese značku `eet` (pořadové číslo); párovací zprávy ji nenesou.
- **Více míst prodeje (od 1.5.1)**: každé místo má v DIS+ vlastní evidenční
  jednotku. Akce může mít vlastní číslo provozovny (`state.eet.units`,
  mapa id akce → číslo; Menu → EET → Provozovna této akce, tlačítko je
  vidět, jakmile existuje druhá otevřená akce). Akce bez vlastního čísla
  posílá pod společným (`state.eet.unit`). Storno jde pod číslem původní
  tržby, i když akce mezitím dostala jiné. Mapa patří zařízení jako zbytek
  nastavení EET: nejde do párování ani do synchronizace s účtem, záloha dat
  ji nese. Jádro mezi `EETU:CORE:START/END`, test
  `store/test/eet-units.test.mjs`.
- **Začátek evidence (od 1.6.0)**: ostré prostředí do 1. 1. 2027 spojení
  nepřijímá. S ostrým certifikátem proto před 1. 1. 2027 0:00 pražského
  času žádný záznam nevzniká (jinak by čekal ve frontě a v lednu odešel
  s prosincovým datem); zkušební certifikát eviduje hned. Menu v té době
  říká „Připraveno“, zkouška spojení vysvětlí, proč ještě nejde. Záznamy,
  které stihla zapsat 1.5.0, se při načtení stavu zahodí i se značkou na
  účtu. Jádro mezi `EETS:CORE:START/END`, test
  `store/test/eet-start.test.mjs`.
- **Dvě zařízení**: výdej nic neodesílá, nastavení EET se nekopíruje.
  Obnova zálohy na telefonu s EET nechá jeho nastavení a převezme
  neodeslané tržby; na telefonu bez EET převezme nastavení a chce znovu
  nahrát `.p12`.
- **Certifikát** platí 366 dní; 30 dní předem upozornění, od 14 dní
  v liště. Obnova přes rozhraní CA EET (`caeetapi_jwt.yml`, JWT RS256)
  s potvrzením převzetí až po uložení nového klíče; když nevyjde
  (CORS, síť), návod na ruční vydání v DIS+.

## QR platba převodem (od 1.3.0)

Třetí způsob platby vedle hotovosti a karty, jen u koruny a eura a jen na
kase. Zákazník naskenuje kód z telefonu prodejce ve své bankovní aplikaci,
ta předvyplní účet, částku, zprávu (název akce a číslo účtenky) a u koruny
variabilní symbol (číslo účtenky). Peníze jdou přímo na účet prodejce.
Automatické ověření není: prodejce platbu potvrdí tlačítkem Zaplaceno, Zpět
vrací volbu způsobu platby a účet zůstává.

- **Formáty**: CZK → QR Platba (SPAYD 1.0: `ACC`, `AM`, `CC`, `X-VS`, `MSG`
  do 60 znaků, `RN` do 35); EUR se slovenským formátem → PAY by square
  (pole oddělená tabulátorem, CRC32, LZMA1 lc 3 lp 0 pb 2, base32hex;
  hlavička verze 1.1.0 se jménem příjemce, které 1.2.0 vyžaduje); EUR jinde
  → EPC QR / GiroCode (verze 002, UTF-8, BIC nepovinný). Zpráva a jméno
  u SPAYD a PAY by square jsou bez diakritiky.
- **LZMA**: vlastní minimální kodér (`lzmaRaw`) zapisuje jen literály
  a značku konce proudu; je to platný proud LZMA, ověřený Pythonem
  (`lzma`, FORMAT_RAW) a knihovnou `bysquare`. Bez cizí knihovny.
- **Generátor QR** (`qrMatrix`) umí od 1.3.0 verze 1 až 40 a alfanumerický
  režim (PAY by square); úroveň opravy chyb M. Odkazy do obchodů vycházejí
  modul po modulu stejně jako dřív.
- **Nastavení** v Menu (sekce QR platba převodem): číslo účtu
  (`[předčíslí-]číslo/kód banky`, kontrolní součty modulo 11, převod na
  IBAN; u slovenského formátu i slovenské tuzemské číslo) nebo IBAN
  (délka podle země, modulo 97), jméno příjemce (povinné u eura), u EPC
  BIC, u eura volba Slovensko / eurozóna. Náhled kódu na nejmenší částku.
  Ve stavu `state.qr` (`acc`, `name`, `bic`, `fmt`), jde do zálohy dat
  a s kopií údajů prodejce i na spárované zařízení.
- **Účtenka** nese `method: "qr"`; přehled, text souhrnu, PDF, uzávěrka
  (`qr`, `tipQr` v archivu) a archiv ho ukazují zvlášť. Párovací zprávy
  posílají QR jako `method: "card"` s `pm: "qr"`: verze 1.2.0 a starší by
  neznámý způsob změnily na hotovost a hotovost v kase by nesouhlasila;
  `mergeSale` způsob platby nepřebírá, takže ho vrácená účtenka od starší
  verze nepřepíše. Záloha z 1.3.0 obnovená ve starší verzi ukáže QR jako
  hotovost (součet tržby sedí).
- **EET**: QR platba na místě je evidovaná tržba (bezhotovostní, „platba
  QR kódem“ podle příručky EET 2.0). Datová zpráva způsob platby nenese,
  `eetSale` eviduje každý zaplacený účet bez ohledu na způsob, tedy i QR
  (částka včetně spropitného).

## Pas na akci (od 1.3.0)

Jednorázový spotřebovatelný nákup `tapkasa.pass.event72`: kredit, který po
spuštění odemkne Pro na 72 hodin na tomto zařízení (neomezené platby,
vytvoření párovacího kódu). Nespuštěný kredit nevyprší, nic se neobnovuje.
Nabízí se hlavně u denního limitu (dlaždice nad předplatným) a v obrazovce
Pro (pod předplatným); na webu se nenabízí, jen odkazy do obchodů.

- Po nákupu se pas podle volby „Spustit hned po nákupu“ (výchozí) spustí,
  u limitu se rovnou otevře placení; jinak čeká a spustí se v Menu nebo
  z odznaku v hlavičce (potvrzení, zastavit nejde). Další pas běžící pas
  prodlouží o 72 hodin.
- Stav `state.pass`: `tx` (id transakce z obchodu → 0 nevyužitý, jinak čas
  spuštění), `until`, `hi` (nejpozdější viděný čas, i čas serveru
  RevenueCat), `auto`. Ukládá se se stavem (localStorage, IndexedDB,
  soubor aplikace), do zálohy dat se nedává a z ní se nepřebírá. Hodiny
  posunuté o víc než 10 minut zpět pas pozastaví.
- Kredity = transakce pasu z `CustomerInfo.nonSubscriptionTransactions`
  (most `__kasaPass` po startu, návratu do popředí, nákupu a obnově);
  neznámé id je nový kredit. Po přeinstalaci se nevyužité pasy obnovit
  spolehlivě nedají: RevenueCat má bez účtu nové anonymní ID, Apple
  spotřebované nákupy do obnovy nedává a Google Play Billing 8 vrací jen
  nespotřebované; navíc bez serveru nejde zjistit, které už byly spuštěné.
- Hlavička: `Pas 71 h` během pasu, `Pas ×2` s nevyužitými pasy (kasa bez
  předplatného). Konec pasu ohlásí hláška a limit platí znovu.

## Tombola (od 1.4.0)

Pomůcka pro pořadatele tomboly s papírovými losy na místě (ples, spolková
zábava, školní akce). Aplikace losy neprodává online, nelosuje o peníze a nic
nevyplácí. Výchozí stav je vypnuto; zapíná se v Menu → **Tombola** (pod
položkami), vlastní obrazovka (`view = "raffle"`, jen v kase) je pod záložkou
Menu. Rozběhnutá tombola má svůj blok v Menu hned nahoře pod tarifem.

- **Los je běžná položka menu** (výchozí název „Los do tomboly“, 20 Kč).
  Prodává se normálním placením, takže tržba, účtenky, QR platba, přehled,
  denní limit, EET, párování i synchronizace se chovají jako u každé jiné
  položky a položka nedostala žádné nové pole. Řádky losů se do fronty
  objednávek nedávají (jsou rovnou vydané), účet jen s losy se uloží jako
  vydaný. Nová akce položku losu nekopíruje.
- **Čísla losů**: výchozí je přidělování aplikací. Po zaplacení se ukáže
  „1 až 3“ a výherní čísla, která na účtence padla (okamžitá výhra). Čísla
  jdou po sobě od prvního čísla (nastavení, výchozí 1). Vrácení účtenky
  k úpravě nebo smazání: poslední přidělení se vrátí (čísla se použijí
  znovu), starší se zneplatní a z losování vypadnou. Přidělování jde vypnout
  (předtištěné bloky, prodej na víc zařízeních); pak pořadatel před losováním
  zadá prodané rozsahy, bez nich se losuje z „první číslo + počet losů na
  účtenkách“ (losy se poznají podle názvu řádku, i z uzavřených akcí).
- **Ceny**: název, nepovinný dárce, počet kusů, hlavní cena (hvězda, losuje
  se naposled), pořadí šipkou, smazání, vložení seznamu po řádcích
  (`3x Poukaz; Kavárna`). Cena s výhercem smazat nejde.
- **Slosování**: `crypto.getRandomValues` a zamítání hodnot nad posledním
  násobkem (bez modulo bias), krátká animace (vypnutá při
  `prefers-reduced-motion`). Ceny v pořadí seznamu, hlavní nakonec, nebo
  cena vybraná ručně. Každý los vyhraje nejvýš jednou. „Výherce tu není,
  losovat znovu“: číslo zůstane ve výsledcích jako nepřítomný a znovu se
  nelosuje. Velké číslo pro sál na celou obrazovku.
- **Okamžitá výhra**: výherní čísla se určí předem z rozsahu první až
  poslední číslo (i z dosud neprodaných), kontrola losu podle čísla.
  „Určit znovu“ jen s potvrzením; způsob nejde změnit, když už jsou výherci.
- **Předání** přepínačem u výherce, počítadlo „předáno x z y“. Výsledky jako
  text (sdílení) a PDF k tisku (stejné kreslení jako doklady).
- **Stav `state.raffle`** (`null` = vypnuto, popis polí u `rfNorm`):
  ukládá se se stavem, je v záloze dat a obnova zálohy ho nahradí.
  Načítá se přes `rfNorm` (jen známá pole, poškozené části se zahodí), stav
  z 1.3.1 bez tomboly zůstane `null`; starší verze neznámé pole ignorují.
- **Jen na tomto zařízení**: do synchronizace s účtem ani do párování nejde
  (`ckLocal` ho nezná, párovací protokol se neměnil). Tombola patří akci, kde
  vznikla, čísla přiděluje jen tam; jde ji převést do jiné otevřené akce.
  Druhé zařízení, které prodává losy, čísla nepřiděluje: obrazovka to
  připomene, když je zařízení spárované, přihlášené nebo má víc akcí.
  Přepnutí na jiný účet bez dat (`ckBlank`) by tombolu nezachovalo, proto se
  volba „Začít s daty účtu“ nenabízí, dokud tombola běží (stejně jako při
  spárovaném výdeji); nejdřív je třeba tombolu ukončit.
- **Životní cyklus**: uzávěrka tombolu neukončí (potvrzení to řekne).
  „Ukončit tombolu“ se zeptá vždy a vypíše nevylosované nebo nepředané ceny;
  smaže tombolu i položku losu z menu, účtenky a tržba zůstávají.
- **Texty**: pomůcka pro papírové losy na místě, nic neprodává online ani
  nevyplácí; pravidla se liší podle země a obce, ohlášení nebo povolení je
  na pořadateli (bez konkrétních zákonů). Se zapnutou EET jedna věta, že
  los je běžná tržba. EET se neměnilo.
- Jádro (čísla, osudí, losování, okamžitá výhra, kontrola, normalizace) je
  mezi značkami `RAFFLE:CORE:START`/`END`, testy
  `store/test/tombola.test.mjs`.

## Denní provoz (od 1.5.0)

Pro stálý stánek, kavárnu nebo bistro, které prodává každý den. Zapíná se
v Menu (blok Denní provoz, `state.daily`), nebo z nabídky v Přehledu, která
se jednou ukáže tomu, kdo má v otevřené akci účtenky aspoň ze tří dnů.
Když by zapnutí hned uzavřelo dřívější dny, aplikace se napřed zeptá
(`confirmDailyOn`): vícedenní akci by rozdělilo po dnech a zpátky to nejde.

- **Uzávěrka sama**: `dayRoll()` přesune účtenky z předchozích dnů mezi
  uzavřené akce, každý den zvlášť (`archiveSales`, archiv nese `day`), a
  čísla objednávek začnou od jedničky. Spouští se po startu (až je přečtená
  kopie z IndexedDB), po návratu do aplikace, jednou za pět minut a před
  první položkou nového účtu. Rozpracovaný účet ani otevřené okno neruší.
  Nový den začíná ve čtyři ráno místního času (`DAY_CUT_H`, i v den změny
  času), ať bar prodávající přes půlnoc neuzavírá uprostřed večera; výkazy
  se ale dělí podle kalendářního data účtenky. Den vrácený do kasy se ten
  den znovu neuzavře (`rollHold`); když už dnes běží prodej, vrací se do
  téže akce a další uzávěrka účtenky zase rozdělí po dnech.
  Ruční tlačítko se v denním provozu jmenuje Uzavřít den.
- **Spárovaná zařízení**: uzávěrka dne posílá protějšku zprávu `clear`
  s hranicí (`at` = začátek dnešního obchodního dne, `bizDayStart`) a se
  značkou `day`. Výdej zahodí jen objednávky před hranicí. Druhá kasa své
  kopie nemaže, ale uzavře do stejných dnů, takže obě kasy mají uzavřené
  dny celé a nic se neztratí, ani když k druhé kase všechno nedoputovalo.
  Kasa se starší verzí aplikace účtenky před hranicí jen smaže, jako při
  ruční uzávěrce akce.
- **Přehled za období**: přepínač Dnes, Týden, Měsíc, Rok s listováním
  zpět. Tržba, platby, průměr na den, nejlepší den, dny (v roce měsíce)
  a nejprodávanější položky. Počítá `perStats` z otevřených akcí i archivu
  podle času účtenky; výsledek se drží v `perCache`, dokud se stav nezmění.
  Seznam uzavřených dnů ukazuje posledních 14, starší na tlačítko.
- **Pro účetní**: Tabulka pro účetní (CSV: řádek za den, platby, tržby
  podle sazeb DPH, rozpis daně pod tabulkou; středník a desetinná čárka
  tam, kde je jazyk píše) a Tržby po dnech (PDF). Souhrn tržeb (PDF) se
  otevře rovnou se zvoleným obdobím.
- **Hranice pro DPH**: roční pohled u koruny a neplátce ukáže, kolik tržeb
  Tapkasou prošlo proti hranici 2 000 000 Kč (plátce od 1. ledna dalšího
  roku) a 2 536 500 Kč (hned následující den), § 6 zákona o DPH ve znění
  od 1. 1. 2027. Je to orientační údaj: počítá se celý obrat firmy.
- Nastavení je na zařízení, na účet se nepřenáší. Když tentýž den uzavřou
  dvě zařízení na jednom účtu, postará se o to dosavadní `ckDedupe`
  (účtenka patří jen dřív uzavřenému archivu).
- Testy jádra (mezi značkami `DAY:CORE`): `store/test/daily.test.mjs`.

## Účtenka pro zákazníka (od 1.5.0)

Stánek tiskárnu nemá, ale doklad o prodeji musí na požádání vydat
(živnostenský zákon, § 31 odst. 14). Tlačítko Účtenka je v hlášce po
zaplacení a u každé účtenky v Přehledu. Ukáže prodejce (Údaje prodejce),
číslo (den a čas prodeje), položky, celkem, u plátce rozpis DPH, způsob
platby a poznámku o EET, když byla tržba odeslána.

- **QR kód pro zákazníka** vede na `https://deriverge.com/tapkasa/u/` a
  celou účtenku nese v části adresy za křížkem (`rcptPack`). Ta se na
  server neposílá; statická stránka `u/index.html` ji jen vykreslí, nabídne
  tisk a nic neukládá. Texty z odkazu jdou do stránky jen jako prostý
  text, stránka má přísnou Content-Security-Policy (žádná síť) a říká, že
  obsah účtenky neověřuje: do odkazu si může kdokoli napsat cokoli. Odkaz delší než `RCPT_QR_MAX` kód nedostane a nabídne se sdílení.
- **Sdílet** pošle účtenku jako text. V prohlížeči přes Web Share, v nativní
  aplikaci přes `DocShare` s `mode: "text"` (prostý text bez souboru, ať jde
  poslat zprávou; `window.__kasaShareText` říká, že to obal umí). Tabulka
  pro účetní jde ven jako soubor `.csv`: do 1.4.0 uměl `DocShare` jen `.pdf`
  a `.json` a jiným názvům příponu `.pdf` přidal.
- Zákon o EET účtenku ani potvrzovací kód na ní nevyžaduje, proto účtenka
  nese jen větu, že je tržba evidována.
- Testy (značky `RCPT:CORE` v aplikaci, `RCPT:PAGE` a `RCPT:L10N` na
  stránce): `store/test/receipt.test.mjs`. Hlídá i to, že stránka čte
  odkaz stejně jako aplikace a má texty pro každý jazyk aplikace.

## Data

Tři nezávislé kopie: `localStorage` (`kavakasa.v1`), IndexedDB (`kavakasa`)
a v nativní aplikaci soubor `kasa.json` (iOS ho vkládá před start přes
`__KASA_BOOT__`, Android ho stránka čte přes `__kasaStore`). Archiv
uzavřených akcí má od 1.0.6 vlastní kopii (`kavakasa.v1.arch`, IndexedDB
`archives`, `kasa-archive.json`) a zapisuje se jen při změně; hlavní stav
nese `archIds`. Ukládání se odkládá o 400 ms, zaplacení, uzávěrka, obnova
zálohy a skrytí aplikace se ukládají hned. Migrace stavů zvládá všechny
starší verze, stav z 1.0.5 se navíc jednou odloží do IndexedDB (`pre106`).
Menu → **Záloha dat** vypíše/načte celý stav jako text nebo soubor. Licence,
denní počítadlo a pas na akci při obnově zůstávají zařízení; pas se do
zálohy ani nezapisuje.

## Účet a synchronizace

Nepovinný účet deriverge (e-mailový kód, Apple, Google podle `GET /v1/config`
serveru `deriverge-cloud`, viz jeho README). Bez přihlášení se nic neposílá.
Přihlášené zařízení drží data i na serveru (EU) a srovnává je s ostatními
zařízeními účtu a webem: po změně do 2 s, po návratu do aplikace, po návratu
signálu a každých 30 s. Nikdy neblokuje prodej, chyby jsou tiché, stav je
v Menu → Účet a synchronizace. Výdej se nesynchronizuje (drží frontu cizí kasy).
Párování kódem běží dál nezávisle; změny z účtu jdou na spárovaný výdej.

- **Záznamy** (`{c, id, u, d, v}`): `cfg/main` (jazyk, měna, DPH, daň,
  spropitné, zaokrouhlení, fronta, hlas), `seller/main`, `qr/main`,
  `pass/main` (kredity a konec pasu, slučuje se, delší pas vyhrává),
  `ev/<id>` otevřená akce (název, menu, založení; aktivní si drží zařízení),
  `s/<id>` otevřená účtenka (`u` = `updatedAt`; uzavřená do archivu má
  `{x: id archivu}`, smazaná je náhrobek), `ah/<id>` hlavička uzavřené akce
  a `ac/<id>:<i>` její účtenky po kusech do 150 000 znaků. Archiv se složí,
  jen když jsou všechny kusy téže verze a sedí počet účtenek.
- **Zůstává zařízení**: licence, potvrzení Pro u párování, denní počítadla,
  rezerva a proužky, hodnocení, průvodce, role a párovací kód, EET, rozpracovaný
  účet a `held`.
- **Potvrzený stav** je v `localStorage` `kavakasa.v1.cloud` (token, `since`,
  `ack` = co server drží, čas zjištění změn, výslovná smazání). Zmizet ze
  zařízení na serveru smí jen to, co má vysvětlení (smazaná účtenka v `gone`,
  uzavřená v archivu, smazaný archiv nebo akce); cokoli jiného spustí úplné
  stažení, nikdy mazání. Obnova zálohy se s účtem sloučí jako první přihlášení.
- **První přihlášení**: čerstvá instalace (nic neprodáno, ukázkové nebo prázdné
  menu) převezme data účtu a přeskočí úvod; zařízení s daty se sloučí
  (účtenky a uzavřené akce obou stran, menu a nastavení novější strany podle
  `savedAt`), aktivní akce se spojí s odpovídající akcí účtu. Zařízení
  naposledy synchronizované s jiným účtem se před sloučením zeptá.
- **Testy**: `node store/test/cloud-sync.test.mjs tapkasa/index.html` (jádro
  mezi `CLOUD:CORE:START` a `CLOUD:CORE:END` proti serveru v paměti). Jiný
  server: `window.__KASA_CLOUD__` nebo `localStorage` `kavakasa.v1.cloud.base`.
- **Nákupy** jdou s účtem: most volá RevenueCat `logIn(id účtu)` (`__kasaAccount`).

## Offline

`sw.js` (cache `kasa-v6`) cachuje jen sebe, ikony a přibalená písma; cizí
adresy pouští vždy na síť, párování nesmí dostávat odpovědi z cache. Navigace jde
network-first, offline z cache; do cache se ukládá jen aplikace sama, úvodní stránky
ve stejné složce (`pokladna.html`, `pos.html`, `de/` …) jdou rovnou na síť.

## Soubory

| Soubor | K čemu |
|---|---|
| `index.html` | celá aplikace (styly, markup, logika, všech 9 jazyků) |
| `sw.js` | service worker pro offline režim |
| `manifest.webmanifest` | instalace na plochu (ikony z `../design/`) |
| `icon-*.png`, `apple-touch-icon.png` | ikony aplikace |
| `fonts/` | písma Archivo a JetBrains Mono (woff2) s licencemi SIL OFL 1.1; Google Fonts se nepoužívají |
| `privacy.html`, `terms.html` | zásady soukromí a podmínky (odkazuje na ně paywall) |

Blok mezi `<!-- APP:START -->` a `<!-- APP:END -->` je samostatně přenositelný.
