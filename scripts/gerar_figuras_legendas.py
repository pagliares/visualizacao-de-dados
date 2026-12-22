"""Gera as figuras próprias da aula 19 sobre armadilhas da cor e legendas.

As ideias são dos caps. 19 e 20 de C. O. Wilke, *Fundamentals of Data Visualization*.
As figuras são todas próprias, com dados do Sul de Minas, porque a licença do livro
(CC BY-NC-ND) não permite adaptar as dele. O daltonismo é simulado com as matrizes de
Machado, Oliveira e Fernandes (2009), severidade 1,0.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_legendas.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import to_rgb

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
AZUL, LARANJA, CINZA, TEXTO = "#257de0", "#f47230", "#b5bac1", "#333333"
plt.rcParams.update({"font.size": 12, "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "svg.hashsalt": "legendas"})

# Paleta de Okabe e Ito (2008), feita para funcionar com daltonismo.
OKABE_ITO = {"laranja": "#E69F00", "azul-claro": "#56B4E9", "verde-azulado": "#009E73",
             "amarelo": "#F0E442", "azul": "#0072B2", "vermelhão": "#D55E00",
             "roxo-rosado": "#CC79A7", "preto": "#000000"}
VISOES = {
    "Visão típica": np.eye(3),
    "Deuteranopia": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413],
                     [-0.011820, 0.042940, 0.968881]],
    "Protanopia": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216],
                   [-0.003882, -0.048116, 1.051998]],
    "Tritanopia": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602],
                   [0.004733, 0.691367, 0.303900]],
}


def ver(cores, visao):
    """Como as cores (linhas RGB de 0 a 1) aparecem para cada tipo de visão."""
    cores = np.asarray(cores, float)
    lin = np.where(cores <= 0.04045, cores / 12.92, ((cores + 0.055) / 1.055) ** 2.4)
    novo = np.clip(lin @ np.array(VISOES[visao]).T, 0, 1)
    return np.clip(np.where(novo <= 0.0031308, 12.92 * novo, 1.055 * novo ** (1 / 2.4) - 0.055), 0, 1)


def salvar(fig, nome):
    destino = RAIZ / "aulas/aula-19/figuras" / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def titulo(ax, texto):
    ax.set_title(texto, loc="left", fontsize=13, weight="bold")


def cores_demais():
    d = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv")
    d = d[d["microrregiao"] == "Varginha"].sort_values("municipio")
    x, y = d["populacao_2022"], d["pib_per_capita_2022_reais"] / 1000
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.5), sharey=True, layout="constrained")
    for (_, l), cor in zip(d.iterrows(), plt.get_cmap("tab20").colors):
        a.scatter(l["populacao_2022"], l["pib_per_capita_2022_reais"] / 1000, s=55, color=cor,
                  label=l["municipio"])
    a.legend(frameon=False, fontsize=9, loc="center left", bbox_to_anchor=(1, 0.5), labelspacing=0.3)
    b.scatter(x, y, s=55, color=AZUL)
    for nome, desvio, lado in (("Varginha", (-9, 0), "right"), ("Três Corações", (-9, 0), "right"),
                               ("Três Pontas", (9, 0), "left"), ("Boa Esperança", (0, -16), "center"),
                               (d.loc[y.idxmin(), "municipio"], (9, -3), "left")):
        l = d[d["municipio"] == nome].iloc[0]
        b.annotate(nome, (l["populacao_2022"], l["pib_per_capita_2022_reais"] / 1000), xytext=desvio,
                   textcoords="offset points", ha=lado, va="center")
    for ax, t in ((a, f"{len(d)} cores e uma legenda"), (b, "Rótulo só em quem interessa")):
        ax.set_xscale("log")
        ax.set_xticks([5000, 10000, 30000, 100000], ["5 mil", "10 mil", "30 mil", "100 mil"])
        ax.minorticks_off()
        ax.set_xlabel("População, 2022")
        titulo(ax, t)
    a.set_ylabel("PIB por habitante, 2022 (mil R$)")
    print(d[["municipio", "populacao_2022", "pib_per_capita_2022_reais"]].to_string())
    salvar(fig, "cores-demais")


def paletas_e_daltonismo():
    paletas = [("Sequencial\n(YlOrBr)", plt.get_cmap("YlOrBr")(np.linspace(0, 1, 256))[:, :3]),
               ("Divergente\n(RdYlGn)", plt.get_cmap("RdYlGn")(np.linspace(0, 1, 256))[:, :3]),
               ("Divergente\n(PuOr)", plt.get_cmap("PuOr")(np.linspace(0, 1, 256))[:, :3]),
               ("Categórica\n(verde e vermelho)", np.array([to_rgb("#2ca02c"), to_rgb("#d62728")])),
               ("Categórica\n(Okabe e Ito)", np.array([to_rgb(c) for c in OKABE_ITO.values()]))]
    fig, eixos = plt.subplots(len(paletas), 4, figsize=(12.5, 4.9), layout="constrained")
    for i, (nome, cores) in enumerate(paletas):
        for j, visao in enumerate(VISOES):
            ax = eixos[i, j]
            ax.imshow(ver(cores, visao)[None], aspect="auto", interpolation="nearest")
            ax.set(xticks=[], yticks=[])
            ax.spines[:].set_visible(False)
            if i == 0:
                titulo(ax, visao)
        eixos[i, 0].set_ylabel(nome, rotation=0, ha="right", va="center", fontsize=11)
    salvar(fig, "paletas-e-daltonismo")


def okabe_ito():
    fig, eixos = plt.subplots(1, 2, figsize=(12, 4.6), layout="constrained")
    for ax, visao in zip(eixos, ("Visão típica", "Deuteranopia")):
        for i, (nome, codigo) in enumerate(OKABE_ITO.items()):
            cor, y = ver(to_rgb(codigo), visao), -i
            ax.add_patch(plt.Rectangle((0, y - 0.4), 1.6, 0.8, color=cor))
            ax.plot([1.9, 3.3], [y, y], color=cor, lw=6, solid_capstyle="butt")
            ax.plot([3.6, 5], [y, y], color=cor, lw=1)
            ax.scatter(np.linspace(5.4, 6.4, 5), [y] * 5, color=[cor], s=9)
            if visao == "Visão típica":
                ax.text(-0.15, y, f"{nome}  {codigo}", ha="right", va="center", fontsize=11)
        ax.set(xlim=(-3.1 if visao == "Visão típica" else -0.1, 6.6), ylim=(-7.6, 0.6))
        ax.axis("off")
        titulo(ax, visao if visao == "Visão típica" else "Deuteranopia (simulação)")
    salvar(fig, "okabe-ito")


def ordem_da_legenda():
    cafe = pd.read_csv(DADOS / "cafe_sul_de_minas_2000_2024.csv")
    print("  colunas:", list(cafe.columns))
    nomes = ["Alfenas", "Boa Esperança", "Campos Gerais", "Machado", "Três Pontas"]
    coluna = next(c for c in cafe.columns if c.startswith("valor"))
    g = (cafe[cafe["municipio"].isin(nomes) & (cafe["ano"] >= 2015)]
         .pivot(index="ano", columns="municipio", values=coluna) / 1000)
    cores = dict(zip(nomes, [OKABE_ITO[c] for c in ("laranja", "azul", "verde-azulado", "preto",
                                                    "roxo-rosado")]))
    fim = g.loc[2024].sort_values(ascending=False)
    fig, eixos = plt.subplots(1, 3, figsize=(13.5, 4.3), sharey=True, layout="constrained")
    for ax, t, ordem in ((eixos[0], "Legenda alfabética", nomes),
                         (eixos[1], "Legenda na ordem das linhas", list(fim.index)),
                         (eixos[2], "Sem legenda", list(fim.index))):
        for m in ordem:
            ax.plot(g.index, g[m], color=cores[m], lw=2.4, label=m)
        ax.set_xticks([2015, 2018, 2021, 2024])
        titulo(ax, t)
        if ax is not eixos[2]:
            ax.legend(frameon=False, loc="upper left", fontsize=11)
    alturas = fim.copy()
    for i in range(1, len(alturas)):    # afasta rótulos que ficariam sobrepostos
        alturas.iloc[i] = min(alturas.iloc[i], alturas.iloc[i - 1] - g.max().max() * 0.06)
    for m, y in alturas.items():
        eixos[2].annotate(m, (2024, y), xytext=(7, 0), textcoords="offset points", va="center",
                          color=cores[m], weight="bold", annotation_clip=False)
    eixos[0].set_ylabel("Valor da produção de café (milhões de R$)")
    print(g.round(0).to_string())
    salvar(fig, "ordem-da-legenda")


if __name__ == "__main__":
    cores_demais()
    paletas_e_daltonismo()
    okabe_ito()
    ordem_da_legenda()
