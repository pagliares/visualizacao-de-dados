"""Gera as figuras do capítulo 3 do livro, em livro/figuras/.

Seção 3.1  preco-saca.svg: preço médio da saca de café em Varginha.
Seção 3.2  filtro.svg: como o filtro escolhe as linhas da tabela.
Seção 3.3  camadas.svg: o mesmo gráfico, um canal de cada vez.
           emprego-facetas.svg: uma linha por município, em painéis.
           proporcao.svg: a mesma série em duas proporções.
Seção 3.4  idades-larguras.svg, idades-sexo.svg, causas-caixas.svg, mesma-caixa.svg
Seção 3.5  empregos-obitos.svg, r-engana.svg, safra-media-movel.svg, pinguins.svg
Seção 3.6  educacao-varginha.svg, populacao-log.svg, escolaridade.svg
Seção 3.7  plotly-hover.png e plotly-facetas.png são capturas de tela, feitas
           por scripts/capturar_plotly_livro.js.

Os dados vêm da pasta dados/, que descreve as fontes. Os pinguins vêm do
repositório seaborn-data (Horst, Hill e Gorman, 2020, CC0), pela internet.
Os valores de mesma-caixa.svg e de r-engana.svg são inventados.

Uso: python3 scripts/gerar_figuras_livro_cap3.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter

from gerar_figuras_livro import APOIO, AZUL, CINZA, GRADE, LARANJA, RAIZ, TEXTO, cafe, cafe_2024, indicadores, salvar

ROXO, VERDE = "#b14fc5", "#1f9e77"
obitos = pd.read_csv(RAIZ / "dados" / "obitos_sul_de_minas_2020.csv")
emprego = pd.read_csv(RAIZ / "dados" / "emprego_formal_sul_de_minas_2020_2026.csv")
MILHAR = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))


def limpar(*eixos, grade="both"):
    for ax in eixos:
        ax.grid(axis=grade, color=GRADE, linewidth=1)
        ax.tick_params(length=0, labelsize=10.5)


# ---------- Seção 3.1 ----------
def preco_saca():
    v = cafe[(cafe["municipio"] == "Varginha") & (cafe["ano"] >= 2015)]
    preco = v["valor_producao_mil_reais"] * 1000 / (v["quantidade_t"] * 1000 / 60)
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.plot(v["ano"], preco, color=AZUL, linewidth=2.4, marker="o", markersize=6, markeredgecolor="white")
    for ano in (2018, 2024):
        valor = preco[v["ano"] == ano].iloc[0]
        ax.annotate(f"R$ {valor:,.0f}".replace(",", "."), (ano, valor), xytext=(0, 11), textcoords="offset points", ha="center",
                    fontweight="bold", fontsize=11)
    ax.set(ylim=(0, 1450), xticks=range(2015, 2025), yticks=range(0, 1201, 400), xlim=(2014.6, 2024.6))
    ax.yaxis.set_major_formatter(MILHAR)
    ax.set_ylabel("Reais por saca de 60 kg")
    limpar(ax, grade="y")
    salvar(fig, "preco-saca")


# ---------- Seção 3.2 ----------
def filtro():
    nomes = ["Alfenas", "Claraval", "Ibiraci", "Itamogi", "São Pedro da União", "Varginha"]
    t = cafe_2024.merge(indicadores[["cod_ibge", "populacao_2022"]], on="cod_ibge").set_index("municipio").loc[nomes]
    fig, ax = plt.subplots(figsize=(8.8, 3.7))
    ax.set(xlim=(0, 10), ylim=(-0.2, 7.4))
    ax.axis("off")
    ax.text(0, 7.05, "A tabela", fontweight="bold")
    ax.text(4.65, 7.05, "A pergunta", fontweight="bold")
    ax.text(6.95, 7.05, "O que sobra", fontweight="bold")
    for x, texto, ha in [(0, "municipio", "left"), (3.9, "populacao_2022", "right"), (5.35, "< 10.000 ?", "center"),
                         (6.95, "municipio", "left"), (10, "populacao_2022", "right")]:
        ax.text(x, 6.3, texto, ha=ha, va="center", fontsize=10, color=APOIO, family="monospace")
    fica = 0
    for i, (nome, linha) in enumerate(t.iterrows()):
        y = 5.4 - i
        sim = linha["populacao_2022"] < 10000
        valor = f"{linha['populacao_2022']:,.0f}".replace(",", ".")
        if sim:
            ax.add_patch(Rectangle((-0.1, y - 0.42), 4.1, 0.84, color="#fde3d5", zorder=0))
        ax.text(0, y, nome, va="center", fontsize=11.5)
        ax.text(3.9, y, valor, va="center", ha="right", fontsize=11.5)
        ax.text(5.35, y, "True" if sim else "False", va="center", ha="center", fontsize=11, family="monospace",
                color="#b8440c" if sim else APOIO, fontweight="bold" if sim else "normal")
        if sim:
            y2 = 5.4 - fica
            ax.add_patch(Rectangle((6.85, y2 - 0.42), 3.25, 0.84, color="#fde3d5", zorder=0))
            ax.text(6.95, y2, nome, va="center", fontsize=11.5)
            ax.text(10, y2, valor, va="center", ha="right", fontsize=11.5)
            fica += 1
    salvar(fig, "filtro")


# ---------- Seção 3.3 ----------
MICROS = {"Pouso Alegre": AZUL, "Varginha": LARANJA}


def camadas():
    t = indicadores.assign(pib_mil=indicadores["pib_per_capita_2022_reais"] / 1000)
    fig, eixos = plt.subplots(2, 2, figsize=(9.2, 7.4))
    a, b, c, d = eixos.flat
    a.scatter(t["populacao_2022"], t["pib_mil"], s=22, color=AZUL, alpha=0.7, linewidth=0)
    a.set_title("1. Dois canais: x e y", fontsize=12)
    a.set(xticks=[0, 50000, 100000, 150000])
    b.scatter(t["populacao_2022"], t["pib_mil"], s=22, color=AZUL, alpha=0.7, linewidth=0)
    b.set_title("2. Escala logarítmica nos eixos", fontsize=12)
    duas = t[t["microrregiao"].isin(MICROS)]
    for nome, cor in MICROS.items():
        g = duas[duas["microrregiao"] == nome]
        c.scatter(g["populacao_2022"], g["pib_mil"], s=36, color=cor, alpha=0.8, linewidth=0, label=nome)
        d.scatter(g["populacao_2022"], g["pib_mil"], s=g["area_km2"] / 3, color=cor, alpha=0.6, edgecolor="white", label=nome)
    c.set_title("3. Mais um canal: a cor", fontsize=12)
    d.set_title("4. Outro canal: o tamanho", fontsize=12)
    c.legend(frameon=False, fontsize=10, loc="upper left", handletextpad=0.1)
    for ax in (b, c, d):
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set(xlim=(1300, 260000), ylim=(10, 420), xticks=[2000, 10000, 50000, 200000], yticks=[10, 30, 100, 300])
        ax.yaxis.set_major_formatter(MILHAR)
        ax.minorticks_off()
    for ax in eixos.flat:
        ax.xaxis.set_major_formatter(MILHAR)
        limpar(ax)
    for ax in eixos[1]:
        ax.set_xlabel("População em 2022")
    for ax in eixos[:, 0]:
        ax.set_ylabel("PIB por habitante, mil reais")
    fig.tight_layout(h_pad=2)
    salvar(fig, "camadas")


def emprego_facetas():
    t = emprego.copy()
    t["tempo"] = t["ano"] + (t["mes"] - 1) / 12
    grandes = t[(t["ano"] == 2020) & (t["mes"] == 1)].nlargest(6, "estoque")["municipio"]
    fig, eixos = plt.subplots(2, 3, figsize=(9.2, 4.8), sharex=True, sharey=True)
    for ax, nome in zip(eixos.flat, grandes):
        g = t[t["municipio"] == nome]
        ax.plot(g["tempo"], g["estoque"] / 1000, color=AZUL, linewidth=2)
        ax.set_title(nome, fontsize=11.5)
        ax.set(ylim=(0, 72), yticks=[0, 20, 40, 60], xticks=[2020, 2022, 2024, 2026])
        limpar(ax)
    fig.supylabel("Empregos com carteira, mil", fontsize=11, color=APOIO)
    fig.tight_layout()
    salvar(fig, "emprego-facetas")
    print("   ", list(grandes))


def proporcao():
    g = emprego[emprego["municipio"] == "Varginha"]
    tempo = g["ano"] + (g["mes"] - 1) / 12
    fig = plt.figure(figsize=(9.2, 3.2))
    for caixa in ([0.06, 0.12, 0.62, 0.55], [0.78, 0.12, 0.16, 0.86]):
        ax = fig.add_axes(caixa)
        ax.plot(tempo, g["estoque"] / 1000, color=AZUL, linewidth=2)
        ax.set(ylim=(34, 49), yticks=[35, 40, 45], xticks=[2020, 2023, 2026])
        limpar(ax)
    salvar(fig, "proporcao")


# ---------- Seção 3.4 ----------
def idades_larguras():
    fig, eixos = plt.subplots(1, 3, figsize=(9.4, 3.2))
    for ax, largura in zip(eixos, (1, 5, 25)):
        ax.hist(obitos["idade_anos"], bins=np.arange(0, 126, largura), color=AZUL,
                edgecolor="white", linewidth=0 if largura == 1 else 0.8)
        ax.set_title(f"Faixas de {largura} ano{'s' if largura > 1 else ''}", fontsize=12)
        ax.set(xlim=(-2, 115), xticks=[0, 25, 50, 75, 100])
        ax.yaxis.set_major_formatter(MILHAR)
        ax.set_xlabel("Idade")
        limpar(ax, grade="y")
    eixos[0].set_ylabel("Óbitos")
    fig.tight_layout()
    salvar(fig, "idades-larguras")


def idades_sexo():
    fig, ax = plt.subplots(figsize=(8, 3.5))
    for sexo, cor, x, y, nome in [("Masculino", VERDE, 47, 0.0135, "Homens"), ("Feminino", ROXO, 94, 0.0205, "Mulheres")]:
        g = obitos[obitos["sexo"] == sexo]
        sns.kdeplot(x=g["idade_anos"], ax=ax, color=cor, cut=0, linewidth=2.4)
        ax.axvline(g["idade_anos"].median(), color=cor, linewidth=1.2, dashes=(4, 3))
        ax.text(x, y, f"{nome}\nmediana: {g['idade_anos'].median():.0f} anos", color=cor, fontweight="bold", fontsize=11,
                ha="right" if sexo == "Masculino" else "left")
    ax.set(xlabel="Idade ao morrer", ylabel="Densidade", yticks=[], xlim=(0, 118), xticks=range(0, 101, 20))
    limpar(ax, grade="x")
    ax.spines["left"].set_visible(False)
    salvar(fig, "idades-sexo")


def causas_caixas():
    causas = {"Doenças do aparelho respiratório": "Respiratório", "Doenças do aparelho circulatório": "Circulatório",
              "Neoplasias": "Câncer e tumores", "Causas externas": "Acidentes e\nviolências"}
    t = obitos[obitos["capitulo_cid10"].isin(causas)].assign(causa=lambda q: q["capitulo_cid10"].map(causas))
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3.8), sharey=True, sharex=True)
    comum = {"data": t, "x": "idade_anos", "y": "causa", "order": list(causas.values()), "color": "#8fbaf0"}
    sns.boxplot(ax=eixos[0], fliersize=2.5, linewidth=1.2, width=0.6, **comum)
    sns.violinplot(ax=eixos[1], cut=0, linewidth=1.2, inner="quart", **comum)
    for ax, titulo in zip(eixos, ["Boxplot", "Violino"]):
        ax.set_title(titulo, fontsize=12.5)
        ax.set(xlabel="Idade ao morrer", ylabel="", xticks=range(0, 101, 25))
        limpar(ax, grade="x")
        ax.tick_params(axis="y", labelcolor=TEXTO)
    fig.tight_layout()
    salvar(fig, "causas-caixas")


def mesma_caixa():
    """Notas inventadas: duas turmas com os mesmos cinco números."""
    a = np.array([1, 3, 3.6, 4, 4, 4, 4.6, 4.8, 5, 5, 5.2, 5.4, 6, 6, 6, 6.4, 7, 9])
    b = np.array([1, 3.6, 3.8, 3.9, 4, 4, 4, 4.1, 4.2, 5.8, 5.9, 6, 6, 6, 6.1, 6.2, 6.4, 9])
    for t in (a, b):
        print("   ", np.percentile(t, [0, 25, 50, 75, 100]))
    fig, eixos = plt.subplots(2, 2, figsize=(8.8, 3.6), sharex=True, gridspec_kw={"height_ratios": [1, 1.7]})
    sorteio = np.random.default_rng(2)
    for coluna, (notas, nome) in enumerate([(a, "Turma A"), (b, "Turma B")]):
        caixa, pontos = eixos[:, coluna]
        caixa.boxplot(notas, orientation="horizontal", widths=0.5, whis=(0, 100), patch_artist=True,
                      boxprops={"facecolor": "#cfe2f8", "edgecolor": APOIO}, medianprops={"color": TEXTO, "linewidth": 2},
                      whiskerprops={"color": APOIO}, capprops={"color": APOIO})
        caixa.set_title(nome, fontsize=12.5)
        pontos.plot(notas, sorteio.uniform(-0.3, 0.3, len(notas)), "o", color=AZUL, markersize=8, alpha=0.75, markeredgewidth=0)
        pontos.set(ylim=(-0.6, 0.6), yticks=[], xlim=(0, 10), xticks=range(0, 11, 2), xlabel="Nota")
        caixa.set_yticks([])
        for ax in (caixa, pontos):
            limpar(ax, grade="x")
            ax.spines["left"].set_visible(False)
    fig.tight_layout()
    salvar(fig, "mesma-caixa")


# ---------- Seção 3.5 ----------
def empregos_obitos():
    vagas = emprego[(emprego["ano"] == 2024) & (emprego["mes"] == 12)].set_index("cod_ibge")["estoque"]
    mortes = obitos.groupby("cod_ibge_residencia").size()
    t = indicadores.set_index("cod_ibge")[["municipio", "populacao_2022"]].assign(vagas=vagas, mortes=mortes)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.1))
    a.plot(t["vagas"] / 1000, t["mortes"], "o", color=AZUL, alpha=0.6, markersize=6, markeredgewidth=0)
    a.set(title="No total", xlabel="Empregos com carteira, mil", ylabel="Óbitos")
    b.plot(t["vagas"] / t["populacao_2022"] * 1000, t["mortes"] / t["populacao_2022"] * 1000, "o", color=AZUL, alpha=0.6,
           markersize=6, markeredgewidth=0)
    b.set(title="Por mil habitantes", xlabel="Empregos com carteira por mil habitantes", ylabel="Óbitos por mil habitantes",
          ylim=(0, 16))
    r1 = t["vagas"].corr(t["mortes"])
    r2 = (t["vagas"] / t["populacao_2022"]).corr(t["mortes"] / t["populacao_2022"])
    a.yaxis.set_major_formatter(MILHAR)
    for ax, r in ((a, r1), (b, r2)):
        ax.text(0.03, 0.95, f"r = {r:.2f}".replace(".", ",").replace("-", "−"), transform=ax.transAxes, va="top", fontweight="bold")
        limpar(ax)
    fig.tight_layout(w_pad=2.5)
    salvar(fig, "empregos-obitos")


def r_engana():
    sorteio = np.random.default_rng(3)
    x = np.linspace(-3, 3, 40)
    curva = x ** 2 + sorteio.normal(0, 0.5, 40)
    nx, ny = sorteio.normal(0, 1, 39), sorteio.normal(0, 1, 39)
    nx, ny = np.append(nx, 9), np.append(ny, 9)
    ruido = sorteio.normal(0, 1, (2, 40))
    ruido[1] = 0.75 * ruido[0] + 0.62 * ruido[1]
    fig, eixos = plt.subplots(1, 3, figsize=(9.2, 3.1))
    for ax, (px, py), nome in zip(eixos, [(x, curva), (nx, ny), ruido], ["Uma curva", "Um ponto só", "Uma nuvem inclinada"]):
        r = np.corrcoef(px, py)[0, 1]
        ax.plot(px, py, "o", color=AZUL, markersize=6, alpha=0.75, markeredgewidth=0)
        texto = f"{abs(r):.2f}".replace(".", ",")
        ax.set_title(f"{nome}\nr = {'−' if r < -0.005 else ''}{texto}", fontsize=12)
        ax.set(xticks=[], yticks=[])
    fig.tight_layout()
    salvar(fig, "r-engana")


def safra_media_movel():
    total = cafe.groupby("ano")["mil_t"].sum()
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    ax.plot(total.index, total, color=CINZA, linewidth=2, marker="o", markersize=4.5)
    for janela, cor in ((2, AZUL), (6, LARANJA)):
        ax.plot(total.index, total.rolling(janela).mean(), color=cor, linewidth=2.6)
    ax.text(2024.4, 770, "ano a ano", color=APOIO, fontsize=11, va="center")
    ax.text(2024.4, 695, "média de 2 anos", color=AZUL, fontsize=11, fontweight="bold", va="center")
    ax.text(2024.4, 620, "média de 6 anos", color=LARANJA, fontsize=11, fontweight="bold", va="center")
    ax.set(ylim=(0, 1000), xlim=(1999.5, 2024.2), xticks=range(2000, 2025, 4), yticks=range(0, 1001, 250), ylabel="Café, mil toneladas")
    ax.yaxis.set_major_formatter(MILHAR)
    limpar(ax, grade="y")
    salvar(fig, "safra-media-movel")
    print("   ", total.tail(2).mean(), total.tail(6).mean())


def pinguins():
    t = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv").dropna(
        subset=["bill_length_mm", "bill_depth_mm"])
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 4), sharex=True, sharey=True)
    cores = {"Adelie": AZUL, "Chinstrap": ROXO, "Gentoo": LARANJA}
    rotulo = {"Adelie": (33, 21.6), "Chinstrap": (52, 21.2), "Gentoo": (53, 13.6)}
    for ax, grupos in zip(eixos, ({"todos": CINZA}, cores)):
        for nome, cor in grupos.items():
            g = t if nome == "todos" else t[t["species"] == nome]
            x, y = g["bill_length_mm"], g["bill_depth_mm"]
            ax.plot(x, y, "o", color=cor, alpha=0.45, markersize=5.5, markeredgewidth=0)
            inclinacao, corte = np.polyfit(x, y, 1)
            faixa = np.array([x.min(), x.max()])
            ax.plot(faixa, corte + inclinacao * faixa, color=TEXTO if nome == "todos" else cor, linewidth=2.6)
            if nome != "todos":
                ax.text(*rotulo[nome], nome, color=cor, fontweight="bold", fontsize=11)
        limpar(ax)
        ax.set_xlabel("Comprimento do bico, mm")
    eixos[0].set_ylabel("Altura do bico, mm")
    eixos[0].set_title("Todos juntos: desce", fontsize=12.5)
    eixos[1].set_title("Cada espécie: sobe", fontsize=12.5)
    fig.tight_layout()
    salvar(fig, "pinguins")


# ---------- Seção 3.6 ----------
def educacao_varginha():
    d = pd.read_csv(RAIZ / "dados" / "despesas_funcao_sul_de_minas_2015_2024.csv")
    d = d[(d["municipio"] == "Varginha") & (d["funcao"] == "Educação")]
    milhoes = d["despesa_empenhada_reais"] / 1e6
    fig, ax = plt.subplots(figsize=(8.2, 3.4))
    ax.bar(d["ano"], milhoes, width=0.65, color=[LARANJA if a in (2022, 2023) else AZUL for a in d["ano"]])
    for ano, v in zip(d["ano"], milhoes):
        ax.text(ano, v + 40, f"{v:,.0f}".replace(",", "."), ha="center", fontsize=10.5)
    ax.set(xticks=range(2015, 2025), yticks=[], ylim=(0, 2450))
    ax.set_title("Despesa com educação, milhões de reais", fontsize=11.5, fontweight="normal", color=APOIO)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    salvar(fig, "educacao-varginha")


def populacao_log():
    pop = indicadores["populacao_2022"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.3), sharey=False)
    a.hist(pop, bins=np.arange(0, 170001, 10000), color=AZUL, edgecolor="white")
    a.set(title="Escala linear", xticks=[0, 50000, 100000, 150000], ylabel="Municípios")
    b.hist(pop, bins=np.logspace(3.1, 5.3, 16), color=AZUL, edgecolor="white")
    b.set_xscale("log")
    b.set(title="Escala logarítmica", xticks=[2000, 10000, 50000, 200000])
    b.minorticks_off()
    for ax in (a, b):
        ax.xaxis.set_major_formatter(MILHAR)
        ax.set_xlabel("População em 2022")
        limpar(ax, grade="y")
    fig.tight_layout()
    salvar(fig, "populacao-log")


def escolaridade():
    g = obitos[(obitos["idade_anos"] >= 25) & obitos["escolaridade"].notna()].copy()
    ordem = ["Nenhuma", "1 a 3 anos", "4 a 7 anos", "8 a 11 anos", "12 anos ou mais"]
    media = g.groupby("escolaridade")["idade_anos"].mean()[ordem]
    faixas = pd.cut(g["idade_anos"], [24, 44, 64, 79, 120], labels=["25 a 44", "45 a 64", "65 a 79", "80 ou mais"])
    sem = (g["escolaridade"] == "Nenhuma").groupby(faixas, observed=True).mean() * 100
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.3))
    a.barh(ordem[::-1], media[::-1], color=AZUL, height=0.62)
    for i, v in enumerate(media[::-1]):
        a.text(v + 1, i, f"{v:.0f}", va="center", fontsize=11)
    a.set(title="Idade média ao morrer,\npor anos de estudo", xticks=[], xlim=(0, 90))
    b.bar(sem.index, sem, color=LARANJA, width=0.62)
    for i, v in enumerate(sem):
        b.text(i, v + 0.7, f"{v:.0f}%", ha="center", fontsize=11)
    b.set(title="Quantos não tinham estudo,\npor idade ao morrer", yticks=[], ylim=(0, 32))
    for ax in (a, b):
        ax.tick_params(length=0, labelcolor=TEXTO, labelsize=11)
        ax.title.set_fontsize(12)
    a.spines["bottom"].set_visible(False)
    b.spines["left"].set_visible(False)
    fig.tight_layout(w_pad=3)
    salvar(fig, "escolaridade")


if __name__ == "__main__":
    for figura in (preco_saca, filtro, camadas, emprego_facetas, proporcao, idades_larguras, idades_sexo, causas_caixas,
                   mesma_caixa, empregos_obitos, r_engana, safra_media_movel, pinguins, educacao_varginha, populacao_log,
                   escolaridade):
        figura()
