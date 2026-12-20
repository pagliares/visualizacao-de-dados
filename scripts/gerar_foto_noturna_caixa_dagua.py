"""Versão noturna, com céu inspirado na "Noite Estrelada", da caixa d'água de Varginha.

Mesma receita de scripts/gerar_foto_noturna_icsa.py: o céu da foto
(imagens/caixa-dagua-varginha.png, liberada pelo professor) vira espirais de
pinceladas e grupos de pontos em rede; o resto passa para a noite, com janelas
e postes acesos. Os carros e a pintura do muro são apagados, e um eVTOL
modelado em 3D (scripts/evtol-3d.html, three.js) sobrevoa a avenida.

Uso:
  1. Renderizar o eVTOL (PNG com fundo transparente, 2000 x 1430): servir a
     raiz do repositório (python3 -m http.server), instalar three@0.170.0 com
     npm e abrir scripts/evtol-3d.html?w=2000&h=1430&yaw=-0.6&cy=-0.4 no
     Playwright, salvando a tela com omitBackground.
  2. python3 scripts/gerar_foto_noturna_caixa_dagua.py [eVTOL.png]
Saída: imagens/caixa-dagua-noite.jpg (1707 x 726)
Depende de numpy, Pillow, opencv-python-headless e do Playwright para Node.
"""
import importlib.util
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parent.parent
FOTO = REPO / "imagens" / "caixa-dagua-varginha.png"
SAIDA = REPO / "imagens" / "caixa-dagua-noite.jpg"
EVTOL = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("evtol.png")   # render 3D do eVTOL
FAIXA = (80, 806)              # formato baixo da página inicial
CORTE_Y = 335                 # corta parte do asfalto (foto: 569 x 378)
K = 1000 / 569                # unidade "virtual" = a do desenho do ICSA
OUT_W = 1707                  # 3x a foto

spec = importlib.util.spec_from_file_location("desenho", REPO / "scripts" / "gerar_desenho_icsa.py")
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)

# --- Máscaras -------------------------------------------------------------
OBJETOS = [
    # torre de vidro e prédio claro ao lado
    [(40, 100), (58, 92), (62, 88), (112, 90), (124, 100), (124, 300), (40, 300)],
    # prédios à esquerda
    [(0, 214), (42, 214), (42, 300), (0, 300)],
    # disco da caixa d'água (borda de cima e de baixo) e coluna
    [(197, 108), (215, 88), (250, 72), (290, 64), (318, 62), (350, 63), (390, 70), (420, 82),
     (436, 98), (430, 112), (400, 127), (350, 142), (345, 150), (340, 175), (349, 178),
     (346, 190), (338, 192), (340, 290), (300, 290), (300, 192), (292, 190), (290, 178),
     (298, 176), (294, 150), (265, 140), (225, 126), (200, 115)],
    # prédios à direita
    [(384, 172), (400, 168), (420, 162), (444, 156), (448, 150), (454, 150), (456, 158),
     (488, 166), (508, 170), (512, 222), (384, 222)],
    # muro grafitado
    [(418, 224), (560, 204), (569, 204), (569, 310), (418, 300)],
    # faixa baixa (prédios, palmeiras e carros)
    [(110, 228), (430, 228), (430, 300), (110, 300)],
]


def mascara_ceu(rgb):
    h, w, _ = rgb.shape
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    cinza = (np.max(rgb, 2) - np.min(rgb, 2) < 34) & (lum > 120) & (np.arange(h)[:, None] < 205)
    cinza[:100, 62:126] = False             # treliça branca da antena
    cor_de_ceu = ((b >= r - 6) & (lum > 135)) | ((b > r + 40) & (lum > 90)) | cinza
    obj = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(obj)
    for p in OBJETOS:
        dr.polygon(p, fill=255)
    obj = np.asarray(obj) > 0
    ceu = cor_de_ceu & ~obj
    ceu[300:] = False
    ceu = np.asarray(Image.fromarray((ceu * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))) > 127
    return ceu


