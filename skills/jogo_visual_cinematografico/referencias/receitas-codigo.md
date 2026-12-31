# Receitas de código (originais, genéricas)

Snippets mínimos para adaptar — não colar sem integrar à qualidade automática e medir. Nenhum asset externo; tudo gerado em código.

## Site (Three.js)

### Ruído procedural → textura (camada 1) + altura p/ normal (camada 2)
```ts
function ruidoTextura(tamanho = 256, escala = 4, base = [122, 96, 64]) {
  const c = document.createElement('canvas'); c.width = c.height = tamanho;
  const g = c.getContext('2d')!;
  const img = g.createImageData(tamanho, tamanho);
  // ruído de valor com grade aleatória + interpolação suave, 2 oitavas
  const grade = (n: number) => Array.from({ length: (n + 1) * (n + 1) }, () => Math.random());
  const g1 = grade(escala), g2 = grade(escala * 2);
  const amostra = (gr: number[], n: number, x: number, y: number) => {
    const fx = x / tamanho * n, fy = y / tamanho * n;
    const ix = Math.floor(fx), iy = Math.floor(fy), tx = fx - ix, ty = fy - iy;
    const s = (a: number, b: number, t: number) => a + (b - a) * t * t * (3 - 2 * t);
    const i = (X: number, Y: number) => gr[(Y % n) * (n + 1) + (X % n)];
    return s(s(i(ix, iy), i(ix + 1, iy), tx), s(i(ix, iy + 1), i(ix + 1, iy + 1), tx), ty);
  };
  const altura = new Float32Array(tamanho * tamanho);
  for (let y = 0; y < tamanho; y++) for (let x = 0; x < tamanho; x++) {
    const v = amostra(g1, escala, x, y) * 0.65 + amostra(g2, escala * 2, x, y) * 0.35;
    altura[y * tamanho + x] = v;
    const k = (y * tamanho + x) * 4, f = 0.75 + v * 0.5;
    img.data[k] = base[0] * f; img.data[k + 1] = base[1] * f; img.data[k + 2] = base[2] * f; img.data[k + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace;
  return { tex, altura, tamanho };
}

function normalDaAltura(altura: Float32Array, tamanho: number, forca = 2) {
  const c = document.createElement('canvas'); c.width = c.height = tamanho;
  const g = c.getContext('2d')!; const img = g.createImageData(tamanho, tamanho);
  const h = (x: number, y: number) => altura[((y + tamanho) % tamanho) * tamanho + ((x + tamanho) % tamanho)];
  for (let y = 0; y < tamanho; y++) for (let x = 0; x < tamanho; x++) {
    const dx = (h(x - 1, y) - h(x + 1, y)) * forca, dy = (h(x, y - 1) - h(x, y + 1)) * forca;
    const inv = 1 / Math.hypot(dx, dy, 1), k = (y * tamanho + x) * 4;
    img.data[k] = (dx * inv * 0.5 + 0.5) * 255; img.data[k + 1] = (dy * inv * 0.5 + 0.5) * 255;
    img.data[k + 2] = (inv * 0.5 + 0.5) * 255; img.data[k + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  const tex = new THREE.CanvasTexture(c); tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  return tex; // normalMap NÃO leva sRGB
}
```

### Roughness por material (camada 3)
```ts
const matTerra  = new THREE.MeshStandardMaterial({ map: texTrilha, roughness: 0.95 });
const matPedraMolhada = new THREE.MeshStandardMaterial({ map: texPedra, normalMap: nPedra, roughness: 0.25 });
const matCristal = new THREE.MeshStandardMaterial({ color: 0x7fe7ff, roughness: 0.08, metalness: 0.1, emissive: 0x1a5f73 });
```

### Ambiente procedural sem HDRI pago (camada 4)
```ts
// Cena mínima (céu gradiente + chão verde) → PMREM → scene.environment
const pmrem = new THREE.PMREMGenerator(renderer);
function ambienteDoHorario(corCeu: number, corChao: number) {
  const s = new THREE.Scene();
  s.background = new THREE.Color(corCeu);
  const chao = new THREE.Mesh(new THREE.CircleGeometry(10), new THREE.MeshBasicMaterial({ color: corChao }));
  chao.rotation.x = -Math.PI / 2; chao.position.y = -2; s.add(chao);
  scene.environment = pmrem.fromScene(s, 0.04).texture; // 1x por troca de horário
}
```

