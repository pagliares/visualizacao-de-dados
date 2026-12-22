"""Gera as figuras das aulas 18 e 19 (cor) a partir dos dados do Sul de Minas.

As ideias são do cap. 4 de C. O. Wilke, *Fundamentals of Data Visualization*, e do
cap. 10 de T. Munzner, *Visualization Analysis and Design*. As figuras são todas
próprias, com outros dados e outros gráficos, porque a licença do Wilke
(CC BY-NC-ND) não permite adaptar as dele.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_cor.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.colors import BoundaryNorm, Normalize, TwoSlopeNorm

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
AZUL, LARANJA, ROXO, CINZA, TEXTO = "#257de0", "#f47230", "#7b4fb5", "#b5bac1", "#333333"
CRESC, POP, CAFE = ("cresc_pop_2010_2022_pct_aa", "populacao_2022",
                    "valor_producao_cafe_2024_mil_reais")
MICROS = ["Passos", "Pouso Alegre", "Varginha"]
plt.rcParams.update({"font.size": 12, "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "svg.hashsalt": "cor"})

ind = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv", dtype={"cod_ibge": str})
malha = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))


def salvar(fig, aula, nome):
    destino = RAIZ / "aulas" / f"aula-{aula}" / "figuras" / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def titulo(ax, texto):
    ax.set_title(texto, loc="left", fontsize=13, weight="bold")


def eixos_dispersao(ax):
    ax.set_xscale("log")
    ax.set_xticks([3000, 10000, 30000, 100000], ["3 mil", "10 mil", "30 mil", "100 mil"])
    ax.minorticks_off()
    ax.set_xlabel("População, 2022")


def tres_usos():
    d = ind[ind["microrregiao"].isin(MICROS)]
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(12.5, 4.1), sharey=True, layout="constrained")
    for m, cor in zip(MICROS, (ROXO, LARANJA, AZUL)):
        g = d[d["microrregiao"] == m]
        a.scatter(g[POP], g[CRESC], color=cor, s=48, label=m)
    a.legend(frameon=False, loc="upper left", fontsize=10,
             labelspacing=0.15, handletextpad=0.2, borderpad=0)
    p = b.scatter(d[POP], d[CRESC], c=d["area_km2"], cmap="Blues", vmin=-200, s=48)
    # A barra começa no menor valor real: o recuo do vmin só evita pontos brancos.
    barra = fig.colorbar(p, ax=b, label="Área (km²)")
    barra.ax.set_ylim(d["area_km2"].min(), d["area_km2"].max())
    extrema = d["municipio"] == "Extrema"
    c.scatter(d.loc[~extrema, POP], d.loc[~extrema, CRESC], color=CINZA, s=48)
    c.scatter(d.loc[extrema, POP], d.loc[extrema, CRESC], color=LARANJA, s=70)
    c.annotate("Extrema", (d.loc[extrema, POP].iloc[0], d.loc[extrema, CRESC].iloc[0]),
               xytext=(-9, 0), textcoords="offset points", ha="right", va="center",
               color="#b84a10", weight="bold")
    for ax, t in ((a, "Distinguir grupos"), (b, "Representar valores"), (c, "Destacar")):
        eixos_dispersao(ax)
        titulo(ax, t)
    a.set_ylabel("Crescimento, 2010–2022 (% ao ano)")
    salvar(fig, "18", "tres-usos-da-cor")


def categorica():
    d = ind[ind["microrregiao"].isin(MICROS)]
    paletas = {"Uma cor grita": ("#c9d3dc", "#e3001b", "#d5cfc0"),
               "As cores sugerem ordem": ("#bdd7ee", "#5b9bd5", "#1f4e79"),
               "Distintas e equivalentes": (ROXO, LARANJA, AZUL)}
    fig, eixos = plt.subplots(1, 3, figsize=(12.5, 4), sharey=True, layout="constrained")
    for ax, (t, cores) in zip(eixos, paletas.items()):
        for m, cor in zip(MICROS, cores):
            g = d[d["microrregiao"] == m]
            ax.scatter(g[POP], g[CRESC], color=cor, s=48, label=m)
        eixos_dispersao(ax)
        ax.legend(frameon=False, loc="upper left", fontsize=10, labelspacing=0.15,
                  handletextpad=0.2, borderpad=0)
        titulo(ax, t)
    eixos[0].set_ylabel("Crescimento, 2010–2022 (% ao ano)")
    salvar(fig, "18", "paleta-categorica")


def cinza_equivalente(rgb):
    """Cinza com a mesma luminância relativa (WCAG) da cor."""
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    y = lin @ np.array([0.2126, 0.7152, 0.0722])
    g = np.where(y <= 0.0031308, 12.92 * y, 1.055 * y ** (1 / 2.4) - 0.055)
    return np.repeat(g[..., None], 3, axis=-1)


def rampas():
    grupos = {"Sequenciais": [("Blues", "um matiz"), ("YlOrBr", "vários matizes"),
                              ("viridis", "vários matizes")],
              "Divergentes": [("RdBu", "vermelho e azul"), ("PuOr", "laranja e roxo"),
                              ("BrBG", "marrom e verde-azulado")]}
    fig, eixos = plt.subplots(3, 2, figsize=(12, 4.6), layout="constrained")
    for j, (grupo, mapas) in enumerate(grupos.items()):
        for i, (nome, nota) in enumerate(mapas):
            ax = eixos[i, j]
            cores = plt.get_cmap(nome)(np.linspace(0, 1, 256))[:, :3]
            faixa = np.concatenate([np.repeat(cores[None], 7, 0),
                                    np.repeat(cinza_equivalente(cores)[None], 3, 0)])
            ax.imshow(faixa, aspect="auto", interpolation="nearest")
            ax.axis("off")
            ax.set_title(f"{nome} · {nota}", loc="left", fontsize=12)
        eixos[0, j].text(0, 1.42, grupo, transform=eixos[0, j].transAxes, fontsize=14,
                         weight="bold")
    salvar(fig, "18", "rampas-de-cor")


def mapa(ax, valores, **estilo):
    """Desenha os 146 municípios; os sem dado ficam em cinza."""
    aneis, codigos = [], []
    for f in malha["features"]:
        g = f["geometry"]
        for p in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            aneis.append(p[0])
            codigos.append(f["properties"]["codarea"])
    v = np.ma.masked_invalid(valores.reindex(codigos).to_numpy(float))
    c = PolyCollection(aneis, array=v, edgecolors="#8a8f98", linewidths=0.35, **estilo)
    ax.add_collection(c)
    ax.autoscale_view()
    ax.set_aspect(1.08)  # corrige a escala da longitude perto de 22° S
    ax.axis("off")
    return c


def mapa_sequencial():
    cafe = ind.set_index("cod_ibge")[CAFE] / 1000
    limites = [0, 25, 50, 100, 200, 400, 800]
    cmap = plt.get_cmap("YlOrBr").copy()
    cmap.set_bad("#d3d6da")
    fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
    c = mapa(ax, cafe, cmap=cmap, norm=BoundaryNorm(limites, 256))
    fig.colorbar(c, ax=ax, label="Valor da produção de café, 2024 (milhões de R$)", shrink=0.85)
    ax.scatter([], [], marker="s", s=110, color="#d3d6da", label="sem dado")
    ax.legend(frameon=False, loc="lower right")
    print("  café:", cafe.describe().round(1).to_dict(), "sem dado:", cafe.isna().sum())
    print(ind.nlargest(3, CAFE)[["municipio", CAFE]].to_string())
    salvar(fig, "18", "mapa-sequencial")


def mapa_divergente():
    g = ind.set_index("cod_ibge")[CRESC]
    fig, eixos = plt.subplots(1, 2, figsize=(12, 4.7), layout="constrained")
    for ax, t, cmap, norma in (
            (eixos[0], "Sequencial: onde está o zero?", "Blues", Normalize(-2, 2)),
            (eixos[1], "Divergente: o zero é o centro", "PuOr", TwoSlopeNorm(0, -2, 2))):
        c = mapa(ax, g, cmap=cmap, norm=norma)
        titulo(ax, t)
        fig.colorbar(c, ax=ax, label="Crescimento da população (% ao ano)", extend="max",
                     shrink=0.8)
    print("  encolheram:", (g < 0).sum(), " acima de 2:", (g > 2).sum())
    salvar(fig, "18", "mapa-divergente")


def destaque():
    d = ind[ind[POP] > 30000].sort_values(CRESC)
    micros = sorted(d["microrregiao"].unique())
    por_micro = dict(zip(micros, plt.get_cmap("tab10").colors))
    foco = {"Machado": LARANJA, "Alfenas": AZUL}
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2), layout="constrained")
    a.barh(d["municipio"], d[CRESC], color=d["microrregiao"].map(por_micro))
    b.barh(d["municipio"], d[CRESC], color=[foco.get(m, "#cfd3d8") for m in d["municipio"]])
    for rotulo in b.get_yticklabels():
        if rotulo.get_text() in foco:
            rotulo.set(weight="bold")
    for ax, t in ((a, "Uma cor por microrregião"), (b, "Cor só no que importa")):
        titulo(ax, t)
        ax.set_xlabel("Crescimento da população, 2010–2022 (% ao ano)")
        ax.axvline(0, color=TEXTO, linewidth=0.8)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    print("  municípios:", len(d), " microrregiões:", len(micros))
    salvar(fig, "19", "cor-de-destaque")


def luminancia(cor):
    """Luminância relativa (WCAG) de uma cor."""
    rgb = np.array(matplotlib.colors.to_rgb(cor))
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return float(lin @ np.array([0.2126, 0.7152, 0.0722]))


def contraste(a, b):
    claro, escuro = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


def contraste_texto():
    pares = [("#e4572e", "#2f8f4e", "só o matiz muda"),
             ("#ffffff", "#f2d13c", "claro sobre claro"),
             ("#ffffff", "#1c3f72", "claro sobre escuro")]
    fig, eixos = plt.subplots(3, 1, figsize=(5.4, 5), layout="constrained")
    for ax, (letra, fundo, nota) in zip(eixos, pares):
        ax.set_facecolor(fundo)
        ax.set(xticks=[], yticks=[])
        for lado in ax.spines.values():
            lado.set_visible(False)
        ax.text(0.5, 0.5, "Varginha 136.467", color=letra, fontsize=21, ha="center",
                va="center", transform=ax.transAxes)
        razao = f"{contraste(letra, fundo):.1f}".replace(".", ",")
        ax.set_title(f"{razao}:1 · {nota}", loc="left", fontsize=12)
    salvar(fig, "18", "contraste-de-luminancia")


def arco_iris():
    """Relevo inventado: a mesma superfície suave com e sem arco-íris."""
    x, y = np.meshgrid(np.linspace(-3, 3, 260), np.linspace(-2, 2, 175))
    z = (np.exp(-((x + 1) ** 2 + y ** 2)) + 0.8 * np.exp(-((x - 1.3) ** 2 + (y - 0.5) ** 2) / 0.7)
         + 0.03 * np.sin(9 * x) * np.cos(9 * y))
    z = (z - z.min()) / (z.max() - z.min())
    fig, eixos = plt.subplots(2, 2, figsize=(11.5, 4.9), layout="constrained",
                              height_ratios=[5, 1])
    for j, (nome, t) in enumerate((("jet", "Arco-íris"), ("viridis", "Luminância crescente"))):
        ax = eixos[0, j]
        ax.imshow(z, cmap=nome, aspect="auto", rasterized=True)
        ax.axis("off")
        titulo(ax, t)
        cores = plt.get_cmap(nome)(np.linspace(0, 1, 256))[:, :3]
        faixa = np.concatenate([np.repeat(cores[None], 6, 0),
                                np.repeat(cinza_equivalente(cores)[None], 6, 0)])
        eixos[1, j].imshow(faixa, aspect="auto", interpolation="nearest")
        eixos[1, j].axis("off")
    salvar(fig, "18", "arco-iris")


if __name__ == "__main__":
    contraste_texto()
    arco_iris()
    tres_usos()
    categorica()
    rampas()
    mapa_sequencial()
    mapa_divergente()
    destaque()