# --- Céu ------------------------------------------------------------------
def desenhar_ceu(w_px, h_px):
    d.X0, d.Y0, d.X1, d.S = 0, 0, 1000, OUT_W / 1000
    d.rnd.seed(5)
    d.partes.clear()
    d.sobre_predio = lambda x, y: False
    d.Y_PINCEL = h_px * K
    d.REDEMOINHOS = [((800, 120), 90, 1), ((330, 70), 75, -1), ((560, 330), 70, 1),
                     ((180, 280), 60, -1), ((980, 330), 60, 1)]
    d.ASTROS = [((870, 85), 28, True), ((430, 40), 11, False), ((700, 310), 10, False),
                ((960, 230), 9, False), ((40, 60), 9, False)]
    d.pinceladas()

    # Grupos de pontos em rede (versão local de d.ceu, com outras posições).
    rnd = d.rnd
    grupos = [((640, 60), 50, d.CORAL, 16), ((760, 250), 45, d.TURQUESA, 14),
              ((280, 200), 40, d.AZUL, 12), ((960, 150), 35, d.AMBAR, 10)]
    estrelas = []
    for (cx, cy), s, cor, n in grupos:
        for _ in range(n):
            x, y = rnd.gauss(cx, s), rnd.gauss(cy, s * 0.55)
            if 0 < x < 1000 and 0 < y < 400:
                estrelas.append((x, y, cor, rnd.choice([2.5, 3.5, 5, 6.5]), 0.85))
    for _ in range(140):
        estrelas.append((rnd.uniform(0, 1000), rnd.uniform(0, 420), d.ESTRELA, 1.6, 0.45))
    fortes = [e for e in estrelas if e[2] != d.ESTRELA]
    tracos = []
    for i, (x, y, *_r) in enumerate(fortes):
        viz = sorted((math.hypot(x - a, y - b), j) for j, (a, b, *_s) in enumerate(fortes) if j != i)[:2]
        for dist, j in viz:
            if dist < 70:
                tracos.append((x, y, fortes[j][0], fortes[j][1]))
    P = d.P
    g = "".join(f'<line x1="{P(a, b)[0]:.0f}" y1="{P(a, b)[1]:.0f}" x2="{P(c, e)[0]:.0f}" y2="{P(c, e)[1]:.0f}"/>'
                for a, b, c, e in tracos)
    d.partes.append(f'<g stroke="{d.TRACO}" stroke-opacity="0.55" stroke-width="1.4">{g}</g>')
    for x, y, cor, r, op in estrelas:
        cx, cy = P(x, y)
        d.partes.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{cor}" fill-opacity="{op}"/>')

    W, H = OUT_W, round(h_px * OUT_W / w_px)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
           f'<defs><radialGradient id="bg" cx="0.5" cy="0.35" r="0.85">'
           f'<stop offset="0" stop-color="{d.FUNDO_CENTRO}"/><stop offset="1" stop-color="{d.FUNDO_BORDA}"/>'
           f'</radialGradient></defs><rect width="{W}" height="{H}" fill="url(#bg)"/>' + "".join(d.partes) + "</svg>")
    with tempfile.TemporaryDirectory() as tmp:
        arq = Path(tmp) / "ceu.svg"
        arq.write_text(svg, encoding="utf-8")
        png = Path(tmp) / "ceu.png"
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});"
              f"await p.goto({arq.as_uri()!r});await p.screenshot({{path:{str(png)!r}}});await b.close();}})();")
        subprocess.run(["node", "-e", js], check=True)
        return Image.open(png).convert("RGB")


# --- Carros: apagados da foto e trocados por eVTOLs -----------------------
CARROS = [(0, 274, 30, 310), (48, 270, 83, 298), (85, 262, 152, 314), (256, 266, 300, 293)]


def apagar_carros(rgb):
    """Tira os carros: o asfalto vem de um trecho limpo da mesma linha; o resto, por inpaint."""
    import cv2
    rgb = rgb.copy()
    ASFALTO = 284                 # abaixo desta linha só há rua
    origem = {0: 160, 48: 160, 85: 155, 256: 210}
    m = np.zeros(rgb.shape[:2], np.uint8)
    for x0, y0, x1, y1 in CARROS:
        dx = origem[x0] - x0
        rgb[y0:y1 + 2, x0:x1] = rgb[y0:y1 + 2, x0 + dx:x1 + dx]
        m[y0:y1 + 2, x0:x0 + 3] = 255        # costuras: o inpaint só suaviza
        m[y0:y1 + 2, x1 - 3:x1] = 255
        m[y0:y0 + 3, x0:x1] = 255
    rgb = cv2.inpaint(rgb, m, 6, cv2.INPAINT_TELEA)
    return pintar_muro(rgb)


