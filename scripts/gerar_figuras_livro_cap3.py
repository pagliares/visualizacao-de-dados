"""Gera as figuras do capítulo 3 do livro, em SVG, na pasta livro/figuras/.

Os dados vêm da pasta dados/, menos os das figuras correlacoes (simulados),
boxplot-partes e mesma-caixa (inventados) e simpson (pinguins de Palmer, baixados pelo seaborn).
Os gráficos interativos da seção 3.7 são feitos por gerar_plotly_livro.py.

Uso: python3 scripts/gerar_figuras_livro_cap3.py [nome_da_funcao ...]
"""
import numpy as np
import seaborn as sns
from matplotlib.patches import Rectangle

from livro_comum import (APOIO, AZUL, CINZA, GRADE, LARANJA, PALETA, TEXTO, VERDE, gerar, ler, limpar,
                         milhar, numero, plt, salvar)

cafe = ler("cafe_sul_de_minas_2000_2024")
cafe24 = cafe[cafe["ano"] == 2024]
obitos = ler("obitos_sul_de_minas_2020")
indicadores = ler("indicadores_sul_de_minas")
despesas = ler("despesas_funcao_sul_de_minas_2015_2024")
emprego = ler("emprego_formal_sul_de_minas_2020_2026")
educacao = despesas[(despesas["funcao"] == "Educação") & (despesas["ano"] == 2024)].copy()
educacao["por_habitante"] = educacao["despesa_empenhada_reais"] / educacao["populacao"]
educacao["mil_hab"] = educacao["populacao"] / 1000


# ---------- 3.1 ----------
def primeiro_grafico():
    safras = [11276, 17248, 8970, 7788, 13828, 10971]
    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    ax.plot(range(2019, 2025), safras, marker="o", color=AZUL, linewidth=2)
    ax.set_title("Safra de café em Varginha")
    ax.set_ylabel("Toneladas")
    ax.set_ylim(bottom=0)
    milhar(ax.yaxis)
    ax.grid(axis="y")
    salvar(fig, "primeiro-grafico")


# ---------- 3.2 ----------
def selecionar_filtrar():
    dados = cafe24.set_index("municipio").loc[["Alfenas", "Guapé", "Ibiraci", "Passos", "Varginha"]]
    colunas = ["Município", "Área", "Produção", "Rend."]
    linhas = [[n, numero(l["area_colhida_ha"]), numero(l["quantidade_t"]), numero(l["rendimento_kg_ha"])]
              for n, l in dados.iterrows()]
    alto = [l["rendimento_kg_ha"] >= 1700 for _, l in dados.iterrows()]
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3))
    limpar(*eixos)
    borda = [0, 1.35, 2.2, 3.2, 4]
    for ax, titulo in zip(eixos, ["Selecionar colunas", "Filtrar linhas"]):
        ax.set_title(titulo, fontsize=13)
        ax.set(xlim=(0, 4), ylim=(0, 6))
        for i in range(6):
            for j in range(4):
                aceso = j in (0, 3) if titulo.startswith("Sel") else (i == 0 or alto[i - 1])
                texto = colunas[j] if i == 0 else linhas[i - 1][j]
                if aceso and i > 0:
                    ax.add_patch(Rectangle((borda[j], 5 - i), borda[j + 1] - borda[j], 1, color="#d9e9fb", linewidth=0))
                ax.text(borda[j] + 0.08 if j == 0 else borda[j + 1] - 0.08, 5.5 - i, texto, va="center",
                        ha="left" if j == 0 else "right", fontsize=11,
                        color=(APOIO if i == 0 else TEXTO) if aceso else "#b9bec6")
            ax.plot([0, 4], [5 - i, 5 - i], color=GRADE, linewidth=1)
    fig.tight_layout(w_pad=4)
    salvar(fig, "selecionar-filtrar")


# ---------- 3.3 ----------
def eixo_educacao(ax):
    ax.set_xlabel("População, mil habitantes")
    ax.set_ylabel("Educação, reais por habitante")
    milhar(ax.yaxis)
    ax.grid()


def educacao_primeiro():
    fig, ax = plt.subplots(figsize=(7.6, 4))
    sns.scatterplot(data=educacao, x="populacao", y="por_habitante", ax=ax, color=AZUL)
    ax.grid()
    salvar(fig, "educacao-primeiro")


