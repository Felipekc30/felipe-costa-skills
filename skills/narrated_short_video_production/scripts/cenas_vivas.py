#!/usr/bin/env python3
"""Motor de CENAS VIVAS para os episodios documentais (Universo/Misterios).

Pedido do usuário (2026-12-22): "fazer os episodios com as imagens com vida
ou algum tipo de expressao quando elas forem mostradas".

Substitui o zoompan in/out simples por movimento em camadas a partir da
imagem gerada da cena (nao e video gerado cena a cena; e a imagem ganhando
vida na montagem):

1. PARALLAX EM 3 PLANOS
   - fundo: a mesma imagem desfocada/escurecida, deriva lenta;
   - objeto principal: centro nitido (mascara radial suave) com
     aproximacao dramatica (push-in com easing) + pan, movendo-se mais
     que o fundo;
   - primeiro plano: particulas do tema (fagulhas, poeira, neve, estrelas)
     em 2 profundidades, as grandes desfocadas (bokeh) passando rapido.
2. EXPRESSAO / REACAO
   - pulso de brilho colorido no objeto falado (respiracao de luz);
   - tremor de impacto com decaimento no instante da fala forte
     (explosao/colisao) + clarão (flash) que decai;
   - aproximacao acelerando perto do instante de impacto da narracao;
   - varredura de luz (light sweep) atravessando a cena.
3. TRANSICAO COM ENERGIA entre cenas (xfade zoomin/circleopen/smooth*),
   ver TRANSICOES abaixo; nao usar fade simples em tudo.

Render: frames numpy/PIL em 720x1280 -> pipe rawvideo -> libx264 com
upscale lanczos para 1080x1920 (o upscale esconde o grao das particulas
e mantem o render rapido o bastante para 6 cenas em paralelo).
"""
import math
import os
import subprocess

import numpy as np
from PIL import Image, ImageFilter

RW, RH = 720, 1280          # resolucao de render
OW, OH = 1080, 1920         # resolucao final
FPS = 30

# Transicoes xfade com energia (alternar; fade so no fechamento calmo)
TRANSICOES = ["zoomin", "circleopen", "smoothleft", "zoomin",
              "smoothright", "fade"]


def _ease_inout(t):
    return t * t * (3 - 2 * t)


def _radial_mask(w, h, inner=0.42, outer=0.95):
    """Mascara radial suave: 1 no centro (objeto), 0 nas bordas (fundo)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h * 0.46
    d = np.sqrt(((xx - cx) / (w * 0.62)) ** 2 + ((yy - cy) / (h * 0.62)) ** 2)
    m = np.clip((outer - d) / (outer - inner), 0, 1)
    return (m * m * (3 - 2 * m))[..., None].astype(np.float32)


def _vignette(w, h, strength=0.32):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w * 0.72)) ** 2 +
                ((yy - h / 2) / (h * 0.72)) ** 2)
    return (1 - strength * np.clip(d - 0.55, 0, 1) ** 2)[..., None].astype(np.float32)


def _glow_field(w, h):
    """Campo radial de brilho centrado no objeto (0..1)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w * 0.55)) ** 2 +
                ((yy - h * 0.44) / (h * 0.42)) ** 2)
    return np.clip(1 - d, 0, 1)[..., None].astype(np.float32) ** 2


class Particulas:
    """Particulas do tema em 2 profundidades (longe=lentas/pequenas,
    perto=rapidas/grandes desfocadas = primeiro plano)."""

    TIPOS = {
        #            vy(px/s) vx     tam  cor RGB        qtd  brilho
        "fagulhas": (-55,    14,    2.2, (255, 170, 70), 110, 1.0),
        "poeira":   (16,     8,     2.6, (235, 220, 195), 80, 0.55),
        "neve":     (42,     10,    3.0, (240, 246, 255), 120, 0.8),
        "estrelas": (4,      3,     1.8, (210, 225, 255), 130, 0.9),
        "gotas":    (150,    -18,   2.0, (180, 210, 255), 130, 0.7),
        "brasas":   (-34,    20,    3.0, (255, 120, 45), 90, 1.0),
    }

    def __init__(self, tipo, seed=7):
        vy, vx, tam, cor, qtd, brilho = self.TIPOS[tipo]
        rng = np.random.default_rng(seed)
        self.vy, self.vx, self.cor, self.brilho = vy, vx, np.array(cor, np.float32), brilho
        self.x = rng.uniform(0, RW, qtd)
        self.y = rng.uniform(0, RH, qtd)
        self.profund = rng.uniform(0.35, 1.6, qtd)      # parallax
        self.tam = tam * self.profund
        self.fase = rng.uniform(0, 6.28, qtd)           # cintilacao/ondulacao
        self.ond = rng.uniform(4, 16, qtd)

    def camada(self, t, burst=0.0):
        """Retorna array float (RH,RW,1) 0..1 da luz das particulas."""
        img = Image.new("L", (RW, RH), 0)
        px = img.load()
        xs = (self.x + self.vx * self.profund * t +
              np.sin(t * 0.9 + self.fase) * self.ond) % RW
        ys = (self.y + self.vy * self.profund * t) % RH
        cint = 0.55 + 0.45 * np.sin(t * 3.1 + self.fase * 3)
        for x, y, tam, c in zip(xs, ys, self.tam, cint):
            r = max(1, int(tam * (1 + burst)))
            v = int(255 * c)
            xi, yi = int(x), int(y)
            for dy in range(-r, r + 1):
                yy = yi + dy
                if 0 <= yy < RH:
                    for dx in range(-r, r + 1):
                        xx = xi + dx
                        if 0 <= xx < RW and dx * dx + dy * dy <= r * r:
                            if v > px[xx, yy]:
                                px[xx, yy] = v
        img = img.filter(ImageFilter.GaussianBlur(1.6))
        return (np.asarray(img, np.float32) / 255.0)[..., None]


