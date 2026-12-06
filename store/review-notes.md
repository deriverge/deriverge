# Review Notes, Tapkasa (pro App Review)

Text níže je připravený k vložení do App Store Connect → App Review
Information → Notes (anglicky, recenzenti česky nečtou). Za ním následuje
interní komentář, co a proč tam je. Stejný text (zkrácený dle potřeby)
použijte i v Play Console, pokud si recenze vyžádá doplnění.

---

## Text pro pole „Notes" (zkopírovat)

```
WHAT THE APP IS
Tapkasa is an offline point-of-sale app for one-off events: market
stalls, school fairs, festival bars. The seller types in their menu
(product cards with prices), taps cards to build a bill, records the
payment, and the bill joins a numbered order queue that staff tick off
as they prepare items. A stats tab shows the day's revenue.

The interface ships in nine languages (Czech, Slovak, English, German,
French, Spanish, Italian, Polish, Portuguese). The language is chosen on
first launch and can be changed any time in Menu. Screenshots on the
product page are Czech; if you prefer English, pick English on the first
screen. A short Czech glossary in case you keep the default: Prodej =
Sell, Objednávky = Orders, Přehled = Overview, Menu = Menu/Settings,
Zaplatit = Pay, Hotově = Cash, Kartou = Card, Hotovo = Done, Vydáno =
Served, Uzavřít akci = Close event.

THE APP DOES NOT PROCESS PAYMENTS
Tapkasa only RECORDS that a sale happened. Cash is physically handed
over at the stall; for cards, the seller charges the amount on their own
separate card terminal and merely confirms it in the app. There is no
payment processing, no card entry, no payment SDK, and no connection to
any payment provider. The cash keypad exists only to calculate the
change to hand back.

NO ACCOUNTS / NO DEMO CREDENTIALS
There is no login and no server-side account. The app is fully usable
the moment it launches; demo products are pre-filled.

SUGGESTED TEST FLOW (2 minutes)
1. On the Prodej (Sell) tab, tap a few colour cards, items appear on
   the bill at the bottom. Press and hold a card for 1 second to remove
   that item again (a progress bar fills while holding).
2. Tap Zaplatit (Pay) → Hotově (Cash) → tap banknote buttons to enter
   the amount received; the change to return is computed. Tap Hotovo.
3. Open Objednávky (Orders): the paid bill is queued under a number.
   Tap it, tick off the items, tap Vydáno (Served).
4. Open Přehled (Overview): revenue total, cash/card split, per-item
   stats. Menu tab: edit products, prices, card colours; data backup.

DEVICE PAIRING (optional feature)
Two devices can pair (roles: till and pickup) to share the order queue.
Full pairing needs two devices, but a single device is enough to verify
the feature: in Menu, tap "Vytvořit nový kód" (Create code), then
"Otestovat spojení" (Test connection), the app sends a test message
through the relay and reports the round trip, which exercises the whole
transport path. Pairing exchanges order contents only (item names,
quantities, prices, ticket numbers, timestamps); no personal data is
involved, messages are relayed transiently (deleted within 12 hours),
and the feature is off unless the user enables it.

IN-APP PURCHASE (subscription "Tapkasa Pro")
Free tier: full functionality on a single device, limited to 10 paid
bills per calendar day, and device pairing is locked. The Pro
subscription (auto-renewable: tapkasa.pro.monthly, tapkasa.pro.yearly,
14-day free trial) removes the daily limit and unlocks pairing.

To see the paywall: either record 10 bills (any items, cash, Hotovo)
and start an 11th payment, the paywall appears instead of the payment
sheet, or open Menu and tap the pairing section. Purchases are
processed by StoreKit via RevenueCat; sandbox purchases work as usual.

DATA & PRIVACY
No accounts, no analytics, no ads. All sales data stays on the device.
The only data leaving the device: (a) anonymized purchase validation via
RevenueCat, (b) the optional pairing messages described above.
```

---

## Doplněk pro verzi 1.4.0: tombola (NÁVRH, čeká na souhlas)

