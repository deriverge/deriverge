"""Free pages of companies hiring right now: /tools/companies-hiring/, one page per country and one per job category.

Built from hiring-list.csv in the work folder of the weekly rebuild (tools/_build/hiring_list.py writes it). People
search "companies hiring in Germany" or "companies hiring software engineers": these pages answer with the employers
that posted new jobs in the last 30 days and link to their career sites. The full list is the paid company hiring list.
Imported by build.py, which passes its helpers in. Company data only, no people.
"""
import csv
import html
import os
import re

esc = html.escape
HUB = '/tools/companies-hiring/'
MIN_COUNTRY = 150   # companies with new jobs in 30 days, for a country page
MIN_CATEGORY = 300  # the same for a category page
SHOW = 100          # rows in the table of a page

# Category key -> (path slug, words after "Companies Hiring ", short noun for sentences)
CATS = {
    'software': ('software-engineers', 'Software Engineers', 'software engineers'),
    'data': ('data-and-ai', 'for Data and AI Jobs', 'data and AI staff'),
    'it-security': ('it-and-security', 'for IT and Security Jobs', 'IT and security staff'),
    'engineering': ('engineers', 'Engineers', 'engineers outside software'),
    'product': ('product-managers', 'Product Managers', 'product managers'),
    'design': ('designers', 'Designers', 'designers'),
    'sales': ('sales', 'for Sales Jobs', 'sales staff'),
    'marketing': ('marketing', 'for Marketing Jobs', 'marketing staff'),
    'customer-support': ('customer-support', 'for Customer Support Jobs', 'customer success and support staff'),
    'operations': ('operations', 'for Operations Jobs', 'operations and project staff'),
    'finance': ('finance-and-accounting', 'for Finance and Accounting Jobs', 'finance and accounting staff'),
    'hr': ('hr-and-recruiting', 'for HR and Recruiting Jobs', 'HR and recruiting staff'),
    'legal': ('legal', 'for Legal Jobs', 'legal and compliance staff'),
    'healthcare': ('healthcare', 'Healthcare Workers', 'healthcare workers'),
    'education': ('education', 'for Education Jobs', 'teachers and trainers'),
    'science': ('science-and-research', 'Scientists', 'scientists and researchers'),
    'trades-manufacturing': ('skilled-trades', 'for Skilled Trades and Manufacturing', 'skilled trades and manufacturing staff'),
    'logistics': ('logistics-and-drivers', 'for Logistics and Driving Jobs', 'logistics staff and drivers'),
    'hospitality': ('hospitality', 'for Hospitality Jobs', 'hospitality and food service staff'),
    'retail': ('retail', 'for Retail Jobs', 'retail staff'),
    'administrative': ('administrative', 'for Office and Admin Jobs', 'office and admin staff'),
}


def _norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def load(work, label_to_key):
    """Rows of companies with new jobs in 30 days, the same employer on two systems merged under its biggest board."""
    p = os.path.join(work, 'hiring-list.csv')
    if not os.path.exists(p):
        return []
    merged = {}
    for r in csv.DictReader(open(p, encoding='utf-8-sig')):
        n30 = int(r['new_jobs_30d'])
        if not n30:
            continue
        countries = {}
        for part in filter(None, r['countries'].split('; ')):
            k, v = part.rsplit(' ', 1)
            countries[k] = int(v)
        cats = {}
        for part in filter(None, r['top_job_categories'].split('; ')):
            lab, pct = part.rsplit(' ', 1)
            if lab in label_to_key:
                cats[label_to_key[lab]] = int(pct.rstrip('%'))
        row = {'name': r['company'], 'ats': r['ats'], 'url': r['careers_url'], 'open': int(r['open_jobs']), 'n7': int(r['new_jobs_7d']),
               'n30': n30, 'last': r['last_new_job'], 'main': r['main_country'], 'countries': countries, 'cats': cats,
               'top_cat': next(iter(cats), ''), 'titles': r['recent_job_titles']}
        key = _norm(row['name'])
        if not key:
            continue
        old = merged.get(key)
        if not old:
            merged[key] = row
            continue
        big, small = (old, row) if old['open'] >= row['open'] else (row, old)
        for c, n in small['countries'].items():
            big['countries'][c] = big['countries'].get(c, 0) + n
        big['open'] += small['open']
        big['n7'] += small['n7']
        big['n30'] += small['n30']
        big['last'] = max(big['last'], small['last'])
        merged[key] = big
    return sorted(merged.values(), key=lambda x: (-x['n30'], -x['open'], x['name'].lower()))


