"""Gera as figuras do capítulo 4 do livro, em SVG, na pasta livro/figuras/.

Os dados vêm da pasta dados/. São inventados o relevo e o vento da seção
4.5. A simulação de daltonismo usa as matrizes de Machado, Oliveira e
Fernandes (2009), com severidade total.

Uso: python3 scripts/gerar_figuras_livro_cap4.py [nome_da_funcao ...]
"""
import json

import networkx as nx
import numpy as np
from matplotlib import colormaps
from matplotlib.collections import PatchCollection
from matplotlib.colors import BoundaryNorm, ListedColormap, LogNorm, TwoSlopeNorm, to_rgb
from matplotlib.patches import Circle, Polygon, Rectangle

from livro_comum import (APOIO, AZUL, CINZA, GRADE, LARANJA, PALETA, RAIZ, ROXO, TEXTO, VERDE, gerar, ler,
                         limpar, milhar, numero, plt, salvar)

cafe = ler("cafe_sul_de_minas_2000_2024")
cafe24 = cafe[(cafe["ano"] == 2024) & cafe["quantidade_t"].notna()]
exporta = ler("exportacao_cafe_sul_de_minas_2000_2025")
indicadores = ler("indicadores_sul_de_minas")
indicadores["densidade"] = indicadores["populacao_2022"] / indicadores["area_km2"]
despesas = ler("despesas_funcao_sul_de_minas_2015_2024")
emprego = ler("emprego_formal_sul_de_minas_2020_2026")
vizinhanca = ler("vizinhanca_sul_de_minas")
AZUIS = "Blues"


def barras(ax, serie, cor=AZUL, casas=0, folga=0.02, tamanho=10.5):
    ax.barh(range(len(serie))[::-1], serie, color=cor, height=0.66)
    ax.set_yticks(range(len(serie))[::-1], serie.index, fontsize=tamanho, color=TEXTO)
    for i, v in zip(range(len(serie))[::-1], serie):
        ax.text(v + max(serie) * folga, i, numero(v, casas), va="center", fontsize=tamanho)
    ax.set_xticks([])
    ax.spines[["left", "bottom"]].set_visible(False)


# ---------- 4.1 ----------
def destinos():
    s = exporta[exporta["ano"] == 2024].groupby("pais_destino")["peso_kg"].sum() / 1e6
    s.index = s.index.str.replace(" (Holanda)", "", regex=False)
    dez = s.nlargest(10)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9))
    barras(a, dez.sort_index())
    barras(b, dez)
    a.set_title("Ordem alfabética")
    b.set_title("Ordem de valor")
    fig.tight_layout(w_pad=3)
    salvar(fig, "destinos-cafe")


def empilhadas():
    ordem = ["Varginha", "São Sebastião do Paraíso", "Alfenas", "Passos"]
    t = cafe[cafe["ano"] >= 2014].pivot_table(index="ano", columns="microrregiao", values="quantidade_t", aggfunc="sum")[ordem] / 1000
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.7), sharex=True)
    base = np.zeros(len(t))
    for nome, cor in zip(ordem, PALETA):
        a.bar(t.index, t[nome], bottom=base, color=cor, width=0.75)
        base += t[nome].to_numpy()
        b.plot(t.index, t[nome], color=cor, linewidth=2.2)
    a.set_title("Empilhadas: o total aparece")
    b.set_title("Linhas: cada parte aparece")
    nomes = {"São Sebastião do Paraíso": "S. S. do Paraíso"}
    ys = {"Varginha": t["Varginha"].iloc[-1], "São Sebastião do Paraíso": 148, "Alfenas": 122, "Passos": 92}
    for nome, cor in zip(ordem, PALETA):
        b.text(2024.3, ys[nome], nomes.get(nome, nome), color=cor, fontsize=10.5, fontweight="bold", va="center")
    for ax in (a, b):
        ax.set_ylim(bottom=0)
        ax.set_xticks(range(2014, 2025, 2))
        ax.grid(axis="y")
    a.set_ylabel("Café, mil toneladas")
    fig.tight_layout(w_pad=2)
    salvar(fig, "empilhadas-linhas")


def calor():
    t = cafe[cafe["ano"] >= 2005].pivot_table(index="microrregiao", columns="ano", values=["quantidade_t", "area_colhida_ha"], aggfunc="sum")
    r = t["quantidade_t"] / t["area_colhida_ha"] * 1000
    r = r.loc[r.mean(axis=1).sort_values(ascending=False).index]
    fig, ax = plt.subplots(figsize=(9.2, 3.9))
    im = ax.imshow(r, cmap="YlGnBu", aspect="auto")
    ax.set_xticks(range(0, r.shape[1], 2), r.columns[::2])
    ax.set_yticks(range(len(r)), r.index, color=TEXTO)
    ax.set_xticks(np.arange(-0.5, r.shape[1]), minor=True)
    ax.set_yticks(np.arange(-0.5, len(r)), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.5)
    ax.spines[["left", "bottom"]].set_visible(False)
    barra = fig.colorbar(im, ax=ax, pad=0.02)
    barra.outline.set_visible(False)
    milhar(barra.ax.yaxis)
    barra.set_label("kg por hectare")
    print(r.round(0).iloc[:, -8:].to_string())
    salvar(fig, "calor-rendimento")


