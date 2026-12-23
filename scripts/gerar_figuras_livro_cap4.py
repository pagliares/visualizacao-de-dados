"""Gera as figuras do capítulo 4 do livro, em livro/figuras/.

Seção 4.1  destinos-ordem.svg, destinos-calor.svg, destinos-empilhado.svg,
           proporcoes.svg, paralelas.svg
Seção 4.2  eixo-truncado.svg, xicaras.svg, barras-3d.svg, tinta.svg
Seção 4.3  tres-canais-da-cor.svg, crescimento-paletas.svg, daltonismo.svg,
           cor-destaque.svg
Seção 4.4  total-e-taxa.svg, projecoes.svg, ufs-quadrados.svg, recortes.svg
Seção 4.5  relevo-tres.svg, relevo-perfil.svg, vento.svg
Seção 4.6  caminho.svg, sorteios.svg, matriz.svg

Os dados vêm da pasta dados/. É inventado o vento da figura vento.svg, calculado
no próprio script. A simulação de daltonismo usa a matriz de Machado, Oliveira e
Fernandes (2009) para deuteranopia.

Uso: python3 scripts/gerar_figuras_livro_cap4.py
"""
import json
import re

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.colors import BoundaryNorm, TwoSlopeNorm, hsv_to_rgb, to_rgb
from matplotlib.patches import Rectangle

from gerar_figuras_livro import APOIO, AZUL, CINZA, GRADE, LARANJA, RAIZ, TEXTO, cafe, indicadores, salvar

DADOS = RAIZ / "dados"
ROXO, VERDE = "#b14fc5", "#1f9e77"
exportacao = pd.read_csv(DADOS / "exportacao_cafe_sul_de_minas_2000_2025.csv")
exportacao["mil_t"] = exportacao["peso_kg"] / 1e6
exportacao["pais"] = exportacao["pais_destino"].replace({"Países Baixos (Holanda)": "Países Baixos"})
varginha = exportacao[exportacao["municipio"] == "Varginha"]
emprego = pd.read_csv(DADOS / "emprego_formal_sul_de_minas_2020_2026.csv")
divisas = pd.read_csv(DADOS / "vizinhanca_sul_de_minas.csv")


def virgula(v, casas=0):
    return f"{v:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".").replace("-", "−")


def enxugar(nome):
    """Arredonda para duas casas as coordenadas dos mapas, que respondem por quase todo o tamanho do arquivo."""
    arquivo = RAIZ / "livro" / "figuras" / f"{nome}.svg"
    texto = arquivo.read_text(encoding="utf-8")
    curto = re.sub(r' d="[^"]*"', lambda m: re.sub(r"(\.\d\d)\d+", r"\1", m.group()), texto)
    arquivo.write_text(curto, encoding="utf-8")


def nua(ax):
    ax.set(xticks=[], yticks=[])
    for lado in ax.spines.values():
        lado.set_visible(False)


# ---------- Seção 4.1 ----------
def destinos_ordem():
    d = varginha[varginha["ano"] == 2024].groupby("pais")["mil_t"].sum().nlargest(12)
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 4.1))
    for ax, serie, titulo in [(eixos[0], d.sort_index(ascending=False), "Em ordem alfabética"), (eixos[1], d.sort_values(), "Em ordem de valor")]:
        ax.barh(serie.index, serie, color=AZUL, height=0.65)
        for i, v in enumerate(serie):
            ax.text(v + 1, i, virgula(v), va="center", fontsize=10)
        ax.set_title(titulo, fontsize=12.5)
        ax.set(xticks=[], xlim=(0, 96))
        ax.spines[["left", "bottom"]].set_visible(False)
        ax.tick_params(length=0, labelsize=10.5, labelcolor=TEXTO)
    fig.tight_layout(w_pad=2)
    salvar(fig, "destinos-ordem")


OITO = ["Alemanha", "Estados Unidos", "Bélgica", "Japão", "Itália", "China", "Países Baixos", "Coreia do Sul"]


def destinos_calor():
    t = varginha.pivot_table(index="pais", columns="ano", values="mil_t", aggfunc="sum").fillna(0).loc[OITO]
    fig, ax = plt.subplots(figsize=(9.2, 3.5))
    m = ax.pcolormesh(np.arange(1999.5, 2026), np.arange(-0.5, 8), t, cmap="Blues", vmin=0, vmax=160, edgecolor="white", linewidth=1)
    ax.invert_yaxis()
    ax.set(yticks=range(8), yticklabels=OITO, xticks=range(2000, 2026, 5))
    ax.tick_params(length=0, labelcolor=TEXTO)
    for lado in ax.spines.values():
        lado.set_visible(False)
    barra = fig.colorbar(m, ax=ax, pad=0.02, ticks=[0, 80, 160])
    barra.outline.set_visible(False)
    barra.set_label("Mil toneladas", fontsize=10.5, color=APOIO)
    salvar(fig, "destinos-calor")


