"""Gera as figuras próprias sobre redução de dados, com os CSV da pasta dados/.

1. aulas/aula-28/figuras/filtro-com-pista.svg: controle deslizante com histograma
   (ideia dos widgets com pista, §13.3.1 da Munzner).
2. aulas/aula-28/figuras/dispersao-agregada.svg: pontos sobrepostos e contagem
   por célula (ideia da dispersão contínua, §13.4.1).
3. aulas/aula-20/figuras/agregacao-espacial.svg: o mesmo indicador por município
   e por microrregião (ideia da §13.4.2).

Uso: python3 scripts/gerar_figuras_reducao.py  (requer pandas e matplotlib)
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.collections import PolyCollection

RAIZ = Path(__file__).resolve().parent.parent
DADOS, AULAS = RAIZ / "dados", RAIZ / "aulas"
AZUL, LARANJA, CINZA, TEXTO = "#257de0", "#f47230", "#c9ced6", "#333333"
plt.rcParams.update({
    "font.size": 13, "text.color": TEXTO, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.edgecolor": "#999999",
    "axes.spines.top": False, "axes.spines.right": False,
    "svg.hashsalt": "reducao",
})


def salvar(fig, caminho, **opcoes):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(caminho, bbox_inches="tight", metadata={"Date": None}, **opcoes)
    plt.close(fig)
    print(caminho.relative_to(RAIZ))


def filtro_com_pista():
    idades = pd.read_csv(DADOS / "obitos_sul_de_minas_2020.csv")["idade_anos"].dropna()
    inicio, fim, passo = 60, 80, 5
    contagem = pd.cut(idades, range(0, 111, passo), right=False).value_counts().sort_index()
    esquerdas = [faixa.left for faixa in contagem.index]
    fig, eixos = plt.subplots(2, 1, figsize=(6, 4.6), height_ratios=[1, 4.2],
                              gridspec_kw={"hspace": 0.75})

    def controle(ax):
        ax.plot([0, 110], [0, 0], color=CINZA, lw=5, solid_capstyle="round")
        ax.plot([inicio, fim], [0, 0], color=AZUL, lw=5)
        ax.plot([inicio, fim], [0, 0], "o", color="white", mec=AZUL, mew=2.5, ms=13,
                clip_on=False, zorder=3)
        ax.set_xlim(-3, 113)
        ax.set_yticks([])
        ax.set_xticks(range(0, 111, 20))
        for lado in ("left", "bottom"):
            ax.spines[lado].set_visible(False)
        ax.tick_params(length=0)

    controle(eixos[0])
    eixos[0].set_ylim(-1, 1)
    eixos[0].set_title("Controle comum", loc="left", fontsize=13, weight="bold")
    controle(eixos[1])
    cores = [AZUL if inicio <= e < fim else CINZA for e in esquerdas]
    base = contagem.max() * 0.09
    eixos[1].bar(esquerdas, contagem, bottom=base, width=passo * 0.9, align="edge", color=cores)
    eixos[1].set_ylim(-base, contagem.max() + base)
    eixos[1].set_title("Controle com pista", loc="left", fontsize=13, weight="bold")
    eixos[1].set_xlabel("Idade ao morrer (anos)")
    salvar(fig, AULAS / "aula-28/figuras/filtro-com-pista.svg")
    dentro = idades.between(inicio, fim, inclusive="left")
    print(f"  {len(idades)} óbitos com idade; {dentro.sum()} de {inicio} a {fim - 1} anos")


def dispersao_agregada():
    d = pd.read_csv(DADOS / "despesas_funcao_sul_de_minas_2015_2024.csv")
    d = d[(d["populacao"] > 0) & (d["despesa_empenhada_reais"] > 0)]
    x, y = d["populacao"], d["despesa_empenhada_reais"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.1), sharex=True, sharey=True,
                               layout="constrained")
    a.scatter(x, y, s=14, color=AZUL, rasterized=True)
    a.set_title(f"Um ponto por linha ({len(d):,} pontos)".replace(",", "."),
                loc="left", fontsize=13, weight="bold")
    h = b.hexbin(x, y, xscale="log", yscale="log", gridsize=34, cmap="Blues", mincnt=1,
                 linewidths=0.2)
    b.set_title("Contagem por célula", loc="left", fontsize=13, weight="bold")
    fig.colorbar(h, ax=b, label="Linhas da tabela na célula")
    a.set(xscale="log", yscale="log", ylabel="Despesa empenhada (R$)")
    for ax in (a, b):
        ax.set_xlabel("População do município")
    salvar(fig, AULAS / "aula-28/figuras/dispersao-agregada.svg", dpi=200)
    print(f"  {len(d)} linhas; {(h.get_array() > 0).sum()} células; máx. {h.get_array().max():.0f}")


def agregacao_espacial():
    ind = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv", dtype={"cod_ibge": str})
    grupos = ind.groupby("microrregiao")[["pib_2022_mil_reais", "populacao_2022"]].sum()
    grupos["micro"] = grupos["pib_2022_mil_reais"] / grupos["populacao_2022"]
    ind["municipal"] = ind["pib_2022_mil_reais"] / ind["populacao_2022"]
    ind = ind.join(grupos["micro"], on="microrregiao").set_index("cod_ibge")
    malha = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))
    aneis, codigos = [], []
    for f in malha["features"]:
        g = f["geometry"]
        partes = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for p in partes:
            aneis.append(p[0])
            codigos.append(f["properties"]["codarea"])
    fig, eixos = plt.subplots(1, 2, figsize=(11, 4.7), layout="constrained")
    titulos = {"municipal": f"Por município ({len(ind)} áreas)",
               "micro": f"Por microrregião ({len(grupos)} áreas)"}
    for ax, (coluna, titulo) in zip(eixos, titulos.items()):
        valores = ind.loc[codigos, coluna]
        c = PolyCollection(aneis, array=valores.to_numpy(), cmap="Blues",
                           edgecolors="white" if coluna == "municipal" else "face",
                           linewidths=0.4)
        c.set_clim(10, 80)
        ax.add_collection(c)
        ax.autoscale_view()
        ax.set_aspect(1.08)  # corrige a escala da longitude perto de 22° S
        ax.axis("off")
        ax.set_title(titulo, loc="left", fontsize=13, weight="bold")
    fig.colorbar(c, ax=eixos, label="PIB por habitante, 2022 (mil R$)", extend="both",
                 shrink=0.8)
    salvar(fig, AULAS / "aula-20/figuras/agregacao-espacial.svg")
    print(ind["municipal"].describe().round(1).to_dict())
    print(ind.nlargest(3, "municipal")[["municipio", "microrregiao", "municipal", "micro"]])
    print(grupos["micro"].round(1).sort_values().to_dict())


filtro_com_pista()
dispersao_agregada()
agregacao_espacial()
