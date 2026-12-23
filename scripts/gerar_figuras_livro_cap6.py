"""Gera as figuras do capítulo 6 do livro, em livro/figuras/.

Seção 6.1  vida-entulho.svg, vida-dois-focos.svg, vida-inclinacao.svg, vida-anotada.svg
Seção 6.2  exportacao-passos.svg, exportacao-arco.svg

Uso: python3 scripts/gerar_figuras_livro_cap6.py
"""
import matplotlib.pyplot as plt
import pandas as pd

from gerar_figuras_livro import APOIO, AZUL, CINZA, GRADE, LARANJA, TEXTO, salvar
from gerar_figuras_livro_cap4 import DADOS, varginha, virgula

tabuas = pd.read_csv(DADOS / "tabuas_mortalidade_mg_brasil_2000_2070.csv")
vida = tabuas[(tabuas["idade_inicial"] == 0) & (tabuas["ano"] <= 2022)]
minas = vida[vida["local"] == "Minas Gerais"].pivot(index="ano", columns="sexo", values="expectativa_de_vida")

ano = varginha.groupby("ano")[["peso_kg", "valor_fob_dolares"]].sum()
ano["mil_t"] = ano["peso_kg"] / 1e6
ano["bi"] = ano["valor_fob_dolares"] / 1e9
ano["preco"] = ano["valor_fob_dolares"] / ano["peso_kg"]


def limpo(ax):
    ax.tick_params(length=0)
    ax.grid(axis="y", color=GRADE)


def vida_entulho():
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.9))
    a.set_facecolor("#e9ecf0")
    for coluna, cor, marca in (("Homens", "#2ca02c", "s"), ("Mulheres", "#d62728", "D")):
        a.plot(minas.index, minas[coluna], color=cor, marker=marca, markersize=5, linewidth=1.5, label=f"Expectativa de vida ao nascer - {coluna}")
        for x, y in minas[coluna].items():
            if x % 2 == 0:
                a.text(x, y + 0.45, f"{y:.2f}", fontsize=6, rotation=45, ha="center")
    a.grid(True, color="#8d939c", linewidth=0.8)
    a.set_xticks(range(2000, 2023, 2), [f"01/01/{x}" for x in range(2000, 2023, 2)], rotation=45, ha="right", fontsize=7.5)
    a.set_yticks(range(66, 85, 2), [f"{x},000" for x in range(66, 85, 2)], fontsize=8)
    a.legend(fontsize=7, loc="upper left", frameon=True)
    for lado in a.spines.values():
        lado.set(visible=True, color="black", linewidth=1.5)
    a.set_ylim(66, 85)
    a.set_title("TÁBUA DE MORTALIDADE - MG", fontsize=11, loc="center")
    b.plot(minas.index, minas["Mulheres"], color=AZUL, linewidth=2.6)
    b.plot(minas.index, minas["Homens"], color=LARANJA, linewidth=2.6)
    b.text(2010, 79.4, "Mulheres", color=AZUL, fontweight="bold", ha="center")
    b.text(2010, 69.1, "Homens", color=LARANJA, fontweight="bold", ha="center")
    b.set(ylim=(66, 85), yticks=[70, 75, 80], xticks=[2000, 2010, 2020])
    b.set_yticklabels(["70 anos", "75", "80"])
    limpo(b)
    b.set_title("Expectativa de vida em Minas Gerais", fontsize=12)
    fig.tight_layout(w_pad=3)
    salvar(fig, "vida-entulho")


def vida_dois_focos():
    m = minas.loc[2010:]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 3.9), sharey=True)
    for ax in (a, b):
        ax.set(ylim=(69, 82.5), yticks=[70, 75, 80], xticks=[2010, 2015, 2020], xlim=(2009.6, 2024.4))
        limpo(ax)
    for coluna in ("Mulheres", "Homens"):
        a.plot(m.index, m[coluna], color="#b9bfc8", linewidth=2)
        a.plot(m.loc[2019:2021].index, m.loc[2019:2021, coluna], color=LARANJA, linewidth=3.4, solid_capstyle="round")
        a.text(2022.3, m.loc[2022, coluna], coluna, color=APOIO, va="center", fontsize=10.5)
        queda = m.loc[2021, coluna] - m.loc[2019, coluna]
        a.text(2020.15, m.loc[2021, coluna] - 0.9, f"{virgula(queda, 1)} anos", color=LARANJA, fontweight="bold", ha="center", fontsize=11)
        b.plot(m.index, m[coluna], color=AZUL, linewidth=2.6)
        b.text(2022.3, m.loc[2022, coluna], coluna, color=AZUL, va="center", fontsize=10.5, fontweight="bold")
        print("   ", coluna, queda)
    for x in (2010, 2022):
        h, w = m.loc[x, "Homens"], m.loc[x, "Mulheres"]
        b.plot([x, x], [h, w], color=APOIO, linewidth=1.4, linestyle=(0, (3, 2)))
        b.text(x + 0.25 if x == 2010 else x - 0.25, 75.3, f"{virgula(w - h, 1)} anos", ha="left" if x == 2010 else "right", fontsize=11, fontweight="bold")
    a.set_title("A pandemia tirou três anos da\nexpectativa de vida dos mineiros", fontsize=12.5)
    b.set_title("As mineiras vivem seis anos a mais,\ne a distância vem caindo", fontsize=12.5)
    a.set_ylabel("Anos, ao nascer")
    fig.tight_layout(w_pad=2)
    salvar(fig, "vida-dois-focos")