def pintar_muro(rgb):
    """Apaga a propaganda do muro: branco em cima, faixa azul embaixo; o poste fica."""
    h, w, _ = rgb.shape
    orig = rgb.copy()
    rnd = np.random.default_rng(1)
    out = rgb.astype(float)
    topo = lambda x: 240 + (220 - 240) * (x - 418) / (569 - 418)
    faixa = lambda x: 272 + (269 - 272) * (x - 418) / (569 - 418)
    base = lambda x: 294 + (305 - 294) * (x - 418) / (569 - 418)
    claro0, claro1 = np.array([150, 188, 204]), np.array([176, 205, 216])
    azul = np.array([2, 116, 186])
    for x in range(421, w):
        t = (x - 418) / (w - 418)
        for y in range(int(round(topo(x))) + 1, int(round(base(x)))):
            c = azul if y >= faixa(x) else claro0 + (claro1 - claro0) * t
            out[y, x] = c + rnd.normal(0, 3, 3)
    pintado = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    out = np.asarray(pintado).copy()
    # poste na frente do muro: volta da foto original
    ys, xs = np.mgrid[0:h, 0:w]
    xp = 474 + (484 - 474) * (ys - 220) / (305 - 220)
    poste = (np.abs(xs - xp) < 2.2) & (ys > 215) & (ys < 310)
    out[poste] = orig[poste]
    return out


# --- Luzes ----------------------------------------------------------------
def brilho(w, h, pontos, raio):
    m = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(m)
    for x, y, r in pontos:
        dr.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(raio))).astype(float) / 255.0