def partes():
    s = cafe24.groupby("microrregiao")["quantidade_t"].sum().sort_values(ascending=False)
    grupo = s.iloc[:5].copy()
    grupo["Outras cinco"] = s.iloc[5:].sum()
    pct = grupo / grupo.sum() * 100
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.6), width_ratios=[1, 1.25])
    cores = [AZUL, LARANJA, VERDE, ROXO, "#e0b12f", CINZA]
    a.pie(pct, startangle=90, counterclock=False, colors=cores, wedgeprops={"edgecolor": "white", "linewidth": 1.5},
          labels=["Varginha", "S. S. do Paraíso", "Alfenas", "Passos", "Poços de Caldas", "Outras cinco"],
          textprops={"fontsize": 10})
    barras(b, pct, casas=1)
    b.set_title("% do café de 2024")
    fig.tight_layout()
    salvar(fig, "pizza-barras")


def paralelas():
    nomes = ["Varginha", "Extrema", "Ibiraci", "Senador José Bento"]
    t = indicadores.merge(cafe24[["cod_ibge", "area_colhida_ha"]], on="cod_ibge", how="left")
    t["cafe_pct"] = t["area_colhida_ha"] / 100 / t["area_km2"] * 100  # sem dado: a linha para antes deste eixo
    colunas = [("populacao_2022", "População", True), ("pib_per_capita_2022_reais", "PIB por\nhabitante", True),
               ("cresc_pop_2010_2022_pct_aa", "Crescimento\nda população", False), ("cafe_pct", "Território\ncom café", False)]
    y, limites = {}, []
    for col, _, log in colunas:
        v = np.log10(t[col]) if log else t[col]
        y[col] = (v - v.min()) / (v.max() - v.min())
        limites.append((t[col].min(), t[col].max()))
    fig, ax = plt.subplots(figsize=(8.8, 4.3))
    matriz = np.column_stack([y[c] for c, _, _ in colunas])
    for linha in matriz:
        ax.plot(range(4), linha, color=CINZA, linewidth=0.8, alpha=0.55)
    ultimos = {}
    for nome, cor in zip(nomes, PALETA):
        l = matriz[t.index[t["municipio"] == nome][0]]
        ax.plot(range(4), l, color=cor, linewidth=2.8)
        ultimos[nome] = l[-1]
    ys = {"Varginha": ultimos["Varginha"], "Extrema": ultimos["Extrema"] - 0.0, "Ibiraci": ultimos["Ibiraci"],
          "Senador José Bento": ultimos["Senador José Bento"] + 0.075}
    for nome, cor in zip(nomes, PALETA):
        ax.text(3.06, ys[nome], nome, color=cor, fontweight="bold", fontsize=10.5, va="center")
    formatos = [lambda v: numero(v), lambda v: "R$ " + numero(v), lambda v: numero(v, 1) + "% ao ano", lambda v: numero(v) + "%"]
    for i, ((_, nome, _), (menor, maior), f) in enumerate(zip(colunas, limites, formatos)):
        ax.plot([i, i], [0, 1], color=APOIO, linewidth=1)
        ax.text(i, 1.13, nome, ha="center", va="bottom", fontsize=11, fontweight="bold")
        ax.text(i, 1.03, f(maior), ha="center", va="bottom", fontsize=9.5, color=APOIO)
        ax.text(i, -0.04, f(menor), ha="center", va="top", fontsize=9.5, color=APOIO)
    limpar(ax)
    ax.set_ylim(-0.1, 1.3)
    ax.set_xlim(-0.3, 3.75)
    salvar(fig, "paralelas")


# ---------- 4.2 ----------
def truncado():
    s = indicadores.set_index("municipio").loc[["Pouso Alegre", "Varginha"], "receita_corrente_per_capita_2024_reais"]
    fig, eixos = plt.subplots(1, 2, figsize=(8.4, 3.6))
    for ax, base in zip(eixos, [8150, 0]):
        ax.bar(s.index, s, color=[AZUL, LARANJA], width=0.55)
        ax.set_ylim(base, 8255 if base else 9500)
        milhar(ax.yaxis)
        ax.tick_params(axis="x", labelcolor=TEXTO)
        ax.set_title("Eixo a partir de 8.150" if base else "Eixo a partir de zero")
        ax.grid(axis="y")
    eixos[0].set_ylabel("Receita por habitante, reais")
    fig.tight_layout(w_pad=3)
    salvar(fig, "eixo-truncado")


def raio_area():
    v = exporta[exporta["municipio"] == "Varginha"].groupby("ano")[["valor_fob_dolares", "peso_kg"]].sum()
    preco = (v["valor_fob_dolares"] / v["peso_kg"]).loc[[2020, 2025]]
    vezes = preco[2025] / preco[2020]
    print("preço", preco.round(2).to_dict(), "vezes", round(vezes, 2))
    fig, eixos = plt.subplots(1, 2, figsize=(9, 3.5))
    for ax, raio, titulo in zip(eixos, (vezes, np.sqrt(vezes)), ("O raio triplicou", "A área triplicou")):
        x = 0
        for r, ano in zip((1, raio), preco.index):
            ax.add_patch(Circle((x + r, r), r, color=AZUL))
            ax.text(x + r, -0.4, f"US$ {numero(preco[ano], 2)}\n{ano}", ha="center", va="top", fontsize=11)
            x += 2 * r + 0.9
        ax.set(xlim=(-0.6, 9.2), ylim=(-1.9, 6.1), aspect="equal", title=titulo)
        limpar(ax)
    fig.tight_layout()
    salvar(fig, "raio-area")


