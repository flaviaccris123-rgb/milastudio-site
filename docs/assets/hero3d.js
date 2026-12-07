// Cena 3D do topo: o "M" da Mila Studio em 3D, com estrelas, planetinhas e quadros de filme em órbita.
// Feita com Three.js (licença MIT, em /assets/lib). Gira com o mouse ou o dedo; um toque faz o logo "dar play".
import * as THREE from '/assets/lib/three.module.js';

const canvas = document.getElementById('cena');
const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;

function temWebGL() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); }
  catch (e) { return false; }
}

if (!canvas || !temWebGL()) {
  document.documentElement.classList.add('no-webgl');
} else {
  iniciar();
}

function formaLogo() {
  // Contorno do "M" com o botão de play (caixa de 0 a 1, y para cima)
  const s = new THREE.Shape();
  s.moveTo(0, 0.12);
  s.lineTo(0, 0.82);
  s.quadraticCurveTo(0, 1, 0.18, 1);
  s.lineTo(0.26, 1);
  s.quadraticCurveTo(0.29, 1, 0.31, 0.98);
  s.lineTo(0.5, 0.79);
  s.lineTo(0.69, 0.98);
  s.quadraticCurveTo(0.71, 1, 0.74, 1);
  s.lineTo(0.82, 1);
  s.quadraticCurveTo(1, 1, 1, 0.82);
  s.lineTo(1, 0.74);
  s.lineTo(0.76, 0.52);          // entrada do triângulo coral
  s.quadraticCurveTo(0.735, 0.5, 0.76, 0.48);
  s.lineTo(1, 0.26);
  s.lineTo(1, 0.12);
  s.quadraticCurveTo(1, 0, 0.88, 0);
  s.lineTo(0.8, 0);
  s.quadraticCurveTo(0.72, 0, 0.72, 0.08);
  s.lineTo(0.72, 0.3);
  s.lineTo(0.35, 0.02);
  s.quadraticCurveTo(0.32, 0, 0.28, 0);
  s.lineTo(0.12, 0);
  s.quadraticCurveTo(0, 0, 0, 0.12);
  // furo do play
  const f = new THREE.Path();
  f.moveTo(0.33, 0.66);
  f.lineTo(0.33, 0.32);
  f.quadraticCurveTo(0.33, 0.29, 0.36, 0.31);
  f.lineTo(0.58, 0.47);
  f.quadraticCurveTo(0.61, 0.49, 0.58, 0.51);
  f.lineTo(0.36, 0.67);
  f.quadraticCurveTo(0.33, 0.69, 0.33, 0.66);
  s.holes.push(f);
  return s;
}