Při odeslání 1.4.0 vložit do pole „Notes“ **za** text výše. Odstavec „NO ACCOUNTS“ výše
platí i pro 1.4.0 (přihlášení se nezobrazuje), podrobnosti v posledním odstavci bloku.

```
WHAT IS NEW IN 1.4.0: RAFFLE (TOMBOLA) HELPER FOR IN-PERSON EVENTS
Organisers of in-person events (school balls, club parties, fairs) often
run a raffle with paper tickets on site. Version 1.4.0 helps them keep
track of it:
- The ticket is an ordinary menu item ("Raffle ticket"). The organiser
  records its sale like any other item: cash handed over at the table, a
  card on the organiser's own terminal, or a bank-transfer QR code that the
  buyer scans in their own banking app to pay the organiser's account
  directly. As before, the app does not process or verify any payment.
- After the sale the app assigns ticket numbers (for example 10 to 19) and
  tells the seller which paper tickets to hand over.
- At the end of the event the organiser draws the winners among the sold
  ticket numbers, on the organiser's own device, prize by prize, the main
  prize last. "Winner not here, draw again" redraws for the same prize.
  Random numbers come from the device (crypto.getRandomValues).
- Optional instant-win mode: winning numbers are fixed in advance and a
  ticket can be checked by number.
- Prize handover is ticked off per winner; the winners list can be shared
  as text or as a PDF to print.

What the app does NOT do:
- No tickets, entries or chances are sold through the app or online. A
  buyer never uses the app; only the organiser's staff do.
- The app collects no money and pays nothing out. Prizes are physical
  goods or vouchers donated for the event and handed over in person.
- There is no real-money gaming, no betting and no in-app currency.
- The in-app text says the rules for raffles differ by country and
  municipality and that the organiser is responsible for any notification
  or permit.

Pro limit: without Tapkasa Pro or an event pass, a raffle can hold up to 10
prizes (counted as pieces in the prize list). The limit only applies when
prizes are added. It never blocks selling tickets or drawing winners.

TRY IT IN TWO MINUTES (one device)
1. Open the Menu tab, scroll below the product list to "Raffle" and tap
   "Turn on raffle". The raffle screen opens and a "Raffle ticket" item
   is added to the menu.
2. Tap "Paste prize list", paste for example
     TV
     3x Coffee voucher; Corner Cafe
     Cake
   and tap "Add prizes". Tap the star next to "TV" to make it the main
   prize.
3. Go to the Sell tab, tap the "Raffle ticket" card a few times, tap
   Charge, Cash, Exact and Done. The app shows the assigned
   ticket numbers.
4. Back in Menu, tap "Open raffle", then "Draw" and "Draw" again in the
   sheet. The winning number appears; "Show big number" displays it full
   screen. Keep drawing; the main prize comes last.
5. In the winners list tap "Hand over" next to a winner.
(Czech labels if you keep Czech: Tombola, Zapnout tombolu, Vložit seznam
cen, Přidat ceny, Los do tomboly, Prodej, Zaplatit, Hotově, Přesně,
Hotovo, Otevřít tombolu, Losovat, Ukázat velké číslo, Předat.)

ACCOUNTS IN THIS VERSION
The code contains an optional account feature for a later release. It is
switched off on our server for this version, so the app shows no sign-in
and no account anywhere, exactly as in 1.3.x. The only related network
traffic is one configuration request (GET /v1/config to our server) when
the Menu or the first-launch screen is opened. It carries no identifiers,
no token and no user data; the server answers that sign-in is not
available, and the app then hides the account section. No demo account
is needed.
```

Interní poznámky k bloku 1.4.0:

- Ověřeno proti `tapkasa/index.html` (větev `tapkasa-tombola`, f4c81dc): položka losu je běžná
  položka (`rfAddItemHere`), čísla přiděluje `rfAfterSale`/`rfAssign` po zaplacení, losování
  `rfDraw` s `crypto.getRandomValues`, limit `RF_FREE = 10` kusů jen v `rfCanAdd` (přidání ceny,
  vložení seznamu, zvýšení počtu kusů), losování ani prodej limit nekontrolují. Text o pravidlech
  podle země a obce je `rfLegal`. Pas na akci je jednorázový nákup na 72 hodin (`passTerms`).
