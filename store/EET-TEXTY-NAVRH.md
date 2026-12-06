# Tapkasa: návrh českých textů obchodů k EET 2.0

Stav: **návrh, nic není nahráno ani odesláno.** Sepsáno 6. 12. 2026 ve větvi `tapkasa-eet-page`.
Počty znaků jsou spočítané po znacích (Unicode), stejně jako v `store/tool/clients.mjs` (`len`).

Základ: texty v `store/meta/cs.mjs` (z nich nahrávají skripty). Pozor, `store/live/appstore.json` a `store/live/play.json`
(stažené 23. 11. 2026) mají v popisu ještě starší znění, ale odrážka „Není fiskální pokladna (EET)…“ je v obou stejná.
Podtitul se liší: v `meta/cs.mjs` „Vánoční trh, jarmark, festival“, v živém stažení „Kasa na trh, festival i bar“.
Klíčová slova níže neopakují slova z žádného z nich.

Všechna tvrzení o aplikaci odpovídají kódu v `tapkasa/index.html` (EET od 1.2.0) a stránce
`tapkasa/eet-pokladna.html`. EET jsme ověřili jen proti testovacímu prostředí (Playground), ostré prostředí a iPhone
zatím ne; texty proto nic takového neslibují.

## 1. Odrážka v sekci CO TAPKASA NENÍ

Dnes:

> • Není fiskální pokladna (EET). Používejte ji tam, kde to předpisy dovolují: spolky, školní a farní akce, dobročinné prodeje, interní evidence.

Návrh (143 znaků):

> • Nevystavuje daňové doklady. Tržby do EET 2.0 posílá jen tehdy, když si EET v Menu zapnete. Zda se vás evidence týká, si ověřte na eet.gov.cz.

## 2. Nová sekce o EET 2.0 v popisu

Vložit před „VAŠE DATA JSOU VAŠE“ (582 znaků včetně nadpisu a zalomení):

```
EET 2.0 OD 1. LEDNA 2027
• Tapkasa umí každý zaplacený účet poslat do EET 2.0 sama, přímo z telefonu. Jen v korunách a jen když EET zapnete v Menu.
• Stačí pokladní certifikát (soubor .p12) z DIS+. Zprávy se podepisují v telefonu a soukromý klíč telefon neopustí.
• Bez signálu tržby počkají v telefonu a odešlou se, jakmile je zase spojení a aplikace je otevřená. Na tržby, které čekají dlouho, aplikace upozorní.
• Vrácený nebo smazaný účet jde do EET jako storno. Potvrzovací kód (POK) najdete u účtenky.
• Funguje i ve verzi zdarma. Výdej na druhém telefonu do EET nic neposílá.
```

S tím souvisí jedna odrážka v „VAŠE DATA JSOU VAŠE“, která by jinak se zapnutým EET neplatila. Dnes
„• Všechno zůstává ve vašem zařízení. Žádné účty, žádná analytika, žádné reklamy.“, návrh (136 znaků):

> • Všechno zůstává ve vašem zařízení. Žádné účty, žádná analytika, žádné reklamy. Se zapnutým EET jdou finanční správě jen údaje o tržbě.

Délka celého popisu po všech třech změnách:

| | dnes (`meta/cs.mjs`) | po změně | limit |
|---|---|---|---|
| App Store, popis | 3005 | 3645 | 4000 |
| Google Play, úplný popis | 3007 | 3647 | 4000 |

Celé znění pro App Store je na konci souboru (pro Google Play se liší jen slovem „Google Play“ místo „App Store“
v sekci ZDARMA A PRO).

## 3. Klíčová slova App Store (cs)

Dnes (100 znaků): `kasa,mobilní,svařák,punč,záloha,spolek,školní,akce,bufet,výdej,objednávky,offline,tržba,trhy,ples`

Návrh (98 znaků, bez mezer za čárkami):

```
eet,evidence,tržeb,2027,zdarma,svařák,punč,záloha,spolek,školní,akce,výdej,objednávky,offline,ples
```

