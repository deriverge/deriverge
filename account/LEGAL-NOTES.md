# Účet a synchronizace: podklady pro formuláře obchodů

Interní poznámky, nikam neodkazované. Všechno níže jsou **návrhy k potvrzení majitelem**, nic z toho zatím není vyplněné v App Store Connect ani v Play Console. Platí pro Fixbill 1.3.0 a příští verzi Tapkasy (volitelný účet, deriverge cloud).

## 1. App Store: App Privacy (návrh)

Obecně: účet je volitelný, ale Apple chce uvést i data, která se sbírají jen u části uživatelů. Všechna níže uvedená data jsou **propojená s uživatelem** (linked), účel jen **App Functionality**, **Tracking: No**. Žádná data pro reklamu, analytiku ani personalizaci.

### Fixbill

| Kategorie Apple | Typ dat | Linked | Účel |
|---|---|---|---|
| Contact Info | Email Address | ano | App Functionality |
| Contact Info | Name | ano | App Functionality |
| User Content | Photos or Videos (fotky zakázky, logo, podpis, razítko) | ano | App Functionality |
| User Content | Other User Content (klienti a jejich údaje, nabídky, faktury, ceník, platby) | ano | App Functionality |
| Identifiers | User ID (interní ID účtu, také předávané do RevenueCat) | ano | App Functionality |

K rozhodnutí:
- **Financial Info → Other Financial Info**: synchronizují se bankovní údaje z profilu firmy a importované bankovní transakce. Navrhuji uvést (linked, App Functionality).
- **Contact Info → Physical Address / Phone Number**: profil firmy obsahuje adresu (případně telefon) samotného uživatele. Pokud jde o údaje uživatele, spíš uvést.
- **Purchases → Purchase History** (RevenueCat): pokud je už dnes uvedené jako „not linked“, s účtem se z něj stává „linked“. Potvrzeno: u přihlášeného uživatele je app user ID v RevenueCat sdílené ID účtu, takže nákupy obou aplikací jsou navázané na stejné ID účtu.

### Tapkasa

| Kategorie Apple | Typ dat | Linked | Účel |
|---|---|---|---|
| Contact Info | Email Address | ano | App Functionality |
| Contact Info | Name | ano | App Functionality |
| User Content | Other User Content (menu, údaje prodejce, akce a účtenky) | ano | App Functionality |
| Identifiers | User ID | ano | App Functionality |

K rozhodnutí:
- **Contact Info → Phone Number / Physical Address**: údaje prodejce (adresa, telefon, e-mail) se synchronizují.
- **Od Tapkasy 1.6.0 (odběratel na účtence):** prodejce může k účtence zapsat odběratele (název nebo jméno, IČO, DIČ, adresa). S účtem se tyto údaje synchronizují stejně jako účtenky; patří pod User Content (Other User Content), u Googlu pod Other user-generated content. Jde o údaje třetích osob, které zadal uživatel, ne o údaje uživatele samotného. Zásady soukromí (`tapkasa/privacy.html`, bod 2 a seznam „Co se synchronizuje“) to od 7. 12. popisují v devíti jazycích, včetně dotazu do ARES (jen u koruny, posílá se jen zadané IČO).
- **Financial Info → Other Financial Info**: číslo účtu pro QR platby; tržby v účtenkách.
- **Purchases → Purchase History**: totéž jako u Fixbill, s účtem „linked“ (stejné sdílené ID účtu jako ve Fixbill).

### Fixbill: bankovní výpisy a Fio banka (pro oba formuláře)

- Výpisy se načítají ze souborů, které vybere uživatel, a čtou se v zařízení.
- Volitelné připojení Fio banky: aplikace volá rozhraní Fio banky (fioapi.fio.cz) přímo ze zařízení s tokenem, který zadá uživatel. Token je jen v zabezpečeném úložišti zařízení (Keychain / Keystore), nikdy se neposílá k nám a nesynchronizuje se. Fio banka vidí požadavek a IP adresu zařízení.
- Token tedy nesbíráme a do formulářů nepatří. Importované transakce a jejich párování s fakturami se u přihlášených synchronizují, proto návrh „Other Financial Info“ / „Other financial info“ výše.

## 2. Google Play: Data safety (návrh)

Pro obě aplikace:
- **Sbírá aplikace data?** Ano (jen u přihlášených).
- **Sdílí data s třetími stranami?** Ne. Cloudflare, Resend a RevenueCat jsou zpracovatelé (service providers), Play to za sdílení nepovažuje.
- **Šifrování při přenosu:** Ano.
- **Možnost požádat o smazání:** Ano, v aplikaci i na webu: `https://www.deriverge.com/account/` (odkaz na smazání účtu do sekce Account deletion).
- **Povinné nebo volitelné:** u všech typů níže **volitelné** (uživatel se nemusí přihlásit).
- **Zpracování jen dočasně (ephemeral):** Ne.
- **Účely:** App functionality, Account management.