def destinos_empilhado():
    grupos = ["Alemanha", "Estados Unidos", "Bélgica", "Outros"]
    d = varginha[varginha["ano"] >= 2016].assign(g=lambda q: q["pais"].where(q["pais"].isin(grupos), "Outros"))
    t = d.pivot_table(index="ano", columns="g", values="mil_t", aggfunc="sum")[grupos]
    cores = [AZUL, LARANJA, VERDE, "#d3d7dd"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.8), gridspec_kw={"width_ratios": [1.15, 1]})
    base = np.zeros(len(t))
    for g, cor in zip(grupos, cores):
        a.bar(t.index, t[g], bottom=base, color=cor, width=0.72, edgecolor="white", linewidth=0.8, label=g)
        base += t[g].to_numpy()
        if g != "Outros":
            b.plot(t.index, t[g], color=cor, linewidth=2.4)
            b.text(2025.2, t[g].iloc[-1], g, color=cor, fontweight="bold", va="center", fontsize=10.5)
    a.legend(frameon=False, ncol=4, fontsize=9.5, loc="upper left", bbox_to_anchor=(-0.05, 1.12), handlelength=1, columnspacing=1)
    a.set(ylim=(0, 600), xticks=range(2016, 2026, 3))
    b.set(ylim=(0, 130), xticks=range(2016, 2026, 3))
    a.set_title("Empilhadas: o total e a parte de baixo\n", fontsize=12)
    b.set_title("Linhas: cada parte\n", fontsize=12)
    for ax in (a, b):
        ax.grid(axis="y", color=GRADE)
        ax.tick_params(length=0, labelsize=10.5)
    a.set_ylabel("Mil toneladas")
    fig.tight_layout(w_pad=2)
    salvar(fig, "destinos-empilhado")


def proporcoes():
    d = exportacao[exportacao["ano"] == 2024].groupby("municipio")["mil_t"].sum().sort_values(ascending=False)
    partes = pd.concat([d.head(3), pd.Series({"Outros 47": d.iloc[3:].sum()})])
    print("    exportadores em 2024:", (d > 0).sum(), (partes / partes.sum() * 100).round(1).to_dict())
    partes.index = list(partes.index[:3]) + [f"Outros {(d > 0).sum() - 3}"]
    pct = partes / partes.sum() * 100
    cores = [AZUL, LARANJA, VERDE, "#d3d7dd"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.5), gridspec_kw={"width_ratios": [1, 1.25]})
    a.pie(pct, colors=cores, startangle=90, counterclock=False, wedgeprops={"edgecolor": "white", "linewidth": 2},
          labels=[f"{n}\n{virgula(v)}%" for n, v in pct.items()], textprops={"fontsize": 11})
    b.barh(pct.index[::-1], pct[::-1], color=cores[::-1], height=0.62)
    for i, v in enumerate(pct[::-1]):
        b.text(v + 0.7, i, f"{virgula(v)}%", va="center", fontsize=11)
    b.set(xticks=[], xlim=(0, 42))
    b.spines[["left", "bottom"]].set_visible(False)
    b.tick_params(length=0, labelsize=11, labelcolor=TEXTO)
    fig.tight_layout(w_pad=3)
    salvar(fig, "proporcoes")


def paralelas():
    d = pd.read_csv(DADOS / "despesas_funcao_sul_de_minas_2015_2024.csv")
    d = d[d["ano"] == 2024]
    t = d.pivot_table(index="municipio", columns="funcao", values="despesa_empenhada_reais", aggfunc="sum")
    p = t.div(t.sum(axis=1), axis=0) * 100
    funcoes = ["Saúde", "Educação", "Administração", "Urbanismo"]
    p = p[funcoes].dropna()
    fig, ax = plt.subplots(figsize=(8.8, 4.2))
    for _, linha in p.iterrows():
        ax.plot(range(4), linha, color=CINZA, linewidth=0.7, alpha=0.45)
    for nome, cor, desloca in [("Varginha", LARANJA, -1.2), ("Extrema", AZUL, 1.2)]:
        ax.plot(range(4), p.loc[nome], color=cor, linewidth=3, marker="o", markersize=6)
        ax.text(3.06, p.loc[nome].iloc[-1] + desloca, nome, color=cor, fontweight="bold", va="center")
    for i, f in enumerate(funcoes):
        ax.axvline(i, color=APOIO, linewidth=1.2)
        ax.text(i, 57, f, ha="center", fontweight="bold", fontsize=11.5)
    ax.set(xlim=(-0.1, 3.55), ylim=(0, 55), xticks=[], yticks=range(0, 51, 10), ylabel="% da despesa de 2024")
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(length=0)
    print("   ", p.loc[["Varginha", "Extrema"]].round(1).to_dict("index"), p.median().round(1).to_dict(), len(p))
    salvar(fig, "paralelas")


