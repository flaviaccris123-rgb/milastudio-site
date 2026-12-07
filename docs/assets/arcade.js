// Mini-jogo "Caça-bugs": 30 segundos para proteger o estúdio dos bugs. Arte toda desenhada em código.
(() => {
  const cv = document.getElementById('arcade');
  if (!cv) return;
  const T = JSON.parse(document.getElementById('txt').textContent).arcade;
  const ctx = cv.getContext('2d');
  const W = 800, H = 600, CX = W / 2, CY = H / 2;
  const capa = document.getElementById('arcade-capa');
  const elPontos = document.getElementById('a-pontos'), elTempo = document.getElementById('a-tempo'), elVidas = document.getElementById('a-vidas'), elRecorde = document.getElementById('a-recorde');
  const btn = document.getElementById('a-jogar');
  let recorde = +(localStorage.getItem('ms-recorde') || 0);
  elRecorde.textContent = recorde;

  let bugs = [], parts = [], textos = [], pontos = 0, vidas = 3, tempo = 30, rodando = false, ultimo = 0, nasce = 0, combo = 0, ultimoAcerto = 0, tremor = 0;
  const cores = ['#ff6b5b', '#9b7bff', '#ffd166', '#ff8fd1'];

  function dpi() {
    const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    cv.width = W * d; cv.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0);
  }
  dpi(); addEventListener('resize', dpi);

  function novoBug() {
    const lado = Math.random() * Math.PI * 2, dist = 470;
    const ouro = Math.random() < 0.08;
    const fase = (30 - tempo) / 30;
    bugs.push({ x: CX + Math.cos(lado) * dist, y: CY + Math.sin(lado) * dist * 0.8, r: ouro ? 20 : 17 + Math.random() * 8,
      v: (ouro ? 95 : 55 + Math.random() * 40) * (1 + fase * 0.9), c: ouro ? '#ffd166' : cores[(Math.random() * cores.length) | 0], ouro, t: Math.random() * 10, zig: Math.random() < 0.4 });
  }

  function desenhaNucleo(t) {
    const pulso = 1 + Math.sin(t * 3) * 0.04;
    ctx.save(); ctx.translate(CX, CY); ctx.scale(pulso, pulso);
    if (tremor > 0) ctx.translate((Math.random() - 0.5) * tremor * 14, (Math.random() - 0.5) * tremor * 14);
    const g = ctx.createRadialGradient(0, 0, 10, 0, 0, 130); g.addColorStop(0, 'rgba(25,245,193,.35)'); g.addColorStop(1, 'rgba(25,245,193,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, 130, 0, 7); ctx.fill();
    ctx.fillStyle = '#19f5c1'; rr(-46, -46, 92, 92, 22); ctx.fill();
    ctx.fillStyle = '#0a1430'; ctx.beginPath(); ctx.moveTo(-14, -22); ctx.lineTo(22, 0); ctx.lineTo(-14, 22); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#ff6b5b'; ctx.beginPath(); ctx.moveTo(46, -18); ctx.lineTo(30, 0); ctx.lineTo(46, 18); ctx.fill();
    ctx.restore();
    // escudo (vidas)
    ctx.strokeStyle = 'rgba(25,245,193,' + (0.15 + vidas * 0.18) + ')'; ctx.lineWidth = 3; ctx.setLineDash([10, 8]);
    ctx.beginPath(); ctx.arc(CX, CY, 78, t, t + Math.PI * 2 * (vidas / 3)); ctx.stroke(); ctx.setLineDash([]);
  }
  function rr(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }

  function desenhaBug(b) {
    const a = Math.atan2(CY - b.y, CX - b.x);
    ctx.save(); ctx.translate(b.x, b.y); ctx.rotate(a + Math.PI / 2);
    // perninhas
    ctx.strokeStyle = b.c; ctx.lineWidth = 3; ctx.lineCap = 'round';
    for (let i = -1; i <= 1; i++) for (const s of [-1, 1]) {
      const m = Math.sin(b.t * 18 + i + s) * 5;
      ctx.beginPath(); ctx.moveTo(s * b.r * 0.6, i * b.r * 0.5); ctx.lineTo(s * (b.r + 8), i * b.r * 0.6 + m); ctx.stroke();
    }
    ctx.fillStyle = b.c; ctx.beginPath(); ctx.ellipse(0, 0, b.r * 0.85, b.r, 0, 0, 7); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.beginPath(); ctx.ellipse(-b.r * 0.3, -b.r * 0.35, b.r * 0.25, b.r * 0.35, 0.4, 0, 7); ctx.fill();
    // olhos
    for (const s of [-1, 1]) {
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(s * b.r * 0.35, -b.r * 0.55, b.r * 0.28, 0, 7); ctx.fill();
      ctx.fillStyle = '#0a1430'; ctx.beginPath(); ctx.arc(s * b.r * 0.35, -b.r * 0.62, b.r * 0.13, 0, 7); ctx.fill();
    }
    if (b.ouro) { ctx.fillStyle = '#fff'; ctx.font = '800 16px Nunito, sans-serif'; ctx.textAlign = 'center'; ctx.fillText('★', 0, b.r * 0.45); }
    ctx.restore();
  }

  function estoura(x, y, c, n) {
    for (let i = 0; i < n; i++) { const a = Math.random() * 7, v = 80 + Math.random() * 260; parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, c, vida: 1, r: 3 + Math.random() * 4 }); }
  }

  function quadro(ms) {
    const dt = Math.min((ms - ultimo) / 1000 || 0, 0.05); ultimo = ms;
    const t = ms / 1000;
    ctx.clearRect(0, 0, W, H);
    // grade de fundo
    ctx.strokeStyle = 'rgba(255,255,255,.04)'; ctx.lineWidth = 1;
    for (let x = 0; x < W; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y < H; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }

    if (rodando) {
      tempo -= dt; nasce -= dt; tremor = Math.max(0, tremor - dt * 2);
      if (nasce <= 0) { novoBug(); nasce = Math.max(0.28, 0.9 - (30 - tempo) * 0.022); }
      for (let i = bugs.length - 1; i >= 0; i--) {
        const b = bugs[i]; b.t += dt;
        let a = Math.atan2(CY - b.y, CX - b.x); if (b.zig) a += Math.sin(b.t * 5) * 0.7;
        b.x += Math.cos(a) * b.v * dt; b.y += Math.sin(a) * b.v * dt;
        if (Math.hypot(CX - b.x, CY - b.y) < 58) {
          bugs.splice(i, 1); vidas--; tremor = 1; combo = 0; estoura(b.x, b.y, '#ff6b5b', 22);
          if (navigator.vibrate) navigator.vibrate(60);
          if (vidas <= 0) fim();
        }
      }
      if (tempo <= 0) fim();
      elTempo.textContent = Math.max(0, Math.ceil(tempo)); elVidas.textContent = '♥'.repeat(Math.max(vidas, 0)) || '–'; elPontos.textContent = pontos;
    }
    desenhaNucleo(t);
    for (const b of bugs) desenhaBug(b);
    for (let i = parts.length - 1; i >= 0; i--) {
      const p = parts[i]; p.x += p.vx * dt; p.y += p.vy * dt; p.vx *= 0.92; p.vy *= 0.92; p.vida -= dt * 1.6;
      if (p.vida <= 0) { parts.splice(i, 1); continue; }
      ctx.globalAlpha = p.vida; ctx.fillStyle = p.c; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 7); ctx.fill();
    }
    ctx.globalAlpha = 1;
    for (let i = textos.length - 1; i >= 0; i--) {
      const s = textos[i]; s.y -= 50 * dt; s.vida -= dt * 1.2;
      if (s.vida <= 0) { textos.splice(i, 1); continue; }
      ctx.globalAlpha = s.vida; ctx.fillStyle = s.c; ctx.font = '400 26px "Russo One", sans-serif'; ctx.textAlign = 'center'; ctx.fillText(s.t, s.x, s.y);
    }
    ctx.globalAlpha = 1;
    requestAnimationFrame(quadro);
  }
  requestAnimationFrame(quadro);

  function acerto(e) {
    if (!rodando) return;
    e.preventDefault();
    const r = cv.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width * W, y = (e.clientY - r.top) / r.height * H;
    let melhor = -1, md = 1e9;
    bugs.forEach((b, i) => { const d = Math.hypot(b.x - x, b.y - y); if (d < b.r + 22 && d < md) { md = d; melhor = i; } });
    if (melhor < 0) { combo = 0; estoura(x, y, 'rgba(255,255,255,.5)', 4); return; }
    const b = bugs.splice(melhor, 1)[0];
    const agora = performance.now(); combo = agora - ultimoAcerto < 900 ? combo + 1 : 1; ultimoAcerto = agora;
    const mult = Math.min(combo, 5), ganho = (b.ouro ? 50 : 10) * mult;
    pontos += ganho;
    estoura(b.x, b.y, b.c, b.ouro ? 34 : 18);
    textos.push({ x: b.x, y: b.y - 10, t: '+' + ganho + (mult > 1 ? ' ×' + mult : ''), c: b.ouro ? '#ffd166' : '#19f5c1', vida: 1 });
  }
  cv.addEventListener('pointerdown', acerto);

  function comecar() {
    bugs = []; parts = []; textos = []; pontos = 0; vidas = 3; tempo = 30; nasce = 0.4; combo = 0; rodando = true;
    capa.classList.add('esconde'); cv.focus();
  }
  function fim() {
    if (!rodando) return;
    rodando = false;
    const novo = pontos > recorde;
    if (novo) { recorde = pontos; localStorage.setItem('ms-recorde', recorde); elRecorde.textContent = recorde; }
    capa.querySelector('h3').textContent = novo ? T.recorde : (vidas <= 0 ? T.perdeu : T.acabou);
    capa.querySelector('p').textContent = T.fez.replace('{n}', pontos);
    btn.textContent = T.denovo;
    capa.classList.remove('esconde');
    for (let i = 0; i < 6; i++) estoura(CX, CY, ['#19f5c1', '#ff6b5b', '#ffd166'][i % 3], 20);
  }
  btn.addEventListener('click', comecar);
})();
