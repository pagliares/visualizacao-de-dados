"""Gera o desenho artístico do prédio do ICSA no estilo da capa "Constelação".

O desenho foi traçado à mão, em coordenadas, a partir da foto do Prédio D do
campus Varginha (imagens/icsa-predio-d.jpg, da UNIFAL-MG, usada com
autorização). Usa o mesmo fundo azul-noite e as mesmas cores da capa dos
slides (scripts/gerar_capas.py): o prédio aparece "à noite", com as janelas
acesas, e o céu traz grupos de pontos ligados em rede, como na capa.

Uso:   python3 scripts/gerar_desenho_icsa.py
Saída: imagens/icsa-constelacao.svg
Não depende de bibliotecas externas.
"""
import math
import random
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "imagens" / "icsa-constelacao.svg"

# Coordenadas traçadas sobre a foto original (1000 x 599 px). A tela vai de
# x = 0 a 1240 (a ala direita foi prolongada) e de y = 60 a 480.
X0, Y0, X1, Y1 = 0, 60, 1240, 480
S = 1.6
W, H = round((X1 - X0) * S), round((Y1 - Y0) * S)

# Cores da capa "Constelação"
FUNDO_CENTRO, FUNDO_BORDA = "#16345f", "#0a1830"
TURQUESA, AMBAR, CORAL, AZUL, ESTRELA = "#2ec4b6", "#ffb703", "#ff6b6b", "#8ecae6", "#cfe3ff"
TRACO = "#9fc5ff"

rnd = random.Random(7)
partes = []
nos = []  # vértices destacados como "estrelas" da constelação


def P(x, y):
    return (x - X0) * S, (y - Y0) * S


def pts(lista):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in (P(x, y) for x, y in lista))


def poly(lista, fill="none", fop=1.0, stroke=TRACO, sop=0.8, sw=1.4, no=True):
    partes.append(f'<polygon points="{pts(lista)}" fill="{fill}" fill-opacity="{fop}" '
                  f'stroke="{stroke}" stroke-opacity="{sop}" stroke-width="{sw}" stroke-linejoin="round"/>')
    if no:
        nos.extend(lista)


def linha(a, b, stroke=TRACO, sop=0.6, sw=1.2):
    (x1, y1), (x2, y2) = P(*a), P(*b)
    partes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                  f'stroke="{stroke}" stroke-opacity="{sop}" stroke-width="{sw}" stroke-linecap="round"/>')


def reta(xa, ya, xb, yb):
    """Reta de perspectiva: devolve y(x)."""
    return lambda x: ya + (yb - ya) * (x - xa) / (xb - xa)


def janela(x1, x2, topo, base, colunas=5, linhas=3, cor=AMBAR):
    """Janela em perspectiva, com vidros acesos em intensidades variadas."""
    def ponto(u, v):
        x = x1 + (x2 - x1) * u
        return x, topo(x) + (base(x) - topo(x)) * v
    for i in range(colunas):
        for j in range(linhas):
            q = [ponto(i / colunas, j / linhas), ponto((i + 1) / colunas, j / linhas),
                 ponto((i + 1) / colunas, (j + 1) / linhas), ponto(i / colunas, (j + 1) / linhas)]
            acesa = rnd.random()
            op = 0.85 if acesa > 0.72 else (0.3 if acesa > 0.45 else 0.07)
            poly(q, fill=cor, fop=op, stroke=FUNDO_BORDA, sop=0.9, sw=1.0, no=False)
    poly([ponto(0, 0), ponto(1, 0), ponto(1, 1), ponto(0, 1)], stroke=ESTRELA, sop=0.6, sw=1.1, no=False)


def sobre_predio(x, y):
    if 55 <= x <= 410 and y > reta(60, 257, 405, 199)(x) - 8:
        return True
    if 405 <= x <= 690 and y > 75:
        return True
    if x >= 625 and y > reta(630, 152, 1000, 95)(x) - 8:
        return True
    return False


