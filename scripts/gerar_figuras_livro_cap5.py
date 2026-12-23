"""Gera as figuras paradas do capítulo 5 do livro, em livro/figuras/.

Seção 5.1  tres-familias.svg
Seção 5.2  juntas-separadas.svg, visoes-ligadas.svg
Seção 5.3  filtro-idade.svg, saldo-agregado.svg
Seção 5.4  mapa-foco.svg, zoom-semantico.svg

As telas dos apps (app-*.png) vêm de scripts/capturar_apps_livro.js.

Uso: python3 scripts/gerar_figuras_livro_cap5.py
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle

from gerar_figuras_livro import APOIO, AZUL, CINZA, GRADE, LARANJA, TEXTO, indicadores, salvar
from gerar_figuras_livro_cap4 import DADOS, MALHA, centro, emprego, enxugar, nua, virgula

emprego["data"] = pd.to_datetime(dict(year=emprego["ano"], month=emprego["mes"], day=1))
emprego["mil"] = emprego["estoque"] / 1000
MICRO = indicadores.set_index("cod_ibge")["microrregiao"]


def eixo_anos(ax, passo=2):
    ax.xaxis.set_major_locator(mdates.YearLocator(passo))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.grid(axis="y", color=GRADE)
    ax.tick_params(length=0, labelsize=10.5)


def tres_familias():
    cidade = lambda nome: emprego[emprego["municipio"] == nome]
    v = cidade("Varginha")
    fig, eixos = plt.subplots(1, 3, figsize=(10, 3.2))
    a, b, c = eixos
    a.plot(v["data"], v["mil"], color="#c9ced6", linewidth=1.8)
    e = cidade("Extrema")
    a.plot(e["data"], e["mil"], color=AZUL, linewidth=2.4)
    a.text(pd.Timestamp("2025-04-01"), 32, "Extrema", color=AZUL, fontweight="bold", ha="center")
    a.text(pd.Timestamp("2021-02-01"), 42, "Varginha", color=APOIO, ha="center")
    b.plot(v["data"], v["mil"], color="#c9ced6", linewidth=1.8)
    p = v[(v["ano"] == 2020) & (v["mes"] == 6)].iloc[0]
    b.plot(p["data"], p["mil"], "o", color=LARANJA, markersize=9)
    b.annotate(f"Junho de 2020\n{virgula(p['estoque'])} empregos", (p["data"], p["mil"]), xytext=(14, -26), textcoords="offset points",
               fontsize=10.5, color=LARANJA, fontweight="bold")
    c.plot(v["data"], v["mil"], color=AZUL, linewidth=2.4, marker="o", markersize=4)
    for ax, t in zip(eixos, ("Mudar: outra cidade", "Selecionar: um mês", "Navegar: mais de perto")):
        ax.set_title(t, fontsize=12.5)
        eixo_anos(ax)
    for ax in (a, b):
        ax.set(ylim=(15, 50), yticks=[20, 30, 40, 50])
    c.set(xlim=(pd.Timestamp("2025-01-01"), pd.Timestamp("2026-10-20")), ylim=(45, 48.5), yticks=[45, 46, 47, 48])
    eixo_anos(c, 1)
    a.set_ylabel("Mil empregos")
    print("   ", p["estoque"], v["mil"].min(), v[v["ano"] >= 2025]["mil"].agg(["min", "max"]).to_dict())
    fig.tight_layout()
    salvar(fig, "tres-familias")


def juntas_separadas():
    t = emprego.groupby(["data", "microrregiao"])["estoque"].sum().unstack()
    indice = t / t.loc["2020-12-01"] * 100
    ordem = indice.loc["2025-12-01"].sort_values(ascending=False).index
    print("   ", indice.loc["2025-12-01"].round(1).sort_values().to_dict())
    cores = plt.get_cmap("tab10").colors
    fig = plt.figure(figsize=(10.4, 4.3))
    a = fig.add_axes([0.05, 0.1, 0.33, 0.78])
    for nome, cor in zip(ordem, cores):
        a.plot(indice.index, indice[nome], color=cor, linewidth=1.8)
    a.set_title("Juntas", fontsize=12.5)
    a.set(ylim=(92, 148), yticks=[100, 120, 140])
    eixo_anos(a)
    for k, nome in enumerate(ordem):
        ax = fig.add_axes([0.43 + 0.117 * (k % 5), 0.55 - 0.45 * (k // 5), 0.1, 0.33])
        for outra in ordem:
            ax.plot(indice.index, indice[outra], color="#e2e5ea", linewidth=0.7)
        ax.plot(indice.index, indice[nome], color=AZUL, linewidth=2)
        ax.set_title({"São Sebastião do Paraíso": "S. S. do Paraíso", "Santa Rita do Sapucaí": "Santa Rita"}.get(nome, nome), fontsize=9)
        ax.set(ylim=(92, 148), yticks=[100, 120, 140])
        eixo_anos(ax, 3)
        ax.tick_params(labelsize=8, labelleft=k % 5 == 0)
    fig.text(0.43, 0.965, "Separadas, na ordem do crescimento", fontsize=12.5, fontweight="bold", color=TEXTO)
    salvar(fig, "juntas-separadas")


def visoes_ligadas():
    v = emprego[(emprego["ano"] == 2025) & (emprego["mes"] == 12)].set_index("cod_ibge")["estoque"]
    d = indicadores.set_index("cod_ibge")
    taxa = (v / d["populacao_2022"] * 1000).reindex(d.index)
    marcados = taxa.index[taxa > 300]
    print("   ", d.loc[marcados, "municipio"].tolist(), d.loc[marcados, "microrregiao"].nunique())
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={"width_ratios": [1.15, 1]})
    a.scatter(d["populacao_2022"], taxa, color=CINZA, s=26, alpha=0.7, linewidth=0)
    a.scatter(d.loc[marcados, "populacao_2022"], taxa[marcados], color=LARANJA, s=44, zorder=3)
    a.axhspan(300, 800, xmin=0.02, xmax=0.98, facecolor="none", edgecolor=APOIO, linestyle="--", linewidth=1.2)
    a.set_xscale("log")
    a.set(xticks=[2000, 10000, 50000], ylim=(0, 820), yticks=[0, 200, 400, 600, 800], xlabel="População em 2022", ylabel="Empregos por mil habitantes")
    a.set_xticklabels(["2 mil", "10 mil", "50 mil"])
    a.minorticks_off()
    a.grid(color=GRADE)
    a.tick_params(length=0)
    for codigo, partes in MALHA.items():
        b.add_collection(PolyCollection(partes, facecolor=LARANJA if codigo in marcados else "#e3e6ea", edgecolor="white", linewidth=0.5))
    b.autoscale_view()
    b.set_aspect(1 / np.cos(np.radians(21.7)))
    nua(b)
    a.set_title("O que marquei aqui...", fontsize=12.5)
    b.set_title("...aparece ali", fontsize=12.5, loc="center")
    fig.tight_layout()
    salvar(fig, "visoes-ligadas")


def filtro_idade():
    o = pd.read_csv(DADOS / "obitos_sul_de_minas_2020.csv")
    curtos = {"Doenças do aparelho circulatório": "Circulatório", "Doenças do aparelho respiratório": "Respiratório",
              "Doenças infecciosas e parasitárias": "Infecciosas", "Causas mal definidas": "Mal definidas",
              "Doenças endócrinas e metabólicas": "Endócrinas", "Neoplasias": "Câncer e tumores", "Causas externas": "Causas externas"}
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 3.5))
    for ax, (t, q) in zip(eixos, [("Todas as idades", o), ("Só de 15 a 39 anos", o[o["idade_anos"].between(15, 39)])]):
        n = q["capitulo_cid10"].value_counts().head(5)[::-1]
        ax.barh([curtos[c] for c in n.index], n, color=[LARANJA if c == "Causas externas" else CINZA for c in n.index], height=0.62)
        for i, valor in enumerate(n):
            ax.text(valor + n.max() * 0.02, i, virgula(valor), va="center", fontsize=11)
        ax.set_title(f"{t}: {virgula(len(q))} óbitos", fontsize=12.5)
        ax.set(xticks=[], xlim=(0, n.max() * 1.15))
        ax.spines[["left", "bottom"]].set_visible(False)
        ax.tick_params(length=0, labelcolor=TEXTO, labelsize=11)
        print("   ", t, n.to_dict())
    fig.tight_layout(w_pad=2)
    salvar(fig, "filtro-idade")


def saldo_agregado():
    s = emprego[emprego["ano"] == 2025].groupby("mes")["saldo"].sum() / 1000
    ano = emprego[emprego["ano"].between(2021, 2025)].groupby("ano")["saldo"].sum() / 1000
    print("   ", ano.round(1).to_dict(), s.round(1).to_dict())
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.4), gridspec_kw={"width_ratios": [1, 1.6]})
    a.bar(ano.index, ano, color=[CINZA] * 4 + [AZUL], width=0.65)
    b.bar(range(12), s, color=[AZUL if v > 0 else LARANJA for v in s], width=0.7)
    b.set_xticks(range(12), list("JFMAMJJASOND"))
    a.set_title("Por ano", fontsize=12.5)
    b.set_title("2025, mês a mês", fontsize=12.5)
    a.set_ylabel("Saldo de empregos, em mil")
    for ax in (a, b):
        ax.axhline(0, color=APOIO, linewidth=1)
        ax.grid(axis="y", color=GRADE)
        ax.spines["bottom"].set_visible(False)
        ax.tick_params(length=0)
    fig.tight_layout(w_pad=2)
    salvar(fig, "saldo-agregado")


def mapa_foco():
    """O mesmo foco, a microrregião de Varginha, pelos três caminhos."""
    foco = np.array([centro(c) for c in MALHA if MICRO[c] == "Varginha"]).mean(axis=0)
    esc = np.array([np.cos(np.radians(21.7)), 1])      # graus de longitude e latitude na mesma escala
    formas = {c: [(p - foco) * esc for p in partes] for c, partes in MALHA.items()}
    nome = indicadores.set_index("cod_ibge")["municipio"]
    fig, eixos = plt.subplots(1, 3, figsize=(10.2, 4))
    a, b, c = eixos

    def pinta(ax, f=lambda p: p, contorno="white", so=None, z=1, recorte=None, lw=0.5):
        for cod, partes in formas.items():
            if so is not None and MICRO[cod] != so:
                continue
            m = PolyCollection([f(p) for p in partes], facecolor="#a9c9ef" if MICRO[cod] == "Varginha" else "#e3e6ea", edgecolor=contorno,
                               linewidth=lw, zorder=z)
            ax.add_collection(m)
            if recorte is not None:
                m.set_clip_path(recorte)

    def nomes(ax, f, tamanho=7.5, dentro=None):
        for cod in formas:
            if MICRO[cod] == "Varginha" and nome[cod] in ("Varginha", "Três Pontas", "Três Corações", "Boa Esperança", "Campos Gerais", "Guapé"):
                x, y = f((centro(cod) - foco) * esc)
                if dentro is None or np.hypot(x - dentro[0], y - dentro[1]) < dentro[2] * 0.72:
                    ax.text(x, y, nome[cod], ha="center", va="center", fontsize=tamanho, zorder=9)

    # Omitir: fora do foco, só a mancha de cada microrregião
    for micro in MICRO.unique():
        pinta(a, contorno="#e3e6ea" if micro != "Varginha" else "white", so=micro)
    for micro in MICRO.unique():
        if micro != "Varginha":
            x, y = np.mean([(centro(k) - foco) * esc for k in formas if MICRO[k] == micro], axis=0)
            y += {"São Lourenço": 0.09, "Santa Rita do Sapucaí": -0.02}.get(micro, 0)
            x += {"São Lourenço": 0.08, "Santa Rita do Sapucaí": -0.1}.get(micro, 0)
            a.text(x, y, micro.replace("São Sebastião", "S. Sebastião").replace(" do ", "\ndo ").replace("Poços de", "Poços\nde"), ha="center", va="center",
                   fontsize=7.5, color=APOIO)
    # Sobrepor: a lente cobre um pedaço
    pinta(b)
    raio = 0.95
    lente = Circle((0, 0), raio, facecolor="white", edgecolor=APOIO, linewidth=1.6, zorder=3)
    b.add_patch(lente)
    aumento = lambda p: p * 2.1
    pinta(b, aumento, z=4, recorte=lente)
    b.add_patch(Circle((0, 0), raio, facecolor="none", edgecolor=APOIO, linewidth=1.6, zorder=5))
    nomes(b, aumento, 8, (0, 0, raio))

    # Distorcer: olho de peixe
    def peixe(p, alcance=1.5, d=2.6):
        p = np.atleast_2d(p)
        r = np.hypot(p[:, 0], p[:, 1])
        x = np.clip(r / alcance, 1e-9, None)
        k = np.where(x < 1, (d + 1) / (d * x + 1), 1)
        return p * k[:, None]

    pinta(c, peixe)
    nomes(c, lambda p: peixe(p)[0], 8)
    for ax, t in zip(eixos, ("Omitir", "Sobrepor", "Distorcer")):
        ax.autoscale_view()
        if ax is b:
            ax.set(xlim=a.get_xlim(), ylim=a.get_ylim())
        ax.set_aspect("equal")
        nua(ax)
        ax.set_title(t, fontsize=13, loc="center")
    fig.tight_layout()
    salvar(fig, "mapa-foco")


def zoom_semantico():
    v = emprego[emprego["municipio"] == "Varginha"]
    fig = plt.figure(figsize=(9, 3.4))
    taxa = "#2272b5"
    p = fig.add_axes([0.03, 0.42, 0.075, 0.2])
    p.set_facecolor(taxa)
    m = fig.add_axes([0.2, 0.3, 0.2, 0.42])
    m.plot(v["data"], v["mil"], color=AZUL, linewidth=2)
    m.text(0.05, 0.86, "Varginha", transform=m.transAxes, fontweight="bold", fontsize=12)
    m.set_ylim(30, 52)
    g = fig.add_axes([0.53, 0.12, 0.44, 0.76])
    g.plot(v["data"], v["mil"], color=AZUL, linewidth=2.4)
    g.set(ylim=(30, 50), yticks=range(30, 51, 5))
    eixo_anos(g, 1)
    g.set_title("Varginha, mil empregos com carteira", fontsize=12)
    ultimo = v.iloc[-1]
    g.annotate(virgula(ultimo["estoque"]), (ultimo["data"], ultimo["mil"]), xytext=(-4, 8), textcoords="offset points", ha="right", color=AZUL,
               fontweight="bold")
    for ax in (p, m):
        ax.set(xticks=[], yticks=[])
        for lado in ax.spines.values():
            lado.set(visible=True, color=CINZA)
    for x, t in ((0.0675, "Pouco espaço:\numa cor"), (0.3, "Espaço médio:\nnome e forma")):
        fig.text(x, 0.15 if x > 0.1 else 0.22, t, ha="center", va="center", fontsize=10.5, color=APOIO)
    salvar(fig, "zoom-semantico")


if __name__ == "__main__":
    for figura in (tres_familias, juntas_separadas, visoes_ligadas, filtro_idade, saldo_agregado, mapa_foco, zoom_semantico):
        figura()
    for nome in ("visoes-ligadas", "mapa-foco"):
        enxugar(nome)
