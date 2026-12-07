# English texts of the Tapkasa landing pages. Facts follow tapkasa/README.md and the app texts (version 1.0.8).
# No prices (they come from the stores), no fiscal promises, no long dashes. `sections` bodies are trusted HTML.

T = dict(
    html_lang='en', hreflang='en', og_locale='en_US', name='English', currency='USD',
    gp_badge='badge-googleplay-en.png', as_alt='Download on the App Store', gp_alt='Get it on Google Play',
    brand_sub='Pocket POS', menu='Language',
    try_btn='Try it in your browser',
    qr_alt='QR code to download the Tapkasa app',
    qr_text='Point your phone camera at the code to get Tapkasa.',
    note='Free for 10 paid bills a day. No sign-up.',
    sticky='Pocket POS for stalls',
    ld_desc='A simple point of sale on your phone for market stalls, craft fairs, school events and fundraisers. It '
            'works out change, queues orders, tracks cup deposits and works offline. No account needed.',
    offer='Free for 10 paid bills a day. Tapkasa Pro is an in-app subscription (monthly or yearly).',
    h_how='How it works',
    how=[
        ('Type in your menu', 'Each item gets a name, a price and a colour. It takes a few minutes at home, or start '
                              'from the sample menu.'),
        ('Tap the cards', 'A tap adds one, a long press takes one off. The amount due is always at the bottom.'),
        ('Cash or card', 'For cash, Tapkasa works out the change. Take cards on your own reader and just mark the '
                         'sale as card in Tapkasa.'),
    ],
    h_feat='What Tapkasa does',
    feats=[
        ('Change without mental maths', 'Tap the note you were handed and see what to give back.'),
        ('Numbered order queue', 'Every paid bill gets a number and waits in the queue until you mark it as served.'),
        ('Till and pickup on two phones', 'A second device shows the orders and can read them aloud. Linking devices '
                                          'is part of Tapkasa Pro.'),
        ('Works with no signal', 'Everything runs on the phone. Two iPhones or two Android phones link up even '
                                 'without internet.'),
        ('Refundable deposits', 'A cup or mug deposit and its return as separate items, kept apart from your sales in '
                                'the totals.'),
        ('Your data stays with you', 'No account needed. Save a backup file wherever you like, or sign in and your '
                                     'devices stay in sync.'),
    ],
    h_shots='What Tapkasa looks like',
    shot_alts=['Tapkasa selling screen: coloured item cards with prices and the amount due',
               'Numbered order queue on a second phone',
               'Change worked out at checkout, with the sales summary for the day behind it'],
    h_not='What Tapkasa is not',
    nots=[
        'It is not a certified or fiscal cash register and it reports nothing to tax authorities. The sales summary '
        'is not a tax invoice or a customer receipt.',
        'It does not process card payments. You take cards on your own reader and Tapkasa only records the sale.',
        'It does not print receipts or tickets.',
    ],
    not_p='For stalls, fairs and occasional selling that is usually all you need. Check with your accountant or tax '
          'office which rules apply to you.',
    h_price='What it costs',
    price=[
        'Free: the whole menu, totals, deposits and data backup on one device, with 10 paid bills a day. A bill that '
        'only returns a deposit does not count towards the limit.',
        'Tapkasa Pro: unlimited bills and linking the till with a pickup device. It is a monthly or yearly '
        'subscription through the App Store or Google Play, with a 14-day free trial for new subscribers. You see '
        'the price in your currency in the app before you buy, and you can cancel any time in your store account.',
        'One subscription is enough for a stall: the second phone joins a device with Tapkasa Pro for free.',
    ],
    h_faq='Questions people ask',
    faq=[
        ('Is Tapkasa free?',
         'Yes, for up to 10 paid bills a day on one device. Unlimited bills and linking two devices need the Tapkasa '
         'Pro subscription, which new subscribers can try free for 14 days.'),
        ('Is it a certified or fiscal cash register?',
         'No. Tapkasa counts and records your sales, but it is not a certified register, sends nothing to tax '
         'authorities and does not issue tax invoices.'),
        ('Where is my data?',
         'On your device. Tapkasa works without an account: you can save a backup file and load it on a new phone. '
         'If you sign in, which is optional, your data is also stored on our servers in the EU so that your '
         'devices stay in sync.'),
        ('Which languages and currencies does it support?',
         'Nine languages (English, German, French, Spanish, Italian, Portuguese, Polish, Czech and Slovak) and 33 '
         'currencies, each with its own notes for working out change.'),
    ],
    cta_h='Try Tapkasa before your next event',
    h_more='More guides',
    f_support='Support', f_privacy='Privacy', f_terms='Terms', f_app='Open Tapkasa in the browser',
    f_langs='Languages', f_operator='Operator',
    pages=dict(
        stall=dict(
            path='pos.html', card='Market stall POS',
            title='Market Stall POS App: Sell With No Signal | Tapkasa',
            desc='A simple POS for your market stall, on your phone: coloured item cards, change worked out for you, '
                 'a numbered order queue on a second phone and cup deposits. Works offline, free for 10 bills a day.',
            h1='A market stall POS that fits in your pocket',
            eyebrow='For iPhone, Android and the browser',
            lede='Type in your menu, tap the coloured cards and Tapkasa does the counting: what to charge, what '
                 'change to give and what you took today. No sign-up, no hardware and no internet needed.',
            sections=[
                ('What it looks like at the stall',
                 '<p>A customer asks for two mulled wines and a pastry. You tap mulled wine twice, the pastry once, '
                 'and the amount is at the bottom of the screen. They hand you a twenty, you tap 20 and Tapkasa shows '
                 'the change. It takes a few seconds and nobody does sums in their head, not even a helper on their '
                 'first shift.</p>'),
                ('Two phones: till and pickup',
                 '<p>When a queue builds up, one phone takes the money and the other shows the orders with numbers. '
                 'The pickup phone ticks off what is ready and can read new orders aloud, so you do not have to look '
                 'at a screen with your hands full. Two iPhones or two Android phones link directly with no '
                 'internet; an iPhone and an Android phone need a connection.</p>'),
                ('Deposits on cups and mugs',
                 '<p>The “+ Add deposit” button adds two items to your menu: Deposit and Deposit return. A returned '
                 'cup is taken off the bill, and the totals show deposits taken and returned separately, so they '
                 'never get mixed up with your sales.</p>'),
                ('Know your takings at the end of the day',
                 '<p>The overview shows total sales, cash and card separately, and how many of each item you sold. '
                 'You can save a sales summary as a PDF, for example for your bookkeeper.</p>'),
            ],
            faq=[
                ('Do I need an internet connection?',
                 'No. Selling, totals and backups all run on the phone. You only need internet to download the app, '
                 'to buy Tapkasa Pro and to link an iPhone with an Android phone.'),
                ('Can a helper or volunteer use it?',
                 'Yes. A sale is a tap on a coloured card and a choice of Cash or Card. An item added by mistake '
                 'comes off with a long press.'),
            ],
        ),
        xmas=dict(
            path='christmas-market-till.html', card='Christmas market and craft fair till',
            title='Christmas Market and Craft Fair Till App | Tapkasa',
            desc='A till on your phone for Christmas markets and craft fairs: one tap per item, mug deposits, change '
                 'worked out for you. Works with no signal, no sign-up, free for 10 bills a day.',
            h1='A till for Christmas markets and craft fairs',
            eyebrow='Christmas markets, craft fairs, winter fêtes',
            lede='The square is packed, the mobile network is struggling and there is a queue at your stall. Tapkasa '
                 'runs on your phone with no internet, works out the change and keeps track of mug deposits. You can '
                 'set it up in a few minutes.',
            sections=[
                ('Mug deposits without the muddle',
                 '<p>In Menu, tap “+ Add deposit” and enter the amount. Tapkasa creates two items: Deposit and '
                 'Deposit return. Add the deposit with the mulled wine, tap the return when the mug comes back and '
                 'it is taken off the bill. If a customer is only returning a mug, Tapkasa shows how much to hand '
                 'back.</p><p>The totals list deposits taken and returned separately, so at closing time you know '
                 'how many mugs are still out and what your real sales were.</p>'),
                ('When the signal drops',
                 '<p>Selling, change and totals all run on the phone itself. Tapkasa does not log in anywhere and '
                 'does not check anything online, so a busy network or a used-up data plan cannot stop you in the '
                 'middle of the rush.</p>'),
                ('Handmade goods and one-off prices',
                 '<p>Save your regular items as coloured cards. For a one-off piece that is not on the menu, tap '
                 '“+ Other amount”, type the price and carry on. At the end of the day the overview shows what sold '
                 'and how many.</p>'),
                ('Tips for a cold day',
                 '<ul><li>Round your prices so change is easy.</li>'
                 '<li>Set up the menu at home in the warm and put your best sellers at the top.</li>'
                 '<li>Bring a power bank. The screen stays on while you sell, and batteries drain faster in the '
                 'cold.</li>'
                 '<li>Save a backup file before your first market day.</li></ul>'),
            ],
            faq=[
                ('Do deposit returns count towards the free daily limit?',
                 'No. A bill that only returns a deposit does not count towards the 10 paid bills a day.'),
                ('Is the free version enough for a Christmas market?',
                 'For a small stall with a handful of sales a day, yes. For a busy market Tapkasa Pro makes sense: '
                 'new subscribers get the first 14 days free, which covers two market weekends. Tapkasa warns you '
                 'before you reach the limit.'),
            ],
        ),
        club=dict(
            path='bake-sale-cash-register.html', card='Bake sale and school fair cash register',
            title='Bake Sale and School Fair Cash Register App | Tapkasa',
            desc='A cash register on your phone for bake sales, school fairs and fundraisers: volunteers tap the '
                 'items, the app works out change and the treasurer gets the totals as a PDF. No sign-up.',
            h1='A cash register for bake sales, school fairs and fundraisers',
            eyebrow='PTA events, club nights, church fêtes, charity stalls',
            lede='Volunteers take turns at the table and the treasurer wants to know what came in. Tapkasa keeps the '
                 'prices, works out the change and adds up the takings on a phone. No sign-up and no training.',
            sections=[
                ('Any volunteer can run it',
                 '<p>Items are big coloured cards, so nobody scrolls through a list or does sums in their head. Tap '
                 'what the customer asked for, choose Cash or Card, and for cash the screen shows the change. '
                 'Changing shifts means handing over the phone.</p>'),
                ('Exact totals for the treasurer',
                 '<p>The overview shows total sales, cash and card separately, and how many of each item were sold. '
                 'Send the sales summary to the treasurer or the committee as a PDF. After the event, tap Close '
                 'event: the takings go to the archive and next time you start from zero.</p>'),
                ('No sign-up, no verification, no fees',
                 '<p>Tapkasa asks for no registration, no charity number and no bank details, and it takes no cut '
                 'of what you raise. The money goes into your cash box. Unless you sign in, the data stays on the phone you use at the '
                 'table.</p>'),
                ('Bigger events: bar and kitchen',
                 '<p>At a dance or a summer fair one phone can take payments at the bar while another shows the '
                 'orders in the kitchen. One Tapkasa Pro subscription covers it, and new subscribers get a 14-day '
                 'free trial.</p>'),
            ],
            faq=[
                ('Is the free version enough for a school bake sale?',
                 'For a small sale, yes: 10 paid bills a day are free. If you expect more customers, start Tapkasa '
                 'Pro beforehand; new subscribers get a 14-day free trial.'),
                ('Does our club or PTA need to register?',
                 'No. You download Tapkasa and open it. You do not have to create an account and nothing is verified.'),
            ],
        ),
        festival=dict(
            path='festival-pos.html', card='Festival POS',
            title='Festival POS App: Order Queue on a Second Phone | Tapkasa',
            desc='A POS on your phone for festival stalls and food trucks: fast ordering, a numbered order queue, '
                 'till and pickup on two phones even with no internet. Try it in your browser right now.',
            h1='A festival POS that keeps the queue moving',
            eyebrow='Festivals, food trucks, gigs',
            lede='At a festival, speed is everything. Tapkasa cuts a sale down to a few taps, puts paid orders in a '
                 'numbered queue and links the till with the pickup point even where there is no signal.',
            sections=[
                ('An order in a few seconds',
                 '<p>Your menu is on coloured cards with the best sellers at the top. Tap what the customer asked '
                 'for and the amount is at the bottom. For cash, tap the note and Tapkasa shows the change.</p>'),
                ('Numbers instead of shouting',
                 '<p>Every paid bill gets a number. The pickup phone shows what to prepare, ticks off what is ready '
                 'and can read new orders aloud.</p>'),
                ('A field with no signal',
                 '<p>Two iPhones or two Android phones link directly, with no Wi-Fi and no mobile data. An iPhone '
                 'paired with an Android phone needs internet, so keep that in mind when you choose your '
                 'devices.</p>'),
                ('Cup deposits',
                 '<p>Add a cup deposit and its return as two items with the “+ Add deposit” button. The return is '
                 'taken off the bill and the totals keep deposits apart from sales.</p>'),
            ],
            faq=[
                ('Does linking two phones work without internet?',
                 'Between two iPhones or between two Android devices, yes, directly. An iPhone and an Android '
                 'device only link over the internet.'),
                ('Can I take card payments?',
                 'Yes, on your own card reader. In Tapkasa you just mark the sale as Card so that cash and card '
                 'totals add up.'),
            ],
        ),
        # Raffle from app version 1.4.0: facts from tapkasa/README.md "Tombola (od 1.4.0)" and RF_I18N.en in
        # tapkasa/index.html, button names as the app shows them. %AVAIL% is filled in by build.py (RAFFLE_IN_STORES).
        # No laws, no thresholds, no cash prizes (so no 50/50): the organiser handles permits.
        raffle=dict(
            path='raffle-app.html', card='Raffle app for fundraisers and events',
            title='Raffle App: Ticket Numbers, Prize Draw and Winners List | Tapkasa',
            desc='A raffle app for your fundraiser, school fair or club night: sell tickets at the till, Tapkasa numbers '
                 'them, draws the winners prize by prize and tracks prize handover. Winners list as a PDF.',
            h1='A raffle app for paper tickets: numbers, prize draw, winners list',
            eyebrow='Fundraisers, school fairs, club nights, galas and dances',
            lede='Sell raffle tickets at the same till as the drinks. Tapkasa gives every ticket sold a number, draws '
                 'the winners prize by prize, shows the number big enough for the whole hall and keeps track of '
                 'which prizes have been collected.',
            avail='%AVAIL%',
            shot=('%RAFFLE_SHOT%', 'The raffle screen in Tapkasa: tickets sold, prizes and the draw'),
            sections=[
                ('What the raffle in Tapkasa is for',
                 '<p>At a school fair, a club dance, a gala or a fundraising night the raffle always goes the same '
                 'way: people donate prizes, paper tickets are sold at the door or the bar, and later in the evening '
                 'the winners are drawn. Tapkasa keeps it in order. It knows how many tickets were sold and with '
                 'which numbers, which prizes are still to be drawn and who has already collected theirs.</p>'
                 '<p>In Tapkasa a raffle ticket is an ordinary menu item. You sell it like a drink or a slice of '
                 'cake, so it shows up in your takings, the overview and the sales summary. You bring the numbered '
                 'paper tickets yourself; Tapkasa does not print them.</p>'),
                ('How a raffle night goes with Tapkasa',
                 '<ol><li>In Menu, tap Raffle and Turn on raffle. A Raffle ticket item appears in your menu. You can '
                 'change the ticket name, the price and the first number in Raffle settings.</li>'
                 '<li>Add the prizes: a name, the quantity and, if you like, the donor. Paste prize list takes the '
                 'whole list at once: one prize per line, the quantity first and the donor after a semicolon, for '
                 'example “3x Coffee voucher; Corner Café”. Mark the main prize with the star and it is drawn '
                 'last.</li>'
                 '<li>Sell tickets. After payment Tapkasa shows the numbers of the tickets sold, for example no. 1 '
                 'to 3, and you hand over paper tickets with the same numbers. Numbers run in order from the first '
                 'number, which you set to match your ticket book.</li>'
                 '<li>Draw. Tap Draw and Tapkasa draws a number for the next prize. Prizes go in list order with '
                 'the main prize last, and Draw for another prize lets you change the order. Each ticket wins at '
                 'most once.</li>'
                 '<li>If nobody comes forward, tap Winner not here, draw again. The number stays in the results as '
                 'not present and is not drawn again.</li>'
                 '<li>Show big number puts the winning number on the whole screen so the hall can see it.</li>'
                 '<li>Check a ticket: type the number and Tapkasa tells you whether it won, what it won and whether '
                 'the prize has been handed over.</li>'
                 '<li>When a prize is collected, tap Hand over next to the winner. The winners list shows how many '
                 'prizes have been handed over.</li>'
                 '<li>At the end, share the winners list as text or save it as a PDF to print, for the notice board '
                 'or the committee.</li></ol>'),
                ('Instant win: check the ticket on the spot',
                 '<p>Instead of a draw at the end of the night you can choose Instant win in Raffle settings. Enter '
                 'the first and last ticket number and tap Set winning numbers. Tapkasa picks a random winning '
                 'number for every prize in advance, from the whole range, including tickets not sold yet. When '
                 'Tapkasa numbers the tickets, it shows right after payment whether one of the tickets just sold is '
                 'a winner, and the buyer can collect the prize straight away. Any other ticket can be checked by '
                 'its number.</p>'
                 '<p>Winning numbers can only be set again after a confirmation, and that only makes sense before '
                 'you publish the winners list. Once winners are set, the raffle type can no longer be changed.</p>'),
                ('Pre-printed ticket books or several tills',
                 '<p>Only one device gives out ticket numbers: the one that runs the raffle. If you sell pre-printed '
                 'ticket books, or a second till sells tickets too, turn numbering off in Raffle settings. Before '
                 'the draw you then enter the number ranges you sold, for example 1 to 150 and 301 to 342. Without '
                 'ranges, Tapkasa draws from the first number onwards, based on the tickets on your receipts.</p>'),
                ('What is free',
                 '<p>A raffle with up to 10 prizes is free. Prizes count by quantity, so “3x Voucher” is three. With '
                 'Tapkasa Pro or a running event pass you can add as many prizes as you like. Tapkasa never blocks '
                 'the draw, ticket checks or prize handover; the limit only applies to adding prizes.</p>'
                 '<p>Selling tickets is a normal payment, so on the free plan it counts towards the 10 paid bills a '
                 'day. One bill can hold any number of tickets. For an evening of ticket sales Tapkasa Pro is '
                 'usually the better fit, or the event pass: a one-time in-app purchase that unlocks Pro on this '
                 'device for 72 hours.</p>'),
                ('What the raffle in Tapkasa does not do',
                 '<ul><li>Only one device gives out ticket numbers. A second device can sell tickets but does not '
                 'number them, and the raffle screen reminds you of that.</li>'
                 '<li>The raffle is stored on this device only. It is not synced and does not move to a linked '
                 'phone, but it is part of the data backup.</li>'
                 '<li>It is a helper for paper ticket raffles on site. Tapkasa does not sell tickets online, does '
                 'not print them, is not the organiser of your raffle or a lottery operator, and pays nothing out. '
                 'The draw is for the prizes the organiser hands over at the event.</li>'
                 '<li>Raffle rules differ by country and local authority. The organiser is responsible for any '
                 'notification or permit.</li></ul>'),
            ],
            faq=[
                ('Which version of Tapkasa has the raffle?',
                 '%AVAIL% It is off by default; you turn it on in Menu.'),
                ('Is the draw fair?',
                 'Tapkasa draws with the device’s cryptographic random number generator, without favouring any '
                 'numbers. It draws from all tickets sold that have not won or dropped out yet. Each ticket wins at '
                 'most once, and the ticket of an absent winner is not drawn again.'),
                ('What if a ticket sale has to be undone?',
                 'If you reopen a receipt with tickets for editing or delete it, the numbers of the latest sale go '
                 'back and are used again. Numbers from an earlier sale are cancelled and drop out of the draw.'),
                ('Can I run a 50/50 raffle with it?',
                 'No. Tapkasa draws winners for the prizes on your prize list. It has no cash pot and pays nothing '
                 'out.'),
                ('Does the raffle end when I close the event?',
                 'No. Closing does not end the raffle; ticket numbers, prizes and winners stay. When you are done, '
                 'tap End raffle. Tapkasa lists any prizes not yet drawn or handed over and, after you confirm, '
                 'deletes the raffle and the ticket item from the menu. Receipts and sales stay.'),
                ('Do we need a permit for a raffle?',
                 'Tapkasa does not judge that. Raffle rules differ by country and local authority, and the organiser '
                 'is responsible for any notification or permit. Check with your local authority in good time.'),
            ],
        ),
        # Garage and yard sales, English (US) only (no hreflang). Google autocomplete en-US, client=chrome, measured
        # 6 Dec 2026: "garage sale cashier" -> garage sale cashier app, garage sale cash register, garage sale cash
        # box; "garage sale checkout" -> garage sale checkout app, garage sale checkout app free; "yard sale checkout"
        # -> garage sale checkout app; "garage sale cash register" -> yard sale cash register app; "apps for garage
        # sales" -> best apps for garage sales, app for rummage sales; "garage sale app" -> garage sale app free.
        # American spelling here because the app itself switches to US English with the dollar (EN_US in index.html).
        # Facts: "+ Other amount" adds a line named "Other item" (index.html, d.addcustom); Stats > "What sold" shows
        # every card with quantity and amount, keyed by name and price (ckSalesStats); no starting-cash field; two
        # registers on one pairing code receive each other's receipts; a joined device without Pro keeps its own 10
        # bills a day. No sales tax statements.
        garage=dict(
            path='garage-sale-cashier-app.html', card='Garage sale cashier app',
            title='Garage Sale Cashier App: Totals and Change on Your Phone | Tapkasa',
            desc='A cashier app for your garage or yard sale: tap what sold or type the price, see the total and the '
                 'change, and know what the sale made at the end. Works offline, free for 10 sales a day.',
            h1='A cashier app for your garage sale or yard sale',
            eyebrow='Garage sales, yard sales, moving sales, rummage sales',
            lede='Price stickers, a cash box and a line at the end of the driveway. Tapkasa adds up what each buyer '
                 'takes, shows the change to give back and keeps a running total, so at the end of the day you know '
                 'what the sale brought in.',
            sections=[
                ('Set it up the night before',
                 '<p>Make a card for each price you use a lot ($1, $2, $5) or for each kind of thing: books, kids’ '
                 'clothes, toys. Every card has a name, a price and a color. For anything priced on its own, like a '
                 'bike or a lamp, tap “+ Other amount” at the sale and type the price.</p>'),
                ('Checking out a buyer',
                 '<p>A neighbor brings three books, a lamp and a jacket. Tap Books three times, tap “+ Other amount” '
                 'and type 15 for the lamp, then tap the $5 card for the jacket. The total is at the bottom. They hand '
                 'you a fifty: tap Cash, tap 50, and Tapkasa shows the change. If someone pays by card on your own '
                 'reader, mark the sale as Card so the totals stay right. Tapped something by mistake? A long press '
                 'takes it off.</p>'),
                ('A second phone for a helper',
                 '<p>When the line gets long, a helper can check out buyers on a second phone with Tapkasa on it. '
                 'Set up the same cards on both phones the night before. Each phone keeps its own sales and its own '
                 'total, so at the end of the day you add the two totals together. The free limit of 10 paid sales '
                 'a day counts on each phone separately.</p>'),
                ('Several families, one sale',
                 '<p>Tapkasa does not know who brought which item. What it does show, under What sold in Stats, is '
                 'every card with how many sold and for how much. So if each family’s things go on cards of their '
                 'own, for example “Kim $1” and “Kim $5”, each family’s share is there to read. Prices typed with '
                 '“+ Other amount” show up as Other item, without a family name.</p>'
                 '<p>The other simple way: each family checks out its own buyers on its own phone, without linking. '
                 'Each phone then has its own total.</p>'),
                ('At the end of the day',
                 '<p>Stats shows the total, cash and card separately, and how many of each card sold. Tapkasa does '
                 'not track the starting cash you put in the box, so take that out before you compare. Save the sales '
                 'summary as a PDF or share it, then tap Close event and the next sale starts from zero.</p>'),
            ],
            faq=[
                ('Is there a free garage sale checkout app?',
                 'Tapkasa is free for up to 10 paid sales a day on one phone, with no sign-up. A busy sale often goes '
                 'past that. Then you need Tapkasa Pro, which new subscribers can try free for 14 days, or the event '
                 'pass: a one-time in-app purchase that unlocks Pro on that phone for 72 hours.'),
                ('Does it work with no Wi-Fi in the driveway?',
                 'Yes. Selling, change and totals run on the phone. You only need internet to download the app, to '
                 'buy Tapkasa Pro and to link an iPhone with an Android phone.'),
                ('Can it print receipts or price tags?',
                 'No. Tapkasa does not print receipts or tickets. Price your things with your own stickers.'),
            ],
        ),
    ),
)

