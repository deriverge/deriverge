# Texts of the dedicated VZT Montér calculator pages (added 6 December 2026), one search question per page:
#   de/etage-berechnen/            Etage berechnen (planar offset, round duct)       hreflang partner: en/duct-offset-calculator/
#   en/duct-offset-calculator/     duct offset calculator                            hreflang partner: de/etage-berechnen/
#   de/luftmenge-berechnen/        Luftmenge und Luftgeschwindigkeit im Rohr          no partner
#   de/druckverlust-lueftungskanal/ Druckverlust durch Reibung pro Meter              no partner
#   de/gleichwertiger-durchmesser/ gleichwertiger Durchmesser (Huebscher)            hreflang partner: en/equivalent-duct-diameter/
#   en/equivalent-duct-diameter/   equivalent duct diameter                          hreflang partner: de/gleichwertiger-durchmesser/
#   rychlost-vzduchu-v-potrubi/    rychlost vzduchu v potrubí (cs)                   no partner (not a translation of the DE page)
#
# Search phrases (Google Search Console of deriverge.com 7 Nov to 4 Dec 2026 and Google autocomplete 6 Dec 2026, given
# by the coordinating session): "rohr etage berechnen online", "etagenrechner", "etage berechnen 45 grad", "etage
# berechnen 15 grad faktor", "etage berechnen 30 grad faktor", "rohretagen berechnen formel", "rohretagen berechnen
# app kostenlos", "duct offset calculator", "duct offset formula", "round duct offset calculator", "luftmenge
# berechnen formel / rohr / kanal", "luftgeschwindigkeit kanal formel", "druckverlust lüftungskanal berechnen",
# "gleichwertiger durchmesser lüftung / formel / tabelle", "equivalent duct diameter calculator / formula".
#
# Where the statements come from
# 1. Maths (no source needed, every number is checked by test_vzt_pages.mjs against vzt.js): C = O / sin a,
#    A = O / tan a, Z = R tan(a/2), L = C - 2 Z, total = A + 2 Z, factors 1/sin a, 1/tan a, tan(a/2), rolling offset
#    O = sqrt(Oh^2 + Ov^2) and theta = atan(Oh / Ov), Q = v A 3600, A = pi d^2 / 4, d = sqrt(4 Q / (pi v 3600)),
#    1 l/s = 3.6 m3/h, Darcy-Weisbach, Reynolds number, hydraulic diameter 2ab/(a+b), Huebscher equation.
#    "Swamee-Jain differs from Colebrook-White by at most 1.5 % in the range of the table": computed by the test
#    (Colebrook solved by iteration, diameters 100 to 1250 mm, 1 to 10 m/s, k 0.09 and 0.15 mm).
#    "Huebscher gives about the same loss per metre": computed by the test for 400 x 200 mm at 1440 m3/h.
# 2. What the app and this calculator do: read in vzduchotechnika_app on 6 Dec 2026 (read only):
#    src/calc/offset.ts (planarOffset, rollingOffset, rectangularOffset with radius bend = duct size in the offset
#    plane x factor, mitred bends with "Überstand ab Achsschnittpunkt" used directly as Z, suggestion of the largest
#    smaller angle of 15/22.5/30/45/60/90, offsetOverallLength = A + 2 Z), app/odskok/rovinny.tsx (quick angles
#    15/30/45/60/90, own angle is PRO), src/monetization/features.ts (rolling offset, obstacle, own angle, tlak and
#    trasa are PRO; planar and rectangular offsets and conversions are free), src/calc/sizing.ts (Huebscher,
#    rectangleFromEquivalentDiameter, flow, nearest spiral sizes from the diameter rounded to whole mm),
#    src/data/series.ts (spiral series 63 to 1250 mm), src/calc/pressure.ts (Darcy-Weisbach, Swamee-Jain, 64/Re below
#    Re 2300, density 1.2 kg/m3, kinematic viscosity 15.11e-6 m2/s, roughness 0.09 / 0.15 mm, hydraulic diameter with
#    the real velocity for rectangular ducts, local losses dz = zeta rho/2 v^2), app/tlak/index.tsx and
#    app/prepocty/prutok.tsx (modes Q, v, D), src/i18n/locales/de.json (German labels: Etage, Versatz, Passstück,
#    Z-Maß, Gesamtlänge der Etage, Radiusbogen, Kniestück, Kniestück mit Leitblechen, Räumliche Etage).
#    App availability, languages, PRO as a one-time purchase: same facts as vzt_texts.py.
# 3. One physical value with an outside source:
#    Density of dry air at 20 °C and 1 atm: 1.2041 kg/m3. Wikipedia, "Density of air", table "Effect of temperature on
#    properties of air", row 20 °C (https://en.wikipedia.org/wiki/Density_of_air, opened 6 Dec 2026).
# Left out on purpose (no source opened): recommended or permitted air velocities, typical bend radii of catalogue
# bends, roughness values "according to" any standard, DIN/EN/VDI references, insertion lengths, aspect ratio
# advice, viscosity at a stated temperature, zeta values.
#
# Style: no long dashes, minus as "-", installer language. `lede`, section bodies and FAQ answers are trusted HTML
# made by functions of h (vzt_pages.H): h.n() prints a computed and checked number, h.cell() a checked table cell.

MORE = {
    'de': 'Ausführliche Rechner mit Formel, Tabelle und Beispiel',
    'en': 'Detailed calculators with formula, table and worked example',
    'cs': 'Podrobné kalkulačky se vzorcem, tabulkou a příkladem',
}

ANG = [15, 22.5, 30, 45, 60]


def _ang(h, a):
    return h.f(a, 1 if a % 1 else 0) + '°'


# ---------------------------------------------------------------------------------------------------- DE Etage
def _de_formula(h):
    return f'''<p>Bei einer Etage in einer Ebene kennen Sie den <b>Versatz O</b> (von Rohrachse zu Rohrachse gemessen), den <b>Bogenwinkel α</b> und den <b>Bogenradius R</b> in der Achse. Daraus ergibt sich alles andere:</p>
    <ul class="formulas">
      <li><code>C = O / sin α</code> <span>Diagonale von Achsschnittpunkt zu Achsschnittpunkt</span></li>
      <li><code>A = O / tan α</code> <span>Baulänge: Abstand der Achsschnittpunkte in Rohrrichtung</span></li>
      <li><code>Z = R · tan(α/2)</code> <span>Z-Maß eines Bogens: vom Achsschnittpunkt bis zum Bogenende</span></li>
      <li><code>L = C - 2 · Z</code> <span>Passstück: auf diese Länge schneiden Sie das Rohr</span></li>
      <li><code>E = A + 2 · Z</code> <span>Gesamtlänge der Etage in Rohrrichtung, vom Anfang des ersten bis zum Ende des zweiten Bogens</span></li>
    </ul>
    <p>Die Faktoren unten sind nichts anderes als <code>1 / sin α</code> und <code>1 / tan α</code>. Wer nur mit dem Faktor rechnet, bekommt das Achsmaß C. Das Passstück ist um zwei Z-Maße kürzer, weil jeder Bogen ein Stück der Diagonale selbst überbrückt. Katalogbögen haben hinter dem Bogen oft noch einen geraden Stutzen: Messen Sie das Z-Maß im Zweifel am Bogen, den Sie verbauen.</p>'''


def _de_factors(h):
    rows = [(_ang(h, a), [h.cell('offset', (0, 1, a, 0), 'C', 3), h.cell('offset', (0, 1, a, 0), 'A', 3),
                          h.cell('offset', (0, 0, a, 1), 'arm', 3)]) for a in ANG]
    t = h.table('Etagenfaktoren für Bogenwinkel 15° bis 60°',
                ['Bogenwinkel α', 'Diagonale C = O ×', 'Baulänge A = O ×', 'Z-Maß Z = R ×'], rows)
    return f'''<p>So rechnen Sie ohne Rechner: Versatz mal Faktor ergibt Diagonale und Baulänge, Bogenradius mal Faktor ergibt das Z-Maß eines Bogens.</p>
    {t}
    <p>Beispiel 30°: Der Faktor für die Diagonale ist genau {h.n('offset', (0, 1, 30, 0), 'C', 3)}, ein Versatz von 400 mm ergibt also {h.n('offset', (0, 400, 30, 0), 'C', 0)} mm von Achsschnittpunkt zu Achsschnittpunkt. Bei 15° ist die Diagonale {h.n('offset', (0, 1, 15, 0), 'C', 3)}-mal so lang wie der Versatz, bei 60° nur {h.n('offset', (0, 1, 60, 0), 'C', 3)}-mal.</p>'''