def build(h, work):
    """h: helpers from build.py (layout, section, faq_block, faq_ld, fmt_date, hiring_block, share_bars, cname, in_country,
    cslug, CAT_LABEL, JOBS, HIRING, OFFER, SITE)."""
    if not h.HIRING:
        return
    rows = load(work, {v: k for k, v in h.CAT_LABEL.items()})
    if not rows:
        return
    date = h.HIRING['stats']['date']
    nice = h.fmt_date(date)
    month = re.sub(r'^\d+ ', '', nice)  # 'December 2026'
    by_c, by_cat = {}, {}
    for r in rows:
        for c in r['countries']:
            by_c.setdefault(c, []).append(r)
        for k, pct in r['cats'].items():
            if k in CATS:
                by_cat.setdefault(k, []).append(r)
    countries = [c for c, rs in sorted(by_c.items(), key=lambda x: -len(x[1])) if len(rs) >= MIN_COUNTRY and len(c) == 2]
    cats = [k for k, rs in sorted(by_cat.items(), key=lambda x: -len(x[1])) if len(rs) >= MIN_CATEGORY]
    ctx = dict(h=h, rows=rows, by_c=by_c, by_cat=by_cat, countries=countries, cats=cats, nice=nice, month=month, date=date)
    for c in countries:
        page_country(ctx, c)
    for k in cats:
        page_category(ctx, k)
    page_hub(ctx)
    return {'countries': {c: len(by_c[c]) for c in countries}, 'cats': cats}


def country_path(h, c):
    return f'{HUB}{h.cslug(c)}/'


def cat_path(k):
    return f'{HUB}{CATS[k][0]}/'


def stats_html(items):
    return '      <ul class="stats">' + ''.join(f'<li class="stat"><b>{v}</b><span>{esc(t)}</span></li>' for v, t in items) + '</ul>'


def table(h, rs, *, country=None, cat=None):
    head = '<th class="num">#</th><th>Company</th><th>Careers page</th>'
    if country:
        head += f'<th class="num">Open jobs in {esc(h.cname(country))}</th><th class="num">New jobs in 30 days, all countries</th><th>Main category</th>'
    else:
        head += '<th class="num">New jobs, 30 days</th><th class="num">New, 7 days</th><th>Main country</th>'
        head += '<th class="num">Share in category</th>' if cat else '<th>Main category</th>'
    tr = ''
    for i, r in enumerate(rs):
        link = f'<a href="{esc(r["url"])}" target="_blank" rel="nofollow noopener">careers page</a> <small>{esc(r["ats"])}</small>'
        cat_lab = esc(h.CAT_LABEL.get(r['top_cat'], '')) if r['top_cat'] else ''
        if country:
            cells = f'<td class="num">{r["countries"][country]:,}</td><td class="num">{r["n30"]:,}</td><td>{cat_lab}</td>'
        else:
            cells = f'<td class="num">{r["n30"]:,}</td><td class="num">{r["n7"]:,}</td><td>{esc(h.cname(r["main"])) if r["main"] else ""}</td>'
            cells += f'<td class="num">{r["cats"].get(cat, 0)}%</td>' if cat else f'<td>{cat_lab}</td>'
        tr += f'<tr><td class="num">{i + 1}</td><td>{esc(r["name"])}</td><td>{link}</td>{cells}</tr>'
    return f'      <div class="tbl-wrap"><table class="tbl"><thead><tr>{head}</tr></thead><tbody>{tr}</tbody></table></div>'


