#!/usr/bin/env python3
"""Builds the Fixbill pages on deriverge.com.

  /fixbill/                 English (x-default)       /fixbill/<lang>/   en-gb, cs, sk, de, fr, es, it, pl, pt
  Dutch (nl) has tool pages only and no language page (texts_lang.TOOL_LANGS)
  /fixbill/<template>/...   template pages with an in-browser generator (texts_intent.py)
  Czech invoice pages       faktura-vzor and faktura-online: ARES lookup and QR Platba (texts_faktura_cz.py, czpay.js)
  German invoice pages      rechnung-kleinunternehmer and rechnung-online-erstellen: GiroCode (eupay.js)
  Slovak invoice pages      faktura-vzor and faktura-online: register RPO and PAY by square (texts_faktura_sk_de.py)
  e-invoice viewer pages    read XRechnung, ZUGFeRD, Factur-X and UBL in the browser (texts_einvoice.py)
  XRechnung generator       German form that writes an XRechnung 3.0 (CII) file in the browser (texts_xrechnung.py)
  delivery notes, receipts  generator pages of the kinds 'delivery' and 'receipt' (texts_delivery_receipt.py)

and replaces the /fixbill/ entries of /sitemap.xml (other entries stay as they are).
privacy.html, support.html and terms.html are hand-written and not touched (the stores link to them).

Run: python3 fixbill/_build/build.py
"""
import datetime as dt
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts_lang import LANGS, TOOL_LANGS  # noqa: E402
from texts_intent import CS, DE, EN, ES, FR, GB, IT, PL  # noqa: E402
from texts_intent2 import (CS_NABIDKA, DE_RECHNUNG, EN_INVOICE, FR_FACTURE, GB_QUOTE, PT_ORCAMENTO,  # noqa: E402
                           SK_FAKTURA, SK_PONUKA)
from texts_extra import FAQ, LANG_EXTRA, PRO_PRICES, TPL_HEAD  # noqa: E402
from texts_report import REPORT_PAGES  # noqa: E402
from texts_handover import HANDOVER_PAGES  # noqa: E402
from texts_einvoice import EINVOICE_PAGES  # noqa: E402
from texts_xrechnung import XRECHNUNG_PAGES  # noqa: E402
from texts_delivery_receipt import DOC_PAGES  # noqa: E402
from texts_faktura_cz import CS_ONLINE  # noqa: E402
from texts_faktura_sk_de import DE_ONLINE, SK_ONLINE  # noqa: E402

# The web version of Fixbill (/fixbill/app/) is not released yet. While this is False the landing pages speak about
# sync between devices only: no link to the web app, heading without the browser. The matching passages of
# privacy.html and terms.html wait in _build/web_version_legal.html.
WEB_APP_LIVE = False

PAGES = [EN, EN_INVOICE, GB, GB_QUOTE, CS, CS_ONLINE, CS_NABIDKA, SK_FAKTURA, SK_ONLINE, SK_PONUKA, DE, DE_RECHNUNG,
         DE_ONLINE, FR, FR_FACTURE, ES, IT, PL, PT_ORCAMENTO] + REPORT_PAGES + HANDOVER_PAGES + EINVOICE_PAGES + XRECHNUNG_PAGES + DOC_PAGES

FIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(FIX)
SITE = 'https://deriverge.com'
BASE = SITE + '/fixbill/'
AS = 'https://apps.apple.com/app/id6819481858'
AS_PT = '129332661'  # App Store Connect provider id: public, it only names the account in campaign links
GP = 'https://play.google.com/store/apps/details?id=com.deriverge.fixbill'
MAIL = 'info@deriverge.com'
LEGAL_DATE = '2026-10-06'
ASSET_V = '7'  # bump when fixbill.css or gen.js changes
CZ_V = '1'  # bump when czpay.js changes (Czech invoice pages: ARES, QR Platba; it also draws the euro QR codes)
EU_V = '1'  # bump when eupay.js changes (German and Slovak invoice pages: GiroCode, PAY by square, register RPO)
EV_V = '3'  # bump when einvoice-viewer.js or einvoice-viewer.css changes (viewer and XRechnung pages load them)
XR_V = '1'  # bump when xrechnung-gen.js changes

e = html.escape
BY_CODE = {L['code']: L for L in LANGS + TOOL_LANGS}
for _L in LANGS + TOOL_LANGS:
    _x = LANG_EXTRA[_L['code']]
    _L.update(h_faq=_x[0], h_related=_x[1], qr_alt=_x[2], qr_text=_x[3], price_line=_x[4])
    if _L['code'] in TPL_HEAD:
        _L['h_tpl'], _L['tpl_sub'] = TPL_HEAD[_L['code']]
for _P in PAGES:
    _P.setdefault('faq', FAQ.get(_P['id'], []))

# One-line device switch in the head: phones see only their own store, computers both badges and a QR code.
OS_JS = ("<script>(function(d,u){d.classList.add(/android/i.test(u)?'os-android':(/iphone|ipad|ipod/i.test(u)||"
         "(/macintosh/i.test(u)&&navigator.maxTouchPoints>1))?'os-ios':'os-desktop')})"
         "(document.documentElement,navigator.userAgent)</script>")


