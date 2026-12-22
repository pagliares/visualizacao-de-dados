"""Gera as figuras das aulas 10 e 11 (gráficos com seaborn e distribuições).

Há dois tipos de figura em aulas/aula-NN/figuras/:

1. sb-*.svg: o resultado do código que aparece no próprio slide. O script lê os
   blocos ```python de slides.qmd, executa na ordem e salva o gráfico do bloco
   que vem antes de cada imagem sb-*. Assim, código e figura nunca divergem.
2. As demais: figuras didáticas, desenhadas pelas funções abaixo.

As ideias são de C. O. Wilke, *Fundamentals of Data Visualization* (caps. 2, 3, 7
e 9). A licença do livro (CC BY-NC-ND) não permite adaptar as figuras, por isso
todas são próprias, com dados do Sul de Minas ou simulados.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_seaborn.py
"""
import re
from pathlib import Path
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/"
AZUL, LARANJA, CINZA, TEXTO = "#257de0", "#f47230", "#b5bac1", "#333333"
# Tamanho (em polegadas) das figuras dos slides, quando o código não define um.
TAMANHO_PADRAO = (6.0, 4.6)
TAMANHOS = {"sb-boxplot": (6.4, 4.6), "sb-violino": (6.4, 4.6), "sb-pontos": (6.0, 4.8),
            "sb-barras": (5.6, 3.4), "sb-cor-texto": (6.4, 3.7), "sb-cor-numero": (6.4, 3.7),
            "sb-linear": (5.8, 3.5), "sb-log": (5.8, 3.5),
            "sb-empilhado": (5.4, 3.2), "sb-dois-grupos": (5.4, 3.2)}

ler_csv = pd.read_csv


def ler_local(caminho, *args, **kwargs):
    """Troca a URL do repositório pela cópia local do mesmo arquivo."""
    return ler_csv(str(caminho).replace(URL, f"{RAIZ}/"), *args, **kwargs)


def salvar(aula, nome):
    destino = RAIZ / "aulas" / f"aula-{aula}" / "figuras" / f"{nome}.svg"
    destino.parent.mkdir(exist_ok=True)
    plt.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close("all")
    print(destino.relative_to(RAIZ))


def figuras_dos_slides(aula):
    texto = (RAIZ / "aulas" / f"aula-{aula}" / "slides.qmd").read_text(encoding="utf-8")
    partes = re.findall(r"```python\n(.*?)```|figuras/(sb-[\w-]+)\.svg", texto, flags=re.S)
    ambiente = {}
    pd.read_csv = ler_local
    np.random.seed(1)    # desvio aleatório do stripplot
    for i, (codigo, imagem) in enumerate(partes):
        if codigo:
            plt.close("all")
            proxima = partes[i + 1][1] if i + 1 < len(partes) else ""
            plt.rcParams["figure.figsize"] = TAMANHOS.get(proxima, TAMANHO_PADRAO)
            exec(codigo, ambiente)
        else:
            salvar(aula, imagem)
    pd.read_csv = ler_csv


# ---------- figuras didáticas ----------

def dados(nome):
    return ler_csv(RAIZ / "dados" / nome)


def milhar(eixo):
    eixo.set_major_formatter(lambda v, _: f"{v:,.0f}".replace(",", "."))


def limpar(ax):
    ax.grid(False)
    ax.set_yticks([])
    for lado in ("left", "right", "top"):
        ax.spines[lado].set_visible(False)


def escalas():
    _, ax = plt.subplots(figsize=(9, 3.5))
    valores = [25, 50, 75, 100]
    xs = [2.6, 3.8, 5.0, 6.2]
    for x, v in zip(xs, valores):
        ax.text(x, 4.6, f"{v} mil", ha="center", va="center", color=TEXTO)
    ax.text(0, 4.6, "População", weight="bold", va="center", color=TEXTO)
    for y, nome in ((3.7, "Posição"), (2.7, "Tamanho"), (1.7, "Cor")):
        ax.text(0, y, nome, va="center", color=TEXTO)
    ax.plot([xs[0] - .5, xs[-1] + .5], [3.7, 3.7], color=CINZA, lw=1.5, zorder=1)
    ax.scatter(xs, [3.7] * 4, s=70, color=AZUL, zorder=2)
    ax.scatter(xs, [2.7] * 4, s=[v * 5 for v in valores], color=AZUL)
    ax.scatter(xs, [1.7] * 4, s=260, color=["#c6dcf7", "#85b5ee", "#257de0", "#0d3f7a"])
    ax.plot([0, 6.8], [1.05, 1.05], color="#dfe2e6", lw=1)
    ax.text(0, .3, "Forma", va="center", color=TEXTO)
    for x, forma, nome in zip((2.2, 3.9, 5.4), "o^s", ("Varginha", "Passos", "Pouso Alegre")):
        ax.scatter(x, .3, s=130, marker=forma, color=TEXTO)
        ax.text(x + .2, .3, nome, va="center", color=TEXTO)
    ax.set(xlim=(-.1, 7), ylim=(-.2, 5))
    ax.axis("off")
    salvar("10", "escalas")


