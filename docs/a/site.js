// Voilà : ce site ne mesure rien et n'envoie rien. Ce script montre les blocs au défilement et prépare le lien de l'App Store.
(() => {
  // Le jour de la sortie : passer enLigne à true. Les boutons, le bandeau et la première question se mettent à jour seuls.
  const STORE = { enLigne: false, url: 'https://apps.apple.com/fr/app/id6851716989' };
  if (STORE.enLigne) {
    document.querySelectorAll('[data-store]').forEach(a => {
      a.href = STORE.url; a.removeAttribute('aria-disabled');
      a.querySelector('span').textContent = "Télécharger sur l'App Store";
    });
    document.querySelectorAll('.annonce').forEach(p => { p.innerHTML = `Voilà est sur l'App Store. <a href="${STORE.url}">Télécharger</a>`; });
    document.querySelectorAll('[data-attente]').forEach(p => { p.textContent = "Oui. Voilà est sur l'App Store, en France, pour iPhone et Apple Watch."; });
  }
  const blocs = document.querySelectorAll('.apparait');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) { blocs.forEach(b => b.classList.add('vu')); return; }
  const o = new IntersectionObserver(l => l.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vu'); o.unobserve(e.target); } }), { threshold: 0.15, rootMargin: '0px 0px -6% 0px' });
  blocs.forEach(b => o.observe(b));
})();
