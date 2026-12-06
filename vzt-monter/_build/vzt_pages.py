"""Dedicated calculator pages of VZT Montér (one search question per page), built by build_vzt.py.

Texts and sources: vzt_pages_texts.py. Formulas: the Python twins in build_vzt.py, which mirror vzt-monter/vzt.js
(the browser calculator), which mirrors vzduchotechnika_app/src/calc. Every number printed in a page body is
wrapped in <span data-check="fn|args|key|digits|g"> or a table cell with the same attribute, so that
test_vzt_pages.mjs can recompute it with vzt.js and compare the printed text.
"""
import html, json, math, os, re

from build_vzt import (AS, BASE, GP, LOGO, MAIL, OUT, SPIRO, app_cta, badges, calc_offset, calc_rect, calc_velocity,
                       field, fmt, friction_full, how, huebscher, offset, res, set_campaign)
from vzt_texts import LANGS, NAMES
from vzt_pages_texts import MORE, PAGES

e = html.escape
LANG = {L['code']: L for L in LANGS}
NBSP = ' '


# ---- numbers ----------------------------------------------------------------------------------------------------
def num(code, x, d, group=False):
    """Fixed decimals; grouping only when asked (tables). en 1,402.8 / de 1.402,8 / cs, sk, pl 1 402,8."""
    s = f'{x:,.{d}f}' if group else f'{x:.{d}f}'
    if code == 'en':
        return s
    if code == 'de':
        return s.replace(',', '\x00').replace('.', ',').replace('\x00', '.')
    return s.replace(',', NBSP).replace('.', ',')


def flow(mode, Q, v, D):
    """Twin of flow() in vzt.js (round duct, two of Q m3/h, v m/s, D mm give the third)."""
    if mode == 'Q':
        S = math.pi * (D / 2000) ** 2
        return dict(Q=v * S * 3600, v=v, D=D, S=S)
    if mode == 'v':
        S = math.pi * (D / 2000) ** 2
        return dict(Q=Q, v=Q / (S * 3600), D=D, S=S)
    S = Q / (v * 3600)
    Dx = 2 * math.sqrt(S / math.pi) * 1000
    Dr = round(Dx)  # Math.round in JS; the same for non-.5 values
    lo = max([s for s in SPIRO if s <= Dr], default=None)
    hi = min([s for s in SPIRO if s >= Dr], default=None)
    vat = lambda d: None if d is None else Q / (math.pi * (d / 2000) ** 2 * 3600)
    return dict(Q=Q, v=v, D=Dx, S=S, lo=lo, hi=hi, vLo=vat(lo), vHi=vat(hi))


def velocity(Q, shape, D, a, b):
    """Twin of velocity() in vzt.js."""
    if shape == 'rect':
        S, Dh, k, De = a * b / 1e6, 2 * a * b / (a + b) / 1000, 0.15, huebscher(a, b)
    else:
        S, Dh, k, De = math.pi * (D / 2000) ** 2, D / 1000, 0.09, None
    v = Q / (3600 * S)
    fr = friction_full(v, Dh, k)
    return dict(v=v, S=S, dp=fr['dp'], Re=fr['Re'], f=fr['f'], Dh=Dh * 1000, k=k, De=De)


def rolling(Oh, Ov):
    """Twin of rolling() in vzt.js (rollingOffset in the app): real offset and turn of the elbows."""
    return dict(O=math.hypot(Oh, Ov), theta=math.degrees(math.atan(Oh / Ov)))


TWINS = {
    'offset': lambda D, O, a, R: offset(D, O, a, R),
    'rolling': rolling,
    'friction': lambda v, Dm, k: friction_full(v, Dm, k),
    'velocity': velocity,
    'flow': flow,
    'rect': lambda a, b: dict(De=huebscher(a, b), Darea=2 * math.sqrt(a * b / math.pi), S=a * b / 1e6),
}


class H:
    """Helpers handed to the text lambdas: h.n() prints a checked number, h.table() a checked table."""

    def __init__(self, L):
        self.L = L
        self.code = L['code']

    def val(self, fn, args, key):
        return TWINS[fn](*args)[key]

    def _chk(self, tag, fn, args, key, d, group, mul):
        x = self.val(fn, args, key) * mul
        a = ','.join(repr(v) if isinstance(v, float) else str(v) for v in args)
        flags = ('g' if group else '') + (f'x{mul}' if mul != 1 else '')
        return f'<{tag} data-check="{fn}|{a}|{key}|{d}|{flags}">{num(self.code, x, d, group)}</{tag}>'

    def n(self, fn, args, key, d, group=False, mul=1):
        return self._chk('span', fn, args, key, d, group, mul)

    def cell(self, fn, args, key, d, group=False, mul=1):
        return self._chk('td', fn, args, key, d, group, mul)

    def f(self, x, d):
        """A plain input number (not computed), localised."""
        return num(self.code, x, d)

    @staticmethod
    def table(caption, head, rows):
        """head: list of header strings (trusted HTML); rows: list of (row header, [cell html])."""
        th = ''.join(f'<th scope="col">{h}</th>' for h in head)
        body = '\n'.join(f'      <tr><th scope="row">{r}</th>{"".join(cells)}</tr>' for r, cells in rows)
        return (f'<div class="tbl-wrap"><table class="tbl">\n      <caption>{caption}</caption>\n'
                f'      <thead><tr>{th}</tr></thead>\n      <tbody>\n{body}\n      </tbody>\n    </table></div>')