def vida_inclinacao():
    fig, ax = plt.subplots(figsize=(6.4, 4.3))
    for local, sexo in (("Minas Gerais", "Mulheres"), ("Brasil", "Mulheres"), ("Minas Gerais", "Homens"), ("Brasil", "Homens")):
        s = vida[(vida["local"] == local) & (vida["sexo"] == sexo)].set_index("ano")["expectativa_de_vida"]
        cor = LARANJA if local == "Minas Gerais" else "#aab1bb"
        ax.plot([0, 1], [s[2019], s[2021]], color=cor, linewidth=2.8, marker="o", markersize=7)
        texto = LARANJA if local == "Minas Gerais" else APOIO
        ax.text(-0.05, s[2019], f"{sexo}, {local}   {virgula(s[2019], 1)}", ha="right", va="center", color=texto, fontsize=11)
        ax.text(1.05, s[2021], virgula(s[2021], 1), ha="left", va="center", color=texto, fontsize=11)
        print("   ", local, sexo, round(s[2021] - s[2019], 2))
    for x in (0, 1):
        ax.axvline(x, color=GRADE, zorder=0)
    ax.set(xlim=(-1.05, 1.25), ylim=(68.4, 81.4), yticks=[], xticks=[0, 1])
    ax.set_xticklabels(["2019", "2021"], fontsize=12, color=TEXTO)
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(length=0)
    salvar(fig, "vida-inclinacao")


def vida_anotada():
    m = minas["Ambos"].loc[2010:]
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    ax.axvspan(2019.5, 2021.5, color="#fdeee6", zorder=0)
    ax.plot(m.index, m, color="#9aa3af", linewidth=2.4)
    ax.plot(m.loc[2019:2021].index, m.loc[2019:2021], color=LARANJA, linewidth=3.6, solid_capstyle="round")
    for x, dx, dy, alinha in ((2019, -8, 9, "right"), (2021, 0, -20, "center"), (2022, 8, -3, "left")):
        ax.plot(x, m[x], "o", color=LARANJA, markersize=7)
        ax.annotate(virgula(m[x], 1), (x, m[x]), xytext=(dx, dy), textcoords="offset points", ha=alinha, fontweight="bold", color=LARANJA)
    ax.text(2020.5, 78.65, "Pandemia\nde COVID-19", ha="center", va="top", fontsize=10.5, color=APOIO)
    ax.text(2010, 73.6, "Entre 2010 e 2019, o ganho foi de\n2,4 anos, quase sem interrupção.", fontsize=10.5, color=APOIO, va="top")
    ax.text(2022.25, 75.6, "Em 2022, ainda\nfaltavam 8 meses\npara o nível de 2019.", fontsize=10.5, color=APOIO, va="top")
    ax.set(ylim=(72, 79), yticks=[72, 74, 76, 78], xticks=[2010, 2013, 2016, 2019, 2022], xlim=(2009.6, 2025))
    limpo(ax)
    ax.set_title("A pandemia tirou três anos da expectativa de vida dos mineiros\n", fontsize=13.5)
    ax.text(0, 1.03, "Expectativa de vida ao nascer, em anos, Minas Gerais", transform=ax.transAxes, fontsize=11, color=APOIO)
    print("   ", m.loc[[2010, 2019, 2021, 2022]].to_dict())
    salvar(fig, "vida-anotada")