def educacao_log():
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    sns.scatterplot(data=educacao, x="populacao", y="por_habitante", ax=ax, color=AZUL)
    ax.set_xscale("log")
    eixo_educacao(ax)
    ax.set_xlabel("População (escala logarítmica)")
    ax.set_xticks([2000, 5000, 10000, 20000, 50000, 100000], ["2 mil", "5 mil", "10 mil", "20 mil", "50 mil", "100 mil"])
    for nome, dx, ha in [("Extrema", 8, "left"), ("Passa Vinte", 9, "left"), ("Carmo do Rio Claro", 9, "left"),
                         ("Poços de Caldas", 0, "center")]:
        l = educacao[educacao["municipio"] == nome].iloc[0]
        ax.annotate(nome, (l["populacao"], l["por_habitante"]), xytext=(dx, 10 if ha == "center" else 0),
                    textcoords="offset points", ha=ha, va="center", fontsize=10.5)
    salvar(fig, "educacao-log")


def educacao_cor():
    g = educacao[educacao["microrregiao"].isin(["Varginha", "Pouso Alegre", "Itajubá"])]
    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    sns.scatterplot(data=g, x="populacao", y="por_habitante", hue="microrregiao", style="microrregiao",
                    s=70, palette=PALETA[:3], ax=ax)
    ax.set_xscale("log")
    eixo_educacao(ax)
    ax.set_xlabel("População (escala logarítmica)")
    ax.set_xticks([2000, 5000, 10000, 20000, 50000, 100000], ["2 mil", "5 mil", "10 mil", "20 mil", "50 mil", "100 mil"])
    ax.legend(title="Microrregião", frameon=False)
    salvar(fig, "educacao-cor")


def educacao_facetas():
    g = sns.relplot(data=educacao, x="populacao", y="por_habitante", col="microrregiao", col_wrap=5,
                    height=1.95, color=AZUL, s=28)
    g.set(xscale="log", xticks=[2000, 20000, 200000])
    g.set_xticklabels(["2", "20", "200"], fontsize=9.5)
    g.set_titles("")
    g.set_axis_labels("", "")
    curtos = {"São Sebastião do Paraíso": "S. S. do Paraíso", "Santa Rita do Sapucaí": "S. Rita do Sapucaí"}
    for ax, nome in zip(g.axes.flat, g.col_names):
        milhar(ax.yaxis)
        ax.tick_params(axis="y", labelsize=9.5, labelleft=ax in g.axes[[0, 5]])
        ax.grid()
        ax.set_title("", loc="center")
        ax.set_title(curtos.get(nome, nome), fontsize=10.5)
    g.figure.supxlabel("População, mil habitantes (escala logarítmica)", fontsize=10.5, color=APOIO)
    g.figure.supylabel("Reais por habitante", fontsize=10.5, color=APOIO)
    g.figure.tight_layout()
    salvar(g.figure, "educacao-facetas")


# ---------- 3.4 ----------
def larguras():
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 3.1))
    for ax, largura in zip(eixos, [1, 5, 25]):
        sns.histplot(data=obitos, x="idade_anos", binwidth=largura, binrange=(0, 125), ax=ax, color=AZUL, alpha=1,
                     edgecolor="white" if largura > 1 else AZUL, linewidth=0.6)
        ax.set_title("Faixas de 1 ano" if largura == 1 else f"Faixas de {largura} anos")
        ax.set(xlabel="Idade ao morrer", ylabel="Óbitos" if largura == 1 else "")
        milhar(ax.yaxis)
        ax.grid(axis="y")
        ax.tick_params(labelsize=10)
    fig.tight_layout()
    salvar(fig, "idades-larguras")


def sexo_densidade():
    fig, ax = plt.subplots(figsize=(7.6, 3.5))
    for sexo, cor, x, y in [("Masculino", LARANJA, 53, 0.0195), ("Feminino", AZUL, 90.5, 0.026)]:
        sns.kdeplot(data=obitos[obitos["sexo"] == sexo], x="idade_anos", cut=0, color=cor, linewidth=2.4, ax=ax)
        ax.text(x, y, {"Masculino": "Homens", "Feminino": "Mulheres"}[sexo], color=cor, fontweight="bold",
                ha="right" if sexo == "Masculino" else "left")
    ax.set(xlabel="Idade ao morrer", ylabel="Densidade", yticks=[])
    ax.set_ylim(bottom=0)
    salvar(fig, "idades-sexo")