def proporcao():
    cafe = dados("cafe_sul_de_minas_2000_2024.csv")
    vga = cafe[cafe["municipio"] == "Varginha"]
    _, eixos = plt.subplots(1, 2, figsize=(11, 3.2), width_ratios=[4, 1])
    for ax, titulo in zip(eixos, ("Largo", "Estreito")):
        ax.plot(vga["ano"], vga["quantidade_t"], color=AZUL, lw=2)
        ax.set_title(titulo, loc="left", weight="bold")
        ax.set_ylabel("Produção (toneladas)")
        ax.set_ylim(0)
        milhar(ax.yaxis)
        ax.set_xticks([2000, 2012, 2024])
    plt.tight_layout()
    salvar("10", "proporcao")


def linear_log():
    _, eixos = plt.subplots(2, 1, figsize=(8, 2.5))
    valores = [1, 10, 100, 1000]
    for ax, titulo in zip(eixos, ("Linear", "Logarítmica")):
        ax.scatter(valores, [0] * 4, s=80, color=AZUL, zorder=3, clip_on=False)
        limpar(ax)
        ax.set_ylim(-.5, 1)
        ax.text(-.02, .3, titulo, transform=ax.transAxes, ha="right", va="center", weight="bold")
    eixos[0].set_xlim(-30, 1030)
    eixos[0].set_xticks(range(0, 1001, 200))
    eixos[1].set_xscale("log")
    eixos[1].set_xlim(.8, 1250)
    eixos[1].minorticks_off()
    for ax in eixos:
        ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}")
    plt.tight_layout()
    salvar("10", "linear-log")


def polar():
    cafe = dados("cafe_sul_de_minas_2000_2024.csv")
    soma = (cafe[cafe["ano"] == 2024].groupby("microrregiao")["quantidade_t"].sum()
            .sort_values(ascending=False) / 1000)
    cores = sns.color_palette("tab10", len(soma))
    _, (a, b) = plt.subplots(1, 2, figsize=(11, 3.9), width_ratios=[1.1, 1])
    a.barh(soma.index, soma, color=AZUL)
    a.invert_yaxis()
    a.grid(False, axis="y")
    a.set_xlabel("Produção (mil toneladas)")
    a.set_title("Cartesianas: comprimento", loc="left", weight="bold")
    fatias, _ = b.pie(soma, colors=cores, startangle=90, counterclock=False,
                      wedgeprops={"edgecolor": "white"})
    b.legend(fatias, soma.index, loc="center left", bbox_to_anchor=(1, .5), frameon=False, fontsize=10)
    b.set_title("Polares: ângulo", weight="bold")
    plt.tight_layout()
    salvar("10", "polar")


def idades():
    return dados("obitos_sul_de_minas_2020.csv")["idade_anos"]


def histograma_anotado():
    _, ax = plt.subplots(figsize=(6, 4.4))
    ax.hist(idades(), bins=range(0, 116, 5), color="#a8cbf5", edgecolor="white")
    ax.set(xlabel="Idade (anos)", ylabel="Óbitos", ylim=(0, 3000))
    milhar(ax.yaxis)
    seta = {"arrowstyle": "->", "color": TEXTO}
    ax.annotate("pico no zero", (2.5, 330), (0, 1000), arrowprops=seta, color=TEXTO)
    ax.annotate("cauda à esquerda", (32, 400), (18, 1500), arrowprops=seta, color=TEXTO)
    ax.annotate("pico principal", (80, 2550), (34, 2750), arrowprops=seta, color=TEXTO)
    salvar("11", "histograma-anotado")


def larguras():
    _, eixos = plt.subplots(1, 3, figsize=(12, 3.5))
    for ax, passo in zip(eixos, (1, 5, 20)):
        ax.hist(idades(), bins=range(0, 121, passo), color=AZUL,
                edgecolor="white" if passo > 1 else AZUL, linewidth=.6)
        ax.set_title(f"Faixas de {passo} ano{'s' if passo > 1 else ''}", loc="left", weight="bold")
        ax.set_xlabel("Idade (anos)")
        milhar(ax.yaxis)
    eixos[0].set_ylabel("Óbitos")
    plt.tight_layout()
    salvar("11", "larguras")


def kernel():
    pontos, h = np.array([2, 3, 3.6, 5, 8, 8.8]), .7
    x = np.linspace(-1, 12, 400)
    sinos = np.exp(-.5 * ((x[:, None] - pontos) / h) ** 2) / (h * np.sqrt(2 * np.pi) * len(pontos))
    _, ax = plt.subplots(figsize=(8, 3.1))
    ax.plot(x, sinos, color=CINZA, lw=1.5)
    ax.plot(x, sinos.sum(axis=1), color=AZUL, lw=3)
    ax.scatter(pontos, [0] * len(pontos), color=TEXTO, s=60, zorder=3, clip_on=False)
    ax.text(4.4, .222, "soma das curvas", color=TEXTO)
    ax.text(9.7, .06, "uma curva por valor", color=TEXTO)
    limpar(ax)
    ax.set_ylim(0, .27)
    ax.set_xticks([])
    salvar("11", "kernel")