def _de_example(h):
    a = (200, 500, 45, 200)
    b = (315, 300, 30, 315)
    return f'''<p><b>Wickelfalzrohr Ø200, Versatz 500 mm, Bögen 45° mit Radius 1,0 × D = 200 mm:</b></p>
    <ol class="steps">
      <li>Diagonale: <code>C = 500 / sin 45°</code> = {h.n('offset', a, 'C', 1)} mm</li>
      <li>Z-Maß je Bogen: <code>Z = 200 · tan 22,5°</code> = {h.n('offset', a, 'arm', 1)} mm</li>
      <li>Passstück: <code>L = C - 2 · Z</code> = {h.n('offset', a, 'L', 1)} mm, also <b>{h.n('offset', a, 'L', 0)} mm</b> schneiden</li>
      <li>Baulänge A = {h.n('offset', a, 'A', 0)} mm, Gesamtlänge der Etage <code>E = A + 2 · Z</code> = {h.n('offset', a, 'total', 0)} mm</li>
    </ol>
    <p><b>Ø315, Versatz 300 mm, Bögen 30°, Radius 315 mm:</b> Diagonale {h.n('offset', b, 'C', 0)} mm, Z-Maß {h.n('offset', b, 'arm', 1)} mm, Passstück {h.n('offset', b, 'L', 0)} mm.</p>'''


def _de_radius(h):
    rows = [(f'{h.f(k, 1)} × D = {h.f(k * 200, 0)} mm', [h.cell('offset', (200, 500, 45, k * 200), 'arm', 0),
                                                       h.cell('offset', (200, 500, 45, k * 200), 'L', 0),
                                                       h.cell('offset', (200, 500, 45, k * 200), 'total', 0)])
            for k in (0.6, 1.0, 1.5, 2.0)]
    t = h.table('Ø200, Versatz 500 mm, Bögen 45°: Einfluss des Bogenradius',
                ['Bogenradius R', 'Z-Maß (mm)', 'Passstück L (mm)', 'Gesamtlänge E (mm)'], rows)
    f = (250, 150, 60, 250)
    return f'''<p>Die Diagonale hängt nur von Versatz und Winkel ab. Der Radius bestimmt, wie viel davon die Bögen selbst wegnehmen: Je größer R, desto länger das Z-Maß und desto kürzer das Passstück.</p>
    {t}
    <p>Bei großem Winkel und kleinem Versatz kann das Passstück negativ werden, dann würden sich die Bögen überlappen. Beispiel Ø250, Versatz 150 mm, 60°, R = 250 mm: Diagonale {h.n('offset', f, 'C', 0)} mm, zwei Z-Maße zusammen {h.n('offset', f, 'arm', 0, mul=2)} mm, Passstück {h.n('offset', f, 'L', 0)} mm. Der Rechner schlägt dann den größten kleineren Winkel der Reihe 15, 22,5, 30, 45, 60 und 90° vor, mit dem es passt, hier 45° mit einem Passstück von {h.n('offset', (250, 150, 45, 250), 'L', 0)} mm.</p>'''


def _de_more(h):
    r = (300, 400)
    return f'''<p><b>Räumliche Etage.</b> Liegt der Versatz zugleich seitlich und in der Höhe, rechnen Sie mit dem tatsächlichen Versatz <code>O = √(Os² + Oh²)</code> (Os seitlich, Oh in der Höhe) und drehen beide Bögen um <code>θ = arctan(Os / Oh)</code> gegenüber einer Etage nur in der Höhe. Danach geht es weiter wie oben. Beispiel: 300 mm seitlich und 400 mm in der Höhe ergeben einen Versatz von {h.n('rolling', r, 'O', 0)} mm und eine Verdrehung von {h.n('rolling', r, 'theta', 1)}°. Dieser Web-Rechner macht das nicht, die App rechnet die räumliche Etage mit PRO.</p>
    <p><b>Rechteckkanal.</b> Am Rechteckkanal gilt dieselbe Geometrie. Beim Radiusbogen nimmt die App als Radius das Kanalmaß in der Versatzebene (Breite oder Höhe) mal dem gewählten Faktor. Bei Kniestück und Kniestück mit Leitblechen geben Sie in der App statt des Radius den Überstand ab Achsschnittpunkt ein, er wird direkt als Z-Maß abgezogen. Die Etage am Rechteckkanal ist in der App kostenlos, dieser Web-Rechner rechnet nur Rundrohr.</p>'''


def _de_faq():
    a = (200, 500, 45, 200)
    return [
        ('Wie berechne ich eine Etage mit 45 Grad?', lambda h: f'Versatz mal {h.n("offset", (0, 1, 45, 0), "C", 3)} ergibt die Diagonale, davon ziehen Sie zwei Z-Maße ab. Das Z-Maß eines 45°-Bogens ist R mal {h.n("offset", (0, 0, 45, 1), "arm", 3)}. Bei Ø200, 500 mm Versatz und R = 200 mm: {h.n("offset", a, "C", 0)} mm minus 2 × {h.n("offset", a, "arm", 0)} mm ergibt ein Passstück von {h.n("offset", a, "L", 0)} mm.'),
        ('Welcher Faktor gilt für 15°, 30° und 60°?', lambda h: f'Für die Diagonale 15°: {h.n("offset", (0, 1, 15, 0), "C", 3)}, 30°: {h.n("offset", (0, 1, 30, 0), "C", 3)}, 60°: {h.n("offset", (0, 1, 60, 0), "C", 3)}. Für die Baulänge 15°: {h.n("offset", (0, 1, 15, 0), "A", 3)}, 30°: {h.n("offset", (0, 1, 30, 0), "A", 3)}, 60°: {h.n("offset", (0, 1, 60, 0), "A", 3)}. Die vollständige Tabelle mit 22,5° und 45° steht oben.'),
        ('Wie lautet die Formel für Rohretagen?', lambda h: 'Diagonale C = O / sin α, Baulänge A = O / tan α, Z-Maß Z = R · tan(α/2), Passstück L = C - 2 · Z. O ist der Versatz von Achse zu Achse, α der Bogenwinkel, R der Bogenradius in der Achse.'),
        ('Muss ich die Bögen abziehen?', lambda h: 'Ja. Der Faktor allein liefert das Achsmaß von Achsschnittpunkt zu Achsschnittpunkt. Das Rohr dazwischen ist um zwei Z-Maße kürzer, sonst wird die Etage zu lang.'),
        ('Warum kommt ein negatives Passstück heraus?', lambda h: 'Dann ist der Versatz für diesen Winkel und diesen Radius zu klein, die Bögen würden sich überlappen. Ein kleinerer Bogenwinkel oder ein Bogen mit kleinerem Radius hilft. Der Rechner nennt den passenden Winkel.'),
        ('Gibt es den Etagenrechner als App?', lambda h: 'Ja, VZT Montér ist kostenlos für iPhone und Android und funktioniert offline. Etagen am Rundrohr mit 15, 30, 45, 60 und 90° und am Rechteckkanal sind kostenlos. Räumliche Etage, Etage über Hindernis und ein eigener Winkel wie 22,5° gibt es mit PRO, einem Einmalkauf ohne Abo.'),
    ]


DE_OFFSET_C = dict(
    h3='Etagenrechner: Passstück am Wickelfalzrohr',
    intro='Versatz von Achse zu Achse, Bogenwinkel und Bogenradius eingeben. Dezimalzahlen dürfen Sie mit Komma schreiben.',
)