def tres_d():
    nomes = ["Varginha", "Alfenas", "Passos", "Itajubá"]
    s = cafe24.groupby("microrregiao")["quantidade_t"].sum()[nomes] / 1000
    fig = plt.figure(figsize=(9.2, 3.8))
    a = fig.add_subplot(1, 2, 1, projection="3d")
    cores = [AZUL, LARANJA, VERDE, ROXO]
    a.bar3d([0, 1, 2, 3], [0, 0.9, 1.8, 2.7], 0, 0.6, 0.6, s, color=cores, shade=True)
    a.view_init(elev=18, azim=-52)
    a.set_xticks([])
    a.set_yticks([])
    a.set_title("Em 3D", y=0.98)
    b = fig.add_subplot(1, 2, 2)
    b.bar(nomes, s, color=cores, width=0.6)
    for i, v in enumerate(s):
        b.text(i, v + 3, numero(v), ha="center")
    b.set(yticks=[], ylim=(0, 205))
    b.spines["left"].set_visible(False)
    b.tick_params(axis="x", labelcolor=TEXTO)
    b.set_title("Em 2D")
    fig.tight_layout()
    salvar(fig, "barras-3d")


def dados_tinta():
    s = (exporta[exporta["ano"] == 2024].groupby("pais_destino")["peso_kg"].sum() / 1e6).nlargest(5)
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.6))
    a.set_facecolor("#d9dde3")
    a.bar(range(5), s, color=[AZUL, LARANJA, VERDE, ROXO, "#e0b12f"], edgecolor="black", linewidth=1.5, hatch="//")
    a.grid(color="white", linewidth=2)
    a.grid(axis="x", color="white", linewidth=2)
    a.set_axisbelow(True)
    for lado in a.spines.values():
        lado.set(visible=True, color="black", linewidth=2)
    a.set_xticks(range(5), s.index, rotation=45, ha="right", fontsize=10)
    a.set_title("Antes")
    a.set_ylabel("Mil toneladas")
    barras(b, s)
    b.set_title("Depois: mil toneladas")
    fig.tight_layout(w_pad=3)
    salvar(fig, "dados-tinta")


def dois_eixos():
    t = exporta.groupby("ano").agg(kg=("peso_kg", "sum"), usd=("valor_fob_dolares", "sum")).loc[2015:2025]
    preco, volume = t["usd"] / t["kg"], t["kg"] / 1e9
    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3.4))
    for ax, (l1, l2) in zip(eixos, [((0, 8), (0.8, 1.35)), ((-8, 7.5), (0, 1.35))]):
        ax.plot(preco.index, preco, color=LARANJA, linewidth=2.4)
        ax.set_ylim(l1)
        ax.tick_params(axis="y", labelcolor=LARANJA)
        d = ax.twinx()
        d.plot(volume.index, volume, color=AZUL, linewidth=2.4)
        d.set_ylim(l2)
        d.tick_params(axis="y", labelcolor=AZUL)
        d.spines["right"].set_visible(True)
        ax.set_xticks(range(2015, 2026, 2))
        milhar(d.yaxis, 1)
    eixos[0].set_title("Escalas que separam")
    eixos[1].set_title("Escalas que juntam")
    eixos[0].text(2020.1, 7.3, "volume", color=AZUL, fontweight="bold")
    eixos[0].text(2016, 1.3, "preço", color=LARANJA, fontweight="bold")
    fig.tight_layout(w_pad=3)
    salvar(fig, "dois-eixos")


# ---------- 4.3 ----------
def tres_canais_cor():
    import colorsys
    fig, ax = plt.subplots(figsize=(8, 2.7))
    for i in range(7):
        linhas = [(np.array([0.93, 0.96, 1]) * (1 - i / 6) + np.array([0.02, 0.17, 0.4]) * (i / 6)),
                  colorsys.hsv_to_rgb(0.59, 0.08 + 0.92 * i / 6, 0.85), PALETA_SETE[i]]
        for j, cor in enumerate(linhas):
            ax.add_patch(Rectangle((i, 2 - j), 0.92, 0.78, color=cor))
    for j, nome in enumerate(["Luminância", "Saturação", "Matiz"]):
        ax.text(-0.2, 2.39 - j, nome, ha="right", va="center", fontweight="bold")
        ax.text(7.15, 2.39 - j, ["quanto?", "quanto?", "qual?"][j], va="center", color=APOIO)
    ax.set(xlim=(-2.1, 8.2), ylim=(-0.05, 2.9))
    limpar(ax)
    salvar(fig, "cor-tres-canais")


PALETA_SETE = ["#257de0", "#f47230", "#1f9e77", "#b14fc5", "#e0b12f", "#d1495b", "#6b7785"]


def malha(arquivo="malha_sul_de_minas"):
    m = json.loads((RAIZ / "dados" / f"{arquivo}.geojson").read_text(encoding="utf-8"))
    formas = {}
    for f in m["features"]:
        g = f["geometry"]
        partes = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        formas[int(f["properties"]["codarea"])] = [np.array(p[0]) for p in partes]
    return formas


MALHA = malha()


def mapa(ax, valores, cmap, norma, vazio="#e4e6ea", borda="white"):
    """valores: Series com índice cod_ibge."""
    cmap = colormaps[cmap] if isinstance(cmap, str) else cmap
    pedacos, cores = [], []
    for cod, partes in MALHA.items():
        v = valores.get(cod, np.nan)
        for p in partes:
            pedacos.append(Polygon(p))
            cores.append(vazio if v != v else cmap(norma(v)))
    ax.add_collection(PatchCollection(pedacos, facecolors=cores, edgecolors=borda, linewidths=0.4))
    todos = np.vstack([p for partes in MALHA.values() for p in partes])
    (x0, y0), (x1, y1) = todos.min(axis=0), todos.max(axis=0)
    limpar(ax)
    ax.set(xlim=(x0 - 0.03, x1 + 0.03), ylim=(y0 - 0.03, y1 + 0.03), aspect=1 / np.cos(np.radians(21.6)))


def centro(cod):
    p = max(MALHA[cod], key=len)
    return (p.min(axis=0) + p.max(axis=0)) / 2