def _crop_resize(src, crop_w, cx, cy):
    """Recorta janela crop_w x crop_w*16/9 centrada em (cx,cy) fracoes
    do fonte e redimensiona para RW x RH."""
    sw, sh = src.size
    crop_h = crop_w * RH / RW
    x0 = min(max(cx * sw - crop_w / 2, 0), sw - crop_w)
    y0 = min(max(cy * sh - crop_h / 2, 0), sh - crop_h)
    box = (int(x0), int(y0), int(x0 + crop_w), int(y0 + crop_h))
    return src.crop(box).resize((RW, RH), Image.BILINEAR)


def render_cena(img_path, out_mp4, dur=15.6667, particulas="estrelas",
                cor_brilho=(255, 190, 90), impacto_em=None, flash=0.0,
                tremor=0.0, push=0.16, pan=(0.012, -0.010), seed=7,
                respiracao=0.05):
    """Renderiza uma cena viva de `dur` segundos.

    impacto_em: segundo (na cena) do instante forte da narracao; a
      aproximacao acelera ate ele e, se tremor>0, a camera treme com
      decaimento a partir dele; flash>0 da o clarão que decai.
    push: quanto aproxima no total (fracao). pan: deriva (x,y) em fracoes.
    respiracao: amplitude do pulso de brilho do objeto (expressao).
    """
    src = Image.open(img_path).convert("RGB")
    # fonte com folga para o push-in nao pixelizar
    src = src.resize((int(RW * 1.9), int(RH * 1.9)), Image.LANCZOS)
    fundo_src = src.filter(ImageFilter.GaussianBlur(14))
    fundo_src = Image.eval(fundo_src, lambda v: int(v * 0.72))

    mascara = _radial_mask(RW, RH)
    vinheta = _vignette(RW, RH)
    glow = _glow_field(RW, RH)
    cor = np.array(cor_brilho, np.float32)
    parts = Particulas(particulas, seed=seed)
    _yy, _xx = np.mgrid[0:RH, 0:RW]
    sweep_axis = (_xx + _yy * 0.35).astype(np.float32)
    frames = int(round(dur * FPS))
    sw = src.size[0]

    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{RW}x{RH}",
           "-r", str(FPS), "-i", "-",
           "-vf", f"scale={OW}:{OH}:flags=lanczos,format=yuv420p",
           "-frames:v", str(frames), "-c:v", "libx264", "-crf", "18",
           "-preset", "veryfast", out_mp4]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for f in range(frames):
            t = f / FPS
            u = f / max(frames - 1, 1)
            # aproximacao dramatica: easing + aceleracao ate o impacto
            e = _ease_inout(u)
            if impacto_em:
                k = min(t / impacto_em, 1.0)
                e = 0.55 * e + 0.45 * (k * k)
            escala = 1.0 - push * e
            # respiracao: o objeto "vive" (micro escala + brilho)
            resp = math.sin(t * 1.7 + seed)
            escala *= 1.0 - 0.006 * resp
            # tremor de impacto com decaimento
            shx = shy = 0.0
            burst = 0.0
            if impacto_em is not None and t >= impacto_em:
                dt = t - impacto_em
                dec = math.exp(-dt * 2.6)
                shx = tremor * dec * math.sin(dt * 47)
                shy = tremor * 0.8 * dec * math.cos(dt * 39)
                burst = dec
            cx = 0.5 + pan[0] * e + shx / RW
            cy = 0.5 + pan[1] * e + shy / RH
            # fundo deriva MENOS (parallax): metade do pan, zoom menor
            fundo = np.asarray(_crop_resize(
                fundo_src, sw * (1.0 - push * 0.35 * e),
                0.5 + pan[0] * 0.4 * e, 0.5 + pan[1] * 0.4 * e), np.float32)
            objeto = np.asarray(_crop_resize(
                src, sw * escala, cx, cy), np.float32)
            frame = fundo * (1 - mascara) + objeto * mascara
            # pulso de brilho/expressao no objeto falado
            pulso = respiracao * (0.6 + 0.4 * resp) + 0.10 * burst
            frame += glow * cor * pulso
            # varredura de luz atravessando a cena (1x por cena)
            sx = (u * 1.6 - 0.3) * RW
            banda = np.exp(-((sweep_axis - sx) ** 2) / (2 * 90.0 ** 2))
            frame += banda[..., None].astype(np.float32) * cor * 0.05
            # particulas do tema (primeiro plano)
            frame += parts.camada(t, burst=burst) * parts.cor * parts.brilho
            # clarão do impacto
            if flash and impacto_em is not None and t >= impacto_em:
                frame += 255.0 * flash * math.exp(-(t - impacto_em) * 5.5)
            frame *= vinheta
            proc.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg falhou renderizando {out_mp4}")
    return out_mp4