- Nová: `eet`, `evidence`, `tržeb`, `2027`, `zdarma` (našeptávač Googlu 6. 12. 2026: „eet pokladna zdarma“,
  „eet aplikace zdarma“, „eet 2027 koho se týká“, „aplikace eet 2027“; hledání v App Store podle zadání: „eet“,
  „eet 2.0“, „eet pokladna“).
- Vypadla: `kasa` (v živém podtitulu „Kasa na trh…“ už je), `mobilní`, `bufet`, `tržba`, `trhy`.
- Zůstala slova vlastní stránky `cs-spolky` (`spolek`, `školní`, `ples`, `akce`), jinak by jí Apple klíčová slova
  nepřiřadil (`store/meta/cpp.mjs`).
- Žádné slovo z názvu („Tapkasa: Pokladna na stánek“) ani z podtitulu („Vánoční trh, jarmark, festival“, živě
  „Kasa na trh, festival i bar“). `pokladna` už je v názvu, proto tu není.
- Klíčová slova se mění jen s novou verzí aplikace.

## 4. Propagační text App Store na týdny kolem 1. 1. 2027

145 znaků (limit 170), jde měnit bez nové verze:

> EET 2.0 od 1. ledna 2027: Tapkasa pošle každý zaplacený účet do EET sama, přímo z telefonu. Bez signálu tržby počkají. Funguje i ve verzi zdarma.

## 5. Krátký popis Google Play (volitelně, na leden)

80 znaků (limit 80):

> Pokladna na stánek s EET 2.0: tržby do EET z mobilu, fronta objednávek, offline.

## 6. Vlastní produktová stránka „EET 2.0“ (jen nápad, nezakládat)

- Název stránky: **EET 2.0** (interní, zákazník ho nevidí).
- Locale: `cs`, `minVersion: '1.2.0'`.
- Klíčová slova (musí být v poli klíčových slov poslední schválené verze a žádná jiná stránka je nepoužívá):
  `eet`, `evidence`, `tržeb`, `2027`.
- Propagační text (146 znaků):

  > EET 2.0 v telefonu: certifikát z DIS+ nahrajete v Menu a Tapkasa pak každý zaplacený účet pošle do EET sama. Bez signálu tržby počkají v telefonu.

- Tři snímky obrazovky:
  1. **Menu, část EET 2.0 zapnutá**: „EET zapnuté“, řádek EIČ, provozovna a pokladna, „Certifikát platí do …“,
     „Odesláno N · čeká 0“ a tlačítka Vyzkoušet spojení a Odeslané tržby.
  2. **Nastavení EET (průvodce)**: čtyři kroky přes DIS+, pole Číslo evidenční jednotky (provozovny), Označení
     pokladny, Vybrat soubor .p12, Heslo k certifikátu, Mezní doba odezvy 2 / 5 / 10 s.
  3. **Přehled s účtenkami**: řádek „EET: odesláno N · čeká M“ pod tržbou a u účtenek „EET ✓“, k tomu otevřený panel
     „Účet v EET“ s potvrzovacím kódem POK.
- Pozor na snímky: z testovacího certifikátu aplikace ukazuje „testovací prostředí (Playground)“ a u záznamů „test“.
  Na snímky to nepatří; buď ostrý certifikát po 1. 1. 2027, nebo snímky upravené tak, aby text nelhal
  (bez „ostré prostředí“, když ostré prostředí ještě nikdo nezkoušel). Rozhodnout s Davidem.

## Celé navržené znění popisu (App Store, 3645 znaků)