# ---------- Seção 4.2 ----------
def eixo_truncado():
    total = cafe.groupby("ano")["mil_t"].sum()
    v = total.loc[[2023, 2024]]
    fig, eixos = plt.subplots(1, 2, figsize=(8.2, 3.7))
    for ax, piso, titulo in zip(eixos, (650, 0), ("Eixo a partir de 650", "Eixo a partir de zero")):
        ax.bar(["2023", "2024"], v, color=[CINZA, AZUL], width=0.6)
        ax.set_ylim(piso, 720)
        ax.set_yticks([650, 670, 690, 710] if piso else [0, 200, 400, 600])
        ax.set_title(titulo, fontsize=12.5)
        ax.grid(axis="y", color=GRADE)
        ax.tick_params(length=0)
        ax.tick_params(axis="x", labelcolor=TEXTO, labelsize=12)
    eixos[0].set_ylabel("Café, mil toneladas")
    print("   ", v.to_dict(), v[2024] / v[2023] - 1, (v[2024] - 650) / (v[2023] - 650) - 1)
    fig.tight_layout(w_pad=3)
    salvar(fig, "eixo-truncado")


def xicaras():
    """O preço do café exportado por Varginha triplicou: círculos pelo raio e pela área."""
    fig, eixos = plt.subplots(1, 2, figsize=(8.8, 3.4))
    for ax, raios, titulo in zip(eixos, ((1, 3), (1, np.sqrt(3))), ("Raio três vezes maior", "Área três vezes maior")):
        x = 0
        for raio, texto in zip(raios, ("US$ 2,2\n2020", "US$ 6,6\n2025")):
            x += raio
            ax.add_patch(plt.Circle((x, raio), raio, color="#7a4a2b"))
            ax.text(x, -0.45, texto, ha="center", va="top", fontsize=11)
            x += raio + 0.9
        ax.set(xlim=(-0.6, 9), ylim=(-2, 6.2), aspect="equal")
        ax.set_title(titulo, fontsize=12.5)
        nua(ax)
    fig.tight_layout()
    salvar(fig, "xicaras")


