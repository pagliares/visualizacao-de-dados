"""Gera as figuras do capítulo 6 do livro, em SVG, na pasta livro/figuras/.

Os dados vêm da pasta dados/. As duas histórias do capítulo usam o Comex Stat
(café exportado) e o Novo CAGED (empregos com carteira). O gráfico de
inclinação da seção 6.1 usa a expectativa de vida do IBGE.

Uso: python3 scripts/gerar_figuras_livro_cap6.py [nome_da_funcao ...]
"""
import textwrap

import numpy as np
from matplotlib.patches import Rectangle

from livro_comum import (APOIO, AZUL, CINZA, GRADE, LARANJA, PALETA, TEXTO, gerar, ler, limpar, milhar, numero, plt,
                         salvar)

exporta = ler("exportacao_cafe_sul_de_minas_2000_2025")
emprego = ler("emprego_formal_sul_de_minas_2020_2026")
DESTINO = exporta[exporta["ano"] >= 2015].pivot_table(index="ano", columns="pais_destino", values="peso_kg", aggfunc="sum") / 1e6
ANO = exporta[exporta["ano"] >= 2015].groupby("ano")[["peso_kg", "valor_fob_dolares"]].sum()
SEIS = ["Alemanha", "Estados Unidos", "Bélgica", "Itália", "Japão", "China"]
FONTE = "Fonte: Comex Stat."


# ---------- 6.1 ----------

def basta_numero():
    eua = DESTINO["Estados Unidos"].loc[[2024, 2025]]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.4), width_ratios=[1, 1.35])
    a.bar(["2024", "2025"], eua, color=AZUL, width=0.6)
    a.set_title("Café para os EUA, mil toneladas", fontsize=11.5)
    a.grid(axis="y")
    limpar(b)
    b.set(xlim=(0, 1), ylim=(0, 1))
    b.text(0.12, 0.52, "−25%", fontsize=52, fontweight="bold", color=LARANJA, va="center")
    b.text(0.12, 0.2, "foi a queda do café vendido aos Estados Unidos:\nde 238 mil toneladas, em 2024, para 178 mil, em 2025.", fontsize=11.5, va="center")
    print((eua[2025] / eua[2024] - 1).round(3))
    fig.tight_layout(w_pad=2)
    salvar(fig, "basta-numero")


def vida_inclinacao():
    t = ler("tabuas_mortalidade_mg_brasil_2000_2070")
    t = t[(t["idade_inicial"] == 0) & t["ano"].isin([2019, 2021])]
    t = t.pivot_table(index=["local", "sexo"], columns="ano", values="expectativa_de_vida")
    print((t[2021] - t[2019]).round(2).to_dict())
    t = t + 0.001    # o arquivo traz 69,25, já arredondado de 69,2527: o certo, com uma casa, é 69,3
    fig, ax = plt.subplots(figsize=(7, 4.3))
    for sexo in ("Mulheres", "Homens"):
        for local, cor, texto in (("Brasil", "#aab1bb", APOIO), ("Minas Gerais", LARANJA, LARANJA)):
            antes, depois = t.loc[(local, sexo)]
            ax.plot([0, 1], [antes, depois], color=cor, linewidth=2.8, marker="o", markersize=7)
            ax.text(-0.05, antes, f"{sexo}, {local}   {numero(antes, 1)}", ha="right", va="center", color=texto, fontsize=11.5)
            ax.text(1.05, depois, numero(depois, 1), ha="left", va="center", color=texto, fontsize=11.5)
    for x in (0, 1):
        ax.axvline(x, color=GRADE, zorder=0)
    ax.set(xlim=(-1.1, 1.25), ylim=(68.4, 81.4), yticks=[])
    ax.set_xticks([0, 1], ["2019", "2021"], fontsize=12, color=TEXTO)
    ax.spines[["left", "bottom"]].set_visible(False)
    salvar(fig, "vida-inclinacao")


def linhas_base(ax, cores, larguras):
    for p in SEIS:
        ax.plot(DESTINO.index, DESTINO[p], color=cores[p], linewidth=larguras[p], zorder=3 if larguras[p] > 2.3 else 2,
                solid_capstyle="round")


ROTULOS = {"Alemanha": 214, "Estados Unidos": 178, "Bélgica": 80, "Itália": 111, "Japão": 95.5, "China": 52}


