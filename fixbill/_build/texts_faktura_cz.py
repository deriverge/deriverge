# Czech page "faktura online" (7 December 2026): the same generator as faktura-vzor (texts_intent.CS) with its own
# texts, for the searches "faktura online zdarma", "vystavit fakturu online", "faktura online bez registrace".
# The generator shares the draft with faktura-vzor (gen 'store'), so the supplier is ready on both pages.
# Legal content stays on faktura-vzor; this page links there. `body` is trusted HTML, everything else is escaped.
# No long dashes anywhere. No competitors named.
import copy

from texts_intent import CS

CS_ONLINE = dict(
    id='cs-faktura-online', lang='cs', html_lang='cs', path='cs/faktura-online/', phrase='faktura online zdarma',
    title='Faktura online zdarma bez registrace, s ARES a QR Platbou | Fixbill',
    desc='Vystavte fakturu online zdarma, bez registrace a bez e-mailu: firma z ARES podle IČO, QR Platba na '
         'faktuře a PDF hned. Pro neplátce i plátce DPH.',
    h1='Faktura online zdarma, bez registrace',
    lede='Vyplňte fakturu přímo tady na stránce a hned ji uložte jako PDF. Nechceme e-mail ani registraci. Firmu '
         'dodavatele i odběratele načtete z ARES podle IČO a z čísla účtu se na fakturu přidá QR Platba.',
    jump='Vystavit fakturu', crumb='Fixbill',
    card='Faktura online', card_text='Faktura online bez registrace a bez e-mailu: firma z ARES, QR Platba a PDF hned.',
    gen=copy.deepcopy(CS['gen']),
    body='''
<h2>Co generátor faktur umí</h2>
<ul>
<li><strong>Bez registrace a bez e-mailu.</strong> Stránku otevřete, fakturu vyplníte a uložíte. Nikam se nepřihlašujete a nic nepotvrzujete.</li>
<li><strong>Firma z ARES.</strong> Zadejte IČO a klepněte na Načíst z ARES. Doplní se název, adresa sídla a DIČ, pokud ho firma v registru má.</li>
<li><strong>QR Platba.</strong> Když vyplníte číslo účtu, na faktuře se objeví QR kód s částkou k úhradě a variabilním symbolem. Zákazník ho naskenuje v bankovní aplikaci a nic nepřepisuje. Číslo účtu generátor zkontroluje a sám převede na IBAN.</li>
<li><strong>Neplátce i plátce DPH.</strong> Neplátce zvolí „Neplátce DPH“, plátce sazbu 21 % nebo 12 % a faktura spočítá základ daně, DPH a částku k úhradě.</li>
<li><strong>PDF hned.</strong> Tlačítko Vytisknout nebo uložit PDF otevře tisk, tam zvolíte „Uložit jako PDF“. Na nic nečekáte a odkaz e-mailem nepotřebujete.</li>
<li><strong>Další faktura jedním klepnutím.</strong> Vaše údaje, číslo účtu a nastavení DPH zůstanou, odběratel a položky se vymažou a číslo faktury se zvýší o jedna.</li>
</ul>

<h2>Kde zůstávají vaše údaje</h2>
<p>Všechno, co vyplníte, zůstává ve vašem prohlížeči na tomto zařízení, abyste příště nemuseli své údaje psát znovu. Na náš server nic neposíláme. Jediná výjimka je tlačítko Načíst z ARES: po klepnutí se stránka zeptá veřejného registru ARES Ministerstva financí na zadané IČO, nic dalšího se neposílá. Uložené údaje smažete tlačítkem Začít znovu.</p>

<h2>Faktura za dvě minuty</h2>
<ol>
<li>Zadejte své IČO a načtěte údaje z ARES, nebo je vypište ručně.</li>
<li>Stejně doplňte odběratele.</li>
<li>Zkontrolujte číslo faktury, datum vystavení, datum uskutečnění plnění a splatnost.</li>
<li>Přidejte položky a zvolte režim DPH.</li>
<li>Vyplňte číslo účtu, na faktuře se objeví QR Platba.</li>
<li>Klepněte na Vytisknout nebo uložit PDF.</li>
</ol>
<p>Co všechno na faktuře musí být u neplátce a co navíc u plátce DPH, najdete ve <a href="/fixbill/cs/faktura-vzor/">vzoru faktury s povinnými údaji</a>.</p>

<h2>Když fakturujete pravidelně</h2>
<p>Na občasnou fakturu generátor stačí. Kdo fakturuje každý týden, ocení <a href="/fixbill/cs/">aplikaci Fixbill</a> v telefonu: vidí, kdo zaplatil a kdo je po splatnosti, a Fixbill ho na fakturu po splatnosti upozorní.</p>
''',
    fine='Generátor je obecná pomůcka, ne právní ani daňová rada. Stav k prosinci 2026. Ve sporných případech se '
         'obraťte na účetní nebo daňového poradce.',
    faq=[
        ('Opravdu nemusím zadávat e-mail?',
         'Ne. Fakturu vyplníte a uložíte jako PDF bez e-mailu, bez registrace a bez přihlášení.'),
        ('Odkud se berou údaje z ARES?',
         'Z veřejného registru ARES, který provozuje Ministerstvo financí. Po klepnutí na Načíst z ARES se stránka '
         'zeptá na zadané IČO a vyplní název, adresu sídla a DIČ. Údaje před uložením zkontrolujte.'),
        ('Jak funguje QR Platba na faktuře?',
         'QR kód nese číslo účtu jako IBAN, částku k úhradě v korunách, variabilní symbol a zprávu s číslem faktury '
         've formátu QR Platba podle standardu České bankovní asociace. Objeví se, jen když číslo účtu projde '
         'kontrolou a faktura je v korunách.'),
        ('Uloží se moje údaje?',
         'Jen ve vašem prohlížeči na tomto zařízení, aby byly připravené pro další fakturu. Smažete je tlačítkem '
         'Začít znovu nebo vymazáním dat prohlížeče.'),
        ('Je generátor zdarma?',
         'Ano, bez omezení počtu faktur. V aplikaci Fixbill je zdarma 5 dokladů měsíčně.'),
    ],
    app=dict(CS['app'], p='V aplikaci Fixbill máte faktury, nabídky i zákazníky pohromadě v telefonu a k tomu:'),
)