def barras_3d():
    nomes = ["Varginha", "Machado", "Alfenas", "Três Pontas"]
    anos = list(range(2020, 2025))
    t = cafe[cafe["municipio"].isin(nomes) & cafe["ano"].isin(anos)].pivot(index="municipio", columns="ano", values="mil_t").loc[nomes]
    cores = [AZUL, LARANJA, VERDE, ROXO]
    fig = plt.figure(figsize=(9.6, 4.2))
    ax = fig.add_axes([-0.02, 0, 0.5, 1], projection="3d")
    for i, nome in enumerate(nomes):
        ax.bar3d(np.arange(5) - 0.35, np.full(5, i) - 0.3, 0, 0.7, 0.6, t.loc[nome], color=cores[i], shade=True)
    ax.set_xticks(range(5), anos, fontsize=9)
    ax.set_yticks(range(4), nomes, fontsize=9)
    ax.tick_params(axis="z", labelsize=9)
    ax.view_init(elev=22, azim=-60)
    partes = [fig.add_axes([0.58 + 0.22 * (k % 2), 0.56 - 0.47 * (k // 2), 0.18, 0.33]) for k in range(4)]
    for i, (ax2, nome) in enumerate(zip(partes, nomes)):
        ax2.bar(anos, t.loc[nome], color=cores[i], width=0.7)
        ax2.set_title(nome, fontsize=11.5)
        ax2.set(ylim=(0, 45), yticks=[0, 20, 40], xticks=[2020, 2022, 2024])
        ax2.grid(axis="y", color=GRADE)
        ax2.tick_params(length=0, labelsize=9.5)
    print(t.round(1).to_string())
    salvar(fig, "barras-3d")


def tinta():
    v = cafe[(cafe["ano"] == 2024)].nlargest(5, "mil_t").set_index("municipio")["mil_t"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.8))
    a.set_facecolor("#d9dde3")
    a.bar(v.index, v, color=["#c0392b", "#e67e22", "#f1c40f", "#27ae60", "#2980b9"], edgecolor="black", hatch="//", linewidth=1.5, zorder=2)
    a.grid(True, which="both", color="#777777", linewidth=1)
    a.minorticks_on()
    for lado in a.spines.values():
        lado.set(visible=True, color="black", linewidth=2)
    a.set_title("PRODUÇÃO DE CAFÉ (T)", fontsize=12)
    a.tick_params(axis="x", rotation=45, labelsize=9.5)
    a.set_ylabel("Produção em mil toneladas")
    b.barh(v.index[::-1], v[::-1], color=AZUL, height=0.62)
    for i, x in enumerate(v[::-1]):
        b.text(x + 0.5, i, virgula(x), va="center", fontsize=11)
    b.set(xticks=[], xlim=(0, 36))
    b.spines[["left", "bottom"]].set_visible(False)
    b.tick_params(length=0, labelcolor=TEXTO, labelsize=11)
    b.set_title("Café em 2024, mil toneladas", fontsize=12)
    fig.tight_layout(w_pad=3)
    salvar(fig, "tinta")


# ---------- Seção 4.3 ----------
def malha():
    g = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))
    formas = {}
    for f in g["features"]:
        partes = f["geometry"]["coordinates"]
        partes = [partes] if f["geometry"]["type"] == "Polygon" else partes
        formas[int(f["properties"]["codarea"])] = [np.array(p[0]) for p in partes]
    return formas


MALHA = malha()


def pintar(ax, valores, cmap, norm, contorno="white", espessura=0.4, vazio="#e3e6ea"):
    mapa = plt.get_cmap(cmap) if isinstance(cmap, str) else cmap
    for codigo, partes in MALHA.items():
        v = valores.get(codigo, np.nan)
        cor = vazio if pd.isna(v) else mapa(norm(v))
        ax.add_collection(PolyCollection(partes, facecolor=[cor], edgecolor=[cor] if contorno is None else contorno, linewidth=espessura))
    ax.autoscale_view()
    ax.set_aspect(1 / np.cos(np.radians(21.7)))
    nua(ax)


def tres_canais_da_cor():
    fig, eixos = plt.subplots(3, 1, figsize=(8.2, 3.6))
    n = 7
    fileiras = [("Luminância", [hsv_to_rgb((0.59, 0.25 + 0.65 * k / (n - 1), 1 - 0.68 * k / (n - 1))) for k in range(n)]),
                ("Saturação", [np.array([0.60, 0.60, 0.60]) * (1 - k / (n - 1)) + np.array([0.93, 0.42, 0.15]) * k / (n - 1) for k in range(n)]),
                ("Matiz", ["#e05252", "#d98a1f", "#a3a01c", "#3aa655", "#1f9fb0", "#5a7be0", "#b45fc9"])]
    for ax, (nome, cores) in zip(eixos, fileiras):
        for k, cor in enumerate(cores):
            ax.add_patch(Rectangle((k * 1.05, 0), 1, 1, color=cor))
        ax.text(-0.25, 0.5, nome, ha="right", va="center", fontweight="bold", fontsize=12.5)
        ax.set(xlim=(-2, 7.4), ylim=(0, 1))
        nua(ax)
    fig.subplots_adjust(hspace=0.25)
    salvar(fig, "tres-canais-da-cor")


def crescimento_paletas():
    v = indicadores.set_index("cod_ibge")["cresc_pop_2010_2022_pct_aa"]
    fig, eixos = plt.subplots(1, 3, figsize=(10, 4.1))
    casos = [("Arco-íris", "jet", plt.Normalize(-2, 3)), ("Sequencial", "Blues", plt.Normalize(-2, 3)),
             ("Divergente, zero no meio", "PuOr_r", TwoSlopeNorm(0, -3, 3))]
    for ax, (titulo, cmap, norm) in zip(eixos, casos):
        pintar(ax, v, cmap, norm, contorno="#8a8f98", espessura=0.3)
        ax.set_title(titulo, fontsize=12.5, loc="center")
        barra = fig.colorbar(plt.cm.ScalarMappable(norm, cmap), ax=ax, orientation="horizontal", fraction=0.05, pad=0.03,
                             ticks=[-2, 0, 2], shrink=0.8)
        barra.set_ticklabels(["−2%", "0", "+2%"])
        barra.outline.set_visible(False)
        barra.ax.tick_params(length=0, labelsize=10)
    salvar(fig, "crescimento-paletas")


def simular(cor):
    """Deuteranopia: Machado, Oliveira e Fernandes (2009), severidade 1, em RGB linear."""
    c = np.array(to_rgb(cor))
    linear = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    m = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]])
    r = np.clip(m @ linear, 0, 1)
    return np.where(r <= 0.0031308, 12.92 * r, 1.055 * r ** (1 / 2.4) - 0.055)


def daltonismo():
    v = indicadores.set_index("municipio")["cresc_pop_2010_2022_pct_aa"]
    v = v.loc[["Extrema", "Pouso Alegre", "Varginha", "Três Pontas", "Machado", "Cabo Verde"]][::-1]
    fig, eixos = plt.subplots(2, 2, figsize=(8.8, 5.2), sharex=True, sharey=True)
    for linha, (mais, menos, par) in enumerate([("#3c9a3c", "#cf4a3a", "Verde e vermelho"), ("#257de0", "#f47230", "Azul e laranja")]):
        for coluna, (nome, f) in enumerate([("visão comum", lambda c: c), ("deuteranopia simulada", simular)]):
            ax = eixos[linha, coluna]
            ax.barh(v.index, np.abs(v), color=[f(mais if x > 0 else menos) for x in v], height=0.65)
            ax.set_title(f"{par}: {nome}", fontsize=11.5)
            ax.set(xticks=[], xlim=(0, 5.8))
            ax.spines[["left", "bottom"]].set_visible(False)
            ax.tick_params(length=0, labelcolor=TEXTO, labelsize=10.5)
    print("   ", v.to_dict())
    fig.tight_layout(h_pad=1.5)
    salvar(fig, "daltonismo")


