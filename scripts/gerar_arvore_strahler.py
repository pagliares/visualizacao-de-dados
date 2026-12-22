"""Gera a figura da aula 28: a mesma árvore completa, filtrada e sorteada.

Figura própria, com árvore simulada, para mostrar a ideia da §3.7.2 da Munzner:
filtrar pelo número de Strahler preserva a forma da árvore; sortear nós, não.

Uso:   python3 scripts/gerar_arvore_strahler.py
Saída: aulas/aula-28/figuras/arvore-strahler.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

SAIDA = Path(__file__).resolve().parent.parent / "aulas" / "aula-28" / "figuras" / "arvore-strahler.png"
N_NOS = 8000
STRAHLER_MINIMO = 3
# Um só matiz, do claro ao escuro: quanto maior o Strahler, mais escuro.
CORES = ["#b7d3f6", "#86b6ef", "#5598e7", "#2a78d6", "#1c5cab", "#0d366b"]


def criar_arvore(rng):
    """Pontos num retângulo; cada ponto novo se liga ao mais próximo já existente."""
    pos = rng.uniform([0, 0], [1.25, 1], size=(N_NOS, 2))
    pos[0] = (0.62, 0.0)  # raiz
    pai = np.full(N_NOS, -1)
    for i in range(1, N_NOS):
        pai[i] = np.argmin(((pos[:i] - pos[i]) ** 2).sum(axis=1))
    return pos, pai


def numero_de_strahler(pai):
    """Folha vale 1. Um nó herda o maior valor dos filhos, mais 1 se houver empate no maior."""
    filhos = [[] for _ in pai]
    strahler = np.ones(len(pai), dtype=int)
    for i in range(len(pai) - 1, -1, -1):  # todo filho tem índice maior que o do pai
        if filhos[i]:
            maior = max(filhos[i])
            strahler[i] = maior + (filhos[i].count(maior) > 1)
        if pai[i] >= 0:
            filhos[pai[i]].append(strahler[i])
    return strahler


def milhar(n):
    return f"{n:,}".replace(",", ".")


def desenhar(ax, pos, pai, strahler, visivel, titulo, texto, ponto=1.6):
    # Só há ligação quando o nó e o pai dele estão visíveis.
    nos = np.array([i for i in range(1, len(pai)) if visivel[i] and visivel[pai[i]]])
    nos = nos[np.argsort(strahler[nos])]  # os mais importantes por cima
    nivel = np.minimum(strahler[nos], len(CORES)) - 1
    ax.add_collection(LineCollection(
        np.stack([pos[nos], pos[pai[nos]]], axis=1),
        colors=[CORES[n] for n in nivel], linewidths=0.5 + 0.45 * nivel, capstyle="round"))
    pontos = np.flatnonzero(visivel)
    ax.scatter(*pos[pontos].T, s=ponto, linewidths=0,
               c=[CORES[min(s, len(CORES)) - 1] for s in strahler[pontos]])
    ax.set(xlim=(-0.02, 1.27), ylim=(-0.02, 1.02), aspect="equal")
    ax.axis("off")
    ax.set_title(titulo, loc="left", fontsize=13, fontweight="bold", color="#1f2937", pad=24)
    ax.text(0, 1.025, texto, transform=ax.transAxes, fontsize=10.5, color="#52514e", va="bottom")


def main():
    rng = np.random.default_rng(2027)
    pos, pai = criar_arvore(rng)
    strahler = numero_de_strahler(pai)
    filtrados = strahler >= STRAHLER_MINIMO
    n = int(filtrados.sum())
    sorteados = np.zeros(N_NOS, dtype=bool)
    sorteados[rng.choice(N_NOS, n, replace=False)] = True

    fig, eixos = plt.subplots(1, 3, figsize=(13, 4.3))
    desenhar(eixos[0], pos, pai, strahler, np.ones(N_NOS, dtype=bool),
             "Árvore completa", f"{milhar(N_NOS)} nós")
    desenhar(eixos[1], pos, pai, strahler, filtrados,
             "Filtrada por Strahler", f"{milhar(n)} nós, com Strahler ≥ {STRAHLER_MINIMO}")
    desenhar(eixos[2], pos, pai, strahler, sorteados, "Sorteada", f"{milhar(n)} nós ao acaso", ponto=7)
    niveis = min(strahler.max(), len(CORES))
    rotulos = [str(k + 1) for k in range(niveis)]
    if strahler.max() > len(CORES):
        rotulos[-1] += " ou mais"
    legenda = [plt.Line2D([], [], color=CORES[k], lw=0.5 + 0.45 * k, label=rotulos[k])
               for k in range(niveis)]
    fig.legend(handles=legenda, title="Número de Strahler", loc="lower center", ncols=len(legenda),
               frameon=False, fontsize=10, title_fontsize=10)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.14, wspace=0.05)
    fig.savefig(SAIDA, dpi=170, facecolor="white")
    print(SAIDA, "Strahler máximo:", strahler.max(), "nós filtrados:", n)


if __name__ == "__main__":
    main()