def linklist(items):
    return '      <ul class="linklist">' + ''.join(f'<li><a href="{p}">{esc(t)}</a><span>{n:,}</span></li>' for p, t, n in items) + '</ul>'


def other_countries(ctx, current=None):
    h = ctx['h']
    return linklist([(country_path(h, c), h.cname(c), len(ctx['by_c'][c])) for c in ctx['countries'] if c != current])


def other_cats(ctx, current=None):
    h = ctx['h']
    return linklist([(cat_path(k), h.CAT_LABEL[k], len(ctx['by_cat'][k])) for k in ctx['cats'] if k != current])


def method_note(ctx):
    return (f'<p class="note">From our index of {esc(ctx["nice"])}, which reads the public career sites of more than 72,000 companies on '
            f'{ctx["h"].HIRING["stats"]["systems"]} applicant tracking systems every day. A new job is one our index first saw in the last 30 days. '
            'Companies without a public career site on these systems are not in the list.</p>')


def page_country(ctx, c):
    h = ctx['h']
    rs = sorted(ctx['by_c'][c], key=lambda r: (-r['countries'][c], -r['n30'], r['name'].lower()))
    n = len(rs)
    name, inn = h.cname(c), h.in_country(c)
    path = country_path(h, c)
    jobs = sum(r['countries'][c] for r in rs)
    n7 = sum(1 for r in rs if r['n7'])
    title = f'Companies Hiring in {inn} Right Now: {n:,} Employers ({ctx["month"]})'
    desc = (f'{n:,} companies posted new jobs in {inn} in the last 30 days, {n7:,} of them this week. See who is hiring, '
            f'how many open jobs each has in {name} and open its careers page. Updated weekly.')
    lede = (f'<strong>{n:,}</strong> companies posted new jobs in the last 30 days and have open jobs in {esc(inn)}, '
            f'<strong>{jobs:,}</strong> open jobs in all. Here are the {min(n, SHOW)} with the most open jobs in {esc(name)}, with a link to each careers page.')
    top_cats = {}
    for r in rs:
        if r['top_cat']:
            top_cats[r['top_cat']] = top_cats.get(r['top_cat'], 0) + 1
    cat_links = {k: cat_path(k) for k in ctx['cats']}
    feed = (f' Need the jobs themselves? <a href="/tools/job-postings-data/{h.cslug(c)}/">Job postings data for {esc(name)}</a> has a free sample and a daily feed.'
            if c in h.JOBS.get('pages', []) else '')
    top5 = ', '.join(esc(r['name']) for r in rs[:5])
    faq = [
        (f'Which companies are hiring in {inn} right now?',
         f'<p>In the last 30 days {n:,} companies with open jobs in {esc(inn)} posted new jobs on their career sites. The ones with the most open jobs in {esc(name)} are {top5}. The table above lists the top {min(n, SHOW)}.</p>'),
        ('How do I apply to these companies?',
         '<p>Open the careers page in the table and apply there. We do not take applications or pass on CVs; the links go straight to the employer\'s own career site.</p>'),
        ('How is the list made?',
         f'<p>Our index reads the public career sites of more than 72,000 companies every day. A company is on this page when it has open jobs located in {esc(name)} and at least one job that first appeared in the last 30 days. The page is rebuilt every week.</p>'),
        (f'Can I download every company hiring in {name}?',
         f'<p>Yes. The <a href="{h.OFFER["page"]}">company hiring list</a> has all {h.HIRING["stats"]["companies"]:,} companies with open jobs, with jobs per country, new jobs in 7 and 30 days, categories and recent job titles, as one CSV for ${h.OFFER["price"]}. Filter the <code>countries</code> column for {esc(c)}.</p>'),
    ]
    body = '\n'.join([
        h.section('at a glance', f'Hiring in {name} in numbers', stats_html([
            (f'{n:,}', 'companies with new jobs in 30 days'), (f'{n7:,}', 'of them posted in the last 7 days'),
            (f'{jobs:,}', f'open jobs in {name}'), (h.HIRING['stats']['systems'], 'applicant tracking systems read daily')]), hid='numbers'),
        h.section('who is hiring', f'Top {min(n, SHOW)} companies hiring in {name}', table(h, rs[:SHOW], country=c) + '\n      ' + method_note(ctx), hid='companies'),
        h.hiring_block(None, 'companies-hiring'),
        h.section('what they hire for', f'What companies in {name} hire for',
                  h.share_bars(top_cats, h.CAT_LABEL, n, n=12, links=cat_links) +
                  f'\n      <p class="note">Companies by the category with most of their open jobs.{feed}</p>', hid='categories'),
        h.section('questions', 'Frequently asked questions', h.faq_block(faq), hid='faq'),
        h.section('more countries', 'Companies hiring in other countries', other_countries(ctx, c), hid='countries'),
    ])
    h.layout(path=path, title=title, desc=desc, tab=f'hiring-{c.lower()}', kicker=f'// companies hiring · updated {ctx["nice"]}',
             h1=f'Companies hiring in {inn}', lede=lede, body=body, campaign='companies-hiring', ld=[h.faq_ld(faq)],
             trail=[('deriverge', '/'), ('Tools', '/tools/'), ('Companies hiring', HUB), (name, path)])


