"""Career site job APIs on Apify compared: /tools/job-board-api/compare/.

Prices and user counts are read live from the public Apify API (api.apify.com/v2/acts/<user>~<name>) at build time,
so the page never shows a stale price. Coverage and refresh are what each publisher states on its own Store page
(COVERAGE below, checked on the date in CHECKED); they are labelled as such on the page.

Imported by build.py (weekly rebuild). Can also run alone, without the job index:
    python3 tools/_build/build.py --only-compare
"""
import html
import json
import time
import urllib.request

esc = html.escape
CHECKED = '18 December 2026'
OURS = 'deriverge~career-site-jobs-search'

# Actors that search jobs from company career sites (applicant tracking systems), not job boards such as LinkedIn.
# Coverage and refresh in the publisher's own words, shortened. Keep the list to actors with public pricing.
COVERAGE = {
    'deriverge~career-site-jobs-search': ('1,400,000+ jobs from 72,000+ career sites on 20 systems', 'daily index'),
    'fantastic-jobs~career-site-job-listing-api': ('275,000+ career sites on 58 systems, AI fields, LinkedIn company data', 'hourly'),
    'fantastic-jobs~career-site-job-listing-feed': ('the same sources as the API above, as a feed of all active jobs', 'hourly'),
    'jobo.world~ats-jobs-api': ('7,000,000+ jobs on 200+ systems', 'live'),
    'hirebase~job-search': ('6,500,000+ jobs on 120+ systems, plus LinkedIn', 'live'),
    'factpipe~ats-jobs-feed': ('450,000+ jobs from 16,000+ companies on 10 systems', 'not stated'),
    'yugenox~ats-jobs-search': ('12,000+ career sites on Greenhouse, Lever and Ashby', 'live'),
    'pumpkinapi~ats-jobs-scraper': ('15,000+ boards on Greenhouse, Lever, Ashby and Workday', 'live'),
    'jtpalms~ats-jobs-index': ('21,000+ career sites on 10 systems', 'not stated'),
    'cleanrowdata~fresh-jobs-index': ('1,170,000 jobs from 17,000+ career sites on 9 systems', 'hourly, Workday daily'),
}
PER_JOB = ('apify-default-dataset-item', 'job', 'job-result', 'job-scraped', 'result', 'item')
PER_RUN = ('apify-actor-start', 'run-with-results', 'actor-start')
MONTH_JOBS, MONTH_RUNS = 100_000, 30


def _get(slug):
    for attempt in range(6):
        try:
            with urllib.request.urlopen(f'https://api.apify.com/v2/acts/{slug}', timeout=60) as r:
                return json.load(r)['data']
        except Exception as ex:  # the API sometimes drops a request
            if attempt == 5:
                print(f'  compare: {slug} not readable ({ex!r}), left out', flush=True)
                return None
            time.sleep(2 * (attempt + 1))


def _price(e):
    tier = (e.get('eventTieredPricingUsd') or {}).get('FREE') or {}
    return tier.get('tieredEventPriceUsd', e.get('eventPriceUsd'))


def read(slug, now_iso):
    d = _get(slug)
    if not d or not d.get('isPublic') or d.get('isDeprecated'):
        return None
    pis = [p for p in (d.get('pricingInfos') or []) if (p.get('startedAt') or '') <= now_iso] or (d.get('pricingInfos') or [])
    events = ((pis[-1].get('pricingPerEvent') or {}).get('actorChargeEvents') or {}) if pis else {}
    job = run = 0.0
    extra = []
    for k, e in events.items():
        p = _price(e) or 0
        if k in PER_JOB or e.get('isPrimaryEvent') and k not in PER_RUN:
            job += p
        elif k in PER_RUN:
            run += p
        elif p:
            extra.append(f"${p:g} per {e.get('eventTitle') or k}".replace('per per', 'per'))
    if not job:
        return None
    s = d.get('stats') or {}
    user, name = slug.split('~')
    return {'slug': slug, 'url': f'https://apify.com/{user}/{name}', 'title': (d.get('title') or name).replace(' \u2014 ', ': ').replace(' \u2013 ', ': ').replace('\u2014', '-').replace('\u2013', '-'), 'user': user,
            'job': job, 'run': run, 'extra': extra, 'users30': s.get('totalUsers30Days') or 0,
            'month': job * MONTH_JOBS + run * MONTH_RUNS, 'cov': COVERAGE[slug][0], 'fresh': COVERAGE[slug][1]}