ETAGE_DE = dict(
    code='de', slug='etage-berechnen', group='offset',
    title='Etage berechnen: Rechner, Formel, Faktoren | VZT Montér',
    desc='Rohr-Etage online berechnen: Passstück, Diagonale und Baulänge für 15°, 22,5°, 30°, 45° und 60°, mit Bogenradius. Formel, Faktortabelle und Rechenbeispiel.',
    crumb='Etage berechnen', crumb_label='Brotkrumen',
    link='Etage berechnen', link_sub='Passstück, Formel und Faktoren für 15° bis 60°',
    h1='Etage berechnen: Passstück zwischen zwei Bögen',
    lede='Für Wickelfalzrohr und Lüftungsrohr in einer Ebene: Versatz, Bogenwinkel und Bogenradius eingeben, das Passstück ablesen. Darunter stehen die Formel, die Faktoren für 15° bis 60° und ein Rechenbeispiel.',
    calcs=[dict(kind='offset', id='etagenrechner', c=DE_OFFSET_C, total='Gesamtlänge der Etage E')],
    sections=[
        ('formel', 'Formel für die Etage', _de_formula),
        ('faktoren', 'Etagenfaktoren für 15°, 22,5°, 30°, 45° und 60°', _de_factors),
        ('beispiel', 'Rechenbeispiel', _de_example),
        ('radius', 'Was der Bogenradius ändert', _de_radius),
        ('raeumlich', 'Räumliche Etage und Rechteckkanal', _de_more),
    ],
    faq_h2='Häufige Fragen zur Etage', faq=_de_faq(),
    rel_h2='Weitere Lüftungsrechner', rel_landing='Alle vier Rechner auf einer Seite', rel_landing_sub='mit Segmentbogen und App',
    cta_h2='Etagen in der App rechnen',
    cta_sub='VZT Montér rechnet Etagen am Rundrohr und am Rechteckkanal kostenlos, offline und ohne Konto. Räumliche Etage und Etage über Hindernis mit PRO als Einmalkauf.',
)


# ---------------------------------------------------------------------------------------------------- EN offset
def _en_formula(h):
    return f'''<p>For an offset in one plane you know the <b>offset O</b> (measured centreline to centreline), the <b>elbow angle α</b> and the <b>centreline radius R</b> of the elbows. Everything else follows:</p>
    <ul class="formulas">
      <li><code>C = O / sin α</code> <span>diagonal from one centreline intersection to the other</span></li>
      <li><code>A = O / tan α</code> <span>axial run: distance between the intersections along the duct</span></li>
      <li><code>Z = R · tan(α/2)</code> <span>elbow leg: from the centreline intersection to the end of the bend</span></li>
      <li><code>L = C - 2 · Z</code> <span>fit piece: the length you cut the duct to</span></li>
      <li><code>E = A + 2 · Z</code> <span>overall length of the offset along the duct, from the start of the first bend to the end of the second</span></li>
    </ul>
    <p>The factors below are just <code>1 / sin α</code> and <code>1 / tan α</code>. A factor alone gives the centreline length C. The fit piece is two elbow legs shorter, because each elbow covers part of the diagonal itself. Catalogue elbows often have a straight spigot after the bend, so if in doubt measure the leg on the elbow you are fitting.</p>
    <p>All sizes on this page are metric: millimetres for lengths, degrees for angles.</p>'''


def _en_factors(h):
    rows = [(_ang(h, a), [h.cell('offset', (0, 1, a, 0), 'C', 3), h.cell('offset', (0, 1, a, 0), 'A', 3),
                          h.cell('offset', (0, 0, a, 1), 'arm', 3)]) for a in ANG]
    t = h.table('Duct offset factors for 15° to 60° elbows',
                ['Elbow angle α', 'Diagonal C = O ×', 'Axial run A = O ×', 'Elbow leg Z = R ×'], rows)
    return f'''<p>Without a calculator: offset times factor gives the diagonal and the axial run, centreline radius times factor gives the leg of one elbow.</p>
    {t}
    <p>Example at 30°: the diagonal factor is exactly {h.n('offset', (0, 1, 30, 0), 'C', 3)}, so a 400 mm offset gives {h.n('offset', (0, 400, 30, 0), 'C', 0)} mm between the centreline intersections. At 15° the diagonal is {h.n('offset', (0, 1, 15, 0), 'C', 3)} times the offset, at 60° only {h.n('offset', (0, 1, 60, 0), 'C', 3)} times.</p>'''


def _en_example(h):
    a = (200, 500, 45, 200)
    b = (315, 300, 30, 315)
    return f'''<p><b>Spiral duct Ø200, 500 mm offset, 45° elbows with radius 1.0 × D = 200 mm:</b></p>
    <ol class="steps">
      <li>Diagonal: <code>C = 500 / sin 45°</code> = {h.n('offset', a, 'C', 1)} mm</li>
      <li>Leg of each elbow: <code>Z = 200 · tan 22.5°</code> = {h.n('offset', a, 'arm', 1)} mm</li>
      <li>Fit piece: <code>L = C - 2 · Z</code> = {h.n('offset', a, 'L', 1)} mm, so cut <b>{h.n('offset', a, 'L', 0)} mm</b></li>
      <li>Axial run A = {h.n('offset', a, 'A', 0)} mm, overall length <code>E = A + 2 · Z</code> = {h.n('offset', a, 'total', 0)} mm</li>
    </ol>
    <p><b>Ø315, 300 mm offset, 30° elbows, radius 315 mm:</b> diagonal {h.n('offset', b, 'C', 0)} mm, elbow leg {h.n('offset', b, 'arm', 1)} mm, fit piece {h.n('offset', b, 'L', 0)} mm.</p>'''


def _en_radius(h):
    rows = [(f'{h.f(k, 1)} × D = {h.f(k * 200, 0)} mm', [h.cell('offset', (200, 500, 45, k * 200), 'arm', 0),
                                                       h.cell('offset', (200, 500, 45, k * 200), 'L', 0),
                                                       h.cell('offset', (200, 500, 45, k * 200), 'total', 0)])
            for k in (0.6, 1.0, 1.5, 2.0)]
    t = h.table('Ø200, 500 mm offset, 45° elbows: effect of the elbow radius',
                ['Centreline radius R', 'Elbow leg (mm)', 'Fit piece L (mm)', 'Overall length E (mm)'], rows)
    f = (250, 150, 60, 250)
    return f'''<p>The diagonal depends only on the offset and the angle. The radius decides how much of it the elbows take up: the larger R, the longer the leg and the shorter the fit piece.</p>
    {t}
    <p>With a steep angle and a small offset the fit piece can come out negative, which means the elbows would overlap. Example Ø250, 150 mm offset, 60°, R = 250 mm: diagonal {h.n('offset', f, 'C', 0)} mm, both legs together {h.n('offset', f, 'arm', 0, mul=2)} mm, fit piece {h.n('offset', f, 'L', 0)} mm. The calculator then suggests the largest smaller angle from 15, 22.5, 30, 45, 60 and 90° that works, here 45° with a fit piece of {h.n('offset', (250, 150, 45, 250), 'L', 0)} mm.</p>'''


def _en_more(h):
    r = (300, 400)
    return f'''<p><b>Rolling offset.</b> When the duct moves sideways and up at the same time, use the true offset <code>O = √(Os² + Ov²)</code> (Os sideways, Ov vertical) and turn both elbows by <code>θ = arctan(Os / Ov)</code> compared with a purely vertical offset. Then carry on as above. Example: 300 mm sideways and 400 mm up give a {h.n('rolling', r, 'O', 0)} mm offset and a turn of {h.n('rolling', r, 'theta', 1)}°. This web calculator does not do rolling offsets, the app does with PRO.</p>
    <p><b>Rectangular duct.</b> The same geometry applies. For radiused elbows the app takes the duct size in the plane of the offset (width or height) times the chosen factor as the radius. For mitred elbows, with or without turning vanes, you enter the overhang from the centreline intersection instead of a radius, and the app subtracts it directly as the leg. Rectangular duct offsets are free in the app; this web calculator only does round duct.</p>'''


def _en_faq():
    a = (200, 500, 45, 200)
    return [
        ('What is the duct offset formula?', lambda h: 'Diagonal C = O / sin α, axial run A = O / tan α, elbow leg Z = R · tan(α/2), fit piece L = C - 2 · Z. O is the offset centreline to centreline, α the elbow angle and R the centreline radius of the elbows.'),
        ('How do I work out a 45° duct offset?', lambda h: f'Multiply the offset by {h.n("offset", (0, 1, 45, 0), "C", 3)} for the diagonal and subtract two elbow legs. The leg of a 45° elbow is R times {h.n("offset", (0, 0, 45, 1), "arm", 3)}. For Ø200, a 500 mm offset and R = 200 mm: {h.n("offset", a, "C", 0)} mm minus 2 × {h.n("offset", a, "arm", 0)} mm gives a {h.n("offset", a, "L", 0)} mm fit piece.'),
        ('Does this calculator work for round duct only?', lambda h: 'Yes, the web calculator is for round (spiral) duct in one plane. The same formula applies to rectangular duct, and the VZT Montér app computes rectangular duct offsets for radiused and mitred elbows for free.'),
        ('Is it metric?', lambda h: 'Yes. Lengths are in millimetres. The calculator does not convert inches.'),
        ('Why is the fit piece negative?', lambda h: 'The offset is too small for that angle and radius, so the elbows would overlap. Use a smaller elbow angle or an elbow with a tighter radius. The calculator names an angle that works.'),
        ('Is there a duct offset calculator app?', lambda h: 'Yes, VZT Montér is free for iPhone and Android and works offline. Round duct offsets with 15, 30, 45, 60 and 90° elbows and rectangular duct offsets are free. Rolling offsets, offsets around an obstacle and a custom angle such as 22.5° come with PRO, a one-time purchase with no subscription.'),
    ]