def rotular(ax, cores, tamanho=10.5, x=2025.2):
    for p in SEIS:
        ax.text(x, ROTULOS[p], p, color=cores[p], va="center", fontsize=tamanho,
                fontweight="bold" if cores[p] == LARANJA else "normal")


def entulho(ax):
    cores = dict(zip(SEIS, PALETA + ["#e0ac2b", "#d1495b"]))
    for p, m in zip(SEIS, "osD^vX"):
        ax.plot(DESTINO.index, DESTINO[p], color=cores[p], marker=m, markersize=5.5, linewidth=1.6, label=p)
    ax.grid(color="#8f959d", linewidth=0.9)
    for lado in ax.spines.values():
        lado.set(visible=True, color="black", linewidth=1.4)
    ax.set_xticks(DESTINO.index, [f"01/01/{a}" for a in DESTINO.index], rotation=45, ha="right", fontsize=8)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.2f}")
    ax.set_facecolor("#eceef1")
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1.01, 1), edgecolor="black", title="pais_destino", title_fontsize=8)
    ax.set_title("Exportação de café por país de destino", loc="center", fontsize=11.5)


def limpo(ax, destaque):
    cinza = {p: "#9aa3b0" for p in SEIS}
    cores = {**cinza, **({"Estados Unidos": LARANJA} if destaque else {})}
    linhas_base(ax, cores, {p: 3.2 if destaque and p == "Estados Unidos" else 1.8 for p in SEIS})
    rotular(ax, cores)
    ax.set(xticks=[2015, 2020, 2025], ylim=(0, 300), xlim=(2014.8, 2027.6), yticks=[0, 100, 200])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_bounds(2015, 2025)


def entulho_limpeza():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.4, 4), width_ratios=[1, 1.1])
    entulho(a)
    limpo(b, False)
    b.set_title("Café exportado, mil toneladas", fontsize=11.5)
    fig.tight_layout(w_pad=1.5)
    salvar(fig, "entulho-limpeza")


def com_mensagem():
    fig, ax = plt.subplots(figsize=(8.4, 4.7))
    limpo(ax, True)
    eua = DESTINO["Estados Unidos"]
    for ano, dy in ((2024, 13), (2025, -17)):
        ax.plot(ano, eua[ano], "o", color=LARANJA, markersize=7, zorder=5)
        ax.text(ano + (0 if ano == 2024 else -0.15), eua[ano] + dy, numero(eua[ano]), color=LARANJA, fontweight="bold", ha="center", va="center")
    ax.annotate("De agosto a novembro de 2025,\no café brasileiro pagou tarifa\nextra nos Estados Unidos.", (2024.75, 188), xytext=(2020.1, 158),
                fontsize=10, color=TEXTO, va="center", arrowprops={"arrowstyle": "-", "color": APOIO, "linewidth": 0.8, "shrinkB": 4})
    fig.text(0.055, 1.045, "Os Estados Unidos compraram 25% menos café em 2025", fontsize=15, fontweight="bold")
    fig.text(0.055, 0.985, "Café exportado pelo Sul de Minas, em mil toneladas, para seis destinos", fontsize=11, color=APOIO)
    fig.text(0.055, -0.005, FONTE, fontsize=9.5, color=APOIO)
    fig.tight_layout()
    salvar(fig, "com-mensagem")


def dois_destaques():
    fig, eixos = plt.subplots(1, 2, figsize=(10, 3.9), sharey=True)
    for ax, pais, titulo in [(eixos[0], "Estados Unidos", "Os Estados Unidos compraram 25% menos"),
                             (eixos[1], "China", "A China quadruplicou as compras desde 2022")]:
        cores = {p: LARANJA if p == pais else "#b5bac1" for p in SEIS}
        linhas_base(ax, cores, {p: 3.2 if p == pais else 1.5 for p in SEIS})
        rotular(ax, cores, 9.5)
        ax.set(xticks=[2015, 2020, 2025], ylim=(0, 300), xlim=(2014.8, 2028.2), yticks=[0, 100, 200])
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_bounds(2015, 2025)
        ax.set_title(titulo, fontsize=11.5)
    fig.tight_layout()
    salvar(fig, "dois-destaques")


# ---------- 6.2 ----------

