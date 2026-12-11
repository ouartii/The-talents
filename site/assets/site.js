{
  const d = document, root = d.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* sticky header shadow */
  const hdr = d.querySelector('.hdr');
  const onScroll = () => hdr && hdr.classList.toggle('scrolled', scrollY > 20);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* dropdowns: click/keyboard support (hover handled in CSS) */
  d.querySelectorAll('.nav li.has > button').forEach(btn => {
    btn.addEventListener('click', e => {
      const li = btn.parentElement, open = !li.classList.contains('open');
      d.querySelectorAll('.nav li.open').forEach(x => { x.classList.remove('open'); x.firstElementChild.setAttribute('aria-expanded', 'false'); });
      li.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open));
      e.stopPropagation();
    });
  });
  d.addEventListener('click', () => d.querySelectorAll('.nav li.open').forEach(x => { x.classList.remove('open'); x.firstElementChild.setAttribute('aria-expanded', 'false'); }));
  d.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    d.querySelectorAll('.nav li.open').forEach(x => x.classList.remove('open'));
    if (drawer && drawer.classList.contains('open')) closeDrawer();
  });

  /* mobile drawer */
  const drawer = d.getElementById('drawer'), burger = d.querySelector('.burger');
  const openDrawer = () => { drawer.classList.add('open'); drawer.removeAttribute('inert'); burger.setAttribute('aria-expanded', 'true'); root.style.overflow = 'hidden'; drawer.querySelector('.x').focus(); };
  const closeDrawer = () => { drawer.classList.remove('open'); drawer.setAttribute('inert', ''); burger.setAttribute('aria-expanded', 'false'); root.style.overflow = ''; burger.focus(); };
  if (burger && drawer) { burger.addEventListener('click', openDrawer); drawer.querySelector('.x').addEventListener('click', closeDrawer); }

  /* reveal on scroll */
  const rvs = d.querySelectorAll('.rv');
  if (!reduce && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    rvs.forEach(el => io.observe(el));
  } else rvs.forEach(el => el.classList.add('in'));

  /* reviews carousel: native scroller + buttons + arrow keys */
  d.querySelectorAll('[data-carousel]').forEach(wrap => {
    const track = wrap.querySelector('.revs');
    const step = dir => { const card = track.querySelector('.rev'); if (!card) return; track.scrollBy({ left: dir * (card.getBoundingClientRect().width + 20), behavior: reduce ? 'auto' : 'smooth' }); };
    wrap.querySelector('[data-prev]').addEventListener('click', () => step(-1));
    wrap.querySelector('[data-next]').addEventListener('click', () => step(1));
    track.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); step(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); } });
  });

  /* external embeds: on preview hosts the sandbox blocks other sites, show the designed fallback */
  const isPreview = /claude|anthropic|usercontent/i.test(location.hostname);
  if (isPreview) d.querySelectorAll('.embed').forEach(e => e.classList.add('preview'));

  /* forms: posts to verzenden.php on the live site; falls back to e-mail when that is not reachable */
  d.querySelectorAll('form[data-form]').forEach(form => {
    const msg = form.querySelector('.fmsg'), btn = form.querySelector('button[type=submit]');
    const check = f => {
      const input = f.querySelector('input,textarea'); if (!input) return true;
      let ok = input.checkValidity();
      if (ok && input.type === 'tel' && input.value.trim()) ok = /^[+0-9 ()-]{8,}$/.test(input.value.trim());
      f.classList.toggle('bad', !ok); input.setAttribute('aria-invalid', String(!ok)); return ok;
    };
    form.querySelectorAll('.field').forEach(f => f.addEventListener('focusout', () => { if (f.querySelector('input,textarea')?.value) check(f); }));
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const fields = [...form.querySelectorAll('.field')];
      const bad = fields.filter(f => !check(f));
      if (bad.length) { bad[0].querySelector('input,textarea').focus(); return; }
      const data = new FormData(form);
      btn.setAttribute('aria-busy', 'true'); const label = btn.innerHTML; btn.textContent = 'Bezig met verzenden…';
      msg.className = 'fmsg'; msg.textContent = '';
      let sent = false;
      try {
        const r = await fetch(form.getAttribute('action'), { method: 'POST', body: data, headers: { Accept: 'application/json' } });
        const j = await r.json(); sent = r.ok && j && j.ok === true;
      } catch (err) { sent = false; }
      btn.removeAttribute('aria-busy'); btn.innerHTML = label;
      if (sent) {
        msg.className = 'fmsg ok';
        msg.textContent = 'Bedankt! Uw bericht is verzonden. Wij nemen zo snel mogelijk contact met u op.';
        form.reset();
      } else {
        const subject = form.dataset.form === 'proefles' ? 'Aanmelding proefles' : 'Contactformulier website';
        const lines = []; data.forEach((v, k) => { if (k !== 'website' && k !== 'formulier' && String(v).trim()) lines.push(k + ': ' + v); });
        const href = 'mailto:info@the-talents.nl?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
        msg.className = 'fmsg no';
        msg.replaceChildren(
          d.createTextNode('Het formulier kon niet worden verzonden. Uw bericht is niet verstuurd. Mail ons via '),
          Object.assign(d.createElement('a'), { href, textContent: 'info@the-talents.nl' }),
          d.createTextNode(' of bel 06 27 088 616.'));
      }
      msg.setAttribute('tabindex', '-1'); msg.focus();
    });
  });

  /* current year */
  d.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
}