def exportacao_passos():
    d = ano.loc[2005:]
    fig, eixos = plt.subplots(2, 2, figsize=(10, 7))
    a, b, c, e = eixos.ravel()
    a.bar(d.index, d["mil_t"], color="#7fb0ea", label="Peso")
    a2 = a.twinx()
    a2.plot(d.index, d["bi"], color="#d62728", marker="s", linewidth=2, label="Valor")
    a2.spines["right"].set_visible(True)
    a2.set_ylabel("US$ bilhões", fontsize=10)
    a.set_ylabel("Mil toneladas", fontsize=10)
    a.grid(True, color="#c4c9d0")
    a.legend(loc="upper left", fontsize=9)
    a2.legend(loc="upper center", fontsize=9)
    a.set_title("1. Dois eixos, duas legendas", fontsize=12)
    b.remove()
    caixa = eixos[0, 1].get_subplotspec().subgridspec(2, 1, hspace=0.35)
    b1, b2 = fig.add_subplot(caixa[0]), fig.add_subplot(caixa[1])
    b1.plot(d.index, d["mil_t"], color=AZUL, linewidth=2.2)
    b2.plot(d.index, d["bi"], color=AZUL, linewidth=2.2)
    b1.set(ylim=(0, 620), yticks=[0, 300, 600])
    b2.set(ylim=(0, 3.5), yticks=[0, 1.5, 3])
    b2.set_yticklabels(["0", "1,5", "3"])
    b1.set_title("2. Um painel para cada medida", fontsize=12)
    b1.text(2005, 500, "Mil toneladas", fontsize=10, color=APOIO)
    b2.text(2005, 2.7, "US$ bilhões", fontsize=10, color=APOIO)
    b1.tick_params(labelbottom=False)
    c.plot(d.index, d["preco"], color=AZUL, linewidth=2.4)
    c.set_title("3. A medida que responde: dólares por quilo", fontsize=12)
    e.plot(d.index, d["preco"], color="#9aa3af", linewidth=2.2)
    for x0, x1 in ((2009, 2011), (2020, 2025)):
        e.plot(d.loc[x0:x1].index, d.loc[x0:x1, "preco"], color=LARANJA, linewidth=3.2, solid_capstyle="round")
    for x, dy in ((2011, 8), (2013, -17), (2025, 6)):
        e.plot(x, d.loc[x, "preco"], "o", color=LARANJA if x != 2013 else APOIO, markersize=6)
        e.annotate(virgula(d.loc[x, "preco"], 2), (x, d.loc[x, "preco"]), xytext=(0, dy), textcoords="offset points", ha="center", fontweight="bold",
                   color=LARANJA if x != 2013 else APOIO)
    e.set_title("4. O preço já subiu assim, e caiu em dois anos", fontsize=12)
    for ax in (c, e):
        ax.set(ylim=(0, 7.6), yticks=[0, 2, 4, 6])
    for ax in (a, b1, b2, c, e):
        ax.set_xticks([2005, 2010, 2015, 2020, 2025])
        ax.tick_params(length=0, labelsize=10)
        if ax is not a:
            ax.grid(axis="y", color=GRADE)
    fig.tight_layout(h_pad=2, w_pad=2)
    salvar(fig, "exportacao-passos")


def exportacao_arco():
    d = ano.loc[2005:]
    fig, eixos = plt.subplots(1, 3, figsize=(10.4, 3.5), sharey=True)
    titulos = ("Começo: em 2025, o quilo\nvaleu o triplo de 2020", "Meio: em 2011 também\nhouve um pico", "Fim: planeje com o preço\nde um ano comum")
    media = d.loc[2012:2020, "preco"].mean()
    for ax, t in zip(eixos, titulos):
        ax.plot(d.index, d["preco"], color="#d3d7dd", linewidth=2)
        ax.set(ylim=(0, 7.6), yticks=[0, 2, 4, 6], xticks=[2005, 2015, 2025], xlim=(2004.5, 2026.5))
        limpo(ax)
        ax.set_title(t, fontsize=12)
    a, b, c = eixos

    def trecho(ax, x0, x1, cor=LARANJA):
        ax.plot(d.loc[x0:x1].index, d.loc[x0:x1, "preco"], color=cor, linewidth=3.2, solid_capstyle="round")

    def valor(ax, x, dy=7, dx=0, cor=LARANJA):
        ax.plot(x, d.loc[x, "preco"], "o", color=cor, markersize=6)
        ax.annotate(virgula(d.loc[x, "preco"], 2), (x, d.loc[x, "preco"]), xytext=(dx, dy), textcoords="offset points", ha="center", fontweight="bold", color=cor)

    trecho(a, 2020, 2025)
    valor(a, 2020, -18)
    valor(a, 2025)
    trecho(b, 2009, 2013)
    valor(b, 2009, -18)
    valor(b, 2011)
    valor(b, 2013, -18, 6)
    c.axhline(media, color=AZUL, linewidth=2.4, linestyle=(0, (5, 2)))
    c.text(2005, 1.05, f"Média de 2012 a 2020: {virgula(media, 2)}", color=AZUL, fontweight="bold", fontsize=10.5)
    a.set_ylabel("Dólares por quilo")
    print("    média 2012-2020:", media, d["preco"].round(2).to_dict())
    fig.tight_layout()
    salvar(fig, "exportacao-arco")


if __name__ == "__main__":
    for figura in (vida_entulho, vida_dois_focos, vida_inclinacao, vida_anotada, exportacao_passos, exportacao_arco):
        figura()