def cor_destaque():
    d = varginha.pivot_table(index="ano", columns="pais", values="mil_t", aggfunc="sum").fillna(0)
    d = d[d.index >= 2015]
    nomes = ["Japão", "Itália", "China", "Países Baixos", "Coreia do Sul", "Espanha", "Suécia", "França"]
    vivas = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#17becf"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 4), sharey=True)
    for nome, cor in zip(nomes, vivas):
        a.plot(d.index, d[nome], color=cor, linewidth=2.2, label=nome)
        b.plot(d.index, d[nome], color=LARANJA if nome == "China" else "#c4c9d0", linewidth=3 if nome == "China" else 1.6,
               zorder=3 if nome == "China" else 1)
    a.legend(frameon=False, fontsize=9, ncol=2, loc="upper left", bbox_to_anchor=(0, 1.0), handlelength=1.2)
    a.set_title("Oito cores", fontsize=12.5)
    b.set_title("China: de 2 mil t em 2020 a 17 mil em 2025", fontsize=12.5)
    b.text(2025.15, d.loc[2025, "China"] - 0.5, "China", color=LARANJA, fontweight="bold", va="center")
    for ax in (a, b):
        ax.set(ylim=(0, 85), yticks=[0, 20, 40, 60], xticks=[2015, 2020, 2025], xlim=(2014.7, 2026.8))
        ax.grid(axis="y", color=GRADE)
        ax.tick_params(length=0)
    a.set_ylabel("Mil toneladas")
    fig.tight_layout()
    salvar(fig, "cor-destaque")


# ---------- Seção 4.4 ----------
def vagas_2025():
    v = emprego[(emprego["ano"] == 2025) & (emprego["mes"] == 12)].set_index("cod_ibge")["estoque"]
    pop = indicadores.set_index("cod_ibge")["populacao_2022"]
    return v, v / pop * 1000


def centro(codigo):
    p = max(MALHA[codigo], key=len)
    return (p.min(axis=0) + p.max(axis=0)) / 2


def total_e_taxa():
    total, taxa = vagas_2025()
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.7))
    pintar(a, {}, "Blues", plt.Normalize(0, 1), contorno="white", espessura=0.6)
    pontos = np.array([centro(c) for c in total.index])
    a.scatter(pontos[:, 0], pontos[:, 1], s=total / 95, color=AZUL, alpha=0.6, edgecolor="white", linewidth=0.7, zorder=3)
    a.set_title("Total: círculos", fontsize=12.5, loc="center")
    limites = [0, 100, 150, 200, 300, 800]
    norma = BoundaryNorm(limites, 256)
    pintar(b, taxa, "Blues", norma, contorno="white", espessura=0.5)
    b.set_title("Por mil habitantes: cor", fontsize=12.5, loc="center")
    barra = fig.colorbar(plt.cm.ScalarMappable(norma, "Blues"), ax=b, orientation="horizontal", fraction=0.045, pad=0.02, shrink=0.8,
                         spacing="uniform", ticks=limites[1:-1])
    barra.outline.set_visible(False)
    barra.ax.tick_params(length=0, labelsize=10)
    for valor, x in ((60000, 0.22), (20000, 0.50), (5000, 0.74)):
        a.scatter([x], [-0.06], s=valor / 95, color=AZUL, alpha=0.6, edgecolor="white", transform=a.transAxes, clip_on=False)
        a.text(x + 0.05 if valor > 30000 else x + 0.035, -0.06, f"{valor // 1000} mil", transform=a.transAxes, va="center", fontsize=10)
    salvar(fig, "total-e-taxa")