def fr_spaces(obj):
    """French typography: no-break space before : ; ? ! and inside guillemets."""
    if isinstance(obj, str):
        for a, b in ((' :', ' :'), (' ;', ' ;'), (' ?', ' ?'), (' !', ' !'),
                     ('« ', '« '), (' »', ' »')):
            obj = obj.replace(a, b)
        return obj
    if isinstance(obj, dict):
        return {k: fr_spaces(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return type(obj)(fr_spaces(v) for v in obj)
    return obj


for i, L in enumerate(LANGS):
    if L['code'] == 'fr':
        LANGS[i] = BY_CODE['fr'] = fr_spaces(L)
for i, P in enumerate(PAGES):
    if P['lang'] == 'fr':
        PAGES[i] = fr_spaces(P)


def as_campaign(campaign):
    """App Analytics > Campaigns in App Store Connect: pt is the provider, ct the campaign (at most 40 characters)."""
    ct = campaign.replace('fixbill-', '', 1)
    assert len(ct) <= 40 and re.fullmatch(r'[a-z0-9-]+', ct), ct
    return f'pt={AS_PT}&ct={ct}'


def as_link(campaign):
    return f'{AS}?{as_campaign(campaign)}&mt=8'


def gp_link(campaign, medium='landing'):
    return f'{GP}&referrer=utm_source%3Dweb%26utm_medium%3D{medium}%26utm_campaign%3D{campaign}'


def badges(L, campaign, qr=True):
    """Store buttons: phones see their own store (class on <html>), computers both and a QR code to /fixbill/get/."""
    cs = L['gp_badge'].endswith('-cs.png')  # the Czech Google Play artwork has no side padding
    gp_cls, gp_w, gp_h = ('gp cs', 162, 63) if cs else ('gp', 184, 71)
    code = (f'\n      <p class="dl-qr"><img src="/fixbill/qr-get.svg" alt="{e(L["qr_alt"])}" width="88" height="88" '
            f'loading="lazy"><span>{e(L["qr_text"])}</span></p>') if qr else ''
    return (f'<div class="badges">\n'
            f'        <a class="s-as" href="{e(as_link(campaign))}"><img class="as" src="/fixbill/badge-appstore.svg" '
            f'alt="{e(L["as_alt"])}" width="144" height="48"></a>\n'
            f'        <a class="s-gp" href="{e(gp_link(campaign))}"><img class="{gp_cls}" '
            f'src="/fixbill/{L["gp_badge"]}" alt="{e(L["gp_alt"])}" width="{gp_w}" height="{gp_h}"></a>\n'
            f'      </div>{code}')


SPRITE = '''<svg class="sprite" aria-hidden="true" focusable="false">
  <symbol id="i-doc" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></g></symbol>
  <symbol id="i-qr" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><path d="M14 14h2v2h-2zM18 18h2v2h-2zM14 19.5v.5M19.5 14h.5"/></g></symbol>
  <symbol id="i-pen" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 4l4.5 4.5L9 19H4.5v-4.5z"/><path d="M12.5 6.5L17 11M13 21h7"/></g></symbol>
  <symbol id="i-users" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20v-.5A5.5 5.5 0 0 1 8 14h2a5.5 5.5 0 0 1 5.5 5.5v.5M16 4.6a3.5 3.5 0 0 1 0 6.8M18.5 14.2a5.5 5.5 0 0 1 3 4.9v.9"/></g></symbol>
  <symbol id="i-bell" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15z"/><path d="M10 21a2 2 0 0 0 4 0"/></g></symbol>
  <symbol id="i-bank" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9.5L12 4l9 5.5zM5 10v8M9.7 10v8M14.3 10v8M19 10v8M3 20.5h18"/></g></symbol>
  <symbol id="i-stack" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="3" width="12" height="15" rx="2"/><path d="M5 7v12a2 2 0 0 0 2 2h9M10 8h6M10 12h6"/></g></symbol>
  <symbol id="i-tag" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7l8.3 8.3a1.5 1.5 0 0 1 0 2.1l-6.4 6.4a1.5 1.5 0 0 1-2.1 0z"/><circle cx="8" cy="8" r="1.4"/></g></symbol>
  <symbol id="i-globe" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></g></symbol>
  <symbol id="qr" viewBox="0 0 25 25"><path fill="currentColor" shape-rendering="crispEdges" d="M0 0h7v1H0zM8 0h1v1H8zM13 0h1v1H13zM18 0h7v1H18zM0 1h1v1H0zM6 1h1v1H6zM9 1h4v1H9zM14 1h3v1H14zM18 1h1v1H18zM24 1h1v1H24zM0 2h1v1H0zM2 2h3v1H2zM6 2h1v1H6zM8 2h3v1H8zM12 2h5v1H12zM18 2h1v1H18zM20 2h3v1H20zM24 2h1v1H24zM0 3h1v1H0zM2 3h3v1H2zM6 3h1v1H6zM8 3h3v1H8zM12 3h1v1H12zM14 3h1v1H14zM16 3h1v1H16zM18 3h1v1H18zM20 3h3v1H20zM24 3h1v1H24zM0 4h1v1H0zM2 4h3v1H2zM6 4h1v1H6zM8 4h2v1H8zM12 4h1v1H12zM15 4h1v1H15zM18 4h1v1H18zM20 4h3v1H20zM24 4h1v1H24zM0 5h1v1H0zM6 5h1v1H6zM9 5h2v1H9zM12 5h5v1H12zM18 5h1v1H18zM24 5h1v1H24zM0 6h7v1H0zM8 6h1v1H8zM10 6h1v1H10zM12 6h1v1H12zM14 6h1v1H14zM16 6h1v1H16zM18 6h7v1H18zM8 7h1v1H8zM10 7h4v1H10zM15 7h2v1H15zM1 8h1v1H1zM6 8h1v1H6zM8 8h1v1H8zM12 8h1v1H12zM15 8h1v1H15zM17 8h6v1H17zM24 8h1v1H24zM1 9h1v1H1zM3 9h1v1H3zM8 9h1v1H8zM10 9h4v1H10zM16 9h1v1H16zM19 9h1v1H19zM21 9h4v1H21zM0 10h2v1H0zM3 10h1v1H3zM5 10h2v1H5zM8 10h5v1H8zM16 10h1v1H16zM20 10h1v1H20zM24 10h1v1H24zM1 11h4v1H1zM13 11h1v1H13zM16 11h1v1H16zM19 11h3v1H19zM24 11h1v1H24zM0 12h3v1H0zM4 12h1v1H4zM6 12h2v1H6zM13 12h2v1H13zM16 12h7v1H16zM24 12h1v1H24zM1 13h5v1H1zM9 13h1v1H9zM11 13h2v1H11zM14 13h3v1H14zM18 13h1v1H18zM21 13h1v1H21zM24 13h1v1H24zM1 14h1v1H1zM6 14h1v1H6zM10 14h1v1H10zM12 14h3v1H12zM18 14h1v1H18zM21 14h1v1H21zM23 14h1v1H23zM1 15h5v1H1zM8 15h1v1H8zM11 15h5v1H11zM18 15h5v1H18zM24 15h1v1H24zM2 16h1v1H2zM6 16h2v1H6zM9 16h1v1H9zM11 16h1v1H11zM13 16h1v1H13zM15 16h6v1H15zM22 16h3v1H22zM10 17h1v1H10zM13 17h4v1H13zM20 17h2v1H20zM23 17h1v1H23zM0 18h7v1H0zM8 18h1v1H8zM10 18h2v1H10zM14 18h3v1H14zM18 18h1v1H18zM20 18h1v1H20zM23 18h1v1H23zM0 19h1v1H0zM6 19h1v1H6zM14 19h1v1H14zM16 19h1v1H16zM20 19h2v1H20zM23 19h2v1H23zM0 20h1v1H0zM2 20h3v1H2zM6 20h1v1H6zM10 20h5v1H10zM16 20h6v1H16zM24 20h1v1H24zM0 21h1v1H0zM2 21h3v1H2zM6 21h1v1H6zM9 21h1v1H9zM11 21h5v1H11zM20 21h2v1H20zM23 21h2v1H23zM0 22h1v1H0zM2 22h3v1H2zM6 22h1v1H6zM10 22h2v1H10zM13 22h2v1H13zM16 22h2v1H16zM21 22h1v1H21zM23 22h2v1H23zM0 23h1v1H0zM6 23h1v1H6zM11 23h4v1H11zM19 23h6v1H19zM0 24h7v1H0zM8 24h3v1H8zM14 24h1v1H14zM17 24h1v1H17zM19 24h6v1H19z"/></symbol>
  <symbol id="sig" viewBox="0 0 120 40"><path fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" d="M4 30c8-10 14-20 19-19 6 1-6 21 0 21s12-22 19-21c6 1-5 17 1 17 5 0 8-9 13-9 4 0 2 7 7 7 6 0 10-6 17-7 8-1 14 1 36-3"/></symbol>
</svg>'''


def url_of(L):
    return BASE + L['path']


def ld(obj):
    return ('<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1)
            .replace('</', '<\\/') + '\n</script>')


def publisher():
    return {'@type': 'Organization', 'name': 'deriverge s.r.o.', 'url': SITE + '/'}


def app_ld(L, url):
    return {
        '@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'Fixbill',
        'operatingSystem': 'iOS, Android', 'applicationCategory': 'BusinessApplication',
        'inLanguage': L['hreflang'], 'description': L['ld_desc'], 'url': url,
        'downloadUrl': AS, 'installUrl': GP, 'sameAs': [AS, GP], 'image': BASE + 'icon-512.png',
        'offers': offers(L),
        'publisher': publisher(),
    }


def offers(L):
    cur, month, year, life = PRO_PRICES[L['code']]
    out = [{'@type': 'Offer', 'price': '0', 'priceCurrency': cur, 'description': L['offer']}]
    for name, price in (('Fixbill Pro (1 month)', month), ('Fixbill Pro (1 year)', year),
                        ('Fixbill Pro (lifetime)', life)):
        out.append({'@type': 'Offer', 'name': name, 'price': price, 'priceCurrency': cur,
                    'category': 'in-app purchase'})
    return out


def head(*, lang, title, desc, url, og_title, og_desc, og_locale, alternates, extra_ld, page_lang=None,
         scripts=(), styles=(), campaign=None):
    banner = f', affiliate-data={e(as_campaign(campaign + "-banner"))}' if campaign else ''
    alt = ''.join(f'\n<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates)
    og_alt = ''
    if alternates:
        og_alt = ''.join(f'\n<meta property="og:locale:alternate" content="{L["og_locale"]}">'
                         for L in LANGS if L['og_locale'] != og_locale)
    data = f' data-page-lang="{page_lang}"' if page_lang else ''
    js = ''.join(f'\n<script src="{s}" defer></script>' for s in scripts)
    css = ''.join(f'\n<link rel="stylesheet" href="{s}">' for s in styles)
    if len(title) > 65 and title.endswith(' | Fixbill'):
        title = title[:-len(' | Fixbill')]  # the search phrase matters more than the brand in a long title
    return f'''<!DOCTYPE html>
<html lang="{lang}"{data}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{alt}
<link rel="icon" type="image/png" sizes="192x192" href="/fixbill/icon-192.png">
<link rel="apple-touch-icon" href="/fixbill/icon-192.png">
<meta name="apple-itunes-app" content="app-id=6819481858{banner}">
<meta name="theme-color" content="#F5F7FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0F18" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fixbill">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(og_desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Fixbill">
<meta property="og:locale" content="{og_locale}">{og_alt}
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/fixbill/fixbill.css?v={ASSET_V}">{css}
{OS_JS}{js}
{extra_ld}
</head>'''


def legal_links(L):
    a = L['legal']
    suf = '' if a else L['en_suffix']
    h = (lambda p: f'/fixbill/{p}.html#{a}') if a else (lambda p: f'/fixbill/{p}.html')
    return (f'<a href="{h("support")}">{e(L["f_support"])}{suf}</a> &middot; '
            f'<a href="{h("privacy")}">{e(L["f_privacy"])}{suf}</a> &middot; '
            f'<a href="{h("terms")}">{e(L["f_terms"])}{suf}</a>')


def lang_links(current):
    out = []
    for L in LANGS:
        if L['code'] == current:
            out.append(f'<strong aria-current="page">{e(L["name"])}</strong>')
        else:
            out.append(f'<a href="/fixbill/{L["path"]}" lang="{L["html_lang"]}" hreflang="{L["hreflang"]}">'
                       f'{e(L["name"])}</a>')
    return ' &middot; '.join(out)


def template_links():
    return ' &middot; '.join(f'<a href="/fixbill/{P["path"]}" lang="{P["html_lang"]}">{e(P["card"])}</a>'
                             for P in PAGES)


def footer(L):
    return f'''  <footer>
    <p>{legal_links(L)}</p>
    <p>{e(L["f_templates"])}: {template_links()}</p>
    <p>{e(L["f_langs"])}: {lang_links(L["code"])}</p>
    <p>{e(L["f_operator"])}: <a href="/">deriverge s.r.o.</a> &middot; <a href="mailto:{MAIL}">{MAIL}</a></p>
  </footer>'''


def lang_menu(L):
    items = []
    for M in LANGS:
        if M['code'] == L['code']:
            items.append(f'<li><strong aria-current="page">{e(M["name"])}</strong></li>')
        else:
            items.append(f'<li><a href="/fixbill/{M["path"]}" lang="{M["html_lang"]}" hreflang="{M["hreflang"]}">'
                         f'{e(M["name"])}</a></li>')
    return (f'<details class="lang"><summary aria-label="{e(L["menu"])}: {e(L["name"])}"><svg aria-hidden="true">'
            f'<use href="#i-globe"/></svg>{e(L["name"])}</summary>\n      <ul>{"".join(items)}</ul></details>')


def brand(L, href):
    return (f'<a class="brand" href="{href}"><img class="logo" src="/fixbill/icon-192.png" alt="" width="46" '
            f'height="46"><span><b>Fixbill</b><small>{e(L["brand_sub"])}</small></span></a>')


def templates_for(L):
    if L['code'] in ('en', 'en-gb'):
        return [P for P in PAGES if P['lang'] in ('en', 'en-gb')]
    return [P for P in PAGES if P['lang'] == L['code']]


# ---------------------------------------------------------------- language pages

def lang_page(L):
    url = url_of(L)
    alternates = [(M['hreflang'], url_of(M)) for M in LANGS] + [('x-default', BASE)]
    m = L['mock']
    camp = 'fixbill-' + L['code']
    lines = '\n'.join(f'          <li><span>{e(a)}<small>{e(b)}</small></span><b>{e(c)}</b></li>'
                      for a, b, c in m['lines'])
    cards = []
    for i, (icon, pro, h, p) in enumerate(L['cards']):
        a = ' a' if i % 2 else ''
        badge = '<span class="pro">PRO</span>' if pro else ''
        cards.append(f'    <div class="card"><span class="ic{a}"><svg aria-hidden="true"><use href="#i-{icon}"/></svg>'
                     f'</span><h3>{e(h)}{badge}</h3><p>{e(p)}</p></div>')
    plans = '\n'.join(f'    <div class="plan{" hi" if hi else ""}"><p class="k">{e(k)}</p><h3>{e(h)}</h3><p>{e(p)}</p>'
                      f'</div>' for k, h, p, hi in L['plans'])
    checks = '\n'.join(f'      <li>{e(c)}</li>' for c in L['checks'])
    sync_checks = '\n'.join(f'      <li>{e(c)}</li>' for c in L['sync_checks'])
    sync_link_html = (f'\n      <p><a href="/fixbill/app/">{e(L["sync_link"])}</a></p>' if WEB_APP_LIVE else '')
    tpls = templates_for(L)
    tpl_html = ''
    if tpls and L['h_tpl']:
        cards_t = '\n'.join(
            f'    <a class="card" href="/fixbill/{P["path"]}"{"" if P["html_lang"].lower() == L["html_lang"].lower() else " lang=" + chr(34) + P["html_lang"] + chr(34)}>'
            f'<span class="ic"><svg aria-hidden="true"><use href="#i-doc"/></svg></span><h3>{e(P["card"])}</h3>'
            f'<p>{e(P["card_text"])}</p><span class="go">{e(P["jump"])} &rarr;</span></a>' for P in tpls)
        tpl_html = f'''
  <h2>{e(L["h_tpl"])}</h2>
  <p class="sub">{e(L["tpl_sub"])}</p>
  <div class="grid">
{cards_t}
  </div>
'''
    priv_href = f'/fixbill/privacy.html#{L["legal"]}' if L['legal'] else '/fixbill/privacy.html'
    cta_sub = e(L['cta_sub']).replace('{mail}', f'<a href="mailto:{MAIL}">{MAIL}</a>')
    out = head(lang=L['html_lang'], title=L['title'], desc=L['desc'], url=url, og_title=L['og_title'],
               og_desc=L['og_desc'], og_locale=L['og_locale'], alternates=alternates, extra_ld=ld(app_ld(L, url)),
               page_lang=L['code'], scripts=['/fixbill/fixbill.js'], campaign=camp)
    out += f'''
<body>
{SPRITE}
<div class="page">
  <header class="top">
    {brand(L, "/fixbill/" + L["path"])}
    <nav aria-label="{e(L["menu"])}">{lang_menu(L)}</nav>
  </header>
<main>
  <section class="hero">
    <div>
      <p class="eyebrow">{e(L["eyebrow"])}</p>
      <h1>{L["h1"]}</h1>
      <p class="lede">{e(L["lede"])}</p>
      {badges(L, camp)}
      <p class="note">{e(L["note"])}</p>
    </div>
    <div class="hero-art" role="img" aria-label="{e(L["hero_alt"])}">
      <div class="mock">
        <div class="m-top"><div class="m-biz"><i class="m-logo"></i><span><b>{e(m["biz"])}</b><small>{e(m["doc"])}</small></span></div><span class="chip">{e(m["chip"])}</span></div>
        <p class="m-job">{e(m["job"])}</p>
        <ul class="m-lines">
{lines}
        </ul>
        <div class="m-total"><span>{e(m["total_label"])}</span><b>{e(m["total"])}</b></div>
        <div class="m-pay"><svg class="qr"><use href="#qr"/></svg><span><b>{e(m["pay_b"])}</b><small>{e(m["pay_s"])}</small></span></div>
      </div>
      <div class="m-sign"><svg><use href="#sig"/></svg><span>{e(m["sign"])}</span></div>
    </div>
  </section>

  <h2>{e(L["h_feat"])}</h2>
  <div class="grid">
{chr(10).join(cards)}
  </div>

  <section class="private">
    <div>
      <h2>{e(L["sync_h"] if WEB_APP_LIVE else L["sync_h_noweb"])}</h2>
      <p>{e(L["sync_p"])}</p>{sync_link_html}
    </div>
    <ul class="checks">
{sync_checks}
    </ul>
  </section>
{tpl_html}
  <h2>{e(L["h_price"])}</h2>
  <p class="sub">{e(L["price_sub"])}</p>
  <div class="plans">
{plans}
  </div>
  <p class="price-line">{e(L["price_line"])}</p>

  <section class="private">
    <div>
      <h2>{e(L["priv_h"])}</h2>
      <p>{e(L["priv_p"])}</p>
      <p><a href="{priv_href}">{e(L["priv_link"])}</a></p>
    </div>
    <ul class="checks">
{checks}
    </ul>
  </section>

  <div class="cta">
    <img class="appicon" src="/fixbill/icon-512.png" alt="" width="96" height="96">
    <h2>{e(L["cta_h"])}</h2>
    <p class="sub">{cta_sub}</p>
    {badges(L, camp + '-cta', qr=False)}
    <p class="note">{e(L["note"])}</p>
  </div>
</main>
{footer(L)}
</div>
</body>
</html>
'''
    return out


# ---------------------------------------------------------------- template pages

def field(f, G):
    name, label, kind, ph, default, extra = f
    wide = kind == 'area' or name in ('s_name', 'b_name', 'start', 'terms', 's_extra', 'method', 'tax', 'notes',
                                      'job', 'signer', 'prices', 'signer_c', 'result', 'words')
    cls = ' class="w"' if wide else ''
    attrs = f'name="{name}" id="f-{name}" data-f data-label="{e(label)}"'
    if ph:
        attrs += f' placeholder="{e(ph)}"'
    if kind == 'radio':  # a choice of a few options; `default` is the value checked at first
        opts = ''.join(f'<label class="chk"><input type="radio" name="{name}" id="f-{name}-{e(v)}" data-f '
                       f'data-label="{e(label)}" value="{e(v)}"{" checked" if v == default else ""}>{e(t)}</label>'
                       for v, t in extra)
        return f'<div class="w radios" role="radiogroup" aria-label="{e(label)}">{opts}</div>'
    if kind == 'check':
        return (f'<label class="w chk"><input type="checkbox" {attrs} value="1"{" checked" if default else ""}>'
                f'{e(label)}</label>')
    if kind == 'ico':  # IČO with the ARES button (Czech pages) or the RPO button (Slovak pages, fixbill/eupay.js)
        p = name[0]
        return (f'<div class="w ares-row"><label>{e(label)}<input type="text" {attrs} value="{e(default)}" '
                f'inputmode="numeric" maxlength="12" spellcheck="false" aria-describedby="ares-msg-{p}"></label>'
                f'<button type="button" class="btn ares" id="ares-btn-{p}">{e((G.get("cz") or G["sk"])["aresBtn"])}</button>'
                f'<p class="ares-msg" id="ares-msg-{p}" role="status" aria-live="polite"></p></div>')
    if name == 'account' and (G.get('cz') or G.get('payqr')):  # the line under it: is the QR code on the invoice?
        hint = '<small class="gen-hint acc-msg" id="acc-msg" aria-live="polite"></small>'
        if kind == 'area':  # German pages: holder, IBAN and BIC in one field
            return (f'<label class="w">{e(label)}<textarea {attrs} rows="3" spellcheck="false" '
                    f'aria-describedby="acc-msg">{e(default)}</textarea>{hint}</label>')
        return (f'<label class="w">{e(label)}<input type="text" {attrs} value="{e(default)}" spellcheck="false" '
                f'aria-describedby="acc-msg">{hint}</label>')
    if kind == 'text':
        mode = ' inputmode="decimal"' if name in ('taxrate', 'amount', 'balance') else ''
        ctl = f'<input type="text" {attrs} value="{e(default)}"{mode}>'
    elif kind == 'area':
        rows = 4 if name == 'work' else 3 if '\n' in (ph or default or '') or name == 'notes' else 2
        ctl = f'<textarea {attrs} rows="{rows}">{e(default)}</textarea>'
    elif kind == 'date':
        ctl = f'<input type="date" {attrs} data-off="{extra}">'
    elif kind == 'sel':
        opts = ''.join(f'<option value="{e(v)}"{" selected" if v == default else ""}>{e(t)}</option>'
                       for v, t in extra)
        ctl = f'<select {attrs}>{opts}</select>'
    elif kind == 'tax':
        opts = ''.join(f'<option value="{e(v)}"{f" data-note={chr(34)}{e(n)}{chr(34)}" if n else ""}'
                       f'{f" data-tax={chr(34)}{e(t)}{chr(34)}" if t else ""}>{e(lbl)}</option>'
                       for v, lbl, n, t in G['tax'])
        ctl = f'<select {attrs}>{opts}</select>'
    else:
        raise ValueError(kind)
    return f'<label{cls}>{e(label)}{ctl}</label>'


def report_html(P):
    """Job report form: fields, three line lists, a price switch and signature pads (gen.js, kind 'report').
    The handover protocol (kind 'handover'), the delivery note (kind 'delivery') and the payment receipt (kind
    'receipt', no line list) use the same parts: fields, line lists and signature pads."""
    G = P['gen']
    U = G['ui']
    parts = []
    for grp in G['groups']:
        if grp[0] == 'list':
            L = next(x for x in G['lists'] if x['key'] == grp[1])
            lcls = f' class="{grp[2]}"' if len(grp) > 2 else ''
            parts.append(f'''      <fieldset{lcls}>
        <legend>{e(L["legend"])}</legend>
        <div id="gen-list-{L["key"]}" class="items"></div>
        <div class="gen-actions"><button type="button" class="btn" id="gen-add-{L["key"]}">+ {e(L["add"])}</button></div>
      </fieldset>''')
            continue
        if grp[0] == 'sign':
            pads = '\n          '.join(
                f'<div class="pad"><p id="pad-{k}-l">{e(lbl)}</p><canvas id="pad-{k}" role="img" '
                f'aria-labelledby="pad-{k}-l pad-hint"></canvas><button type="button" class="btn" '
                f'data-pad-clear="{k}">{e(U["sig_clear"])}</button></div>' for k, lbl in U['pads'])
            parts.append(f'''      <fieldset>
        <legend>{e(grp[1])}</legend>
        <p class="gen-hint" id="pad-hint">{e(U["sig_hint"])}</p>
        <div class="pads">
          {pads}
        </div>
      </fieldset>''')
            continue
        legend, fs = grp[0], grp[1]
        cls = f' class="{grp[2]}"' if len(grp) > 2 else ''
        inner = '\n          '.join(field(f, G) for f in fs)
        parts.append(f'''      <fieldset{cls}>
        <legend>{e(legend)}</legend>
        <div class="gf">
          {inner}
        </div>
      </fieldset>''')
    lists = [dict(key=L['key'], box='gen-list-' + L['key'], add='gen-add-' + L['key'], cols=L['cols'],
                  labels=L['labels'], head=L['head'], title=L['title'], ex=L['ex']) for L in G['lists']]
    cfg = dict(id=P['id'], kind=G['kind'], locale=G['locale'], currency=G['currency'], decComma=G['decComma'],
               dates=['date'], sign=G['sign'], made=G['made'], doc=G['doc'],
               ui={k: U[k] for k in ('remove', 'resetAsk')}, lists=lists)
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    form_cls = {'report': ' no-prices', 'handover': ' res-' + G.get('result', 'ok')}.get(G['kind'], '')
    return f'''  <section class="gen" id="gen" aria-label="{e(P["jump"])}">
    <form class="gen-form{form_cls}" id="gen-form" autocomplete="off" novalidate>
{chr(10).join(parts)}
      <div class="gen-actions">
        <button type="button" class="btn primary gen-print">{e(U["print"])}</button>
        <button type="button" class="btn" id="gen-reset">{e(U["reset"])}</button>
      </div>
      <p class="gen-note">{e(U["privacy"])}</p>
    </form>
    <div class="gen-side">
      <div class="gen-actions"><button type="button" class="btn primary gen-print">{e(U["print"])}</button></div>
      <div id="gen-doc" role="region" aria-label="{e(U["preview"])}"><noscript><p>{e(U["noscript"])}</p></noscript></div>
    </div>
    <script type="application/json" id="gen-cfg">{cfg_json}</script>
  </section>'''


def viewer_html(P):
    """E-invoice viewer (fixbill/einvoice-viewer.js): file picker, drop area, example, the invoice view in #gen-doc
    (the only part that prints, see the print rules in fixbill.css) and the raw XML below it."""
    G = P['gen']
    U = G['ui']
    cfg = dict(id=P['id'], locale=G['locale'], ui=G['js'])
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    return f'''  <section class="gen viewer" id="gen" aria-label="{e(P["jump"])}">
    <div class="ev-drop" id="ev-drop">
      <span class="ev-ic"><svg aria-hidden="true"><use href="#i-doc"/></svg></span>
      <h2>{e(U["drop_h"])}</h2>
      <p>{e(U["drop_p"])}</p>
      <div class="gen-actions">
        <button type="button" class="btn primary" id="ev-pick">{e(U["pick"])}</button>
        <button type="button" class="btn" id="ev-example">{e(U["example"])}</button>
      </div>
      <input type="file" id="ev-file" class="ev-hide" accept=".xml,.pdf,application/xml,text/xml,application/pdf" tabindex="-1" aria-hidden="true">
      <p class="gen-note">{e(U["privacy"])}</p>
    </div>
    <noscript><p class="ev-msg err">{e(U["noscript"])}</p></noscript>
    <p class="ev-msg" id="ev-msg" role="status" aria-live="polite"></p>
    <div class="gen-side" id="ev-side" hidden>
      <div class="gen-actions"><button type="button" class="btn primary ev-print">{e(U["print"])}</button></div>
      <div id="gen-doc" role="region" aria-label="{e(U["preview"])}"></div>
    </div>
    <details class="ev-raw" id="ev-raw" hidden><summary>{e(U["raw"])}</summary><pre id="ev-raw-pre"></pre></details>
    <script type="application/json" id="ev-cfg">{cfg_json}</script>
  </section>'''


def xr_field(f):
    """One control of the XRechnung form: label, control with id x-<name> and data-x, optional hint."""
    name, label, kind, ph, hint, extra = f
    if kind == 'info':
        return f'<p class="w xr-info">{e(label)}</p>'
    hid = f' aria-describedby="h-{name}"' if hint else ''
    hint_html = f'<small class="xr-hint" id="h-{name}">{e(hint)}</small>' if hint else ''
    attrs = f'name="{name}" id="x-{name}" data-x{hid}'
    if ph:
        attrs += f' placeholder="{e(ph)}"'
    wide = kind in ('area', 'check') or name in ('s_name', 's_street', 's_legal', 'b_name', 'b_street', 'b_eaddr',
                                                  'b_ref', 'iban', 's_eaddr', 's_email')
    cls = ' class="w"' if wide else ''
    if kind == 'check':
        return (f'<label class="w chk"><input type="checkbox" {attrs} value="1">{e(label)}</label>{hint_html}')
    if kind in ('text', 'email', 'tel'):
        ac = {'email': ' autocomplete="email" inputmode="email"', 'tel': ' autocomplete="tel"'}.get(kind, '')
        typ = 'tel' if kind == 'tel' else 'text'  # type=email would let the browser alter what was typed
        ctl = f'<input type="{typ}" {attrs}{ac} spellcheck="false">'
    elif kind == 'area':
        ctl = f'<textarea {attrs} rows="2"></textarea>'
    elif kind == 'date':
        ctl = f'<input type="date" {attrs} data-off="{extra}">'
    elif kind == 'sel':
        opts = ''.join(f'<option value="{e(v)}"{" selected" if i == 0 else ""}>{e(t)}</option>'
                       for i, (v, t) in enumerate(extra))
        ctl = f'<select {attrs}>{opts}</select>'
    else:
        raise ValueError(kind)
    return f'<label{cls}>{e(label)}{ctl}{hint_html}</label>'


def xrechnung_html(P):
    """XRechnung generator (fixbill/xrechnung-gen.js): the form, the list of what is still missing, the download
    button and the readable preview drawn by the e-invoice viewer's renderer into #gen-doc."""
    G = P['gen']
    U = G['ui']
    parts = []
    for legend, fs in G['groups']:
        if fs == 'lines':
            parts.append(f'''      <fieldset>
        <legend>{e(legend)}</legend>
        <p class="gen-hint">{e(U["lines_hint"])}</p>
        <div id="xr-lines" class="items"></div>
        <div class="gen-actions"><button type="button" class="btn" id="xr-add">+ {e(U["add"])}</button></div>
      </fieldset>''')
            continue
        inner = '\n          '.join(xr_field(f) for f in fs)
        parts.append(f'''      <fieldset>
        <legend>{e(legend)}</legend>
        <div class="gf">
          {inner}
        </div>
      </fieldset>''')
    cfg_json = json.dumps(G['cfg'], ensure_ascii=False).replace('</', '<\\/')
    return f'''  <section class="gen xr" id="gen" aria-label="{e(P["jump"])}">
    <form class="gen-form" id="xr-form" autocomplete="off" novalidate>
{chr(10).join(parts)}
      <div class="gen-actions">
        <button type="button" class="btn primary" id="xr-download-2" disabled>{e(U["download"])}</button>
        <button type="button" class="btn" id="xr-reset">{e(U["reset"])}</button>
      </div>
      <p class="xr-count" id="xr-count" aria-hidden="true"></p>
      <p class="gen-note">{e(U["privacy"])}</p>
    </form>
    <div class="gen-side">
      <noscript><p class="ev-msg err">{e(U["noscript"])}</p></noscript>
      <div class="xr-missing" id="xr-missing" role="status" aria-live="polite" hidden>
        <h2>{e(U["missing_h"])}</h2>
        <ul id="xr-missing-list"></ul>
      </div>
      <p class="xr-ready" id="xr-ready" role="status" hidden>{e(U["ready"])}</p>
      <div class="gen-actions"><button type="button" class="btn primary" id="xr-download" disabled>{e(U["download"])}</button></div>
      <div id="gen-doc" role="region" aria-label="{e(U["preview"])}"></div>
    </div>
    <script type="application/json" id="xr-cfg">{cfg_json}</script>
  </section>'''


def gen_html(P):
    G = P['gen']
    if G['kind'] == 'viewer':
        return viewer_html(P)
    if G['kind'] == 'xrechnung':
        return xrechnung_html(P)
    if G['kind'] in ('report', 'handover', 'delivery', 'receipt'):
        return report_html(P)
    U = G['ui']
    parts = []
    for grp in G['groups']:
        if grp == 'items':
            parts.append(f'''      <fieldset>
        <legend>{e(U["items"])}</legend>
        <div id="gen-items" class="items"></div>
        <div class="gen-actions"><button type="button" class="btn" id="gen-add">+ {e(U["add"])}</button></div>
      </fieldset>''')
            continue
        legend, fs = grp
        inner = '\n          '.join(field(f, G) for f in fs)
        parts.append(f'''      <fieldset>
        <legend>{e(legend)}</legend>
        <div class="gf">
          {inner}
        </div>
      </fieldset>''')
    cfg = dict(id=P['id'], locale=G['locale'], currency=G['currency'], decComma=G['decComma'],
               refFromNumber=G['refFromNumber'], dates=G['dates'], pay=G['pay'], sign=G['sign'], made=G['made'],
               doc=G['doc'], ui={k: U[k] for k in ('desc', 'qty', 'unit', 'price', 'remove', 'resetAsk', 'next',
                                                   'nextAsk') if k in U},
               items=G['items'])
    for k in ('store', 'cz', 'payqr', 'sk'):  # shared draft, ARES and QR Platba, GiroCode or PAY by square, RPO
        if G.get(k):
            cfg[k] = G[k]
    next_btn = f'\n        <button type="button" class="btn" id="gen-next">{e(U["next"])}</button>' if U.get('next') else ''
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    return f'''  <section class="gen" id="gen" aria-label="{e(P["jump"])}">
    <form class="gen-form" id="gen-form" autocomplete="off" novalidate>
{chr(10).join(parts)}
      <div class="gen-actions">
        <button type="button" class="btn primary gen-print">{e(U["print"])}</button>{next_btn}
        <button type="button" class="btn" id="gen-reset">{e(U["reset"])}</button>
      </div>
      <p class="gen-note">{e(U["privacy"])}</p>
    </form>
    <div class="gen-side">
      <div class="gen-actions"><button type="button" class="btn primary gen-print">{e(U["print"])}</button></div>
      <div id="gen-doc" role="region" aria-label="{e(U["preview"])}"><noscript><p>{e(U["noscript"])}</p></noscript></div>
    </div>
    <script type="application/json" id="gen-cfg">{cfg_json}</script>
  </section>'''


def alternates_of(P):
    """hreflang only inside a set of pages that are translations of each other (job reports, handover protocols,
    delivery notes, payment receipts)."""
    group = P.get('hreflang_group')
    if not group:
        return []
    pages = [Q for Q in PAGES if Q.get('hreflang_group') == group]
    out = [(BY_CODE[Q['lang']]['hreflang'], BASE + Q['path']) for Q in pages]
    out += [('x-default', BASE + Q['path']) for Q in pages if Q.get('x_default')]
    return out


def intent_page(P):
    L = BY_CODE[P['lang']]
    url = BASE + P['path']
    lang_url = url_of(L)
    camp = 'tpl-' + P['id']
    data = [
        {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': P['h1'], 'url': url,
         'description': P['desc'], 'inLanguage': P['html_lang'], 'applicationCategory': 'BusinessApplication',
         'operatingSystem': 'Any', 'browserRequirements': 'Requires JavaScript',
         'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': P['gen']['currency']},
         'publisher': publisher()},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Fixbill', 'item': lang_url},
            {'@type': 'ListItem', 'position': 2, 'name': P['card'], 'item': url}]},
    ]
    a = P['app']
    bullets = '\n'.join(f'        <li>{e(b)}</li>' for b in a['bullets'])
    faq_html = ''
    if P['faq']:
        data.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': P['html_lang'],
                     'mainEntity': [{'@type': 'Question', 'name': q,
                                     'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in P['faq']]})
        items = '\n'.join(f'    <details><summary>{e(q)}</summary><p>{e(t)}</p></details>' for q, t in P['faq'])
        faq_html = f'''
  <section class="faq">
    <h2>{e(L["h_faq"])}</h2>
{items}
  </section>
'''
    others = [Q for Q in templates_for(L) if Q['id'] != P['id']]
    related = ''
    if others:
        links = '\n'.join(
            f'    <li><a href="/fixbill/{Q["path"]}"'
            f'{"" if Q["html_lang"] == P["html_lang"] else " lang=" + chr(34) + Q["html_lang"] + chr(34)}>'
            f'{e(Q["card"])}</a></li>' for Q in others)
        related = f'''
  <nav class="related" aria-label="{e(L["h_related"])}">
    <h2>{e(L["h_related"])}</h2>
    <ul>
{links}
    </ul>
  </nav>
'''
    kind = P['gen']['kind']
    if kind == 'viewer':
        scripts = [f'/fixbill/einvoice-viewer.js?v={EV_V}']
    elif kind == 'xrechnung':  # the viewer script first: its renderer draws the preview
        scripts = [f'/fixbill/einvoice-viewer.js?v={EV_V}', f'/fixbill/xrechnung-gen.js?v={XR_V}']
    elif P['gen'].get('cz'):  # czpay.js first: gen.js reads window.FixbillCZ when it starts
        scripts = [f'/fixbill/czpay.js?v={CZ_V}', f'/fixbill/gen.js?v={ASSET_V}']
    elif P['gen'].get('payqr') or P['gen'].get('sk'):  # czpay.js draws the QR code, eupay.js builds the payload
        scripts = [f'/fixbill/czpay.js?v={CZ_V}', f'/fixbill/eupay.js?v={EU_V}', f'/fixbill/gen.js?v={ASSET_V}']
    else:
        scripts = [f'/fixbill/gen.js?v={ASSET_V}']
    styles = [f'/fixbill/einvoice-viewer.css?v={EV_V}'] if kind in ('viewer', 'xrechnung') else []
    out = head(lang=P['html_lang'], title=P['title'], desc=P['desc'], url=url, og_title=P['h1'], og_desc=P['desc'],
               og_locale=L['og_locale'], alternates=alternates_of(P), extra_ld=ld(data),
               scripts=scripts, styles=styles, campaign=camp)
    out += f'''
<body class="tpl">
{SPRITE}
<div class="page">
  <header class="top">
    {brand(L, "/fixbill/" + L["path"])}
    <span class="top-apps"><a class="top-app d" href="#app">Fixbill App</a><a class="top-app i" href="{e(as_link(camp + '-top'))}">App Store</a><a class="top-app a" href="{e(gp_link(camp + '-top'))}">Google Play</a></span>
  </header>
<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/fixbill/{L["path"]}">{e(P["crumb"])}</a> &rsaquo; <span>{e(P["card"])}</span></nav>
  <section class="intro">
    <h1>{e(P["h1"])}</h1>
    <p class="lede">{e(P["lede"])}</p>
    <a class="jump" href="#gen">{e(P["jump"])}</a>
  </section>

{gen_html(P)}

  <article class="prose">
{P["body"].strip()}
    <p class="fine">{e(P["fine"])}</p>
  </article>
{faq_html}
  <section class="app-box" id="app">
    <div>
      <h2>{e(a["h2"])}</h2>
      <p>{e(a["p"])}</p>
      <ul>
{bullets}
      </ul>
      {badges(L, camp)}
      <p class="note">{e(a["note"])}</p>
    </div>
    <img class="appicon" src="/fixbill/icon-512.png" alt="" width="96" height="96">
  </section>
{related}</main>
{footer(L)}
</div>
</body>
</html>
'''
    return out


# ---------------------------------------------------------------- sitemap

def update_sitemap(today):
    p = os.path.join(ROOT, 'sitemap.xml')
    xml = open(p, encoding='utf-8').read()
    pat = re.compile(r'[ \t]*<url>\s*<loc>https://deriverge\.com/fixbill/[^<]*</loc>.*?</url>\n?', re.S)
    first = pat.search(xml)
    if not first:
        raise SystemExit('sitemap.xml has no /fixbill/ entry to replace')
    pos = first.start()
    xml = pat.sub('', xml)
    blocks = []
    alt = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{M["hreflang"]}" href="{url_of(M)}"/>' for M in LANGS)
    alt += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}"/>'
    for L in LANGS:
        blocks.append(f'  <url>\n    <loc>{url_of(L)}</loc>\n    <lastmod>{today}</lastmod>\n'
                      f'    <priority>{"0.8" if L["code"] == "en" else "0.7"}</priority>{alt}\n  </url>\n')
    for P in PAGES:
        blocks.append(f'  <url><loc>{BASE}{P["path"]}</loc><lastmod>{today}</lastmod><priority>0.7</priority></url>\n')
    for name, prio in (('support', '0.5'), ('privacy', '0.3'), ('terms', '0.3')):
        blocks.append(f'  <url><loc>{BASE}{name}.html</loc><lastmod>{LEGAL_DATE}</lastmod>'
                      f'<priority>{prio}</priority></url>\n')
    xml = xml[:pos] + ''.join(blocks) + xml[pos:]
    open(p, 'w', encoding='utf-8').write(xml)


def write(rel, text):
    if '\u2014' in text or '\u2013' in text:
        raise SystemExit(f'long dash in {rel}')
    path = os.path.join(FIX, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote', os.path.relpath(path, ROOT))


def get_page():
    """/fixbill/get/: the QR code target. Phones go straight to their store, anything else gets both buttons."""
    L = BY_CODE['en']
    gp = gp_link('get', 'qr')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Get Fixbill</title>
<meta name="description" content="Download Fixbill for iPhone or Android.">
<meta name="robots" content="noindex, follow">
<meta name="apple-itunes-app" content="app-id=6819481858">
<link rel="icon" type="image/png" sizes="192x192" href="/fixbill/icon-192.png">
<link rel="stylesheet" href="/fixbill/fixbill.css?v={ASSET_V}">
<script>(function(u){{if(/android/i.test(u))location.replace("{gp}");else if(/iphone|ipad|ipod/i.test(u)||(/macintosh/i.test(u)&&navigator.maxTouchPoints>1))location.replace("{as_link('get-qr')}")}})(navigator.userAgent)</script>
</head>
<body>
<div class="page">
  <header class="top">
    {brand(L, "/fixbill/")}
  </header>
<main>
  <section class="intro">
    <h1>Get Fixbill</h1>
    <p class="lede">Pick your store.</p>
    {badges(L, 'get', qr=False).replace('utm_medium%3Dlanding', 'utm_medium%3Dqr')}
    <p class="note">{e(L["note"])}</p>
  </section>
</main>
  <footer>
    <p><a href="/fixbill/">Fixbill</a> &middot; <a href="/fixbill/support.html">Support</a> &middot; <a href="/">deriverge s.r.o.</a> &middot; <a href="mailto:{MAIL}">{MAIL}</a></p>
  </footer>
</div>
</body>
</html>
'''


def main():
    seen = {}
    for L in LANGS:
        seen[L['title']] = L['code']
    for P in PAGES:
        if P['title'] in seen or P['desc'] in seen:
            raise SystemExit(f'duplicate title or description: {P["id"]}')
        seen[P['title']] = seen[P['desc']] = P['id']
    write('get/index.html', get_page())
    for L in LANGS:
        write(L['path'] + 'index.html', lang_page(L))
    for P in PAGES:
        write(P['path'] + 'index.html', intent_page(P))
    update_sitemap(dt.date.today().isoformat())
    print('sitemap.xml updated')


if __name__ == '__main__':
    main()