def page_category(ctx, k):
    h = ctx['h']
    slug, words, noun = CATS[k]
    rs = sorted(ctx['by_cat'][k], key=lambda r: (-(r['n30'] * r['cats'][k]), -r['open'], r['name'].lower()))
    n = len(rs)
    path = cat_path(k)
    n7 = sum(1 for r in rs if r['n7'])
    est = round(sum(r['n30'] * r['cats'][k] / 100 for r in rs))
    title = f'Companies Hiring {words} Right Now: {n:,} Employers ({ctx["month"]})'
    desc = (f'{n:,} companies posted new jobs in the last 30 days and hire {noun}: see who is hiring, how many new jobs each posted '
            'and open its careers page. Updated weekly.')
    lede = (f'<strong>{n:,}</strong> companies posted new jobs in the last 30 days and have at least one in ten of their open jobs in '
            f'{esc(h.CAT_LABEL[k].lower())}. Here are the {min(n, SHOW)} that hire the most {esc(noun)}, with a link to each careers page.')
    cc = {}
    for r in rs:
        if r['main']:
            cc[r['main']] = cc.get(r['main'], 0) + 1
    names = {c: h.cname(c) for c in cc}
    links = {c: country_path(h, c) for c in ctx['countries']}
    top5 = ', '.join(esc(r['name']) for r in rs[:5])
    faq = [
        (f'Which companies are hiring {noun} right now?',
         f'<p>In the last 30 days {n:,} companies that hire {esc(noun)} posted new jobs on their career sites, about {est:,} new jobs in this category. The busiest are {top5}.</p>'),
        ('How do I apply to these companies?',
         '<p>Open the careers page in the table and apply there. We do not take applications; the links go straight to the employer\'s own career site.</p>'),
        ('How is the list made?',
         f'<p>Our index reads the public career sites of more than 72,000 companies every day and sorts every job into one of 21 categories by its title. A company is on this page when at least 10% of its open jobs are in {esc(h.CAT_LABEL[k].lower())} and it posted at least one new job in the last 30 days. Companies are ranked by their new jobs times that share.</p>'),
        ('Can I download the full list?',
         f'<p>Yes. The <a href="{h.OFFER["page"]}">company hiring list</a> has all {h.HIRING["stats"]["companies"]:,} companies with open jobs, with the <code>top_job_categories</code> column to filter by, as one CSV for ${h.OFFER["price"]}.</p>'),
    ]
    body = '\n'.join([
        h.section('at a glance', 'In numbers', stats_html([
            (f'{n:,}', 'companies with new jobs in 30 days'), (f'{n7:,}', 'of them posted in the last 7 days'),
            (f'{est:,}', 'new jobs in this category, estimated'), (f'{len(cc):,}', 'countries')]), hid='numbers'),
        h.section('who is hiring', f'Top {min(n, SHOW)} companies hiring {noun}', table(h, rs[:SHOW], cat=k) + '\n      ' + method_note(ctx), hid='companies'),
        h.hiring_block(None, 'companies-hiring'),
        h.section('where', 'Where these companies hire', h.share_bars(cc, names, n, n=12, links=links) +
                  '\n      <p class="note">Companies by the country with most of their open jobs.</p>', hid='where'),
        h.section('questions', 'Frequently asked questions', h.faq_block(faq), hid='faq'),
        h.section('more categories', 'Companies hiring in other fields', other_cats(ctx, k), hid='categories'),
    ])
    h.layout(path=path, title=title, desc=desc, tab=f'hiring-{slug}', kicker=f'// companies hiring · updated {ctx["nice"]}',
             h1=f'Companies hiring {noun}', lede=lede, body=body, campaign='companies-hiring', ld=[h.faq_ld(faq)],
             trail=[('deriverge', '/'), ('Tools', '/tools/'), ('Companies hiring', HUB), (h.CAT_LABEL[k], path)])