def legenda_faixas(ax, cores, textos, titulo, x=0.0, y=-0.02):
    ax.text(x, y, titulo, transform=ax.transAxes, fontsize=10, color=APOIO, va="top")
    passo = 0.155
    for i, (cor, t) in enumerate(zip(cores, textos)):
        ax.add_patch(Rectangle((x + i * passo, y - 0.115), passo - 0.012, 0.045, transform=ax.transAxes, color=cor, clip_on=False))
        ax.text(x + i * passo + (passo - 0.012) / 2, y - 0.13, t, transform=ax.transAxes, fontsize=9, ha="center", va="top")


def crescimento_mapas():
    s = indicadores.set_index("cod_ibge")["cresc_pop_2010_2022_pct_aa"]
    lim = [-2, -1, -0.5, 0, 0.5, 1, 6]
    div = [colormaps["PuOr"](v) for v in (0.08, 0.22, 0.38, 0.62, 0.78, 0.95)]
    seq = [colormaps["Blues"](v) for v in (0.08, 0.24, 0.4, 0.57, 0.75, 0.97)]
    textos = ["< −1", "−1 a −0,5", "−0,5 a 0", "0 a 0,5", "0,5 a 1", "> 1"]
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.9))
    for ax, cores, titulo in zip(eixos, (seq, div), ("Sequencial: onde está o zero?", "Divergente: o zero é a fronteira")):
        mapa(ax, s, ListedColormap(cores), BoundaryNorm(lim, 6))
        ax.set_title(titulo)
        legenda_faixas(ax, cores, textos, "Crescimento da população, % ao ano")
    fig.tight_layout(w_pad=1)
    salvar(fig, "crescimento-mapas")


def arco_iris():
    x, y = np.meshgrid(np.linspace(0, 6, 180), np.linspace(0, 4, 120))
    z = np.exp(-((x - 1.8) ** 2 + (y - 2.2) ** 2) / 1.6) + 0.8 * np.exp(-((x - 4.4) ** 2 / 2 + (y - 1.6) ** 2))
    fig, eixos = plt.subplots(2, 2, figsize=(8.4, 4.6), height_ratios=[8, 1])
    for j, (nome, titulo) in enumerate([("jet", "Arco-íris (jet)"), ("viridis", "Viridis")]):
        eixos[0, j].imshow(z, cmap=nome, origin="lower", aspect="auto")
        eixos[0, j].set_title(titulo)
        rampa = colormaps[nome](np.linspace(0, 1, 256))[:, :3]
        luz = rampa @ [0.2126, 0.7152, 0.0722]
        eixos[1, j].imshow(np.stack([rampa, np.repeat(luz[:, None], 3, axis=1)]), aspect="auto", interpolation="nearest")
        limpar(eixos[0, j], eixos[1, j])
    eixos[1, 0].set_ylabel("cor\ncinza", rotation=0, ha="right", va="center", fontsize=10)
    fig.tight_layout()
    salvar(fig, "arco-iris")


DEUTERANOPIA = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]])


def simular(cor):
    c = np.array(to_rgb(cor))
    linear = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    s = np.clip(DEUTERANOPIA @ linear, 0, 1)
    return np.clip(np.where(s <= 0.0031308, 12.92 * s, 1.055 * s ** (1 / 2.4) - 0.055), 0, 1)


def daltonismo():
    m = emprego[(emprego["ano"] == 2025)].groupby("mes")["saldo"].sum() / 1000
    fig, eixos = plt.subplots(2, 2, figsize=(9.2, 4.6), sharex=True, sharey=True)
    pares = [("#2f8f3a", "#c8402f"), (AZUL, LARANJA)]
    for i, (sobe, desce) in enumerate(pares):
        for j, f in enumerate([lambda c: c, simular]):
            ax = eixos[i, j]
            ax.bar(m.index, m, color=[f(sobe) if v > 0 else f(desce) for v in m], width=0.75)
            ax.axhline(0, color=APOIO, linewidth=1)
            ax.spines[["left", "bottom"]].set_visible(False)
            ax.set(xticks=range(1, 13), yticks=[])
            ax.set_xticklabels(list("JFMAMJJASOND"), fontsize=10)
            ax.set_title(f"{['Verde e vermelho', 'Azul e laranja'][i]}: {['visão comum', 'com deuteranopia'][j]}", fontsize=11.5)
    fig.tight_layout()
    salvar(fig, "daltonismo")


def cor_destaque():
    s = indicadores[indicadores["populacao_2022"] > 40000].set_index("municipio")["cresc_pop_2010_2022_pct_aa"].sort_values(ascending=False)
    s = s.drop("Extrema")
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    muitas = (PALETA_SETE * 3)[:len(s)]
    barras(a, s, cor=muitas, casas=2)
    barras(b, s, cor=[LARANJA if n == "Varginha" else CINZA for n in s.index], casas=2)
    a.set_title("Uma cor para cada barra")
    b.set_title("Uma cor para uma pergunta")
    fig.tight_layout(w_pad=3)
    salvar(fig, "cor-destaque")


# ---------- 4.4 ----------
def total_ou_razao():
    q = cafe24.set_index("cod_ibge")["quantidade_t"] / 1000
    r = cafe24.set_index("cod_ibge")["rendimento_kg_ha"]
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.9))
    for ax, s, lim, nome, titulo, textos in [
            (eixos[0], q, [0, 1, 5, 10, 20, 32], "Blues", "Quanto se colhe", ["até 1", "1 a 5", "5 a 10", "10 a 20", "> 20"]),
            (eixos[1], r, [800, 1200, 1400, 1600, 1800, 2110], "Oranges", "Quanto rende",
             ["< 1.200", "1.200 a\n1.399", "1.400 a\n1.599", "1.600 a\n1.799", "1.800\nou mais"])]:
        cores = [colormaps[nome](v) for v in (0.12, 0.32, 0.52, 0.74, 0.97)]
        mapa(ax, s, ListedColormap(cores), BoundaryNorm(lim, 5))
        ax.set_title(titulo)
        legenda_faixas(ax, cores + ["#e4e6ea"], textos + ["sem dado"],
                       "Café em 2024, mil toneladas" if ax is eixos[0] else "Café em 2024, kg por hectare")
    fig.tight_layout(w_pad=1)
    salvar(fig, "mapa-total-razao")