def boxplot_partes():
    valores = np.array([4, 21, 24, 27, 30, 31, 33, 35, 37, 38, 40, 43, 47, 51, 55])
    fig, ax = plt.subplots(figsize=(8.8, 2.9))
    ax.boxplot(valores, orientation="horizontal", widths=0.42, positions=[1], patch_artist=True,
               boxprops={"facecolor": "#cfe2f8", "edgecolor": AZUL, "linewidth": 1.6},
               medianprops={"color": LARANJA, "linewidth": 3}, whiskerprops={"color": AZUL, "linewidth": 1.6},
               capprops={"color": AZUL, "linewidth": 1.6},
               flierprops={"marker": "o", "markerfacecolor": AZUL, "markeredgewidth": 0, "markersize": 7})
    q1, q2, q3 = np.percentile(valores, [25, 50, 75])
    ax.plot(valores, np.full(len(valores), 0.42), "o", color=CINZA, markersize=6)
    limpar(ax)
    ax.set(xlim=(0, 60), ylim=(0.2, 1.75))
    dentro = valores[valores >= q1 - 1.5 * (q3 - q1)]
    for x, texto in [(q1, "1º quartil"), (q2, "mediana"), (q3, "3º quartil"), (dentro.min(), "fim do bigode"),
                     (valores.max(), "fim do bigode"), (4, "candidato a outlier")]:
        alto = 1.62 if texto == "mediana" else 1.42 if "quartil" in texto else 1.24
        ax.annotate(texto, (x, 1.22 if "quartil" in texto or texto == "mediana" else 1.12 if "bigode" in texto else 1.05), xytext=(x, alto),
                    ha={"1º quartil": "right", "3º quartil": "left"}.get(texto, "center"), fontsize=11,
                    arrowprops={"arrowstyle": "-", "color": CINZA})
    ax.text(0, 0.62, "os dados:", fontsize=10.5, color=APOIO)
    salvar(fig, "boxplot-partes")


CAUSAS = {"Doenças do aparelho circulatório": "Aparelho circulatório", "Neoplasias": "Neoplasias (câncer)",
          "Doenças do aparelho respiratório": "Aparelho respiratório", "Causas externas": "Causas externas",
          "Transtornos mentais": "Transtornos mentais"}


def mesma_caixa():
    a = np.array([1, 3, 3.6, 4, 4, 4, 4.6, 4.8, 5, 5, 5.2, 5.4, 6, 6, 6, 6.4, 7, 9])
    b = np.array([1, 3.6, 3.8, 3.9, 4, 4, 4, 4.1, 4.2, 5.8, 5.9, 6, 6, 6, 6.1, 6.2, 6.4, 9])
    print([np.percentile(t, [0, 25, 50, 75, 100]).round(2).tolist() for t in (a, b)])
    fig, eixos = plt.subplots(2, 2, figsize=(9, 3.5), sharex=True, height_ratios=[1, 1.6])
    sorteio = np.random.default_rng(2)
    for (caixa, pontos), notas, nome in zip(eixos.T, (a, b), ("Turma A", "Turma B")):
        caixa.boxplot(notas, orientation="horizontal", widths=0.5, whis=(0, 100), patch_artist=True,
                      boxprops={"facecolor": "#cfe2f8", "edgecolor": AZUL}, medianprops={"color": TEXTO, "linewidth": 2},
                      whiskerprops={"color": AZUL}, capprops={"color": AZUL})
        caixa.set_title(nome)
        pontos.plot(notas, sorteio.uniform(-0.3, 0.3, len(notas)), "o", color=AZUL, markersize=8, alpha=0.7, markeredgewidth=0)
        pontos.set(ylim=(-0.6, 0.6), xlim=(0, 10), xticks=range(0, 11, 2), xlabel="Nota")
        for ax in (caixa, pontos):
            ax.set_yticks([])
            ax.spines["left"].set_visible(False)
            ax.grid(axis="x")
    fig.tight_layout()
    salvar(fig, "mesma-caixa")


def causas():
    dados = obitos[obitos["capitulo_cid10"].isin(CAUSAS)].assign(causa=lambda d: d["capitulo_cid10"].map(CAUSAS))
    ordem = list(CAUSAS.values())
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
    sns.boxplot(data=dados, x="idade_anos", y="causa", order=ordem, ax=a, color="#cfe2f8", linecolor=AZUL,
                fliersize=2.5, width=0.6)
    sns.violinplot(data=dados, x="idade_anos", y="causa", order=ordem, ax=b, color="#cfe2f8", linecolor=AZUL,
                   cut=0, width=0.85, linewidth=1.2)
    for ax, titulo in [(a, "Boxplot"), (b, "Violino")]:
        ax.set(title=titulo, xlabel="Idade ao morrer", ylabel="")
        ax.grid(axis="x")
        ax.tick_params(axis="y", labelcolor=TEXTO)
    fig.tight_layout()
    salvar(fig, "causas-idade")


