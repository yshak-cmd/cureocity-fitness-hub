/* Cureocity Fitness Hub — interactions */
(() => {
  const d = document, root = d.documentElement;
  root.classList.add('js');
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = d) => c.querySelector(s);
  const $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const WA_NUM = '918921846821';
  const wa = msg => `https://wa.me/${WA_NUM}?text=${encodeURIComponent(msg)}`;
  const ICON = {
    x: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
    check: '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    arrow: '<svg class="ic ic-arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    wa: '<svg class="ic fill" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.7.63.71.22 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.69 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41Z"/></svg>',
  };

  /* ---------- toast ---------- */
  const toastEl = d.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); d.body.appendChild(toastEl);
  function toast(t) { toastEl.textContent = t; toastEl.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(() => toastEl.classList.remove('on'), 3200); }

  /* ---------- header: a transparent bar, after the Orb site. It takes its tone (light or dark) from the
     section under it; on Home it sits lower over the film until you scroll. Phones frost it off the film. ---------- */
  const hdr = $('.hdr');
  const darkHero = $('[data-dark-hero]');
  const mbar = $('.mbar');
  const narrow = matchMedia('(max-width: 1080px)');
  // phones (the phone motion pass, 14 Dec): the header steps aside while you read down
  const phone = matchMedia('(max-width: 760px)');
  let hAway = false, hY = 0;
  const isHome = hdr && hdr.classList.contains('home');
  const toneAt = (y, x = innerWidth / 2) => {
    for (const el of d.elementsFromPoint(x, y)) {
      if (hdr.contains(el)) continue;
      for (let n = el; n && n !== d.documentElement; n = n.parentElement) {
        if (n.matches('[data-dark-hero]')) return 'dark';
        const c = getComputedStyle(n).backgroundColor.match(/[\d.]+/g);
        if (c && (c.length < 4 || +c[3] > .5)) return (.2126 * c[0] + .7152 * c[1] + .0722 * c[2]) / 255 < .5 ? 'dark' : 'light';
      }
      break;
    }
    return 'light';
  };
  const hLogo = hdr && $('.wrap > .logo', hdr), hCta = hdr && $('.hdr-cta', hdr);
  const zone = (el, tone) => { if (el) { el.classList.toggle('on-dark', tone === 'dark'); el.classList.toggle('on-light', tone === 'light'); } };
  const midX = el => { const r = el.getBoundingClientRect(); return r.left + r.width / 2; };
  let hPend = false;
  function onScroll() {
    hPend = false;
    if (hdr && !hdr.classList.contains('lp')) {
      const top = isHome && scrollY < 24;
      hdr.classList.toggle('top', top);
      const y = top ? hdr.offsetHeight / 2 : 36, mid = toneAt(y);
      hdr.classList.toggle('dark', mid === 'dark');
      const solid = narrow.matches && scrollY > 8;
      hdr.classList.toggle('solid', solid);
      // no bar behind the row, so the logo and the pill on the right each read what is under them
      zone(hLogo, solid || !hLogo ? mid : toneAt(y, midX(hLogo)));
      zone(hCta, solid || !hCta ? mid : toneAt(y, midX(hCta)));
    } else if (hdr && darkHero) hdr.classList.toggle('dark', darkHero.getBoundingClientRect().bottom > 76);
    if (hdr) {
      // phones: scrolling down slides the header away, a short scroll up brings it back (24px either way, from the turning point)
      const y = scrollY;
      if (!phone.matches) hAway = false;
      else if (y < innerHeight * .6) { hAway = false; hY = y; }
      else if (hAway) { if (y > hY) hY = y; else if (y < hY - 24) { hAway = false; hY = y; } }
      else { if (y < hY) hY = y; else if (y > hY + 24) { hAway = true; hY = y; } }
      hdr.classList.toggle('away', hAway);
    }
    if (mbar) mbar.classList.toggle('show', scrollY > innerHeight * .7);
  }
  addEventListener('scroll', () => { if (!hPend) { hPend = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();

  /* ---------- the glass nav: a soft pill follows the pointer and rests on the current page ---------- */
  const navEl = $('.hdr .nav'), ind = navEl && $('.nav-ind', navEl);
  if (ind) {
    const kids = [...navEl.children].filter(c => c !== ind);
    const cur = kids.find(c => c.matches('[aria-current="page"]') || $('[aria-current="page"]', c));
    const moveTo = el => {
      if (!el) { ind.style.opacity = 0; return; }
      ind.style.opacity = 1; ind.style.width = el.offsetWidth + 'px'; ind.style.transform = `translateX(${el.offsetLeft}px)`;
    };
    kids.forEach(c => { c.addEventListener('mouseenter', () => moveTo(c)); c.addEventListener('focusin', () => moveTo(c)); });
    navEl.addEventListener('mouseleave', () => moveTo(cur));
    navEl.addEventListener('focusout', e => { if (!navEl.contains(e.relatedTarget)) moveTo(cur); });
    const place = () => { ind.style.transition = 'none'; moveTo(cur); void ind.offsetWidth; ind.style.transition = ''; };
    place(); addEventListener('resize', place); if (d.fonts) d.fonts.ready.then(place);
  }

  /* ---------- Programmes dropdown ---------- */
  $$('.dd').forEach(dd => {
    const btn = $('button', dd); let t;
    const set = on => { dd.classList.toggle('open', on); btn.setAttribute('aria-expanded', on); };
    btn.addEventListener('click', () => set(!dd.classList.contains('open')));
    if (matchMedia('(hover: hover)').matches) {
      dd.addEventListener('mouseenter', () => { clearTimeout(t); set(true); });
      dd.addEventListener('mouseleave', () => { t = setTimeout(() => set(false), 160); });
    }
    d.addEventListener('click', e => { if (!dd.contains(e.target)) set(false); });
    dd.addEventListener('keydown', e => { if (e.key === 'Escape') { set(false); btn.focus(); } });
  });

  /* ---------- mobile menu ---------- */
  const mm = $('.mm');
  if (mm) {
    const open = on => { mm.classList.toggle('open', on); d.body.style.overflow = on ? 'hidden' : ''; $('.burger')?.setAttribute('aria-expanded', on); if (on) $('.mm-x', mm).focus(); };
    $('.burger')?.addEventListener('click', () => open(true));
    $('.mm-x', mm).addEventListener('click', () => open(false));
    $$('a, [data-open]', mm).forEach(a => a.addEventListener('click', () => open(false)));
    mm.addEventListener('keydown', e => { if (e.key === 'Escape') open(false); });
  }

  /* ---------- forms (sheet + inline) ---------- */
  const GOALS = ['Build muscle', 'Break a plateau / get stronger', 'Lose weight', 'Train with a health condition', 'General fitness', 'Just exploring'];
  const FORMS = {
    trial: { title: 'Book your first session', intro: 'See the space, train once with a coach, and meet the team. A trial session is ₹500.', submit: 'Request my session', goal: 'General fitness', thanks: 'first session' },
    visit: { title: 'Book a visit or trial', intro: 'Booking for a parent, or messaging from abroad? Give your preferred time in India.', submit: 'Send request', goal: 'Just exploring', thanks: 'visit' },
    wl: { title: 'Book a weight-loss consultation', intro: 'Tell us a little about you. We’ll reply on WhatsApp.', submit: 'Book my consultation', goal: 'Lose weight', thanks: 'weight-loss consultation' },
    lc: { title: 'Book a health-first consultation', intro: 'A few details help us prepare. Health details are only used to contact you about your enquiry.', submit: 'Book my consultation', goal: false, lc: true, thanks: 'health-first consultation' },
    baseline: { title: 'Book a Baseline Assessment', intro: 'Your full health picture, and your Health Blueprint.', submit: 'Request a slot', goal: 'General fitness', thanks: 'Baseline Assessment' },
    consult: { title: 'Book a consultation', intro: 'For Comprehensive: training, food and health in one plan.', submit: 'Book my consultation', goal: 'General fitness', thanks: 'consultation' },
  };
  let uid = 0;
  function formHTML(type, inline) {
    const F = FORMS[type]; const u = 'f' + (++uid);
    const opts = (name, list, checked, kind = 'radio', req = false) => `<div class="opts">${list.map((o, i) => `<label class="opt"><input type="${kind}" name="${name}" value="${esc(o)}" ${o === checked ? 'checked' : ''} ${req && i === 0 ? 'required' : ''}><span>${esc(o)}</span></label>`).join('')}</div>`;
    return `<form class="f" data-type="${type}" novalidate>
      ${inline ? `<h3 class="d3">${esc(F.title)}</h3>${F.intro ? `<p class="p">${esc(F.intro)}</p>` : ''}` : ''}
      <div class="fld"><label for="${u}n">Name</label><input id="${u}n" type="text" name="name" autocomplete="name" placeholder="Your name" required><span class="msg">Please add your name.</span></div>
      <div class="fld"><label for="${u}p">WhatsApp number</label><input id="${u}p" type="tel" name="phone" autocomplete="tel" inputmode="tel" placeholder="+91 98765 43210" required><span class="msg">Please add a number we can reach on WhatsApp.</span></div>
      ${F.goal !== false ? `<div class="fld"><label for="${u}g">What brings you in?</label><select id="${u}g" name="goal">${GOALS.map(g => `<option ${g === F.goal ? 'selected' : ''}>${g}</option>`).join('')}</select></div>` : ''}
      ${F.lc ? `<div class="fld"><span class="lbl">Conditions (tick all that apply)</span>${opts('cond', ['Diabetes / prediabetes', 'High BP', 'High cholesterol', 'PCOS / PCOD', 'Thyroid', 'Fatty liver', 'Other'], null, 'checkbox')}</div>
        <div class="fld"><span class="lbl">On regular medication?</span>${opts('med', ['Yes', 'No'], null)}</div>` : ''}
      <div class="fld"><span class="lbl">Preferred time</span>${opts('time', ['Morning', 'Midday', 'Evening'], 'Morning')}</div>
      ${F.lc ? `<label class="consent"><input type="checkbox" name="consent"><span>I agree to Cureocity using these health details to contact me about my enquiry.</span></label><div class="fld cns"><span class="msg">Please tick to let us use these details to contact you.</span></div>` : ''}
      <button class="btn btn-ink" type="submit">${esc(F.submit)}${ICON.arrow}</button>
      <p class="fine">We reply on WhatsApp. <span class="tbc-note">To confirm: reply time</span></p>
    </form>`;
  }
  function wireForm(form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const name = form.name.value.trim(), phone = form.phone.value.replace(/[^\d+]/g, '');
      let ok = true;
      const flag = (el, bad) => { el.closest('.fld').classList.toggle('err', bad); if (bad && ok) el.focus(); if (bad) ok = false; };
      flag(form.name, !name);
      flag(form.phone, phone.replace(/\D/g, '').length < 10);
      const cons = form.querySelector('[name=consent]');
      if (cons) { const bad = !cons.checked; form.querySelector('.cns').classList.toggle('err', bad); if (bad) ok = false; }
      if (!ok) return;
      const type = form.dataset.type;
      const data = { type, name, goal: form.goal ? form.goal.value : '', time: (form.querySelector('[name=time]:checked') || {}).value || '' };
      try { sessionStorage.setItem('fh-request', JSON.stringify(data)); } catch (_) { }
      location.href = '/thanks/';
    });
    form.addEventListener('input', e => { const f = e.target.closest('.fld'); if (f) f.classList.remove('err'); });
  }
  $$('[data-form-inline]').forEach(box => {
    box.innerHTML = formHTML(box.dataset.formInline, true); wireForm($('form', box));
    const lead = box.closest('.formsplit') && $('.stack .lead', box.closest('.formsplit')), intro = $('form > .p', box);
    if (lead && intro && lead.textContent.trim() === intro.textContent.trim()) intro.remove();
  });

  /* ---------- membership terms ---------- */
  const TERMS = {
    1: ['₹7,000', 'for 1 month'],
    3: ['₹15,000', 'for 3 months · about ₹5,000 a month'],
    6: ['₹25,000', 'for 6 months · about ₹4,167 a month'],
    12: ['₹35,000', 'for 12 months · about ₹2,917 a month · best value'],
  };
  let term = 12;
  function setTerm(m) {
    term = m;
    $$('.term button').forEach(b => b.setAttribute('aria-pressed', +b.dataset.term === m));
    $$('[data-term-price]').forEach(el => el.textContent = TERMS[m][0]);
    $$('[data-term-note]').forEach(el => el.textContent = TERMS[m][1]);
    $$('[data-term-wa]').forEach(el => el.href = wa(`Hi, I'd like to join the ${m}-month Membership at Cureocity Fitness Hub.`));
  }
  d.addEventListener('click', e => { const b = e.target.closest('.term button'); if (b) setTerm(+b.dataset.term); });

  /* ---------- pricing: one Monthly / Yearly switch over the three plans; the join sheet opens on the matching term ---------- */
  $$('[data-pricing]').forEach(pr => {
    const bs = $$('.bill button', pr);
    bs.forEach(b => b.addEventListener('click', () => {
      pr.dataset.bill = b.dataset.bill;
      bs.forEach(x => x.setAttribute('aria-pressed', x === b));
      setTerm(b.dataset.bill === 'm' ? 1 : 12);
    }));
  });

  /* ---------- sheet ---------- */
  const sheet = d.createElement('div'); sheet.className = 'sheet'; sheet.setAttribute('aria-hidden', 'true');
  sheet.innerHTML = `<div class="scrim" data-close></div><div class="panel" role="dialog" aria-modal="true" aria-labelledby="sheet-t"><button type="button" class="x" data-close aria-label="Close">${ICON.x}</button><div class="sheet-body"></div></div>`;
  d.body.appendChild(sheet);
  let lastFocus;
  function openSheet(type) {
    lastFocus = d.activeElement;
    const body = $('.sheet-body', sheet);
    if (type === 'contact' && $('#tpl-contact')) {
      body.innerHTML = $('#tpl-contact').innerHTML;
    } else if (type === 'join') {
      body.innerHTML = `<div class="stack" style="gap:22px">
        <h2 class="d3" id="sheet-t">Join Membership</h2>
        <p class="p">The easiest way in. No tests or appointments to arrange first: your Fitness Assessment and Fitness Report happen in your first week.</p>
        <div class="term light" role="group" aria-label="Membership length">${[1, 3, 6, 12].map(m => `<button type="button" data-term="${m}" aria-pressed="${m === term}">${m} mo</button>`).join('')}</div>
        <div class="sheet-price"><b data-term-price>${TERMS[term][0]}</b><span data-term-note>${TERMS[term][1]}</span></div>
        <ul class="checks">${['Fitness Assessment and your Fitness Report in week one', 'Training and nutrition plans', 'Strength, cardio and functional training areas', 'Orb support'].map(t => `<li>${ICON.check}<span>${t}</span></li>`).join('')}</ul>
        <div class="stack" style="gap:10px"><button type="button" class="btn btn-ink" data-pay>Pay &amp; join online${ICON.arrow}</button>
        <a class="btn btn-line btn-wa" data-term-wa href="${wa(`Hi, I'd like to join the ${term}-month Membership at Cureocity Fitness Hub.`)}" target="_blank" rel="noopener">${ICON.wa}Join on WhatsApp</a></div>
        <p class="small"><span class="tbc-note">To confirm: can people pay online?</span></p></div>`;
      $('[data-pay]', body).addEventListener('click', () => toast('Online payment is still to be confirmed. Join on WhatsApp for now.'));
    } else {
      const F = FORMS[type] || FORMS.trial;
      body.innerHTML = `<div class="stack" style="gap:10px"><h2 class="d3" id="sheet-t">${esc(F.title)}</h2>${F.intro ? `<p class="p">${esc(F.intro)}</p>` : ''}</div>${formHTML(type, false)}
        <p class="small" style="text-align:center">Prefer to chat? <a href="${wa(`Hi, I'd like to book a ${F.thanks} at Cureocity Fitness Hub.`)}" target="_blank" rel="noopener">WhatsApp us</a></p>`;
      wireForm($('form', body));
    }
    sheet.classList.add('open'); sheet.setAttribute('aria-hidden', 'false'); d.body.style.overflow = 'hidden';
    setTimeout(() => ($('input[type=text]', sheet) || $('.x', sheet)).focus(), 60);
  }
  function closeSheet() { sheet.classList.remove('open'); sheet.setAttribute('aria-hidden', 'true'); d.body.style.overflow = ''; lastFocus?.focus?.(); }
  sheet.addEventListener('click', e => { if (e.target.closest('[data-close]')) closeSheet(); });
  sheet.addEventListener('keydown', e => {
    if (e.key === 'Escape') closeSheet();
    if (e.key === 'Tab') { const f = $$('button, a[href], input, select', $('.panel', sheet)).filter(x => !x.disabled && x.offsetParent); const a = f[0], z = f[f.length - 1]; if (e.shiftKey && d.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && d.activeElement === z) { e.preventDefault(); a.focus(); } }
  });
  d.addEventListener('click', e => {
    const o = e.target.closest('[data-open]'); if (o) { e.preventDefault(); openSheet(o.dataset.open); return; }
    const t = e.target.closest('[data-toast]'); if (t) { e.preventDefault(); toast(t.dataset.toast); }
  });

  /* ---------- hero sample report: count up ---------- */
  $$('[data-count]').forEach(el => {
    const to = parseFloat(el.dataset.count), dec = (el.dataset.count.split('.')[1] || '').length;
    if (RM) { el.textContent = to.toFixed(dec); return; }
    const t0 = performance.now() + 700, dur = 1600;
    const tick = now => { const p = clamp((now - t0) / dur, 0, 1); const e = 1 - Math.pow(2, -10 * p); el.textContent = (to * (p === 1 ? 1 : e)).toFixed(dec); if (p < 1) requestAnimationFrame(tick); };
    el.textContent = (0).toFixed(dec); requestAnimationFrame(tick);
  });

  /* ---------- not the regular gym you expect: one box you drag across (the handle is --x; the regular gym is clipped to it).
     A mouse moves it from the first press; a finger once it moves sideways, so the page still scrolls. The range input under it
     carries the keyboard. When the box comes into view the problems pop in, the cards rise round the member, and the handle glides
     once to show it moves. ---------- */
  const vs = $('[data-vs]');
  if (vs) {
    const rng = $('.vs-range', vs);
    let x = 50, touched = false, drag = null, glide = 0;
    const set = v => { x = clamp(v, 0, 100); vs.style.setProperty('--x', x.toFixed(2) + '%'); rng.value = Math.round(x); rng.setAttribute('aria-valuetext', Math.round(x) + '% regular gym'); };
    const at = e => { const r = vs.getBoundingClientRect(); return (e.clientX - r.left) / r.width * 100; };
    const stop = () => { touched = true; cancelAnimationFrame(glide); };
    vs.addEventListener('pointerdown', e => {
      if (e.button) return;
      drag = { id: e.pointerId, x0: e.clientX, y0: e.clientY, on: e.pointerType === 'mouse' };
      if (drag.on) { stop(); vs.classList.add('drag'); vs.setPointerCapture(e.pointerId); set(at(e)); e.preventDefault(); }
    });
    vs.addEventListener('pointermove', e => {
      if (!drag || e.pointerId !== drag.id) return;
      if (!drag.on) {
        const dx = Math.abs(e.clientX - drag.x0), dy = Math.abs(e.clientY - drag.y0);
        if (dx > 6 && dx > dy) { drag.on = true; stop(); vs.classList.add('drag'); try { vs.setPointerCapture(e.pointerId); } catch (_) {} }
        else return;
      }
      set(at(e));
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => vs.addEventListener(t, () => { drag = null; vs.classList.remove('drag'); }));
    rng.addEventListener('input', () => { stop(); set(+rng.value); });
    set(50);

    // coming in: pop, rise, then the handle glides once (50 → 40 → 58 → 50) unless someone already moved it
    const tween = (a, b, ms) => new Promise(res => { const t0 = performance.now();
      const f = now => { if (touched) return res(); const k = clamp((now - t0) / ms, 0, 1), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
        set(a + (b - a) * e); k < 1 ? (glide = requestAnimationFrame(f)) : res(); };
      glide = requestAnimationFrame(f); });
    const hint = async () => { if (touched || RM) return; await tween(50, 40, 750); await tween(40, 58, 950); await tween(58, 50, 750); };
    if ('IntersectionObserver' in window && !RM && vs.getBoundingClientRect().top > innerHeight * .8) {
      vs.classList.add('anim');
      const io = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return; io.disconnect();
        vs.classList.add('go'); setTimeout(hint, 2300);
      }, { threshold: .45 });
      io.observe(vs);
    }
  }

  /* ---------- how we work: auto-advancing steps ---------- */
  $$('.how').forEach(how => {
    const steps = $$('.step', how), slides = $$('.slide', how);
    let i = 0;
    const go = n => {
      i = (n + steps.length) % steps.length;
      steps.forEach((s, k) => { s.setAttribute('aria-selected', k === i); s.tabIndex = k === i ? 0 : -1; });
      slides.forEach((s, k) => s.classList.toggle('on', k === i));
    };
    steps.forEach((s, k) => {
      s.addEventListener('click', () => { how.dataset.user = '1'; go(k); });
      s.addEventListener('keydown', e => { if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { e.preventDefault(); go(i + 1); steps[i].focus(); } if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { e.preventDefault(); go(i - 1); steps[i].focus(); } });
      $('.bar', s)?.addEventListener('animationend', () => { if (k === i) go(i + 1); });
    });
    if (RM) how.classList.add('static');
    how.classList.add('paused');
    how.addEventListener('mouseenter', () => how.classList.add('paused'));
    how.addEventListener('mouseleave', () => { if (how.dataset.vis) how.classList.remove('paused'); });
    how.addEventListener('focusin', () => how.classList.add('paused'));
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { const v = es[0].isIntersecting; how.dataset.vis = v ? '1' : ''; how.classList.toggle('paused', !v); }, { threshold: .35 }).observe(how);
    go(0);
  });

  /* ---------- progress chart ---------- */
  const chart = $('[data-chart]');
  if (chart) {
    const SETS = {
      weight: { unit: 'kg', pts: [78.2, 77.9, 77.7, 77.4, 77.2, 77.0, 76.8], lo: 66, hi: 86, delta: '−1.4', cap: 'Down 1.4 kg. On the scale alone, 90 days can look like very little happened.', rose: false },
      fat: { unit: '%', pts: [27.4, 26.7, 25.9, 25.2, 24.4, 23.8, 23.3], lo: 20, hi: 29, delta: '−4.1', cap: 'Body fat down 4.1 points: most of the change the scale missed.', rose: true },
      muscle: { unit: 'kg', pts: [29.8, 30.0, 30.3, 30.6, 30.8, 31.1, 31.3], lo: 29, hi: 31.8, delta: '+1.5', cap: 'Skeletal muscle up 1.5 kg, kept and built while fat came off.', rose: true },
      strength: { unit: 'kg', pts: [50, 55, 57.5, 62.5, 65, 70, 72.5], lo: 40, hi: 80, delta: '+22.5', cap: '22.5 kg more on a five-rep squat.', rose: true },
      mobility: { unit: '/100', pts: [58, 61, 64, 66, 69, 71, 74], lo: 50, hi: 80, delta: '+16', cap: 'Hip mobility score up 16 points between assessments.', rose: true },
    };
    const W = 600, H = 300, L = 44, R = 586, T = 22, B = 252;
    const svg = $('svg', chart), line = $('.ln', svg), area = $('.area', svg), endDot = $('.end', svg), startDot = $('.start', svg), vS = $('.v0', svg), vE = $('.v1', svg);
    const big = $('[data-big]', chart), unit = $('[data-unit]', chart), cap = $('[data-cap]', chart);
    const path = pts => {
      const P = pts.map((v, k) => [L + (R - L) * k / (pts.length - 1), v]);
      let dd = `M${P[0][0]},${P[0][1]}`;
      for (let k = 0; k < P.length - 1; k++) {
        const p0 = P[k - 1] || P[k], p1 = P[k], p2 = P[k + 1], p3 = P[k + 2] || p2;
        dd += ` C${p1[0] + (p2[0] - p0[0]) / 6},${p1[1] + (p2[1] - p0[1]) / 6} ${p2[0] - (p3[0] - p1[0]) / 6},${p2[1] - (p3[1] - p1[1]) / 6} ${p2[0]},${p2[1]}`;
      }
      return [dd, P];
    };
    function show(key) {
      const S = SETS[key];
      const ys = S.pts.map(v => B - (v - S.lo) / (S.hi - S.lo) * (B - T));
      const [dd, P] = path(ys);
      line.setAttribute('d', dd); area.setAttribute('d', `${dd} L${R},${B} L${L},${B} Z`);
      line.classList.toggle('rose', S.rose);
      startDot.setAttribute('cx', P[0][0]); startDot.setAttribute('cy', P[0][1]);
      endDot.setAttribute('cx', P[P.length - 1][0]); endDot.setAttribute('cy', P[P.length - 1][1]);
      vS.setAttribute('x', P[0][0] + 10); vS.setAttribute('y', P[0][1] - 12); vS.textContent = `${S.pts[0]} ${S.unit}`;
      vE.setAttribute('x', P[P.length - 1][0] - 4); vE.setAttribute('y', P[P.length - 1][1] - 14); vE.textContent = `${S.pts[S.pts.length - 1]} ${S.unit}`;
      big.textContent = S.delta; unit.textContent = S.unit === '/100' ? 'points' : S.unit; cap.textContent = S.cap;
      if (!RM) {
        const len = line.getTotalLength(); line.style.transition = 'none'; line.style.strokeDasharray = len; line.style.strokeDashoffset = len;
        area.style.transition = 'none'; area.style.opacity = 0; endDot.style.opacity = 0;
        requestAnimationFrame(() => requestAnimationFrame(() => {
          line.style.transition = 'stroke-dashoffset 1.3s cubic-bezier(.16,1,.3,1)'; line.style.strokeDashoffset = 0;
          area.style.transition = 'opacity .9s .4s'; area.style.opacity = .9;
          endDot.style.transition = 'opacity .4s 1s'; endDot.style.opacity = 1;
        }));
      }
      $$('[data-set]', chart.parentElement.parentElement).forEach(b => b.setAttribute('aria-selected', b.dataset.set === key));
    }
    $$('[data-set]').forEach(b => b.addEventListener('click', () => show(b.dataset.set)));
    let shown = false;
    if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => { if (es[0].isIntersecting && !shown) { shown = true; io.disconnect(); show('weight'); } }, { threshold: .4 }); io.observe(chart); } else show('weight');
  }

  /* ---------- plan finder ---------- */
  const pf = $('#pf');
  if (pf) {
    const TIERS = {
      mem: { name: 'Membership', line: 'Train on your own, with a plan.', price: '₹35,000 a year · or from ₹7,000 a month', inc: ['Fitness Assessment and your Fitness Report', 'Personalised training plan', 'Personalised nutrition plan', 'Orb support'], cta: '<button type="button" class="btn btn-white" data-open="join">Join Membership' + ICON.arrow + '</button>' },
      pt: { name: 'Personal Training', line: 'A coach beside you, every session.', price: 'From ₹82,500 a year', inc: ['One-to-one training sessions', 'Fitness Assessment and your Fitness Report', 'Workout plan and technique guidance', 'Dedicated health coach'], cta: '<button type="button" class="btn btn-white" data-open="trial">Book your first session' + ICON.arrow + '</button>' },
      comp: { name: 'Comprehensive', line: 'Training, food and health, handled together.', price: 'From ₹85,000 a year', inc: ['Baseline Assessment and your Health Blueprint', 'Doctor consultation', 'Nutrition plan and dietitian follow-ups', 'Dedicated health coach'], cta: '<button type="button" class="btn btn-white" data-open="consult">Book a consultation' + ICON.arrow + '</button>' },
    };
    const res = $('#pfres');
    const upd = () => {
      const v = n => (pf.querySelector(`input[name=${n}]:checked`) || {}).value;
      const a = [v('q1'), v('q2'), v('q3')], done = a.filter(Boolean).length;
      $$('fieldset', pf).forEach((f, k) => f.classList.toggle('done', !!a[k]));
      const meter = `<div class="meter" aria-hidden="true">${[0, 1, 2].map(k => `<i class="${k < done ? 'on' : ''}"></i>`).join('')}</div>`;
      if (done < 3) { res.innerHTML = `${meter}<p class="meta" style="color:rgba(255,255,255,.66)">${done} of 3 answered</p><p class="empty">Answer the three questions to see the plan we’d suggest.</p>`; return; }
      const tier = a[2] !== 'No, mainly training' ? 'comp' : a[1] === 'Yes' ? 'pt' : 'mem';
      const T = TIERS[tier];
      const msg = `Hi, I used the plan finder. Training now: ${a[0]}. Coach every session: ${a[1]}. Goal: ${a[2]}. Suggested plan: ${T.name}. Can we talk?`;
      res.innerHTML = `${meter}<h3 class="d3">${T.name}</h3><p class="meta">Our suggestion from your answers</p><p class="p">${T.line}</p>
        <div class="price"><b>${T.price}</b></div><ul class="checks">${T.inc.map(t => `<li>${ICON.check}<span>${t}</span></li>`).join('')}</ul>
        ${tier === 'mem' && a[1] === 'Sometimes' ? '<p class="small">You can add Personal Training sessions later.</p>' : ''}
        ${a[0] === 'New to training' ? '<p class="small">New to training? A trial session is a good first step.</p>' : ''}
        <div class="row">${T.cta}<a class="btn btn-line-d btn-wa" href="${wa(msg)}" target="_blank" rel="noopener">${ICON.wa}Send to us</a></div>`;
    };
    pf.addEventListener('change', upd); upd();
  }

  /* ---------- thanks page ---------- */
  const th = $('[data-thanks]');
  if (th) {
    let r = {}; try { r = JSON.parse(sessionStorage.getItem('fh-request') || '{}'); } catch (_) { }
    const F = FORMS[r.type] || FORMS.trial;
    if (r.name) $('[data-thanks-name]').textContent = `, ${r.name}`;
    $('[data-thanks-what]').textContent = F.thanks;
    if (r.type === 'lc') $('[data-bring]').textContent = 'Training clothes, a water bottle, your recent reports and your current prescription.';
    const msg = `Hi, I'm ${r.name || ''}. I just requested a ${F.thanks} on your website${r.time ? ` (preferred time: ${r.time.toLowerCase()})` : ''}.`;
    $$('[data-thanks-wa]').forEach(a => a.href = wa(msg));
  }

  /* ---------- the hub film: poster first, then the right-sized loop ---------- */
  const playSafe = v => { const p = v.play(); if (p && p.catch) p.catch(() => { }); };
  $$('[data-film]').forEach(f => {
    const v = $('video', f); if (!v) return;
    const stopped = RM; let vis = true;
    const src = () => matchMedia('(max-aspect-ratio: 4/5)').matches ? v.dataset.v : (innerWidth * (devicePixelRatio || 1) > 1500 ? v.dataset.l : v.dataset.s);
    const play = () => { if (stopped || !vis || d.hidden) return; if (!v.getAttribute('src')) { v.src = src(); v.preload = 'auto'; } playSafe(v); };
    v.addEventListener('playing', () => f.classList.add('on'));
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { vis = es[0].isIntersecting; vis ? play() : v.pause(); }, { threshold: .02 }).observe(f);
    d.addEventListener('visibilitychange', () => d.hidden ? v.pause() : play());
    if (d.readyState === 'complete') play(); else addEventListener('load', play, { once: true });
  });

  const easeIO = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  const onScrollFrame = fn => { let pend = false; addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(() => { pend = false; fn(); }); } }, { passive: true }); };

  /* ---------- home: the film shrinks into one card in the centre; the paragraph lights word by word on its left, the pointers rise in on its right ---------- */
  const hx = $('[data-hx]');
  if (hx) {
    const pin = $('.hx-pin', hx), fw = $('.hx-film', hx), grid = $('.hx-grid', hx), slot = $('.hx-slot', hx);
    // the film shrinks into the centre card only where three columns fit (1024px up); tablets in portrait and phones get the film, then
    // the paragraph and the logo (mobile pass, 8 Dec: at 768px the paragraph was squeezed into a 70px column and the logo cut off)
    const mq = matchMedia('(min-width: 1024px) and (min-height: 560px) and (prefers-reduced-motion: no-preference)');
    let live = false, S = null;
    // each shot's subject in the card (the user, 7 Dec night): the card shows only the middle of the wide film, so as the film
    // shrinks, the picture slides until the part of the shot that matters sits in the card. FOCUS is [cut time in s, subject x
    // (0 to 1 across the frame)] for the wide film's shots; the tall phone film is framed already, so it stays put.
    const FOCUS = [[0, .48], [3.8, .56], [4.23, .52], [6.4, .5], [10.73, .72], [13.4, .48], [15.23, .5], [17.4, .44], [20.43, .68], [24.2, .48], [27.57, .66], [31.1, .48], [34.47, .58]];
    const vid = $('video', fw); let fe = 0, fT = '';
    // phones (14 Dec): no pin. As the film scrolls away it draws in at the sides and rounds into a card, its picture drifting
    // slower than the page and its words lifting out; then the paragraph lights word by word as it rises, and the logo follows
    const phm = matchMedia('(max-width: 760px) and (prefers-reduced-motion: no-preference)'), said = $('.hx-said', hx);
    let ph = false, fh = 1;
    const sv = (n, v) => { const t = v.toFixed(4); if (hx['_' + n] !== t) { hx['_' + n] = t; hx.style.setProperty(n, t); } };
    const phUpd = () => {
      const H = innerHeight;
      sv('--e', clamp(scrollY / (fh * .85), 0, 1));
      const r = said.getBoundingClientRect(), sp = clamp((H * .86 - r.top) / (r.height + H * .28), 0, 1);
      sv('--sp', sp); hx.classList.toggle('pts', sp > .72);
    };
    const focus = () => {
      let s = 0;
      if (live && S && fe > 0) {
        const ar = vid && vid.videoWidth ? vid.videoWidth / vid.videoHeight : 16 / 9;
        if (ar > 1.2) {
          const t = vid && vid.readyState > 0 ? vid.currentTime : 0;
          let fx = FOCUS[0][1]; for (const [a, x] of FOCUS) if (t >= a) fx = x;
          const vw = Math.max(S.W, S.H * ar), lim = S.ins + (vw - S.W) / 2;
          s = clamp(-(fx - .5) * vw, -lim, lim) * fe;
        }
      }
      const v = s.toFixed(1) + 'px';
      if (v !== fT) { fT = v; fw.style.setProperty('--fx', v); }
    };
    if (vid) {
      if ('requestVideoFrameCallback' in vid) { const tick = () => { focus(); vid.requestVideoFrameCallback(tick); }; vid.requestVideoFrameCallback(tick); }
      else vid.addEventListener('timeupdate', focus);
      vid.addEventListener('seeked', focus);
    }
    const upd = () => {
      if (ph) return phUpd();
      if (!live || !S) return;
      const run = Math.max(hx.offsetHeight - S.H, 1), p = clamp(-hx.getBoundingClientRect().top / run, 0, 1);
      const e = easeIO(clamp(p / .38, 0, 1)), s = 1 + (S.sf - 1) * e;
      fw.style.transform = `translate3d(${((S.sx - S.sf * S.ins) * e).toFixed(2)}px, ${(S.sy * e).toFixed(2)}px, 0) scale(${s.toFixed(5)})`;
      fw.style.clipPath = `inset(0px ${(S.ins * e).toFixed(2)}px round ${(S.R * e / s).toFixed(2)}px)`;
      fe = e; focus();
      hx.style.setProperty('--hp', clamp(p / .12, 0, 1).toFixed(3));
      hx.style.setProperty('--go', clamp((p - .26) / .12, 0, 1).toFixed(3));
      hx.style.setProperty('--sp', clamp((p - .34) / .34, 0, 1).toFixed(4));
      hx.classList.toggle('past', p > .13);
      hx.classList.toggle('shrunk', e > .985);
      hx.classList.toggle('pts', p > .5);
      onScroll();
    };
    const measure = () => {
      live = mq.matches; hx.classList.toggle('live', live);
      ph = !live && phm.matches; hx.classList.toggle('ph', ph);
      if (!ph) ['--e', '--sp'].forEach(n => { hx.style.removeProperty(n); hx['_' + n] = null; });
      if (!live) { S = null; fe = 0; focus(); fw.style.transform = fw.style.clipPath = ''; hx.classList.remove('past', 'shrunk', 'pts');
        if (ph) { fh = fw.offsetHeight || innerHeight; phUpd(); }
        return; }
      const H = pin.clientHeight, W = pin.clientWidth, sf = slot.offsetHeight / H;
      S = { H, W, sf, sx: grid.offsetLeft + slot.offsetLeft, sy: grid.offsetTop + slot.offsetTop, ins: (W - slot.offsetWidth / sf) / 2,
        R: parseFloat(getComputedStyle(hx).getPropertyValue('--r')) || 22 };
      upd();
    };
    // keyboard: tabbing to the film card's tour pill before it has landed jumps to where the stage stands complete
    grid.addEventListener('focusin', () => {
      if (!live || !S) return;
      const run = hx.offsetHeight - S.H, r = hx.getBoundingClientRect();
      if (-r.top / run < .7) scrollTo({ top: r.top + scrollY + run * .74, behavior: 'instant' });
    });
    onScrollFrame(upd);
    addEventListener('resize', measure); mq.addEventListener && mq.addEventListener('change', measure);
    phm.addEventListener && phm.addEventListener('change', measure);
    measure(); if (d.fonts) d.fonts.ready.then(measure);
  }

  /* ---------- the baseline: the member stays in the middle of the page; one heading at a time on the left, small cards on the right ----------
     Live (pinned) above 1100px on screens at least 640px tall, without reduced motion: one progress value p (0 to 1 through the pinned
     scroll, eased toward the scroll position) picks the phase and sets the scan, the glow, the cards' flight into the AI pill and the
     member's flight into "Your plan" (--m). Otherwise the section simply stacks, complete. */
  const bj = $('[data-bj]');
  if (bj) {
    const pin = $('.bj-pin', bj), fig = $('.bj-fig', bj), phs = $$('.bj-ph', bj), cards = $$('.bj-c', bj), list = $('.bj-cards', bj);
    const marks = $$('.bj-mk', bj), ai = $('.bj-ai', bj), plan = $('.bj-plan', bj), slot = $('.bj-pf', bj), slots = $$('.bj-src i', bj);
    // where each phase starts in p: the intro, collecting, connecting, prioritising, preparing; then the plan takes the stage
    const PH = [0, .1, .47, .63, .79], PLAN = .855;
    const CARD = [[.13, .215], [.215, .345], [.345, .43]];        // each card: arrives (and works), done
    const SCAN = [.225, .33], FLY = [.47, .54], GLOW = [[.5, .61], [.79, .85]], MORPH = [.855, .93];
    const MY = marks.map(m => parseFloat(m.style.getPropertyValue('--my')) || 0);
    let live = false, top = 0, run = 1, pT = 0, pS = 0, raf = 0;
    const seg = (p, a, b) => clamp((p - a) / (b - a), 0, 1);
    const set = (el, n, v) => { const s = v.toFixed(4); if (el['_' + n] !== s) { el['_' + n] = s; el.style.setProperty(n, s); } };

    const apply = p => {
      const ph = p >= PLAN ? 5 : PH.reduce((a, t, i) => p >= t ? i : a, 0);
      phs.forEach((el, i) => { el.classList.toggle('on', i === ph); el.classList.toggle('past', i < ph); });
      cards.forEach((c, i) => {
        c.classList.toggle('in', p >= CARD[i][0]);
        c.classList.toggle('act', p >= CARD[i][0] && p < CARD[i][1]);
        c.classList.toggle('done', p >= CARD[i][1]);
      });
      const sc = seg(p, SCAN[0], SCAN[1]);
      set(bj, '--scan', sc);
      set(bj, '--sv', Math.min(seg(p, SCAN[0] - .008, SCAN[0]), 1 - seg(p, SCAN[1], SCAN[1] + .012)));
      marks.forEach((m, i) => m.classList.toggle('seen', p >= SCAN[0] && sc >= MY[i] && p < PH[2]));
      set(bj, '--fly', easeIO(seg(p, FLY[0], FLY[1])));
      set(bj, '--cp', seg(p, PH[2], PLAN));
      const g = p < .7 ? seg(p, GLOW[0][0], GLOW[0][1]) : seg(p, GLOW[1][0], GLOW[1][1]);
      set(bj, '--glow', g); set(bj, '--gv', Math.sin(Math.PI * g));
      bj.classList.toggle('gen', p >= PH[2] && p < PLAN);
      bj.classList.toggle('ai', p >= PH[2] + .015 && p < PLAN);
      bj.dataset.say = p >= PH[4] ? 2 : p >= PH[3] ? 1 : 0;
      const m = easeIO(seg(p, MORPH[0], MORPH[1]));
      set(bj, '--m', m);
      bj.classList.toggle('plan', m > 0);
    };

    const frame = () => {
      raf = 0;
      pS += (pT - pS) * .14;
      if (Math.abs(pT - pS) < .0004) pS = pT;
      apply(pS);
      if (pS !== pT) raf = requestAnimationFrame(frame);
    };
    const onScroll = () => {
      if (!live) return;
      pT = clamp((scrollY - top) / run, 0, 1);
      if (!raf) raf = requestAnimationFrame(frame);
    };

    // where things fly: each card into its slot on the AI pill; the member into the plan's photo (all from layout, before any transform)
    const fit = () => {
      const W = pin.clientWidth, H = pin.clientHeight;
      const ax = ai.offsetLeft - ai.offsetWidth / 2, ay = ai.offsetTop;
      const lx = list.offsetLeft, ly = list.offsetTop - list.offsetHeight / 2;
      cards.forEach((c, i) => {
        const t = slots[i] || ai, tx = t === ai ? ai.offsetLeft : ax + t.offsetLeft + t.offsetWidth / 2;
        const ty = t === ai ? ay + ai.offsetHeight / 2 : ay + t.offsetTop + t.offsetHeight / 2;
        c.style.setProperty('--fx', (tx - (lx + c.offsetLeft + c.offsetWidth / 2)).toFixed(1));
        c.style.setProperty('--fy', (ty - (ly + c.offsetTop + c.offsetHeight / 2)).toFixed(1));
      });
      const fw = fig.offsetWidth, fh = fig.offsetHeight;
      const sx = plan.offsetLeft - plan.offsetWidth / 2 + slot.offsetLeft, sy = plan.offsetTop - plan.offsetHeight / 2 + slot.offsetTop;
      bj.style.setProperty('--dx', (sx - (W / 2 - .507 * fw)).toFixed(1));
      bj.style.setProperty('--dy', (sy - (H - fh)).toFixed(1));
      bj.style.setProperty('--fs', (slot.offsetHeight / fh).toFixed(4));
    };

    const clear = () => {
      ['on', 'past'].forEach(k => phs.forEach(el => el.classList.remove(k)));
      ['in', 'act', 'done'].forEach(k => cards.forEach(c => c.classList.remove(k)));
      marks.forEach(m => m.classList.remove('seen'));
      ['gen', 'ai', 'plan'].forEach(k => bj.classList.remove(k));
      ['--scan', '--sv', '--fly', '--cp', '--glow', '--gv', '--m', '--dx', '--dy', '--fs'].forEach(n => { bj.style.removeProperty(n); bj['_' + n] = null; });
      delete bj.dataset.say;
    };

    const measure = () => {
      const want = !RM && innerWidth >= 1100 && innerHeight >= 640;
      if (want !== live) { live = want; bj.classList.toggle('live', live); if (!live) clear(); }
      if (!live) return;
      top = bj.getBoundingClientRect().top + scrollY; run = Math.max(1, bj.offsetHeight - innerHeight);
      fit();
      pT = pS = clamp((scrollY - top) / run, 0, 1); apply(pS);
    };

    // keyboard: focus inside the plan before it has risen jumps to where it stands complete
    bj.addEventListener('focusin', ev => {
      if (!live || !plan.contains(ev.target) || pS >= MORPH[1]) return;
      scrollTo({ top: top + (MORPH[1] + .02) * run, behavior: 'instant' });
    });

    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', measure);
    measure();
    if (d.fonts) d.fonts.ready.then(measure);
    addEventListener('load', measure);
  }

  /* ---------- short loops that only run on screen ---------- */
  $$('[data-loop]').forEach(b => {
    const v = $('video', b); if (!v || RM || !('IntersectionObserver' in window)) return;
    v.addEventListener('playing', () => b.classList.add('on'));
    new IntersectionObserver(es => {
      if (es[0].isIntersecting) { if (!v.getAttribute('src')) v.src = v.dataset.src; playSafe(v); } else v.pause();
    }, { rootMargin: '120px 0px' }).observe(b);
  });

  /* ---------- member stories: arrows, drag ---------- */
  const rail = $('[data-rail]');
  if (rail) {
    const sec = rail.closest('section');
    const prev = $('[data-rail-prev]', sec), next = $('[data-rail-next]', sec);
    const upd = () => {
      const max = rail.scrollWidth - rail.clientWidth - 2;
      if (prev) prev.disabled = rail.scrollLeft <= 2;
      if (next) next.disabled = rail.scrollLeft >= max;
    };
    const step = () => {
      const c = $('.sc', rail); if (!c) return rail.clientWidth * .8;
      const w = c.getBoundingClientRect().width + 16;
      return w * Math.max(1, Math.floor(rail.clientWidth / w) - 1);
    };
    prev && prev.addEventListener('click', () => rail.scrollBy({ left: -step(), behavior: RM ? 'auto' : 'smooth' }));
    next && next.addEventListener('click', () => rail.scrollBy({ left: step(), behavior: RM ? 'auto' : 'smooth' }));
    rail.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd);
    let drag = null;
    rail.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse' && e.button === 0) drag = { x: e.clientX, l: rail.scrollLeft, on: false }; });
    addEventListener('pointermove', e => {
      if (!drag) return; const dx = e.clientX - drag.x;
      if (!drag.on && Math.abs(dx) > 6) { drag.on = true; rail.classList.add('drag'); }
      if (drag.on) { e.preventDefault(); rail.scrollLeft = drag.l - dx; }
    });
    addEventListener('pointerup', () => { if (drag && drag.on) setTimeout(() => rail.classList.remove('drag'), 0); drag = null; });
    rail.addEventListener('click', e => { if (rail.classList.contains('drag')) { e.preventDefault(); e.stopPropagation(); } }, true);
    rail.addEventListener('dragstart', e => e.preventDefault());
    upd();
  }

  /* ---------- story player (Cureocity's own Vimeo videos) ---------- */
  if ($('[data-vimeo]') || $('[data-film-open]')) {
    const vb = d.createElement('div');
    vb.className = 'vbox'; vb.setAttribute('role', 'dialog'); vb.setAttribute('aria-modal', 'true'); vb.setAttribute('aria-labelledby', 'vbox-t');
    vb.innerHTML = `<div class="scrim" data-vclose></div><div class="vpanel"><div class="vframe"></div><div class="vbar"><p class="vtitle" id="vbox-t"></p><button type="button" class="vx" data-vclose>${ICON.x}Close</button></div></div>`;
    d.body.appendChild(vb);
    const frame = $('.vframe', vb), title = $('.vtitle', vb), xb = $('.vx', vb);
    let back = null, t = 0, paused = [];
    const open = (id, ttl, from, film) => {
      if (!film && !/^\d+$/.test(id)) return;
      clearTimeout(t); back = from;
      title.textContent = ttl || 'Cureocity video';
      paused = $$('video').filter(v => !v.paused); paused.forEach(v => v.pause());
      vb.classList.toggle('wide', !!film);
      frame.innerHTML = film ? `<video src="${film}" controls autoplay muted playsinline aria-label="${esc(ttl)}"></video>`
        : `<iframe src="https://player.vimeo.com/video/${id}?autoplay=1&title=0&byline=0&portrait=0&dnt=1" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen title="${esc(ttl || 'Cureocity video')}"></iframe>`;
      vb.classList.add('open'); d.body.style.overflow = 'hidden'; xb.focus();
    };
    const close = () => {
      if (!vb.classList.contains('open')) return;
      vb.classList.remove('open'); d.body.style.overflow = '';
      t = setTimeout(() => { frame.innerHTML = ''; }, 450);
      paused.forEach(v => playSafe(v)); paused = [];
      if (back) back.focus();
    };
    d.addEventListener('click', e => {
      const b = e.target.closest('[data-vimeo]'); if (b) { e.preventDefault(); open(b.dataset.vimeo, b.dataset.title, b); return; }
      const fo = e.target.closest('[data-film-open]');
      if (fo) { e.preventDefault(); open(null, 'Inside the hub · Panampilly Nagar, Kochi', fo, innerWidth * (devicePixelRatio || 1) > 1500 ? '/assets/video/film-1080.mp4' : '/assets/video/film-720.mp4'); return; }
      if (e.target.closest('[data-vclose]')) close();
    });
    d.addEventListener('keydown', e => {
      if (!vb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') { e.preventDefault(); (d.activeElement === xb ? ($('iframe, video', vb) || xb) : xb).focus(); }
    });
  }

  /* ---------- inside a real Fitness Assessment: chapters ---------- */
  const af = $('[data-afilm]');
  if (af) {
    const v = $('video', af), pb = $('[data-af-play]', af), now = $('[data-af-now]', af);
    const chs = $$('.af-ch button');
    let userPaused = false, ended = false, raf = 0;
    const paint = () => {
      const t = v.currentTime;
      chs.forEach(b => {
        const a = +b.dataset.t, e = +b.dataset.end, on = t >= a && t < e;
        b.classList.toggle('on', on);
        if (on) { b.setAttribute('aria-current', 'step'); const n = $('b', b).textContent; if (now.textContent !== n) now.textContent = n; }
        else b.removeAttribute('aria-current');
        b.style.setProperty('--p', t >= e ? 1 : on ? ((t - a) / (e - a)).toFixed(3) : 0);
      });
    };
    const loop = () => { paint(); if (!v.paused) raf = requestAnimationFrame(loop); };
    v.addEventListener('play', () => { ended = false; af.classList.add('playing'); cancelAnimationFrame(raf); loop(); });
    v.addEventListener('pause', () => { af.classList.remove('playing'); paint(); });
    v.addEventListener('ended', () => { ended = true; now.textContent = ''; });
    v.addEventListener('seeked', paint);
    pb.addEventListener('click', () => { if (v.paused) { userPaused = false; playSafe(v); } else { userPaused = true; v.pause(); } });
    chs.forEach(b => b.addEventListener('click', () => { userPaused = false; v.currentTime = +b.dataset.t; playSafe(v); paint(); }));
    if (!RM && 'IntersectionObserver' in window) new IntersectionObserver(es => {
      const vis = es[0].isIntersecting;
      if (vis && !userPaused && !ended && v.paused) playSafe(v);
      else if (!vis && !v.paused) v.pause();
    }, { threshold: .5 }).observe(af);
  }

  /* ---------- your best starts here: on the weight loss card the weight line draws down through its weigh-ins while "32 lbs"
     counts up, once, when the card is well in view (only if it starts below the fold, so nothing on screen blinks out) ---------- */
  const bsd = $('[data-bs-drop]');
  if (bsd && !RM && 'IntersectionObserver' in window && bsd.getBoundingClientRect().top > innerHeight * .9) {
    const b = $('.bs-lbs b', bsd), v = +b.dataset.v, io3 = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
    bsd.classList.add('anim'); b.textContent = '0';
    const io = new IntersectionObserver(es => {
      if (!es[0].isIntersecting) return;
      io.disconnect(); bsd.classList.add('go');
      const t0 = performance.now() + 250, D = 1600;
      const tick = now => {
        const k = clamp((now - t0) / D, 0, 1), s = String(Math.round(v * io3(k)));
        if (b.textContent !== s) b.textContent = s;
        if (k < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, { threshold: .55 });
    io.observe(bsd.closest('.bs-card'));
  }

  /* ---------- your best starts here, the Orb card: a conversation with Orb rises out of the member's phone, as on the Orb
     website's hero (the same script). Each message leaves the phone as it lights up, and the thread climbs above it; older
     messages shrink, dim and blur away. It runs only while the card is on screen. With reduced motion the last exchange
     stands still; without JavaScript the card is just the photo. ---------- */
  const bw = $('.bs-wide');
  if (bw) {
    const thread = $('.bs-thread', bw), glow = $('.bs-glow', bw), man = $('.bs-cut', bw), pill = $('.bs-pill', bw);
    const PH = { x: .493, top: .36 };                                // the phone's top edge, as a share of the photo
    const SV = {
      mic: '<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>',
      check: '<svg viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
      bell: '<svg viewBox="0 0 24 24"><path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10 20.5a2 2 0 0 0 4 0"/></svg>'
    };
    const SCRIPT = [
      { who: 'you', voice: '0:04', text: '“Veg bowl for lunch”' },
      { who: 'orb', icon: 'check', k: 'Lunch logged', v: 'Veg bowl · 600 kcal' },
      { who: 'you', text: 'Long day. I only have 15 min tonight.' },
      { who: 'orb', text: 'No problem. Today’s workout is now 15 min, at home.' },
      { who: 'orb', icon: 'bell', k: 'Check-in', v: 'Before you train' }
    ];
    let geo = null, seen = false;
    const bars = n => Array.from({ length: n }, (_, j) => `<i style="height:${Math.round(35 + Math.abs(Math.sin(j * 1.9)) * 65)}%;animation-delay:${(-j * .09).toFixed(2)}s"></i>`).join('');
    const body = m => m.typing ? '<span class="av"></span><span class="dots"><i></i><i></i><i></i></span>'
      : m.who === 'you' ? (m.voice ? `<span class="vo">${SV.mic}<span class="wv">${bars(14)}</span><span class="dur">${m.voice}</span></span><span class="t">${m.text}</span>` : `<span class="t">${m.text}</span>`)
      : m.icon ? `<span class="ok">${SV[m.icon]}</span><span><span class="k">${m.k}</span><span class="v">${m.v}</span></span>`
      : `<span class="av"></span><span class="t">${m.text}</span>`;
    const measure = () => {
      const W = bw.clientWidth, H = bw.clientHeight, mw = man.offsetWidth, mh = man.offsetHeight;
      const px = man.offsetLeft + mw * PH.x, pt = man.offsetTop + mh * PH.top;
      const stacked = mw > W * .9;                                     // phones: the photo spans the card, under the pill
      geo = { W, px, pt, gap: mw * .03, base: pt + mh * .01, top: stacked ? pill.offsetTop + pill.offsetHeight + 10 : 6 };
      glow.style.left = px + 'px'; glow.style.top = (pt + mh * .02) + 'px';
    };
    const retire = el => { el.classList.add('out'); setTimeout(() => el.remove(), 900); };
    const layout = () => {
      if (!geo) measure();
      const g = geo, list = $$('.bs-msg:not(.out)', thread).reverse();
      let y = g.base;
      list.forEach((el, age) => {
        const w = el.offsetWidth, h = el.offsetHeight; y -= h;
        const x = clamp(el.classList.contains('you') ? g.px + g.gap - w : g.px - g.gap, 8, g.W - 8 - w);
        el.style.transform = `translate(${x}px, ${y}px) scale(${[1, .97, .94, .91][age] || .9})`;
        el.style.setProperty('--o', [1, .92, .62, .3][age] ?? 0);
        el.style.setProperty('--b', ([0, 0, 1, 2.5][age] ?? 3) + 'px');
        if (age > 3 || y < g.top) retire(el);
        y -= 7;
      });
    };
    const add = m => {
      if (!geo) measure();
      const el = d.createElement('div'); el.className = 'bs-msg ' + m.who; el.innerHTML = body(m);
      thread.appendChild(el);
      el.style.transition = 'none';
      el.style.transform = `translate(${geo.px - el.offsetWidth / 2}px, ${geo.pt - el.offsetHeight / 2 + 14}px) scale(.3)`;
      el.getBoundingClientRect(); el.style.transition = '';
      el.classList.add('show'); layout(); return el;
    };
    // a wait that only counts down while the card is on screen (and naps between checks while it is not)
    const wait = ms => new Promise(res => { let left = ms, last = performance.now();
      const step = () => { const now = performance.now(); if (seen) left -= Math.min(now - last, 100); last = now;
        if (left <= 0) res(); else if (seen) requestAnimationFrame(step); else setTimeout(step, 250); };
      requestAnimationFrame(step); });
    const flash = () => { glow.classList.remove('flash'); void glow.offsetWidth; glow.classList.add('flash'); };
    const converse = async () => {
      await wait(900);
      for (let i = 0; ; i++) {
        const m = SCRIPT[i % SCRIPT.length];
        if (m.who === 'you') { flash(); add(m); await wait(1900); }
        else {
          await wait(600);
          flash(); const t = add({ who: 'orb', typing: true });
          await wait(1200); t.innerHTML = body(m); layout(); await wait(2600);
        }
        if (i % SCRIPT.length === SCRIPT.length - 1) await wait(1200);
      }
    };
    // phones (16 Dec): the card shows the Orb app instead of the member, so this thread rests there
    const am = matchMedia('(max-width: 700px)');
    let vis = false;
    const look = () => { seen = vis && !am.matches; };
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { vis = e.isIntersecting; look(); }, { threshold: .3 }).observe(bw);
    else vis = true;
    look(); am.addEventListener('change', look);
    if (RM) { [SCRIPT[2], SCRIPT[3]].forEach(add); }
    else converse();
    if ('ResizeObserver' in window) new ResizeObserver(() => { measure(); layout(); }).observe(bw);

    /* phones: the Orb app on the card (the user, 16 Dec). A question is typed into "Ask anything…" and sent; Orb thinks, says what it
       connected and answers. The first exchange is already on the screen; two more follow, then the screen clears and it begins
       again. It runs only while the card is on screen. With reduced motion the first exchange stands. */
    const app = $('.bs-app', bw);
    if (app && !RM && 'animate' in Element.prototype) {
      const chat = $('.bs-chat', app), ask = $('.bs-ask', app), ty = $('.bs-ty', app);
      const on = () => vis && am.matches;
      const CHAT = [
        { q: 'Why do I feel so tired today?', k: 'Connected 7 health signals', s: 'Worked across your health data', a: 'Late dinner and low recovery yesterday are the most likely reasons.' },
        { q: 'What should I do today?', k: 'Planning', s: 'Worked across your health data', a: 'Try a lighter workout, 2.5 L of water and finish dinner before 8:30 PM.' },
        { q: 'Long day. I only have 15 min tonight.', k: 'Plan updated', s: 'Your coach’s plan, made to fit', a: 'No problem. Today’s workout is now 15 min, at home.' }
      ];
      const pause = ms => new Promise(res => { let left = ms, last = performance.now();
        const step = () => { const now = performance.now(); if (on()) left -= Math.min(now - last, 100); last = now;
          if (left <= 0) res(); else if (on()) requestAnimationFrame(step); else setTimeout(step, 250); };
        requestAnimationFrame(step); });
      const node = (tag, cls, html) => { const e = d.createElement(tag); e.className = cls; e.innerHTML = html; return e; };
      // a change to the thread: what was there glides up to make room (FLIP), and what has gone well above the fade leaves
      const grow = fn => {
        const kids = [...chat.children], was = kids.map(k => k.getBoundingClientRect().top);
        fn();
        kids.forEach((k, i) => { const dy = was[i] - k.getBoundingClientRect().top;
          if (Math.abs(dy) > .5) k.animate([{ transform: `translate3d(0, ${dy}px, 0)` }, { transform: 'none' }], { duration: 700, easing: 'cubic-bezier(.16, 1, .3, 1)' }); });
        while (chat.children.length > 5) chat.firstElementChild.remove();
      };
      const clear = async () => { chat.classList.add('bs-clear'); await pause(650); chat.replaceChildren(); chat.classList.remove('bs-clear'); await pause(450); };
      const talk = async () => {
        await pause(1600);
        for (let i = 1; ; i++) {
          if (i === CHAT.length) { await pause(1200); await clear(); i = 0; }
          const m = CHAT[i];
          ask.classList.add('typ'); ty.textContent = '';
          await pause(380);
          for (let c = 1; c <= m.q.length; c++) { ty.textContent = m.q.slice(0, c); await pause(m.q[c - 1] === ' ' ? 70 : 38); }
          await pause(460);
          ask.classList.remove('typ'); ty.textContent = '';
          grow(() => chat.appendChild(node('p', 'bs-q bs-new', m.q)));
          await pause(700);
          const a = node('div', 'bs-a bs-new', '<p class="bs-k think"><b>Connecting your health signals</b><span>Orb is reading your data</span></p>');
          grow(() => chat.appendChild(a));
          await pause(1700);
          const k = $('.bs-k', a); k.classList.remove('think'); k.innerHTML = `<b>${m.k}</b><span>${m.s}</span>`;
          grow(() => a.appendChild(node('p', 'bs-r bs-new', m.a)));
          await pause(3000);
        }
      };
      talk();
    }
  }

  /* ---------- the hub in numbers: one row of figures drifting slowly left, its ends fading out (CSS); the figure nearest the
     middle turns ink. Three copies of the row, so it loops without a seam; it runs only while on screen, holds still under a mouse,
     and with reduced motion stands still and centred (only the first copy shows). ---------- */
  const nms = $('[data-nums]');
  if (nms) {
    const vp = $('.nms-vp', nms), tr = $('.nms-tr', nms), cp = $('.nms-cp', nms), its = $$('.nm', nms);
    const mark = () => {
      const r = vp.getBoundingClientRect(), mid = r.left + r.width / 2;
      let best = null, bd = Infinity;
      for (const it of its) {
        const b = it.getBoundingClientRect(); if (!b.width) continue;
        const dd = Math.abs(b.left + b.width / 2 - mid); if (dd < bd) { bd = dd; best = it; }
      }
      for (const it of its) it.classList.toggle('on', it === best);
    };
    if (RM) { nms.classList.add('still'); mark(); addEventListener('resize', mark, { passive: true }); }
    else {
      let x = 0, last = 0, run = false, hold = false, raf = 0, w = cp.offsetWidth;
      const tick = now => {
        raf = 0; if (!run) return;
        const dt = Math.min(50, now - (last || now)); last = now;
        if (!hold) { x -= dt * .032; if (w && x <= -w) x += w; tr.style.transform = 'translate3d(' + x.toFixed(2) + 'px,0,0)'; mark(); }
        raf = requestAnimationFrame(tick);
      };
      const go = on => { run = on; last = 0; if (on && !raf) raf = requestAnimationFrame(tick); };
      if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => go(e.isIntersecting)).observe(vp); else go(true);
      vp.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hold = true; });
      vp.addEventListener('pointerleave', () => { hold = false; });
      if ('ResizeObserver' in window) new ResizeObserver(() => { w = cp.offsetWidth; }).observe(cp);
      mark();
    }
  }

  /* ---------- one team, one picture of you: the pills rise onto the people one by one when the photo comes into view (only if it
     started below the fold, and not with reduced motion) ---------- */
  // built by doctors: the two portraits open upwards once in view, then drift a little apart as the page scrolls (the Orb site's design)
  const bd = $('[data-bd]');
  if (bd) {
    if (RM || !('IntersectionObserver' in window)) bd.classList.add('in');
    else {
      const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); bd.classList.add('in'); } }, { threshold: .2 });
      io.observe(bd);
      const drs = $$('.bd-dr', bd); let tk = false;
      const drift = () => { tk = false; const r = bd.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
        const t = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;  // -1..1 across the screen
        drs.forEach((d, k) => d.style.setProperty('--py', (t * (k ? -28 : 18)).toFixed(1) + 'px')); };
      addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(drift); } }, { passive: true }); drift();
    }
  }

  // the hub closes at 9: the three cards rise one by one when they come into view
  const ob = $('[data-ob]');
  if (ob && 'IntersectionObserver' in window && !RM && ob.getBoundingClientRect().top > innerHeight * .8) {
    ob.classList.add('anim');
    const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); ob.classList.add('go'); } }, { threshold: .25 });
    io.observe(ob);
  }

  const tp = $('[data-tp]');
  if (tp && 'IntersectionObserver' in window && !RM && tp.getBoundingClientRect().top > innerHeight * .8) {
    tp.classList.add('anim');
    const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { io.disconnect(); tp.classList.add('go'); } }, { threshold: .4 });
    io.observe(tp);
  }
  // one health ecosystem: on hover each glass card tilts toward the pointer and a soft light follows it (mouse only, not with
  // reduced motion); the pills only take the light
  if (tp && !RM && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    $$('.tp-d, .tp-pill', tp).forEach(c => {
      const tilt = c.classList.contains('tp-d');
      c.addEventListener('pointermove', e => {
        const r = c.getBoundingClientRect(), x = clamp((e.clientX - r.left) / r.width, 0, 1) - .5, y = clamp((e.clientY - r.top) / r.height, 0, 1) - .5;
        c.style.setProperty('--mx', ((x + .5) * 100).toFixed(1) + '%');
        c.style.setProperty('--my', ((y + .5) * 100).toFixed(1) + '%');
        if (tilt) {
          c.style.setProperty('--ax', (-y).toFixed(3)); c.style.setProperty('--ay', x.toFixed(3));
          c.style.setProperty('--ang', (Math.hypot(x, y) * 16).toFixed(2) + 'deg');
        }
      });
      c.addEventListener('pointerleave', () => { c.style.setProperty('--ang', '0deg'); });
    });
  }
  // one health ecosystem: the heart-rate card ticks gently while the photo is on screen (not with reduced motion)
  const hrb = tp && $('[data-hr]', tp);
  if (hrb && !RM && 'IntersectionObserver' in window) {
    let seenHr = false, hr = 142;
    new IntersectionObserver(([e]) => { seenHr = e.isIntersecting; }).observe(tp);
    setInterval(() => { if (!seenHr || document.hidden) return; hr = clamp(hr + Math.round(Math.random() * 4 - 2), 138, 148); hrb.textContent = hr; }, 1600);
  }


  /* ---------- we're near you: the town rises outward from the hub when the map comes into view (not with reduced motion);
     where the map is wider than the screen it scrolls sideways, and starts on the hub ---------- */
  const nb = $('[data-nb]');
  if (nb) {
    const sc = $('.nb-scroll', nb), map = $('.nb-map', nb), hub = $('.nb-pin.hub', nb);
    let lastW = 0;
    const centre = () => {
      const w = sc.clientWidth; if (!w || w === lastW) return; lastW = w;
      const over = map.offsetWidth - w;
      if (over > 4) sc.scrollLeft = clamp(hub.offsetLeft - w / 2, 0, over);
    };
    centre(); addEventListener('resize', centre);
    if (!RM && 'IntersectionObserver' in window) {
      nb.classList.add('arm');
      let touched = false;
      ['pointerdown', 'touchstart', 'wheel'].forEach(t => sc.addEventListener(t, () => { touched = true; }, { passive: true }));
      // phones (14 Dec): once the town has risen, the map glides 56px and back, to say it moves under your finger
      const hint = () => {
        const over = map.offsetWidth - sc.clientWidth, x0 = sc.scrollLeft;
        if (touched || over < 40) return;
        const A = (x0 + 60 <= over ? 1 : -1) * Math.min(56, over / 2), t0 = performance.now();
        const step = now => {
          if (touched) return;
          const k = Math.min(1, (now - t0) / 1700);
          sc.scrollLeft = x0 + A * Math.sin(Math.PI * easeIO(k));
          if (k < 1) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
      };
      const io = new IntersectionObserver(es => {
        if (!es[0].isIntersecting) return;
        io.disconnect(); requestAnimationFrame(() => nb.classList.add('go'));
        if (phone.matches) setTimeout(hint, 1300);
      }, { threshold: .3 });
      io.observe(map);
    }
  }

  /* ---------- join Kochi's top 1%: each row's word is placed at its row's --x across the screen, and the rows drift a little as
     the page scrolls (alternate rows in opposite directions, eased); with reduced motion they stay put. The photos open from the
     words the first time the wall comes into view, if it started below the fold. ---------- */
  const cw = $('[data-cw]');
  if (cw) {
    const rows = $$('.cw-row', cw);
    let base = [], W = 0, cur = 0, tgt = 0, raf = 0;
    const paint = () => rows.forEach((r, k) => {
      const x = base[k] + (k % 2 ? -1 : 1) * cur * W * .045;
      r.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
    });
    const measure = () => {
      W = cw.clientWidth;
      base = rows.map(r => {
        const w = $('.cw-w', r), x = parseFloat(getComputedStyle(r).getPropertyValue('--x')) || .5;
        return x * W - (w.offsetLeft + w.offsetWidth / 2);
      });
      cw.classList.add('live'); paint();
    };
    const want = () => { const b = cw.getBoundingClientRect(); return clamp((b.top + b.height / 2 - innerHeight / 2) / innerHeight, -1.2, 1.2); };
    const frame = () => { cur += (tgt - cur) * .09; paint(); raf = Math.abs(tgt - cur) > .0004 ? requestAnimationFrame(frame) : 0; };
    measure();
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(measure);
    let rz = 0; addEventListener('resize', () => { cancelAnimationFrame(rz); rz = requestAnimationFrame(measure); });
    if (!RM) {
      cur = tgt = want(); paint();
      addEventListener('scroll', () => { tgt = want(); if (!raf) raf = requestAnimationFrame(frame); }, { passive: true });
      if ('IntersectionObserver' in window && cw.getBoundingClientRect().top > innerHeight * .8) {
        cw.classList.add('anim');
        const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect(); requestAnimationFrame(() => cw.classList.add('go')); }, { threshold: .15 });
        io.observe($('.cw-wall', cw));
      }
    }
  }

  // Home's last section: the words, then the person, rise in once it comes into view (only if it started below the fold, and not
  // with reduced motion)
  const fc = $('[data-fc]');
  if (fc && !RM && 'IntersectionObserver' in window && fc.getBoundingClientRect().top > innerHeight * .8) {
    fc.classList.add('anim');
    const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect(); requestAnimationFrame(() => fc.classList.add('go')); }, { threshold: .25 });
    io.observe(fc);
  }

  /* ---------- the hub, floor by floor ----------
     Live (pinned) above 900px on screens at least 600px tall, without reduced motion: one eased scroll value raises each floor
     over the last (--t) and covers the one below (--o); --fe (0 to 4) rolls the name and cross-fades the line and side block.
     Only the floor on screen (and the one rising) plays, and a floor's film loads only when it is next. Stacked otherwise:
     each floor plays while half of it is in view. With reduced motion the films never load; the stills stay. */
  const fl = $('[data-floors]');
  if (fl) {
    const pin = $('.fl-pin', fl), fs = $$('.fl-f', fl), N = fs.length;
    const vids = fs.map(f => $('video', f));
    // live starts unknown, so the first measure sets up whichever mode applies
    let live = null, top = 0, run = 1, pT = 0, pS = 0, raf = 0, cur = -1, near = false;
    const want = new Set();
    const set = (el, n, v) => { const s = v.toFixed(4); if (el['_' + n] !== s) { el['_' + n] = s; el.style.setProperty(n, s); } };
    if (RM) fl.classList.add('still');
    vids.forEach(v => v.addEventListener('playing', () => v.classList.add('ready'), { once: true }));
    const load = i => {
      const v = vids[i];
      if (!v || RM || v.getAttribute('src')) return;
      v.src = v.dataset.src + (innerWidth * Math.min(devicePixelRatio || 1, 2) > 1500 ? '-1920.mp4' : '-1280.mp4');
      v.preload = 'auto';
    };
    const sync = () => vids.forEach((v, i) => {
      if (!RM && near && want.has(i)) { load(i); if (v.paused) { const pr = v.play(); if (pr) pr.catch(() => {}); } }
      else if (!v.paused) v.pause();
    });

    const apply = p => {
      const f = clamp(p * (N - .4) - .3, 0, N - 1);
      const ts = fs.map((_, i) => i === 0 ? 1 : easeIO(clamp((f - (i - 1) - .18) / .64, 0, 1)));
      const fe = ts.reduce((s, t, i) => s + (i ? t : 0), 0);
      fs.forEach((el, i) => {
        const o = i < N - 1 ? ts[i + 1] : 0;
        set(el, '--t', ts[i]); set(el, '--o', o);
        el.style.visibility = ts[i] <= 0 || o >= 1 ? 'hidden' : '';
      });
      set(pin, '--fe', fe);
      cur = Math.round(fe);
      want.clear(); want.add(Math.floor(fe)); if (fe % 1 > .002) want.add(Math.ceil(fe));
      if (near) load(Math.min(N - 1, Math.floor(fe) + 1));
      sync();
    };

    const frame = () => {
      raf = 0;
      pS += (pT - pS) * .14;
      if (Math.abs(pT - pS) < .0004) pS = pT;
      apply(pS);
      if (pS !== pT) raf = requestAnimationFrame(frame);
    };
    addEventListener('scroll', () => { if (!live) return; pT = clamp((scrollY - top) / run, 0, 1); if (!raf) raf = requestAnimationFrame(frame); }, { passive: true });

    // stacked: a floor plays while half of it is on screen
    const each = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(en => {
      if (live) return;
      const i = fs.indexOf(en.target);
      if (en.isIntersecting) want.add(i); else want.delete(i);
      sync();
    }), { threshold: .5 }) : null;
    // either way, nothing loads until the section is near
    if ('IntersectionObserver' in window) new IntersectionObserver(es => { near = es[0].isIntersecting; if (near && live) load(Math.max(0, cur)); sync(); }, { rootMargin: '60% 0px' }).observe(fl);
    else near = true;

    const measure = () => {
      const w = !RM && innerWidth > 900 && innerHeight >= 600;
      if (w !== live) {
        live = w; fl.classList.toggle('live', live); want.clear();
        if (live) { if (each) each.disconnect(); }
        else {
          fs.forEach(el => { ['--t', '--o'].forEach(n => { el.style.removeProperty(n); el['_' + n] = null; }); el.style.visibility = ''; });
          pin.style.removeProperty('--fe'); pin['_--fe'] = null; cur = -1;
          if (each) fs.forEach(el => each.observe(el));
        }
      }
      if (live) { top = fl.getBoundingClientRect().top + scrollY; run = Math.max(1, fl.offsetHeight - innerHeight); pT = pS = clamp((scrollY - top) / run, 0, 1); apply(pS); }
      else sync();
    };

    addEventListener('resize', measure);
    measure();
    addEventListener('load', measure);
  }

  /* ---------- phones (the phone motion pass, 14 Dec) ---------- */
  // press: a card or row you touch settles in a little (after 70ms, so a scroll that starts on it does not flash) and springs back
  // as you let go; a quick tap still gets a short press. Buttons have their own :active.
  const PRESS = 'a.bs-card, a.bs-wide, a.gl-c, a.goal, a.ct-row, a.gbadge, .sc-b, .cw-t, .fq-q > summary, .hx-play';
  if (!RM && 'animate' in Element.prototype) {
    const EZ = 'cubic-bezier(.16, 1, .3, 1)';
    let el = null, tm = 0, held = false;
    const go = () => { held = true; el.animate([{ scale: 1 }, { scale: .97 }], { duration: 160, easing: EZ, fill: 'forwards' }); };
    const end = tap => {
      clearTimeout(tm); if (!el) return;
      el.getAnimations().forEach(a => a.cancel());
      el.animate(held ? [{ scale: .97 }, { scale: 1 }] : tap ? [{ scale: 1 }, { scale: .975, offset: .3 }, { scale: 1 }] : [{ scale: 1 }], { duration: tap && !held ? 320 : 460, easing: EZ });
      el = null; held = false;
    };
    addEventListener('pointerdown', e => {
      if (e.pointerType !== 'touch') return;
      const t = e.target.closest(PRESS); if (!t) return;
      end(false); el = t; tm = setTimeout(go, 70);
    }, { passive: true });
    addEventListener('pointerup', () => end(true), { passive: true });
    addEventListener('pointercancel', () => end(false), { passive: true });
  }

  // swipe rows: on phones the card beside the one in place sits a little smaller, and grows as it slides in
  if (!RM) $$('.rail, .tiers, .ob-cards, .fl-list').forEach(sc => {
    const its = [...sc.children]; if (its.length < 2) return;
    let on = false, offs = [], step = 1, pend = false;
    const paint = () => {
      pend = false; if (!on) return;
      const x = sc.scrollLeft;
      its.forEach((it, i) => { const sx = (offs[i] - offs[0] - x) / step, k = Math.min(Math.abs(sx), 1);
        it.style.scale = (1 - .05 * k).toFixed(4); it.style.setProperty('--sx', Math.max(-1, Math.min(1, sx)).toFixed(3)); });
    };
    const measure = () => {
      on = phone.matches && sc.scrollWidth > sc.clientWidth + 4;
      if (!on) { its.forEach(it => { it.style.scale = ''; it.style.removeProperty('--sx'); }); return; }
      offs = its.map(it => it.offsetLeft); step = Math.max(1, offs[1] - offs[0]); paint();
    };
    sc.addEventListener('scroll', () => { if (!pend) { pend = true; requestAnimationFrame(paint); } }, { passive: true });
    let rz = 0; addEventListener('resize', () => { cancelAnimationFrame(rz); rz = requestAnimationFrame(measure); });
    measure(); addEventListener('load', measure);
  });

  /* arrivals (the user, 16 Dec: the calm phone layout scrolled past like a still page; make scrolling exciting, with nothing pinned).
     Each part is tied to the scroll: --a runs 0 → 1 (eased) from the moment its top comes onto the screen until it is about 40% up
     it, and runs back if you scroll back up. Titles rise with their line a beat behind; the start and goal cards rise and grow while
     the member or the phone in them lifts a little more (depth); the swipe rows fan in from the right; the ecosystem photo settles
     from close up; lists and actions come in row by row. Everything is in place by default: html.mo (phones, no reduced motion)
     turns it on. */
  if (!RM && phone.matches) {
    const AR = [], got = new Set();
    const reg = (els, cls, span = .4, lag = 0) => els.forEach(el => {
      if (!el || got.has(el)) return; got.add(el); el.classList.add(cls); AR.push({ el, span, lag, s: 0, e: 1, v: -1 }); });
    $$('h2.d2, h2.d3, h2.bs-head, h2.fq-h, h2.st-h, h2.bd-h, h2.tp-h, #fl-h, h2.bj-h').forEach(h => {
      if (h.closest('.hx, .fc, .nav, .sheet, dialog')) return;
      reg([h], 'ar-t', .34);
      const n = h.nextElementSibling, l = n && (n.matches('.lead, .bj-p, .tp-p') ? n : n.matches('.stack') ? $('.lead', n) : null);
      if (l) reg([l], 'ar-t', .34, .045);
    });
    reg($$('.bs-card, .bs-wide, .gl-c'), 'ar-c', .5);
    reg($$('.rail, .tiers, .fl-list').filter(r => r.scrollWidth > r.clientWidth + 4), 'ar-r', .45);   // the Orb cards have their own entrance
    $$('.ar-r').forEach(r => [...r.children].forEach((c, i) => c.style.setProperty('--i', Math.min(i, 3))));
    reg($$('.tp-stage'), 'ar-z', .6);
    reg($$('.fq-q, .nb-facts > li, .bd-pts > li, .bill, .rail-foot, .st-head .gbadge, .ob-cta, .bd-cta, .nb-acts, .fq-more, .fq-acts, .cw-ft .row'), 'ar-l', .3);
    const topOf = el => { let t = 0; for (let e = el; e; e = e.offsetParent) t += e.offsetTop; return t; };
    const measure = () => {
      const H = innerHeight, max = Math.max(0, root.scrollHeight - H);
      AR.forEach(a => { const t = topOf(a.el) + a.lag * H; a.s = t - H; a.e = Math.max(a.s + 1, Math.min(a.s + a.span * H, max)); });
    };
    const paint = () => {
      const y = scrollY;
      AR.forEach(a => {
        let v = (y - a.s) / (a.e - a.s); v = v <= 0 ? 0 : v >= 1 ? 1 : 1 - Math.pow(1 - v, 3); v = Math.round(v * 400) / 400;
        if (v !== a.v) { a.v = v; a.el.style.setProperty('--a', v); }
      });
    };
    root.classList.add('mo'); measure(); paint();
    onScrollFrame(paint);
    let rq = 0; const re = () => { cancelAnimationFrame(rq); rq = requestAnimationFrame(() => { measure(); paint(); }); };
    addEventListener('resize', re); addEventListener('load', re);
    if ('ResizeObserver' in window) new ResizeObserver(re).observe(d.body);

    // the hub in numbers count up from zero the first time the row comes into view, each figure keeping its width as it counts
    const nmw = $('[data-nums]');
    if (nmw && 'IntersectionObserver' in window) {
      const vs = $$('.nm-v', nmw).map(b => { const t = b.textContent.trim(), m = t.match(/^([\d,]+)(.*)$/);
        return m && { b, t, n: +m[1].replace(/,/g, ''), suf: m[2], comma: m[1].includes(',') }; }).filter(Boolean);
      const io = new IntersectionObserver(([e]) => {
        if (!e.isIntersecting) return; io.disconnect();
        vs.forEach(v => { v.b.style.minWidth = v.b.offsetWidth + 'px'; });
        const t0 = performance.now(), D = 1700;
        const f = now => {
          const k = Math.min(1, (now - t0) / D), q = 1 - Math.pow(1 - k, 4);
          vs.forEach(v => { const x = Math.round(v.n * q); v.b.textContent = (v.comma ? x.toLocaleString('en-US') : x) + v.suf; });
          if (k < 1) requestAnimationFrame(f); else vs.forEach(v => { v.b.textContent = v.t; v.b.style.minWidth = ''; });
        };
        requestAnimationFrame(f);
      }, { threshold: .6 });
      io.observe(nmw);
    }
  }

  // the baseline on phones stacks, and plays once as each part comes into view: a scan passes down the member and the three
  // labels appear as it reaches them, the cards come in and take their checks one after another, the Intelligence ring fills
  const bjp = $('[data-bj]');
  if (bjp && !RM && phone.matches && 'IntersectionObserver' in window && !bjp.classList.contains('live')) {
    bjp.classList.add('once');
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      io.unobserve(en.target); requestAnimationFrame(() => en.target.classList.add('go'));
    }), { threshold: .4 });
    $$('.bj-fig, .bj-cards, .bj-ai', bjp).forEach(el => io.observe(el));
  }

  setTerm(12);
})();
