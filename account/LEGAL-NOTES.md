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

## 4. Další veřejné texty, které stále tvrdí „bez účtu / data jen v zařízení“

Nalezeno ve složkách `fixbill/` a `tapkasa/` (bez privacy.html a terms.html). Neupravováno. Texty o šablonách na webu („what you type never leaves your browser“) platí dál a nejsou uvedené.

### Fixbill
- `fixbill/index.html`, `fixbill/en-gb/index.html`: og:description „No account, your data stays on your phone“; „No account needed“ (2×); „Your bank data never leaves your phone“; sekce soukromí „Fixbill needs no account … stored only on your device. We never see them.“ a „No account, no analytics, no ads, no tracking.“
- `fixbill/cs/index.html`: „Bez účtu, data zůstávají v telefonu“; „Data zůstávají v telefonu“; nadpis „Data zůstávají ve vašem telefonu“.
- `fixbill/de/index.html`: „Kein Konto, Ihre Daten bleiben auf dem Handy“; „Kein Konto nötig“ (2×); „Fixbill braucht kein Konto … nur auf Ihrem Gerät … Wir sehen sie nie“; „Kein Konto, keine Analyse …“.
- `fixbill/fr/index.html`: „Sans compte, vos données restent sur votre téléphone“; „Sans compte.“; nadpis „Vos données restent sur votre téléphone“.
- `fixbill/es/index.html`: „Sin cuenta, tus datos se quedan en tu móvil“; „Sin registro.“; nadpis „Tus datos se quedan en tu móvil“.
- `fixbill/it/index.html`: „Senza account, i tuoi dati restano sul telefono“; „I dati restano sul dispositivo“.
- `fixbill/pl/index.html`: „Bez konta, dane zostają w Twoim telefonie“; „zapisane tylko na Twoim urządzeniu. Nigdy ich nie widzimy“; „Bez konta, analityki, reklam i śledzenia“.
- `fixbill/pt/index.html`: „Sem conta, seus dados ficam no celular“; „ficam salvos apenas no seu aparelho. Nós nunca os vemos“.
- `fixbill/sk/index.html`: „Bez účtu, dáta zostávajú v telefóne“; „uložené len vo vašom zariadení a my ich nikdy nevidíme“.
- `fixbill/get/index.html`: „No account needed“.
- Šablony a návody (patička „Your data stays on your phone“ a obdoby): `fixbill/invoice-template/`, `fixbill/estimate-template/`, `fixbill/en-gb/builders-quote-template/`, `fixbill/en-gb/tradesman-invoice-template/`, `fixbill/cs/faktura-vzor/`, `fixbill/cs/cenova-nabidka-vzor/`, `fixbill/de/kostenvoranschlag-vorlage/`, `fixbill/de/rechnung-kleinunternehmer/`, `fixbill/fr/facture-auto-entrepreneur/`, `fixbill/fr/modele-devis-artisan/`, `fixbill/es/modelo-presupuesto-obra/`, `fixbill/it/modello-preventivo-edile/`, `fixbill/pt/modelo-orcamento-servico/`.
- `fixbill/support.html` (en, cs, de, fr): „Your data is stored only on your phone; we never receive it. Deleting the app deletes all of it, and it cannot be recovered.“

### Tapkasa
- Zdroj textů landing pages: `tapkasa/_build/texts_{cs,sk,en,de,fr,es,it,pl,pt}.py` (karta „Data zůstávají u vás / Žádný účet ani cloud“, FAQ „Kde jsou moje data? Jen ve vašem zařízení. Tapkasa nemá účty ani cloud.“, „Bez účtu, bez ověřování“, „No sign-up“). Opravit tady a stránky přegenerovat.
- Vygenerované stránky s týmiž větami: `tapkasa/pokladna.html`, `pokladna-na-festival.html`, `pokladna-na-jarmark.html`, `pokladna-na-vanocni-trh.html`, `pokladna-pro-spolek.html` („Nezakládá se žádný účet“), `pos.html`, `festival-pos.html`, `christmas-market-till.html`, `bake-sale-cash-register.html` („There is no account to create“, „No account, no verification, no fees“), `tapkasa/sk/index.html`, `sk/pokladna-na-skolsku-akciu/`, `sk/pokladna-na-vianocne-trhy/`, `tapkasa/de/index.html`, `de/vereinsfest/`, `de/weihnachtsmarkt/` („Die Daten bleiben auf dem Gerät“), `tapkasa/fr/index.html`, `fr/kermesse/`, `fr/marche-de-noel/`, `tapkasa/es/index.html`, `es/fiesta-del-colegio/`, `es/mercadillo-navideno/`, `tapkasa/it/index.html`, `it/festa-della-scuola/`, `it/mercatino-di-natale/`, `tapkasa/pl/index.html`, `pl/festyn-szkolny/`, `pl/jarmark-bozonarodzeniowy/`, `tapkasa/pt/index.html`, `pt/festa-da-escola/`, `pt/mercado-de-natal/`. Strukturovaná data FAQ (JSON-LD, „text“: „Only on your device. Tapkasa has no accounts and no cloud.“) jsou v hlavičce těchže souborů.
- Samotná webová aplikace `tapkasa/index.html`: úvodní obrazovka `obIntro` „No terminal and no sign-up. Everything stays on your device.“ (a překlady, např. pl, pt).
- „No sign-up / Sin registro / Bez rejestracji / Sem registo“ zůstává pravdivé jen ve smyslu „registrace není nutná“; zvážit přeformulování.