EN_OFFSET_C = dict(
    h3='Duct offset calculator: fit piece for round duct',
    intro='Enter the offset centreline to centreline, the elbow angle and the elbow radius. Millimetres.',
)

OFFSET_EN = dict(
    code='en', slug='duct-offset-calculator', group='offset',
    title='Duct Offset Calculator: Formula and Factors | VZT Montér',
    desc='Free metric duct offset calculator for round duct: fit piece, diagonal and axial run for 15° to 60° elbows. Formula, factor table and a worked example.',
    crumb='Duct offset calculator', crumb_label='Breadcrumb',
    link='Duct offset calculator', link_sub='fit piece, formula and factors for 15° to 60°',
    h1='Duct offset calculator for round duct',
    lede='For spiral duct in one plane, metric: enter the offset, the elbow angle and the elbow radius and read the fit piece length. Below are the formula, factors for 15° to 60° and a worked example.',
    calcs=[dict(kind='offset', id='offset-calculator', c=EN_OFFSET_C, total='Overall length E')],
    sections=[
        ('formula', 'Duct offset formula', _en_formula),
        ('factors', 'Offset factors for 15°, 22.5°, 30°, 45° and 60°', _en_factors),
        ('example', 'Worked example', _en_example),
        ('radius', 'What the elbow radius changes', _en_radius),
        ('rolling', 'Rolling offsets and rectangular duct', _en_more),
    ],
    faq_h2='Duct offset FAQ', faq=_en_faq(),
    rel_h2='More ductwork calculators', rel_landing='All four calculators on one page', rel_landing_sub='with velocity and segmented elbow',
    cta_h2='Duct offsets in the app',
    cta_sub='VZT Montér works out round and rectangular duct offsets for free, offline and without an account. Rolling offsets and offsets around obstacles with PRO, a one-time purchase.',
)


# ---------------------------------------------------------------------------------------------------- DE Luftmenge
FLOW_DE = dict(
    h3='Luftmenge, Geschwindigkeit oder Durchmesser im Rundrohr',
    intro='Zwei Werte eingeben, der dritte wird berechnet. Für Wickelfalzrohr und jedes andere Rundrohr.',
    mode='Was berechnen', mQ='Luftmenge', mv='Geschwindigkeit', mD='Durchmesser',
    Q='Luftmenge Q (m³/h)', v='Luftgeschwindigkeit v (m/s)', D='Durchmesser D (mm)',
    rQ='Luftmenge Q', rv='Geschwindigkeit v', rD='Durchmesser D', rS='Querschnitt A',
    lo='Nächstes Spiro-Maß kleiner, mit v', hi='Nächstes Spiro-Maß größer, mit v',
    how='<code>Q = v · A · 3600</code> mit <code>A = π · d² / 4</code> (d in m). Umgekehrt <code>v = Q / (3600 · A)</code> und <code>d = √(4 · Q / (π · v · 3600))</code>. Beim Durchmesser zeigt der Rechner die nächsten Maße der Spiro-Reihe 63 bis 1250 mm mit der Geschwindigkeit, die sich dort einstellt.',
    cta_b='Ganze Trasse mit Abzweigen',
    cta='Die App dimensioniert jede Teilstrecke, summiert den Druckverlust mit Formteilen und legt den Ventilator aus.',
)

VEL_DE_C = dict(
    h3='Rechteckkanal: Luftgeschwindigkeit aus der Luftmenge',
    intro='Für den Rechteckkanal a × b oder zum Vergleich ein Rundrohr. Zusätzlich der Reibungsdruckverlust pro Meter.',
)


def _flow_formula(h):
    return f'''<ul class="formulas">
      <li><code>Q = v · A · 3600</code> <span>Luftmenge in m³/h aus Geschwindigkeit v in m/s und Querschnitt A in m²</span></li>
      <li><code>A = π · d² / 4</code> <span>Querschnitt des Rundrohrs, d in Metern (Ø200 = 0,2 m)</span></li>
      <li><code>A = a · b</code> <span>Querschnitt des Rechteckkanals, a und b in Metern</span></li>
      <li><code>v = Q / (3600 · A)</code> <span>Luftgeschwindigkeit aus der Luftmenge</span></li>
      <li><code>d = √(4 · Q / (π · v · 3600))</code> <span>Durchmesser für eine gewünschte Geschwindigkeit</span></li>
    </ul>
    <p>Der Faktor 3600 rechnet Sekunden in Stunden um. Wer in Litern pro Sekunde rechnet: 1 l/s = 3,6 m³/h, und 1 m³/s = 3600 m³/h.</p>'''


def _flow_example(h):
    return f'''<ol class="steps">
      <li><b>Luftmenge aus der Geschwindigkeit:</b> Ø315, gemessen 5 m/s. Querschnitt <code>A = π · 0,315² / 4</code> = {h.n('flow', ('Q', 0, 5, 315), 'S', 6)} m², Luftmenge <code>Q = 5 · A · 3600</code> = {h.n('flow', ('Q', 0, 5, 315), 'Q', 1)} m³/h.</li>
      <li><b>Geschwindigkeit aus der Luftmenge:</b> 1000 m³/h durch Ø250 ergeben {h.n('flow', ('v', 1000, 0, 250), 'v', 2)} m/s.</li>
      <li><b>Durchmesser aus der Luftmenge:</b> 500 m³/h, angesetzt 3 m/s: <code>d = √(4 · 500 / (π · 3 · 3600))</code> = {h.n('flow', ('D', 500, 3, 0), 'D', 1)} mm. Das liegt zwischen Ø{h.n('flow', ('D', 500, 3, 0), 'lo', 0)} mit {h.n('flow', ('D', 500, 3, 0), 'vLo', 2)} m/s und Ø{h.n('flow', ('D', 500, 3, 0), 'hi', 0)} mit {h.n('flow', ('D', 500, 3, 0), 'vHi', 2)} m/s.</li>
      <li><b>Rechteckkanal:</b> 400 × 200 mm hat 0,08 m². Bei 1000 m³/h ergibt das {h.n('velocity', (1000, 'rect', 0, 400, 200), 'v', 2)} m/s.</li>
    </ol>'''


def _flow_table(h):
    vs = (2, 3, 4, 5)
    rows = [(f'Ø{d}', [h.cell('flow', ('Q', 0, 1, d), 'S', 4)] + [h.cell('flow', ('Q', 0, v, d), 'Q', 0, True) for v in vs])
            for d in (80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250)]
    t = h.table('Querschnitt und Luftmenge im Rundrohr (m³/h)',
                ['Durchmesser (mm)', 'Querschnitt (m²)'] + [f'bei {v} m/s' for v in vs], rows)
    return f'''<p>Querschnitt und Luftmenge für Maße aus der Spiro-Reihe, mit der die App rechnet (63 bis 1250 mm). Die Geschwindigkeiten in den Spalten sind Rechenschritte, keine Empfehlung: Welche Geschwindigkeit zulässig ist, legt die Planung fest.</p>
    {t}'''


