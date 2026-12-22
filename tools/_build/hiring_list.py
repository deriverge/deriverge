"""Company hiring list: one row per company with open jobs in the index, with its hiring signals.

Input: the work folder of the weekly rebuild after ats-aggregate.mjs ran (ats-agg.json and hiring.json).
Output, in that folder:
  hiring-list.csv.gz  the paid list, every company with open jobs
  hiring-list.csv     the same, unpacked (for Excel)
and tools/data/hiring-list-sample.csv in the site: 50 rows anyone may download, same columns.

    python3 tools/_build/hiring_list.py <work folder>

No people in it: company name, career site, website, counts and job titles only.
"""
import csv
import gzip
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402  (careers_url, clean_name, CAT_LABEL, ATS, JUNK_NAME)

COLUMNS = ['company', 'ats', 'careers_url', 'website', 'main_country', 'countries', 'open_jobs', 'remote_jobs',
           'new_jobs_7d', 'new_jobs_30d', 'last_new_job', 'top_job_categories', 'seniority_mix', 'recent_job_titles']
SEN = {'intern': 'intern', 'entry': 'entry', 'mid': 'mid', 'senior': 'senior', 'lead': 'lead', 'manager': 'manager',
       'director': 'director', 'executive': 'executive'}


def short_title(t):
    t = re.sub(r'\s+[\u2013\u2014]\s+', ' - ', t).replace('\u2013', '-').replace('\u2014', '-').replace('|', '/')
    t = re.sub(r'\s+', ' ', t).strip()
    return t if len(t) <= 90 else t[:87].rstrip() + '...'


def rows_of(work):
    agg = json.load(open(os.path.join(work, 'ats-agg.json'), encoding='utf-8'))
    hire = json.load(open(os.path.join(work, 'hiring.json'), encoding='utf-8'))
    h = hire['hiring']
    out = []
    for c in agg['companies']:
        a = c['a']
        if a not in build.ATS or not c['jobs']:
            continue
        s = h.get(f'{a}|{c["k"]}')
        if not s:
            continue
        name = build.clean_name(a, c['name'], c['k'])
        if build.JUNK_NAME.match(name):
            continue
        site = c.get('site') or ''
        if site and not site.startswith(('http://', 'https://')):
            site = ''
        total = sum(n for _, n in s['cat']) or 1
        cats = '; '.join(f'{build.CAT_LABEL.get(k, k.capitalize())} {round(100 * n / c["jobs"])}%'
                         for k, n in s['cat'] if k != 'other' and n * 10 >= total)
        sen = '; '.join(f'{SEN.get(k, k)} {round(100 * n / c["jobs"])}%' for k, n in s['sen'])
        out.append({
            'company': name, 'ats': build.ATS[a]['name'], 'careers_url': build.careers_url(a, c['k']), 'website': site,
            'main_country': c['country'] or '', 'countries': '; '.join(f'{k} {v}' for k, v in (c.get('countries') or {}).items()),
            'open_jobs': c['jobs'], 'remote_jobs': c['remote'], 'new_jobs_7d': s['n7'], 'new_jobs_30d': s['n30'],
            'last_new_job': s['last'], 'top_job_categories': cats, 'seniority_mix': sen,
            'recent_job_titles': ' | '.join(short_title(t) for t in s['titles']),
        })
    out.sort(key=lambda r: (-r['new_jobs_30d'], -r['open_jobs'], r['company'].lower()))
    return out, agg['generatedAt'][:10]


def to_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main():
    work = sys.argv[1]
    rows, date = rows_of(work)
    text = to_csv(rows)
    # Excel opens UTF-8 with a BOM correctly; the gzip copy is for scripts.
    open(os.path.join(work, 'hiring-list.csv'), 'w', encoding='utf-8-sig').write(text)
    with gzip.open(os.path.join(work, 'hiring-list.csv.gz'), 'wt', encoding='utf-8') as f:
        f.write(text)
    # Sample: a spread of sizes and systems, not just the 50 biggest hirers.
    pick, seen = [], set()
    for r in rows:
        if r['ats'] not in seen and r['new_jobs_30d'] >= 5:
            seen.add(r['ats'])
            pick.append(r)
    for r in rows[200::400]:
        if len(pick) >= 50:
            break
        if r not in pick:
            pick.append(r)
    open(os.path.join(build.TOOLS, 'data', 'hiring-list-sample.csv'), 'w', encoding='utf-8-sig').write(to_csv(pick[:50]))
    stats = {'date': date, 'companies': len(rows), 'with_new_7d': sum(1 for r in rows if r['new_jobs_7d']),
             'with_new_30d': sum(1 for r in rows if r['new_jobs_30d']), 'with_website': sum(1 for r in rows if r['website']),
             'jobs': sum(r['open_jobs'] for r in rows), 'systems': len({r['ats'] for r in rows})}
    json.dump(stats, open(os.path.join(work, 'hiring-list-stats.json'), 'w'))
    print(json.dumps(stats))


if __name__ == '__main__':
    main()
