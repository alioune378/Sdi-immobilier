{
  const b = document.querySelector('.burger'), d = document.getElementById('drawer');
  if (b && d) b.addEventListener('click', () => {
    const open = d.classList.toggle('open');
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
    b.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
  });

  const f = document.getElementById('contact');
  if (f) {
    const m = location.hash.match(/^#besoin-([a-z]+)$/);
    if (m) {
      const box = f.querySelector('input[name="besoin"][data-k="' + m[1] + '"]');
      if (box) box.checked = true;
    }
    const msg = document.getElementById('formmsg');
    f.addEventListener('submit', (e) => {
      e.preventDefault();
      const missing = [...f.querySelectorAll('[required]')].filter((el) => !el.value.trim());
      const email = f.querySelector('[name="email"]');
      msg.classList.add('show');
      if (missing.length) {
        msg.textContent = 'Merci de compléter les champs obligatoires : nom, pays, e-mail et description.';
        missing[0].focus();
        return;
      }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value.trim())) {
        msg.textContent = 'Merci de vérifier votre adresse e-mail.';
        email.focus();
        return;
      }
      const btn = f.querySelector('button[type="submit"]');
      btn.disabled = true;
      msg.textContent = 'Envoi en cours…';
      const data = new FormData(f);
      const besoins = data.getAll('besoin');
      data.delete('besoin');
      data.append('besoin', besoins.join(', '));
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() })
        .then((r) => {
          if (!r.ok) throw new Error(r.status);
          f.reset();
          msg.textContent = "Merci pour votre confiance. Votre demande a bien été transmise à Sène Développement Immobilier. Notre équipe examinera les informations communiquées afin de déterminer les possibilités d'accompagnement.";
        })
        .catch(() => {
          msg.textContent = "L'envoi n'a pas abouti. Votre demande n'a pas été transmise : merci de réessayer dans quelques instants.";
        })
        .finally(() => { btn.disabled = false; });
    });
  }
}