FLOW_FAQ_DE = [
    ('Wie berechne ich die Luftmenge im Rohr?', lambda h: f'Luftmenge = Geschwindigkeit × Querschnitt × 3600. Für Ø315 bei 5 m/s: {h.n("flow", ("Q", 0, 5, 315), "S", 4)} m² × 5 m/s × 3600 = {h.n("flow", ("Q", 0, 5, 315), "Q", 0)} m³/h.'),
    ('Wie lautet die Formel für die Luftgeschwindigkeit im Kanal?', lambda h: 'v = Q / (3600 · A). Q in m³/h, A in m², v in m/s. Beim Rechteckkanal ist A = a · b, beim Rundrohr A = π · d² / 4.'),
    ('Wie rechne ich m³/h in l/s oder m³/s um?', lambda h: '1 l/s = 3,6 m³/h, also m³/h durch 3,6 teilen für l/s. 1 m³/s = 3600 m³/h.'),
    ('Welcher Durchmesser für 500 m³/h?', lambda h: f'Das hängt von der Geschwindigkeit ab, die Sie zulassen. Bei 3 m/s ergibt sich rechnerisch {h.n("flow", ("D", 500, 3, 0), "D", 0)} mm, bei 4 m/s {h.n("flow", ("D", 500, 4, 0), "D", 0)} mm. Der Rechner oben zeigt dazu die nächsten Spiro-Maße mit ihrer tatsächlichen Geschwindigkeit.'),
    ('Welche Luftgeschwindigkeit ist richtig?', lambda h: 'Das legt die Planung fest, unter anderem nach Geräusch und Druckverlust. Dieser Rechner gibt keine Grenzwerte vor, er rechnet nur die Geometrie.'),
    ('Rechnet die App das auch?', lambda h: 'Ja, kostenlos: Volumenstrom, Geschwindigkeit und Durchmesser in jede Richtung, mit dem nächsten Spiro-Maß. Dazu rund auf eckig und die Raumluftmenge. Trassen mit Druckverlust und Ventilator gibt es mit PRO.'),
]

LUFTMENGE_DE = dict(
    code='de', slug='luftmenge-berechnen', group=None,
    title='Luftmenge berechnen: Rohr, Kanal, Formel | VZT Montér',
    desc='Luftmenge, Luftgeschwindigkeit und Durchmesser im Lüftungsrohr online berechnen. Formel Q = v · A · 3600, Tabelle der Querschnitte für Ø80 bis Ø1250 und Beispiele.',
    crumb='Luftmenge berechnen', crumb_label='Brotkrumen',
    link='Luftmenge berechnen', link_sub='Luftmenge, Geschwindigkeit und Durchmesser im Rohr',
    h1='Luftmenge und Luftgeschwindigkeit im Rohr berechnen',
    lede='Luftmenge aus Geschwindigkeit und Durchmesser, Geschwindigkeit aus der Luftmenge oder der nötige Durchmesser. Darunter Formel, Querschnittstabelle und Beispiele.',
    calcs=[dict(kind='flow', id='luftmengenrechner', c=FLOW_DE),
           dict(kind='velocity', id='kanalrechner', c=VEL_DE_C)],
    sections=[
        ('formel', 'Formel: Luftmenge, Geschwindigkeit, Querschnitt', _flow_formula),
        ('beispiel', 'Rechenbeispiele', _flow_example),
        ('tabelle', 'Tabelle: Querschnitt und Luftmenge für Ø80 bis Ø1250', _flow_table),
    ],
    faq_h2='Häufige Fragen zur Luftmenge', faq=FLOW_FAQ_DE,
    rel_h2='Weitere Lüftungsrechner', rel_landing='Alle vier Rechner auf einer Seite', rel_landing_sub='mit Etage und Segmentbogen',
    cta_h2='Luftmenge und Trasse in der App',
    cta_sub='VZT Montér rechnet Volumenstrom, Geschwindigkeit und Durchmesser kostenlos, offline und ohne Konto. Trasse, Druckverlust und Ventilator mit PRO als Einmalkauf.',
)


# ---------------------------------------------------------------------------------------------------- DE Druckverlust
DP_DE_C = dict(
    h3='Druckverlust durch Reibung pro Meter',
    intro='Luftmenge und Maß eingeben. Gerechnet wird der Reibungsverlust im geraden Rohr oder Kanal ohne Formteile.',
    how='<code>R = λ / d · ρ / 2 · v²</code> nach Darcy-Weisbach, λ nach Swamee-Jain, <code>Re = v · d / ν</code>. ρ = 1,2 kg/m³, ν = 15,11 · 10⁻⁶ m²/s, Rauheit k = 0,09 mm für Wickelfalzrohr und 0,15 mm für verzinkten Rechteckkanal. Beim Rechteckkanal mit dem hydraulischen Durchmesser <code>2ab / (a + b)</code> und der tatsächlichen Geschwindigkeit.',
)
DP_DE_EXTRA = dict(Re='Reynolds-Zahl Re', f='Rohrreibungszahl λ', Dh='Rechendurchmesser d', k='Rauheit k')


def _dp_method(h):
    return f'''<p>Der Rechner rechnet genau so wie die App VZT Montér:</p>
    <ul class="formulas">
      <li><code>R = λ / d · ρ / 2 · v²</code> <span>Druckverlust durch Reibung in Pa pro Meter, Gleichung von Darcy-Weisbach</span></li>
      <li><code>Re = v · d / ν</code> <span>Reynolds-Zahl</span></li>
      <li><code>λ = 0,25 / [log₁₀(k / (3,7 · d) + 5,74 / Re^0,9)]²</code> <span>Rohrreibungszahl nach Swamee-Jain, eine direkte Näherung der Colebrook-White-Gleichung</span></li>
      <li><code>λ = 64 / Re</code> <span>unter Re = 2300 (laminar, in Lüftungsleitungen praktisch nie)</span></li>
    </ul>
    <p>Fest eingestellt sind die Luftdichte ρ = 1,2 kg/m³ (trockene Luft hat bei 20 °C und Normaldruck 1,204 kg/m³), die kinematische Viskosität ν = 15,11 · 10⁻⁶ m²/s und die Rauheit k: 0,09 mm für Wickelfalzrohr, 0,15 mm für den verzinkten Rechteckkanal. Mit diesen Werten rechnet auch die App.</p>
    <p><b>Rechteckkanal:</b> Eingesetzt wird der hydraulische Durchmesser <code>d = 2ab / (a + b)</code> zusammen mit der tatsächlichen Geschwindigkeit im Kanal. Der gleichwertige Durchmesser nach Huebscher gehört dagegen zur gleichen Luftmenge, nicht zur gleichen Geschwindigkeit, und wird hier nur zur Information angezeigt.</p>
    <p>Zur Genauigkeit der Näherung: Für Durchmesser von 100 bis 1250 mm, Geschwindigkeiten von 1 bis 10 m/s und beide Rauheiten weicht λ nach Swamee-Jain um höchstens 1,5 % vom iterativ gelösten Colebrook-White ab (nachgerechnet im Test dieser Seite).</p>'''


def _dp_example(h):
    fr = (5, 0.315, 0.09)
    return f'''<p><b>Wickelfalzrohr Ø315, 5 m/s, 10 m gerade Strecke:</b></p>
    <ol class="steps">
      <li><code>Re = 5 · 0,315 / 15,11 · 10⁻⁶</code> = {h.n('friction', fr, 'Re', 0, True)}</li>
      <li>λ nach Swamee-Jain mit k = 0,09 mm: {h.n('friction', fr, 'f', 4)}</li>
      <li><code>R = λ / 0,315 · 1,2 / 2 · 5²</code> = {h.n('friction', fr, 'dp', 2)} Pa/m</li>
      <li>auf 10 m also rund {h.n('friction', fr, 'dp', 1, mul=10)} Pa (gerades Rohr, ohne Formteile)</li>
    </ol>
    <p><b>Rechteckkanal 400 × 200 mm, 1440 m³/h:</b> Geschwindigkeit {h.n('velocity', (1440, 'rect', 0, 400, 200), 'v', 2)} m/s, hydraulischer Durchmesser {h.n('velocity', (1440, 'rect', 0, 400, 200), 'Dh', 1)} mm, Reibungsverlust {h.n('velocity', (1440, 'rect', 0, 400, 200), 'dp', 2)} Pa/m.</p>'''


def _dp_table(h):
    vs = (2, 3, 4, 5, 6)
    rows = [(f'Ø{d}', [h.cell('friction', (v, d / 1000, 0.09), 'dp', 2) for v in vs])
            for d in (100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000)]
    t = h.table('Reibungsdruckverlust im Wickelfalzrohr (Pa/m), k = 0,09 mm',
                ['Durchmesser (mm)'] + [f'bei {v} m/s' for v in vs], rows)
    return f'''<p>Pa pro Meter gerades Wickelfalzrohr, gerechnet wie oben. Die Spalten sind Rechenschritte, keine empfohlenen Geschwindigkeiten.</p>
    {t}'''


