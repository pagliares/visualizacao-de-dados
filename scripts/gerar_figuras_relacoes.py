"""Gera as figuras próprias das aulas 12 (EDA II) e 13 (EDA III), em SVG.

As ideias das figuras da aula 12 vêm dos caps. 12, 13, 14 e 18 de C. O. Wilke,
*Fundamentals of Data Visualization*. A licença do livro (CC BY-NC-ND) não permite
adaptar as figuras, então os gráficos são refeitos com outros dados:

- dados do Sul de Minas, em dados/ (IBGE, Tesouro Nacional/SICONFI e SIM);
- gapminder, que vem com o Plotly;
- pinguins de Palmer (CC0), baixados pelo seaborn (precisa de internet).

Os gráficos cujo código aparece no slide usam a paleta padrão do seaborn, para o
aluno obter o mesmo resultado. As figuras didáticas usam azul e laranja fixos.

Uso: python3 scripts/gerar_figuras_relacoes.py
Precisa de requirements.txt e de statsmodels (curva LOWESS).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, CINZA, APOIO = "#257de0", "#f47230", "#b5bac1", "#666666"

sns.set_theme(style="whitegrid", font_scale=1.15)
plt.rcParams.update({"svg.hashsalt": "aulas-12-13", "axes.titlesize": 14,
                     "axes.titleweight": "bold", "axes.titlelocation": "left"})


# ---------- apoio ----------

def virgula(valor, casas=0):
    """Número no formato brasileiro: 1.234,5."""
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def eixo_br(eixo, casas=0):
    eixo.set_major_formatter(FuncFormatter(lambda v, _: virgula(v, casas).replace("-", "−")))


def salvar(fig, aula, nome):
    destino = RAIZ / "aulas" / f"aula-{aula}" / "figuras" / f"{nome}.svg"
    destino.parent.mkdir(exist_ok=True)
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def ler(nome):
    return pd.read_csv(RAIZ / "dados" / nome)


cafe = ler("cafe_sul_de_minas_2000_2024.csv")
obitos = ler("obitos_sul_de_minas_2020.csv")
indicadores = ler("indicadores_sul_de_minas.csv")
despesas = ler("despesas_funcao_sul_de_minas_2023.csv")
despesas_anos = ler("despesas_funcao_sul_de_minas_2015_2024.csv")
pinguins = sns.load_dataset("penguins")
mundo = px.data.gapminder().query("year == 2007")
FUNCOES = list(despesas.columns[4:])


# ---------- aula 12 ----------

def dispersao():
    fig, ax = plt.subplots(figsize=(6, 4.6))
    sns.scatterplot(data=cafe.query("ano == 2020"), x="area_colhida_ha", y="quantidade_t", ax=ax)
    salvar(fig, "12", "dispersao")

    fig, ax = plt.subplots(figsize=(6, 4.6))
    dois = cafe[cafe["ano"].isin([2020, 2021])]
    sns.scatterplot(data=dois, x="area_colhida_ha", y="quantidade_t", hue="ano",
                    palette="deep", ax=ax)
    salvar(fig, "12", "dispersao-cor")


def bolhas_e_matriz():
    fig, ax = plt.subplots(figsize=(5.6, 4.6))
    sns.scatterplot(data=pinguins, x="flipper_length_mm", y="body_mass_g",
                    size="bill_length_mm", sizes=(10, 200), alpha=0.5, ax=ax)
    salvar(fig, "12", "bolhas")

    grade = sns.pairplot(pinguins, corner=True, height=1.6, aspect=1.25,
                         plot_kws={"s": 14, "alpha": 0.6})
    for ax in grade.axes.flat:
        if ax is not None:
            ax.tick_params(labelsize=9)
            ax.xaxis.label.set_size(10)
            ax.yaxis.label.set_size(10)
    salvar(grade.figure, "12", "matriz-de-dispersao")


def sobreposicao():
    vga = obitos.query("municipio_residencia == 'Varginha'")
    x = vga["mes"].to_numpy()
    tremor = np.random.default_rng(12).uniform(-0.3, 0.3, len(vga))
    fig, eixos = plt.subplots(1, 3, figsize=(13, 4.2), sharey=True)
    casos = [("Pontos opacos", x, 1), ("Com transparência", x, 0.25),
             ("Transparência e deslocamento", x + tremor, 0.25)]
    for ax, (titulo, xs, alfa) in zip(eixos, casos):
        ax.scatter(xs, vga["idade_anos"], s=26, color=AZUL, alpha=alfa, linewidth=0)
        ax.set(title=titulo, xlabel="Mês do óbito", xticks=range(1, 13))
        ax.grid(axis="x", visible=False)
    eixos[0].set_ylabel("Idade (anos)")
    fig.tight_layout()
    salvar(fig, "12", "sobreposicao")

    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    sns.histplot(data=obitos, x="mes", y="idade_anos", discrete=(True, False),
                 binwidth=(None, 5), cbar=True, ax=ax)
    salvar(fig, "12", "histograma-2d")


def exemplos_de_r():
    """Pontos simulados com r exato: z é ortogonal a x por construção."""
    rng = np.random.default_rng(4)
    x = rng.normal(size=60)
    x = (x - x.mean()) / x.std()
    z = rng.normal(size=60)
    z -= z.mean()
    z -= (z @ x) / (x @ x) * x
    z /= z.std()
    fig, eixos = plt.subplots(2, 3, figsize=(7.4, 5), sharex=True, sharey=True)
    for ax, r in zip(eixos.flat, [0.2, 0.6, 0.9, -0.2, -0.6, -0.9]):
        ax.scatter(x, r * x + np.sqrt(1 - r * r) * z, s=18, color=AZUL if r > 0 else LARANJA)
        ax.set_title("r = " + virgula(r, 1).replace("-", "−"), loc="center")
        ax.set(xticklabels=[], yticklabels=[])
    fig.tight_layout()
    salvar(fig, "12", "exemplos-de-r")


def efeito_de_extrema():
    x, y = "pib_per_capita_2022_reais", "cresc_pop_2010_2022_pct_aa"
    fora = indicadores["municipio"] == "Extrema"
    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 4.2))
    for ax, d, titulo in [(eixos[0], indicadores, "146 municípios"),
                          (eixos[1], indicadores[~fora], "Sem Extrema")]:
        ax.scatter(d[x] / 1000, d[y], s=26, color=AZUL, alpha=0.6, linewidth=0)
        ax.set(title=f"{titulo}: r = {virgula(d[x].corr(d[y]), 2)}",
               xlabel="PIB per capita, 2022 (mil R$)")
        eixo_br(ax.yaxis, 1)
    ext = indicadores[fora].iloc[0]
    eixos[0].scatter(ext[x] / 1000, ext[y], s=60, color=LARANJA)
    eixos[0].annotate("Extrema", (ext[x] / 1000, ext[y]), xytext=(-10, -4),
                      textcoords="offset points", ha="right", va="center")
    eixos[0].set_ylabel("Crescimento da população,\n2010–2022 (% ao ano)")
    fig.tight_layout()
    salvar(fig, "12", "r-e-um-ponto")


def correlograma():
    base = despesas[despesas["municipio"] != "Varginha"]
    funcoes = ["Saúde", "Educação", "Administração", "Urbanismo", "Transporte",
               "Cultura", "Agricultura"]
    por_hab = base[funcoes].div(base["populacao"], axis=0)
    por_hab["População"] = base["populacao"]
    r = por_hab.corr()
    fig, ax = plt.subplots(figsize=(7, 5.4))
    sns.heatmap(r, mask=np.triu(np.ones_like(r, dtype=bool)), vmin=-1, vmax=1,
                cmap="RdBu", annot=r.map(lambda v: virgula(v, 1).replace("-", "−")),
                fmt="", linewidths=2, ax=ax)
    ax.grid(False)
    # A diagonal vazia deixa sobrar a primeira linha e a última coluna.
    ax.set_xlim(0, len(r) - 1)
    ax.set_ylim(len(r), 1)
    salvar(fig, "12", "correlograma")


def causa():
    d = despesas[despesas["municipio"] != "Varginha"].merge(
        obitos.groupby("cod_ibge_residencia").size().rename("obitos"),
        left_on="cod_ibge", right_index=True)
    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 4.2))
    a, b = d["Educação"] / 1e6, d["obitos"]
    eixos[0].scatter(a, b, s=26, color=AZUL, alpha=0.6, linewidth=0)
    eixos[0].set(title=f"Totais: r = {virgula(a.corr(b), 2)}",
                 xlabel="Despesa com educação (milhões de R$)", ylabel="Óbitos no ano")
    a, b = d["Educação"] / d["populacao"], d["obitos"] / d["populacao"] * 1000
    eixos[1].scatter(a, b, s=26, color=AZUL, alpha=0.6, linewidth=0)
    eixos[1].set(title=f"Por habitante: r = {virgula(a.corr(b), 2)}",
                 xlabel="Despesa com educação por habitante (R$)",
                 ylabel="Óbitos por mil habitantes")
    eixo_br(eixos[1].xaxis)
    eixo_br(eixos[0].yaxis)
    fig.tight_layout()
    salvar(fig, "12", "correlacao-e-populacao")


def tendencias():
    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 4.3))
    for ano, cor in [(2020, AZUL), (2021, LARANJA)]:
        d = cafe[(cafe["ano"] == ano)].dropna()
        sns.regplot(x=d["area_colhida_ha"] / 1000, y=d["quantidade_t"] / 1000, color=cor,
                    ci=None, scatter_kws={"s": 18, "alpha": 0.45}, ax=eixos[0])
        reta = np.polyfit(d["area_colhida_ha"] / 1000, d["quantidade_t"] / 1000, 1)
        eixos[0].text(18.9, np.polyval(reta, 18.9) + (2.5 if ano == 2020 else -6), str(ano),
                      ha="right", fontweight="bold", color="#333333")
    eixos[0].set(title="Reta: uma para cada ano", xlabel="Área colhida (mil ha)",
                 ylabel="Produção de café (mil t)")
    sns.regplot(x=mundo["gdpPercap"] / 1000, y=mundo["lifeExp"], lowess=True, color=AZUL,
                scatter_kws={"s": 18, "alpha": 0.45}, line_kws={"color": LARANJA}, ax=eixos[1])
    eixos[1].set(title="Suavização: a curva segue os pontos",
                 xlabel="PIB per capita, 2007 (mil US$)", ylabel="Expectativa de vida (anos)")
    fig.tight_layout()
    salvar(fig, "12", "tendencias")


def series():
    s = cafe.groupby("ano")["quantidade_t"].sum() / 1000
    fig, eixos = plt.subplots(1, 3, figsize=(13, 3.7), sharey=True)
    for ax, estilo, titulo in zip(eixos, ["o", "o-", "-"], ["Pontos", "Pontos e linha", "Só a linha"]):
        ax.plot(s.index, s, estilo, color=AZUL, markersize=5, linewidth=2)
        ax.set(title=titulo, ylim=(0, 1000), xticks=range(2000, 2025, 6))
    eixos[0].set_ylabel("Produção de café (mil t)")
    eixo_br(eixos[0].yaxis)
    fig.tight_layout()
    salvar(fig, "12", "serie-tres-versoes")

    k = cafe.pivot_table(index="ano", columns="microrregiao", values="quantidade_t",
                         aggfunc="sum") / 1000
    nomes = k.loc[2024].nlargest(4).index
    cores = dict(zip(nomes, sns.color_palette("deep", 4)))
    fig, eixos = plt.subplots(1, 2, figsize=(12.5, 4.4), sharey=True)
    for nome, marca in zip(nomes, "os^D"):
        eixos[0].plot(k.index, k[nome], marca, color=cores[nome], markersize=5, label=nome)
        eixos[1].plot(k.index, k[nome], color=cores[nome], linewidth=2)
        eixos[1].text(2024.4, k.loc[2024, nome], nome, va="center", fontsize=12)
    eixos[0].legend(fontsize=10, loc="upper left", ncol=2)
    eixos[0].set(title="Só pontos, com legenda", ylabel="Produção de café (mil t)", ylim=(0, 350))
    eixos[1].set_title("Linhas, com o nome ao lado")
    for ax in eixos:
        ax.set_xticks(range(2000, 2025, 6))
    fig.tight_layout()
    salvar(fig, "12", "varias-series")

    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    ax.plot(s.index, s, "o-", color=CINZA, markersize=4, linewidth=1.5, label="produção do ano")
    for janela, cor in [(2, AZUL), (6, LARANJA)]:
        ax.plot(s.index, s.rolling(janela, center=True).mean(), color=cor, linewidth=2.5,
                label=f"média móvel de {janela} anos")
    ax.set(ylabel="Produção de café (mil t)", ylim=(0, 1200), xticks=range(2000, 2025, 6))
    eixo_br(ax.yaxis)
    ax.legend(fontsize=11, loc="upper left")
    salvar(fig, "12", "media-movel")


def simpson():
    d = pinguins.dropna(subset=["bill_length_mm", "bill_depth_mm"])
    x, y = "bill_length_mm", "bill_depth_mm"
    rotulos = dict(xlabel="Comprimento do bico (mm)", ylabel="Altura do bico (mm)")
    fig, ax = plt.subplots(figsize=(6, 4.4))
    sns.regplot(data=d, x=x, y=y, ci=None, color=APOIO, scatter_kws={"s": 20, "alpha": 0.5}, ax=ax)
    ax.set(title=f"Todos juntos: r = {virgula(d[x].corr(d[y]), 2)}".replace("-", "−"),
           ylim=(12.5, 22), **rotulos)
    salvar(fig, "12", "simpson-1")

    fig, ax = plt.subplots(figsize=(6, 4.4))
    lugar = {"Adelie": (32, 14.8), "Chinstrap": (55.5, 21.2), "Gentoo": (55.5, 14.2)}
    for especie, cor in zip(lugar, sns.color_palette("deep", 3)):
        g = d[d["species"] == especie]
        sns.regplot(data=g, x=x, y=y, ci=None, color=cor, scatter_kws={"s": 20, "alpha": 0.5}, ax=ax)
        ax.text(*lugar[especie], f"{especie}\nr = {virgula(g[x].corr(g[y]), 2)}", fontsize=12, va="center")
    ax.set(title="Por espécie", xlim=(31, 62), ylim=(12.5, 22), **rotulos)
    salvar(fig, "12", "simpson-2")


# ---------- aula 13 ----------

def faltantes():
    nomes = {"circunstancia_morte_nao_natural": "circunstância da morte\nnão natural",
             "assistencia_medica": "assistência médica", "necropsia": "necropsia",
             "escolaridade": "escolaridade", "estado_civil": "estado civil",
             "raca_cor": "raça/cor", "idade_anos": "idade"}
    p = obitos[list(nomes)].isna().mean().mul(100).sort_values()
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    barras = ax.barh([nomes[c] for c in p.index], p, color=AZUL, height=0.65)
    ax.bar_label(barras, [virgula(v, 1) + "%" for v in p], padding=4, fontsize=12)
    ax.set(xlim=(0, 110), xticks=[], title="Células vazias por coluna")
    ax.grid(False)
    sns.despine(ax=ax, bottom=True, left=True)
    salvar(fig, "13", "faltantes")

    r = cafe.query("ano == 2024")["rendimento_kg_ha"]
    faixas = np.arange(875, 2151, 50)
    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 3.9), sharey=True)
    for ax, d, titulo in [(eixos[0], r.dropna(), "120 municípios com o dado"),
                          (eixos[1], r.fillna(r.mean()), "26 vazios trocados pela média")]:
        ax.hist(d, bins=faixas, color=AZUL, edgecolor="white")
        ax.set(title=titulo, xlabel="Rendimento do café, 2024 (kg/ha)")
        eixo_br(ax.xaxis)
        ax.grid(axis="x", visible=False)
    eixos[0].set_ylabel("Municípios")
    eixos[1].hist(np.full(26, r.mean()), bins=faixas, color=LARANJA, edgecolor="white",
                  bottom=np.histogram(r.dropna(), faixas)[0])
    eixos[1].text(1590, 38, "pico criado\npor nós", va="center")
    fig.tight_layout()
    salvar(fig, "13", "preencher-com-media")


def outliers():
    d = pd.DataFrame({"municipio": despesas["municipio"],
                      "v": despesas[FUNCOES].sum(axis=1) / despesas["populacao"] / 1000})
    q1, q3 = d["v"].quantile([0.25, 0.75])
    fora = d["v"] > q3 + 1.5 * (q3 - q1)
    vga = d["municipio"] == "Varginha"
    y = np.random.default_rng(3).uniform(-0.25, 0.25, len(d))
    fig, eixos = plt.subplots(1, 2, figsize=(12, 4), width_ratios=[1.25, 1])
    for m, cor in [(~fora, CINZA), (fora & ~vga, AZUL), (vga, LARANJA)]:
        eixos[0].scatter(d["v"][m], y[m], s=36, color=cor, alpha=0.85, linewidth=0)
    eixos[0].set(title="Despesa por habitante, 2023 (mil R$)", ylim=(-0.6, 0.75), yticks=[],
                 xlabel="Um ponto por município")
    eixos[0].text(d["v"][vga].iloc[0], 0.4, "Varginha", ha="center")
    eixos[0].text(14, 0.4, "10 municípios\nacima do limite", ha="center")
    s = despesas_anos.query("municipio == 'Varginha'").groupby("ano")["despesa_empenhada_reais"].sum() / 1e9
    cores = [LARANJA if a in (2022, 2023) else CINZA for a in s.index]
    barras = eixos[1].bar(s.index, s, color=cores)
    eixos[1].bar_label(barras, [virgula(v, 1) for v in s], fontsize=11)
    eixos[1].set(title="Varginha: despesa total (bilhões de R$)", xticks=range(2015, 2025, 3),
                 yticks=[], ylim=(0, 9.2))
    eixos[1].grid(False)
    sns.despine(ax=eixos[1], left=True)
    fig.tight_layout()
    salvar(fig, "13", "outliers")


def escala_log():
    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 3.9))
    sns.histplot(data=indicadores, x="populacao_2022", ax=eixos[0])
    sns.histplot(data=indicadores, x="populacao_2022", log_scale=True, ax=eixos[1])
    eixos[0].set_xticks(range(0, 160001, 40000))
    eixos[0].set_title("Escala linear")
    eixos[1].set_title("Escala logarítmica")
    for ax in eixos:
        eixo_br(ax.xaxis)
    fig.tight_layout()
    salvar(fig, "13", "histograma-log")

    fig, eixos = plt.subplots(1, 2, figsize=(11.5, 4), sharey=True)
    x, y = mundo["gdpPercap"], mundo["lifeExp"]
    for ax, titulo, r in [(eixos[0], "Escala linear", x.corr(y)),
                          (eixos[1], "Escala logarítmica", np.log10(x).corr(y))]:
        ax.scatter(x, y, s=26, color=AZUL, alpha=0.6, linewidth=0)
        ax.set(title=f"{titulo}: r = {virgula(r, 2)}", xlabel="PIB per capita, 2007 (US$)")
    eixos[1].set_xscale("log")
    for ax in eixos:
        eixo_br(ax.xaxis)
    eixos[0].set_ylabel("Expectativa de vida (anos)")
    fig.tight_layout()
    salvar(fig, "13", "correlacao-log")


def media_das_medias():
    g = cafe.query("ano == 2024").groupby("microrregiao").agg(
        simples=("rendimento_kg_ha", "mean"), t=("quantidade_t", "sum"), ha=("area_colhida_ha", "sum"))
    g["ponderada"] = g["t"] / g["ha"] * 1000
    g = g.sort_values("ponderada")
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    y = range(len(g))
    ax.hlines(y, g["simples"], g["ponderada"], color=CINZA, linewidth=3)
    ax.scatter(g["simples"], y, s=70, color=AZUL, zorder=3, label="média dos municípios")
    ax.scatter(g["ponderada"], y, s=70, color=LARANJA, zorder=3, label="produção total ÷ área total")
    ax.set(yticks=list(y), yticklabels=g.index, xlabel="Rendimento do café, 2024 (kg/ha)")
    eixo_br(ax.xaxis)
    ax.legend(loc="upper center", bbox_to_anchor=(0.35, 1.13), ncol=2, fontsize=11,
              frameon=False, columnspacing=1, handletextpad=0.2)
    salvar(fig, "13", "media-das-medias")


def selecao():
    ordem = ["Nenhuma", "1 a 3 anos", "4 a 7 anos", "8 a 11 anos", "12 anos ou mais"]
    adultos = obitos[obitos["idade_anos"] >= 25]
    m = adultos.groupby("escolaridade")["idade_anos"].mean()[ordem[::-1]]
    fig, ax = plt.subplots(figsize=(6, 4.2))
    barras = ax.barh(m.index, m, color=AZUL, height=0.65)
    ax.bar_label(barras, [virgula(v, 1) for v in m], padding=4)
    ax.set(title="Idade média ao morrer (anos)", ylabel="Escolaridade", xticks=[], xlim=(0, 90))
    ax.grid(False)
    sns.despine(ax=ax, left=True, bottom=True)
    salvar(fig, "13", "escolaridade-e-idade")


if __name__ == "__main__":
    for figura in (dispersao, bolhas_e_matriz, sobreposicao, exemplos_de_r, efeito_de_extrema,
                   correlograma, causa, tendencias, series, simpson,
                   faltantes, outliers, escala_log, media_das_medias, selecao):
        figura()