# Raffle ticket generator page (tapkasa/raffle-tickets.js). Wording from Google suggestions of 7 December 2026, see
# RAFFLE-KEYWORDS.md. `form` labels the fields, `ex` fills the example, `ui` goes to the script (printed on the tickets
# and in messages), `app` explains how printed tickets fit the raffle in Tapkasa (%AVAIL% comes from build.py).
T['tickets'] = dict(
    path='printable-raffle-tickets.html', card='Printable raffle tickets with numbers',
    title='Printable Raffle Tickets with Numbers: Free Generator (PDF) | Tapkasa',
    desc='Free raffle ticket generator: type your event, pick the numbers and print numbered raffle tickets with '
         'tear-off stubs, or save them as a PDF. A4 or US Letter, right in your browser.',
    h1='Printable raffle tickets with numbers and tear-off stubs',
    lede='Type the name of your raffle, choose the first and last number and print. Every ticket gets its own number, '
         'and the stub repeats it for the draw. Free, no sign-up, and nothing leaves your browser.',
    rules='Check the local rules for raffles before you sell tickets.',
    form=dict(
        g_text='Ticket text', ev='Event or raffle name', org='Organiser (optional)', when='Date and place (optional)',
        price='Ticket price (optional)', g_no='Numbers', **{'from': 'First number'}, to='Last number',
        prefix='Prefix or series letter (optional)', pad='Same width for every number (001, 002, 003)',
        g_layout='Layout', layout='Tickets per page',
        layouts={5: '5 large tickets per page', 10: '10 tickets per page', 20: '20 small tickets per page'},
        stub='Tear-off stub with the same number', lines='Name and phone lines on the stub',
        blanks='Blank tickets (no prize)',
        blanks_help='For raffles where every ticket either wins or is a blank: the numbers above are the winning '
                    'tickets, and the blanks are printed after them. Leave 0 for a normal draw.',
        print='Print or save as PDF', reset='Back to the example',
        noscript='The generator needs JavaScript. Turn it on to make your tickets.',
        preview='Preview of the first page',
        preview_note='Fits A4 and US Letter. In the print dialog keep the scale at 100% (Actual size).'),
    ex=dict(ev='Spring Fair Raffle', org='Parent Teacher Association', when='March 20, 2027, school gym',
            price='$2 a ticket, 3 for $5'),
    ui=dict(no='No.', name='Name', phone='Phone', blank='No prize', status='Tickets: {n} · Pages: {p}',
            err_num='Enter whole numbers from 0 to 999999.',
            err_range='The last number must not be lower than the first.',
            err_cap='At most 2,000 tickets at a time, blanks included. Print the rest in a second run, for example '
                    'starting at 2001.'),
    sections=[
        ('How to print and cut the tickets',
         '<ul><li>Click Print or save as PDF. The browser prints on the paper chosen in its print dialog, A4 or US '
         'Letter. Keep the scale at 100% and switch off Fit to page.</li>'
         '<li>To keep a file, choose Save as PDF as the printer. You can print it again later or take it to a copy '
         'shop.</li>'
         '<li>Cut along the dashed lines. The dotted line marks the stub: fold it back and forth a few times before '
         'the event and it tears off cleanly.</li>'
         '<li>Thicker paper (120 to 160 g/m²) is easier to handle, and a different paper colour for each night or '
         'price keeps tickets from getting mixed up.</li>'
         '<li>Need more than 2,000 tickets? Print them in runs: 1 to 2000, then 2001 to 4000.</li></ul>'),
        ('Raffle tickets with blanks',
         '<p>Some raffles do without a draw: the buyer unfolds the ticket and sees right away whether it wins. For '
         'that, enter the winning tickets as the number range, for example 1 to 60 for 60 prizes, and the number of '
         'blanks, for example 440. The blanks carry the name of your event and “No prize” instead of a number, and '
         'they have no stub. Cut and fold all the tickets and mix them well in a box or a drum.</p>'),
    ],
    app=('Printed tickets and the raffle in Tapkasa',
         '<p>Tapkasa is our cash register app for stalls, school events and club nights. It also runs the raffle: '
         'you sell tickets at the till like any other item, Tapkasa draws the winning numbers prize by prize and keeps '
         'track of which prizes have been collected. Tapkasa does not print tickets, so the paper ones come from '
         'this page.</p>'
         '<p>Selling at one till: in Raffle settings, set the first number to the first number on your printed '
         'tickets. After each payment Tapkasa shows the numbers of the tickets sold, and you hand over the tickets '
         'with the same numbers. Selling in advance or at several tills: turn numbering off in Raffle settings and '
         'enter the number ranges you sold before the draw, for example 1 to 150 and 301 to 342. Leave the prefix '
         'empty if the paper tickets should carry exactly the numbers Tapkasa works with.</p>'
         '<p>%AVAIL% <a href="%RAFFLE%">How the raffle in Tapkasa works</a></p>'),
    faq=[
        ('Is the raffle ticket generator free?',
         'Yes. There is no sign-up and no watermark. The tickets are made in your browser and nothing is uploaded. '
         'Only this browser remembers the form, so you can come back and print more.'),
        ('How do I save the raffle tickets as a PDF?',
         'Click Print or save as PDF and choose Save as PDF as the printer in the print dialog (on Windows, '
         'Microsoft Print to PDF works too).'),
        ('Do the tickets fit A4 and US Letter paper?',
         'Yes. Each page of tickets is 186 by 250 mm, which fits both A4 and US Letter. Pick the paper in the print '
         'dialog and keep the scale at 100%. No ticket is split across two pages.'),
        ('How many raffle tickets can I print at once?',
         'Up to 2,000 tickets per run, with numbers up to 999999. For a bigger raffle, start the next run with the '
         'next number. With 20 small tickets per page, tickets 1 to 1000 take 50 pages.'),
        ('Can buyers write their name on the stub?',
         'Yes. Switch on the name and phone lines and the stub gets two lines to fill in. Keep the stubs in a box and '
         'you know whom to call if a winner has already gone home.'),
    ],
)
