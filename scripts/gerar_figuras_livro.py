"""Gera as figuras da seção 1.1 do livro, em SVG, na pasta livro/figuras/.

1. anscombe.svg: os quatro conjuntos de Anscombe (1973), redesenhados.
2. duas-cidades.svg: café em Areado e em Monsenhor Paulo, com médias e desvios
   quase iguais e histórias diferentes.
3. cafe-analise.svg: um painel por microrregião, gráfico para analisar.
4. cafe-comunicacao.svg: Passos e Poços de Caldas, gráfico para comunicar.

Os dados de café são do IBGE (SIDRA 1613), em dados/. Os de Anscombe estão no
próprio script.

Uso: python3 scripts/gerar_figuras_livro.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, CINZA = "#257de0", "#f47230", "#b5bac1"
TEXTO, APOIO, GRADE = "#333333", "#5f6670", "#e3e6ea"

plt.rcParams.update({
    "font.size": 12, "text.color": TEXTO, "axes.edgecolor": CINZA,
    "xtick.color": APOIO, "ytick.color": APOIO, "axes.labelcolor": APOIO,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 12.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.axisbelow": True, "svg.hashsalt": "livro-1-1",
})

X123 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = {
    "I": (X123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II": (X123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (X123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV": ([8] * 7 + [19] + [8] * 3,
           [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}

cafe = pd.read_csv(RAIZ / "dados" / "cafe_sul_de_minas_2000_2024.csv")
cafe["mil_t"] = cafe["quantidade_t"] / 1000


def salvar(fig, nome):
    destino = RAIZ / "livro" / "figuras" / f"{nome}.svg"
    destino.parent.mkdir(exist_ok=True)
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def anscombe():
    fig, eixos = plt.subplots(2, 2, figsize=(8.4, 6.4), sharex=True, sharey=True)
    for ax, (nome, (x, y)) in zip(eixos.flat, ANSCOMBE.items()):
        inclinacao, corte = np.polyfit(x, y, 1)
        reta = np.array([3, 20])
        ax.plot(reta, corte + inclinacao * reta, color=CINZA, linewidth=2)
        ax.plot(x, y, "o", color=AZUL, markersize=8, markeredgecolor="white", markeredgewidth=1)
        ax.set_title(f"Conjunto {nome}")
        ax.grid(color=GRADE, linewidth=1)
        ax.tick_params(length=0)
        ax.set(xlim=(3, 20), ylim=(2, 14), xticks=range(5, 21, 5), yticks=range(4, 14, 4))
    for ax in eixos[1]:
        ax.set_xlabel("x")
    for ax in eixos[:, 0]:
        ax.set_ylabel("y", rotation=0, labelpad=10)
    fig.tight_layout()
    salvar(fig, "anscombe")


def duas_cidades():
    fig, eixos = plt.subplots(1, 2, figsize=(8.4, 3.5), sharey=True)
    for ax, nome in zip(eixos, ["Areado", "Monsenhor Paulo"]):
        dados = cafe[cafe["municipio"] == nome]
        media = dados["mil_t"].mean()
        ax.axhline(media, color=APOIO, linewidth=1.5, dashes=(4, 3))
        ax.text(2024.3, 0.35, f"tracejado: média, {media:.1f}".replace(".", ","),
                color=APOIO, fontsize=10.5, ha="right")
        ax.plot(dados["ano"], dados["mil_t"], color=AZUL, linewidth=2, marker="o",
                markersize=5, markeredgecolor="white", markeredgewidth=0.8)
        ax.set_title(nome)
        ax.set(ylim=(0, 8.5), yticks=range(0, 9, 2), xticks=range(2000, 2025, 6))
        ax.grid(axis="y", color=GRADE, linewidth=1)
        ax.tick_params(length=0)
    eixos[0].set_ylabel("Café, mil toneladas")
    fig.tight_layout()
    salvar(fig, "duas-cidades")


def por_microrregiao():
    return cafe.pivot_table(index="ano", columns="microrregiao", values="mil_t", aggfunc="sum")


def analise():
    tabela = por_microrregiao()
    ordem = tabela.mean().sort_values(ascending=False).index
    fig, eixos = plt.subplots(2, 5, figsize=(9.6, 4.6), sharex=True, sharey=True)
    for ax, nome in zip(eixos.flat, ordem):
        ax.plot(tabela.index, tabela[nome], color=AZUL, linewidth=1.8)
        titulo = {"São Sebastião do Paraíso": "São Sebastião\ndo Paraíso",
                  "Santa Rita do Sapucaí": "Santa Rita\ndo Sapucaí"}.get(nome, nome)
        ax.set_title(titulo, fontsize=10.5)
        ax.set(ylim=(0, 300), yticks=range(0, 301, 100), xticks=[2000, 2012, 2024])
        ax.set_xlim(1999, 2027)
        ax.grid(color=GRADE, linewidth=1)
        ax.tick_params(length=0, labelsize=9.5)
    fig.supylabel("Café, mil toneladas", fontsize=11, color=APOIO)
    fig.tight_layout()
    salvar(fig, "cafe-analise")


def comunicacao():
    tabela = por_microrregiao()
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    for nome, cor in [("Poços de Caldas", CINZA), ("Passos", LARANJA)]:
        serie = tabela[nome]
        ax.plot(serie.index, serie, color=cor, linewidth=2.6)
        ax.plot(2024, serie[2024], "o", color=cor, markersize=8)
        ax.text(2024.6, serie[2024], f"{nome}\n{serie[2024]:.0f} mil t", va="center",
                fontweight="bold" if nome == "Passos" else "normal")
    ax.axvline(2018, color=APOIO, linewidth=1)
    ax.text(2017.7, 122, "Desde 2018, Passos produz\nmais em todos os anos", ha="right", va="top", fontsize=11.5)
    ax.set_title("Passos ultrapassou Poços de Caldas na produção de café",
                 fontsize=14.5, pad=28)
    ax.text(0, 1.04, "Mil toneladas por ano, por microrregião do IBGE", transform=ax.transAxes,
            color=APOIO, fontsize=11)
    ax.spines["left"].set_visible(False)
    ax.set(ylim=(0, 125), xlim=(1999.5, 2024.4), yticks=range(0, 81, 40), xticks=range(2000, 2025, 6))
    ax.grid(axis="y", color=GRADE, linewidth=1)
    ax.tick_params(length=0)
    salvar(fig, "cafe-comunicacao")


anscombe()
duas_cidades()
analise()
comunicacao()