# ---- forms ------------------------------------------------------------------------------------------------------
def calc_flow(L, fid, c):
    """Round duct: airflow, velocity or diameter from the other two (the app's Volumenstrom / Geschwindigkeit /
    Größe screen). Default: Q from v = 5 m/s and D = 315 mm (the app's control value 1402.8 m3/h)."""
    code = L['code']
    mode, Q, v, D = c.get('mode0', 'Q'), 1000, 5, 315  # mode0: which value the page asks for first
    r = flow(mode, Q, v, D)
    p = fid + '-'
    radios = ''.join(
        f'<label><input type="radio" name="mode" value="{m}"{" checked" if m == mode else ""}><span>{e(t)}</span></label>'
        for m, t in (('Q', c['mQ']), ('v', c['mv']), ('D', c['mD'])))

    def fld(name, label, value):
        hid = ' hidden' if name == mode else ''
        return (f'<div class="field" data-hide="{name}"{hid}><label for="{p}{name}">{e(label)}</label>'
                f'<input id="{p}{name}" name="{name}" type="text" inputmode="decimal" autocomplete="off" value="{value}"></div>')

    def row(key, label, value, only=None):
        cls = ' class="main"' if key == mode else ''
        m = f' data-mode="{only}"' if only else ''
        hid = ' hidden' if only and only != mode else ''
        return f'<li{cls}{m}{hid}><span>{e(label)}</span><output data-out="{key}">{e(value)}</output></li>'

    return f'''<form class="calc" id="{fid}" data-calc="flow" novalidate>
      <h3>{e(c["h3"])}</h3>
      <p class="intro">{e(c["intro"])}</p>
      <div class="calc-body">
        <div class="fields">
          <div class="field wide"><span class="lbl" id="{p}mode">{e(c["mode"])}</span>
            <div class="seg" role="radiogroup" aria-labelledby="{p}mode">{radios}</div>
          </div>
          {fld("Q", c["Q"], num(code, Q, 0))}
          {fld("v", c["v"], num(code, v, 0))}
          {fld("D", c["D"], num(code, D, 0))}
        </div>
        <div>
          <ul class="results" aria-live="polite">
            {row("Q", c["rQ"], num(code, r["Q"], 0) + " m³/h")}
            {row("v", c["rv"], num(code, r["v"], 2) + " m/s")}
            {row("D", c["rD"], num(code, r["D"], 1) + " mm")}
            {row("S", c["rS"], num(code, r["S"], 4) + " m²")}
            {row("lo", c["lo"], "", only="D")}
            {row("hi", c["hi"], "", only="D")}
          </ul>
          <p class="calc-msg" hidden></p>
          <details class="how"><summary>{e(L["how_t"])}</summary><p>{c["how"]}</p></details>
        </div>
      </div>
      {app_cta(L, c)}
    </form>'''


def make_form(L, spec):
    kind, fid = spec['kind'], spec['id']
    if kind == 'offset':
        return calc_offset(L, [fid], c=dict(L['off'], **spec['c']), total=spec.get('total'))
    if kind == 'velocity':
        return calc_velocity(L, [None, fid], c=dict(L['vel'], **spec['c']), dp_main=spec.get('dp_main', False),
                             extra=spec.get('extra'))
    if kind == 'rect':
        return calc_rect(L, [None, None, fid], c=dict(L['rect'], **spec['c']))
    if kind == 'flow':
        return calc_flow(L, fid, spec['c'])
    raise ValueError(kind)


# ---- page -------------------------------------------------------------------------------------------------------
def page_path(P):
    return LANG[P['code']]['path'] + P['slug'] + '/'


def group_pages(P):
    if not P.get('group'):
        return [P]
    return [Q for Q in PAGES if Q.get('group') == P['group']]