def _dp_limits(h):
    return '''<ul>
      <li>Nur Reibung im geraden Rohr oder Kanal. Bögen, Abzweige, Reduzierungen, Gitter, Filter und Geräte kommen dazu. Für Formteile gilt <code>Δp = ζ · ρ / 2 · v²</code> mit dem Verlustbeiwert ζ des Formteils aus den Unterlagen des Herstellers.</li>
      <li>Luftdichte, Viskosität und Rauheit sind fest. Bei deutlich wärmerer oder kälterer Luft, in großer Höhe oder bei anderer Oberfläche (Flexschlauch, Kunststoff, gedämmter Kanal innen) weicht das Ergebnis ab.</li>
      <li>Flexschläuche rechnet dieser Web-Rechner nicht.</li>
      <li>Herstellerdiagramme können etwas andere Werte zeigen, wenn sie mit anderer Rauheit, Temperatur oder einer anderen Reibungsformel erstellt sind.</li>
    </ul>'''


DP_FAQ_DE = [
    ('Wie berechne ich den Druckverlust im Lüftungskanal?', lambda h: f'Reibung pro Meter mal Länge, plus die Verluste der Formteile. Die Reibung pro Meter liefert der Rechner oben nach Darcy-Weisbach. Beispiel Ø315 bei 5 m/s: {h.n("friction", (5, 0.315, 0.09), "dp", 2)} Pa/m.'),
    ('Welche Formel verwendet der Rechner?', lambda h: 'Darcy-Weisbach R = λ / d · ρ / 2 · v² mit der Rohrreibungszahl λ nach Swamee-Jain, einer Näherung von Colebrook-White. Unter Re = 2300 λ = 64 / Re.'),
    ('Mit welcher Rauheit wird gerechnet?', lambda h: '0,09 mm für Wickelfalzrohr und 0,15 mm für verzinkten Rechteckkanal, dieselben Werte wie in der App. Sie lassen sich im Web-Rechner nicht ändern.'),
    ('Warum der hydraulische Durchmesser beim Rechteckkanal?', lambda h: 'Weil der Rechner mit der tatsächlichen Geschwindigkeit im Kanal rechnet. Dazu gehört der hydraulische Durchmesser 2ab / (a + b). Der gleichwertige Durchmesser nach Huebscher gilt für die gleiche Luftmenge in einem runden Rohr.'),
    ('Sind Bögen und Formteile enthalten?', lambda h: 'Nein, nur die Reibung im geraden Stück. Die App summiert in der Trassenberechnung (PRO) Reibung und Formteile, findet den ungünstigsten Strang und legt den Ventilator aus.'),
]

DRUCKVERLUST_DE = dict(
    code='de', slug='druckverlust-lueftungskanal', group=None,
    title='Druckverlust Lüftungskanal berechnen | VZT Montér',
    desc='Druckverlust durch Reibung im Lüftungsrohr und Rechteckkanal online berechnen, in Pa pro Meter. Darcy-Weisbach mit Swamee-Jain, Rauheit, Tabelle und Grenzen der Rechnung.',
    crumb='Druckverlust Lüftungskanal', crumb_label='Brotkrumen',
    link='Druckverlust Lüftungskanal', link_sub='Reibung in Pa pro Meter, Methode und Tabelle',
    h1='Druckverlust im Lüftungskanal berechnen: Reibung pro Meter',
    lede='Reibungsdruckverlust im Wickelfalzrohr und im Rechteckkanal aus Luftmenge und Maß. Darunter die genaue Rechenmethode, eine Tabelle für Ø100 bis Ø1000 und was die Rechnung nicht enthält.',
    calcs=[dict(kind='velocity', id='druckverlustrechner', c=DP_DE_C, dp_main=True, extra=DP_DE_EXTRA)],
    sections=[
        ('methode', 'So wird gerechnet', _dp_method),
        ('beispiel', 'Rechenbeispiel', _dp_example),
        ('tabelle', 'Tabelle: Druckverlust pro Meter im Wickelfalzrohr', _dp_table),
        ('grenzen', 'Was die Rechnung nicht enthält', _dp_limits),
    ],
    faq_h2='Häufige Fragen zum Druckverlust', faq=DP_FAQ_DE,
    rel_h2='Weitere Lüftungsrechner', rel_landing='Alle vier Rechner auf einer Seite', rel_landing_sub='mit Etage und Segmentbogen',
    cta_h2='Druckverlust der ganzen Trasse in der App',
    cta_sub='VZT Montér summiert Reibung und Formteile, findet den ungünstigsten Strang und legt den Ventilator aus (PRO, Einmalkauf). Offline und ohne Konto.',
)


# ---------------------------------------------------------------------------------------------------- equivalent diameter
import math
EQ_V = 1440 / (3600 * math.pi * (304.7 / 2000) ** 2)  # velocity of 1440 m3/h in a 304.7 mm round duct
EQ_A = (200, 300, 400, 500, 600, 800, 1000)
EQ_B = (100, 150, 200, 250, 300, 400, 500)


def _eq_table(h, caption, head_b, head):
    rows = [(f'{b}', [h.cell('rect', (a, b), 'De', 0) if b <= a else '<td></td>' for a in EQ_A]) for b in EQ_B]
    return h.table(caption, [head] + [f'{head_b} {a}' for a in EQ_A], rows)


RECT_DE_C = dict(
    h3='Gleichwertiger Durchmesser: Rechteckkanal in Rundrohr',
    intro='Breite und Höhe des Kanals eingeben. Ergebnis: das runde Rohr mit gleichem Reibungsverlust bei gleicher Luftmenge und die nächsten Spiro-Maße.',
)


def _eq_de_formula(h):
    return f'''<ul class="formulas">
      <li><code>d_gl = 1,30 · (a · b)^0,625 / (a + b)^0,25</code> <span>gleichwertiger Durchmesser nach Huebscher, a und b in mm, Ergebnis in mm</span></li>
      <li><code>d_A = 2 · √(a · b / π)</code> <span>Durchmesser gleicher Fläche, nur zum Vergleich</span></li>
      <li><code>d_h = 2 · a · b / (a + b)</code> <span>hydraulischer Durchmesser, gehört zur Rechnung mit der tatsächlichen Geschwindigkeit</span></li>
    </ul>
    <p>Der gleichwertige Durchmesser beantwortet die Frage: Welches Rundrohr hat bei derselben Luftmenge denselben Druckverlust pro Meter wie der Rechteckkanal? Er ist kleiner als der Durchmesser gleicher Fläche, weil der Rechteckkanal mehr Wandfläche je Querschnitt hat. Im Rundrohr strömt die Luft deshalb etwas schneller.</p>
    <p><b>Beispiel 400 × 200 mm:</b> d_gl = {h.n('rect', (400, 200), 'De', 1)} mm, das liegt zwischen den Spiro-Maßen Ø300 und Ø315. Der Durchmesser gleicher Fläche wäre {h.n('rect', (400, 200), 'Darea', 1)} mm.</p>
    <p><b>Gegenprobe mit Reibung:</b> Bei 1440 m³/h hat der Kanal 400 × 200 mm {h.n('velocity', (1440, 'rect', 0, 400, 200), 'v', 2)} m/s und {h.n('velocity', (1440, 'rect', 0, 400, 200), 'dp', 2)} Pa/m, ein Rundrohr mit 304,7 mm bei derselben Luftmenge und derselben Rauheit 0,15 mm hat {h.n('flow', ('v', 1440, 0, 304.7), 'v', 2)} m/s und {h.n('friction', (EQ_V, 0.3047, 0.15), 'dp', 2)} Pa/m.</p>'''


def _eq_de_table(h):
    return f'''<p>Gleichwertiger Durchmesser in mm, gerundet auf ganze Millimeter. Zeilen: Höhe b, Spalten: Breite a.</p>
    {_eq_table(h, 'Gleichwertiger Durchmesser nach Huebscher (mm)', 'a =', 'Höhe b (mm)')}'''


EQ_FAQ_DE = [
    ('Was ist der gleichwertige Durchmesser?', lambda h: 'Der Durchmesser eines Rundrohrs, das bei gleicher Luftmenge denselben Reibungsverlust pro Meter hat wie ein Rechteckkanal a × b.'),
    ('Wie lautet die Formel?', lambda h: 'Nach Huebscher: d_gl = 1,30 · (a · b)^0,625 / (a + b)^0,25, mit a und b in mm.'),
    ('Warum nicht einfach den Durchmesser gleicher Fläche nehmen?', lambda h: f'Weil er für den Druckverlust zu groß ist. Für 400 × 200 mm ergibt die gleiche Fläche {h.n("rect", (400, 200), "Darea", 0)} mm, der gleichwertige Durchmesser nur {h.n("rect", (400, 200), "De", 0)} mm.'),
    ('Welches Rundrohr ersetzt einen Kanal 400 × 200?', lambda h: f'Rechnerisch {h.n("rect", (400, 200), "De", 1)} mm, also Ø300 (etwas mehr Druckverlust) oder Ø315 (etwas weniger).'),
    ('Geht es auch umgekehrt, von rund auf eckig?', lambda h: 'In der App ja, kostenlos: Sie wählen das Seitenverhältnis und bekommen die Kanalmaße mit demselben gleichwertigen Durchmesser. Dieser Web-Rechner rechnet nur von eckig auf rund.'),
]