def projecoes():
    g = json.loads((DADOS / "paises_110m.geojson").read_text(encoding="utf-8"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 3.9), gridspec_kw={"width_ratios": [1, 1.35]})

    def mercator(lon, lat):
        lat = np.clip(lat, -58, 83.7)
        return np.radians(lon), np.log(np.tan(np.pi / 4 + np.radians(lat) / 2))

    def equal_earth(lon, lat):
        lam, phi = np.radians(lon), np.radians(lat)
        t = np.arcsin(np.sqrt(3) / 2 * np.sin(phi))
        c1, c2, c3, c4 = 1.340264, -0.081106, 0.000893, 0.003796
        x = 2 * np.sqrt(3) * lam * np.cos(t) / (3 * (9 * c4 * t ** 8 + 7 * c3 * t ** 6 + 3 * c2 * t ** 2 + c1))
        return x, c4 * t ** 9 + c3 * t ** 7 + c2 * t ** 3 + c1 * t

    for ax, projecao, titulo in ((a, mercator, "Mercator"), (b, equal_earth, "Equal Earth")):
        for f in g["features"]:
            nome = str(f["properties"])
            cor = LARANJA if "Greenland" in nome else AZUL if "Brazil" in nome else "#d6dae0"
            partes = f["geometry"]["coordinates"]
            partes = [partes] if f["geometry"]["type"] == "Polygon" else partes
            formas = []
            for p in partes:
                p = np.array(p[0])
                if p[:, 1].max() < -60:
                    continue
                # Rússia e Fiji atravessam o meridiano 180: uma cópia para cada borda do mapa
                cruza = np.ptp(p[:, 0]) > 300
                lados = [np.where(p[:, 0] < 0, 180, p[:, 0]), np.where(p[:, 0] > 0, -180, p[:, 0])] if cruza else [p[:, 0]]
                formas += [np.column_stack(projecao(lon, p[:, 1])) for lon in lados]
            ax.add_collection(PolyCollection(formas, facecolor=cor, edgecolor="white", linewidth=0.3))
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.set_title(titulo, fontsize=12.5, loc="center")
        nua(ax)
    fig.tight_layout()
    salvar(fig, "projecoes")


# Posição de cada unidade da federação na grade: coluna e linha
GRADE_UFS = {"RR": (2, 0), "AP": (4, 0), "AM": (1, 1), "PA": (3, 1), "MA": (4, 1), "CE": (5, 1), "RN": (6, 1), "AC": (0, 2), "RO": (1, 2),
             "TO": (3, 2), "PI": (4, 2), "PE": (5, 2), "PB": (6, 2), "MT": (2, 3), "GO": (3, 3), "BA": (4, 3), "SE": (5, 3), "AL": (6, 3),
             "MS": (2, 4), "DF": (3, 4), "MG": (4, 4), "ES": (5, 4), "PR": (2, 5), "SP": (3, 5), "RJ": (4, 5), "SC": (2, 6), "RS": (2, 7)}


def ufs_quadrados():
    u = pd.read_csv(DADOS / "indicadores_ufs_2022.csv")
    g = json.loads((DADOS / "malha_ufs_brasil.geojson").read_text(encoding="utf-8"))
    valor = u.set_index("cod_ibge")["pib_per_capita_2022_reais"] / 1000
    limites = [20, 30, 40, 50, 65, 120]
    norma, mapa = BoundaryNorm(limites, 256), plt.get_cmap("YlGnBu")
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.8))
    for f in g["features"]:
        partes = f["geometry"]["coordinates"]
        partes = [partes] if f["geometry"]["type"] == "Polygon" else partes
        a.add_collection(PolyCollection([np.array(p[0]) for p in partes], facecolor=[mapa(norma(valor[int(f["properties"]["codarea"])]))],
                                        edgecolor="white", linewidth=0.5))
    a.autoscale_view()
    a.set_xlim(-74.5, -34)
    a.set_aspect("equal")
    for _, l in u.iterrows():
        x, y = GRADE_UFS[l["uf"]]
        v = l["pib_per_capita_2022_reais"] / 1000
        b.add_patch(Rectangle((x, -y), 0.93, 0.93, facecolor=mapa(norma(v)), edgecolor="none"))
        b.text(x + 0.465, -y + 0.465, l["uf"], ha="center", va="center", fontsize=11, color="white" if v > 50 else TEXTO, fontweight="bold")
    b.set(xlim=(-0.2, 7.1), ylim=(-7.2, 1.1), aspect="equal")
    for ax, t in ((a, "Mapa: a área é a do território"), (b, "Quadrados: cada unidade pesa igual")):
        nua(ax)
        ax.set_title(t, fontsize=12.5, loc="center")
    barra = fig.colorbar(plt.cm.ScalarMappable(norma, mapa), ax=(a, b), orientation="horizontal", fraction=0.04, pad=0.03, shrink=0.45,
                         spacing="uniform", ticks=limites[1:-1])
    barra.outline.set_visible(False)
    barra.ax.tick_params(length=0, labelsize=10)
    barra.set_label("PIB por habitante em 2022, mil reais", fontsize=10.5, color=APOIO)
    salvar(fig, "ufs-quadrados")


