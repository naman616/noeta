/* Noeta Advisory — site behaviour (no libraries, works from file:// and any host) */
(function () {
  'use strict';
  var d = document, w = window, body = d.body;
  var ROOT = body.getAttribute('data-root') || '';
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA = '971558763398';

  /* ---------- Page in / out ---------- */
  requestAnimationFrame(function () { body.classList.add('is-ready'); });
  w.addEventListener('pageshow', function (e) { if (e.persisted) { body.classList.remove('is-leaving'); body.classList.add('is-ready'); } });
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || reduce || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank' || a.hasAttribute('download')) return;
    var href = a.getAttribute('href');
    if (!href || href.charAt(0) === '#' || /^(mailto:|tel:|https?:|data:|javascript:)/i.test(href)) return;
    if (href.split('#')[0] === '' ) return;
    e.preventDefault();
    body.classList.add('is-leaving');
    setTimeout(function () { w.location.href = a.href; }, 200);
  });

  /* ---------- Header ---------- */
  var header = d.querySelector('.site-header');
  function setHdr() { if (header) d.documentElement.style.setProperty('--hdr', header.getBoundingClientRect().height + 'px'); }
  var waBtn = d.querySelector('.wa-float'), topBtn = d.querySelector('.to-top');
  function onScroll() {
    var y = w.scrollY || w.pageYOffset;
    if (header) header.classList.toggle('is-scrolled', y > 8);
    if (waBtn) waBtn.classList.toggle('show', y > 240 || d.documentElement.scrollHeight < w.innerHeight * 1.6);
    if (topBtn) topBtn.classList.toggle('show', y > 1200);
    setHdr();
  }
  w.addEventListener('scroll', onScroll, { passive: true });
  w.addEventListener('resize', setHdr);
  onScroll();
  if (topBtn) topBtn.addEventListener('click', function () { w.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* Mega menu */
  d.querySelectorAll('[data-mega]').forEach(function (li) {
    var btn = li.querySelector('button'), t;
    function open() { clearTimeout(t); setHdr(); li.classList.add('is-open'); btn.setAttribute('aria-expanded', 'true'); }
    function close() { li.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function () { li.classList.contains('is-open') ? close() : open(); });
    li.addEventListener('mouseenter', open);
    li.addEventListener('mouseleave', function () { t = setTimeout(close, 160); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    d.addEventListener('click', function (e) { if (!li.contains(e.target)) close(); });
  });

  /* Mobile menu */
  var burger = d.querySelector('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = !body.classList.contains('menu-open');
    setHdr();
    body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    body.style.overflow = open ? 'hidden' : '';
  });

  /* ---------- Reveal on scroll ---------- */
  d.querySelectorAll('.stagger').forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (c, i) { c.style.transitionDelay = (i * 0.08) + 's'; });
  });
  d.querySelectorAll('.list-anim').forEach(function (g) {
    g.querySelectorAll('.lrow').forEach(function (c, i) { c.style.transitionDelay = (i * 0.05) + 's'; });
  });
  var sixStyle = d.createElement('style'); var css = '';
  for (var i = 1; i <= 8; i++) css += '.six li:nth-child(' + i + ') .w::after{transition-delay:' + (0.3 + i * 0.22).toFixed(2) + 's}';
  sixStyle.textContent = css; d.head.appendChild(sixStyle);

  var targets = '.cta-card,.arch-wrap,.rv,.dbl,.stagger,.u2,.steps,.six,.list-anim,.reveal-group,[data-count],.ledger-card,.h-line';
  function reveal(el) {
    el.classList.add('is-in');
    if (el.hasAttribute('data-count')) countUp(el);
    if (el.classList.contains('ledger-card')) playLedger(el);
  }
  if ('IntersectionObserver' in w && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { reveal(en.target); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    d.querySelectorAll(targets).forEach(function (el) { io.observe(el); });
  } else {
    d.querySelectorAll(targets).forEach(reveal);
  }

  function countUp(el) {
    var end = parseFloat(el.getAttribute('data-count')), suf = el.getAttribute('data-suffix') || '';
    if (reduce) { el.textContent = end + suf; return; }
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(end * e) + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  function playLedger(card) {
    var rows = card.querySelectorAll('.lc-row'), total = card.querySelector('.lc-total');
    if (reduce) { rows.forEach(function (r) { r.classList.add('on'); }); if (total) { total.classList.add('on'); total.querySelector('.dbl').classList.add('is-in'); } return; }
    rows.forEach(function (r, i) { setTimeout(function () { r.classList.add('on'); }, 350 + i * 420); });
    setTimeout(function () { if (total) { total.classList.add('on'); var db = total.querySelector('.dbl'); setTimeout(function () { db.classList.add('is-in'); }, 150); } }, 350 + rows.length * 420 + 120);
  }

  /* ---------- Tabs ---------- */
  d.querySelectorAll('[role="tablist"]').forEach(function (list) {
    var tabs = list.querySelectorAll('[role="tab"]');
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        tabs.forEach(function (t) {
          var on = t === tab; t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1;
          var p = d.getElementById(t.getAttribute('aria-controls'));
          if (p) { p.hidden = !on; if (on) { p.classList.remove('is-in'); void p.offsetWidth; p.classList.add('is-in'); } }
        });
      });
      tab.addEventListener('keydown', function (e) {
        var idx = Array.prototype.indexOf.call(tabs, tab), n = null;
        if (e.key === 'ArrowRight') n = tabs[(idx + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(idx - 1 + tabs.length) % tabs.length];
        if (n) { n.focus(); n.click(); }
      });
    });
  });

  /* ---------- Deadlines ---------- */
  var DL = (w.NOETA_DEADLINES || []).slice().sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; });
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var MONTHS_L = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function parse(s) { var p = s.split('-'); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function today() { var n = new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate()); }
  function daysTo(s) { return Math.round((parse(s) - today()) / 864e5); }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(s) { var t = parse(s); return t.getDate() + ' ' + MONTHS_L[t.getMonth()] + ' ' + t.getFullYear(); }
  var SVC = w.NOETA_SERVICES || {};

  function itemHTML(x, opts) {
    var t = parse(x.date), left = daysTo(x.date);
    var dleft = left < 0 ? 'Passed' : left === 0 ? 'Today' : left === 1 ? 'Tomorrow' : left + ' days';
    var soon = left >= 0 && left <= 14;
    var svc = SVC[x.service];
    var acts = '';
    if (!opts.compact) {
      acts = '<div class="dl-actions">' +
        (svc ? '<a href="' + ROOT + 'services/' + x.service + '.html">' + esc(svc) + ' service</a>' : '') +
        (x.insight && (!x.insight_date || daysTo(x.insight_date) <= 0) ? '<a href="' + ROOT + x.insight + '">Read our note</a>' : '') +
        '<button type="button" data-ics="' + DL.indexOf(x) + '">Add to calendar</button>' +
        '<a href="https://wa.me/' + WA + '?text=' + encodeURIComponent('Hello Noeta Advisory, I have a question about: ' + x.title + ' (' + fmt(x.date) + ')') + '" target="_blank" rel="noopener">Ask us</a>' +
        '</div>';
    }
    return '<li class="dl-item' + (left < 0 ? ' dl-past' : '') + '" data-area="' + esc(x.area) + '">' +
      '<div class="dl-date"><span class="d">' + t.getDate() + '</span><span class="m">' + MONTHS[t.getMonth()] + ' ' + t.getFullYear() + '</span></div>' +
      '<div class="dl-what">' + (opts.compact && svc ? '<a href="' + ROOT + 'services/' + x.service + '.html" style="color:inherit;text-decoration:none">' + esc(x.title) + '</a>' : esc(x.title)) +
      '<small>' + esc(x.who) + (x.note && !opts.compact ? ' · ' + esc(x.note) : '') + '</small>' + acts + '</div>' +
      '<div class="dl-meta"><span class="dl-chip">' + esc(x.area) + '</span><span class="dl-days' + (soon ? ' soon' : '') + '">' + dleft + '</span></div></li>';
  }

  d.querySelectorAll('[data-deadlines]').forEach(function (box) {
    var limit = parseInt(box.getAttribute('data-limit') || '0', 10);
    var area = box.getAttribute('data-area');
    var compact = box.hasAttribute('data-compact');
    var list = DL.filter(function (x) { return daysTo(x.date) >= 0 && (!area || x.area === area || x.service === area); });
    if (limit) list = list.slice(0, limit);
    if (!list.length) { box.innerHTML = '<li class="dl-item"><div></div><div class="dl-what">No upcoming dates in this list. <a href="' + ROOT + 'deadlines.html">See the full calendar</a>.</div></li>'; return; }
    box.innerHTML = list.map(function (x) { return itemHTML(x, { compact: compact }); }).join('');
  });

  var full = d.querySelector('[data-calendar]');
  if (full) {
    var state = { area: 'All', past: false };
    var areas = ['All'];
    DL.forEach(function (x) { if (areas.indexOf(x.area) < 0) areas.push(x.area); });
    var fbox = d.querySelector('[data-filters]');
    fbox.innerHTML = areas.map(function (a) { return '<button class="chip" type="button" aria-pressed="' + (a === 'All') + '" data-a="' + esc(a) + '">' + esc(a) + '</button>'; }).join('') +
      '<button class="chip" type="button" aria-pressed="false" data-past>Show past dates</button>';
    function render() {
      var rows = DL.filter(function (x) { return (state.area === 'All' || x.area === state.area) && (state.past || daysTo(x.date) >= 0); });
      var html = '', cur = '';
      rows.forEach(function (x) {
        var t = parse(x.date), key = t.getFullYear() + '-' + t.getMonth();
        if (key !== cur) {
          if (cur) html += '</ul>';
          cur = key;
          html += '<div class="month-head"><h3>' + MONTHS_L[t.getMonth()] + ' ' + t.getFullYear() + '</h3><span>' + rows.filter(function (y) { var u = parse(y.date); return u.getFullYear() === t.getFullYear() && u.getMonth() === t.getMonth(); }).length + ' dates</span></div><ul class="dl-list">';
        }
        html += itemHTML(x, {});
      });
      if (cur) html += '</ul>';
      full.innerHTML = html || '<p class="muted">No dates match this filter.</p>';
    }
    fbox.addEventListener('click', function (e) {
      var b = e.target.closest('.chip'); if (!b) return;
      if (b.hasAttribute('data-past')) { state.past = !state.past; b.setAttribute('aria-pressed', state.past); }
      else { state.area = b.getAttribute('data-a'); fbox.querySelectorAll('[data-a]').forEach(function (c) { c.setAttribute('aria-pressed', c === b); }); }
      render();
    });
    render();
  }

  /* Countdown: data-countdown="YYYY-MM-DD" or "next" */
  d.querySelectorAll('[data-countdown]').forEach(function (el) {
    var v = el.getAttribute('data-countdown'), target, label = el.querySelector('[data-cd-label]');
    if (v === 'next') {
      var n = DL.filter(function (x) { return daysTo(x.date) >= 0; })[0];
      if (!n) { el.style.display = 'none'; return; }
      v = n.date; if (label) label.innerHTML = esc(n.title) + ' · <strong>' + fmt(n.date) + '</strong>';
    }
    target = parse(v);
    function tick() {
      var ms = Math.max(0, target - new Date());
      var dd = Math.floor(ms / 864e5), hh = Math.floor(ms / 36e5) % 24, mm = Math.floor(ms / 6e4) % 60;
      var o = el.querySelectorAll('b');
      if (o[0]) o[0].textContent = dd; if (o[1]) o[1].textContent = ('0' + hh).slice(-2); if (o[2]) o[2].textContent = ('0' + mm).slice(-2);
    }
    tick(); setInterval(tick, 30000);
  });
  d.querySelectorAll('[data-daysto]').forEach(function (el) {
    var n = daysTo(el.getAttribute('data-daysto'));
    el.textContent = n < 0 ? 'This date has passed' : n === 0 ? 'Today' : n + ' days to go';
  });

  /* Add to calendar (.ics) */
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-ics]'); if (!b) return;
    var x = DL[+b.getAttribute('data-ics')]; if (!x) return;
    var dt = x.date.replace(/-/g, ''), nx = parse(x.date); nx.setDate(nx.getDate() + 1);
    var end = nx.getFullYear() + ('0' + (nx.getMonth() + 1)).slice(-2) + ('0' + nx.getDate()).slice(-2);
    var rem = parse(x.date); rem.setDate(rem.getDate() - 7);
    var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Noeta Advisory//Deadlines//EN', 'BEGIN:VEVENT',
      'UID:' + dt + '-' + DL.indexOf(x) + '@noeta.ae', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z',
      'DTSTART;VALUE=DATE:' + dt, 'DTEND;VALUE=DATE:' + end, 'SUMMARY:' + x.title.replace(/[,;]/g, ' '),
      'DESCRIPTION:' + (x.who + ' - Questions? WhatsApp Noeta Advisory +971 55 876 3398').replace(/[,;]/g, ' '),
      'BEGIN:VALARM', 'TRIGGER:-P7D', 'ACTION:DISPLAY', 'DESCRIPTION:7 days to go', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = d.createElement('a');
    a.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(ics);
    a.download = 'Noeta-deadline-' + x.date + '.ics';
    d.body.appendChild(a); a.click(); a.remove();
  });

  /* ---------- Services filter ---------- */
  var sf = d.querySelector('[data-svc-filter]');
  if (sf) {
    var cards = d.querySelectorAll('[data-svc-card]'), empty = d.querySelector('[data-svc-empty]');
    sf.addEventListener('input', function () {
      var q = sf.value.trim().toLowerCase(), shown = 0;
      cards.forEach(function (c) { var hit = !q || c.getAttribute('data-svc-card').indexOf(q) > -1; c.style.display = hit ? '' : 'none'; if (hit) shown++; });
      if (empty) empty.hidden = shown > 0;
    });
  }

  /* ---------- Contact form (no server: opens email or WhatsApp) ---------- */
  d.querySelectorAll('form[data-enquiry]').forEach(function (f) {
    var params = new URLSearchParams(w.location.search), pre = params.get('service');
    if (pre && f.service) { Array.prototype.forEach.call(f.service.options, function (o) { if (o.value === pre) o.selected = true; }); }
    function val(n) { return f[n] ? f[n].value.trim() : ''; }
    function check() {
      var ok = true;
      ['name', 'email', 'phone', 'message'].forEach(function (n) {
        var fld = f[n] && f[n].closest('.field'); if (!fld) return;
        var v = val(n), bad = !v || (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) || (n === 'phone' && v.replace(/\D/g, '').length < 7);
        fld.classList.toggle('invalid', bad); if (bad) ok = false;
      });
      var c = f.consent; if (c && !c.checked) { ok = false; c.closest('.check').style.color = 'var(--due)'; } else if (c) c.closest('.check').style.color = '';
      if (!ok) { var first = f.querySelector('.invalid input,.invalid textarea'); if (first) first.focus(); }
      return ok;
    }
    function text() {
      return 'Name: ' + val('name') + '\nCompany: ' + (val('company') || '-') + '\nEmail: ' + val('email') + '\nPhone / WhatsApp: ' + val('phone') +
        '\nService of interest: ' + (val('service') || 'Not sure yet') + '\n\n' + val('message');
    }
    function done(how) {
      var ok = f.parentNode.querySelector('.form-ok');
      if (ok) { ok.querySelector('[data-how]').textContent = how; ok.classList.add('show'); ok.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); }
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault(); if (!check()) return;
      var subj = 'Free consultation request: ' + (val('service') || 'General question') + ' (' + val('name') + ')';
      w.location.href = 'mailto:info@noeta.ae?cc=contact@noeta.ae&subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(text());
      done('Your email app should now be open with the message ready. Press send there to reach us.');
    });
    var wb = f.querySelector('[data-send-wa]');
    if (wb) wb.addEventListener('click', function () {
      if (!check()) return;
      w.open('https://wa.me/' + WA + '?text=' + encodeURIComponent('Hello Noeta Advisory, I would like a free consultation.\n\n' + text()), '_blank', 'noopener');
      done('WhatsApp should now be open with your message ready. Press send there to reach us.');
    });
    f.addEventListener('input', function (e) { var fld = e.target.closest('.field'); if (fld) fld.classList.remove('invalid'); });
  });

  /* ---------- Insights: hide notes dated in the future, limit, filter ---------- */
  d.querySelectorAll('[data-pub]').forEach(function (el) { if (daysTo(el.getAttribute('data-pub')) > 0) { el.setAttribute('data-future', ''); el.style.display = 'none'; } });
  d.querySelectorAll('[data-latest]').forEach(function (g) {
    var n = +g.getAttribute('data-latest'), k = 0;
    g.querySelectorAll('[data-pub]').forEach(function (c) { if (c.hasAttribute('data-future')) return; k++; if (k > n) c.style.display = 'none'; });
  });
  var inf = d.querySelector('[data-insight-filters]');
  if (inf) inf.addEventListener('click', function (e) {
    var b = e.target.closest('.chip'); if (!b) return;
    var c = b.getAttribute('data-cat');
    inf.querySelectorAll('.chip').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    d.querySelectorAll('[data-insights] [data-cat]').forEach(function (card) {
      card.style.display = (!card.hasAttribute('data-future') && (c === 'All' || card.getAttribute('data-cat') === c)) ? '' : 'none';
    });
  });

  /* Service panel (home) */
  var panel = d.querySelector('[data-svc-panel]');
  if (panel) {
    var pt;
    function show(a) {
      d.querySelectorAll('.lrow a.on').forEach(function (x) { x.classList.remove('on'); }); a.classList.add('on');
      if (panel.getAttribute('data-cur') === a.dataset.n) return;
      panel.setAttribute('data-cur', a.dataset.n);
      panel.classList.add('swap'); clearTimeout(pt);
      pt = setTimeout(function () {
        panel.querySelector('[data-p-num]').textContent = a.dataset.n;
        panel.querySelector('[data-p-tag]').textContent = a.dataset.n + ' · ' + (SVC[a.getAttribute('href').split('/').pop().replace('.html', '')] || '');
        panel.querySelector('[data-p-title]').textContent = a.dataset.title;
        panel.querySelector('[data-p-short]').textContent = a.dataset.short;
        panel.querySelector('[data-p-chips]').innerHTML = a.dataset.groups.split('|').map(function (g) { return '<span>' + esc(g) + '</span>'; }).join('');
        panel.querySelector('[data-p-link]').setAttribute('href', a.getAttribute('href'));
        panel.classList.remove('swap');
      }, reduce ? 0 : 220);
    }
    d.querySelectorAll('.svc-board .lrow a').forEach(function (a) {
      a.addEventListener('mouseenter', function () { show(a); });
      a.addEventListener('focus', function () { show(a); });
    });
    d.querySelectorAll('.svc-board [role="tab"]').forEach(function (t) {
      t.addEventListener('click', function () { var p = d.getElementById(t.getAttribute('aria-controls')); var f = p && p.querySelector('.lrow a'); if (f) show(f); });
    });
    var f0 = d.querySelector('.svc-board .lrow a'); if (f0) f0.classList.add('on');
  }

  /* Year */
  d.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
