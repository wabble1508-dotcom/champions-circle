const t = document.getElementById('menuToggle'), n = document.getElementById('nav');
if (t && n) t.addEventListener('click', () => { const o = n.classList.toggle('open'); t.setAttribute('aria-expanded', o); });
const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 }) : null;
document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));
const f = document.querySelector('form.contact');
if (f) f.addEventListener('submit', e => {
  e.preventDefault();
  const d = new FormData(f), to = f.dataset.mail;
  const body = `Name: ${d.get('name')}\nE-Mail: ${d.get('email')}\nAnliegen: ${d.get('topic')}\n\n${d.get('message')}`;
  location.href = `mailto:${to}?subject=${encodeURIComponent('Anfrage über die Website: ' + d.get('topic'))}&body=${encodeURIComponent(body)}`;
});
