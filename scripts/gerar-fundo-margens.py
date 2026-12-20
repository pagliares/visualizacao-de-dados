"""Gera as faixas de constelação das margens laterais do modo escuro do site.

Uso: python scripts/gerar-fundo-margens.py
Cria recursos/fundo/margem-esquerda.svg e recursos/fundo/margem-direita.svg.
Cada faixa é um ladrilho que se repete na vertical; os pontos ficam longe das
bordas de cima e de baixo para a emenda não aparecer. A constelação some aos
poucos em direção ao centro da página, para não passar por trás do texto.
"""
import math
import random
from pathlib import Path

LARGURA, ALTURA = 420, 1400
CORES = ["#cfe3ff"] * 5 + ["#8ecae6"] * 3 + ["#2ec4b6"] * 3 + ["#ff6b6b", "#ffb703"]


def gerar(semente):
    rng = random.Random(semente)
    pontos = []
    # Aglomerados, como na capa, mais concentrados perto da borda externa.
    for _ in range(9):
        cx = rng.triangular(10, LARGURA * 0.8, 40)
        cy = rng.uniform(80, ALTURA - 80)
        for _ in range(rng.randint(5, 9)):
            x = cx + rng.gauss(0, 45)
            y = cy + rng.gauss(0, 55)
            if 4 < x < LARGURA - 4 and 30 < y < ALTURA - 30:
                pontos.append((x, y, rng.choice([1.2, 1.6, 2.0, 2.6, 3.4]), rng.choice(CORES)))
    # Estrelas soltas.
    for _ in range(70):
        pontos.append((rng.uniform(4, LARGURA - 4), rng.uniform(20, ALTURA - 20), rng.choice([0.7, 0.9, 1.1]), "#cfe3ff"))

    linhas = []
    for i, (x1, y1, r1, _) in enumerate(pontos):
        if r1 < 1.2:
            continue
        vizinhos = sorted(
            (math.dist((x1, y1), (x2, y2)), j)
            for j, (x2, y2, r2, _) in enumerate(pontos) if j != i and r2 >= 1.2
        )
        for d, j in vizinhos[:2]:
            if d < 95 and (min(i, j), max(i, j)) not in linhas:
                linhas.append((min(i, j), max(i, j)))
    return pontos, linhas


def svg(pontos, linhas, espelhar):
    # Máscara: opaca na borda externa, transparente na interna.
    x1, x2 = ("1", "0") if espelhar else ("0", "1")
    partes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{LARGURA}" height="{ALTURA}" viewBox="0 0 {LARGURA} {ALTURA}">',
        f'<defs><linearGradient id="f" x1="{x1}" y1="0" x2="{x2}" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="1"/>'
        '<stop offset="0.55" stop-color="#fff" stop-opacity="0.55"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="m"><rect width="{LARGURA}" height="{ALTURA}" fill="url(#f)"/></mask></defs>',
        '<g mask="url(#m)" opacity="0.55">',
        '<g stroke="#9fc5ff" stroke-opacity="0.22" stroke-width="1">',
    ]
    fx = (lambda x: LARGURA - x) if espelhar else (lambda x: x)
    for i, j in linhas:
        a, b = pontos[i], pontos[j]
        partes.append(f'<line x1="{fx(a[0]):.0f}" y1="{a[1]:.0f}" x2="{fx(b[0]):.0f}" y2="{b[1]:.0f}"/>')
    partes.append("</g>")
    for x, y, r, c in pontos:
        op = 0.55 if r < 1.2 else 0.8
        partes.append(f'<circle cx="{fx(x):.0f}" cy="{y:.0f}" r="{r}" fill="{c}" fill-opacity="{op}"/>')
    partes.append("</g></svg>")
    return "\n".join(partes) + "\n"


if __name__ == "__main__":
    pasta = Path(__file__).resolve().parent.parent / "recursos" / "fundo"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "margem-esquerda.svg").write_text(svg(*gerar(2027), espelhar=False))
    (pasta / "margem-direita.svg").write_text(svg(*gerar(1), espelhar=True))
