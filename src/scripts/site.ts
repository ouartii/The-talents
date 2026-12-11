/* Client-side gedrag: header, menu's, scroll-animaties, carrousel, embeds en formulieren. */

const doc = document;
const root = doc.documentElement;
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- sticky header ---------- */
function initHeader(): void {
  const header = doc.querySelector<HTMLElement>('.hdr');
  if (!header) return;
  const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 20);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

/* ---------- dropdowns (hover in CSS, klik/toetsenbord hier) ---------- */
function closeDropdowns(): void {
  doc.querySelectorAll<HTMLLIElement>('.nav li.open').forEach((li) => {
    li.classList.remove('open');
    li.querySelector('button')?.setAttribute('aria-expanded', 'false');
  });
}
function initDropdowns(): void {
  doc.querySelectorAll<HTMLButtonElement>('.nav li.has > button').forEach((btn) => {
    btn.addEventListener('click', (e) => {
      const li = btn.parentElement;
      if (!li) return;
      const open = !li.classList.contains('open');
      closeDropdowns();
      li.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
      e.stopPropagation();
    });
  });
  doc.addEventListener('click', closeDropdowns);
}

/* ---------- mobiel menu ---------- */
function initDrawer(): void {
  const drawer = doc.getElementById('drawer');
  const burger = doc.querySelector<HTMLButtonElement>('.burger');
  const close = drawer?.querySelector<HTMLButtonElement>('.x');
  if (!drawer || !burger || !close) return;

  const open = () => {
    drawer.classList.add('open');
    drawer.removeAttribute('inert');
    burger.setAttribute('aria-expanded', 'true');
    root.style.overflow = 'hidden';
    close.focus();
  };
  const shut = () => {
    drawer.classList.remove('open');
    drawer.setAttribute('inert', '');
    burger.setAttribute('aria-expanded', 'false');
    root.style.overflow = '';
    burger.focus();
  };
  burger.addEventListener('click', open);
  close.addEventListener('click', shut);
  doc.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    closeDropdowns();
    if (drawer.classList.contains('open')) shut();
  });
}

/* ---------- scroll reveal ---------- */
function initReveal(): void {
  const items = doc.querySelectorAll<HTMLElement>('.rv');
  if (reduceMotion || !('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('in'));
    return;
  }
  const observer = new IntersectionObserver(
    (entries) => entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in');
        observer.unobserve(entry.target);
      }
    }),
    { rootMargin: '0px 0px -8% 0px', threshold: 0.08 },
  );
  items.forEach((el) => observer.observe(el));
}

/* ---------- reviews-carrousel ---------- */
function initCarousels(): void {
  doc.querySelectorAll<HTMLElement>('[data-carousel]').forEach((wrap) => {
    const track = wrap.querySelector<HTMLElement>('.revs');
    if (!track) return;
    const step = (dir: 1 | -1) => {
      const card = track.querySelector<HTMLElement>('.rev');
      if (!card) return;
      track.scrollBy({ left: dir * (card.getBoundingClientRect().width + 20), behavior: reduceMotion ? 'auto' : 'smooth' });
    };
    wrap.querySelector('[data-prev]')?.addEventListener('click', () => step(-1));
    wrap.querySelector('[data-next]')?.addEventListener('click', () => step(1));
    track.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    });
  });
}

/* ---------- externe embeds: in preview-omgevingen worden andere sites geblokkeerd ---------- */
function initEmbeds(): void {
  const isPreview = /claude|anthropic|usercontent/i.test(window.location.hostname);
  if (isPreview) doc.querySelectorAll('.embed').forEach((el) => el.classList.add('preview'));
}

/* ---------- formulieren ---------- */
interface FormResponse { ok: boolean; message?: string }

function validateField(field: HTMLElement): boolean {
  const input = field.querySelector<HTMLInputElement | HTMLTextAreaElement>('input, textarea');
  if (!input) return true;
  let valid = input.checkValidity();
  if (valid && input.type === 'tel' && input.value.trim()) valid = /^[+0-9 ()-]{8,}$/.test(input.value.trim());
  field.classList.toggle('bad', !valid);
  input.setAttribute('aria-invalid', String(!valid));
  return valid;
}

async function send(form: HTMLFormElement, data: FormData): Promise<boolean> {
  try {
    const res = await fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
    const json = (await res.json()) as FormResponse;
    return res.ok && json.ok === true;
  } catch {
    return false;
  }
}

function initForms(): void {
  doc.querySelectorAll<HTMLFormElement>('form[data-form]').forEach((form) => {
    const msg = form.querySelector<HTMLElement>('.fmsg');
    const btn = form.querySelector<HTMLButtonElement>('button[type=submit]');
    if (!msg || !btn) return;
    const fields = Array.from(form.querySelectorAll<HTMLElement>('.field'));

    fields.forEach((f) => f.addEventListener('focusout', () => {
      if (f.querySelector<HTMLInputElement>('input, textarea')?.value) validateField(f);
    }));

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const invalid = fields.filter((f) => !validateField(f));
      if (invalid.length) {
        invalid[0]?.querySelector<HTMLElement>('input, textarea')?.focus();
        return;
      }
      const data = new FormData(form);
      const label = btn.innerHTML;
      btn.setAttribute('aria-busy', 'true');
      btn.textContent = 'Bezig met verzenden…';
      msg.className = 'fmsg';
      msg.textContent = '';

      const sent = await send(form, data);
      btn.removeAttribute('aria-busy');
      btn.innerHTML = label;

      if (sent) {
        msg.className = 'fmsg ok';
        msg.textContent = 'Bedankt! Uw bericht is verzonden. Wij nemen zo snel mogelijk contact met u op.';
        form.reset();
      } else {
        const subject = form.dataset.form === 'proefles' ? 'Aanmelding proefles' : 'Contactformulier website';
        const lines: string[] = [];
        data.forEach((value, key) => {
          if (key !== 'website' && key !== 'formulier' && String(value).trim()) lines.push(`${key}: ${String(value)}`);
        });
        const mailto = `mailto:info@the-talents.nl?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
        const link = Object.assign(doc.createElement('a'), { href: mailto, textContent: 'info@the-talents.nl' });
        msg.className = 'fmsg no';
        msg.replaceChildren(
          doc.createTextNode('Het formulier kon niet worden verzonden. Uw bericht is niet verstuurd. Mail ons via '),
          link,
          doc.createTextNode(' of bel 06 27 088 616.'),
        );
      }
      msg.tabIndex = -1;
      msg.focus();
    });
  });
}

/* ---------- "Lees meer" op mobiel ---------- */
function initReadMore(): void {
  doc.querySelectorAll<HTMLButtonElement>('.more-btn').forEach((btn) => {
    const block = btn.previousElementSibling;
    if (!(block instanceof HTMLElement) || !block.matches('[data-more]')) return;
    btn.addEventListener('click', () => {
      const open = block.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? 'Minder tonen' : 'Lees meer';
    });
  });
}

initHeader();
initDropdowns();
initDrawer();
initReveal();
initCarousels();
initEmbeds();
initForms();
initReadMore();