def pontos_ou_cor():
    p = indicadores.set_index("cod_ibge")
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.9))
    lim = [0, 5, 10, 20, 50, 170]
    cores = [colormaps["Blues"](v) for v in (0.12, 0.32, 0.52, 0.74, 0.97)]
    mapa(eixos[0], p["populacao_2022"] / 1000, ListedColormap(cores), BoundaryNorm(lim, 5))
    legenda_faixas(eixos[0], cores, ["até 5", "5 a 10", "10 a 20", "20 a 50", "> 50"], "População em 2022, mil habitantes")
    eixos[0].set_title("Cor na área")
    mapa(eixos[1], p["populacao_2022"] * np.nan, "Blues", LogNorm(1, 2), vazio="#eceef1")
    for cod, linha in p.sort_values("populacao_2022", ascending=False).iterrows():
        x, y = centro(cod)
        eixos[1].plot(x, y, "o", color=AZUL, alpha=0.6, markersize=0.056 * np.sqrt(linha["populacao_2022"]), markeredgecolor="white", markeredgewidth=0.5)
    for nome, dx, dy in [("Passos", 0, 0.17), ("Varginha", 0, 0.2), ("Poços de Caldas", 0, 0.21), ("Pouso Alegre", 0, 0.2)]:
        x, y = centro(p.index[p["municipio"] == nome][0])
        eixos[1].text(x + dx, y + dy, nome, ha="center", fontsize=9.5, fontweight="bold")
    eixos[1].set_title("Ponto com tamanho")
    eixos[1].text(0, -0.02, "A área do círculo mostra a população em 2022", transform=eixos[1].transAxes, fontsize=10, color=APOIO, va="top")
    fig.tight_layout(w_pad=1)
    salvar(fig, "mapa-pontos")


def projecoes():
    m = json.loads((RAIZ / "dados" / "paises_110m.geojson").read_text(encoding="utf-8"))

    def mercator(lon, lat):
        return lon, np.degrees(np.log(np.tan(np.pi / 4 + np.radians(np.clip(lat, -60, 83)) / 2)))

    def equal_earth(lon, lat):
        a1, a2, a3, a4 = 1.340264, -0.081106, 0.000893, 0.003796
        t = np.arcsin(np.sqrt(3) / 2 * np.sin(np.radians(lat)))
        x = 2 * np.sqrt(3) * np.radians(lon) * np.cos(t) / (3 * (9 * a4 * t**8 + 7 * a3 * t**6 + 3 * a2 * t**2 + a1))
        return np.degrees(x), np.degrees(a4 * t**9 + a3 * t**7 + a2 * t**3 + a1 * t)

    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.3))
    for ax, f, titulo in [(eixos[0], mercator, "Mercator"), (eixos[1], equal_earth, "Equal Earth")]:
        # o contorno do mundo mostra que nada foi cortado: é a projeção que achata os polos
        lat = np.linspace(-60, 83 if f is mercator else 90, 90)
        x, y = f(np.r_[np.full(90, -180.0), np.full(90, 180.0)], np.r_[lat, lat[::-1]])
        mundo = ax.add_patch(Polygon(np.column_stack([x, y]), facecolor="#f4f6f8", edgecolor=CINZA, linewidth=0.8, zorder=0))
        for pais in m["features"]:
            nome = pais["properties"]["nome"]
            if nome == "Antarctica":
                continue
            g = pais["geometry"]
            cor = {"Greenland": LARANJA, "Brazil": AZUL}.get(nome, "#d5d9de")
            for parte in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
                p = np.array(parte[0])
                p[:, 0] = np.unwrap(p[:, 0], period=360)    # a Rússia passa do meridiano 180 e continua do outro lado
                for volta in (0, -360):
                    if p[:, 0].max() + volta > -180:
                        forma = Polygon(np.column_stack(f(p[:, 0] + volta, p[:, 1])), facecolor=cor, edgecolor="white", linewidth=0.3)
                        ax.add_patch(forma)
                        forma.set_clip_path(mundo)
        for nome, cor, lon, lat in [("Groenlândia", LARANJA, -40, 57), ("Brasil", AZUL, -30, -22)]:
            x, y = f(np.array([lon]), np.array([lat]))
            ax.text(x[0] + (0 if nome == "Brasil" else 4), y[0], nome, color=cor, fontweight="bold", fontsize=11, va="center")
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.set_title(titulo)
        limpar(ax)
    fig.tight_layout()
    salvar(fig, "mapa-projecoes")


