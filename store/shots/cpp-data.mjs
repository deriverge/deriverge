// Snímky vlastních produktových stránek (store/meta/cpp.mjs): nabídka stánku, nastavení, průběh prodeje a titulky.
// Zboží [název, cena] → položky g0…g5 v tomto pořadí; `dep` je cena zálohy (položky dep a ret), bez `dep` stánek zálohy nemá.
// Průběh `flow(h)` klepe ve skutečné aplikaci a fotí obrazovky (h.shot('jméno')); obrazovka `counter` (výdej na druhém
// zařízení) vzniká sama z prvních čtyř účtů. `shots`: co se z obrazovek složí, layout single/duo, barva a tři řádky titulku.
// Tombola (od 1.4.0): stejný průběh pro všechny tombolové stránky. Zapne tombolu v Menu, vloží seznam cen (první je
// hlavní, losuje se naposled), prodá 59 losů v šesti účtech, vylosuje všech 8 kusů cen (jednou „výherce tu není“),
// předá prvních pět cen. Obrazovky: rf-prizes (ceny), rf-sold (čísla losů po zaplacení), rf-draw (vylosované číslo),
// rf-big (velké číslo pro sál), rf-wins (výherní listina s předáním).
const raffle = (prizes) => async (h) => {
  await h.tab('menu'); await h.click('[data-rfon]');
  await h.click('[data-rfpaste]'); await h.fill('#rfPaste', prizes); await h.click('[data-rfpastedo]');
  await h.click('[data-rfpmain]');
  await h.scroll('section.sec:has(.rfp)', 8); await h.shot('rf-prizes');
  await h.top(); await h.tab('sell');
  await h.ticket(6); await h.add('g0', 2); await h.payExact(); await h.click('[data-cancel]');
  await h.ticket(3); await h.add('g1'); await h.add('g3'); await h.payExact(); await h.click('[data-cancel]');
  await h.ticket(10); await h.add('g4'); await h.payExact(); await h.shot('rf-sold'); await h.click('[data-cancel]');
  await h.ticket(20); await h.payExact(); await h.click('[data-cancel]');
  await h.ticket(8); await h.add('g2', 2); await h.payExact(); await h.click('[data-cancel]');
  await h.ticket(12); await h.payExact(); await h.click('[data-cancel]');
  await h.tab('menu'); await h.click('[data-rfopen]'); await h.click('[data-rfdraw]');
  await h.draw();
  await h.draw('[data-rfskip]');
  for (let i = 0; i < 7; i++) await h.draw();
  await h.shot('rf-draw');
  await h.click('[data-rfbig]'); await h.shot('rf-big');
  await h.click('[data-cancel]'); await h.click('[data-cancel]');
  for (let i = 0; i < 5; i++) await h.nth('[data-rfgive]', i);
  await h.top(); await h.shot('rf-wins');
};
export const PAGES = {
  'de-weihnachtsmarkt': {
    lang: 'de', cur: 'EUR', as: 'de-DE', event: 'Weihnachtsmarkt',
    goods: [['Glühwein', 4], ['Kinderpunsch', 3], ['Lebkuchen', 2.5], ['Bratwurst', 4.5], ['Eierpunsch', 4.5], ['Kakao', 3]], dep: 3,
    async flow(h) {
      await h.add('g0', 2); await h.add('g1'); await h.add('dep', 3);
      await h.shot('sell');
      await h.payCash([20]); await h.shot('cash'); await h.commit();
      await h.add('g3'); await h.add('g5'); await h.payCard(); await h.shot('card'); await h.commit();
      await h.add('g4', 2); await h.add('dep', 2); await h.payExact();
      await h.add('g0'); await h.add('g2'); await h.payExact(); await h.shot('kasa-after', { keepToast: true });
      // Gast bringt eine Tasse zurück und nimmt zwei neue Glühwein: Pfand wird verrechnet
      await h.add('g0', 2); await h.add('ret'); await h.toggle(); await h.shot('deposit');
      await h.payExact();
      await h.tab('history'); await h.shot('history');
    },
    shots: [
      { layout: 'single', a: 'sell', tone: 'red', lines: ['Kasse für den', 'Glühweinstand', 'Ohne Konto · ohne Internet'] },
      { layout: 'single', a: 'deposit', tone: 'blue', lines: ['Tasse zurück?', 'Pfand mit einem Tipp', 'Pfand rein, Pfand raus, getrennt gezählt'] },
      { layout: 'duo', a: 'kasa-after', b: 'counter', pills: true, bubble: true, tone: 'green', lines: ['Bestellnummern', 'auf dem zweiten Handy', 'Die Ausgabe liest Bestellungen vor'] },
      { layout: 'duo', a: 'cash', b: 'history', tone: 'yellow', lines: ['Rückgeld berechnet,', 'Umsatz gezählt', 'Bar und Karte, Übersicht am Abend'] },
      { layout: 'single', a: 'card', tone: 'ink', lines: ['Bar oder Karte', 'am eigenen Terminal', 'Keine Zahlungsabwicklung, nichts wird eingefroren'] },
    ],
  },
  'de-vereinsfest': {
    lang: 'de', cur: 'EUR', as: 'de-DE', event: 'Vereinsfest',
    goods: [['Bratwurst', 3], ['Pommes', 2.5], ['Kuchen', 1.5], ['Steak im Brötchen', 4.5], ['Bier', 3], ['Apfelschorle', 2]], dep: 1,
    async flow(h) {
      await h.add('g0', 2); await h.add('g1'); await h.add('g4', 2); await h.add('dep', 2);
      await h.shot('sell');
      await h.payCash([20]); await h.shot('cash'); await h.commit();
      await h.add('g3'); await h.add('g5'); await h.payCard(); await h.shot('card'); await h.commit();
      await h.add('g2', 3); await h.add('g5'); await h.payExact();
      await h.add('g0'); await h.add('g4'); await h.add('dep'); await h.payExact(); await h.shot('kasa-after', { keepToast: true });
      await h.add('g2', 2); await h.payExact();
      await h.tab('history'); await h.shot('history');
    },
    shots: [
      { layout: 'duo', a: 'kasa-after', b: 'counter', pills: true, bubble: true, tone: 'green', lines: ['Zwei Handys:', 'Kasse und Ausgabe', 'Die Ausgabe liest Bestellungen vor'] },
      { layout: 'single', a: 'sell', tone: 'red', lines: ['Festkasse für', 'Vereins- und Schulfest', 'Menü eintippen, sofort kassieren'] },
      { layout: 'duo', a: 'cash', b: 'history', tone: 'yellow', lines: ['Rückgeld berechnet,', 'Kasse gezählt', 'Bar und Karte, Übersicht am Abend'] },
      { layout: 'single', a: 'card', tone: 'ink', lines: ['Bar oder Karte', 'am eigenen Terminal', 'Keine Zahlungsabwicklung, nichts wird eingefroren'] },
    ],
  },
  'cs-spolky': {
    lang: 'cs', cur: 'CZK', as: 'cs', event: 'Školní jarmark',
    goods: [['Punč', 30], ['Káva', 40], ['Bábovka', 30], ['Chlebíček', 35], ['Perník', 25], ['Limonáda', 30]], dep: 50,
    async flow(h) {
      await h.add('g0', 2); await h.add('g2'); await h.add('dep', 2);
      await h.shot('sell');
      await h.payCash([200]); await h.shot('cash'); await h.commit();
      await h.add('g1'); await h.add('g3'); await h.payCard(); await h.shot('card'); await h.commit();
      await h.add('g4', 2); await h.add('g5'); await h.payExact();
      await h.add('g0'); await h.add('g2'); await h.payExact(); await h.shot('kasa-after', { keepToast: true });
      await h.add('g0', 2); await h.add('ret'); await h.toggle(); await h.shot('deposit');
      await h.payExact();
      await h.tab('history'); await h.shot('history');
    },
    shots: [
      { layout: 'duo', a: 'kasa-after', b: 'counter', pills: true, bubble: true, tone: 'green', lines: ['Výdej na', 'druhém telefonu', 'Objednávky s čísly, výdej je přečte nahlas'] },
      { layout: 'single', a: 'sell', tone: 'red', lines: ['Pokladna na ples,', 'jarmark i školní akci', 'Bez registrace · bez internetu'] },
      { layout: 'duo', a: 'cash', b: 'history', tone: 'yellow', lines: ['Vrácení spočítá,', 'tržbu sečte', 'Hotově i kartou, přehled na konci dne'] },
      { layout: 'single', a: 'deposit', tone: 'blue', lines: ['Záloha na hrnek', 'jedním ťuknutím', 'Zálohy vybrané a vrácené vidíte zvlášť'] },
      { layout: 'single', a: 'card', tone: 'ink', lines: ['Hotově, nebo kartou', 'na vlastním terminálu', 'Platby nezpracovává, proto nic nezmrazí'] },
    ],
  },
  'us-bake-sale': {
    lang: 'en', cur: 'USD', as: 'en-US', event: 'PTO bake sale',
    goods: [['Brownie', 2], ['Cookie', 1], ['Cupcake', 3], ['Pie slice', 4], ['Lemonade', 2], ['Coffee', 2]],
    state: { taxAdd: true, taxRate: '8.25', tips: true },
    async flow(h) {
      await h.add('g0', 2); await h.add('g2'); await h.add('g4', 2);
      await h.shot('sell');
      await h.pay(); await h.tip(10); await h.shot('method');
      await h.method('cash'); await h.notes([20]); await h.shot('cash'); await h.commit();
      await h.add('g1', 3); await h.add('g5'); await h.payCard(); await h.shot('card'); await h.commit();
      await h.add('g3'); await h.add('g5'); await h.payExact();
      await h.add('g2'); await h.add('g4'); await h.payExact(); await h.shot('kasa-after', { keepToast: true });
      await h.add('g0'); await h.add('g1', 2); await h.payExact();
      await h.tab('history'); await h.shot('history');
    },
    shots: [
      { layout: 'single', a: 'sell', tone: 'red', lines: ['Bake sale', 'cash register', 'No sign-up · works offline'] },
      { layout: 'single', a: 'method', tone: 'green', lines: ['Sales tax and tips', 'added at checkout', 'Or keep prices tax-inclusive'] },
      { layout: 'duo', a: 'cash', b: 'history', tone: 'yellow', lines: ['Change worked out,', 'every dollar counted', 'Sales tax and tips shown separately'] },
      { layout: 'single', a: 'card', tone: 'ink', lines: ['Cash, or card on', 'your own reader', 'The app never handles your money'] },
      { layout: 'duo', a: 'kasa-after', b: 'counter', pills: true, bubble: true, tone: 'blue', lines: ['Numbered orders', 'on a second phone', 'The counter reads new orders aloud'] },
    ],
  },
  'cs-tombola-ples': {
    lang: 'cs', cur: 'CZK', as: 'cs', event: 'Hasičský ples',
    goods: [['Víno', 60], ['Pivo', 45], ['Limonáda', 35], ['Chlebíček', 40], ['Zákusek', 50], ['Káva', 45]],
    flow: raffle('Televize; Elektro Novák\nVíkend v Krkonoších; Penzion U Lesa\n3x Poukaz na kávu; Kavárna U Lípy\nKoš dobrot; Pekárna Dvořák\nDort; Cukrárna Jana\nDětské kolo; Sport Kříž'),
    shots: [
      { layout: 'single', a: 'rf-draw', tone: 'red', lines: ['Tombola na ples', 'losuje za vás', 'Cenu po ceně, hlavní cenu naposled'] },
      { layout: 'single', a: 'rf-sold', tone: 'yellow', lines: ['Čísla losů', 'přidělí sama', 'Po zaplacení ukáže, které lístky podat'] },
      { layout: 'single', a: 'rf-wins', tone: 'green', lines: ['Výherní listina', 'a předání cen', 'Výherce tu není? Losujete znovu'] },
      { layout: 'single', a: 'rf-prizes', tone: 'blue', lines: ['Ceny i s dárci', 'vložíte seznamem', 'Výsledky jako text nebo PDF k tisku'] },
      { layout: 'single', a: 'rf-big', tone: 'ink', lines: ['Výherní číslo', 'pro celý sál', 'Papírové losy na místě, nic online'] },
    ],
  },
  'de-tombola': {
    lang: 'de', cur: 'EUR', as: 'de-DE', event: 'Feuerwehrball',
    goods: [['Sekt', 4], ['Bier', 3.5], ['Wein', 4], ['Brezel', 2.5], ['Würstchen', 3.5], ['Wasser', 2]],
    flow: raffle('Fernseher; Elektro Huber\nWellness-Wochenende; Hotel Seeblick\n3x Gutschein Café; Café am Markt\nPräsentkorb; Bäckerei Maier\nTorte; Konditorei Weber\nKinderfahrrad; Zweirad Schmid'),
    shots: [
      { layout: 'single', a: 'rf-draw', tone: 'red', lines: ['Tombola', 'für Ball und Verein', 'Gewinn für Gewinn, Hauptgewinn zuletzt'] },
      { layout: 'single', a: 'rf-sold', tone: 'yellow', lines: ['Losnummern', 'vergibt die App', 'Nach dem Bezahlen: welche Lose Sie ausgeben'] },
      { layout: 'single', a: 'rf-wins', tone: 'green', lines: ['Gewinnliste', 'und Gewinnausgabe', 'Gewinner nicht da? Neu ziehen'] },
      { layout: 'single', a: 'rf-prizes', tone: 'blue', lines: ['Gewinne mit Spendern', 'als Liste einfügen', 'Ergebnis als Text oder PDF zum Drucken'] },
      { layout: 'single', a: 'rf-big', tone: 'ink', lines: ['Gewinnnummer', 'groß für den Saal', 'Papierlose vor Ort, nichts online'] },
    ],
  },
  'us-raffle': {
    lang: 'en', cur: 'USD', as: 'en-US', event: 'Spring fundraiser',
    goods: [['Hot dog', 3], ['Pizza slice', 3], ['Soda', 1.5], ['Brownie', 2], ['Popcorn', 2], ['Coffee', 2]],
    flow: raffle('Smart TV; Main Street Electronics\nWeekend getaway; Lakeside Inn\n3x Coffee gift card; Corner Café\nGift basket; Oak Street Bakery\nBirthday cake; Sweet Spot Bakery\nKids bike; Hometown Cycles'),
    shots: [
      { layout: 'single', a: 'rf-draw', tone: 'red', lines: ['Raffle drawing,', 'prize by prize', 'Main prize drawn last'] },
      { layout: 'single', a: 'rf-sold', tone: 'yellow', lines: ['Ticket numbers', 'assigned for you', 'After payment it shows which tickets to hand over'] },
      { layout: 'single', a: 'rf-wins', tone: 'green', lines: ['Winners list', 'and prize handover', 'Winner not here? Draw again'] },
      { layout: 'single', a: 'rf-prizes', tone: 'blue', lines: ['Prizes and donors', 'pasted as a list', 'Results as text or a printable PDF'] },
      { layout: 'single', a: 'rf-big', tone: 'ink', lines: ['Winning number', 'big for the room', 'Paper tickets on site, nothing sold online'] },
    ],
  },
  'gb-tombola': {
    lang: 'en', cur: 'GBP', as: 'en-GB', event: 'Spring fair',
    goods: [['Tea', 1.5], ['Coffee', 2], ['Cake slice', 2.5], ['Bacon roll', 3.5], ['Squash', 1], ['Hot dog', 3]],
    flow: raffle('Smart TV; High Street Electronics\nSpa day for two; The Mill Spa\n3x Café voucher; The Corner Café\nHamper; Village Bakery\nCelebration cake; Rose Cottage Bakes\nKids bike; Town Cycles'),
    shots: [
      { layout: 'single', a: 'rf-draw', tone: 'red', lines: ['Raffle or tombola,', 'drawn prize by prize', 'Main prize drawn last'] },
      { layout: 'single', a: 'rf-sold', tone: 'yellow', lines: ['Ticket numbers', 'assigned for you', 'After payment it shows which tickets to hand over'] },
      { layout: 'single', a: 'rf-wins', tone: 'green', lines: ['Winners list', 'and prize handover', 'Winner not here? Draw again'] },
      { layout: 'single', a: 'rf-prizes', tone: 'blue', lines: ['Prizes and donors', 'pasted as a list', 'Results as text or a printable PDF'] },
      { layout: 'single', a: 'rf-big', tone: 'ink', lines: ['Winning number', 'big for the hall', 'Paper tickets on site, nothing sold online'] },
    ],
  },
};