- Konfigurační požadavek: `ckLoadConfig` → `cloudReq("GET", "/v1/config", undefined, "")`, bez těla
  a bez tokenu (jen hlavičky prohlížeče, jako každý požadavek, a IP adresa). Účet se nabízí jen
  když server vrátí `providers.email === true` (`ckOffered`).
- **Neověřeno**: že server opravdu vrací e-mailové přihlášení vypnuté (ověřit jedním GET na
  `/v1/config` před odesláním, při psaní návrhu jsem byl offline). Pokud ho mezitím zapneme,
  odstavec ACCOUNTS neplatí a recenze potřebuje demo účet.
- Starší odstavec DATA & PRIVACY výše nezmiňuje EET (od 1.2.0, jen čeština a koruny, vypnuté,
  dokud ho uživatel nezapne). Do bloku 1.4.0 jsem to nedával, aby se neřešilo víc věcí najednou;
  rozhodnutí na Davidovi.

---

## Interní komentář (nevkládat do formuláře)

### Proč je tam odstavec o platbách

Aby recenze nezařadila aplikaci mezi zpracovatele plateb (Guideline
3.1.5(a), fyzické zboží se smí platit mimo IAP; aplikace sama žádné
platby nezpracovává, jen je eviduje). Explicitně řečeno: žádné platební
SDK, žádné zadávání karet. To předchází žádostem o licence platební
instituce apod.

### Proč vysvětlujeme párování „na jednom zařízení"

Recenzent typicky testuje na jednom zařízení a funkci „vyžadující dvě
zařízení" by mohl označit za nefunkční. Text říká: (1) co párování
dělá, (2) že tlačítko **Otestovat spojení** ověří celou přenosovou
cestu bez druhého zařízení (zpráva odejde na relay a vrátí se zpět,
aplikace ukáže výsledek), (3) že druhé zařízení pouze zrcadlí frontu, nic dalšího by recenzent neviděl. Pokud by přesto chtěli dvě zařízení:
stejný build na druhém zařízení, Menu → opsat kód → Spojit.

### IAP gating, co musí souhlasit s realitou buildu

Popsané chování (10 zaplacených účtů/den zdarma, párování jen s Pro,
paywall při 11. platbě a při otevření párování) musí být v odevzdaném
buildu skutečně implementované. Před odesláním ověřit, že:

- limit se počítá na kalendářní den a resetuje o půlnoci lokálního času,
- paywall nabízí oba produkty + obnovu nákupů (Restore purchases, Apple ji vyžaduje, Guideline 3.8),
- na paywallu jsou cena, délka trvání, Restore purchases a odkazy na
  Privacy Policy a Terms of Use (EULA), bez nich bývá zamítnutí 3.1.2.
  Aplikace to už splňuje (odkazy vedou na
  `https://www.deriverge.com/tapkasa/privacy.html` a `…/terms.html`).
- **Pokud v konzolích zapnete 14denní trial** (doporučeno
  v `monetization.md`), doplňte na paywall i řádek o trialu („14 dní
  zdarma, potom {cena}“), nativní platební dialog ho sice ukáže sám,
  ale recenzenti chtějí zmínku i v aplikaci.

### Přílohy k recenzi

- App Review Information → kontakt: [DOPLŇ: jméno, telefon, e-mail].
- Demo účet: nechat pole prázdné + zaškrtnout, že přihlášení není třeba.
- Volitelně přiložit 30s screen-recording testovacího průchodu (body
  1-4 výše), u utilit v cizím jazyce výrazně zrychluje schválení.

### Poznámka pro Play Console

Google recenze obvykle poznámky nečte předem; stejné informace vložit
do App content → App access → „All functionality is available without
special access" + doplnit instrukce (formulář „Any other instructions")
textem výše, hlavně sekce o platbách a párování.