def ceu():
    """Grupos de pontos ligados em rede, como na capa dos slides."""
    grupos = [((150, 140), 55, CORAL, 22), ((300, 105), 45, TURQUESA, 16),
              ((800, 95), 40, AZUL, 14), ((1120, 85), 50, AMBAR, 14), ((960, 72), 30, TURQUESA, 8)]
    estrelas = []
    for (cx, cy), s, cor, n in grupos:
        for _ in range(n):
            x, y = rnd.gauss(cx, s), rnd.gauss(cy, s * 0.55)
            if X0 < x < X1 and Y0 < y < 240:
                estrelas.append((x, y, cor, rnd.choice([2.5, 3.5, 5, 6.5]), 0.85))
    for _ in range(140):
        x, y = rnd.uniform(X0, X1), rnd.uniform(Y0, 250)
        estrelas.append((x, y, ESTRELA, 1.6, 0.45))
    estrelas = [e for e in estrelas if not sobre_predio(e[0], e[1])]
    fortes = [e for e in estrelas if e[2] != ESTRELA]
    tracos = []
    for i, (x, y, *_r) in enumerate(fortes):
        viz = sorted((math.hypot(x - a, y - b), j) for j, (a, b, *_s) in enumerate(fortes) if j != i)[:2]
        for d, j in viz:
            if d < 70:
                tracos.append((x, y, fortes[j][0], fortes[j][1]))
    g = "".join(f'<line x1="{P(a, b)[0]:.0f}" y1="{P(a, b)[1]:.0f}" x2="{P(c, d)[0]:.0f}" y2="{P(c, d)[1]:.0f}"/>'
                for a, b, c, d in tracos)
    partes.append(f'<g stroke="{TRACO}" stroke-opacity="0.22" stroke-width="1.2">{g}</g>')
    for x, y, cor, r, op in estrelas:
        cx, cy = P(x, y)
        partes.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{cor}" fill-opacity="{op}"/>')


def ala_esquerda():
    parapeito, cornija = reta(60, 257, 405, 199), reta(60, 287, 405, 232)
    laje2, laje1, chao = reta(60, 346, 405, 310), reta(60, 406, 405, 387), reta(60, 467, 405, 460)
    xe = lambda y: 95 - (y - 257) * (23 / 210)  # parede esquerda, levemente inclinada
    poly([(xe(257), parapeito(xe(257))), (410, parapeito(410)), (410, chao(410)), (72, chao(72))],
         fill="#1d3f6e", fop=0.55, sw=1.6)
    for f in (cornija, laje2, laje1):
        linha((62, f(62)), (410, f(410)), stroke=ESTRELA, sop=0.75, sw=2.0)
        nos.append((62, f(62)))
    t3, b3 = reta(60, 298, 405, 253), reta(60, 325, 405, 292)
    for x1, x2 in [(92, 128), (136, 176), (183, 227), (236, 284), (293, 346), (357, 403)]:
        janela(x1, x2, t3, b3, colunas=4 if x2 - x1 < 45 else 5)
    t2, b2 = reta(60, 358, 405, 331), reta(60, 386, 405, 366)
    for x1, x2 in [(86, 122), (129, 170), (177, 221), (230, 278), (288, 342), (353, 402)]:
        janela(x1, x2, t2, b2, colunas=4 if x2 - x1 < 45 else 5)
    t1, b1 = reta(60, 422, 405, 410), reta(60, 450, 405, 444)
    for x1, x2 in [(78, 115), (122, 163)]:
        janela(x1, x2, t1, b1, colunas=4)
    # Térreo aberto (pilotis): colunas e guarda-corpo.
    for x in (170, 222, 282, 345, 400):
        linha((x, laje1(x) + 2), (x, chao(x)), stroke=ESTRELA, sop=0.6, sw=2.0)
    linha((170, 445), (400, 441), stroke=ESTRELA, sop=0.35, sw=1.0)
    # Poste de luz.
    linha((307, 470), (307, 333), stroke=ESTRELA, sop=0.7, sw=2.2)
    linha((307, 333), (262, 318), stroke=ESTRELA, sop=0.7, sw=2.0)
    cx, cy = P(262, 319)
    partes.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="18" fill="{AMBAR}" fill-opacity="0.18"/>'
                  f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="5" fill="{AMBAR}"/>')


def torre():
    # Volume lateral, atrás da torre, e a caixa-d'água.
    poly([(590, 100), (660, 135), (660, 455), (590, 455)], fill="#1d3f6e", fop=0.6, sw=1.2)
    poly([(657, 133), (682, 131), (682, 147), (660, 147)], fill=TURQUESA, fop=0.35, sw=1.0)
    # Pilares e painel central, revestidos de azul (turquesa no desenho).
    corpo = [(410, 131), (427, 129), (442, 124), (452, 123), (455, 125), (580, 106), (580, 94),
             (590, 92), (615, 85), (625, 85), (625, 455), (410, 455)]
    poly(corpo, fill="#145a6e", fop=0.8, stroke=TURQUESA, sop=0.95, sw=1.8)
    for x, yt in ((427, 129), (442, 124), (452, 123), (580, 106), (590, 92), (615, 85)):
        linha((x, yt), (x, 455), stroke=TURQUESA, sop=0.55, sw=1.2)
    for y in (212, 296, 380):
        linha((452, y - 6), (580, y - 10), stroke=TURQUESA, sop=0.35, sw=1.0)
    # Janelões do painel.
    for (ya1, ya2, yb1, yb2) in ((157, 200, 150, 196), (235, 276, 231, 273), (317, 356, 314, 354)):
        janela(457, 580, reta(457, ya1, 580, yb1), reta(457, ya2, 580, yb2), colunas=8, linhas=3)
    # Janelinhas das colunas laterais.
    for y1, y2 in ((176, 206), (251, 282), (327, 362)):
        janela(429, 440, reta(429, y1, 440, y1), reta(429, y2, 440, y2), colunas=1, linhas=3)
    for y1, y2 in ((142, 177), (223, 257), (308, 347)):
        janela(596, 613, reta(596, y1, 613, y1), reta(596, y2, 613, y2), colunas=2, linhas=3)
    # Letreiro.
    x, y = P(519, 225)
    ang = math.degrees(math.atan2(-6, 118))
    partes.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" transform="rotate({ang:.1f} {x:.0f} {y:.0f})" '
                  f'font-family="Helvetica, Arial, sans-serif" font-weight="700" font-size="{20 * S:.0f}" '
                  f'letter-spacing="2" fill="#ffffff" fill-opacity="0.95">UNIFAL-MG</text>')
    # Entrada.
    poly([(455, 412), (580, 410), (580, 455), (455, 455)], fill=AMBAR, fop=0.22, stroke=AMBAR, sop=0.7, sw=1.2)