function iniciar() {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;

  const cena = new THREE.Scene();
  cena.fog = new THREE.Fog(0x0a1430, 9, 26);
  const cam = new THREE.PerspectiveCamera(40, 1, 0.1, 100);
  cam.position.set(0, 0, 10);

  // luzes
  cena.add(new THREE.HemisphereLight(0xbfefff, 0x1a1040, 1.4));
  const l1 = new THREE.DirectionalLight(0xffffff, 2.6); l1.position.set(4, 6, 8); cena.add(l1);
  const l2 = new THREE.PointLight(0xff6b5b, 40, 30); l2.position.set(-5, -2, 4); cena.add(l2);
  const l3 = new THREE.PointLight(0x19f5c1, 30, 30); l3.position.set(5, 3, -3); cena.add(l3);

  // grupo principal (o logo e o que orbita)
  const mundo = new THREE.Group();
  cena.add(mundo);

  const logo = new THREE.Group();
  const geo = new THREE.ExtrudeGeometry(formaLogo(), { depth: 0.22, bevelEnabled: true, bevelThickness: 0.07, bevelSize: 0.045, bevelSegments: 6, curveSegments: 18 });
  geo.translate(-0.5, -0.5, -0.11);
  const menta = new THREE.MeshPhysicalMaterial({ color: 0x19f5c1, roughness: 0.28, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.15, emissive: 0x07523f, emissiveIntensity: 0.35 });
  const m = new THREE.Mesh(geo, menta);
  logo.add(m);
  // triângulo coral
  const tri = new THREE.Shape();
  tri.moveTo(1, 0.72); tri.lineTo(0.79, 0.5); tri.lineTo(1, 0.28); tri.lineTo(1, 0.72);
  const gtri = new THREE.ExtrudeGeometry(tri, { depth: 0.18, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.02, bevelSegments: 4 });
  gtri.translate(-0.5, -0.5, -0.09);
  const coral = new THREE.MeshPhysicalMaterial({ color: 0xff6b5b, roughness: 0.3, clearcoat: 1, emissive: 0x5a1209, emissiveIntensity: 0.4 });
  logo.add(new THREE.Mesh(gtri, coral));
  logo.scale.setScalar(2.4);
  mundo.add(logo);

  // anel brilhante atrás do logo
  const anel = new THREE.Mesh(new THREE.TorusGeometry(2.9, 0.025, 12, 160), new THREE.MeshBasicMaterial({ color: 0x19f5c1, transparent: true, opacity: 0.55 }));
  anel.rotation.set(Math.PI * 0.38, -0.35, 0);
  mundo.add(anel);
  const anel2 = new THREE.Mesh(new THREE.TorusGeometry(3.4, 0.015, 8, 160), new THREE.MeshBasicMaterial({ color: 0xff6b5b, transparent: true, opacity: 0.45 }));
  anel2.rotation.set(Math.PI * 0.62, 0.3, 0);
  mundo.add(anel2);

  // objetos em órbita: planetinhas (jogos), quadros de filme (vídeos), cubinhos (código)
  const orbitas = [];
  const cores = [0x19f5c1, 0xff6b5b, 0xffd166, 0x9b7bff, 0x7cf7ff];
  function orbita(mesh, raio, vel, inclina, fase, alt) {
    const piv = new THREE.Group();
    piv.rotation.set(inclina, 0, inclina * 0.6);
    mesh.position.set(raio, alt || 0, 0);
    piv.add(mesh); mundo.add(piv);
    orbitas.push({ piv, mesh, vel, fase });
    piv.rotation.y = fase;
  }
  for (let i = 0; i < 4; i++) {
    const p = new THREE.Mesh(new THREE.IcosahedronGeometry(0.26 + Math.random() * 0.18, 1),
      new THREE.MeshStandardMaterial({ color: cores[i % 5], roughness: 0.45, flatShading: true, emissive: cores[i % 5], emissiveIntensity: 0.12 }));
    orbita(p, 3.4 + i * 0.5, 0.18 + Math.random() * 0.2, (Math.random() - 0.5) * 0.9, Math.random() * 6.28);
  }
  // planeta com anel
  const pl = new THREE.Group();
  pl.add(new THREE.Mesh(new THREE.SphereGeometry(0.34, 24, 16), new THREE.MeshStandardMaterial({ color: 0x9b7bff, roughness: 0.5 })));
  const ap = new THREE.Mesh(new THREE.TorusGeometry(0.55, 0.05, 6, 40), new THREE.MeshStandardMaterial({ color: 0xffd166 }));
  ap.rotation.x = 1.2; pl.add(ap);
  orbita(pl, 4.6, 0.12, 0.35, 2.2, 0.6);
  // quadros de filme
  for (let i = 0; i < 3; i++) {
    const q = new THREE.Group();
    const corpo = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.42, 0.06), new THREE.MeshStandardMaterial({ color: 0x111a3a, roughness: 0.4 }));
    const tela = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.28), new THREE.MeshBasicMaterial({ color: cores[(i + 1) % 5] }));
    tela.position.z = 0.035; q.add(corpo, tela);
    const play = new THREE.Mesh(new THREE.CircleGeometry(0.08, 3), new THREE.MeshBasicMaterial({ color: 0x0a1430 }));
    play.position.z = 0.04; q.add(play);
    orbita(q, 3.0 + i * 0.7, -0.22 - i * 0.05, (Math.random() - 0.5) * 1.1, i * 2.1, (i - 1) * 0.9);
  }
  // cubinhos
  for (let i = 0; i < 6; i++) {
    const c = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.16, 0.16), new THREE.MeshStandardMaterial({ color: cores[i % 5], emissive: cores[i % 5], emissiveIntensity: 0.5 }));
    orbita(c, 2.4 + Math.random() * 3, 0.3 + Math.random() * 0.4, (Math.random() - 0.5) * 1.6, Math.random() * 6.28, (Math.random() - 0.5) * 2);
  }

  // estrelas
  const N = 1400, pos = new Float32Array(N * 3), cor = new Float32Array(N * 3);
  const paleta = [new THREE.Color(0xffffff), new THREE.Color(0x19f5c1), new THREE.Color(0xff6b5b), new THREE.Color(0x9fb8ff)];
  for (let i = 0; i < N; i++) {
    const r = 7 + Math.random() * 16, t = Math.random() * 6.283, u = Math.acos(2 * Math.random() - 1);
    pos[i * 3] = r * Math.sin(u) * Math.cos(t); pos[i * 3 + 1] = r * Math.sin(u) * Math.sin(t) * 0.6; pos[i * 3 + 2] = r * Math.cos(u) - 6;
    const c = paleta[Math.random() < 0.75 ? 0 : 1 + (i % 3)]; cor[i * 3] = c.r; cor[i * 3 + 1] = c.g; cor[i * 3 + 2] = c.b;
  }
  const gp = new THREE.BufferGeometry();
  gp.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  gp.setAttribute('color', new THREE.BufferAttribute(cor, 3));
  const estrelas = new THREE.Points(gp, new THREE.PointsMaterial({ size: 0.06, vertexColors: true, transparent: true, opacity: 0.9, depthWrite: false }));
  cena.add(estrelas);

  // faíscas do "play"
  const faiscas = [];
  const gF = new THREE.TetrahedronGeometry(0.09);
  function explodir() {
    for (let i = 0; i < 60; i++) {
      const mat = new THREE.MeshBasicMaterial({ color: cores[i % 5], transparent: true });
      const p = new THREE.Mesh(gF, mat);
      p.position.copy(mundo.position);
      const v = new THREE.Vector3().randomDirection().multiplyScalar(0.08 + Math.random() * 0.12);
      cena.add(p); faiscas.push({ p, v, vida: 1 });
    }
    giro = 1;
  }

  // interação: arrastar gira, tocar no logo dá "play"
  let alvoX = 0, alvoY = 0, arrasto = null, inerciaY = 0, giro = 0, spin = 0, base = 0;
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2();
  function ponto(e) { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1]; }
  addEventListener('pointermove', (e) => {
    const [x, y] = ponto(e);
    if (arrasto) { inerciaY = (x - arrasto.x) * 3; arrasto.x = x; spin += inerciaY; }
    alvoX = x; alvoY = y;
    ptr.set(x, y); ray.setFromCamera(ptr, cam);
    canvas.parentElement.style.cursor = ray.intersectObject(logo, true).length ? 'pointer' : '';
  }, { passive: true });
  canvas.closest('.hero').addEventListener('pointerdown', (e) => {
    if (e.target.closest('a,button,h1,p')) return;
    const [x, y] = ponto(e); arrasto = { x, t: performance.now(), x0: x };
    ptr.set(x, y); ray.setFromCamera(ptr, cam);
    arrasto.noLogo = ray.intersectObject(logo, true).length > 0;
  });
  addEventListener('pointerup', () => {
    if (arrasto && arrasto.noLogo && Math.abs(arrasto.x - arrasto.x0) < 0.02) explodir();
    arrasto = null;
  });

  // tamanho e posição (no celular o logo sobe para o topo)
  function ajustar() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    renderer.setSize(w, h, false);
    cam.aspect = w / h; cam.updateProjectionMatrix();
    const celular = w < 920;
    const meia = Math.tan(THREE.MathUtils.degToRad(20)) * 10 * cam.aspect;
    mundo.position.set(celular ? 0 : Math.min(3.0, meia * 0.5), celular ? 1.7 : 0.1, 0);
    mundo.scale.setScalar(celular ? 0.5 : Math.min(0.82, meia / 7));
  }
  ajustar(); addEventListener('resize', ajustar);

  // só desenha quando o topo está na tela
  let visivel = true;
  new IntersectionObserver(([e]) => { visivel = e.isIntersecting; if (visivel) requestAnimationFrame(loop); }).observe(canvas);

  const relogio = new THREE.Clock();
  let rolagem = 0;
  addEventListener('scroll', () => { rolagem = Math.min(scrollY / innerHeight, 1.2); }, { passive: true });

  function loop() {
    if (!visivel) return;
    const dt = Math.min(relogio.getDelta(), 0.05), t = relogio.elapsedTime;
    // giro do arrasto (com inércia) que volta devagar para a volta inteira mais próxima
    if (!arrasto) {
      inerciaY *= 0.94; spin += inerciaY;
      if (Math.abs(inerciaY) < 0.004) { const volta = Math.round(spin / (Math.PI * 2)) * Math.PI * 2; spin += (volta - spin) * 0.03; }
    }
    base += ((alvoX * 0.5 + (reduz ? 0 : Math.sin(t * 0.5) * 0.18)) - base) * 0.05;
    logo.rotation.y = base + spin;
    logo.rotation.x += (-alvoY * 0.35 - logo.rotation.x) * 0.05;
    if (giro > 0) { logo.rotation.z = Math.sin(giro * Math.PI) * 0.25; logo.scale.setScalar(2.4 * (1 + Math.sin(giro * Math.PI) * 0.18)); giro = Math.max(0, giro - dt * 1.4); }
    logo.position.y = Math.sin(t * 1.1) * 0.12;
    anel.rotation.z = t * 0.25; anel2.rotation.z = -t * 0.18;
    if (!reduz) for (const o of orbitas) { o.piv.rotation.y = o.fase + t * o.vel; o.mesh.rotation.x += dt * 0.8; o.mesh.rotation.y += dt * 0.6; }
    estrelas.rotation.y = t * 0.01 + alvoX * 0.05; estrelas.rotation.x = alvoY * 0.03;
    for (let i = faiscas.length - 1; i >= 0; i--) {
      const f = faiscas[i]; f.p.position.add(f.v); f.v.multiplyScalar(0.97); f.vida -= dt * 0.8;
      f.p.material.opacity = Math.max(f.vida, 0); f.p.rotation.x += 0.2;
      if (f.vida <= 0) { cena.remove(f.p); f.p.material.dispose(); faiscas.splice(i, 1); }
    }
    cam.position.y = -rolagem * 2.2; cam.position.z = 10 + rolagem * 3;
    renderer.render(cena, cam);
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
  // dá um "play" de boas-vindas
  if (!reduz) setTimeout(explodir, 900);
}