def cartoes():
    textos = [("Situação", "Os Estados Unidos e a Alemanha são os dois maiores compradores do café da região"),
              ("Mudança", "Em 2025, o preço subiu 61%, e a região recebeu 53% mais"),
              ("Tensão", "O volume caiu, e os Estados Unidos compraram 25% menos"),
              ("Saída", "Japão, Países Baixos e China compraram mais"),
              ("Pedido", "Usar parte do ganho para ampliar as vendas nesses mercados")]
    fig, ax = plt.subplots(figsize=(10, 2.5))
    for i, (t, corpo) in enumerate(textos):
        ax.add_patch(Rectangle((i * 1.06, 0), 1, 1.1, color="#fde3d3" if t == "Pedido" else "#fff3c9"))
        ax.text(i * 1.06 + 0.07, 0.98, f"{i + 1}. {t}", fontweight="bold", fontsize=11.5, va="top")
        ax.text(i * 1.06 + 0.07, 0.78, textwrap.fill(corpo, 18), fontsize=9.2, va="top", linespacing=1.35)
    ax.set(xlim=(-0.02, 5.26), ylim=(-0.02, 1.12))
    limpar(ax)
    salvar(fig, "cartoes-historia")


def sequencia():
    preco = ANO["valor_fob_dolares"] / ANO["peso_kg"]
    valor, volume = ANO["valor_fob_dolares"] / 1e9, ANO["peso_kg"] / 1e9
    print(valor.tail(2).round(2).to_dict(), preco.tail(2).round(2).to_dict(), volume.tail(2).round(2).to_dict(), (valor.pct_change().iloc[-1], preco.pct_change().iloc[-1], volume.pct_change().iloc[-1]))
    var = (DESTINO.loc[2025] - DESTINO.loc[2024]).dropna().sort_values()
    var = var[["Estados Unidos", "Bélgica", "Alemanha", "China", "Países Baixos (Holanda)", "Japão"]].rename({"Países Baixos (Holanda)": "Países Baixos"})
    fig, eixos = plt.subplots(1, 3, figsize=(10.4, 3.7))
    for ax, s, titulo, casas in [(eixos[0], valor, "1. A região nunca recebeu tanto", 1), (eixos[1], volume, "2. E vendeu menos café", 2)]:
        ax.plot(s.index, s, color=CINZA, linewidth=2.2)
        ax.plot(s.index[-2:], s.iloc[-2:], color=LARANJA, linewidth=3.2)
        for ano in (2024, 2025):
            ax.plot(ano, s[ano], "o", color=LARANJA)
        ax.text(2025.3, s[2025], numero(s[2025], casas), color=LARANJA, fontweight="bold", va="center")
        ax.text(2023.7, s[2024] * 1.03, numero(s[2024], casas), color=LARANJA, fontweight="bold", va="bottom", ha="right")
        ax.set(ylim=(0, s.max() * 1.18), xticks=[2015, 2020, 2025], yticks=[], xlim=(2014.7, 2027.2))
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_bounds(2015, 2025)
        ax.set_title(titulo, fontsize=11.5, pad=20)
    eixos[0].text(0, 1.03, "Bilhões de dólares", transform=eixos[0].transAxes, fontsize=10, color=APOIO)
    eixos[1].text(0, 1.03, "Milhões de toneladas", transform=eixos[1].transAxes, fontsize=10, color=APOIO)
    c = eixos[2]
    c.barh(range(6), var[::-1], color=[AZUL if v > 0 else LARANJA for v in var[::-1]], height=0.66)
    for i, (n, v) in enumerate(var[::-1].items()):
        c.text(v + (2 if v > 0 else -2), i, numero(v) if v < 0 else "+" + numero(v), va="center", ha="left" if v > 0 else "right", fontsize=10)
        c.text(-3 if v > 0 else 3, i, n, va="center", ha="right" if v > 0 else "left", fontsize=10)
    c.axvline(0, color=APOIO, linewidth=1)
    c.set(xlim=(-78, 62))
    limpar(c)
    c.set_title("3. Os maiores clientes recuaram", fontsize=11.5, pad=20)
    c.text(0, 1.03, "Mil toneladas, 2025 menos 2024", transform=c.transAxes, fontsize=10, color=APOIO)
    fig.tight_layout(w_pad=1.6)
    salvar(fig, "sequencia-historia")


def micro():
    m = emprego[(emprego["mes"] == 12)].pivot_table(index="ano", columns="microrregiao", values="estoque", aggfunc="sum")
    return m[m.iloc[-1].nlargest(5).index] / 1000