GLEICHWERTIG_DE = dict(
    code='de', slug='gleichwertiger-durchmesser', group='equivalent',
    title='Gleichwertiger Durchmesser Lüftung: Rechner, Tabelle',
    desc='Gleichwertigen Durchmesser für Rechteckkanäle berechnen: Formel nach Huebscher, Tabelle für 200 bis 1000 mm Breite und nächstes Spiro-Maß.',
    crumb='Gleichwertiger Durchmesser', crumb_label='Brotkrumen',
    link='Gleichwertiger Durchmesser', link_sub='Rechteckkanal in Rundrohr, Formel und Tabelle',
    h1='Gleichwertiger Durchmesser: Rechteckkanal in Rundrohr umrechnen',
    lede='Welches Rundrohr hat bei gleicher Luftmenge denselben Druckverlust wie Ihr Rechteckkanal? Rechner, Formel nach Huebscher und Tabelle für gängige Kanalmaße.',
    calcs=[dict(kind='rect', id='gleichwertig-rechner', c=RECT_DE_C)],
    sections=[
        ('formel', 'Formel nach Huebscher', _eq_de_formula),
        ('tabelle', 'Tabelle: gleichwertiger Durchmesser für Rechteckkanäle', _eq_de_table),
    ],
    faq_h2='Häufige Fragen zum gleichwertigen Durchmesser', faq=EQ_FAQ_DE,
    rel_h2='Weitere Lüftungsrechner', rel_landing='Alle vier Rechner auf einer Seite', rel_landing_sub='mit Etage und Segmentbogen',
    cta_h2='Rund auf eckig in der App',
    cta_sub='VZT Montér rechnet rund auf eckig in beide Richtungen kostenlos, offline und ohne Konto, mit dem nächsten Spiro-Maß.',
)

RECT_EN_C = dict(
    h3='Equivalent duct diameter: rectangular to round',
    intro='Enter the duct width and height in mm. Result: the round duct with the same friction loss at the same airflow, and the nearest spiral sizes.',
)


def _eq_en_formula(h):
    return f'''<ul class="formulas">
      <li><code>De = 1.30 · (a · b)^0.625 / (a + b)^0.25</code> <span>equivalent diameter by Huebscher, a and b in mm, result in mm</span></li>
      <li><code>dA = 2 · √(a · b / π)</code> <span>same-area diameter, for comparison only</span></li>
      <li><code>dh = 2 · a · b / (a + b)</code> <span>hydraulic diameter, used with the actual velocity in the duct</span></li>
    </ul>
    <p>The equivalent diameter answers one question: which round duct has the same pressure loss per metre as the rectangular duct when both carry the same airflow? It is smaller than the same-area diameter, because a rectangular duct has more wall per cross-section. The air in the round duct therefore moves a little faster.</p>
    <p><b>Example 400 × 200 mm:</b> De = {h.n('rect', (400, 200), 'De', 1)} mm, between the spiral sizes Ø300 and Ø315. The same-area diameter would be {h.n('rect', (400, 200), 'Darea', 1)} mm.</p>
    <p><b>Check with friction:</b> at 1440 m³/h the 400 × 200 mm duct runs at {h.n('velocity', (1440, 'rect', 0, 400, 200), 'v', 2)} m/s with {h.n('velocity', (1440, 'rect', 0, 400, 200), 'dp', 2)} Pa/m. A 304.7 mm round duct with the same airflow and the same 0.15 mm roughness runs at {h.n('flow', ('v', 1440, 0, 304.7), 'v', 2)} m/s with {h.n('friction', (EQ_V, 0.3047, 0.15), 'dp', 2)} Pa/m.</p>
    <p>All sizes are metric (millimetres).</p>'''


def _eq_en_table(h):
    return f'''<p>Equivalent diameter in mm, rounded to whole millimetres. Rows: height b, columns: width a.</p>
    {_eq_table(h, 'Equivalent duct diameter by Huebscher (mm)', 'a =', 'Height b (mm)')}'''


EQ_FAQ_EN = [
    ('What is the equivalent duct diameter?', lambda h: 'The diameter of a round duct that has the same friction loss per metre as an a × b rectangular duct carrying the same airflow.'),
    ('What is the formula?', lambda h: 'Huebscher: De = 1.30 · (a · b)^0.625 / (a + b)^0.25, with a and b in mm.'),
    ('Why not use the same-area diameter?', lambda h: f'It is too large for pressure loss. For 400 × 200 mm the same area gives {h.n("rect", (400, 200), "Darea", 0)} mm, the equivalent diameter only {h.n("rect", (400, 200), "De", 0)} mm.'),
    ('Which round duct replaces 400 × 200?', lambda h: f'Mathematically {h.n("rect", (400, 200), "De", 1)} mm, so Ø300 (slightly more loss) or Ø315 (slightly less).'),
    ('Can I go from round to rectangular?', lambda h: 'In the app, yes, for free: choose the aspect ratio and get the duct sizes with the same equivalent diameter. This web calculator only converts rectangular to round.'),
]

EQUIVALENT_EN = dict(
    code='en', slug='equivalent-duct-diameter', group='equivalent',
    title='Equivalent Duct Diameter Calculator | VZT Montér',
    desc='Free equivalent duct diameter calculator for rectangular duct: Huebscher formula, table for 200 to 1000 mm widths, nearest spiral size and a friction check. Metric.',
    crumb='Equivalent duct diameter', crumb_label='Breadcrumb',
    link='Equivalent duct diameter', link_sub='rectangular to round, formula and table',
    h1='Equivalent duct diameter calculator: rectangular to round',
    lede='Which round duct has the same pressure loss as your rectangular duct at the same airflow? Calculator, the Huebscher formula and a table of common sizes, in millimetres.',
    calcs=[dict(kind='rect', id='equivalent-calculator', c=RECT_EN_C)],
    sections=[
        ('formula', 'Equivalent diameter formula (Huebscher)', _eq_en_formula),
        ('table', 'Table: equivalent diameter of rectangular ducts', _eq_en_table),
    ],
    faq_h2='Equivalent diameter FAQ', faq=EQ_FAQ_EN,
    rel_h2='More ductwork calculators', rel_landing='All four calculators on one page', rel_landing_sub='with velocity and segmented elbow',
    cta_h2='Round to rectangular in the app',
    cta_sub='VZT Montér converts rectangular to round and back for free, offline and without an account, with the nearest spiral size.',
)

# ---------------------------------------------------------------------------------------------------- CS rychlost
FLOW_CS = dict(
    h3='Průtok, rychlost nebo průměr kruhového potrubí',
    intro='Zadejte dvě hodnoty, třetí se dopočítá. Pro Spiro i jiné kruhové potrubí. Desetinná čísla můžete psát s čárkou.',
    mode='Co počítat', mQ='Průtok', mv='Rychlost', mD='Průměr', mode0='v',
    Q='Průtok Q (m³/h)', v='Rychlost vzduchu v (m/s)', D='Průměr D (mm)',
    rQ='Průtok Q', rv='Rychlost v', rD='Průměr D', rS='Plocha průřezu S',
    lo='Nejbližší menší Spiro, s rychlostí', hi='Nejbližší větší Spiro, s rychlostí',
    how='<code>Q = v · S · 3600</code>, <code>S = π · d² / 4</code> (d v metrech). Obráceně <code>v = Q / (3600 · S)</code> a <code>d = √(4 · Q / (π · v · 3600))</code>. U průměru ukáže kalkulačka nejbližší rozměry řady Spiro 63 až 1250 mm a rychlost, která v nich skutečně bude.',
    cta_b='Celá trasa s odbočkami',
    cta='Aplikace nadimenzuje každý úsek trasy, sečte tlakovou ztrátu s tvarovkami a navrhne ventilátor.',
)