Typy dat:
- Fixbill: Personal info → Email address, Name, User IDs; Photos and videos → Photos; App activity → Other user-generated content. K rozhodnutí: Financial info → Other financial info (bankovní údaje a transakce), Personal info → Address / Phone number (profil firmy), Financial info → Purchase history (RevenueCat, pokud už není uvedeno).
- Tapkasa: Personal info → Email address, Name, User IDs; App activity → Other user-generated content. K rozhodnutí: Financial info → Other financial info (číslo účtu pro QR, tržby), Personal info → Address / Phone number (údaje prodejce), Financial info → Purchase history.

## 3. Poznámka pro kontrolu (Apple a Google)

Návrh textu (anglicky, do App Review Information / Play App access):

> Signing in is optional. Every feature of the app works without an account; the account only syncs the user's own data between their devices through our servers in the EU. Users can sign in with e-mail and a one-time code, with Sign in with Apple or with Google, and can delete the account in the app (Fixbill: Settings, Account and sync, Delete account; Tapkasa: Menu, Account, Delete account) or at https://www.deriverge.com/account/. A review account exists: sign in with the e-mail address appreview@deriverge.com and the fixed code given in these review notes (no e-mail needs to be opened).

(Kontrolní účet už na serveru existuje: adresa appreview@deriverge.com má pevný kód, který funguje bez jakéhokoli e-mailu. Samotný kód v repozitáři není, majitel ho vloží do poznámek pro kontrolu ručně.)

## 4. Veřejné texty, které tvrdily „bez účtu / data jen v zařízení“

Stav 3. 12. 2026: přepsáno v této větvi, nasazovat až s vydáním Fixbillu 1.3.0 a Tapkasy 1.4.0. Do té doby na webu platí staré texty a jsou pravdivé.

Hotovo:
- Fixbill, stránky v deseti jazycích (zdroj `fixbill/_build/texts_lang.py`, `texts_intent.py`, `texts_intent2.py`, stránky přegenerované): popis pro sdílení, sekce soukromí, odrážky, strukturovaná data, poznámky u šablon. Smysl: funguje bez účtu, data zůstávají v telefonu, dokud si člověk nezapne synchronizaci; po přihlášení se ukládají i na naše servery v EU a účet jde kdykoli smazat.
- Tapkasa, stránky v devíti jazycích (zdroj `tapkasa/_build/texts_*.py`): karta o datech, otázka „Kde jsou moje data?“ (i ve strukturovaných datech), stránka pro spolky.
- `fixbill/support.html` (en, cs, de, fr): přenos dat na nový telefon přes účet, co se stane po smazání aplikace, nová otázka „Jak smažu svůj účet?“.
- `tapkasa/support.html` (9 jazyků): nová otázka o přenosu dat na další zařízení a smazání účtu.
- `fixbill/privacy.html` a `fixbill/terms.html` (en, cs, de, fr): odstavec o webové verzi (přihlášení povinné, kopie dat v úložišti prohlížeče do odhlášení, nic se v ní neprodává, Pro z mobilní aplikace platí i tam).

Po sloučení do `main` oba generátory spustit znovu (`python3 fixbill/_build/build.py`, `python3 tapkasa/_build/build.py`): přepisují i `sitemap.xml` a mezitím se mohly změnit jiné texty.

Zbývá:
- Úvodní obrazovka webové aplikace Tapkasy (`tapkasa/index.html`, `obIntro`) je už přepsaná ve větvi `tapkasa-ucet` (devět jazyků), tady se nemění.
- Webová verze Fixbillu se do `fixbill/app/` kopíruje až při vydání: v repu Fixbillu `tool/web/build-web.sh <cesta k deriverge-web>/fixbill/app` (ostré sestavení 1.3.0 je připravené na T7 v `ClaudeDev/fixbill-web-dist`, 28 MB, ověřené v prohlížeči).
- `fixbill/support.html`, otázka o obnovení nákupu: věta „předplatné z iPhonu se nepřenáší na Android“ zůstala. S účtem jde Pro za účtem (RevenueCat `logIn`), ale na skutečných zařízeních to není ověřené; větu upravit až po zkoušce.
- Texty „bez registrace / No sign-up / No account needed“ zůstaly: registrace opravdu není nutná.
- Texty o šablonách na webu („what you type never leaves your browser“) platí dál.
- Popisy v App Store a na Google Play (věty o datech jen v zařízení) se mění až s vydáním a se souhlasem majitele.