def strip_tags(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def render(P):
    L = LANG[P['code']]
    code = L['code']
    path = page_path(P)
    depth = path.count('/')
    pre = '../' * depth                      # to /vzt-monter/
    url = BASE + path
    h = H(L)
    group = group_pages(P)

    alts = ''
    if len(group) > 1:
        alts = '\n'.join(f'<link rel="alternate" hreflang="{Q["code"]}" href="{BASE + page_path(Q)}">' for Q in group) + '\n'
    nav = ' '.join(
        f'<strong aria-current="page">{NAMES[Q["code"]]}</strong>' if Q is P else
        f'<a href="{pre + page_path(Q)}" lang="{Q["code"]}" hreflang="{Q["code"]}">{NAMES[Q["code"]]}</a>'
        for Q in group)

    form = '\n  '.join(make_form(L, spec) for spec in P['calcs'])
    sections = '\n'.join(
        f'  <section class="prose" aria-labelledby="{sid}">\n    <h2 id="{sid}">{e(t)}</h2>\n    {body(h)}\n  </section>'
        for sid, t, body in P['sections'])
    faq_items = [(q, a(h) if callable(a) else a) for q, a in P['faq']]
    faq = '\n'.join(f'    <h3>{e(q)}</h3>\n    <p>{a}</p>' for q, a in faq_items)

    same_lang = [Q for Q in PAGES if Q['code'] == code and Q is not P]
    rel = ''.join(f'<li><a href="../{Q["slug"]}/">{e(Q["link"])}</a> <span>{e(Q["link_sub"])}</span></li>' for Q in same_lang)
    rel += f'<li><a href="../#{L["ids"][0]}">{e(P["rel_landing"])}</a> <span>{e(P["rel_landing_sub"])}</span></li>'

    landing = BASE + L['path']
    ld = [
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'VZT Montér', 'item': landing},
            {'@type': 'ListItem', 'position': 2, 'name': P['crumb'], 'item': url}]},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': code, 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}}
            for q, a in faq_items]},
    ]
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)
    l10n = {'invalid': L['invalid'], 'offsetSuggest': L['off']['suggest'], 'offsetNone': L['off']['none'],
            'elbowMake': L['elb']['make_t'], 'elbowRadius': L['elb']['radius']}
    anchor = L['anchor']
    mail = f'<a href="mailto:{MAIL}">{MAIL}</a>'

    return f'''<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(P["title"])}</title>
<meta name="description" content="{e(P["desc"])}">
<link rel="canonical" href="{url}">
{alts}<link rel="icon" type="image/png" sizes="192x192" href="{pre}icon-192.png">
<link rel="apple-touch-icon" href="{pre}icon-192.png">
<meta name="theme-color" content="#F1F2F4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E0F11" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VZT Montér">
<meta property="og:title" content="{e(P["title"])}">
<meta property="og:description" content="{e(P["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og-{code}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{L["og_locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{pre}vzt.css">
<script type="application/ld+json">
{ld_json}
</script>
</head>
<body>
<div class="page">
  <header class="top">
    <a class="brand" href="../"><span class="logo">{LOGO}</span><span><b>VZT Montér</b><small>{e(L["brand_sub"])}</small></span></a>
    {f'<nav class="langs" aria-label="{e(L["nav"])}">{nav}</nav>' if len(group) > 1 else ''}
  </header>

  <main>
  <nav class="crumbs" aria-label="{e(P["crumb_label"])}"><a href="../">VZT Montér</a> <span aria-hidden="true">›</span> <span aria-current="page">{e(P["crumb"])}</span></nav>
  <h1 class="calc-h1">{e(P["h1"])}</h1>
  <p class="lede">{P["lede"]}</p>
  {form}

{sections}

  <section class="prose" aria-labelledby="faq-h">
    <h2 id="faq-h">{e(P["faq_h2"])}</h2>
    <div class="faq">
{faq}
    </div>
  </section>

  <section class="prose" aria-labelledby="rel-h">
    <h2 id="rel-h">{e(P["rel_h2"])}</h2>
    <ul class="rel">{rel}</ul>
  </section>

  <div class="cta">
    <img class="appicon" src="{pre}icon-512.png" alt="" width="96" height="96" loading="lazy">
    <h2>{e(P["cta_h2"])}</h2>
    <p class="sub">{e(P["cta_sub"])}</p>
    {badges(L, pre)}
  </div>
  </main>

  <footer><a href="{pre}podpora.html#{anchor}">{e(L["f_support"])}</a> &middot; <a href="{pre}soukromi.html#{anchor}">{e(L["f_privacy"])}</a> &middot; <a href="../">VZT Montér</a><br>{e(L["f_operator"])} <a href="/">deriverge s.r.o.</a> &middot; {mail}</footer>
</div>
<script>window.VZT_L10N = {json.dumps(l10n, ensure_ascii=False)};</script>
<script src="{pre}vzt.js" defer></script>
</body>
</html>
'''


def landing_links(L):
    """Small list of the dedicated pages of this language, placed under the four calculators of the landing page."""
    ps = [P for P in PAGES if P['code'] == L['code']]
    if not ps:
        return ''
    items = ''.join(f'<li><a href="{P["slug"]}/">{e(P["link"])}</a> <span>{e(P["link_sub"])}</span></li>' for P in ps)
    return (f'\n    <nav class="more-calcs" aria-labelledby="more-h"><h3 id="more-h">{e(MORE[L["code"]])}</h3>'
            f'<ul class="rel">{items}</ul></nav>')


def build():
    for P in PAGES:
        d = os.path.join(OUT, page_path(P))
        os.makedirs(d, exist_ok=True)
        set_campaign(P['code'] + '-' + P['slug'])
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as fh:
            fh.write(render(P))
        print('wrote', os.path.join(d, 'index.html'))
