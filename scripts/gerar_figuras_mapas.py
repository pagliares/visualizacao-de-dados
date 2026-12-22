"""Gera as figuras próprias da aula 20 (mapas), com os arquivos da pasta dados/.

As ideias são do cap. 15 de C. O. Wilke, *Fundamentals of Data Visualization*, e do
cap. 8 de T. Munzner, *Visualization Analysis and Design*. As figuras são todas
próprias, com dados do Sul de Minas e do Brasil: a licença do Wilke (CC BY-NC-ND)
não permite adaptar as dele.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_mapas.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.colors import BoundaryNorm, LogNorm, Normalize
from matplotlib.patheffects import withStroke

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
AZUL, LARANJA, CINZA, TEXTO = "#257de0", "#f47230", "#dfe3e8", "#333333"
plt.rcParams.update({"font.size": 12, "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "svg.hashsalt": "mapas"})

ind = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv", dtype={"cod_ibge": str})
ind["densidade"] = ind["populacao_2022"] / ind["area_km2"]
ind = ind.set_index("cod_ibge")
ufs = pd.read_csv(DADOS / "indicadores_ufs_2022.csv", dtype={"cod_ibge": str}).set_index("cod_ibge")


def ler_aneis(arquivo, chave):
    """Contornos externos de cada área: uma lista de (código, vértices)."""
    malha = json.loads((DADOS / arquivo).read_text(encoding="utf-8"))
    saida = []
    for f in malha["features"]:
        g = f["geometry"]
        for p in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            saida.append((f["properties"][chave], np.array(p[0])))
    return saida


SUL = ler_aneis("malha_sul_de_minas.geojson", "codarea")
BRASIL = ler_aneis("malha_ufs_brasil.geojson", "codarea")
MUNDO = ler_aneis("paises_110m.geojson", "nome")


def salvar(fig, nome):
    destino = RAIZ / "aulas/aula-20/figuras" / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def titulo(ax, texto):
    ax.set_title(texto, loc="left", fontsize=13, weight="bold")


def desenhar(ax, aneis, valores=None, aspecto=1.08, **estilo):
    # O aspecto corrige a escala da longitude: 1/cos(latitude média).
    opcoes = {"edgecolors": "#8a8f98", "linewidths": 0.35, **estilo}
    c = PolyCollection([a for _, a in aneis], **opcoes)
    if valores is not None:
        c.set_array(valores.loc[[k for k, _ in aneis]].to_numpy(float))
    ax.add_collection(c)
    ax.autoscale_view()
    ax.set_aspect(aspecto)
    ax.axis("off")
    return c


def centro(anel):
    x, y = anel[:-1].T
    x1, y1 = anel[1:].T
    cruz = x * y1 - x1 * y
    return ((x + x1) @ cruz / (3 * cruz.sum()), (y + y1) @ cruz / (3 * cruz.sum()))


def camadas():
    centros = pd.DataFrame({k: centro(a) for k, a in SUL}, index=["x", "y"]).T
    centros["pop"] = ind["populacao_2022"]
    maiores = centros.nlargest(6, "pop")

    def base(ax):
        desenhar(ax, SUL, facecolors="#eef1f5", edgecolors="#b9c0ca")

    def pontos(ax):
        ax.scatter(centros["x"], centros["y"], s=centros["pop"] / 700, color=AZUL, alpha=0.7,
                   linewidths=0)

    def nomes(ax):
        for k, l in maiores.iterrows():
            ax.annotate(ind.loc[k, "municipio"], (l["x"], l["y"]), xytext=(0, 9),
                        textcoords="offset points", ha="center", fontsize=9.5,
                        path_effects=[withStroke(linewidth=2.5, foreground="white")])
        x0, y0 = -44.9, -23.0
        grau = 50 / (111.32 * np.cos(np.radians(22)))   # 50 km em graus de longitude
        ax.plot([x0, x0 + grau], [y0, y0], color=TEXTO, lw=2.5)
        ax.text(x0 + grau / 2, y0 + 0.05, "50 km", ha="center", va="bottom", fontsize=9.5)
        ax.annotate("N", (-44.0, -20.75), (-44.0, -21.2), ha="center", fontsize=11, weight="bold",
                    arrowprops=dict(arrowstyle="-|>", color=TEXTO, lw=1.5))

    fig, eixos = plt.subplots(2, 2, figsize=(11, 7.4), layout="constrained",
                              sharex=True, sharey=True)
    partes = [("1. Limites dos municípios", [base]), ("2. Cidades: tamanho = população", [pontos]),
              ("3. Nomes, escala e norte", [nomes]), ("As três camadas juntas", [base, pontos, nomes])]
    for ax, (t, funcoes) in zip(eixos.flat, partes):
        for f in funcoes:
            f(ax)
        ax.set_aspect(1.08)
        ax.axis("off")
        titulo(ax, t)
    salvar(fig, "camadas")


def mercator(lon, lat):
    return np.radians(lon), np.log(np.tan(np.pi / 4 + np.radians(lat) / 2))


def equal_earth(lon, lat):
    """Projeção Equal Earth (Šavrič, Patterson e Jenny, 2018), que preserva áreas."""
    a1, a2, a3, a4 = 1.340264, -0.081106, 0.000893, 0.003796
    t = np.arcsin(np.sqrt(3) / 2 * np.sin(np.radians(lat)))
    x = (2 * np.sqrt(3) * np.radians(lon) * np.cos(t)
         / (3 * (9 * a4 * t**8 + 7 * a3 * t**6 + 3 * a2 * t**2 + a1)))
    return x, a4 * t**9 + a3 * t**7 + a2 * t**3 + a1 * t


def sem_salto(anel):
    """Une o contorno que cruza o meridiano de 180° (Rússia, Fiji)."""
    lon = np.degrees(np.unwrap(np.radians(anel[:, 0])))
    return lon - 360 * round(lon.mean() / 360), anel[:, 1]


def area(anel):
    x, y = anel.T
    return abs(x[:-1] @ y[1:] - x[1:] @ y[:-1]) / 2


def projecoes():
    fig, eixos = plt.subplots(1, 2, figsize=(12.5, 5), layout="constrained")
    foco = {"Brazil": AZUL, "Greenland": LARANJA}
    for ax, f, t in ((eixos[0], mercator, "Mercator: preserva ângulos"),
                     (eixos[1], equal_earth, "Equal Earth: preserva áreas")):
        for lon in range(-180, 181, 30):
            la = np.linspace(-58, 83, 60)
            ax.plot(*f(np.full(60, lon), la), color="#e3e7ec", lw=0.7, zorder=0)
        for lat in range(-30, 90, 30):
            lo = np.linspace(-180, 180, 60)
            ax.plot(*f(lo, np.full(60, lat)), color="#e3e7ec", lw=0.7, zorder=0)
        paises = [(n, np.column_stack(f(*sem_salto(a)))) for n, a in MUNDO if n != "Antarctica"]
        desenhar(ax, paises, aspecto=1, linewidths=0.25,
                 facecolors=[foco.get(n, "#cdd3da") for n, _ in paises], edgecolors="white")
        for texto, lon, lat, cor in (("Brasil", -53, -9, "white"),
                                     ("Groenlândia", -18 if f is mercator else -15, 73, "#b84a10")):
            x, y = f(np.array(lon), np.array(lat))
            ax.text(x, y, texto, ha="center" if texto == "Brasil" else "left", va="center",
                    fontsize=10, weight="bold", color=cor)
        tamanho = {k: sum(area(a) for n, a in paises if n == k) for k in foco}
        print(f"  {t}: Brasil / Groenlândia = {tamanho['Brazil'] / tamanho['Greenland']:.2f}")
        titulo(ax, t)
    salvar(fig, "projecoes")


def total_ou_densidade():
    fig, eixos = plt.subplots(1, 2, figsize=(12, 4.8), layout="constrained")
    for ax, coluna, t, rotulo in (
            (eixos[0], "populacao_2022", "Total: quantas pessoas", "Habitantes, 2022"),
            (eixos[1], "densidade", "Densidade: pessoas por km²", "Habitantes por km², 2022")):
        v = ind[coluna]
        c = desenhar(ax, SUL, v, cmap="Blues", norm=LogNorm(v.min() * 0.7, v.max()))
        barra = fig.colorbar(c, ax=ax, label=rotulo, shrink=0.8)
        barra.ax.set_ylim(v.min(), v.max())
        marcas = [2000, 10000, 50000, 150000] if coluna == "populacao_2022" else [10, 30, 100, 300, 700]
        barra.set_ticks(marcas, labels=[f"{m:,}".replace(",", ".") for m in marcas])
        barra.ax.minorticks_off()
        titulo(ax, t)
        for nome, desvio in (("Delfinópolis", (30, 22)), ("São Lourenço", (52, -52))):
            k = ind.index[ind["municipio"] == nome][0]
            ax.annotate(nome, centro(next(a for c_, a in SUL if c_ == k)), xytext=desvio,
                        textcoords="offset points", ha="center", weight="bold", fontsize=11,
                        color="#b84a10", arrowprops=dict(arrowstyle="-", color="#b84a10", lw=1.3))
    posto = ind[["populacao_2022", "densidade"]].rank(ascending=False)
    for nome in ("Delfinópolis", "São Lourenço"):
        k = ind.index[ind["municipio"] == nome][0]
        print("  ", nome, ind.loc[k, ["populacao_2022", "area_km2", "densidade"]].to_dict(),
              posto.loc[k].to_dict())
    salvar(fig, "total-ou-densidade")


def continua_ou_faixas():
    v = ind["pib_per_capita_2022_reais"] / 1000
    limites = [10, 20, 30, 40, 60, 330]
    fig, eixos = plt.subplots(1, 2, figsize=(12, 4.8), layout="constrained")
    for ax, t, norma in ((eixos[0], "Contínua", Normalize(10, 80)),
                         (eixos[1], "Cinco faixas", BoundaryNorm(limites, 256))):
        c = desenhar(ax, SUL, v, cmap="YlGnBu", norm=norma)
        barra = fig.colorbar(c, ax=ax, label="PIB por habitante, 2022 (mil R$)", shrink=0.8,
                             extend="max" if t == "Contínua" else "neither",
                             spacing="uniform")
        if t != "Contínua":
            barra.set_ticks(limites, labels=["10", "20", "30", "40", "60", "330"])
        titulo(ax, t)
    print("  municípios por faixa:", pd.cut(v, limites).value_counts().sort_index().to_dict())
    salvar(fig, "continua-ou-faixas")


# Posição de cada estado na grade: (coluna, linha), arranjo próprio.
GRADE = {"RR": (1, 0), "AP": (3, 0),
         "AM": (1, 1), "PA": (2, 1), "MA": (3, 1), "CE": (4, 1), "RN": (5, 1),
         "AC": (0, 2), "RO": (1, 2), "TO": (2, 2), "PI": (3, 2), "PE": (4, 2), "PB": (5, 2),
         "MT": (1, 3), "GO": (2, 3), "BA": (3, 3), "SE": (4, 3), "AL": (5, 3),
         "MS": (1, 4), "DF": (2, 4), "MG": (3, 4), "ES": (4, 4),
         "PR": (1, 5), "SP": (2, 5), "RJ": (3, 5), "SC": (1, 6), "RS": (1, 7)}


def cartograma():
    limites = [20, 30, 40, 50, 70, 120]
    norma, cmap = BoundaryNorm(limites, 256), plt.get_cmap("YlGnBu")
    v = ufs["pib_per_capita_2022_reais"] / 1000
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 5.4), layout="constrained")
    c = desenhar(a, BRASIL, v, aspecto=1.03, cmap=cmap, norm=norma, edgecolors="white")
    titulo(a, "Coroplético")
    for codigo, l in ufs.iterrows():
        x, y = GRADE[l["uf"]]
        cor = cmap(norma(v[codigo]))
        b.add_patch(plt.Rectangle((x, -y), 0.94, 0.94, color=cor))
        b.text(x + 0.47, -y + 0.47, l["uf"], ha="center", va="center", weight="bold",
               color="white" if np.dot(cor[:3], (0.3, 0.59, 0.11)) < 0.55 else TEXTO)
    b.set(xlim=(-0.1, 6), ylim=(-7.1, 1.1), aspect="equal")
    b.axis("off")
    titulo(b, "Cartograma em quadrados")
    fig.colorbar(c, ax=(a, b), label="PIB por habitante, 2022 (mil R$)", shrink=0.75)
    norte = ufs["uf"].isin(["AM", "PA", "MT"])
    print("  AM, PA e MT:", (ufs.loc[norte, ["area_km2", "populacao_2022"]].sum()
                            / ufs[["area_km2", "populacao_2022"]].sum()).round(3).to_dict())
    salvar(fig, "cartograma-ufs")


if __name__ == "__main__":
    camadas()
    projecoes()
    total_ou_densidade()
    continua_ou_faixas()
    cartograma()
