"""Gera as figuras próprias sobre regras práticas de projeto, com os CSV da pasta dados/.

1. aulas/aula-17/figuras/barras-3d-ou-2d.svg: a mesma tabela em barras 3D e em
   painéis 2D (oclusão e distorção de perspectiva, cap. 6 da Munzner).

Uso: python3 scripts/gerar_figuras_regras.py  (requer pandas e matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DADOS, AULAS = RAIZ / "dados", RAIZ / "aulas"
TEXTO = "#333333"
CORES = {"Três Pontas": "#257de0", "Campos Gerais": "#f47230", "Machado": "#5b8c5a",
         "Varginha": "#8a63b8"}
plt.rcParams.update({
    "font.size": 13, "text.color": TEXTO, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.edgecolor": "#999999",
    "axes.spines.top": False, "axes.spines.right": False,
    "svg.hashsalt": "regras",
})


def barras_3d_ou_2d():
    d = pd.read_csv(DADOS / "cafe_sul_de_minas_2000_2024.csv")
    d = d[d["municipio"].isin(CORES) & d["ano"].between(2019, 2024)]
    t = d.pivot(index="municipio", columns="ano", values="quantidade_t").loc[list(CORES)] / 1000
    anos = list(t.columns)
    fig = plt.figure(figsize=(12, 5))
    esquerda, direita = fig.subfigures(1, 2, width_ratios=[1.1, 1])

    ax = esquerda.add_subplot(projection="3d")
    # Do fundo para a frente, para que as barras da frente cubram as de trás.
    for linha in reversed(range(len(t))):
        nome = t.index[linha]
        ax.bar3d([x - 0.3 for x in range(len(anos))], linha - 0.3, 0, 0.6, 0.6,
                 t.loc[nome].to_numpy(), color=CORES[nome], shade=True)
    ax.set_xticks(range(len(anos)), anos, fontsize=10)
    ax.set_yticks(range(len(t)), t.index, fontsize=10, ha="left", va="center")
    ax.tick_params(axis="z", labelsize=10)
    ax.set_proj_type("persp", focal_length=0.45)
    ax.view_init(elev=20, azim=-58)
    ax.set_box_aspect((1.1, 1, 0.85), zoom=1.12)
    esquerda.suptitle("Barras em 3D (mil toneladas)", x=0.06, ha="left", fontsize=14, weight="bold")

    eixos = direita.subplots(len(t), 1, sharex=True, sharey=True)
    for ax, nome in zip(eixos, t.index):
        ax.bar(range(len(anos)), t.loc[nome], color=CORES[nome], width=0.7)
        ax.set_title(nome, loc="left", fontsize=12, pad=3)
        ax.set_xticks(range(len(anos)), anos)
        ax.tick_params(length=0)
        ax.grid(axis="y", color="#e3e6ea")
        ax.set_axisbelow(True)
    direita.subplots_adjust(hspace=0.5, top=0.86, bottom=0.08)
    direita.suptitle("Um painel 2D por município (mil toneladas)", x=0.08, ha="left", fontsize=14,
                     weight="bold")
    caminho = AULAS / "aula-17/figuras/barras-3d-ou-2d.svg"
    caminho.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(caminho, metadata={"Date": None})
    print(caminho.relative_to(RAIZ))
    print(t.round(1).to_string())


if __name__ == "__main__":
    barras_3d_ou_2d()