### Bloom barato: sprite de glow (camada 5) — preferido em celular
```ts
function glow(cor = 0xffd76a, escala = 2) {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d')!;
  const grad = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  grad.addColorStop(0, 'rgba(255,255,255,0.9)'); grad.addColorStop(0.35, 'rgba(255,255,255,0.35)');
  grad.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grad; g.fillRect(0, 0, 128, 128);
  const sp = new THREE.Sprite(new THREE.SpriteMaterial({
    map: new THREE.CanvasTexture(c), color: cor, transparent: true,
    blending: THREE.AdditiveBlending, depthWrite: false }));
  sp.scale.setScalar(escala); return sp; // pendurar em cristal/anel/portal; pulsar escala no loop
}
```

### Cone volumétrico barato (camada 8)
```ts
function feixe(cor = 0xffe9a8, comprimento = 12, abertura = 2.4) {
  const geo = new THREE.ConeGeometry(abertura, comprimento, 24, 1, true);
  const mat = new THREE.MeshBasicMaterial({ color: cor, transparent: true, opacity: 0.14,
    blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false });
  const cone = new THREE.Mesh(geo, mat);
  cone.geometry.translate(0, -comprimento / 2, 0); // origem na ponta (lâmpada)
  return cone; // apontar com lookAt/quaternion; fade extra via vertex colors se precisar
}
```

### Velocidade sem blur caro (camada 9)
```ts
// no loop: fov abre com a velocidade, volta suave
const fovAlvo = 62 + Math.min(10, velocidade * 0.35);
camera.fov += (fovAlvo - camera.fov) * 0.06; camera.updateProjectionMatrix();
// + linhas de velocidade: sprites finos nas bordas, opacidade ∝ velocidade (pool fixo)
```

### Color grading (camada 10)
```ts
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.08;               // calibrar por mapa/horário
renderer.outputColorSpace = THREE.SRGBColorSpace;
// saturação/contraste: preferir paleta/luz da cena; shader de pós só Bonita/PC e medido.
```

### Qualidade automática (vale para todas)
```ts
// FPS sustentado decide; nunca UI técnica ao jogador
let ema = 16; // ms por quadro
function quadro(dtMs: number) {
  ema = ema * 0.95 + dtMs * 0.05;
  if (ema > 26 && nivel > 0) baixarNivel();       // corta partículas/glow/reflexo antes de resolução
  else if (ema < 15 && nivel < maximo) subirNivel();
}
```

## TikTok (canvas 2D, sem DOM)

### Glow / bloom desenhado (camada 5)
```js
function glow(ctx, x, y, r, cor) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, cor + 'cc'); g.addColorStop(1, cor + '00');
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.restore();
}
```

### Reflexo falso na água (camada 6)
```js
// desenhar o objeto espelhado com alpha baixo + ondulação por fatias
ctx.save(); ctx.globalAlpha = 0.28; ctx.translate(0, 2 * yAgua); ctx.scale(1, -1);
desenharObjeto(); ctx.restore();
// por cima: faixas horizontais translúcidas deslocadas com o tempo (brilho do rio)
```

### Partículas com pool e teto (camada 7)
```js
const pool = Array.from({ length: 900 }, () => ({ viva: false }));
function soltar(x, y, vx, vy, vida, cor, tam) {
  const p = pool.find(p => !p.viva); if (!p) return; // teto = tamanho do pool por qualidade
  Object.assign(p, { viva: true, x, y, vx, vy, vida, cor, tam });
}
```

### Grading + vinheta (camada 10)
```js
function grading(ctx, w, h, corOverlay, forca = 0.08) {
  ctx.fillStyle = corOverlay; ctx.globalAlpha = forca; ctx.fillRect(0, 0, w, h); ctx.globalAlpha = 1;
  const g = ctx.createRadialGradient(w/2, h/2, Math.min(w,h)*0.45, w/2, h/2, Math.max(w,h)*0.75);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.28)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, w, h); // HUD desenhado DEPOIS, fora do grading
}
```

### Velocidade (camada 9)
```js
// linhas radiais a partir do centro, comprimento/opacidade ∝ velocidade; só acima do limiar
function linhasVelocidade(ctx, w, h, v) {
  if (v < 14) return;
  ctx.save(); ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = 2;
  for (let i = 0; i < 14; i++) {
    const a = (i / 14) * Math.PI * 2 + (performance.now() / 900 + i) % 0.4;
    const r0 = Math.min(w, h) * 0.42, r1 = r0 + v * 2.2;
    ctx.beginPath();
    ctx.moveTo(w/2 + Math.cos(a) * r0, h/2 + Math.sin(a) * r0);
    ctx.lineTo(w/2 + Math.cos(a) * r1, h/2 + Math.sin(a) * r1); ctx.stroke();
  }
  ctx.restore();
}
```