def cartograma():
    estados = ler("indicadores_ufs_2022").set_index("cod_ibge")
    formas = malha("malha_ufs_brasil")
    centros = {c: (p.min(axis=0) + p.max(axis=0)) / 2 for c, p in ((c, max(v, key=len)) for c, v in formas.items())}
    codigos = list(estados.index)
    pos = np.array([centros[c] for c in codigos])
    raio = 0.00062 * np.sqrt(estados["populacao_2022"].to_numpy())
    origem = pos.copy()
    for _ in range(600):    # afasta os círculos que se cobrem e puxa cada um de volta ao seu lugar
        pos += 0.01 * (origem - pos)
        for i in range(len(pos)):
            for j in range(i):
                d = pos[i] - pos[j]
                dist = np.hypot(*d)
                falta = raio[i] + raio[j] + 0.12 - dist
                if falta > 0:
                    pos[i] += d / dist * falta / 2
                    pos[j] -= d / dist * falta / 2
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.8))
    cor = {c: LARANJA if estados.loc[c, "uf"] == "MG" else ("#8fbdf0" if estados.loc[c, "uf"] != "AM" else AZUL) for c in codigos}
    for c in codigos:
        for p in formas[c]:
            eixos[0].add_patch(Polygon(p, facecolor=cor[c], edgecolor="white", linewidth=0.6))
    for c, (x, y), r in zip(codigos, pos, raio):
        eixos[1].add_patch(plt.Circle((x, y), r, facecolor=cor[c], edgecolor="white", linewidth=0.6))
        eixos[1].text(x, y, estados.loc[c, "uf"], ha="center", va="center", fontsize=6.5 + r, color=TEXTO)
    for uf in ("AM", "MG"):
        x, y = centros[estados.index[estados["uf"] == uf][0]]
        eixos[0].text(x, y, uf, ha="center", va="center", fontsize=11, fontweight="bold", color=TEXTO)
    for ax, titulo in zip(eixos, ["Tamanho: território", "Tamanho: população"]):
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.set_title(titulo)
        limpar(ax)
    fig.tight_layout()
    salvar(fig, "mapa-cartograma")


def faixas_mudam():
    s = indicadores.set_index("cod_ibge")["pib_per_capita_2022_reais"] / 1000
    q = np.quantile(s, [0, 0.2, 0.4, 0.6, 0.8, 1])
    iguais = np.linspace(s.min(), s.max(), 6)
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.9))
    cores = [colormaps["YlGnBu"](v) for v in (0.08, 0.3, 0.5, 0.72, 0.97)]
    for ax, lim, titulo in [(eixos[0], iguais, "Faixas do mesmo tamanho"), (eixos[1], q, "Faixas com o mesmo número de municípios")]:
        mapa(ax, s, ListedColormap(cores), BoundaryNorm(lim, 5, clip=True), borda="#c9ccd2")
        ax.set_title(titulo)
        legenda_faixas(ax, cores, [f"{numero(a)} a {numero(b)}" for a, b in zip(lim[:-1], lim[1:])], "PIB por habitante em 2022, mil reais")
    print("maior faixa igual:", (s <= iguais[1]).sum(), "de", len(s), iguais.round(1), q.round(1))
    fig.tight_layout(w_pad=1)
    salvar(fig, "mapa-faixas")


def recorte_muda():
    t = indicadores.set_index("cod_ibge")
    s = t["pib_per_capita_2022_reais"] / 1000
    soma = t.groupby("microrregiao")[["pib_2022_mil_reais", "populacao_2022"]].sum()
    por_micro = soma["pib_2022_mil_reais"] / soma["populacao_2022"]
    print(por_micro.round(1).sort_values().to_dict())
    pa = t["microrregiao"] == "Pouso Alegre"
    print("abaixo da média de Pouso Alegre:", (s[pa] < por_micro["Pouso Alegre"]).sum(), "de", pa.sum(), s[pa].sort_values().round(1).tolist())
    lim, textos = [0, 20, 30, 40, 80, 330], ["até 20", "20 a 30", "30 a 40", "40 a 80", "mais de 80"]
    cores = [colormaps["YlGnBu"](v) for v in (0.08, 0.3, 0.5, 0.72, 0.97)]
    fig, eixos = plt.subplots(1, 2, figsize=(9.6, 4.9))
    for ax, v, titulo in [(eixos[0], s, "146 municípios"), (eixos[1], t["microrregiao"].map(por_micro), "10 microrregiões")]:
        mapa(ax, v, ListedColormap(cores), BoundaryNorm(lim, 5), borda="#c9ccd2" if v is s else "face")
        ax.set_title(titulo)
        legenda_faixas(ax, cores, textos, "PIB por habitante em 2022, mil reais")
    fig.tight_layout(w_pad=1)
    salvar(fig, "mapa-recorte")


# ---------- 4.5 ----------
def relevo(x, y):
    return (820 + 300 * np.exp(-((x - 1.6) ** 2 + (y - 2.3) ** 2) / 0.55) + 200 * np.exp(-((x - 4.3) ** 2 / 2 + (y - 1.7) ** 2 / 1.0))
            - 40 * np.exp(-((x - 3) ** 2 + (y - 3.4) ** 2) / 0.8))


GX, GY = np.meshgrid(np.linspace(0, 6, 241), np.linspace(0, 4, 161))
CURVAS = np.arange(800, 1151, 25)


def quadro(ax, titulo):
    ax.set(xlim=(0, 6), ylim=(0, 4), xticks=[], yticks=[], aspect="equal")
    for lado in ax.spines.values():
        lado.set(visible=True, color=GRADE)
    ax.set_title(titulo, fontsize=11.5)


def amostras():
    from matplotlib.tri import LinearTriInterpolator, Triangulation
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 2.7))
    rng = np.random.default_rng(5)
    for ax, n in zip(eixos, (12, 60, 400)):
        x, y = rng.uniform(0, 6, n), rng.uniform(0, 4, n)
        x, y = np.r_[x, 0, 6, 0, 6], np.r_[y, 0, 0, 4, 4]
        z = LinearTriInterpolator(Triangulation(x, y), relevo(x, y))(GX, GY)
        ax.contourf(GX, GY, z, CURVAS, cmap="YlOrBr", extend="both")
        ax.plot(x[:n], y[:n], ".", color=TEXTO, markersize=3.5 if n < 100 else 1.6)
        quadro(ax, f"{n} medidas")
    fig.tight_layout()
    salvar(fig, "campo-amostras")


