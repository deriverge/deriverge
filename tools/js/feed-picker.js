/* Feed picker on /tools/job-data-feed/: where (remote or one country) and what (all jobs or one job category).
   The numbers are in the page itself (#fp-data, written by tools/_build/build.py), the plan follows new jobs a day. */
(function () {
  'use strict';
  var src = document.getElementById('fp-data'), box = document.getElementById('feed-picker');
  if (!src || !box) return;
  var D;
  try { D = JSON.parse(src.textContent); } catch (e) { return; }
  var where = document.getElementById('fp-where'), what = document.getElementById('fp-what'), out = document.getElementById('fp-out');
  var go = document.getElementById('fp-go'), more = document.getElementById('fp-data-link');

  function num(n) { return n.toLocaleString('en-US'); }
  function planOf(perDay) { return perDay <= 100 ? 'starter' : perDay <= 2000 ? 'growth' : 'scale'; }
  function opt(sel, value, text) { var o = document.createElement('option'); o.value = value; o.textContent = text; sel.appendChild(o); }

  D.where.forEach(function (w, i) { opt(where, String(i), w.n + ' (' + num(w.j) + ' open jobs)'); });

  function fillWhat() {
    var w = D.where[+where.value], keep = what.value;
    what.textContent = '';
    opt(what, '', 'All jobs');
    Object.keys(w.c).forEach(function (c) { opt(what, c, D.cats[c][0] + ' (' + num(w.c[c][0]) + ')'); });
    what.value = keep && w.c[keep] ? keep : '';
  }

  function show() {
    var w = D.where[+where.value], c = what.value;
    var jobs = c ? w.c[c][0] : w.j, perDay = c ? w.c[c][1] : w.d;
    var plan = planOf(perDay), price = D.prices[plan];
    var title = c ? (w.in ? D.cats[c][0] + ' jobs in ' + w.in : 'Remote ' + D.cats[c][1] + ' jobs') : (w.in ? 'All open jobs in ' + w.in : 'Remote jobs worldwide');
    var first = Math.min(jobs, plan === 'starter' ? 5000 : 20000);
    var byHand = plan === 'scale' || perDay > 2000;
    var online = !!D.billing && !byHand && (!c || D.catLive);

    out.textContent = '';
    var strong = document.createElement('strong');
    strong.textContent = title;
    out.appendChild(strong);
    out.appendChild(document.createTextNode(': ' + num(jobs) + ' open jobs, about ' + num(perDay) + ' new a day. ' + price[0] + ' plan, $' + price[1] +
      ' a month after a free two-week trial. On the first day you get ' + (first >= jobs ? 'every open job' : 'the ' + num(first) + ' newest open jobs') +
      ', then the jobs added and closed each day.' + (online ? '' : ' We set this feed up by hand, within one working day of your message.')));

    if (online) {
      go.textContent = 'Start the free trial';
      go.href = D.billing + '/checkout?feed=' + encodeURIComponent(c ? w.k + ':' + c : w.k);
      go.rel = 'nofollow';
    } else {
      go.textContent = 'Ask for this feed';
      go.href = 'mailto:info@deriverge.com?subject=' + encodeURIComponent('Job data feed: ' + title) + '&body=' +
        encodeURIComponent('Feed: ' + title + '\nCompany:\nWhat the data is for:\nFormat (XML for job board software, JSON Lines or CSV):\n');
      go.removeAttribute('rel');
    }
    more.href = '/tools/job-postings-data/' + w.s + '/' + (c ? '#h-by-category' : '');
  }

  where.addEventListener('change', function () { fillWhat(); show(); });
  what.addEventListener('change', show);
  fillWhat();
  show();
  box.hidden = false;
})();
