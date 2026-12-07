// Interações do site: menu, barra de leitura, entradas ao rolar, cards 3D, celulares com capturas,
// filtros dos jogos, galeria ampliada, copiar dados da empresa e contadores.
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const T = JSON.parse(($('#txt') || { textContent: '{}' }).textContent || '{}');
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // topo fica sólido ao rolar + barra de leitura
  const nav = $('.nav'), barra = $('#progress');
  const aoRolar = () => {
    nav && nav.classList.toggle('solid', scrollY > 30);
    if (barra) barra.style.transform = `scaleX(${scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight)})`;
  };
  addEventListener('scroll', aoRolar, { passive: true }); aoRolar();

  // menu do celular
  const burger = $('.burger'), menu = $('.menu');
  if (burger) {
    burger.addEventListener('click', () => { const a = menu.classList.toggle('open'); burger.setAttribute('aria-expanded', a); });
    $$('.menu a').forEach(a => a.addEventListener('click', () => { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); }));
  }

  // seção ativa no menu
  const links = $$('.menu a[href^="#"]');
  const obsSec = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
  }), { rootMargin: '-45% 0px -50% 0px' });
  links.forEach(a => { const s = $(a.getAttribute('href')); s && obsSec.observe(s); });

  // entrada suave ao rolar
  const obs = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); obs.unobserve(e.target); } }), { threshold: 0.12 });
  $$('.rv').forEach(el => obs.observe(el));

  // cards com inclinação 3D e luz que segue o mouse
  if (!reduz && matchMedia('(hover:hover)').matches) {
    $$('.jogo').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.transform = `perspective(900px) rotateY(${(x - 0.5) * 8}deg) rotateX(${(0.5 - y) * 8}deg) translateY(-4px)`;
        card.style.setProperty('--mx', x * 100 + '%'); card.style.setProperty('--my', y * 100 + '%');
      });
      card.addEventListener('pointerleave', () => { card.style.transform = ''; });
    });
  }

  // celulares que passam as capturas sozinhos
  $$('.celular').forEach(cel => {
    const imgs = $$('img', cel), pontos = $$('.pontos button', cel.parentElement);
    if (imgs.length < 2) return;
    let i = 0, timer;
    const mostra = n => { i = (n + imgs.length) % imgs.length; imgs.forEach((im, k) => im.classList.toggle('on', k === i)); pontos.forEach((p, k) => { p.classList.toggle('on', k === i); p.setAttribute('aria-current', k === i); }); };
    const toca = () => { clearInterval(timer); if (!reduz) timer = setInterval(() => mostra(i + 1), 2600 + Math.random() * 800); };
    pontos.forEach((p, k) => p.addEventListener('click', () => { mostra(k); toca(); }));
    cel.addEventListener('click', () => { mostra(i + 1); toca(); });
    // arrastar para o lado troca a captura
    let x0 = null;
    cel.addEventListener('pointerdown', e => { x0 = e.clientX; });
    cel.addEventListener('pointerup', e => { if (x0 !== null && Math.abs(e.clientX - x0) > 30) { mostra(i + (e.clientX < x0 ? 1 : -1)); toca(); } x0 = null; });
    new IntersectionObserver(([e]) => e.isIntersecting ? toca() : clearInterval(timer)).observe(cel);
  });

  // filtros dos jogos
  $$('.filtros button').forEach(b => b.addEventListener('click', () => {
    $$('.filtros button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const f = b.dataset.f;
    $$('.jogo').forEach(j => j.classList.toggle('oculto', f !== 'todos' && j.dataset.st !== f));
  }));

  // galeria ampliada
  const lb = $('.lightbox');
  if (lb) {
    const img = $('img', lb);
    $$('.galeria figure[data-src]').forEach(f => f.addEventListener('click', () => { img.src = f.dataset.src; img.alt = f.querySelector('img').alt; lb.classList.add('on'); $('button', lb).focus(); }));
    const fecha = () => lb.classList.remove('on');
    lb.addEventListener('click', e => { if (e.target !== img) fecha(); });
    addEventListener('keydown', e => { if (e.key === 'Escape') fecha(); });
  }

  // copiar dados
  const toast = $('.toast');
  const avisa = t => { if (!toast) return; toast.textContent = t; toast.classList.add('on'); clearTimeout(avisa.t); avisa.t = setTimeout(() => toast.classList.remove('on'), 1800); };
  $$('[data-copiar]').forEach(b => b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(b.dataset.copiar); avisa(T.copiado || 'Copiado!'); }
    catch (e) { avisa(b.dataset.copiar); }
  }));

  // contadores que sobem
  const obsN = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; obsN.unobserve(e.target);
    const el = e.target, fim = +el.dataset.n, ini = performance.now();
    const passo = n => { const p = Math.min((n - ini) / 1200, 1); el.textContent = Math.round(fim * (1 - Math.pow(1 - p, 3))) + (el.dataset.s || ''); if (p < 1) requestAnimationFrame(passo); };
    reduz ? (el.textContent = fim + (el.dataset.s || '')) : requestAnimationFrame(passo);
  }), { threshold: 0.6 });
  $$('[data-n]').forEach(el => obsN.observe(el));

  // bolhas do Maré
  $$('.mar').forEach(m => { for (let i = 0; i < 12; i++) { const b = document.createElement('i'); b.className = 'bolha'; const s = 6 + Math.random() * 18; Object.assign(b.style, { left: Math.random() * 100 + '%', width: s + 'px', height: s + 'px', animationDuration: 4 + Math.random() * 6 + 's', animationDelay: -Math.random() * 8 + 's' }); m.appendChild(b); } });

  // lembra a língua escolhida
  $$('.lang a').forEach(a => a.addEventListener('click', () => localStorage.setItem('ms-lang', a.hreflang)));
})();
