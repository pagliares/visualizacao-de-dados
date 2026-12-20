"""Gera a versão fotográfica noturna do Prédio D (ICSA) para a página inicial.

Parte da foto da UNIFAL-MG (imagens/icsa-predio-d.jpg, usada com autorização):
1. separa céu e prédio pelo contorno traçado em scripts/gerar_desenho_icsa.py,
   refinado pela cor dos pixels;
2. passa o prédio para a noite (mais escuro e azulado) e acende parte das
   janelas, com brilho âmbar;
3. troca o céu pelas espirais inspiradas na "Noite Estrelada" de Van Gogh e
   pelos grupos de pontos ligados em rede da capa "Constelação".

Uso:   python3 scripts/gerar_foto_noturna_icsa.py
Saída: imagens/icsa-noite.jpg
Depende de numpy, Pillow e do Playwright para Node (desenha o céu em SVG).
"""
import importlib.util
import random
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
FOTO = RAIZ / "imagens" / "icsa-predio-d.jpg"
SAIDA = RAIZ / "imagens" / "icsa-noite.jpg"
RECORTE = (0, 45, 1000, 470)   # tira os carros e parte do céu: formato baixo
ESCALA = 2                      # o céu é desenhado com o dobro da resolução

spec = importlib.util.spec_from_file_location("desenho", RAIZ / "scripts" / "gerar_desenho_icsa.py")
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def contorno_predio(w, h):
    """Máscara (0/1) do prédio, a partir do contorno traçado à mão."""
    m = Image.new("L", (w, h), 0)
    silhueta = [(95, 257), (405, 199), (410, 131), (427, 129), (442, 124), (452, 123), (455, 125),
                (580, 106), (580, 94), (590, 92), (615, 85), (625, 85), (627, 128), (657, 131),
                (682, 130), (684, 146), (1000, 95), (1000, 599), (0, 599), (0, 470), (55, 470),
                (60, 346), (62, 288), (95, 283)]
    ImageDraw.Draw(m).polygon(silhueta, fill=1)
    return np.asarray(m).astype(bool)


def mascara_ceu(rgb):
    h, w, _ = rgb.shape
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    cor_de_ceu = (b >= r - 6) & (lum > 140)
    predio = contorno_predio(w, h)
    # Faixa de 10 px em volta do contorno: decide pela cor.
    perto = np.asarray(Image.fromarray((predio * 255).astype(np.uint8))
                       .filter(ImageFilter.MaxFilter(21))) > 0
    dentro = np.asarray(Image.fromarray((predio * 255).astype(np.uint8))
                        .filter(ImageFilter.MinFilter(21))) > 0
    ceu = ~perto | (perto & ~dentro & cor_de_ceu)
    # À esquerda do prédio (árvores e poste), também decide pela cor.
    esquerda = np.zeros_like(ceu)
    esquerda[:, :70] = True
    ceu = np.where(esquerda & (np.arange(h)[:, None] < 470), cor_de_ceu | (~predio & ~perto & cor_de_ceu), ceu)
    ceu[470:] = False
    # Limpa pontinhos soltos na borda.
    ceu = np.asarray(Image.fromarray((ceu * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))) > 127
    return ceu



def janelas():
    """Coleta os quadriláteros das janelas traçadas no desenho."""
    quads = []
    original = d.janela
    d.janela = lambda x1, x2, topo, base, colunas=5, linhas=3, cor=None: quads.append((x1, x2, topo, base, colunas, linhas))
    d.ala_esquerda(); d.torre(); d.ala_direita()
    d.janela = original
    d.partes.clear(); d.nos.clear()
    return quads


def desenhar_ceu(w, h):
    """Desenha o céu (espirais e constelação) em SVG e o converte em imagem."""
    d.X0, d.Y0, d.X1, d.S = RECORTE[0], RECORTE[1], RECORTE[2], ESCALA
    d.rnd.seed(7)
    d.partes.clear()
    so_predio = d.sobre_predio
    d.sobre_predio = lambda x, y: False      # pinceladas em todo o céu; a máscara recorta
    d.Y_PINCEL = 470
    d.pinceladas()
    d.sobre_predio = so_predio
    d.ceu()
    W, H = w * ESCALA, h * ESCALA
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


def main():
    rnd = random.Random(11)
    foto = Image.open(FOTO).convert("RGB")
    rgb = np.asarray(foto).astype(float)
    h0, w0, _ = rgb.shape
    ceu = mascara_ceu(rgb)

    # Noite: mais escuro, com luz azulada de luar.
    v = rgb / 255.0
    noite = (v ** 1.35) * np.array([0.22, 0.30, 0.52])
    lum = 0.299 * rgb[..., 0] + 0.587 * rgb[..., 1] + 0.114 * rgb[..., 2]

    # Janelas acesas: o vidro (pixels escuros) recebe luz âmbar.
    luz = Image.new("L", (w0, h0), 0)
    dr = ImageDraw.Draw(luz)
    for x1, x2, topo, base, colunas, linhas in janelas():
        if x2 > w0 - 5:             # janelas cortadas pela borda da foto ficam apagadas
            continue
        if rnd.random() > 0.6:      # cerca de 60% das janelas acesas
            continue
        q = [(x1, topo(x1)), (x2, topo(x2)), (x2, base(x2)), (x1, base(x1))]
        dr.polygon(q, fill=rnd.choice([150, 200, 255]))
    # Entrada da torre e luminária do poste.
    dr.polygon([(458, 413), (578, 411), (578, 452), (458, 452)], fill=200)
    luz_np = np.asarray(luz).astype(float) / 255.0
    vidro = np.clip((85 - lum) / 30.0, 0, 1)  # vidro é mais escuro que o revestimento
    vidro = np.asarray(Image.fromarray((vidro * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(float) / 255.0
    acesa = luz_np * vidro
    halo = np.asarray(luz.filter(ImageFilter.GaussianBlur(6))).astype(float) / 255.0 * 0.35
    ambar = np.array([1.0, 0.72, 0.18])
    predio = noite + acesa[..., None] * ambar * 1.0 + halo[..., None] * ambar * 0.45
    poste = Image.new("L", (w0, h0), 0)
    ImageDraw.Draw(poste).ellipse([254, 311, 270, 327], fill=255)
    brilho = np.asarray(poste.filter(ImageFilter.GaussianBlur(10))).astype(float) / 255.0
    predio += brilho[..., None] * ambar * 1.2
    predio = np.clip(predio, 0, 1)

    # Céu em resolução dobrada; o prédio é ampliado para combinar.
    x0, y0, x1, y1 = RECORTE
    w, h = x1 - x0, y1 - y0
    ceu_img = np.asarray(desenhar_ceu(w, h)).astype(float) / 255.0
    pred_img = np.asarray(Image.fromarray((predio[y0:y1, x0:x1] * 255).astype(np.uint8))
                          .resize((w * ESCALA, h * ESCALA), Image.LANCZOS)).astype(float) / 255.0
    m = Image.fromarray((ceu[y0:y1, x0:x1] * 255).astype(np.uint8)).resize((w * ESCALA, h * ESCALA), Image.LANCZOS)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float)[..., None] / 255.0
    final = ceu_img * m + pred_img * (1 - m)
    Image.fromarray((np.clip(final, 0, 1) * 255).astype(np.uint8)).save(SAIDA, quality=88, optimize=True)
    print(f"{SAIDA.relative_to(RAIZ)}: {w * ESCALA}x{h * ESCALA}")


if __name__ == "__main__":
    main()