def page_hub(ctx):
    h = ctx['h']
    rows = ctx['rows']
    n = len(rows)
    n7 = sum(1 for r in rows if r['n7'])
    new = sum(r['n30'] for r in rows)
    title = f'Companies Hiring Right Now: {n:,} Employers by Country and Field ({ctx["month"]})'
    desc = (f'{n:,} companies posted {new:,} new jobs in the last 30 days. Browse who is hiring by country and by field, '
            'with links to every careers page. Updated weekly.')
    lede = (f'<strong>{n:,}</strong> companies posted <strong>{new:,}</strong> new jobs on their career sites in the last 30 days. '
            'Pick a country or a field to see who is hiring there, or start with the busiest employers below.')
    faq = [
        ('Which companies are hiring the most right now?',
         f'<p>In the last 30 days the most new jobs came from {", ".join(esc(r["name"]) for r in rows[:5])}. The table above lists the top 50.</p>'),
        ('How is the list made?',
         f'<p>Our index reads the public career sites of more than 72,000 companies on {h.HIRING["stats"]["systems"]} applicant tracking systems every day. A company counts as hiring when at least one of its jobs first appeared in the last 30 days.</p>'),
        ('Can I download the whole list?',
         f'<p>Yes, as the <a href="{h.OFFER["page"]}">company hiring list</a>: one CSV with every company that has open jobs, ${h.OFFER["price"]} one-off, with a free 50-row sample.</p>'),
    ]
    body = '\n'.join([
        h.section('at a glance', 'Hiring in numbers', stats_html([
            (f'{n:,}', 'companies with new jobs in 30 days'), (f'{n7:,}', 'of them posted in the last 7 days'),
            (f'{new:,}', 'new jobs in 30 days'), (f'{len(ctx["countries"])}', 'country pages')]), hid='numbers'),
        h.section('by country', 'Companies hiring by country', other_countries(ctx), hid='countries'),
        h.section('by field', 'Companies hiring by field', other_cats(ctx), hid='categories'),
        h.hiring_block(None, 'companies-hiring'),
        h.section('busiest', 'The 50 companies posting the most new jobs', table(h, rows[:50]) + '\n      ' + method_note(ctx), hid='companies'),
        h.section('questions', 'Frequently asked questions', h.faq_block(faq), hid='faq'),
    ])
    h.layout(path=HUB, title=title, desc=desc, tab='companies-hiring', kicker=f'// companies hiring · updated {ctx["nice"]}',
             h1='Companies hiring right now', lede=lede, body=body, campaign='companies-hiring', ld=[h.faq_ld(faq)],
             trail=[('deriverge', '/'), ('Tools', '/tools/'), ('Companies hiring', HUB)])