def money(x):
    if not x:
        return '$0'
    return f'${x:,.2f}' if x >= 0.01 else '$' + f'{x:.4f}'.rstrip('0').rstrip('.')


def build(h, our_href):
    """h: helpers from build.py (layout, section, faq_block, faq_ld, SITE). our_href: affiliate link to our actor."""
    import datetime as dt
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat()
    rows = [r for r in (read(s, now_iso) for s in COVERAGE) if r]
    rows.sort(key=lambda r: r['month'])
    ours = next((r for r in rows if r['slug'] == OURS), None)
    if not ours:
        print('  compare: our actor missing, page skipped')
        return
    cheapest = rows[0]
    pricier = [r for r in rows if r['month'] > ours['month']]
    path, camp = '/tools/job-board-api/compare/', 'job-api-compare'
    title = 'Career Site Job APIs Compared: Price per 1,000 Jobs'
    desc = (f'{len(rows)} Apify actors that return jobs from company career sites (Greenhouse, Lever, Workday, Ashby and more) '
            f'compared on price per 1,000 jobs, monthly cost, coverage and refresh. Prices read live from Apify Store.')

    def name_cell(r):
        mark = ' <span class="tag">ours</span>' if r is ours else ''
        rel = 'noopener sponsored' if r is ours else 'nofollow noopener'
        href = our_href if r is ours else r['url']
        return (f'<a href="{esc(href)}" target="_blank" rel="{rel}">{esc(r["title"])}</a>{mark}'
                f'<br><span class="hint">{esc(r["user"])}</span>')

    body_rows = ''.join(
        f'<tr{" class=hl" if r is ours else ""}><td>{name_cell(r)}</td><td class="num">{money(r["job"] * 1000)}</td>'
        f'<td class="num">{money(r["run"]) if r["run"] else "none"}{"<br><span class=hint>" + esc(", ".join(r["extra"])) + "</span>" if r["extra"] else ""}</td>'
        f'<td class="num"><b>{money(r["month"])}</b></td>'
        f'<td>{esc(r["cov"])}</td><td>{esc(r["fresh"])}</td></tr>' for r in rows)
    table = (f'<div class="tbl-wrap"><table class="tbl tbl--cmp"><thead><tr><th>Actor</th><th>Per 1,000 jobs</th><th>Per run</th>'
             f'<th>{MONTH_JOBS:,} jobs a month</th><th>Coverage, as the publisher states it</th><th>Refresh</th></tr></thead>'
             f'<tbody>{body_rows}</tbody></table></div>'
             f'<p class="note">Prices on the Apify Free plan, read from the public Apify API when this page was built ({h.fmt_date(dt.date.today().isoformat())}). '
             f'Some actors are cheaper on paid Apify plans. The monthly column is {MONTH_JOBS:,} jobs in {MONTH_RUNS} runs, one a day, plus '
             f'per run fees; charges listed under "per run" that depend on your input, such as boards checked, are not in it. Coverage and refresh '
             f'are each publisher\'s own words from its Store page, checked on {CHECKED}. We publish one of these actors (marked "ours").</p>')

    faq = [
        ('What is the cheapest career site job API on Apify?',
         f'Of the {len(rows)} actors on this page, {esc(cheapest["title"])} by {esc(cheapest["user"])} costs the least for {MONTH_JOBS:,} jobs a month: '
         f'{money(cheapest["month"])}. The table is sorted by that cost and the prices are read live from Apify.'),
        ('How much does ATS Jobs API cost?',
         f'{money(ours["job"] * 1000)} per 1,000 jobs on the Apify Free plan, with no fee per run, so {MONTH_JOBS:,} jobs a month cost {money(ours["month"])}. '
         'You pay only for jobs returned, and Apify\'s free plan includes $5 of monthly credit, about '
         f'{int(5 / ours["job"]):,} jobs.'),
        ('Which API should I pick if I need jobs within the hour?',
         'One that refreshes hourly or reads the career sites live when you run it. ATS Jobs API searches an index built once a day, so a job '
         'posted this morning appears tomorrow. For daily or weekly pulls that does not matter, and you save the difference in price.'),
        ('Do these APIs return job boards such as LinkedIn or Indeed?',
         'Most of them return jobs straight from employers\' career sites, where the apply link goes to the employer. Hirebase also adds LinkedIn '
         'postings. For LinkedIn or Indeed you need a different actor.'),
    ]
    blocks = [
        h.section('compare', 'Career site job APIs compared', table, hid='compare'),
        h.section('when us', 'When ATS Jobs API is the better choice', f'''      <div class="prose"><ul>
        <li><strong>Price.</strong> {money(ours["job"] * 1000)} per 1,000 jobs and no fee per run{(", less than all " + str(len(rows) - 1) + " other actors here for the same volume") if len(pricier) == len(rows) - 1 else (f", less than {len(pricier)} of the {len(rows) - 1} other actors here for the same volume" if pricier else "")}.</li>
        <li><strong>Many systems in one call.</strong> 21 applicant tracking systems, including Workday, iCIMS, SmartRecruiters, BambooHR, Personio and Teamtailor, not only Greenhouse, Lever and Ashby.</li>
        <li><strong>Filters that cut the bill.</strong> Country, city, company, category, seniority, salary, skills, visa sponsorship and work arrangement are applied before you are charged, so you pay only for the jobs you keep.</li>
        <li><strong>Schedules that return only what changed.</strong> New jobs since the last run, and optionally the jobs that closed, so a daily schedule does not pay for the same job twice.</li>
      </ul></div>''', hid='when-us'),
        h.section('when them', 'When another actor fits better', '''      <div class="prose"><ul>
        <li><strong>You need jobs within the hour.</strong> Pick an actor that refreshes hourly or reads the sites live.</li>
        <li><strong>You need the widest coverage.</strong> Several actors here state more career sites than our 76,000.</li>
        <li><strong>You need company data with each job</strong>, such as LinkedIn size and industry: Fantastic.jobs attaches it.</li>
        <li><strong>You need LinkedIn postings too</strong>: Hirebase adds them to career site jobs.</li>
      </ul></div>''', hid='when-them'),
        h.cta(campaign=camp, slug='career-site-jobs-search', name='ATS Jobs API',
              points=['2.0 million open jobs from 76,000+ company career sites on 21 systems',
                      'Filters by title, country, company, seniority, salary, skills, remote and visa sponsorship',
                      'New jobs only on a schedule, closed jobs on request, API and CSV, Excel or JSON export'],
              unit='jobs', kicker='// try it'),
        h.section('faq', 'Questions', h.faq_block(faq), hid='faq'),
        h.section('more', 'More on job data', '''      <ul class="linklist">
        <li><a href="/tools/job-board-api/">Free public APIs of Greenhouse, Lever, Ashby and other systems</a><span>call them yourself</span></li>
        <li><a href="/tools/companies-using-ats/">Which companies use which ATS</a><span>67,000+ employers, free download</span></li>
        <li><a href="/tools/job-data-feed/">Daily job data feed for job boards</a><span>XML and JSON, from $29 a month</span></li>
        <li><a href="/tools/job-data-feed/alternatives/">Job data providers compared</a><span>Fantastic.jobs, TheirStack, Coresignal and more</span></li>
      </ul>''', hid='more-job-data'),
    ]
    ld = [{'@context': 'https://schema.org', '@type': 'WebPage', 'name': title, 'url': h.SITE + path, 'description': desc},
          h.faq_ld(faq)]
    h.layout(path=path, title=title, desc=desc, tab='compare', kicker='// job board api · comparison',
             h1='Career site job APIs, compared',
             lede=(f'Price per 1,000 jobs, the monthly bill for {MONTH_JOBS:,} jobs, coverage and refresh of {len(rows)} Apify actors that return '
                   'jobs from company career sites. Prices are read live from Apify Store each time this page is built.'),
             body='\n'.join(blocks), campaign=camp, ld=ld,
             trail=[('deriverge', '/'), ('Tools', '/tools/'), ('Job board APIs', '/tools/job-board-api/'), ('Compared', path)])
    return path