```
Pokladna na stánek, vánoční trh, jarmark, festival i spolkovou akci. Naťukáte menu a za dvě minuty prodáváte: bez registrace, bez účtu a bez internetu.

Tapkasa prodej počítá a eviduje, platby nezpracovává. Proto vám nic nezmrazí, nic neověřuje a nebere žádné poplatky z plateb. Hotovost jde do kasírky, karta přes váš vlastní terminál.

Druhý telefon ukáže frontu objednávek s čísly a přečte je nahlas. Vratná záloha na hrnek nebo kelímek je na jedno ťuknutí. Zdarma 10 plateb denně, na celý trh si Tapkasu Pro vyzkoušíte 14 dní zdarma.

PRODEJ NA TŘI ŤUKNUTÍ
• Každá položka je barevná karta. Obsluha ji pozná dřív, než přečte název.
• Ťuknutím přidáte kus na účet, podržením karty jeden kus zase uberete.
• „+ Jiná částka“ vyřeší cokoli mimo menu.
• Špatně uložený účet vrátíte jedním ťuknutím zpět.

HOTOVĚ I KARTOU
• U hotovosti naťukáte, kolik vám zákazník podal, a Tapkasa spočítá, kolik vrátit.
• U karty účtujete na svém vlastním terminálu a v pokladně částku jen potvrdíte.

VRATNÉ ZÁLOHY
• Záloha na hrnek na svařák nebo na kelímek je karta jako každá jiná, vrácení zálohy je karta se zápornou cenou.
• Vrácení se od účtu odečte. Účet jen s vrácením se nepočítá do denního limitu a ve frontě se nepřipravuje.
• V přehledu vidíte zvlášť zálohy vybrané a vrácené.

FRONTA OBJEDNÁVEK A VÝDEJ
• Zaplacený účet se zařadí do fronty jako objednávka s číslem.
• Druhý telefon nebo tablet přepnete do role Výdej: objednávky se na něm objeví samy, položky odškrtáváte a „Vydáno“ objednávku uzavře.
• Výdej umí nové objednávky číst nahlas.
• Dva iPhony nebo dva telefony s Androidem (13 a novějším) se propojí i bez internetu. iPhone s Androidem k propojení internet potřebuje.

PŘEHLED A UZÁVĚRKA
• Tržba celkem, hotově a kartou, prodané kusy po položkách.
• Souhrn tržeb za zvolené období jako PDF s vašimi údaji a rozpisem DPH.
• Více akcí vedle sebe, uzávěrka akce s archivem.
• 9 jazyků a 33 měn.

EET 2.0 OD 1. LEDNA 2027
• Tapkasa umí každý zaplacený účet poslat do EET 2.0 sama, přímo z telefonu. Jen v korunách a jen když EET zapnete v Menu.
• Stačí pokladní certifikát (soubor .p12) z DIS+. Zprávy se podepisují v telefonu a soukromý klíč telefon neopustí.
• Bez signálu tržby počkají v telefonu a odešlou se, jakmile je zase spojení a aplikace je otevřená. Na tržby, které čekají dlouho, aplikace upozorní.
• Vrácený nebo smazaný účet jde do EET jako storno. Potvrzovací kód (POK) najdete u účtenky.
• Funguje i ve verzi zdarma. Výdej na druhém telefonu do EET nic neposílá.

VAŠE DATA JSOU VAŠE
• Všechno zůstává ve vašem zařízení. Žádné účty, žádná analytika, žádné reklamy. Se zapnutým EET jdou finanční správě jen údaje o tržbě.
• Zálohu dat uložíte zdarma do souboru a kdykoli z ní pokladnu obnovíte, třeba na novém telefonu.
• Výpadek signálu prodej nezastaví.

ZDARMA A PRO
Zdarma: celá pokladna na jednom zařízení, 10 zaplacených účtů denně. Na blížící se limit aplikace upozorní předem. Když zrovna nemáte signál, rozpracovaný účet dokončíte i tak a jednou dostanete rezervu 10 plateb navíc.
Tapkasa Pro (předplatné): neomezené účtování a propojení s druhým zařízením. Stánku stačí jedno předplatné, výdej se připojí zdarma. Nový předplatitel má 14 dní na vyzkoušení zdarma. Předplatné se účtuje přes App Store a zrušíte ho kdykoli v nastavení účtu.

CO TAPKASA NENÍ
• Nezpracovává platby a není platební terminál.
• Nevystavuje daňové doklady. Tržby do EET 2.0 posílá jen tehdy, když si EET v Menu zapnete. Zda se vás evidence týká, si ověřte na eet.gov.cz.
• Nevede sklad ani účetnictví.

Podmínky použití: https://www.deriverge.com/tapkasa/terms.html
Zásady ochrany soukromí: https://www.deriverge.com/tapkasa/privacy.html
```