def tres_desenhos():
    z = relevo(GX, GY)
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 2.7))
    a, b, c = eixos
    a.pcolormesh(GX, GY, z, cmap="YlOrBr", rasterized=True)
    linhas = b.contour(GX, GY, z, np.arange(850, 1151, 50), colors=AZUL, linewidths=1.2)
    b.clabel(linhas, [850, 950, 1050], fontsize=8.5)
    c.contourf(GX, GY, z, np.arange(750, 1201, 50), cmap="YlOrBr")
    c.contour(GX, GY, z, np.arange(850, 1151, 50), colors="white", linewidths=0.8)
    for ax, t in zip(eixos, ["Mapa de calor", "Isolinhas", "As duas coisas"]):
        quadro(ax, t)
    fig.tight_layout()
    salvar(fig, "campo-desenhos")


def corte():
    z = relevo(GX, GY)
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.6, 5.6), sharex=True, height_ratios=[1.5, 1])
    linhas = a.contour(GX, GY, z, np.arange(850, 1151, 50), colors=AZUL, linewidths=1.3)
    a.clabel(linhas, [850, 950, 1050], fontsize=9)
    a.axhline(2.1, color=LARANJA, linewidth=2)
    a.text(0.05, 2.18, "corte", color=LARANJA, fontweight="bold")
    a.set(xticks=[], yticks=[], ylim=(0, 4))
    x = GX[0]
    b.fill_between(x, 800, relevo(x, 2.1), color="#f5d9c6")
    b.plot(x, relevo(x, 2.1), color=LARANJA, linewidth=2.4)
    b.set(ylim=(800, 1150), xlabel="Distância, km", ylabel="Altitude, m", xlim=(0, 6))
    milhar(b.yaxis)
    b.grid(axis="y")
    a.set_title("Visto de cima")
    b.set_title("Visto de lado")
    fig.tight_layout()
    salvar(fig, "campo-corte")


def vento():
    def campo(x, y):
        u, v = 1.0 + 0 * x, 0.15 * np.sin(x)
        for cx, cy, forca in [(2, 1.3, 4.2), (4.2, 2.8, -4.2)]:
            r2 = (x - cx) ** 2 + (y - cy) ** 2
            u = u - forca * (y - cy) * np.exp(-r2 / 0.9)
            v = v + forca * (x - cx) * np.exp(-r2 / 0.9)
        return u, v
    u, v = campo(GX, GY)
    vel = np.hypot(u, v)
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 2.7))
    p = (slice(8, None, 20), slice(8, None, 20))
    eixos[0].quiver(GX[p], GY[p], u[p], v[p], color=AZUL, scale=38, width=0.007)
    eixos[1].streamplot(GX, GY, u, v, color=AZUL, density=0.9, linewidth=1.1, arrowsize=0.9)
    eixos[2].pcolormesh(GX, GY, vel, cmap="Blues", rasterized=True)
    for ax, t in zip(eixos, ["Setas", "Linhas de corrente", "Só a velocidade"]):
        quadro(ax, t)
    fig.tight_layout()
    salvar(fig, "campo-vento")


# ---------- 4.6 ----------
G = nx.from_pandas_edgelist(vizinhanca, "municipio_a", "municipio_b")
CODIGO = dict(zip(indicadores["municipio"], indicadores["cod_ibge"]))
POS = {n: centro(CODIGO[n]) for n in G}


def desenha_rede(ax, g, pos, cor=AZUL, tamanho=20, linha=CINZA, largura=0.8, zorder=1):
    for a, b in g.edges:
        ax.plot(*zip(pos[a], pos[b]), color=linha, linewidth=largura, zorder=zorder)
    xy = np.array([pos[n] for n in g])
    ax.scatter(xy[:, 0], xy[:, 1], s=tamanho, c=cor, zorder=zorder + 2, edgecolors="white", linewidths=0.6)


def rede_caminho():
    fig, ax = plt.subplots(figsize=(8.4, 5.6))
    cam = nx.shortest_path(G, "Varginha", "Passos")
    desenha_rede(ax, G, POS, cor="#aab1ba", tamanho=26)
    ax.plot(*zip(*[POS[n] for n in cam]), color=LARANJA, linewidth=3, zorder=5)
    for n in cam:
        ax.plot(*POS[n], "o", color=LARANJA, markersize=9, markeredgecolor="white", zorder=6)
        dx, dy, ha = {"Passos": (-9, -4, "right"), "Alpinópolis": (9, 1, "left"), "Carmo do Rio Claro": (10, -3, "left"),
                      "Alfenas": (-10, -4, "right"), "Paraguaçu": (-9, -5, "right"), "Elói Mendes": (0, -17, "center"),
                      "Varginha": (9, 0, "left")}[n]
        ax.annotate(n, POS[n], xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=10.5, fontweight="bold", zorder=7,
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 0.6})
    limpar(ax)
    ax.set_aspect(1 / np.cos(np.radians(21.6)))
    print(cam)
    salvar(fig, "rede-caminho")


def micro(nome):
    nomes = indicadores[indicadores["microrregiao"] == nome]["municipio"]
    return G.subgraph(sorted(nomes))


SEMENTES = (4, 9, 14)