def main():
    rnd = random.Random(3)
    foto = Image.open(FOTO).convert("RGB")
    rgb = apagar_carros(np.asarray(foto)).astype(float)
    h0, w0, _ = rgb.shape
    ceu = mascara_ceu(rgb)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b

    noite = ((rgb / 255.0) ** 1.35) * np.array([0.24, 0.31, 0.52])
    AMBAR = np.array([1.0, 0.72, 0.18])

    # Janelas acesas: células de uma grade sobre torre de vidro e prédios.
    luz = Image.new("L", (w0, h0), 0)
    dr = ImageDraw.Draw(luz)
    for y in range(100, 262, 9):              # torre de vidro, andar por andar
        for x in range(80, 112, 8):
            if rnd.random() < 0.45:
                dr.rectangle([x, y, x + 7, y + 7], fill=rnd.choice([160, 210, 255]))
    luz2 = Image.new("L", (w0, h0), 0)
    dr2 = ImageDraw.Draw(luz2)
    for y in range(160, 222, 7):              # prédios à direita (sem a árvore)
        for x in range(388, 508, 6):
            cel = lum[y:y + 6, x:x + 5]
            if cel.mean() < 75 or (g[y:y + 6, x:x + 5] > r[y:y + 6, x:x + 5] + 4).mean() > 0.3:
                continue
            if rnd.random() < 0.3:
                dr2.rectangle([x + 1, y + 1, x + 4, y + 4], fill=rnd.choice([150, 200, 240]))
    for y in range(234, 272, 8):              # prédios baixos
        for x in range(124, 226, 7):
            if rnd.random() < 0.3:
                dr.rectangle([x, y, x + 6, y + 7], fill=rnd.choice([150, 200]))
    luz_np = np.asarray(luz).astype(float) / 255.0
    vidro = np.clip((150 - lum) / 50.0, 0, 1) * np.clip((b - r) / 40.0 + 0.6, 0, 1)
    acesa = luz_np * vidro
    halo = np.asarray(luz.filter(ImageFilter.GaussianBlur(4))).astype(float) / 255.0 * 0.3
    acesa += np.asarray(luz2.filter(ImageFilter.GaussianBlur(0.6))).astype(float) / 255.0 * 0.8
    img = noite + acesa[..., None] * AMBAR * 0.9 + halo[..., None] * AMBAR * 0.4

    # Barriga do disco iluminada por baixo e anel de luzes na borda.
    barriga = Image.new("L", (w0, h0), 0)
    ImageDraw.Draw(barriga).ellipse([215, 95, 425, 150], fill=255)
    barriga = np.asarray(barriga.filter(ImageFilter.GaussianBlur(14))).astype(float) / 255.0
    img += barriga[..., None] * np.array([0.18, 0.45, 0.45]) * 0.55   # brilho turquesa
    anel = []
    for i in range(26):
        t = math.pi * (0.03 + 0.94 * i / 25)
        anel.append((317 - 119 * math.cos(t), 104 + 12 * math.sin(t), 1.6))
    a = brilho(w0, h0, anel, 1.2)
    img += a[..., None] * np.array([0.25, 0.95, 0.85]) * 1.6

    # Postes, faróis e luz vermelha da antena.
    postes = brilho(w0, h0, [(68, 127, 3), (93, 155, 3), (165, 205, 2)], 7)
    img += (postes * 1.3)[..., None] * np.array([1.0, 0.85, 0.5])
    antena = brilho(w0, h0, [(97, 6, 2.2), (97, 48, 1.8)], 2.5)
    img += antena[..., None] * np.array([1.0, 0.25, 0.2]) * 1.6
    img = np.clip(img, 0, 1)

    # Recorte, céu e composição.
    img, ceu = img[:CORTE_Y], ceu[:CORTE_Y]
    h = CORTE_Y
    W, H = OUT_W, round(h * OUT_W / w0)
    ceu_img = np.asarray(desenhar_ceu(w0, h)).astype(float) / 255.0
    foto_g = np.asarray(Image.fromarray((img * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)).astype(float) / 255.0
    m = Image.fromarray((ceu * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.5))).astype(float)[..., None] / 255.0
    final = ceu_img * m + foto_g * (1 - m)
    # eVTOL: render 3D ajustado à luz da cena, com facho e poça de luz no asfalto
    ev = Image.open(EVTOL).convert("RGBA")
    ev = ev.crop(ev.getbbox())
    larg = 320
    ev = ev.resize((larg, round(ev.height * larg / ev.width)), Image.LANCZOS)
    cx, cy = 600, 690
    x0, y0 = cx - ev.width // 2, cy - ev.height // 2
    facho = Image.new("L", (W, H), 0)
    ImageDraw.Draw(facho).polygon([(cx - 35, cy + 20), (cx + 35, cy + 20), (cx + 120, H), (cx - 120, H)], fill=55)
    facho = np.asarray(facho.filter(ImageFilter.GaussianBlur(22))).astype(float) / 255.0
    fade = np.clip((np.arange(H)[:, None] - cy) / 260.0, 0, 1) * np.clip((H - np.arange(H)[:, None]) / 120.0 + 0.4, 0, 1)
    poca = brilho(W, H, [(cx, 960, 60)], 35)
    luzq = np.array([1.0, 0.92, 0.75])
    final = np.clip(final + (facho * (1 - 0.6 * fade))[..., None] * luzq * 0.55 + poca[..., None] * luzq * 0.4, 0, 1)
    a = np.asarray(ev).astype(float) / 255.0
    cor = a[..., :3] ** 1.3 * np.array([0.50, 0.58, 0.78])          # noite: menos luz, mais azul
    cor = np.clip(cor, 0, 1)
    ev = Image.fromarray(np.dstack([cor, a[..., 3:]]).__mul__(255).astype(np.uint8), "RGBA")
    ev = ev.filter(ImageFilter.GaussianBlur(0.5))
    base = Image.fromarray((final * 255).astype(np.uint8)).convert("RGBA")
    base.alpha_composite(ev, (x0, y0))
    base = np.asarray(base.convert("RGB")).astype(float) / 255.0
    ruido = np.random.default_rng(2).normal(0, 0.012, base.shape)
    base = Image.fromarray((np.clip(base + ruido, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    base.convert("RGB").crop((0, FAIXA[0], W, FAIXA[1])).save(SAIDA, quality=88, optimize=True)
    print(f"{SAIDA.relative_to(REPO)}: {W}x{FAIXA[1] - FAIXA[0]}")


if __name__ == "__main__":
    main()