def recortes():
    total, taxa = vagas_2025()
    base = indicadores.set_index("cod_ibge")
    soma = pd.DataFrame({"m": base["microrregiao"], "v": total, "p": base["populacao_2022"]}).groupby("m").sum()
    micro = base["microrregiao"].map(soma["v"] / soma["p"] * 1000)
    print("   ", (soma["v"] / soma["p"] * 1000).round(0).sort_values().to_dict())
    pa = base.index[base["microrregiao"] == "Pouso Alegre"]
    print("    Pouso Alegre, acima da média da micro:", (taxa[pa] > micro[pa]).sum(), "de", len(pa))
    limites = [0, 100, 150, 200, 300, 800]
    norma = BoundaryNorm(limites, 256)
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.6))
    pintar(a, taxa, "Blues", norma, espessura=0.5)
    pintar(b, micro, "Blues", norma, contorno=None, espessura=0.5)
    a.set_title("146 municípios", fontsize=12.5, loc="center")
    b.set_title("10 microrregiões", fontsize=12.5, loc="center")
    barra = fig.colorbar(plt.cm.ScalarMappable(norma, "Blues"), ax=(a, b), orientation="horizontal", fraction=0.04, pad=0.02, shrink=0.45,
                         spacing="uniform", ticks=limites[1:-1])
    barra.outline.set_visible(False)
    barra.ax.tick_params(length=0, labelsize=10)
    barra.set_label("Empregos com carteira por mil habitantes", fontsize=10.5, color=APOIO)
    salvar(fig, "recortes")


# ---------- Seção 4.5 ----------
RELEVO = np.loadtxt(DADOS / "relevo_maungawhau.csv", delimiter=",").T   # deitado: 87 colunas por 61 linhas


def relevo_tres():
    ny, nx_ = RELEVO.shape
    x, y = np.arange(nx_) * 10, np.arange(ny) * 10
    fig, eixos = plt.subplots(1, 3, figsize=(10, 3.2))
    a, b, c = eixos
    a.pcolormesh(x, y, RELEVO, cmap="YlOrBr", vmin=90, vmax=200, rasterized=True)
    linhas = b.contour(x, y, RELEVO, levels=range(100, 200, 10), colors=APOIO, linewidths=1)
    b.clabel(linhas, levels=[100, 120, 140, 160, 180], fontsize=8)
    c.contourf(x, y, RELEVO, levels=range(90, 201, 10), cmap="YlOrBr", vmin=90, vmax=200)
    c.contour(x, y, RELEVO, levels=range(100, 200, 10), colors="white", linewidths=0.6)
    for ax, t in zip(eixos, ("Mapa de calor", "Isolinhas", "Isolinhas com faixas")):
        ax.set_title(t, fontsize=12.5)
        ax.set_aspect("equal")
        nua(ax)
    fig.tight_layout()
    salvar(fig, "relevo-tres")
    print("   ", RELEVO.shape, RELEVO.min(), RELEVO.max())


def relevo_perfil():
    ny, nx_ = RELEVO.shape
    x, y = np.arange(nx_) * 10, np.arange(ny) * 10
    corte = 30
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.6, 6.4), sharex=True, gridspec_kw={"height_ratios": [1.75, 1]})
    a.contour(x, y, RELEVO, levels=range(100, 200, 10), colors=CINZA, linewidths=1.1)
    a.axhline(corte * 10, color=LARANJA, linewidth=2.2)
    a.set_aspect("equal")
    a.set_title("O mapa visto de cima e o caminho", fontsize=12.5)
    nua(a)
    b.fill_between(x, 90, RELEVO[corte], color="#fde3d5")
    b.plot(x, RELEVO[corte], color=LARANJA, linewidth=2.4)
    b.set(ylim=(90, 200), yticks=[100, 150, 200], xlabel="Metros ao longo do caminho", ylabel="Altitude (m)")
    b.set_title("O mesmo caminho visto de lado", fontsize=12.5)
    b.grid(axis="y", color=GRADE)
    b.tick_params(length=0)
    fig.tight_layout()
    salvar(fig, "relevo-perfil")


def vento():
    """Vento inventado: corrente de oeste para leste com um redemoinho."""
    y, x = np.mgrid[0:4:81j, 0:6:121j]

    def campo(x, y):
        r2 = (x - 3.4) ** 2 + (y - 2) ** 2
        f = 3.2 * np.exp(-r2 / 0.8)
        return 1 - f * (y - 2), f * (x - 3.4)

    u, v = campo(x, y)
    fig, eixos = plt.subplots(1, 3, figsize=(10, 2.9))
    a, b, c = eixos
    a.quiver(x[::8, ::8], y[::8, ::8], u[::8, ::8], v[::8, ::8], color=AZUL, width=0.006, scale=32)
    b.streamplot(x[0], y[:, 0], u, v, color=AZUL, linewidth=1.3, density=1.0, arrowsize=1)
    c.pcolormesh(x, y, np.hypot(u, v), cmap="Blues", vmin=0, rasterized=True)
    for ax, t in zip(eixos, ("Setas", "Linhas de corrente", "Só a velocidade")):
        ax.set(xlim=(0, 6), ylim=(0, 4), aspect="equal")
        ax.set_title(t, fontsize=12.5)
        nua(ax)
    fig.tight_layout()
    salvar(fig, "vento")


