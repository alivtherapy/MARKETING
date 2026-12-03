/* ALIV service LP template: shared behaviour. Reads window.LP (set by the builder from the content file). */
(function () {
  var LP = window.LP || {}, $ = function (s, r) { return (r || document).querySelector(s) }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)) };
  function track(name, data) { try { if (window.gtag) gtag('event', name, data || {}); if (window.fbq) fbq('trackCustom', name, data || {}); } catch (x) { } }
  var q = new URLSearchParams(location.search);

  /* ad deep links: ?loop=<key> swaps hero line 2; utm_* go into every form */
  var loop = q.get('loop'), swap = LP.swaps && LP.swaps[loop];
  if (swap) { var em = $('#heroEm'); if (em) em.textContent = swap; }
  $$('form.lead-form').forEach(function (f) {
    ['utm_source', 'utm_campaign', 'utm_content'].forEach(function (k) { var i = f.querySelector('[name=' + k + ']'); if (i) i.value = q.get(k) || ''; });
    var l = f.querySelector('[name=loop]'); if (l) l.value = loop || '';
  });

  /* 2. self-check: score, level, next tip; result travels into the forms as `readiness` */
  var box = $('#chk');
  if (box) {
    var cbs = $$('input', box), out = $('#chkOut'), n0 = cbs.length;
    function upd(first) {
      var on = cbs.filter(function (c) { return c.checked }), miss = cbs.filter(function (c) { return !c.checked }), n = on.length;
      out.style.setProperty('--k', (n / n0).toFixed(3));
      $('#chkN').textContent = n + ' of ' + n0;
      var lv = (LP.levels || []).filter(function (l) { return n <= l[0] })[0] || ['', '', ''];
      $('#chkLvl').textContent = lv[1];
      $('#chkNext').innerHTML = miss.length ? 'Next: ' + miss[0].dataset.tip : lv[2];
      var sum = n + ' of ' + n0 + '; missing: ' + miss.map(function (c) { return c.parentNode.textContent.trim() }).join('; ');
      $$('form.lead-form [name=readiness]').forEach(function (i) { i.value = sum });
      if (!first) track('self_check', { score: n });
    }
    cbs.forEach(function (c) { c.addEventListener('change', function () { upd(false) }) }); upd(true);
  }

  /* 3. explainer tabs drive the one visual (data-k on the figure) */
  var ex = $('#ex');
  if (ex) {
    var tabs = $$('.ex-tabs button', ex), vis = $('.ex-vis', ex), card = $('.ex-card', ex), T = LP.tabs || [], cur = 0, timer = null, calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    function show(i, user) {
      cur = i; var t = T[i]; tabs.forEach(function (b, j) { b.classList.toggle('on', j === i); b.setAttribute('aria-pressed', j === i) });
      vis.dataset.k = t.k; card.innerHTML = '<h3>' + t.t + '</h3><p>' + t.p + '</p>';
      if (user) { clearInterval(timer); timer = null; track('explain_tab', { tab: t.k }); }
    }
    tabs.forEach(function (b, i) { b.addEventListener('click', function () { show(i, true) }) });
    show(0);
    if (!calm) new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && !timer && cur === 0) timer = setInterval(function () { show((cur + 1) % T.length) }, 6000); else if (!e.isIntersecting && timer) { clearInterval(timer); timer = null } })
    }, { threshold: .4 }).observe(ex);
  }

  /* forms: digits-only phone, validation, Lead tracking (posts to the page itself, like /lp-nad-plus/) */
  $$('form.lead-form').forEach(function (f) {
    var ph = f.querySelector('[name=phone]'), nm = f.querySelector('[name=name]'), err = f.querySelector('.alert'), pos = (f.querySelector('[name=form_position]') || {}).value || 'form';
    ['input', 'paste', 'blur'].forEach(function (ev) { ph.addEventListener(ev, function () { var c = this.value.replace(/\D/g, '').slice(0, 10); if (this.value !== c) this.value = c; }) });
    f.addEventListener('submit', function (e) {
      var m = []; [nm, ph].forEach(function (el) { el.classList.remove('is-err') });
      if (!nm.value.trim()) { m.push('Please enter your name.'); nm.classList.add('is-err') }
      if (!/^[0-9]{10}$/.test(ph.value)) { m.push('Please enter a 10-digit phone number.'); ph.classList.add('is-err') }
      if (m.length) { e.preventDefault(); err.innerHTML = '<strong>Almost there.</strong> ' + m.join(' '); err.hidden = false; err.scrollIntoView({ block: 'center' }); return; }
      try { if (window.fbq) fbq('track', 'Lead', { form_position: pos }); if (window.gtag) gtag('event', 'lead_submit', { form_position: pos }); } catch (x) { }
    });
  });

  /* floating "Book a consultation": shows from the Why ALIV section, opens the quick form */
  var fab = $('#fab'), dlg = $('#quick'), aliv = $('#aliv');
  if (fab && aliv) {
    function chk() { fab.classList.toggle('show', aliv.getBoundingClientRect().top < innerHeight * .6) }
    addEventListener('scroll', chk, { passive: true }); chk();
    fab.addEventListener('click', function () { dlg.showModal(); track('fab_open') });
    $('.x', dlg).addEventListener('click', function () { dlg.close() });
  }

  /* gentle reveal on scroll */
  if ('IntersectionObserver' in window) {
    var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); o.unobserve(e.target) } }) }, { threshold: .12 });
    $$('.rv').forEach(function (el) { o.observe(el) });
  } else $$('.rv').forEach(function (el) { el.classList.add('in') });
})();