def ala_direita():
    parapeito, cornija = reta(630, 152, 1000, 95), reta(630, 192, 1000, 135)
    laje2, laje1, chao = reta(630, 282, 1000, 242), reta(630, 375, 1000, 350), reta(630, 460, 1000, 447)
    poly([(625, parapeito(625)), (X1 + 5, parapeito(X1 + 5)), (X1 + 5, chao(X1 + 5)), (625, chao(625))],
         fill="#1d3f6e", fop=0.55, sw=1.6)
    for f in (cornija, laje2, laje1):
        linha((625, f(625)), (X1, f(X1)), stroke=ESTRELA, sop=0.75, sw=2.0)
        nos.append((625, f(625)))
    t3, b3 = reta(630, 208, 1000, 165), reta(630, 253, 1000, 207)
    for x1, x2 in [(647, 720), (735, 822), (840, 935), (952, 1050), (1068, 1170), (1188, 1240)]:
        janela(x1, x2, t3, b3, colunas=5 if x2 - x1 < 80 else 6)
    t2, b2 = reta(630, 301, 1000, 266), reta(630, 343, 1000, 312)
    for x1, x2 in [(650, 725), (741, 832), (849, 947), (964, 1064), (1082, 1186)]:
        janela(x1, x2, t2, b2, colunas=5 if x2 - x1 < 80 else 6)
    t1, b1 = reta(630, 395, 1000, 376), reta(630, 436, 1000, 422)
    for x1, x2 in [(652, 730), (747, 840), (855, 959), (976, 1080), (1098, 1200)]:
        janela(x1, x2, t1, b1, colunas=5 if x2 - x1 < 80 else 6)


def chao_e_rampas():
    # Gramados como colinas de pontos turquesa.
    for (xa, xb, ya, yb, n) in ((0, 400, 466, 480, 160), (820, 1240, 448, 480, 220)):
        for _ in range(n):
            x, y = rnd.uniform(xa, xb), rnd.uniform(ya, yb)
            cx, cy = P(x, y)
            partes.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rnd.choice([1.4, 2, 2.8])}" '
                          f'fill="{TURQUESA}" fill-opacity="{rnd.choice([0.35, 0.55, 0.8])}"/>')
    # Rampas e escadas em frente à torre (traços coral, como um dos grupos da capa).
    for k in range(3):
        d = k * 7
        linha((405, 478 - d), (470, 446 - d), stroke=CORAL, sop=0.75, sw=1.6)
        linha((470, 446 - d), (820, 452 - d), stroke=CORAL, sop=0.55, sw=1.4)
    for x in range(480, 820, 22):
        linha((x, 452), (x, 437), stroke=CORAL, sop=0.35, sw=1.0)
    linha((0, 479), (X1, 479), stroke=TRACO, sop=0.25, sw=1.0)


def nos_constelacao():
    vistos = set()
    for x, y in nos:
        k = (round(x), round(y))
        if k in vistos:
            continue
        vistos.add(k)
        cx, cy = P(x, y)
        partes.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="3.2" fill="{ESTRELA}" fill-opacity="0.9"/>')


def main():
    ceu()
    ala_esquerda()
    ala_direita()
    torre()
    chao_e_rampas()
    nos_constelacao()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
           f'<title>Prédio D do campus Varginha da UNIFAL-MG, sede do ICSA, em desenho no estilo da capa</title>\n'
           f'<defs><radialGradient id="bg" cx="0.5" cy="0.35" r="0.85">'
           f'<stop offset="0" stop-color="{FUNDO_CENTRO}"/><stop offset="1" stop-color="{FUNDO_BORDA}"/>'
           f'</radialGradient></defs>\n'
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>\n' + "\n".join(partes) + "\n</svg>\n")
    SAIDA.write_text(svg, encoding="utf-8")
    print(f"{SAIDA.relative_to(RAIZ)}: {W}x{H}")


if __name__ == "__main__":
    main()