def reforma_passos():
    m = micro()
    print(m.round(1).to_string(), (m.loc[2025] / m.loc[2020] - 1).round(3).to_dict(), (m.loc[2025] - m.loc[2020]).round(1).to_dict())
    fig, eixos = plt.subplots(2, 2, figsize=(10.2, 7.4))
    a, b, c, d = eixos.flat
    largura = 0.13
    for i, ano in enumerate(m.index):
        a.bar(np.arange(5) + (i - 2.5) * largura, m.loc[ano], largura, label=str(ano), color=(PALETA + ["#e0ac2b", "#d1495b"])[i], edgecolor="black", linewidth=0.6)
    a.set_xticks(range(5), ["Pouso\nAlegre", "Varginha", "Poços de\nCaldas", "S. S. do\nParaíso", "Passos"], fontsize=9)
    a.grid(axis="y", color="#8f959d")
    for lado in a.spines.values():
        lado.set(visible=True, color="black")
    a.legend(ncols=3, fontsize=8, loc="upper right")
    a.set_ylim(0, 165)
    a.set_title("0. O original")
    cores = dict(zip(m.columns, PALETA + ["#e0ac2b"]))
    nomes = {"São Sebastião do Paraíso": "S. S. do Paraíso"}

    def linhas(ax, cor, largura, rotulo=True):
        for n in m.columns:
            ax.plot(m.index, m[n], color=cor[n], linewidth=largura[n], zorder=3 if largura[n] > 2.5 else 2)
            if rotulo:
                ax.text(2025.12, m.loc[2025, n], nomes.get(n, n), color=cor[n], va="center", fontsize=9.5,
                        fontweight="bold" if largura[n] > 2.5 else "normal")
        ax.set(ylim=(0, 150), xticks=m.index)

    linhas(b, cores, dict.fromkeys(m.columns, 2), rotulo=False)
    for n in m.columns:
        b.plot([], [], color=cores[n], label=nomes.get(n, n))
    b.legend(fontsize=8, frameon=False, ncols=3, loc="lower center", bbox_to_anchor=(0.5, -0.32))
    b.grid(color="#b5bac1")
    b.set_title("1. Outro visual: linhas")
    apagado = {n: "#8b939e" for n in m.columns}
    linhas(c, apagado, dict.fromkeys(m.columns, 1.8))
    c.set(xlim=(2019.9, 2027.1), yticks=[0, 50, 100])
    c.spines["left"].set_visible(False)
    c.spines["bottom"].set_bounds(2020, 2025)
    c.set_title("2. Sem entulho")
    linhas(d, {**apagado, "Pouso Alegre": LARANJA}, {n: 3.2 if n == "Pouso Alegre" else 1.8 for n in m.columns})
    d.set(xlim=(2019.9, 2027.1), yticks=[])
    d.spines["left"].set_visible(False)
    d.spines["bottom"].set_bounds(2020, 2025)
    d.set_title("3. Um destaque")
    for ano, ha in ((2020, "left"), (2025, "right")):
        d.text(ano, m.loc[ano, "Pouso Alegre"] + 8, numero(m.loc[ano, "Pouso Alegre"]), color=LARANJA, fontweight="bold", ha=ha)
    fig.tight_layout(h_pad=2.2, w_pad=2)
    salvar(fig, "reforma-passos")


def inicio_muda():
    s = DESTINO["Estados Unidos"]
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3.3))
    for ax, ini, titulo in [(eixos[0], 2023, "Desde 2023: tudo como antes"), (eixos[1], 2022, "Desde 2022: queda de um terço")]:
        t = s.loc[ini:]
        ax.plot(t.index, t, color=LARANJA, linewidth=3, marker="o")
        ax.set(ylim=(0, 300), xticks=t.index, yticks=[], xlim=(ini - 0.3, 2025.3))
        for ano, v in t.items():
            ax.text(ano, v + 16, numero(v), ha="center", color=LARANJA, fontweight="bold")
        ax.spines["left"].set_visible(False)
        ax.set_title(titulo)
    print((s[2025] / s[2022] - 1).round(3), (s[2025] / s[2023] - 1).round(3))
    fig.tight_layout()
    salvar(fig, "inicio-muda")


gerar([basta_numero, vida_inclinacao, entulho_limpeza, com_mensagem, dois_destaques, cartoes, sequencia, reforma_passos, inicio_muda])