def boxplot_anatomia():
    v = np.array([12, 34, 38, 41, 44, 46, 48, 50, 52, 54, 57, 60, 63, 68, 74, 96])
    q1, med, q3 = np.percentile(v, [25, 50, 75])
    dentro = v[(v >= q1 - 1.5 * (q3 - q1)) & (v <= q3 + 1.5 * (q3 - q1))]
    _, ax = plt.subplots(figsize=(10, 3.4))
    ax.scatter(v, [2.35] * len(v), color=CINZA, s=45)
    ax.text(3, 2.35, "valores", va="center", ha="right", color=TEXTO)
    ax.text(3, 1, "boxplot", va="center", ha="right", color=TEXTO)
    ax.boxplot(v, positions=[1], widths=.75, orientation="horizontal", patch_artist=True,
               boxprops={"facecolor": "#cfe2fa", "edgecolor": AZUL, "linewidth": 2},
               medianprops={"color": LARANJA, "linewidth": 3},
               whiskerprops={"color": AZUL, "linewidth": 2},
               capprops={"color": AZUL, "linewidth": 2},
               flierprops={"markerfacecolor": TEXTO, "markeredgecolor": TEXTO, "markersize": 7})
    for x, nome in ((q1, "1º quartil"), (q3, "3º quartil")):
        ax.text(x, .42, nome, ha="center", va="center", color=TEXTO)
    ax.text(med, 1.62, "mediana", ha="center", va="center", color=TEXTO)
    ax.text((dentro.min() + q1) / 2, 1.2, "bigode", ha="center", color=TEXTO)
    ax.text((dentro.max() + q3) / 2, 1.2, "bigode", ha="center", color=TEXTO)
    ax.text(12, 1.25, "fora do\nbigode", ha="center", color=TEXTO)
    ax.text(96, 1.25, "fora do\nbigode", ha="center", color=TEXTO)
    ax.annotate("", (q1, .12), (q3, .12), arrowprops={"arrowstyle": "<->", "color": TEXTO})
    ax.text((q1 + q3) / 2, -.12, "IIQ: metade central dos dados", ha="center", va="center", color=TEXTO)
    ax.set(xlim=(-6, 102), ylim=(-.3, 2.7))
    ax.axis("off")
    salvar("11", "boxplot-anatomia")


# Desvio s em que metade da normal(50, s) cortada em 20 e 80 fica entre 40 e 60.
DESVIO = 15.91


def mesma_caixa():
    """Dois conjuntos com mínimo, quartis e máximo iguais, e formas diferentes."""
    cinco = np.array([20, 40, 50, 60, 80])
    u = np.linspace(0, 1, 250)
    # Um pico: curva normal cortada em 20 e 80, com o desvio que põe os quartis em 40 e 60.
    normal = NormalDist(50, DESVIO)
    baixo, alto = normal.cdf(20), normal.cdf(80)
    um = np.array([normal.inv_cdf(baixo + (alto - baixo) * p) for p in np.linspace(0, 1, 1000)])
    # Dois picos: valores concentrados nos quartis.
    dois = np.concatenate([40 - 20 * u ** 4, 40 + 10 * u ** 4, 60 - 10 * u ** 4, 60 + 20 * u ** 4])
    for conjunto in (um, dois):
        assert np.allclose(np.percentile(conjunto, [0, 25, 50, 75, 100]), cinco, atol=.2)
    _, eixos = plt.subplots(2, 2, figsize=(11, 3.7), sharex=True, height_ratios=[1, 2.6])
    for coluna, (conjunto, titulo) in enumerate(((um, "Um pico"), (dois, "Dois picos"))):
        topo, base = eixos[:, coluna]
        sns.boxplot(x=conjunto, ax=topo, color="#cfe2fa", linecolor=AZUL, width=.6, whis=(0, 100))
        base.hist(conjunto, bins=range(20, 81, 3), color=AZUL, edgecolor="white")
        base.set_ylim(0, 260)
        topo.set_title(titulo, loc="left", weight="bold")
        for ax in (topo, base):
            limpar(ax)
    plt.tight_layout()
    salvar("11", "mesma-caixa")


if __name__ == "__main__":
    plt.rcParams["svg.hashsalt"] = "visualizacao-de-dados"
    for aula in ("10", "11"):
        figuras_dos_slides(aula)
    sns.set_theme(style="whitegrid")
    for figura in (escalas, proporcao, linear_log, polar, histograma_anotado, larguras,
                   kernel, boxplot_anatomia, mesma_caixa):
        figura()
