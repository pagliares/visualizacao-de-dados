"""Gera as figuras próprias paradas das aulas 26 e 27, em SVG.

1. aulas/aula-26/figuras/destaque.svg: quatro jeitos de destacar a seleção
   (ideia da §11.4.2 da Munzner).
2. aulas/aula-27/figuras/juntas-ou-separadas.svg: as mesmas séries sobrepostas e
   lado a lado (ideia da §12.5.2).

As demonstrações interativas vêm de scripts/gerar_demos_d3.py, e as telas dos
apps, de scripts/gerar_apps_dash.py.

Uso: python3 scripts/gerar_figuras_interacao.py  (requer pandas e matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, VERDE, CINZA, TEXTO = "#257de0", "#f47230", "#2a9d8f", "#c9ced6", "#333333"
plt.rcParams.update({
    "font.size": 13, "text.color": TEXTO, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.edgecolor": "#999999",
    "axes.spines.top": False, "axes.spines.right": False, "svg.hashsalt": "interacao",
})
cafe = pd.read_csv(RAIZ / "dados" / "cafe_sul_de_minas_2000_2024.csv").dropna(subset=["quantidade_t"])


def salvar(fig, caminho):
    destino = RAIZ / "aulas" / caminho
    destino.parent.mkdir(exist_ok=True)
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def destaque():
    d = cafe[(cafe["ano"] == 2024) & (cafe["area_colhida_ha"] > 2000)]
    cores = {"Varginha": AZUL, "Passos": VERDE, "Alfenas": "#8a63c9"}
    d = d[d["microrregiao"].isin(cores)]
    escolhidos = d[d["municipio"].isin(["Varginha", "Ibiraci", "Machado"])]
    cor, cor_esc = d["microrregiao"].map(cores), escolhidos["microrregiao"].map(cores)
    fig, eixos = plt.subplots(1, 4, figsize=(13.5, 3.5), sharex=True, sharey=True, layout="constrained")
    titulos = ["1. Trocar a cor", "2. Pôr um contorno", "3. Aumentar o tamanho", "4. Ligar com linhas"]
    for i, (ax, titulo) in enumerate(zip(eixos, titulos)):
        ax.scatter(d["area_colhida_ha"], d["rendimento_kg_ha"], c=cor, s=60)
        x, y = escolhidos["area_colhida_ha"], escolhidos["rendimento_kg_ha"]
        if i == 0:
            ax.scatter(x, y, c=LARANJA, s=60)
        elif i == 1:
            ax.scatter(x, y, c=cor_esc, s=95, edgecolors="black", linewidths=2.2)
        elif i == 2:
            ax.scatter(x, y, c=cor_esc, s=300)
        else:
            em_ordem = escolhidos.sort_values("area_colhida_ha")
            ax.plot(em_ordem["area_colhida_ha"], em_ordem["rendimento_kg_ha"], color=LARANJA, lw=2.5, zorder=0)
        ax.set_title(titulo, loc="left", fontsize=14, weight="bold")
        ax.set(xticks=[], yticks=[])
    salvar(fig, "aula-26/figuras/destaque.svg")


def juntas_ou_separadas():
    total = cafe.pivot_table(index="ano", columns="microrregiao", values="quantidade_t", aggfunc="sum") / 1000
    ordem = total.median().sort_values(ascending=False).index[:8]
    fig = plt.figure(figsize=(13.5, 4.3), layout="constrained")
    esquerda, direita = fig.subfigures(1, 2, width_ratios=[1, 1.35], wspace=0.04)
    ax = esquerda.subplots()
    for nome, cor in zip(ordem, plt.get_cmap("Dark2").colors):
        ax.plot(total.index, total[nome], color=cor, lw=1.8, label=nome)
    ax.set_ylim(0, 300)
    ax.set_ylabel("Produção (mil toneladas)")
    esquerda.suptitle("Sobrepostas", x=0.02, ha="left", fontsize=14, weight="bold")
    ax.legend(fontsize=9.5, frameon=False, ncols=3, loc="upper center", bbox_to_anchor=(0.45, -0.1))
    paineis = direita.subplots(2, 4, sharex=True, sharey=True)
    direita.suptitle("Lado a lado, da maior mediana para a menor", x=0.02, ha="left", fontsize=14, weight="bold")
    for ax, nome in zip(paineis.flat, ordem):
        ax.fill_between(total.index, total[nome], color=AZUL, alpha=0.85, lw=0)
        ax.set_title(nome.replace("São Sebastião", "S. S."), fontsize=10.5, loc="left")
        ax.set(ylim=(0, 300), yticks=[0, 150, 300], xticks=[2000, 2020])
    salvar(fig, "aula-27/figuras/juntas-ou-separadas.svg")
    print(total[ordem].median().round(1).to_dict())
    print({c: (int(total[c].idxmax()), round(total[c].max(), 1)) for c in ordem})
    print(total.loc[[2000, 2010, 2012, 2020, 2024], ordem].round(0))


destaque()
juntas_ou_separadas()