def rendimento_pontos():
    ordem = cafe24.groupby("microrregiao")["rendimento_kg_ha"].median().sort_values(ascending=False).index
    np.random.seed(3)
    fig, ax = plt.subplots(figsize=(8.4, 4))
    sns.stripplot(data=cafe24, x="rendimento_kg_ha", y="microrregiao", order=ordem, color=AZUL, alpha=0.7, ax=ax)
    ax.set(xlabel="Rendimento do café em 2024, kg por hectare", ylabel="")
    milhar(ax.xaxis)
    ax.grid()
    ax.tick_params(axis="y", labelcolor=TEXTO)
    salvar(fig, "rendimento-pontos")


# ---------- 3.5 ----------
def obitos_empregos():
    t = indicadores.copy()
    t["obitos"] = t["cod_ibge"].map(obitos.groupby("cod_ibge_residencia").size())
    dez = emprego[(emprego["ano"] == 2020) & (emprego["mes"] == 12)].set_index("cod_ibge")["estoque"]
    t["empregos"] = t["cod_ibge"].map(dez)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9))
    a.plot(t["empregos"] / 1000, t["obitos"], "o", color=AZUL, alpha=0.6, markeredgewidth=0)
    a.set(title="Totais: r = " + numero(t["empregos"].corr(t["obitos"]), 2), xlabel="Empregos com carteira, mil", ylabel="Óbitos em 2020")
    x, y = t["empregos"] / t["populacao_2022"] * 1000, t["obitos"] / t["populacao_2022"] * 1000
    b.plot(x, y, "o", color=AZUL, alpha=0.6, markeredgewidth=0)
    b.set(title="Por mil habitantes: r = " + numero(x.corr(y), 2), xlabel="Empregos por mil habitantes",
          ylabel="Óbitos por mil habitantes", ylim=(0, 14), xlim=(0, 490))
    milhar(a.yaxis)
    for ax in (a, b):
        ax.grid()
    fig.tight_layout(w_pad=2.5)
    salvar(fig, "obitos-empregos")


def correlacoes():
    rng = np.random.default_rng(11)
    x = rng.normal(size=90)
    e = rng.normal(size=90)
    e -= np.polyval(np.polyfit(x, e, 1), x)          # ruído sem correlação com x
    x, e = (x - x.mean()) / x.std(), e / e.std()
    u = np.linspace(-1, 1, 90)
    casos = [(x, r * x + np.sqrt(1 - r * r) * e, r) for r in (0.95, 0.5, 0, -0.8)] + [(u, u ** 2 + rng.normal(0, 0.05, 90), 0)]
    fig, eixos = plt.subplots(1, 5, figsize=(9.6, 2.35))
    for ax, (a, b, r) in zip(eixos, casos):
        ax.plot(a, b, "o", color=AZUL, markersize=3.6, alpha=0.7, markeredgewidth=0)
        ax.set(xticks=[], yticks=[])
        r = np.corrcoef(a, b)[0, 1]
        ax.set_title("r = " + (numero(r, 2) if abs(r) > 0.05 else "0"), fontsize=12)
        ax.set_box_aspect(1)
    fig.tight_layout()
    salvar(fig, "correlacoes")


def serie_emprego():
    adm = emprego.groupby(["ano", "mes"])["admissoes"].sum()
    adm = adm / 1000
    t = np.array([a + (m - 1) / 12 for a, m in adm.index])
    movel = adm.rolling(12, center=True).mean()
    fig, ax = plt.subplots(figsize=(8.8, 3.9))
    ax.plot(t, adm, color=CINZA, linewidth=1.6)
    ax.plot(t, movel, color=AZUL, linewidth=3)
    ax.set(ylim=(0, 40), xlim=(2019.9, 2027), xticks=range(2020, 2027), yticks=range(0, 41, 10),
           ylabel="Admissões por mês, mil")
    ax.grid(axis="y")
    ax.annotate("abril de 2020:\npandemia", (2020.25, adm[(2020, 4)]), xytext=(2020.75, 4.2), fontsize=10.5, va="center",
                arrowprops={"arrowstyle": "-", "color": APOIO})
    ax.text(2024.9, 37.6, "cada mês", color=APOIO, fontsize=11, ha="center")
    ax.text(2022.9, 21.0, "média móvel de 12 meses", color=AZUL, fontsize=11, fontweight="bold", ha="center")
    salvar(fig, "admissoes-serie")


