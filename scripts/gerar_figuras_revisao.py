"""Gera as figuras das questões da aula 22 (revisão para a Prova 1).

São figuras próprias. As de municípios usam os dados do Sul de Minas; as demais
usam valores inventados, e a legenda do slide avisa.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_revisao.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.colors import Normalize, TwoSlopeNorm
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
DESTINO = RAIZ / "aulas" / "aula-22" / "figuras"
AZUL, LARANJA, ROXO, CINZA, TEXTO = "#257de0", "#f47230", "#7b4fb5", "#b5bac1", "#333333"
CRESC, POP = "cresc_pop_2010_2022_pct_aa", "populacao_2022"
plt.rcParams.update({"font.size": 12, "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "svg.hashsalt": "revisao"})

ind = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv", dtype={"cod_ibge": str})
cafe = pd.read_csv(DADOS / "cafe_sul_de_minas_2000_2024.csv")
malha = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))


def salvar(fig, nome):
    destino = DESTINO / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def titulo(ax, texto):
    ax.set_title(texto, loc="left", fontsize=13, weight="bold")


# Questão 5: canais mal distribuídos e uma correção
def eixo_populacao(eixo):
    eixo.set_ticks([15000, 30000, 60000, 120000], ["15 mil", "30 mil", "60 mil", "120 mil"])
    eixo.set_minor_locator(matplotlib.ticker.NullLocator())


def canais():
    micros = ["Passos", "Pouso Alegre", "Varginha"]
    d = ind[ind["microrregiao"].isin(micros) & (ind[POP] > 15000)]
    print("  municípios:", len(d))

    fig, ax = plt.subplots(figsize=(7, 4.6), layout="constrained")
    faixas = pd.cut(d[CRESC], [-1, 0, 0.5, 1, 6],
                    labels=["menos de 0", "0 a 0,5", "0,5 a 1", "mais de 1"])
    cores = dict(zip(faixas.cat.categories, ["#2a9d3f", "#d6452b", AZUL, "#e0b400"]))
    tamanhos = dict(zip(micros, (45, 170, 380)))
    ax.scatter(d["area_km2"], d[POP], c=[cores[f] for f in faixas],
               s=d["microrregiao"].map(tamanhos), alpha=0.8, edgecolor="white")
    ax.set_yscale("log")
    eixo_populacao(ax.yaxis)
    ax.set(xlabel="Área (km²)", ylabel="População, 2022")
    leg = fig.legend(handles=[ax.scatter([], [], color=c, s=60, label=f) for f, c in cores.items()],
                     title="Crescimento\n(% ao ano)", frameon=False,
                     loc="outside right upper", alignment="left")
    fig.add_artist(leg)
    fig.legend(handles=[ax.scatter([], [], color=CINZA, s=t, label=m) for m, t in tamanhos.items()],
               title="Microrregião", frameon=False, loc="outside right lower",
               alignment="left", labelspacing=1.1)
    salvar(fig, "canais-trocados")

    fig, ax = plt.subplots(figsize=(7, 4.6), layout="constrained")
    for m, cor in zip(micros, (ROXO, LARANJA, AZUL)):
        g = d[d["microrregiao"] == m]
        ax.scatter(g[POP], g[CRESC], color=cor, s=70, label=m, edgecolor="white")
    ax.axhline(0, color="#8a8f98", lw=1)
    ax.set_xscale("log")
    eixo_populacao(ax.xaxis)
    ax.set(xlabel="População, 2022", ylabel="Crescimento, 2010–2022 (% ao ano)")
    ext = d[d["municipio"] == "Extrema"].iloc[0]
    ax.annotate("Extrema", (ext[POP], ext[CRESC]), xytext=(9, 0),
                textcoords="offset points", va="center")
    ax.legend(title="Microrregião", frameon=False, loc="upper left", alignment="left")
    salvar(fig, "canais-corrigidos")


# Questão 6: área 4 vezes maior, comprimento 4 vezes maior
def area_e_comprimento():
    fig, ax = plt.subplots(figsize=(5, 3), layout="constrained")
    ax.add_patch(Circle((1, 2), 1, color=AZUL))
    ax.add_patch(Circle((5, 2), 2, color=AZUL))
    for x, t in ((1, "A"), (5, "B")):
        ax.text(x, -0.5, t, ha="center", weight="bold", fontsize=15)
    ax.set(xlim=(-0.3, 7.3), ylim=(-0.9, 4.1), aspect="equal")
    ax.axis("off")
    salvar(fig, "circulos")

    fig, ax = plt.subplots(figsize=(5, 1.7), layout="constrained")
    ax.barh(["A", "B"], [1, 4], color=AZUL, height=0.6)
    ax.invert_yaxis()
    ax.tick_params(length=0)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    salvar(fig, "barras-a-b")


# Questão 7: proximidade forma colunas; cor forma linhas
def agrupamento():
    fig, ax = plt.subplots(figsize=(5.4, 3.3), layout="constrained")
    for i, x in enumerate([0, 0.62, 2.3, 2.92, 4.6, 5.22]):
        for y in range(4):
            ax.add_patch(Circle((x, y * 0.92), 0.25, color=AZUL if y % 2 else LARANJA))
    ax.set(xlim=(-0.5, 5.7), ylim=(-0.4, 3.2), aspect="equal")
    ax.axis("off")
    salvar(fig, "agrupamento")


# Questão 12: que histograma corresponde a que boxplot?
def formas():
    g = np.random.default_rng(22)
    grupos = {
        "A": np.clip(g.normal(50, 9, 600), 0, 100),
        "B": np.clip(g.gamma(1.6, 12, 600), 0, 100),
        "C": np.clip(np.r_[g.normal(25, 6, 300), g.normal(75, 6, 300)], 0, 100),
    }
    fig = plt.figure(figsize=(11, 4.4), layout="constrained")
    grade = fig.add_gridspec(2, 3, height_ratios=[1.25, 1])
    for i, (nome, v) in enumerate(grupos.items()):
        ax = fig.add_subplot(grade[0, i])
        ax.hist(v, bins=range(0, 101, 5), color=AZUL, edgecolor="white")
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        titulo(ax, f"Histograma {nome}")
        print("  ", nome, np.percentile(v, [25, 50, 75]).round(1), "média", v.mean().round(1))
    ax = fig.add_subplot(grade[1, :])
    ordem = ["C", "A", "B"]     # boxplot 1 = C, 2 = A, 3 = B
    ax.boxplot([grupos[n] for n in ordem], orientation="horizontal", widths=0.55,
               patch_artist=True, boxprops={"facecolor": "#cfe1f8", "edgecolor": TEXTO},
               medianprops={"color": LARANJA, "lw": 2.5},
               flierprops={"markersize": 4, "markeredgecolor": "#6b7280"})
    ax.set_yticks([1, 2, 3], ["Boxplot 1", "Boxplot 2", "Boxplot 3"])
    ax.invert_yaxis()
    ax.set_xlim(-2, 102)
    ax.tick_params(axis="y", length=0)
    salvar(fig, "formas")


# Questão 17: barras com eixo truncado e a correção em pontos
def barras():
    nomes = ["Três Pontas", "Machado", "Campos Gerais", "Alfenas", "Varginha"]
    d = cafe[(cafe["ano"] == 2024) & cafe["municipio"].isin(nomes)]
    v = d.set_index("municipio")["rendimento_kg_ha"]
    print("  ", v.to_dict())
    ordem = v.sort_values()

    fig, ax = plt.subplots(figsize=(6, 3.4), layout="constrained")
    alfabetica = v.sort_index(ascending=False)
    ax.barh(alfabetica.index, alfabetica, color=AZUL, height=0.65)
    ax.set_xlim(1300, 1700)
    ax.set_xlabel("Rendimento do café, 2024 (kg/ha)")
    salvar(fig, "barra-truncada")

    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.2), layout="constrained")
    a.barh(ordem.index, ordem, color=AZUL, height=0.65)
    a.set_xlim(0, 1700)
    titulo(a, "Barras: do zero")
    b.hlines(ordem.index, 1300, 1700, color="#e3e6ea", lw=1, zorder=0)
    b.scatter(ordem, ordem.index, color=AZUL, s=80)
    b.set_xlim(1300, 1700)
    titulo(b, "Pontos: o eixo pode começar em 1.300")
    for ax in (a, b):
        ax.set_xlabel("Rendimento do café, 2024 (kg/ha)")
    salvar(fig, "barra-corrigida")


# Questão 18: três eixos paralelos com dados inventados
def paralelas():
    g = np.random.default_rng(7)
    faltas = np.linspace(0.05, 0.95, 16)
    nota = np.clip(1 - faltas + g.normal(0, 0.09, 16), 0, 1)
    altura = g.permutation(np.linspace(0.05, 0.95, 16))
    fig, ax = plt.subplots(figsize=(6.6, 3.7), layout="constrained")
    for linha in zip(faltas, nota, altura):
        ax.plot([0, 1, 2], linha, color=AZUL, lw=1.5, alpha=0.75)
    for x, (nome, topo) in enumerate((("Faltas", "20"), ("Nota", "10"), ("Altura (cm)", "195"))):
        ax.plot([x, x], [0, 1], color=TEXTO, lw=1.6)
        ax.text(x, 1.14, nome, ha="center", weight="bold")
        ax.text(x, 1.04, topo, ha="center", fontsize=10)
        ax.text(x, -0.09, ("0", "0", "150")[x], ha="center", fontsize=10)
    ax.set(xlim=(-0.3, 2.3), ylim=(-0.12, 1.22))
    ax.axis("off")
    print("   r faltas-nota:", np.corrcoef(faltas, nota)[0, 1].round(2),
          " nota-altura:", np.corrcoef(nota, altura)[0, 1].round(2))
    salvar(fig, "paralelas")


# Questão 20: ônibus 1,5 vez maior nos dois lados e barras a partir de 150
def onibus(ax, x, lado, rotulo):
    ax.add_patch(FancyBboxPatch((x, 0.18 * lado), 1.6 * lado, lado, color=AZUL, lw=0,
                                boxstyle=f"round,pad=0,rounding_size={0.12 * lado}"))
    for i in range(4):
        ax.add_patch(Rectangle((x + (0.13 + 0.36 * i) * lado, 0.68 * lado),
                               0.27 * lado, 0.32 * lado, color="white"))
    for i in (0.35, 1.25):
        ax.add_patch(Circle((x + i * lado, 0.18 * lado), 0.17 * lado, color=TEXTO))
    ax.text(x + 0.8 * lado, -0.3, rotulo, ha="center", va="top")


def cartaz():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.6), layout="constrained",
                               width_ratios=[1.35, 1])
    onibus(a, 0, 1, "200 mil")
    onibus(a, 2.1, 1.5, "250 mil")
    a.set(xlim=(-0.1, 4.6), ylim=(-0.75, 2), aspect="equal")
    a.axis("off")
    titulo(a, "Versão X")
    b.bar(["Antes", "Depois"], [200, 250], color=AZUL, width=0.6)
    b.set_ylim(150, 260)
    b.set_yticks([150, 200, 250])
    b.set_ylabel("Mil passageiros")
    titulo(b, "Versão Y")
    salvar(fig, "cartaz")


# Questão 21: gráfico com base truncada, anos desiguais e sem fonte, e a versão refeita
def critica():
    anos, v = [2000, 2010, 2020, 2022, 2024], [400, 430, 460, 490, 520]
    fig, ax = plt.subplots(figsize=(6.4, 4), layout="constrained")
    ax.fill_between(range(5), v, 380, color=LARANJA, alpha=0.75, lw=0)
    ax.plot(range(5), v, color="#b84a10", lw=2.5)
    ax.set_xticks(range(5), anos)
    ax.set(ylim=(380, 530), xlim=(0, 4))
    titulo(ax, "Matrículas disparam em ritmo constante!")
    salvar(fig, "critica")

    fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
    ax.plot(anos, v, color=AZUL, lw=2.5, marker="o", ms=7)
    for x, y in zip(anos, v):
        ax.annotate(str(y), (x, y), xytext=(-6, 6), textcoords="offset points", ha="right")
    ax.set(ylim=(380, 535), xlim=(1997.5, 2025), ylabel="Matrículas na escola (alunos)")
    ax.set_xticks([2000, 2010, 2020, 2024])
    titulo(ax, "Matrículas crescem mais rápido desde 2020")
    ax.text(0, -0.17, "Fonte: secretaria da escola (dados inventados)", transform=ax.transAxes,
            fontsize=10, color="#6b7280")
    salvar(fig, "critica-refeita")


# Questão 22: crescimento da população em arco-íris e em paleta divergente
def mapa(nome, cmap, norma):
    aneis, codigos = [], []
    for f in malha["features"]:
        g = f["geometry"]
        for p in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            aneis.append(p[0])
            codigos.append(f["properties"]["codarea"])
    v = ind.set_index("cod_ibge")[CRESC].reindex(codigos).to_numpy(float)
    fig, ax = plt.subplots(figsize=(6.4, 4.7), layout="constrained")
    c = PolyCollection(aneis, array=v, cmap=cmap, norm=norma,
                       edgecolors="#8a8f98", linewidths=0.35)
    ax.add_collection(c)
    ax.autoscale_view()
    ax.set_aspect(1.08)  # corrige a escala da longitude perto de 22° S
    ax.axis("off")
    fig.colorbar(c, ax=ax, label="Crescimento da população (% ao ano)", extend="max", shrink=0.8)
    salvar(fig, nome)


# Questão 24: curvas de nível de um relevo inventado e duas trilhas
def isolinhas():
    x, y = np.meshgrid(np.linspace(-0.4, 9, 301), np.linspace(0, 6, 181))

    def relevo(x, y):
        # Encosta suave a oeste do pico e íngreme a leste.
        largura = np.where(x < 5.5, 9.0, 1.9)
        return 800 + 420 * np.exp(-((x - 5.5) ** 2) / largura - (y - 3) ** 2 / 3.2)

    fig, ax = plt.subplots(figsize=(7.4, 4.5), layout="constrained")
    niveis = range(850, 1201, 50)
    c = ax.contour(x, y, relevo(x, y), levels=niveis, colors="#9a6b3f", linewidths=1.3)
    ax.clabel(c, levels=[850, 950, 1050, 1150], fontsize=10, fmt="%d m",
              manual=[(3.2, 4.8), (3.7, 4.3), (4.2, 3.9), (4.9, 3.4)])
    for ponta, cor, nome, alinhar in (((1.21, 3.0), AZUL, "Trilha 1", "right"),
                                      ((7.47, 3.0), LARANJA, "Trilha 2", "left")):
        ax.annotate("", (5.5, 3), ponta, arrowprops={"arrowstyle": "-|>", "color": cor, "lw": 2.8})
        recuo = -0.15 if alinhar == "right" else 0.15
        ax.text(ponta[0] + recuo, ponta[1], nome, ha=alinhar, va="center", weight="bold")
        print("  ", nome, "sai de", relevo(*np.array(ponta)).round())
    ax.plot(5.5, 3, marker="^", color=TEXTO, ms=9)
    ax.set(xticks=[], yticks=[], aspect="equal")
    for lado in ax.spines.values():
        lado.set_visible(True)
        lado.set_color(CINZA)
    salvar(fig, "isolinhas")


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    canais()
    area_e_comprimento()
    agrupamento()
    formas()
    barras()
    paralelas()
    cartaz()
    critica()
    mapa("mapa-arco-iris", "jet", Normalize(-2, 2))
    mapa("mapa-divergente", "PuOr", TwoSlopeNorm(0, -2, 2))
    isolinhas()