def tres_layouts():
    g = micro("Varginha")
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 3.5))
    for ax, semente in zip(eixos, SEMENTES):
        g2 = nx.Graph()
        g2.add_nodes_from(sorted(g.nodes))
        g2.add_edges_from(sorted(tuple(sorted(e)) for e in g.edges))
        pos = nx.spring_layout(g2, seed=semente)
        desenha_rede(ax, g2, pos, tamanho=60, largura=1.2)
        carmo, eloi = pos["Carmo da Cachoeira"][1], pos["Elói Mendes"][1]
        lados = {"Guapé": -1, "Carmo da Cachoeira": 1 if carmo > eloi else -1, "Elói Mendes": -1 if carmo > eloi else 1}
        for n, lado in lados.items():
            ax.plot(*pos[n], "o", color=LARANJA, markersize=9, markeredgecolor="white", zorder=6)
            ax.annotate(n, pos[n], xytext=(0, 9 * lado), textcoords="offset points", ha="center",
                        va="bottom" if lado > 0 else "top", fontsize=10, fontweight="bold", zorder=7,
                        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 0.4})
        limpar(ax)
        ax.margins(0.13)
        ax.set_title(f"seed={semente}", fontsize=11.5)

    fig.tight_layout()
    salvar(fig, "rede-layouts")


def rede_matriz():
    g = micro("Varginha")
    ordem = list(nx.utils.reverse_cuthill_mckee_ordering(g))
    m = nx.to_numpy_array(g, nodelist=ordem)
    fig, ax = plt.subplots(figsize=(6.2, 5.6))
    n = len(ordem)
    for i in range(n):
        for j in range(n):
            cor = AZUL if m[i, j] else ("#d5d9de" if i == j else "#f3f5f7")
            ax.add_patch(Rectangle((j, n - 1 - i), 0.92, 0.92, color=cor))
    ax.set(xlim=(0, n), ylim=(0, n), aspect="equal")
    ax.set_yticks([n - 1 - i + 0.46 for i in range(n)], ordem, fontsize=10, color=TEXTO)
    ax.xaxis.tick_top()
    ax.set_xticks([i + 0.46 for i in range(n)], ordem, rotation=60, ha="left", rotation_mode="anchor", fontsize=10, color=TEXTO)
    for lado in ax.spines.values():
        lado.set_visible(False)
    graus = sorted(g.degree, key=lambda k: -k[1])
    print(graus)
    salvar(fig, "rede-matriz")


def arvore():
    s = despesas[(despesas["ano"] == 2024) & (despesas["municipio"].isin(["Alfenas", "Pouso Alegre", "Varginha"]))]
    principais = ["Saúde", "Educação", "Urbanismo", "Administração"]
    s = s.assign(grupo=s["funcao"].where(s["funcao"].isin(principais), "Outras"))
    t = s.pivot_table(index="municipio", columns="grupo", values="despesa_empenhada_reais", aggfunc="sum")[principais + ["Outras"]] / 1e6
    t = t.loc[t.sum(axis=1).sort_values(ascending=False).index]
    print(t.round(0), t.sum(axis=1))
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.8, 4.3), width_ratios=[1.05, 1])
    total = t.to_numpy().sum()
    # nó-aresta
    folhas = [(m, f) for m in t.index for f in t.columns]
    ys = {}
    y = 0
    for m in t.index:
        for f in t.columns:
            ys[(m, f)] = -y
            y += 1
        y += 0.6
    meio = {m: np.mean([ys[(m, f)] for f in t.columns]) for m in t.index}
    raiz = np.mean(list(meio.values()))
    for (m, cor) in zip(t.index, PALETA):
        a.plot([0, 1], [raiz, meio[m]], color=CINZA, linewidth=1.3, zorder=1)
        for f in t.columns:
            a.plot([1, 2], [meio[m], ys[(m, f)]], color=CINZA, linewidth=1, zorder=1)
            a.plot(2, ys[(m, f)], "o", color=cor, markersize=6, zorder=2)
            a.text(2.08, ys[(m, f)], f"{f}, {numero(t.loc[m, f])}", va="center", fontsize=9)
        a.plot(1, meio[m], "o", color=cor, markersize=10, zorder=2)
        a.annotate(m, (1, meio[m]), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=10, fontweight="bold",
                   bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.8, "pad": 0.4})
    a.plot(0, raiz, "o", color=TEXTO, markersize=11)
    a.set(xlim=(-0.2, 3.1))
    a.set_title("Nó-aresta")
    # treemap: colunas por município, faixas por função
    x = 0
    for m, cor in zip(t.index, PALETA):
        largura = t.loc[m].sum() / total
        y = 1
        for k, f in enumerate(t.columns):
            altura = t.loc[m, f] / t.loc[m].sum()
            y -= altura
            clara = np.array(to_rgb(cor)) * (1 - 0.13 * k) + 0.13 * k
            b.add_patch(Rectangle((x, y), largura, altura, facecolor=clara, edgecolor="white", linewidth=1.2))
            b.text(x + 0.012, y + altura - 0.012, "Admin." if f == "Administração" and largura < 0.25 else f, va="top", fontsize=9 if altura > 0.07 else 7.5, color="white" if k < 3 else TEXTO)
        b.add_patch(Rectangle((x, 0), largura, 1, fill=False, edgecolor="white", linewidth=5))
        b.text(x + largura / 2, 1.02, m, ha="center", fontsize=10, fontweight="bold")
        x += largura
    b.set(xlim=(0, 1), ylim=(0, 1.1))
    b.set_title("Treemap")
    limpar(a, b)
    fig.tight_layout()
    salvar(fig, "arvore-treemap")


gerar([destinos, empilhadas, calor, partes, paralelas, truncado, raio_area, tres_d, dados_tinta, dois_eixos, tres_canais_cor,
       crescimento_mapas, arco_iris, daltonismo, cor_destaque, total_ou_razao, pontos_ou_cor, projecoes, cartograma,
       faixas_mudam, recorte_muda,
       amostras, tres_desenhos, corte, vento, rede_caminho, tres_layouts, rede_matriz, arvore])