def simpson():
    p = sns.load_dataset("penguins").dropna(subset=["bill_length_mm", "bill_depth_mm"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9), sharex=True, sharey=True)
    a.plot(p["bill_length_mm"], p["bill_depth_mm"], "o", color=CINZA, alpha=0.8, markersize=5, markeredgewidth=0)
    lim = np.array([p["bill_length_mm"].min(), p["bill_length_mm"].max()])
    a.plot(lim, np.polyval(np.polyfit(p["bill_length_mm"], p["bill_depth_mm"], 1), lim), color=TEXTO, linewidth=2.5)
    a.set(title="Todos juntos: a reta desce", xlabel="Comprimento do bico, mm", ylabel="Altura do bico, mm")
    for (nome, g), cor, (x, y) in zip(p.groupby("species"), [AZUL, LARANJA, VERDE], [(33, 21.6), (53, 21), (54.5, 13.6)]):
        b.plot(g["bill_length_mm"], g["bill_depth_mm"], "o", color=cor, alpha=0.45, markersize=5, markeredgewidth=0)
        lim = np.array([g["bill_length_mm"].min(), g["bill_length_mm"].max()])
        b.plot(lim, np.polyval(np.polyfit(g["bill_length_mm"], g["bill_depth_mm"], 1), lim), color=cor, linewidth=2.5)
        b.text(x, y, {"Adelie": "Adélia", "Chinstrap": "Barbicha", "Gentoo": "Gentoo"}[nome], color=cor, fontweight="bold")
    b.set(title="Por espécie: as três sobem", xlabel="Comprimento do bico, mm")
    b.set_ylim(12.8, 22.4)
    for ax in (a, b):
        ax.grid()
    fig.tight_layout()
    salvar(fig, "simpson")


# ---------- 3.6 ----------
def varginha_despesa():
    v = despesas[despesas["municipio"] == "Varginha"].groupby("ano")["despesa_empenhada_reais"].sum() / 1e9
    fig, ax = plt.subplots(figsize=(7.8, 3.5))
    ax.bar(v.index, v, color=[LARANJA if a in (2022, 2023) else AZUL for a in v.index], width=0.7)
    for a, x in v.items():
        ax.text(a, x + 0.12, numero(x, 1), ha="center", fontsize=10.5)
    ax.set(xticks=list(v.index), yticks=[], title="Despesa declarada pela Prefeitura de Varginha, bilhões de reais")
    ax.spines["left"].set_visible(False)
    salvar(fig, "varginha-despesa")


def populacao_log():
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3.3), sharey=False)
    pop = indicadores["populacao_2022"]
    eixos[0].hist(pop / 1000, bins=np.arange(0, 175, 5), color=AZUL, edgecolor="white")
    eixos[0].set(title="Escala linear", xlabel="População, mil habitantes", ylabel="Municípios")
    eixos[1].hist(pop, bins=np.logspace(3, 5.4, 17), color=AZUL, edgecolor="white")
    eixos[1].set_xscale("log")
    eixos[1].set(title="Escala logarítmica", xlabel="População")
    eixos[1].set_xticks([1000, 10000, 100000], ["mil", "10 mil", "100 mil"])
    for ax in eixos:
        ax.grid(axis="y")
    fig.tight_layout(w_pad=2)
    salvar(fig, "populacao-log")


def idade_escolaridade():
    ordem = ["Nenhuma", "1 a 3 anos", "4 a 7 anos", "8 a 11 anos", "12 anos ou mais"]
    m = obitos[obitos["idade_anos"] >= 25].groupby("escolaridade")["idade_anos"].mean()[ordem]
    fig, ax = plt.subplots(figsize=(7.6, 3))
    ax.barh(ordem[::-1], m[::-1], color=AZUL, height=0.62)
    for i, v in enumerate(m[::-1]):
        ax.text(v + 1, i, numero(v), va="center")
    ax.set(xticks=[], title="Idade média ao morrer, por anos de estudo")
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(axis="y", labelcolor=TEXTO)
    salvar(fig, "idade-escolaridade")


gerar([primeiro_grafico, selecionar_filtrar, educacao_primeiro, educacao_log, educacao_cor, educacao_facetas,
       larguras, sexo_densidade, boxplot_partes, mesma_caixa, causas, rendimento_pontos, obitos_empregos, correlacoes,
       serie_emprego, simpson, varginha_despesa, populacao_log, idade_escolaridade])
