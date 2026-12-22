// GTF Franzen v2: kop, menu, diensten-foto, verschijnen bij scrollen, aanvraag via mail.
(() => {
  const top = document.getElementById('top');
  const onScroll = () => top.classList.toggle('solid', scrollY > 40);
  addEventListener('scroll', onScroll, {passive: true}); onScroll();

  const burger = document.getElementById('burger');
  burger.addEventListener('click', () => {
    const open = top.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  document.querySelectorAll('#nav a').forEach(a => a.addEventListener('click', () => {
    top.classList.remove('open'); burger.setAttribute('aria-expanded', false);
  }));

  // Diensten: rij onder de muis (of in beeld op de telefoon) wordt actief, foto wisselt mee
  const caps = ['Line array, eigen voorraad', 'Sportclub’25 · 100 jaar', 'Hoorns met FRANZEN BOCHOLTZ', 'Amprack en stroomverdeling', 'Complete show, licht en geluid'];
  const items = [...document.querySelectorAll('#dlist li')];
  const imgs = [...document.querySelectorAll('#dmedia img')];
  const cap = document.getElementById('dcap');
  const pick = li => {
    items.forEach(x => x.classList.toggle('on', x === li));
    const i = +li.dataset.img;
    imgs.forEach((im, k) => im.classList.toggle('on', k === i));
    cap.textContent = caps[i];
  };
  items.forEach(li => { li.addEventListener('mouseenter', () => pick(li)); li.addEventListener('focusin', () => pick(li)); });

  // Verschijnen bij scrollen
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), {rootMargin: '0px 0px -8% 0px'});
  document.querySelectorAll('.rv').forEach(el => io.observe(el));

  // Aanvraag: opent het mailprogramma met alles ingevuld
  document.getElementById('form').addEventListener('submit', e => {
    e.preventDefault();
    const f = new FormData(e.target);
    const nodig = f.getAll('nodig').join(', ') || '-';
    const r = (k, v) => `${k}: ${v || '-'}`;
    const body = [r('Soort evenement', f.get('soort')), r('Datum', f.get('datum')), r('Locatie', f.get('locatie')),
      r('Aantal bezoekers', f.get('bezoekers')), r('Nodig', nodig), '', r('Naam', f.get('naam')),
      r('Organisatie', f.get('organisatie')), r('E-mail', f.get('mail')), r('Telefoon', f.get('tel')), '', f.get('bericht') || ''].join('\n');
    const subj = `Aanvraag ${f.get('soort')}${f.get('datum') ? ' op ' + f.get('datum') : ''}`;
    location.href = `mailto:info@franzenbocholtz.nl?subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body)}`;
  });
})();
