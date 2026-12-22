"""Gera as figuras próprias sobre integridade gráfica (aula 17) e leis da Gestalt (aula 6).

aulas/aula-17/figuras/
  lie-factor.svg          o mesmo aumento em barras, círculos e barras cortadas
  dados-tinta.svg         o mesmo gráfico com muita e com pouca tinta de apoio
  tinta-proporcional.svg  área sombreada com base cortada, com base zero e diferença
  eixo-barras-pontos.svg  o mesmo eixo cortado em barras e em pontos
  caso-inflacao.svg       IPCA de 2009 a 2013, com barras proporcionais
  caso-imposto.svg        alíquota nos EUA: eixo a partir de 34% e a partir de zero
  caso-florida.svg        mortes por arma de fogo na Flórida: eixo invertido e normal
aulas/aula-06/figuras/
  gestalt-leis.svg        seis leis de agrupamento
  gestalt-barras.svg      a mesma tabela agrupada por município e por ano

As ideias da tinta proporcional são do cap. 17 de C. O. Wilke, *Fundamentals of Data
Visualization*. A licença do livro (CC BY-NC-ND) não permite adaptar as figuras, então
os gráficos são próprios, com outros dados.

Uso: python3 scripts/gerar_figuras_integridade.py  (requer pandas e matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Arc, Circle, FancyBboxPatch

RAIZ = Path(__file__).resolve().parent.parent
DADOS, AULAS = RAIZ / "dados", RAIZ / "aulas"
TEXTO, CINZA, GRADE = "#333333", "#9aa3ad", "#e3e6ea"
AZUL, LARANJA, VERDE, ROXO = "#257de0", "#f47230", "#5b8c5a", "#8a63b8"
plt.rcParams.update({
    "font.size": 13, "text.color": TEXTO, "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.edgecolor": "#999999",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 14, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "svg.hashsalt": "integridade",
})


def numero(valor, casas=0):
    """Formata com vírgula decimal e ponto de milhar."""
    return f"{valor:,.{casas}f}".translate(str.maketrans(",.", ".,"))


def salvar(fig, aula, nome):
    caminho = AULAS / aula / "figuras" / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(caminho, metadata={"Date": None}, bbox_inches="tight")
    plt.close(fig)
    print(caminho.relative_to(RAIZ))


def cafe():
    return pd.read_csv(DADOS / "cafe_sul_de_minas_2000_2024.csv")


def rotular(ax, xs, valores, textos, **estilo):
    for x, v, t in zip(xs, valores, textos):
        ax.annotate(t, (x, v), xytext=(0, 5), textcoords="offset points", ha="center", **estilo)


# --- Aula 17 -----------------------------------------------------------------

def lie_factor():
    total = cafe().groupby("ano")["quantidade_t"].sum() / 1000
    a, b = total[2022], total[2024]
    corte = 500
    no_dado = b / a - 1
    no_circulo = (b / a) ** 2 - 1
    no_corte = (b - corte) / (a - corte) - 1
    print(f"  2022 {a:.1f}; 2024 {b:.1f}; dado +{no_dado:.1%}; círculo +{no_circulo:.1%} "
          f"(LF {no_circulo / no_dado:.2f}); corte +{no_corte:.1%} (LF {no_corte / no_dado:.2f})")

    def legenda(ax, desenho):
        ax.set_xlabel(f"desenho: +{numero(desenho * 100)}%\n"
                      f"lie factor = {numero(desenho / no_dado, 1)}", fontsize=14, labelpad=8)

    fig, (e1, e2, e3) = plt.subplots(1, 3, figsize=(12, 4.3))
    for ax, base, topo in ((e1, 0, 800), (e3, corte, 725)):
        ax.bar([0, 1], [a - base, b - base], bottom=base, color=[CINZA, AZUL], width=0.6)
        rotular(ax, [0, 1], [a, b], [numero(a), numero(b)])
        ax.set(ylim=(base, topo), xlim=(-0.6, 1.6))
    e1.set_title("Barras a partir do zero")
    e3.set_title("Barras a partir de 500")
    raio = 0.36
    for x, v, cor in ((0, a, CINZA), (1, b, AZUL)):
        r = raio * v / a
        e2.add_patch(Circle((x, r), r, color=cor))
        e2.text(x, 2 * r + 0.04, numero(v), ha="center")
    e2.set(xlim=(-0.5, 1.6), ylim=(0, 1.25), yticks=[], aspect="equal")
    e2.set_title("Círculos: diâmetro = valor")
    for ax, desenho in ((e1, no_dado), (e2, no_circulo), (e3, no_corte)):
        ax.set_xticks([0, 1], ["2022", "2024"])
        ax.tick_params(axis="x", length=0)
        legenda(ax, desenho)
    fig.tight_layout(w_pad=2.5)
    salvar(fig, "aula-17", "lie-factor.svg")


def dados_tinta():
    c = cafe()
    t = (c[c["ano"] == 2024].nlargest(6, "quantidade_t").set_index("municipio")["quantidade_t"] / 1000)[::-1]
    print("  ", t.round(1).to_dict())
    fig, (e, d) = plt.subplots(1, 2, figsize=(12, 4.2))
    e.barh(t.index, t, color=AZUL, edgecolor="black", linewidth=1.8, hatch="//", height=0.75)
    e.set_facecolor("#d9dde3")
    e.grid(True, color="#555555", linewidth=1)
    e.set_axisbelow(True)
    e.set_xticks(range(0, 35, 2))
    e.tick_params(axis="x", labelsize=9)
    for lado in e.spines.values():
        lado.set(visible=True, color="black", linewidth=2)
    e.set_title("Muita tinta de apoio")
    e.set_xlabel("mil toneladas")
    d.barh(t.index, t, color=AZUL, height=0.65)
    for i, v in enumerate(t):
        d.text(v + 0.3, i, numero(v, 1), va="center")
    d.set_xticks([])
    d.tick_params(length=0)
    d.spines[["left", "bottom"]].set_visible(False)
    d.set_title("Só o necessário (mil toneladas)")
    e.set_xlim(0, 34)
    d.set_xlim(0, 34)
    fig.tight_layout(w_pad=3)
    salvar(fig, "aula-17", "dados-tinta.svg")


def tinta_proporcional():
    s = cafe().groupby("ano")["area_colhida_ha"].sum() / 1000
    s = s.loc[2012:2024]
    print("  ", s.round(1).to_dict())
    fig, (e1, e2, e3) = plt.subplots(1, 3, figsize=(12, 3.9))
    for ax, base, topo in ((e1, 380, 480), (e2, 0, 500)):
        ax.fill_between(s.index, base, s, color=AZUL, alpha=0.35, linewidth=0)
        ax.plot(s.index, s, color=AZUL, linewidth=2.2)
        ax.set_ylim(base, topo)
    e1.set_title("Base em 380")
    e2.set_title("Base em zero")
    dif = s - s.loc[2012]
    e3.bar(dif.index, dif, color=[LARANJA if v < 0 else AZUL for v in dif], width=0.7)
    e3.axhline(0, color="#777777", linewidth=1)
    e3.set_title("Diferença em relação a 2012")
    for ax in (e1, e2, e3):
        ax.set_xticks([2012, 2016, 2020, 2024])
        ax.grid(axis="y", color=GRADE)
        ax.set_axisbelow(True)
    e1.set_ylabel("mil hectares")
    fig.tight_layout(w_pad=2)
    salvar(fig, "aula-17", "tinta-proporcional.svg")


def eixo_barras_pontos():
    d = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv")
    nomes = ["Pouso Alegre", "Varginha", "Poços de Caldas", "Alfenas", "Passos", "Três Corações"]
    v = d.set_index("municipio").loc[nomes, "receita_corrente_per_capita_2024_reais"].sort_values() / 1000
    print("  ", v.round(2).to_dict())
    fig, eixos = plt.subplots(1, 3, figsize=(12, 3.7))
    for i, (ax, base, titulo) in enumerate(zip(eixos, (4.5, 0, 4.5), (
            "Barras a partir de 4,5", "Barras a partir de zero", "Pontos a partir de 4,5"))):
        if i < 2:
            ax.barh(v.index, v - base, left=base, color=AZUL, height=0.65)
        else:
            ax.plot(v, v.index, "o", color=AZUL, markersize=10)
        ax.grid(axis="x", color=GRADE)
        ax.set_axisbelow(True)
        ax.set_xlim(base, 9)
        ax.set_ylim(-0.6, 5.6)
        ax.set_xticks([0, 3, 6, 9] if base == 0 else [4.5, 6, 7.5, 9])
        ax.set_title(titulo)
        ax.tick_params(axis="y", length=0, labelleft=i == 0)
        ax.xaxis.set_major_formatter(lambda x, _: numero(x, 0 if float(x).is_integer() else 1))
        ax.set_xlabel("mil reais por habitante")
    fig.tight_layout(w_pad=2)
    salvar(fig, "aula-17", "eixo-barras-pontos.svg")


def caso_inflacao():
    # IPCA acumulado no ano, em dezembro. IBGE, SIDRA, tabela 1737, variável 69.
    ipca = {"2009": 4.31, "2010": 5.91, "2011": 6.50, "2012": 5.84, "2013": 5.91}
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    ax.bar(ipca.keys(), ipca.values(), width=0.65,
           color=[LARANJA if a == "2013" else CINZA for a in ipca])
    rotular(ax, range(5), ipca.values(), [numero(v, 2) for v in ipca.values()])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    ax.set_title("IPCA acumulado no ano (%)", pad=14)
    salvar(fig, "aula-17", "caso-inflacao.svg")


def caso_imposto():
    fig, eixos = plt.subplots(1, 2, figsize=(9.5, 3.9))
    for ax, base, topo, titulo in zip(eixos, (34, 0), (42, 45),
                                      ("Como foi ao ar: eixo em 34%", "Eixo em zero")):
        ax.bar([0, 1], [35 - base, 39.6 - base], bottom=base, color=[CINZA, LARANJA], width=0.6)
        rotular(ax, [0, 1], [35, 39.6], ["35%", "39,6%"])
        ax.set(ylim=(base, topo), xlim=(-0.6, 1.6))
        ax.set_xticks([0, 1], ["agora (2012)", "1º jan. 2013"])
        ax.tick_params(axis="x", length=0)
        ax.set_title(titulo)
    fig.tight_layout(w_pad=4)
    salvar(fig, "aula-17", "caso-imposto.svg")


def caso_florida():
    anos, mortes = [2005, 2006, 2007], [521, 740, 825]
    fig, (e, d) = plt.subplots(1, 2, figsize=(9.5, 3.9))
    for ax in (e, d):
        ax.fill_between(anos, 0, mortes, color="#c0392b", alpha=0.75, linewidth=0)
        ax.plot(anos, mortes, color=TEXTO, marker="o", linewidth=2)
        ax.set_xticks(anos)
        ax.set_xlim(2004.8, 2007.35)
    e.set_ylim(1000, 0)
    d.set_ylim(0, 1000)
    for ax, dy in ((e, -20), (d, 10)):
        for x, v in zip(anos, mortes):
            ax.annotate(numero(v), (x, v), xytext=(0, dy), textcoords="offset points", ha="center")
    e.set_title("Eixo invertido")
    d.set_title("Zero embaixo")
    fig.tight_layout(w_pad=4)
    salvar(fig, "aula-17", "caso-florida.svg")


# --- Aula 6 ------------------------------------------------------------------

def gestalt_leis():
    fig, eixos = plt.subplots(2, 3, figsize=(12, 6.2))
    titulos = ["Proximidade", "Semelhança", "Região comum", "Conexão", "Continuidade", "Fechamento"]
    for ax, titulo in zip(eixos.flat, titulos):
        ax.set(xlim=(0, 10), ylim=(0, 6), aspect="equal", xticks=[], yticks=[])
        for lado in ax.spines.values():
            lado.set(visible=True, color="#d5d9de")
        ax.set_title(titulo)
    prox, sem, reg, con, cont, fech = eixos.flat
    s = 170

    for x in (1.2, 2.2, 4.5, 5.5, 7.8, 8.8):
        prox.scatter([x] * 4, [1.2, 2.4, 3.6, 4.8], s=s, color=CINZA)
    for i in range(6):
        for j in range(4):
            sem.scatter(1.25 + 1.5 * i, 1.2 + 1.2 * j, s=s, color=AZUL if j % 2 else LARANJA)

    xs = [1.25 + 1.5 * i for i in range(6)]
    # Os pontos têm espaçamento igual: só a moldura (ou a linha) muda os pares.
    for y in (1.8, 4.2):
        reg.scatter(xs, [y] * 6, s=s, color=CINZA, zorder=3)
        con.scatter(xs, [y] * 6, s=s, color=CINZA, zorder=3)
    for i in (1, 3):
        reg.add_patch(FancyBboxPatch((xs[i] - 0.45, 1.1), 2.4, 3.8,
                                     boxstyle="round,pad=0,rounding_size=0.4",
                                     facecolor="#e4eefb", edgecolor=AZUL, linewidth=1.5))
        for y in (1.8, 4.2):
            con.plot([xs[i], xs[i + 1]], [y, y], color=AZUL, linewidth=4)

    t = [k / 60 for k in range(61)]
    cont.plot([0.8 + 8.4 * k for k in t], [1 + 4 * (3 * k**2 - 2 * k**3) for k in t],
              color=TEXTO, linewidth=3)
    cont.plot([0.8 + 8.4 * k for k in t], [5 - 4 * (3 * k**2 - 2 * k**3) for k in t],
              color=TEXTO, linewidth=3)
    for x, y, letra in ((0.45, 5, "A"), (0.45, 1, "B"), (9.55, 5, "C"), (9.55, 1, "D")):
        cont.text(x, y, letra, ha="center", va="center", weight="bold")

    for ini in range(0, 360, 60):
        fech.add_patch(Arc((2.9, 3), 3.6, 3.6, theta1=ini, theta2=ini + 38, color=TEXTO, linewidth=3))
    x0, x1, y0, y1 = 5.7, 9.1, 1.3, 4.7
    for x, dx in ((x0, 1), (x1, -1)):
        for y, dy in ((y0, 1), (y1, -1)):
            fech.plot([x + dx * 1.1, x, x], [y, y, y + dy * 1.1], color=TEXTO, linewidth=3)
    fig.tight_layout(h_pad=1.5, w_pad=1.5)
    salvar(fig, "aula-06", "gestalt-leis.svg")


def gestalt_barras():
    c = cafe()
    nomes = ["Três Pontas", "Machado", "Varginha"]
    anos = [2022, 2023, 2024]
    t = c[c["municipio"].isin(nomes) & c["ano"].isin(anos)].pivot(
        index="municipio", columns="ano", values="quantidade_t").loc[nomes] / 1000
    print(t.round(1).to_string())
    fig, (e, d) = plt.subplots(1, 2, figsize=(12, 3.9), sharey=True)
    cores_ano = dict(zip(anos, ("#b9d3f3", "#6aa5ea", "#1c5fae")))
    cores_mun = dict(zip(nomes, (AZUL, LARANJA, ROXO)))

    def blocos(ax, grupos, membros, valor, cor, titulo):
        for g, grupo in enumerate(grupos):
            for m, membro in enumerate(membros):
                ax.bar(g * 4 + m, valor(grupo, membro), color=cor[membro], width=0.95,
                       label=membro if g == 0 else None)
        ax.set_xticks([g * 4 + 1 for g in range(len(grupos))], grupos)
        ax.tick_params(length=0)
        ax.grid(axis="y", color=GRADE)
        ax.set_axisbelow(True)
        ax.set_title(titulo)
        ax.legend(frameon=False, fontsize=11, ncols=3, loc="upper right")

    blocos(e, nomes, anos, lambda n, a: t.loc[n, a], cores_ano, "Um bloco por município")
    blocos(d, anos, nomes, lambda a, n: t.loc[n, a], cores_mun, "Um bloco por ano")
    e.set_ylim(0, t.to_numpy().max() * 1.25)
    e.set_ylabel("mil toneladas")
    fig.tight_layout(w_pad=3)
    salvar(fig, "aula-06", "gestalt-barras.svg")


if __name__ == "__main__":
    for gerar in (lie_factor, dados_tinta, tinta_proporcional, eixo_barras_pontos, caso_inflacao,
                  caso_imposto, caso_florida, gestalt_leis, gestalt_barras):
        gerar()