VEL_CS_C = dict(
    h3='Hranaté potrubí: rychlost vzduchu z průtoku',
    intro='Pro hranatý kanál a × b nebo pro srovnání kruhové potrubí. Navíc tlaková ztráta třením na metr.',
)


def _cs_formula(h):
    return f'''<ul class="formulas">
      <li><code>v = Q / (3600 · S)</code> <span>rychlost v m/s z průtoku Q v m³/h a plochy průřezu S v m²</span></li>
      <li><code>S = π · d² / 4</code> <span>plocha kruhového potrubí, d v metrech (Ø200 = 0,2 m)</span></li>
      <li><code>S = a · b</code> <span>plocha hranatého potrubí, a a b v metrech</span></li>
      <li><code>Q = v · S · 3600</code> <span>průtok z rychlosti</span></li>
      <li><code>d = √(4 · Q / (π · v · 3600))</code> <span>průměr pro zvolenou rychlost</span></li>
    </ul>
    <p>Číslo 3600 převádí sekundy na hodiny. Kdo počítá v litrech za sekundu: 1 l/s = 3,6 m³/h a 1 m³/s = 3600 m³/h.</p>'''


def _cs_example(h):
    return f'''<ol class="steps">
      <li><b>Rychlost z průtoku:</b> 1000 m³/h potrubím Ø250 dá {h.n('flow', ('v', 1000, 0, 250), 'v', 2)} m/s.</li>
      <li><b>Průtok z rychlosti:</b> Ø315, naměřeno 5 m/s. Plocha <code>S = π · 0,315² / 4</code> = {h.n('flow', ('Q', 0, 5, 315), 'S', 6)} m², průtok <code>Q = 5 · S · 3600</code> = {h.n('flow', ('Q', 0, 5, 315), 'Q', 1)} m³/h.</li>
      <li><b>Průměr z průtoku:</b> 500 m³/h při zvolených 3 m/s: <code>d = √(4 · 500 / (π · 3 · 3600))</code> = {h.n('flow', ('D', 500, 3, 0), 'D', 1)} mm. To je mezi Ø{h.n('flow', ('D', 500, 3, 0), 'lo', 0)} s rychlostí {h.n('flow', ('D', 500, 3, 0), 'vLo', 2)} m/s a Ø{h.n('flow', ('D', 500, 3, 0), 'hi', 0)} s rychlostí {h.n('flow', ('D', 500, 3, 0), 'vHi', 2)} m/s.</li>
      <li><b>Hranaté potrubí:</b> 400 × 200 mm má plochu 0,08 m², při 1000 m³/h je rychlost {h.n('velocity', (1000, 'rect', 0, 400, 200), 'v', 2)} m/s.</li>
    </ol>'''


def _cs_table(h):
    vs = (2, 3, 4, 5)
    rows = [(f'Ø{d}', [h.cell('flow', ('Q', 0, 1, d), 'S', 4)] + [h.cell('flow', ('Q', 0, v, d), 'Q', 0, True) for v in vs])
            for d in (80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250)]
    t = h.table('Plocha průřezu a průtok kruhového potrubí (m³/h)',
                ['Průměr (mm)', 'Plocha (m²)'] + [f'při {v} m/s' for v in vs], rows)
    return f'''<p>Plocha a průtok pro rozměry z řady Spiro, se kterou počítá aplikace (63 až 1250 mm). Rychlosti ve sloupcích jsou jen krok výpočtu, ne doporučení: jakou rychlost připustit, určuje projekt.</p>
    {t}'''


def _cs_dp(h):
    fr = (5, 0.315, 0.09)
    return f'''<p>Kalkulačka hranatého potrubí výše ukazuje i tlakovou ztrátu třením na metr rovného potrubí. Počítá stejně jako aplikace: Darcy-Weisbach <code>R = λ / d · ρ / 2 · v²</code>, součinitel tření λ podle Swameeho a Jaina, hustota vzduchu 1,2 kg/m³, kinematická viskozita 15,11 · 10⁻⁶ m²/s, drsnost 0,09 mm pro Spiro a 0,15 mm pro pozinkovaný hranatý kanál. U hranatého kanálu se dosazuje hydraulický průměr <code>2ab / (a + b)</code> se skutečnou rychlostí.</p>
    <p>Příklad: Spiro Ø315 při 5 m/s má ztrátu třením {h.n('friction', fr, 'dp', 2)} Pa/m, na 10 m rovného potrubí tedy asi {h.n('friction', fr, 'dp', 1, mul=10)} Pa. Tvarovky, mřížky ani filtry v tom nejsou.</p>'''


CS_FAQ = [
    ('Jak se počítá rychlost vzduchu v potrubí?', lambda h: f'Průtok v m³/h vydělíte 3600 a plochou průřezu v m². Například 1000 m³/h potrubím Ø250 (plocha {h.n("flow", ("v", 1000, 0, 250), "S", 4)} m²) dá {h.n("flow", ("v", 1000, 0, 250), "v", 2)} m/s.'),
    ('Jaký je vzorec pro průtok vzduchu?', lambda h: 'Q = v · S · 3600. Q v m³/h, v v m/s, S v m². U kruhového potrubí S = π · d² / 4, u hranatého S = a · b.'),
    ('Jak převést m³/h na l/s?', lambda h: '1 l/s = 3,6 m³/h. Průtok v m³/h tedy vydělíte 3,6. 1 m³/s = 3600 m³/h.'),
    ('Jaký průměr potrubí pro 500 m³/h?', lambda h: f'Záleží na rychlosti, kterou připustíte. Při 3 m/s vyjde {h.n("flow", ("D", 500, 3, 0), "D", 0)} mm, při 4 m/s {h.n("flow", ("D", 500, 4, 0), "D", 0)} mm. Kalkulačka nahoře k tomu ukáže nejbližší rozměry Spiro se skutečnou rychlostí.'),
    ('Jaká rychlost vzduchu je správná?', lambda h: 'To určuje projekt podle hluku a tlakové ztráty. Tahle kalkulačka žádné limity nepředepisuje, počítá jen geometrii.'),
    ('Spočítá to i aplikace?', lambda h: 'Ano, zdarma: průtok, rychlost i průměr v každém směru s nejbližším rozměrem Spiro, k tomu přepočet kruh na čtyřhran. Návrh trasy s tlakovou ztrátou a ventilátorem je v PRO.'),
]

RYCHLOST_CS = dict(
    code='cs', slug='rychlost-vzduchu-v-potrubi', group=None,
    title='Rychlost vzduchu v potrubí: výpočet a vzorec | VZT Montér',
    desc='Výpočet rychlosti vzduchu, průtoku a průměru potrubí vzduchotechniky online. Vzorec v = Q / (3600 · S), tabulka průřezů Ø80 až Ø1250 a příklady.',
    crumb='Rychlost vzduchu v potrubí', crumb_label='Drobečková navigace',
    link='Rychlost vzduchu v potrubí', link_sub='rychlost, průtok a průměr, vzorec a tabulka',
    h1='Rychlost vzduchu v potrubí: výpočet',
    lede='Rychlost z průtoku, průtok z naměřené rychlosti nebo potřebný průměr potrubí. Pod kalkulačkou je vzorec, tabulka průřezů a příklady.',
    calcs=[dict(kind='flow', id='kalkulacka-rychlosti', c=FLOW_CS),
           dict(kind='velocity', id='hranate-potrubi', c=VEL_CS_C)],
    sections=[
        ('vzorec', 'Vzorec: rychlost, průtok, průřez', _cs_formula),
        ('priklady', 'Příklady výpočtu', _cs_example),
        ('tabulka', 'Tabulka: průřez a průtok pro Ø80 až Ø1250', _cs_table),
        ('ztrata', 'Tlaková ztráta třením', _cs_dp),
    ],
    faq_h2='Časté dotazy k rychlosti vzduchu', faq=CS_FAQ,
    rel_h2='Další kalkulačky', rel_landing='Všechny čtyři kalkulačky na jedné stránce', rel_landing_sub='odskok, kruh na čtyřhran, segmentové koleno',
    cta_h2='Průtok a trasa v aplikaci',
    cta_sub='VZT Montér počítá průtok, rychlost a průměr zdarma, offline a bez účtu. Trasa, tlakové ztráty a ventilátor v PRO jako jednorázový nákup.',
)

PAGES = [ETAGE_DE, OFFSET_EN, LUFTMENGE_DE, DRUCKVERLUST_DE, GLEICHWERTIG_DE, EQUIVALENT_EN, RYCHLOST_CS]
