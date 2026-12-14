# Texty obchodů po 27. 12. 2026 (návrh k 1.6.1)

Návrh, `store/meta/*.mjs` zatím beze změny. Platí od 27. 12. (konec vánočních
textů podle `seasonNow`) zhruba do konce března: plesová sezona a tomboly.
Jen to, co aplikace opravdu umí: pokladna, losy jako položka s čísly přidělenými
aplikací, slosování výherců, hlídání výdeje cen, práce bez internetu.

Délky jsou spočítané (znaky): podtitul App Storu nejvýš 30, krátký popis
Google Play nejvýš 80. Bez dlouhých pomlček.

Kam to patří, až to bude schválené: podtitul do `as.subtitle`, krátký popis do
`play.shortYear` (nebo do nového `play.shortBall`, pokud má `play()` v
`store/meta/index.mjs` dostat sezonu `ball` stejně jako propagační text).

| Jazyk (locale) | Podtitul App Storu | Znaků | Krátký popis Google Play | Znaků |
|---|---|---|---|---|
| cs | Trh, festival, ples, tombola | 28 | Pokladna na ples a tombolu: losy s čísly, slosování výherců, i bez internetu. | 77 |
| sk | Trh, festival, ples, tombola | 28 | Pokladňa na ples a tombolu: losy s číslami, žrebovanie výhercov, aj offline. | 76 |
| en-US | Raffles, fundraisers, fairs | 27 | Cash register for raffles & fundraisers: numbered tickets, prize draw, offline. | 79 |
| en-GB | Tombola, raffle, fete, market | 29 | Till for balls, raffles and tombolas: numbered tickets, prize draw, offline. | 76 |
| de | Ball, Tombola, Verein, Markt | 28 | Kasse für Ball und Tombola: nummerierte Lose, Gewinnerziehung, auch offline. | 76 |
| fr | Tombola, kermesse, buvette | 26 | Caisse pour bal et tombola : billets numérotés, tirage des gagnants, hors ligne. | 80 |
| es | Rifa, tómbola, feria, barra | 27 | Caja para bailes y rifas: papeletas numeradas, sorteo de premios, sin internet. | 79 |
| it | Lotteria, sagra, mercatino | 26 | Cassa per feste e lotterie: biglietti numerati, estrazione dei premi, offline. | 78 |
| pl | Bal, loteria, kiermasz, festyn | 30 | Kasa na bal i loterię fantową: numerowane losy, losowanie nagród, bez internetu. | 80 |
| pt | Rifa, sorteio, feira, bar | 25 | Caixa para bailes e rifas: bilhetes numerados, sorteio de prémios, sem internet. | 80 |

Poznámky k jazykům:

- **it:** slovo „tombola“ v italštině znamená hru podobnou bingu, proto
  „lotteria“ (losy s výhrami). „Sagra“ a „mercatino“ drží celoroční trhy.
- **pl:** „loteria fantowa“ je běžný název tomboly s věcnými cenami.
- **en-US:** „tombola“ Američané nehledají, proto „raffles“ a „fundraisers“;
  en-GB nese „tombola“ i „fete“ (britské školní a spolkové akce).
- **de:** „Ball“ míří na plesovou sezonu v Rakousku a Německu, „Verein“ a
  „Markt“ drží zbytek roku.
- **cs, sk:** „Trh, festival“ na začátku, aby podtitul platil i po březnu
  a nemusel se v dubnu měnit znovu.