# ---------- Seção 4.6 ----------
def rede():
    return nx.from_pandas_edgelist(divisas, "municipio_a", "municipio_b")


def caminho():
    g = rede()
    codigo = indicadores.set_index("municipio")["cod_ibge"]
    pos = {n: centro(codigo[n]) for n in g}
    rota = nx.shortest_path(g, "Varginha", "Extrema")
    fig, ax = plt.subplots(figsize=(7.4, 7))
    for a, b in g.edges:
        ax.plot(*zip(pos[a], pos[b]), color="#cfd4da", linewidth=1, zorder=1)
    ax.plot(*zip(*pos.values()), "o", color="#9aa1ab", markersize=4.5, zorder=2)
    ax.plot(*zip(*[pos[n] for n in rota]), "-o", color=LARANJA, linewidth=3, markersize=8, markeredgecolor="white", zorder=3)
    for n in rota:
        ax.annotate(n, pos[n], xytext=(-8, 0) if n == "Extrema" else (8, 0), textcoords="offset points",
                    ha="right" if n == "Extrema" else "left", va="center", fontsize=10.5, zorder=4,
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.75, "pad": 0.6})
    ax.set_aspect(1 / np.cos(np.radians(21.7)))
    nua(ax)
    salvar(fig, "caminho")


def sorteios():
    base = indicadores[indicadores["microrregiao"] == "Varginha"]["municipio"]
    dentro = divisas["municipio_a"].isin(base) & divisas["municipio_b"].isin(base)
    g = nx.from_pandas_edgelist(divisas[dentro], "municipio_a", "municipio_b")
    fig, eixos = plt.subplots(1, 3, figsize=(10, 3.5))
    codigo = indicadores.set_index("municipio")["cod_ibge"]
    desenhos = [("Um sorteio", nx.spring_layout(g, seed=2)), ("Outro sorteio", nx.spring_layout(g, seed=15)),
                ("Posição no mapa", {n: centro(codigo[n]) for n in g})]
    for ax, (t, pos) in zip(eixos, desenhos):
        nx.draw_networkx_edges(g, pos, ax=ax, edge_color=CINZA, width=1.4)
        cores = [LARANJA if n == "Varginha" else VERDE if n == "Boa Esperança" else AZUL for n in g]
        nx.draw_networkx_nodes(g, pos, ax=ax, node_size=55, node_color=cores)
        for nome in ("Varginha", "Boa Esperança"):
            ax.annotate(nome, pos[nome], xytext=(0, 8), textcoords="offset points", ha="center", fontsize=10.5, fontweight="bold")
        ax.set_title(t, fontsize=12.5, loc="center")
        ax.margins(0.16)
        nua(ax)
    print("   ", g.number_of_nodes(), g.number_of_edges(), g.has_edge("Varginha", "Boa Esperança"), dict(g.degree))
    fig.tight_layout()
    salvar(fig, "sorteios")


def matriz():
    """Rede inventada, com três grupos de amigos numa turma de 18."""
    sorteio = np.random.default_rng(5)
    grupo = np.repeat([0, 1, 2], 6)
    chance = np.where(grupo[:, None] == grupo[None, :], 0.85, 0.07)
    m = np.triu(sorteio.random((18, 18)) < chance, 1)
    m = m | m.T
    baralho = sorteio.permutation(18)
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(10, 3.5))
    g = nx.from_numpy_array(m.astype(int))
    pos = nx.spring_layout(g, seed=3)
    nx.draw_networkx_edges(g, pos, ax=a, edge_color=CINZA)
    nx.draw_networkx_nodes(g, pos, ax=a, node_size=60, node_color=AZUL)
    nua(a)
    a.set_title("Pontos e linhas", fontsize=12.5, loc="center")
    for ax, ordem, t in ((b, baralho, "Matriz, ordem da chamada"), (c, np.arange(18), "Matriz, reordenada")):
        ax.pcolormesh(m[np.ix_(ordem, ordem)], cmap=plt.matplotlib.colors.ListedColormap(["#eef0f3", AZUL]), edgecolor="white", linewidth=1)
        ax.set_aspect("equal")
        ax.invert_yaxis()
        nua(ax)
        ax.set_title(t, fontsize=12.5, loc="center")
    print("    ligações:", g.number_of_edges())
    fig.tight_layout()
    salvar(fig, "matriz")


if __name__ == "__main__":
    for figura in (destinos_ordem, destinos_calor, destinos_empilhado, proporcoes, paralelas, eixo_truncado, xicaras, barras_3d, tinta,
                   tres_canais_da_cor, crescimento_paletas, daltonismo, cor_destaque, total_e_taxa, projecoes, ufs_quadrados, recortes,
                   relevo_tres, relevo_perfil, vento, caminho, sorteios, matriz):
        figura()
    for nome in ("crescimento-paletas", "total-e-taxa", "projecoes", "ufs-quadrados", "recortes"):
        enxugar(nome)
