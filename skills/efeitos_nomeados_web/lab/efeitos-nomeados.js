/* Efeitos nomeados — catálogo chamável pelo nome (skill efeitos_nomeados_web).
   Aprendido dos vídeos de referência do usuário (2026-12-30):
   leva 1: +10 efeitos pelo NOME, 10 barras de menu, 20 coisas de sistema,
   10 detalhes de design, 9 regras pra parecer rápido.
   leva 2: bibliotecas front-end (Lenis/GSAP/React Bits), sites de vibe
   coder (fundo de partículas, OriginKit, DaisyUI), 10 efeitos sem cara
   de IA (cursor líquido, cilindro, túnel, gênio...) e o feijão com
   arroz do app (stack — aqui só o equivalente grátis dele).
   Sem biblioteca externa/CDN: tudo reimplementado leve em JS/CSS puro.
   Camada visual da prévia/site: não toca pedido, pagamento nem painel.
   Celular fraco reduz qualidade (menos partículas/rastro), nunca desliga. */
(function () {
  "use strict";
  var reduced = !!(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  var weak = (navigator.hardwareConcurrency || 8) <= 2 ||
             (navigator.deviceMemory || 8) <= 2 ||
             !!(navigator.connection && navigator.connection.saveData);
  if (weak && document.body) document.body.classList.add("fx-fraco");

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>\"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ptr(e, el) {
    var r = el.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top, w: r.width, h: r.height,
             px: clamp((e.clientX - r.left) / r.width, 0, 1),
             py: clamp((e.clientY - r.top) / r.height, 0, 1) };
  }

  /* ---- assinatura por nicho (25 nichos reais da prévia) ----
     [efeito, título, texto, cor, cor2] */
  var ASSINATURA = {
    hamburgueria: ["vista-explodida", "Por dentro do seu burger", "Role e veja o burger se desmontar camada por camada.", "#ea580c", "#f5c542"],
    pizzaria:     ["scroll-que-enche", "O queijo enche a tela", "Continue rolando e veja a página encher igual a uma pizza saindo do forno.", "#dc2626", "#ffb03d"],
    restaurante:  ["rastro-de-fotos", "Passe o dedo e veja os pratos", "Toque e arraste: os pratos da casa aparecem no rastro.", "#17a34a", "#f5c542"],
    lanchonete:   ["botao-venom", "O molho segue você", "Mova o dedo perto do botão e veja o molho da casa acompanhar.", "#ea580c", "#f5c542"],
    churrascaria: ["modo-lanterna", "A brasa no escuro", "Arraste o dedo: a luz revela a carne no ponto.", "#b45309", "#ff7847"],
    marmita:      ["scroll-que-enche", "Sua marmita enchendo", "Role a página e veja a marmita encher até o topo.", "#17a34a", "#ffb03d"],
    choperia:     ["scroll-que-enche", "O copo enche rolando", "Continue rolando: o chopp sobe com colarinho e tudo.", "#b45309", "#f5c542"],
    cafeteria:    ["distorcao-liquida", "O café ondula no toque", "Toque e arraste sobre a foto: ela ondula igual café na xícara.", "#92400e", "#f5c542"],
    padaria:      ["antes-e-depois", "Da massa ao pão quentinho", "Arraste a linha e veja a fornada virar pão dourado.", "#b45309", "#ffb03d"],
    acaiteria:    ["scroll-que-enche", "A tigela enche rolando", "Role e veja o açaí subir até transbordar de recheio.", "#7c3aed", "#db2777"],
    sushi:        ["giro-3d-produto", "O combinado gira rolando", "Role a página: o prato gira em 3D igual vitrine de verdade.", "#0d9488", "#f5c542"],
    doceria:      ["rastro-de-fotos", "Um rastro de doçura", "Arraste o dedo e os doces da vitrine aparecem atrás.", "#db2777", "#f5c542"],
    barbearia:    ["antes-e-depois", "Antes e depois do corte", "Arraste a linha e compare: é assim que o cliente se convence.", "#111827", "#f5c542"],
    salao:        ["antes-e-depois", "Antes e depois da transformação", "Arraste a linha e veja o resultado do salão.", "#db2777", "#f5c542"],
    moda:         ["carrossel-cilindro", "A coleção em cilindro 3D", "Arraste de lado: a coleção gira num cilindro de verdade.", "#7c3aed", "#db2777"],
    loja:         ["vidro-estilhacado", "Quebre a vitrine", "Toque na vitrine: o vidro estilhaça e a coleção aparece atrás.", "#2563eb", "#38bdf8"],
    farmacia:     ["retrato-de-particulas", "Cuidado em cada pontinho", "Passe o dedo: os pontinhos fogem e voltam pro lugar.", "#0d9488", "#38bdf8"],
    clinica:      ["retrato-de-particulas", "Tecnologia que cuida", "Toque na imagem: as partículas reagem e se reorganizam.", "#2563eb", "#38bdf8"],
    academia:     ["objeto-com-inercia", "Arraste o treino", "Arraste e solte: o card desliza com inércia e volta elástico.", "#dc2626", "#f5c542"],
    petshop:      ["rastro-de-fotos", "Pegadas de fotos", "Arraste o dedo e veja os hóspedes da casa no rastro.", "#ea580c", "#25d366"],
    mercado:      ["scroll-que-enche", "O carrinho enche rolando", "Role a página e veja as ofertas encherem a tela.", "#17a34a", "#ffb03d"],
    imobiliaria:  ["antes-e-depois", "Da planta ao lar", "Arraste a linha: o desenho vira a casa dos sonhos.", "#2563eb", "#f5c542"],
    oficina:      ["vista-explodida", "O motor aberto pra você", "Role e veja as peças se separarem — diagnóstico transparente.", "#374151", "#f5c542"],
    servicos:     ["antes-e-depois", "Antes e depois do serviço", "Arraste a linha e prove o resultado pro cliente.", "#0d9488", "#25d366"],
    outro:        ["fundo-de-particulas", "Seu negócio em movimento", "Toque no fundo: as partículas fogem do dedo e voltam.", "#17a34a", "#f5c542"]
  };

  /* ================= os 10 efeitos ================= */
  var EFEITOS = {
    "antes-e-depois": function (stage, imgs) {
      stage.classList.add("fx-ad");
      stage.innerHTML =
        '<img class="fx-ad-antes" src="' + esc(imgs[0]) + '" alt="">' +
        '<img class="fx-ad-depois" src="' + esc(imgs[1] || imgs[0]) + '" alt="">' +
        '<span class="fx-tag fx-tag--a">ANTES</span><span class="fx-tag fx-tag--d">DEPOIS</span>' +
        '<div class="fx-ad-linha"></div><span class="fx-hint">Arraste a linha</span>';
      var drag = false;
      function set(e) { stage.style.setProperty("--fx-x", (ptr(e, stage).px * 100).toFixed(1) + "%"); }
      stage.addEventListener("pointerdown", function (e) { drag = true; set(e); });
      stage.addEventListener("pointermove", function (e) { if (drag) set(e); });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (ev) {
        stage.addEventListener(ev, function () { drag = false; });
      });
    },
    "scroll-que-enche": function (stage, imgs, ctx) {
      stage.classList.add("fx-enche");
      stage.innerHTML =
        '<img class="fx-enche-foto" src="' + esc(imgs[0]) + '" alt="">' +
        '<div class="fx-enche-liquido"></div><div class="fx-enche-pct">0%</div>' +
        '<span class="fx-hint">Role a página pra encher</span>';
      var liq = stage.querySelector(".fx-enche-liquido");
      var pct = stage.querySelector(".fx-enche-pct");
      ctx.onScroll(function (p) {
        var v = Math.round(clamp(p, 0, 1) * 100);
        liq.style.height = v + "%"; pct.textContent = v + "%";
      });
    },
    "modo-lanterna": function (stage, imgs) {
      stage.classList.add("fx-lanterna");
      stage.innerHTML =
        '<img class="fx-lant-foto" src="' + esc(imgs[0]) + '" alt="">' +
        '<div class="fx-lant-escuro"></div><span class="fx-hint">Arraste: seu dedo é a luz</span>';
      function move(e) {
        var p = ptr(e, stage);
        stage.style.setProperty("--fx-mx", p.x + "px");
        stage.style.setProperty("--fx-my", p.y + "px");
      }
      stage.addEventListener("pointermove", move);
      stage.addEventListener("pointerdown", move);
    },
    "vista-explodida": function (stage, imgs, ctx) {
      stage.classList.add("fx-explodida");
      var rotulos = ["Camada 1", "Camada 2", "Camada 3"];
      stage.innerHTML = [0, 1, 2].map(function (i) {
        return '<div class="fx-camada" data-camada="' + i + '"><img src="' +
          esc(imgs[i % imgs.length]) + '" alt=""><span>' + rotulos[i] + "</span></div>";
      }).join("") + '<span class="fx-hint">Role pra desmontar</span>';
      var camadas = stage.querySelectorAll(".fx-camada");
      ctx.onScroll(function (p) {
        camadas.forEach(function (c, i) {
          var aberto = clamp(p, 0, 1);
          var y = 18 + i * (34 + aberto * 62);
          var rot = (i - 1) * aberto * 5;
          c.style.top = "0px";
          c.style.transform = "translate(-50%," + y + "px) rotate(" + rot + "deg) scale(" +
            (1 - i * 0.04) + ")";
          c.style.zIndex = 3 - i;
        });
        stage.style.minHeight = (250 + clamp(p, 0, 1) * 130) + "px";
      });
    },
    "rastro-de-fotos": function (stage, imgs) {
      stage.classList.add("fx-rastro");
      stage.innerHTML = '<img class="fx-rastro-base" src="' + esc(imgs[0]) + '" alt="">' +
        '<span class="fx-hint">Arraste o dedo aqui</span>';
      var ultimo = 0, idx = 0;
      function soltar(e) {
        var agora = Date.now();
        if (agora - ultimo < (weak ? 170 : 90)) return;
        ultimo = agora;
        var p = ptr(e, stage);
        var img = document.createElement("img");
        img.className = "fx-rastro-foto";
        img.src = imgs[idx++ % imgs.length]; img.alt = "";
        img.style.left = p.x + "px"; img.style.top = p.y + "px";
        img.style.setProperty("--fx-r", (Math.random() * 24 - 12).toFixed(1) + "deg");
        stage.appendChild(img);
        setTimeout(function () { img.remove(); }, 1200);
      }
      stage.addEventListener("pointermove", soltar);
      stage.addEventListener("pointerdown", soltar);
    },
    "paralaxe-3d": function (stage, imgs, ctx) {
      stage.classList.add("fx-paralaxe");
      stage.innerHTML =
        '<div class="fx-p3d-card"><img src="' + esc(imgs[0]) + '" alt="">' +
        '<span class="fx-p3d-nome">' + esc(ctx.nome || "") + "</span>" +
        '<img class="fx-p3d-frente" src="' + esc(imgs[1] || imgs[0]) + '" alt=""></div>' +
        '<span class="fx-hint">Toque e incline</span>';
      var card = stage.querySelector(".fx-p3d-card");
      function tilt(e) {
        var p = ptr(e, stage);
        card.style.transform = "rotateY(" + ((p.px - .5) * 22).toFixed(2) +
          "deg) rotateX(" + ((.5 - p.py) * 16).toFixed(2) + "deg)";
      }
      stage.addEventListener("pointermove", tilt);
      stage.addEventListener("pointerdown", tilt);
      stage.addEventListener("pointerleave", function () {
        card.style.transition = "transform .5s ease"; card.style.transform = "";
        setTimeout(function () { card.style.transition = ""; }, 520);
      });
    },
    "distorcao-liquida": function (stage, imgs) {
      stage.classList.add("fx-liquida");
      stage.innerHTML = '<img src="' + esc(imgs[0]) + '" alt="">' +
        '<span class="fx-hint">Toque e arraste: a foto ondula</span>' +
        '<svg width="0" height="0" style="position:absolute"><filter id="fx-liquido-filtro">' +
        '<feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="2" seed="7" result="n"/>' +
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="0" id="fx-liquido-disp"/>' +
        "</filter></svg>";
      var disp = stage.querySelector("#fx-liquido-disp");
      var turb = stage.querySelector("feTurbulence");
      var raf = 0, t = 0, ativo = false;
      function loop() {
        if (!ativo) return;
        t += 0.06;
        if (disp) disp.setAttribute("scale", (weak ? 14 : 26) * Math.min(1, t));
        if (turb) turb.setAttribute("baseFrequency",
          (0.012 + Math.sin(t * 2) * 0.004).toFixed(4) + " 0.02");
        raf = requestAnimationFrame(loop);
      }
      function liga() {
        if (reduced) return;
        ativo = true; t = 0; stage.classList.add("fx-ondulando");
        cancelAnimationFrame(raf); loop();
      }
      function desliga() {
        ativo = false; cancelAnimationFrame(raf);
        if (disp) disp.setAttribute("scale", "0");
        stage.classList.remove("fx-ondulando");
      }
      stage.addEventListener("pointerdown", liga);
      stage.addEventListener("pointermove", function (e) { if (e.buttons || e.pointerType === "touch") liga(); });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (ev) {
        stage.addEventListener(ev, desliga);
      });
    },
    "botao-venom": function (stage, imgs, ctx) {
      stage.classList.add("fx-venom");
      stage.innerHTML =
        '<span class="fx-gosma"></span><span class="fx-gosma"></span><span class="fx-gosma"></span>' +
        '<button type="button" class="fx-venom-btn">' + esc(ctx.cta || "Pedir agora") + "</button>" +
        '<span class="fx-hint">Mova o dedo perto do botão</span>';
      var gosmas = stage.querySelectorAll(".fx-gosma");
      var btn = stage.querySelector(".fx-venom-btn");
      var alvo = { x: 0, y: 0 }, pos = [{ x: 0, y: 0 }, { x: 0, y: 0 }, { x: 0, y: 0 }];
      var rodando = false;
      function centro() {
        var r = stage.getBoundingClientRect();
        alvo = { x: r.width / 2, y: r.height / 2 };
        pos.forEach(function (p) { p.x = alvo.x; p.y = alvo.y; });
      }
      centro();
      function loop() {
        var seguir = alvo, mexeu = false;
        pos.forEach(function (p, i) {
          p.x += (seguir.x - p.x) * (0.22 - i * 0.05);
          p.y += (seguir.y - p.y) * (0.22 - i * 0.05);
          gosmas[i].style.left = p.x + "px"; gosmas[i].style.top = p.y + "px";
          var esc2 = 1 - i * 0.24;
          gosmas[i].style.width = gosmas[i].style.height = (74 * esc2) + "px";
          if (Math.abs(seguir.x - p.x) > .5 || Math.abs(seguir.y - p.y) > .5) mexeu = true;
          seguir = p;
        });
        if (mexeu && !reduced) requestAnimationFrame(loop); else rodando = false;
      }
      stage.addEventListener("pointermove", function (e) {
        var p = ptr(e, stage); alvo = { x: p.x, y: p.y };
        if (!rodando) { rodando = true; requestAnimationFrame(loop); }
      });
      btn.addEventListener("click", function () {
        btn.classList.remove("fx-pulso"); void btn.offsetWidth; btn.classList.add("fx-pulso");
        if (navigator.vibrate) try { navigator.vibrate(12); } catch (e) {}
        if (ctx.wa) window.open(ctx.wa, "_blank", "noopener");
      });
    },
    "vidro-estilhacado": function (stage, imgs) {
      stage.classList.add("fx-vidro");
      var cortes = [
        "polygon(0 0,55% 0,42% 52%,0 38%)", "polygon(55% 0,100% 0,100% 44%,42% 52%)",
        "polygon(0 38%,42% 52%,38% 100%,0 100%)", "polygon(42% 52%,100% 44%,100% 100%,38% 100%)"
      ];
      stage.innerHTML =
        '<img class="fx-vidro-atras" src="' + esc(imgs[1] || imgs[0]) + '" alt="">' +
        cortes.map(function (c) {
          return '<div class="fx-caco" style="clip-path:' + c + '"><img src="' +
            esc(imgs[0]) + '" alt=""></div>';
        }).join("") + '<span class="fx-hint">Toque pra quebrar a vitrine</span>';
      var quebrado = false;
      stage.addEventListener("pointerdown", function () {
        quebrado = !quebrado;
        stage.classList.toggle("fx-quebrado", quebrado);
        stage.querySelectorAll(".fx-caco").forEach(function (c, i) {
          c.style.transform = quebrado
            ? "translate(" + ((i % 2 ? 1 : -1) * 46) + "px," + (i < 2 ? -34 : 40) +
              "px) rotate(" + ((i % 2 ? 1 : -1) * 9) + "deg)"
            : "";
        });
        var hint = stage.querySelector(".fx-hint");
        if (hint) hint.textContent = quebrado ? "Toque pra fechar a vitrine" : "Toque pra quebrar a vitrine";
        if (navigator.vibrate) try { navigator.vibrate(16); } catch (e) {}
      });
    },
    "retrato-de-particulas": function (stage, imgs) {
      stage.classList.add("fx-particulas");
      stage.innerHTML = '<canvas></canvas><span class="fx-hint">Passe o dedo: os pontinhos fogem</span>';
      var canvas = stage.querySelector("canvas");
      var ctx2 = canvas.getContext("2d");
      var pontos = [], mouse = { x: -999, y: -999 }, raf = 0, visivel = true;
      var img = new Image();
      img.crossOrigin = "anonymous";
      img.onload = function () { montar(); };
      img.onerror = function () { montar(true); };
      img.src = imgs[0];
      function montar(semFoto) {
        var r = stage.getBoundingClientRect();
        var W = canvas.width = Math.max(280, Math.round(r.width));
        var H = canvas.height = Math.max(220, Math.round(r.height));
        var passo = weak ? 13 : 9;
        var off = document.createElement("canvas");
        off.width = W; off.height = H;
        var octx = off.getContext("2d");
        var dados = null;
        if (!semFoto) {
          try {
            var esc3 = Math.max(W / img.width, H / img.height);
            octx.drawImage(img, (W - img.width * esc3) / 2, (H - img.height * esc3) / 2,
              img.width * esc3, img.height * esc3);
            dados = octx.getImageData(0, 0, W, H).data;
          } catch (e) { dados = null; }
        }
        pontos = [];
        for (var y = passo / 2; y < H; y += passo) {
          for (var x = passo / 2; x < W; x += passo) {
            var cor = "rgba(255,255,255,.85)";
            if (dados) {
              var i = (Math.floor(y) * W + Math.floor(x)) * 4;
              cor = "rgb(" + dados[i] + "," + dados[i + 1] + "," + dados[i + 2] + ")";
            }
            pontos.push({ x: x, y: y, ox: x, oy: y, vx: 0, vy: 0, cor: cor });
          }
        }
        desenhar();
      }
      function desenhar() {
        var W = canvas.width, H = canvas.height;
        ctx2.clearRect(0, 0, W, H);
        var mexeu = false;
        pontos.forEach(function (p) {
          var dx = p.x - mouse.x, dy = p.y - mouse.y;
          var d2 = dx * dx + dy * dy;
          if (d2 < 6400 && d2 > 0.01) {
            var d = Math.sqrt(d2), f = (80 - d) / 80 * 2.4;
            p.vx += dx / d * f; p.vy += dy / d * f;
          }
          p.vx += (p.ox - p.x) * 0.045; p.vy += (p.oy - p.y) * 0.045;
          p.vx *= 0.86; p.vy *= 0.86;
          p.x += p.vx; p.y += p.vy;
          if (Math.abs(p.vx) > .05 || Math.abs(p.vy) > .05) mexeu = true;
          ctx2.fillStyle = p.cor;
          ctx2.beginPath(); ctx2.arc(p.x, p.y, weak ? 2.4 : 2.9, 0, 6.283); ctx2.fill();
        });
        if (mexeu && visivel && !reduced) raf = requestAnimationFrame(desenhar);
      }
      stage.addEventListener("pointermove", function (e) {
        var p = ptr(e, stage);
        var r = stage.getBoundingClientRect();
        mouse.x = p.x * canvas.width / r.width;
        mouse.y = p.y * canvas.height / r.height;
        cancelAnimationFrame(raf); raf = requestAnimationFrame(desenhar);
      });
      stage.addEventListener("pointerleave", function () { mouse.x = mouse.y = -999; });
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (en) {
          visivel = en[0].isIntersecting;
          if (visivel) desenhar();
        }).observe(stage);
      }
    },

    /* ===== leva 2: 10 efeitos sem cara de IA + fundo de partículas ===== */
    "cursor-liquido": function (stage, imgs) {
      /* Liquid cursor reveal: o dedo abre uma bolha líquida que revela
         a segunda foto atrás da primeira */
      stage.classList.add("fx-cursor-liquido");
      stage.innerHTML =
        '<img class="fx-cl-base" src="' + esc(imgs[0]) + '" alt="">' +
        '<img class="fx-cl-atras" src="' + esc(imgs[1] || imgs[0]) + '" alt="">' +
        '<span class="fx-hint">Arraste: o cursor líquido revela</span>';
      var alvo = { x: 50, y: 50 }, pos = { x: 50, y: 50 }, rodando = false;
      function loop() {
        pos.x += (alvo.x - pos.x) * 0.16; pos.y += (alvo.y - pos.y) * 0.16;
        var vel = Math.abs(alvo.x - pos.x) + Math.abs(alvo.y - pos.y);
        stage.style.setProperty("--fx-mx", pos.x + "%");
        stage.style.setProperty("--fx-my", pos.y + "%");
        stage.style.setProperty("--fx-raio", (weak ? 74 : 96) + Math.min(46, vel * 2.2) + "px");
        if (vel > 0.08 && !reduced) requestAnimationFrame(loop); else rodando = false;
      }
      function move(e) {
        var p = ptr(e, stage); alvo = { x: p.px * 100, y: p.py * 100 };
        if (!rodando) { rodando = true; requestAnimationFrame(loop); }
      }
      stage.addEventListener("pointermove", move);
      stage.addEventListener("pointerdown", move);
    },
    "carrossel-cilindro": function (stage, imgs) {
      /* Cylinder carousel: fotos num cilindro 3D que gira no arrasto */
      stage.classList.add("fx-cilindro");
      var n = Math.max(6, imgs.length * 3);
      var paineis = "";
      for (var i = 0; i < n; i++)
        paineis += '<div class="fx-cil-painel" style="transform:rotateY(' +
          (i * 360 / n) + 'deg) translateZ(var(--fx-cil-r,190px))"><img src="' +
          esc(imgs[i % imgs.length]) + '" alt=""></div>';
      stage.innerHTML = '<div class="fx-cil-cena"><div class="fx-cil-anel">' +
        paineis + '</div></div><span class="fx-hint">Arraste de lado pra girar</span>';
      var anel = stage.querySelector(".fx-cil-anel");
      var ang = 0, vel = 0.25, arrastando = false, ultimoX = 0, raf = 0;
      function loop() {
        if (!arrastando) { ang += vel; vel *= 0.96; if (Math.abs(vel) < 0.12) vel = 0.12; }
        anel.style.transform = "rotateY(" + ang.toFixed(2) + "deg)";
        if (!reduced) raf = requestAnimationFrame(loop);
      }
      stage.addEventListener("pointerdown", function (e) {
        arrastando = true; ultimoX = e.clientX; vel = 0;
      });
      stage.addEventListener("pointermove", function (e) {
        if (!arrastando) return;
        var dx = e.clientX - ultimoX; ultimoX = e.clientX;
        ang += dx * 0.45; vel = dx * 0.45;
      });
      ["pointerup", "pointercancel", "pointerleave"].forEach(function (ev) {
        stage.addEventListener(ev, function () { arrastando = false; });
      });
      if (reduced) anel.style.transform = "rotateY(-18deg)"; else loop();
    },
    "giro-3d-produto": function (stage, imgs, ctx) {
      /* 3D product flip: o produto gira no scroll, frente e verso */
      stage.classList.add("fx-giro3d");
      stage.innerHTML =
        '<div class="fx-giro-card"><div class="fx-giro-frente"><img src="' +
        esc(imgs[0]) + '" alt=""></div><div class="fx-giro-verso"><img src="' +
        esc(imgs[1] || imgs[0]) + '" alt=""><span>' + esc(ctx.nome || "") +
        '</span></div></div><span class="fx-hint">Role pra girar o produto</span>';
      var card = stage.querySelector(".fx-giro-card");
      ctx.onScroll(function (p) {
        card.style.transform = "rotateY(" + (clamp(p, 0, 1) * 360).toFixed(1) +
          "deg) rotateX(" + (Math.sin(clamp(p, 0, 1) * 6.28) * 7).toFixed(1) + "deg)";
      });
    },
    "objeto-com-inercia": function (stage, imgs, ctx) {
      /* Object click momentum: arrasta, solta, desliza e volta elástico */
      stage.classList.add("fx-inercia");
      stage.innerHTML =
        '<div class="fx-inercia-card"><img src="' + esc(imgs[0]) + '" alt="">' +
        '<span>' + esc(ctx.nome || "Arraste e solte") + "</span></div>" +
        '<span class="fx-hint">Arraste e solte: tem inércia</span>';
      var card = stage.querySelector(".fx-inercia-card");
      var x = 0, y = 0, vx = 0, vy = 0, arrastando = false, lx = 0, ly = 0, raf = 0;
      function desenhar() {
        card.style.transform = "translate(calc(-50% + " + x.toFixed(1) +
          "px),calc(-50% + " + y.toFixed(1) + "px)) rotate(" + (x * 0.045).toFixed(2) + "deg)";
      }
      function loop() {
        if (arrastando) return;
        vx += -x * 0.055; vy += -y * 0.055; vx *= 0.88; vy *= 0.88;
        x += vx; y += vy; desenhar();
        if (Math.abs(vx) + Math.abs(vy) + Math.abs(x) + Math.abs(y) > 0.4 && !reduced)
          raf = requestAnimationFrame(loop);
      }
      stage.addEventListener("pointerdown", function (e) {
        arrastando = true; lx = e.clientX; ly = e.clientY; vx = vy = 0;
        cancelAnimationFrame(raf);
      });
      stage.addEventListener("pointermove", function (e) {
        if (!arrastando) return;
        vx = e.clientX - lx; vy = e.clientY - ly;
        x += vx; y += vy; lx = e.clientX; ly = e.clientY; desenhar();
      });
      ["pointerup", "pointercancel"].forEach(function (ev) {
        stage.addEventListener(ev, function () {
          if (!arrastando) return; arrastando = false;
          vx *= 1.6; vy *= 1.6; loop();
        });
      });
      desenhar();
    },
    "tunel-hiperspaco": function (stage, imgs, ctx) {
      /* Hyperspace tunnel: anéis/fotos voando em direção ao visitante */
      stage.classList.add("fx-tunel");
      var aneis = "";
      for (var i = 0; i < (weak ? 7 : 11); i++)
        aneis += '<div class="fx-tunel-anel" style="animation-delay:' +
          (-i * 0.55) + 's"><img src="' + esc(imgs[i % imgs.length]) + '" alt=""></div>';
      stage.innerHTML = aneis + '<span class="fx-hint">O túnel da casa</span>';
      if (reduced) stage.classList.add("fx-tunel-parado");
    },
    "scroll-genio": function (stage, imgs, ctx) {
      /* Genie scroll: a foto estica igual gênio conforme a velocidade */
      stage.classList.add("fx-genio");
      stage.innerHTML = '<img src="' + esc(imgs[0]) + '" alt="">' +
        '<span class="fx-hint">Role rápido: a foto estica</span>';
      var img = stage.querySelector("img");
      var ultimoP = 0, estica = 0, raf = 0;
      ctx.onScroll(function (p) {
        var vel = clamp((p - ultimoP) * 26, -0.55, 0.55);
        ultimoP = p;
        if (Math.abs(vel) > Math.abs(estica)) estica = vel;
        cancelAnimationFrame(raf);
        (function volta() {
          estica *= 0.9;
          img.style.transform = "scaleY(" + (1 + Math.abs(estica)).toFixed(3) +
            ") skewY(" + (estica * 9).toFixed(2) + "deg)";
          if (Math.abs(estica) > 0.004 && !reduced) raf = requestAnimationFrame(volta);
          else img.style.transform = "";
        })();
      });
    },
    "revelar-clip": function (stage, imgs) {
      /* Clip-path reveal: toque e a foto abre num círculo pro próximo */
      stage.classList.add("fx-clip");
      stage.innerHTML =
        '<img class="fx-clip-base" src="' + esc(imgs[0]) + '" alt="">' +
        '<img class="fx-clip-topo" src="' + esc(imgs[1] || imgs[0]) + '" alt="">' +
        '<span class="fx-hint">Toque: revela em círculo</span>';
      var aberto = false;
      stage.addEventListener("pointerdown", function (e) {
        var p = ptr(e, stage);
        stage.style.setProperty("--fx-mx", p.x + "px");
        stage.style.setProperty("--fx-my", p.y + "px");
        aberto = !aberto;
        stage.classList.toggle("fx-clip-aberto", aberto);
      });
    },
    "fundo-de-particulas": function (stage, imgs, ctx) {
      /* Fundo animado de partículas (site de vibe coder), leve:
         pontinhos ligados por linhas, fogem do dedo */
      stage.classList.add("fx-fundo-particulas");
      stage.innerHTML = '<canvas></canvas><div class="fx-fp-nome">' +
        esc(ctx.nome || "") + '</div><span class="fx-hint">Toque no fundo</span>';
      var canvas = stage.querySelector("canvas");
      var c2 = canvas.getContext("2d");
      var r = stage.getBoundingClientRect();
      var W = canvas.width = Math.max(280, Math.round(r.width));
      var H = canvas.height = Math.max(220, Math.round(r.height));
      var cor = getComputedStyle(stage).getPropertyValue("--fx-cor2") || "#f5c542";
      var n = weak ? 34 : 64, pts = [], mouse = { x: -999, y: -999 };
      for (var i = 0; i < n; i++)
        pts.push({ x: Math.random() * W, y: Math.random() * H,
                   vx: (Math.random() - .5) * .45, vy: (Math.random() - .5) * .45 });
      var visivel = true, raf = 0;
      function desenhar() {
        c2.clearRect(0, 0, W, H);
        pts.forEach(function (p) {
          var dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy;
          if (d2 < 8100 && d2 > 1) { var d = Math.sqrt(d2); p.vx += dx / d * .06; p.vy += dy / d * .06; }
          p.vx *= .985; p.vy *= .985;
          if (Math.abs(p.vx) < .12) p.vx += (Math.random() - .5) * .02;
          if (Math.abs(p.vy) < .12) p.vy += (Math.random() - .5) * .02;
          p.x += p.vx; p.y += p.vy;
          if (p.x < 0 || p.x > W) p.vx *= -1;
          if (p.y < 0 || p.y > H) p.vy *= -1;
          p.x = clamp(p.x, 0, W); p.y = clamp(p.y, 0, H);
          c2.fillStyle = cor; c2.beginPath();
          c2.arc(p.x, p.y, 2, 0, 6.283); c2.fill();
        });
        c2.strokeStyle = "rgba(255,255,255,.16)"; c2.lineWidth = 1;
        for (var a = 0; a < pts.length; a++)
          for (var b = a + 1; b < pts.length; b++) {
            var dx2 = pts[a].x - pts[b].x, dy2 = pts[a].y - pts[b].y;
            if (dx2 * dx2 + dy2 * dy2 < 8100) {
              c2.beginPath(); c2.moveTo(pts[a].x, pts[a].y);
              c2.lineTo(pts[b].x, pts[b].y); c2.stroke();
            }
          }
        if (visivel && !reduced) raf = requestAnimationFrame(desenhar);
      }
      stage.addEventListener("pointermove", function (e) {
        var p = ptr(e, stage), rr = stage.getBoundingClientRect();
        mouse.x = p.x * W / rr.width; mouse.y = p.y * H / rr.height;
      });
      stage.addEventListener("pointerleave", function () { mouse.x = mouse.y = -999; });
      if ("IntersectionObserver" in window)
        new IntersectionObserver(function (en) {
          visivel = en[0].isIntersecting;
          cancelAnimationFrame(raf);
          if (visivel) desenhar();
        }).observe(stage);
      desenhar();
    },
    /* ===== leva 3 (2026-12-31): 10 transições que a IA só faz se pedir ===== */
    "brilho-na-borda": function (stage, imgs) {
      stage.classList.add("fx-borda");
      stage.innerHTML = '<img src="' + esc(imgs[0]) + '" alt="">' +
        '<div class="fx-borda-luz"></div><span class="fx-hint">Toque: a borda acende carregando</span>';
      stage.addEventListener("pointerdown", function () {
        stage.classList.remove("fx-borda-on"); void stage.offsetWidth;
        stage.classList.add("fx-borda-on");
        setTimeout(function(){ stage.classList.remove("fx-borda-on"); }, 2400);
      });
    },
    "caminho-em-curva": function (stage, imgs) {
      stage.classList.add("fx-curva");
      stage.innerHTML = '<img class="fx-curva-foto" src="' + esc(imgs[0]) + '" alt="">' +
        '<button type="button" class="fx-curva-btn">Adicionar</button>' +
        '<span class="fx-curva-cesta" aria-hidden="true">🛒<b>0</b></span>' +
        '<span class="fx-hint">Toque em Adicionar: voa em curva</span>';
      var n = 0, badge = stage.querySelector(".fx-curva-cesta b");
      stage.querySelector(".fx-curva-btn").addEventListener("click", function () {
        var foto = stage.querySelector(".fx-curva-foto").getBoundingClientRect();
        var cesta = stage.querySelector(".fx-curva-cesta").getBoundingClientRect();
        var v = document.createElement("img"); v.src = imgs[0]; v.className = "fx-curva-voo";
        v.style.left = (foto.left + foto.width/2 - 26) + "px";
        v.style.top = (foto.top + foto.height/2 - 26) + "px";
        document.body.appendChild(v);
        var dx = cesta.left + cesta.width/2 - (foto.left + foto.width/2);
        var dy = cesta.top + cesta.height/2 - (foto.top + foto.height/2);
        if (v.animate) v.animate([
          { transform: "translate(0,0) scale(1)", opacity: 1 },
          { transform: "translate(" + dx*0.55 + "px," + (dy - 130) + "px) scale(.55)", opacity: 1, offset: .55 },
          { transform: "translate(" + dx + "px," + dy + "px) scale(.12)", opacity: .4 }
        ], { duration: reduced ? 1 : 750, easing: "cubic-bezier(.3,.7,.4,1)" })
          .onfinish = function(){ v.remove(); badge.textContent = ++n; };
        else { v.remove(); badge.textContent = ++n; }
      });
    },
    "amassa-e-estica": function (stage, imgs) {
      stage.classList.add("fx-squash");
      stage.innerHTML = '<button type="button" class="fx-squash-toggle" role="switch" aria-checked="true"><span></span></button>' +
        '<span class="fx-hint">Toque no interruptor: amassa e estica</span>';
      var t = stage.querySelector(".fx-squash-toggle");
      t.addEventListener("click", function () {
        var on = t.getAttribute("aria-checked") !== "true";
        t.setAttribute("aria-checked", on); t.classList.toggle("off", !on);
      });
    },
    "texto-que-se-transforma": function (stage, imgs) {
      stage.classList.add("fx-morph");
      var palavras = ["Entrando…", "Entrou ✓", "Bem-vindo!"], i = 0;
      stage.innerHTML = '<button type="button" class="fx-morph-btn"></button>' +
        '<span class="fx-hint">Toque: as letras deslizam e viram outra palavra</span>';
      var btn = stage.querySelector(".fx-morph-btn");
      function mostrar(txt) {
        btn.innerHTML = txt.split("").map(function(c, k){
          return '<span style="animation-delay:' + (k*28) + 'ms">' + esc(c === " " ? "\u00a0" : c) + "</span>";
        }).join("");
      }
      mostrar(palavras[0]);
      btn.addEventListener("click", function(){ i = (i+1) % palavras.length; mostrar(palavras[i]); });
    },
    "efeito-cascata": function (stage, imgs) {
      stage.classList.add("fx-cascata");
      stage.innerHTML = '<button type="button" class="fx-cascata-abrir">Abrir menu</button>' +
        '<div class="fx-cascata-itens">' +
        ["Catálogo","Pedidos","Clientes","Ajustes"].map(function(x){return '<button type="button">'+x+"</button>";}).join("") +
        '</div><span class="fx-hint">Um botão depois do outro</span>';
      stage.querySelector(".fx-cascata-abrir").addEventListener("click", function(){
        stage.classList.toggle("aberto");
      });
    },
    "genio-pro-botao": function (stage, imgs) {
      stage.classList.add("fx-genio2");
      stage.innerHTML = '<img class="fx-genio2-foto" src="' + esc(imgs[0]) + '" alt="">' +
        '<button type="button" class="fx-genio2-btn">Guardar</button>' +
        '<span class="fx-hint">Toque em Guardar: é sugado pra dentro</span>';
      var foto = stage.querySelector(".fx-genio2-foto");
      stage.querySelector(".fx-genio2-btn").addEventListener("click", function(){
        var guardado = stage.classList.toggle("guardado");
        this.textContent = guardado ? "Mostrar de novo" : "Guardar";
      });
    },
    "troca-de-icone": function (stage, imgs) {
      stage.classList.add("fx-icone");
      stage.innerHTML = '<button type="button" class="fx-icone-btn" aria-label="Alternar menu"><span>☰</span></button>' +
        '<span class="fx-hint">Toque: o ícone desfoca e vira outro</span>';
      var b = stage.querySelector(".fx-icone-btn"), aberto = false;
      b.addEventListener("click", function(){
        aberto = !aberto; b.classList.add("trocando");
        setTimeout(function(){ b.querySelector("span").textContent = aberto ? "✕" : "☰"; }, reduced ? 0 : 140);
        setTimeout(function(){ b.classList.remove("trocando"); }, reduced ? 0 : 300);
      });
    },
    "contador-odometro": function (stage, imgs) {
      stage.classList.add("fx-odo");
      stage.innerHTML = '<div class="fx-odo-num"><span>2</span><span class="fx-odo-rolo">1</span></div>' +
        '<div class="fx-odo-rotulo">minutos de meta</div>' +
        '<input type="range" min="10" max="60" value="21" aria-label="Meta em minutos">' +
        '<span class="fx-hint">Arraste: o número rola igual painel de carro</span>';
      var num = stage.querySelector(".fx-odo-num"), atual = 21;
      stage.querySelector("input").addEventListener("input", function(){
        var v = +this.value;
        num.innerHTML = String(v).split("").map(function(d){ return "<span>"+d+"</span>"; }).join("");
        num.classList.remove("rolando"); void num.offsetWidth;
        if (!reduced && v !== atual) num.classList.add("rolando");
        atual = v;
      });
    },
    "lupa-que-vira-busca": function (stage, imgs) {
      stage.classList.add("fx-lupa");
      stage.innerHTML = '<div class="fx-lupa-caixa"><button type="button" class="fx-lupa-btn" aria-label="Buscar">🔍</button>' +
        '<input type="search" placeholder="Buscar produto…" aria-label="Buscar produto"></div>' +
        '<span class="fx-hint">Toque na lupa: ela vira a barra</span>';
      stage.querySelector(".fx-lupa-btn").addEventListener("click", function(){
        var aberto = stage.classList.toggle("aberto");
        if (aberto) stage.querySelector("input").focus();
      });
    },
    "rodinha-que-vira-check": function (stage, imgs) {
      stage.classList.add("fx-check");
      stage.innerHTML = '<button type="button" class="fx-check-btn"><svg viewBox="0 0 52 52">' +
        '<circle cx="26" cy="26" r="23"></circle><path d="M15 27l8 8 15-16"></path></svg>' +
        '<span>Confirmar</span></button><span class="fx-hint">Toque: a rodinha desenha o certo</span>';
      var b = stage.querySelector(".fx-check-btn");
      b.addEventListener("click", function(){
        b.classList.remove("feito"); b.classList.add("girando");
        b.querySelector("span").textContent = "Confirmando…";
        setTimeout(function(){
          b.classList.remove("girando"); b.classList.add("feito");
          b.querySelector("span").textContent = "Confirmado ✓";
        }, reduced ? 50 : 1100);
      });
    }
  };

  /* ================= integração com a prévia/site ================= */
  var nivel = "premium";
  var nichoEvento = null, nomeEvento = null;
  var secao = null, chaveRender = "", scrollCbs = [];

  function scroller() { return document.querySelector(".pv-scroll"); }
  function nichoAtual() {
    if (nichoEvento && ASSINATURA[nichoEvento]) return nichoEvento;
    var sel = document.getElementById("f-nicho") || document.getElementById("w-nicho");
    if (sel && ASSINATURA[sel.value]) return sel.value;
    var p = new URLSearchParams(location.search).get("nicho");
    if (p && ASSINATURA[p.toLowerCase()]) return p.toLowerCase();
    var hero = document.querySelector(".pv-hero img.foto, .hero img");
    if (hero) {
      var m = (hero.getAttribute("src") || "").match(/previa\/([a-z]+)-/);
      if (m && ASSINATURA[m[1]]) return m[1];
    }
    return "outro";
  }
  function imagensDaPagina(nicho) {
    var imgs = [], vistos = {};
    document.querySelectorAll(".pv-hero img.foto, .pv-thumb img, .pv-foto img, .hero img")
      .forEach(function (im) {
        var src = im.getAttribute("src");
        if (src && !vistos[src] && imgs.length < 4) { vistos[src] = 1; imgs.push(src); }
      });
    if (!imgs.length) imgs.push("assets/previa/" + nicho + "-hero.jpg",
                                 "assets/previa/" + nicho + "-item.jpg");
    while (imgs.length < 2) imgs.push(imgs[0]);
    return imgs;
  }
  function progressoScroll() {
    var s = scroller();
    if (s) return s.scrollHeight > s.clientHeight
      ? s.scrollTop / (s.scrollHeight - s.clientHeight) : 0;
    var doc = document.documentElement;
    return doc.scrollHeight > innerHeight
      ? (window.scrollY || 0) / (doc.scrollHeight - innerHeight) : 0;
  }
  function ligarScroll() {
    var raf = 0;
    function aplicar() {
      raf = 0;
      var p = progressoScroll();
      scrollCbs.forEach(function (cb) { try { cb(p); } catch (e) {} });
      var barra = document.querySelector(".fx-progresso");
      if (barra) barra.style.width = (p * 100).toFixed(1) + "%";
      var head = document.querySelector(".pv-head,[data-fx-header]");
      var s = scroller();
      if (head) head.classList.toggle("fx-encolhido", (s ? s.scrollTop : window.scrollY) > 60);
    }
    function onScroll() { if (!raf) raf = requestAnimationFrame(aplicar); }
    (scroller() || window).addEventListener("scroll", onScroll, { passive: true });
    aplicar();
  }

  /* captura leve de erro JS (equivalente grátis do Sentry): só neste
     aparelho, sem dado pessoal, sem enviar pra lugar nenhum */
  var ERROS_KEY = "wb-fx-erros";
  function registrarErro(msg) {
    try {
      var lista = JSON.parse(localStorage.getItem(ERROS_KEY) || "[]");
      lista.push({ q: new Date().toISOString(), p: location.pathname,
                   m: String(msg || "").slice(0, 180) });
      localStorage.setItem(ERROS_KEY, JSON.stringify(lista.slice(-20)));
    } catch (e) {}
  }
  window.addEventListener("error", function (e) {
    registrarErro(e.message || "erro");
  });
  window.addEventListener("unhandledrejection", function (e) {
    registrarErro((e.reason && e.reason.message) || "promessa rejeitada");
  });

  /* scroll manteiga (equivalente leve do Lenis): inércia suave no
     contêiner da prévia, só com mouse/trackpad; toque e celular fraco
     ficam no scroll nativo, sem sequestrar o gesto */
  function scrollManteiga() {
    var s = scroller();
    if (!s || reduced || weak) return;
    if (!window.matchMedia || !matchMedia("(pointer:fine)").matches) return;
    var alvo = null, raf = 0;
    function loop() {
      if (alvo == null) return;
      var atual = s.scrollTop, dif = alvo - atual;
      if (Math.abs(dif) < 0.6) { s.scrollTop = alvo; alvo = null; return; }
      s.scrollTop = atual + dif * 0.14;
      raf = requestAnimationFrame(loop);
    }
    s.addEventListener("wheel", function (e) {
      if (e.ctrlKey) return;
      e.preventDefault();
      var base = alvo == null ? s.scrollTop : alvo;
      var delta = e.deltaMode === 1 ? e.deltaY * 33 : e.deltaY;
      alvo = clamp(base + delta, 0, s.scrollHeight - s.clientHeight);
      cancelAnimationFrame(raf); raf = requestAnimationFrame(loop);
    }, { passive: false });
    s.addEventListener("touchstart", function () { alvo = null; }, { passive: true });
  }

  /* micro-UX: revelar com máscara + botão que responde + formulário que avisa */
  var pulsoLigado = false;
  function pulsoBotoes() {
    if (pulsoLigado) return;
    pulsoLigado = true;
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest(
        ".pv-cta,.pv-buy,.pv-submit,.pv-chip-btn,.pv-voltar,.pv-qty button,.fx-venom-btn");
      if (!b) return;
      b.classList.remove("fx-pulso"); void b.offsetWidth;
      b.classList.add("fx-pulso");
      setTimeout(function () { b.classList.remove("fx-pulso"); }, 500);
    }, true);
  }
  function microUX(raiz) {
    pulsoBotoes();
    /* revelar texto por palavra (GSAP text reveal, sem biblioteca) */
    if (!reduced) raiz.querySelectorAll(".pv-hero h1,.pv-hero h2,.hero h1,.hero h2")
      .forEach(function (h) {
        if (h.dataset.fxPalavras || h.children.length) return;
        var texto = h.textContent.trim();
        if (!texto || texto.length > 90) return;
        h.dataset.fxPalavras = "1";
        h.innerHTML = texto.split(/\s+/).map(function (palavra, i) {
          return '<span class="fx-palavra" style="animation-delay:' +
            (i * 70) + 'ms">' + esc(palavra) + "</span>";
        }).join(" ");
      });
    /* esqueleto enquanto a foto carrega (skeleton, sem tela branca) */
    raiz.querySelectorAll(".pv-item img,.pv-thumb img,.pv-foto img")
      .forEach(function (im) {
        if (im.dataset.fxSkeleton || im.complete) return;
        im.dataset.fxSkeleton = "1";
        im.classList.add("fx-skeleton");
        im.addEventListener("load", function () {
          im.classList.remove("fx-skeleton");
        }, { once: true });
        im.addEventListener("error", function () {
          im.classList.remove("fx-skeleton");
        }, { once: true });
      });
    if ("IntersectionObserver" in window && !reduced) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) {
          if (e.isIntersecting) { e.target.classList.add("fx-visto"); io.unobserve(e.target); }
        });
      }, { root: scroller(), threshold: 0.12 });
      raiz.querySelectorAll(".pv-item,.pv-dest,.pv-post,.pv-info-card")
        .forEach(function (el) {
          if (!el.classList.contains("fx-revelar")) { el.classList.add("fx-revelar"); io.observe(el); }
        });
    }
    raiz.querySelectorAll("form input, form textarea").forEach(function (campo) {
      if (campo.dataset.fxValidado) return;
      campo.dataset.fxValidado = "1";
      campo.addEventListener("blur", function () {
        var v = campo.value.trim();
        var erro = "";
        if (campo.required && !v) erro = "Falta preencher aqui.";
        else if (campo.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))
          erro = "Esse e-mail parece incompleto.";
        /* Lei de Postel: telefone aceita qualquer jeito, quem arruma é o app */
        else if (/tel|whats|fone/i.test(campo.name + campo.placeholder) && v &&
                 v.replace(/\D/g, "").length < 8)
          erro = "Confere o número? Parece faltar dígito.";
        campo.classList.toggle("fx-campo-erro", !!erro);
        var msg = campo.parentElement.querySelector(".fx-campo-msg");
        if (erro && !msg) {
          msg = document.createElement("div");
          msg.className = "fx-campo-msg"; campo.after(msg);
        }
        if (msg) msg.textContent = erro;
      });
    });
  }

  /* ===== modo página (home / agente lookbook): data-fx-pagina no body.
     Só micro-UX + stage explícito [data-fx-stage]; NUNCA injeta a seção
     assinatura da prévia nem observa o DOM inteiro — no agente, a física
     do tecido, câmera/IA, hash e bundle ficam intocados. ===== */
  var paginaFeita = false;
  function tituloPorPalavra(h) {
    if (reduced || h.dataset.fxPalavras) return;
    h.dataset.fxPalavras = "1";
    var i = 0;
    (function anda(no) {
      Array.prototype.slice.call(no.childNodes).forEach(function (filho) {
        if (filho.nodeType === 3) {
          var frag = document.createDocumentFragment();
          filho.textContent.split(/(\s+)/).forEach(function (parte) {
            if (!parte) return;
            if (/^\s+$/.test(parte)) { frag.appendChild(document.createTextNode(" ")); return; }
            var sp = document.createElement("span");
            sp.className = "fx-palavra";
            sp.style.animationDelay = (i++ * 70) + "ms";
            sp.textContent = parte;
            frag.appendChild(sp);
          });
          no.replaceChild(frag, filho);
        } else if (filho.nodeType === 1 && filho.tagName !== "BR") anda(filho);
      });
    })(h);
  }
  function validarCampo(campo) {
    var v = (campo.value || "").trim(), erro = "";
    if (campo.required && !v) erro = "Falta preencher aqui.";
    else if (campo.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))
      erro = "Esse e-mail parece incompleto.";
    /* Lei de Postel: telefone/WhatsApp aceita qualquer jeito */
    else if (/tel|whats|fone/i.test((campo.id || "") + " " + (campo.name || "") + " " + (campo.placeholder || "")) &&
             v && v.replace(/\D/g, "").length < 8)
      erro = "Confere o número? Parece faltar dígito.";
    campo.classList.toggle("fx-campo-erro", !!erro);
    var msg = campo.parentElement && campo.parentElement.querySelector(":scope > .fx-campo-msg");
    if (erro && !msg) {
      msg = document.createElement("div");
      msg.className = "fx-campo-msg"; campo.after(msg);
    }
    if (msg) msg.textContent = erro;
  }
  function microUXPagina() {
    if (paginaFeita) return;
    paginaFeita = true;
    var pagina = document.body.dataset.fxPagina;
    /* barra de progresso (scroll que enche) fixa no topo */
    if (!document.querySelector(".fx-progresso")) {
      var barra = document.createElement("div");
      barra.className = "fx-progresso";
      document.body.prepend(barra);
    }
    document.querySelectorAll("[data-fx-titulo]").forEach(tituloPorPalavra);
    /* revelar com máscara ao rolar (sem brigar com .reveal existente) */
    if ("IntersectionObserver" in window && !reduced) {
      var io = new IntersectionObserver(function (en) {
        en.forEach(function (e) {
          if (e.isIntersecting) { e.target.classList.add("fx-visto"); io.unobserve(e.target); }
        });
      }, { threshold: 0.12 });
      var sel = pagina === "home"
        ? ".section-head,.hp-scene,.step,.hp-card"
        : pagina === "agente"
          ? ".hero-txt,.passos > div,#editor .grade > *"
          : "main > section,.card";
      document.querySelectorAll(sel).forEach(function (el) {
        if (el.classList.contains("reveal")) return;
        el.classList.add("fx-revelar"); io.observe(el);
      });
    }
    /* esqueleto enquanto a foto carrega */
    document.querySelectorAll("img[loading='lazy']").forEach(function (im) {
      if (im.complete) return;
      im.classList.add("fx-skeleton");
      ["load", "error"].forEach(function (ev) {
        im.addEventListener(ev, function () { im.classList.remove("fx-skeleton"); }, { once: true });
      });
    });
    /* botão responde/pulsa ao toque, antes de qualquer servidor —
       fora do #site gerado do lookbook (física/bundle intocados) */
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest(".btn,button,.pill,.foto-btn,.mod");
      if (!b || b.closest("#site")) return;
      b.classList.remove("fx-pulso"); void b.offsetWidth;
      b.classList.add("fx-pulso");
      setTimeout(function () { b.classList.remove("fx-pulso"); }, 500);
    }, true);
    /* formulário avisa na hora (delegado: pega campo dinâmico do editor) */
    document.addEventListener("focusout", function (e) {
      var c = e.target;
      if (!c || !/INPUT|TEXTAREA/.test(c.tagName) || c.closest("#site")) return;
      if (c.closest("form") || c.type === "tel") validarCampo(c);
    });
    /* stage explícito da página (assinatura escolhida no HTML) */
    document.querySelectorAll("[data-fx-stage]").forEach(function (stage) {
      var nome = stage.dataset.fxStage;
      var imgs = (stage.dataset.fxImgs || "").split(",").filter(Boolean);
      if (EFEITOS[nome] && imgs.length)
        EFEITOS[nome](stage, imgs, { nome: "", cta: "", wa: null,
          onScroll: function (cb) {
            var aplicar = function () { cb(progressoScroll()); };
            window.addEventListener("scroll", aplicar, { passive: true });
            aplicar();
          } });
    });
  }

  function render() {
    if (document.body && document.body.dataset.fxPagina) { microUXPagina(); return; }
    var hero = document.querySelector(".pv-hero, .hero");
    if (!hero) return;
    var nicho = nichoAtual();
    var imgs = imagensDaPagina(nicho);
    var chave = [nivel, nicho, imgs[0]].join("|");
    var raiz = scroller() || document.body;
    microUX(raiz);
    if (chave === chaveRender && secao && secao.isConnected) return;
    chaveRender = chave;
    if (secao) secao.remove();
    scrollCbs = [];
    var a = ASSINATURA[nicho];
    secao = document.createElement("section");
    secao.className = "fx-sec";
    secao.dataset.fxEfeito = a[0];
    secao.style.setProperty("--fx-cor", a[3]);
    secao.style.setProperty("--fx-cor2", a[4]);
    secao.innerHTML = "<h3>" + esc(a[1]) + "</h3><p>" + esc(a[2]) + "</p>" +
      '<div class="fx-stage"></div>';
    /* entra logo depois do hero (e da seção do motor visual, se houver) */
    var ancora = hero;
    var ve = document.querySelector(".ve-section");
    if (ve && ve.parentElement === hero.parentElement) ancora = ve;
    ancora.after(secao);
    if (!document.querySelector(".fx-progresso")) {
      var barra = document.createElement("div");
      barra.className = "fx-progresso";
      barra.style.setProperty("--fx-cor", a[3]);
      barra.style.setProperty("--fx-cor2", a[4]);
      (scroller() || document.body).prepend(barra);
    }
    var nomeEl = document.querySelector(".pv-brand strong, .hero h1, .hero h2");
    var ctaEl = document.querySelector(".pv-cta");
    var ctx = {
      nome: nomeEvento || (nomeEl ? nomeEl.textContent.trim() : ""),
      cta: "Pedir no WhatsApp",
      wa: ctaEl ? ctaEl.getAttribute("href") : null,
      onScroll: function (cb) { scrollCbs.push(cb); cb(progressoScroll()); }
    };
    /* nível convencional (plano sem premium): assinatura simples e leve —
       antes-e-depois/paralaxe viram a versão segura do nicho */
    var efeito = a[0];
    if (nivel === "convencional" &&
        ["retrato-de-particulas", "distorcao-liquida", "vidro-estilhacado"].indexOf(efeito) >= 0)
      efeito = "paralaxe-3d";
    EFEITOS[efeito](secao.querySelector(".fx-stage"), imgs, ctx);
  }

  document.addEventListener("wb-visual", function (e) {
    var d = (e && e.detail) || {};
    if (d.nicho) nichoEvento = d.nicho;
    if (d.nome) nomeEvento = d.nome;
    if (d.level) nivel = d.level;
    chaveRender = ""; render();
  });
  document.addEventListener("wb-visual-change", function (e) {
    if (e.detail && e.detail.level) nivel = e.detail.level;
    chaveRender = ""; render();
  });
  if (window.WBVisual && WBVisual.level) nivel = WBVisual.level();

  var timer = 0;
  var mo = new MutationObserver(function (muts) {
    var relevante = muts.some(function (m) {
      return !(secao && secao.contains(m.target)) &&
             !(m.target.classList && m.target.classList.contains("fx-progresso"));
    });
    if (!relevante) return;
    clearTimeout(timer);
    timer = setTimeout(render, 90);
  });
  function init() {
    render();
    ligarScroll();
    scrollManteiga();
    if (document.body && !document.body.dataset.fxPagina)
      mo.observe(document.body, { childList: true, subtree: true });
  }
  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", init);
  else init();

  /* API pública: montar qualquer efeito pelo nome (lab e sites futuros) */
  window.WBEfeitos = {
    nomes: Object.keys(EFEITOS),
    assinatura: ASSINATURA,
    erros: function () {
      try { return JSON.parse(localStorage.getItem(ERROS_KEY) || "[]"); }
      catch (e) { return []; }
    },
    montar: function (stage, nome, imgs) {
      if (!EFEITOS[nome]) throw new Error("efeito desconhecido: " + nome);
      EFEITOS[nome](stage, imgs, {
        nome: "", cta: "Pedir agora", wa: null,
        onScroll: function (cb) {
          var aplicar = function () { cb(progressoScroll()); };
          (scroller() || window).addEventListener("scroll", aplicar, { passive: true });
          aplicar();
        }
      });
    }
  };
})();
