"""Gera as figuras do capítulo 5 do livro, em SVG, na pasta livro/figuras/.

Os dados vêm da pasta dados/. As telas dos apps e as imagens paradas das
demonstrações em D3 saem de scripts/gerar_apps_livro.py.

Uso: python3 scripts/gerar_figuras_livro_cap5.py [nome_da_funcao ...]
"""
import json

import numpy as np
from matplotlib.collections import PolyCollection
from matplotlib.patches import Circle, Rectangle

from livro_comum import (APOIO, AZUL, CINZA, GRADE, LARANJA, PALETA, RAIZ, TEXTO, VERDE, gerar, ler, limpar, milhar,
                         numero, plt, salvar)

despesas = ler("despesas_funcao_sul_de_minas_2015_2024")
despesas["por_habitante"] = despesas["despesa_empenhada_reais"] / despesas["populacao"]
d24 = despesas[despesas["ano"] == 2024]
emprego = ler("emprego_formal_sul_de_minas_2020_2026")
TEMPO = emprego["ano"] + (emprego["mes"] - 0.5) / 12
emprego["t"] = TEMPO


def largo(funcoes):
    t = d24[d24["funcao"].isin(funcoes)].pivot_table(index="municipio", columns="funcao", values="por_habitante")
    return t.join(d24.groupby("municipio")["populacao"].first()).dropna()


# ---------- 5.1 ----------

def destaque_selecao():
    t = largo(["Saúde", "Educação"])
    escolhidos = ["Varginha", "Alfenas", "Extrema"]
    porte = np.where(t["populacao"] > 50000, LARANJA, np.where(t["populacao"] > 20000, VERDE, AZUL))
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 3.5), sharex=True, sharey=True)
    for ax, titulo in zip(eixos, ["Outra cor", "Contorno", "Apagar o resto"]):
        sel = t.index.isin(escolhidos)
        ax.scatter(t["Educação"], t["Saúde"], s=22, c=porte, alpha=0.18 if titulo == "Apagar o resto" else 0.75, linewidths=0)
        estilo = {"Outra cor": dict(c="black"), "Contorno": dict(c=porte[sel], edgecolors="black", linewidths=1.8),
                  "Apagar o resto": dict(c=porte[sel])}[titulo]
        ax.scatter(t.loc[sel, "Educação"], t.loc[sel, "Saúde"], s=60, zorder=3, **estilo)
        ax.set_title(titulo, fontsize=11.5)
        ax.set(xlabel="Educação, R$ por habitante", ylim=(0, 4400), xlim=(0, 3800))
        milhar(ax.xaxis)
        milhar(ax.yaxis)
    eixos[0].set_ylabel("Saúde, R$ por habitante")
    fig.tight_layout()
    salvar(fig, "destaque-selecao")


# ---------- 5.2 ----------

def indices(nomes):
    g = emprego[emprego["municipio"].isin(nomes)].pivot_table(index="t", columns="municipio", values="estoque")
    return g / g.iloc[0] * 100


def juntas_separadas():
    nomes = ["Extrema", "Pouso Alegre", "Passos", "Varginha", "Alfenas", "Itajubá", "Três Corações", "Poços de Caldas"]
    g = indices(nomes)[nomes]
    print(g.iloc[-1].round(1).to_dict())
    cores = PALETA + ["#e0ac2b", "#d1495b", "#6c757d", "#17a2b8", "#8d6e63"]
    fig = plt.figure(figsize=(9.8, 4.3))
    grade = fig.add_gridspec(2, 6, width_ratios=[1.35, 1.35, 1, 1, 1, 1], wspace=0.35, hspace=0.35)
    ax = fig.add_subplot(grade[:, :2])
    for n, c in zip(nomes, cores):
        ax.plot(g.index, g[n], color=c, linewidth=1.8, label=n)
    ax.legend(fontsize=8.5, frameon=False, loc="upper left", labelspacing=0.2, borderpad=0, handlelength=1.4)
    ax.set_title("Sobrepostas")
    ax.set(xticks=[2020, 2023, 2026], ylim=(85, 212))
    ax.grid(axis="y")
    for i, n in enumerate(nomes):
        a = fig.add_subplot(grade[i // 4, 2 + i % 4])
        for m in nomes:
            a.plot(g.index, g[m], color="#d5d9de", linewidth=0.8)
        a.plot(g.index, g[n], color=AZUL, linewidth=2.2)
        a.set_title(n, fontsize=10)
        a.set(xticks=[2020, 2026], ylim=(85, 212), yticks=[100, 200])
        a.tick_params(labelsize=9)
        if i % 4:
            a.set_yticklabels([])
        if i < 4:
            a.set_xticklabels([])
    salvar(fig, "juntas-separadas")


def divisao_pergunta():
    cidades, funcoes = ["Varginha", "Pouso Alegre", "Extrema"], ["Saúde", "Educação", "Urbanismo"]
    t = d24.pivot_table(index="municipio", columns="funcao", values="por_habitante").loc[cidades, funcoes]
    print(t.round(0))
    fig, linhas = plt.subplots(2, 3, figsize=(9.6, 4.8), sharey=True)
    for j, c in enumerate(cidades):
        linhas[0, j].bar(funcoes, t.loc[c], color=PALETA[:3], width=0.68)
        linhas[0, j].set_title(c, fontsize=11.5)
    for j, f in enumerate(funcoes):
        linhas[1, j].bar(cidades, t[f], color=PALETA[j], width=0.68)
        linhas[1, j].set_title(f, fontsize=11.5)
    for ax in linhas.flat:
        ax.spines["left"].set_visible(False)
        ax.set(yticks=[], ylim=(0, 4650))
        for barra in ax.patches:
            ax.text(barra.get_x() + barra.get_width() / 2, barra.get_height() + 60, numero(barra.get_height()),
                    ha="center", va="bottom", fontsize=9.5)
        ax.tick_params(axis="x", length=0, labelsize=10)
    fig.tight_layout(h_pad=1.8)
    salvar(fig, "divisao-pergunta")


# ---------- 5.3 ----------

def controle_pista():
    p = d24.groupby("municipio")["populacao"].first()
    limites = np.array([0, 5000, 10000, 20000, 50000, 200000])
    n = np.histogram(p, limites)[0]
    print(n)
    fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 3.9), height_ratios=[1, 3.2], sharex=True)
    for ax in (a, b):
        ax.plot([0, 5], [0, 0], color=CINZA, linewidth=4, solid_capstyle="round", clip_on=False, zorder=1)
        ax.plot([3, 5], [0, 0], color=AZUL, linewidth=4, zorder=2, clip_on=False)
        ax.plot([3, 5], [0, 0], "o", color="white", markeredgecolor=AZUL, markeredgewidth=2.5, markersize=12, zorder=3, clip_on=False)
    for i, k in enumerate(n):
        b.bar(i + 0.5, k, width=0.94, bottom=3, color=AZUL if i >= 3 else "#d5d9de")
        b.text(i + 0.5, k + 4, str(k), ha="center", va="bottom", fontsize=11, color=TEXTO)
    a.set_title("Controle comum", loc="left")
    b.set_title("Controle com pista", loc="left")
    a.set(ylim=(-1, 1), xlim=(-0.15, 5.15))
    b.set(ylim=(-6, 72), yticks=[])
    a.set_yticks([])
    for ax in (a, b):
        ax.spines[["left", "bottom"]].set_visible(False)
        ax.tick_params(length=0)
    b.set_xticks(range(6), ["0", "5 mil", "10 mil", "20 mil", "50 mil", "200 mil"])
    b.set_xlabel("População do município")
    fig.tight_layout()
    salvar(fig, "controle-pista")


def niveis():
    fig, eixos = plt.subplots(1, 3, figsize=(9.6, 3.6), sharey=True)
    for ax, chave, titulo in [(eixos[0], "municipio", "146 municípios"), (eixos[1], "microrregiao", "10 microrregiões"),
                              (eixos[2], None, "1 região")]:
        e = emprego.assign(tudo="Sul de Minas") if chave is None else emprego
        g = e.pivot_table(index="t", columns=chave or "tudo", values="estoque", aggfunc="sum")
        g = g / g.iloc[0] * 100
        if chave == "municipio":
            print("fora do quadro:", ((g > 210) | (g < 60)).any().sum())
        ax.plot(g.index, g, color=AZUL if chave is None else "#9aa3b0", linewidth=2.6 if chave is None else 0.8 if chave == "municipio" else 1.4,
                alpha=0.5 if chave == "municipio" else 1)
        if chave == "microrregiao":
            ax.plot(g.index, g["Pouso Alegre"], color=LARANJA, linewidth=2.6)
            ax.text(2023.0, 143, "Pouso Alegre", color=LARANJA, fontweight="bold", ha="right", fontsize=10.5)
        ax.set_title(titulo)
        ax.set(ylim=(60, 210), xticks=[2020, 2022, 2024, 2026], yticks=[100, 150, 200])
        ax.grid(axis="y")
    eixos[0].set_ylabel("Empregos, jan. 2020 = 100")
    fig.tight_layout()
    salvar(fig, "niveis-emprego")


def duas_dimensoes():
    t = d24.pivot_table(index="municipio", columns="funcao", values="por_habitante", aggfunc="sum")
    t = t.dropna(axis="columns")  # só as áreas que todos declararam: sem dado não é zero
    z = np.log1p(t)
    z = (z - z.mean()) / z.std()
    u, s, v = np.linalg.svd(z, full_matrices=False)
    xy = u[:, :2] * s[:2] * np.sign(v[:2].sum(axis=1))
    pop = d24.groupby("municipio")["populacao"].first().loc[z.index]
    print(len(t.columns), "colunas;", (s**2 / (s**2).sum())[:2].round(2), np.corrcoef(xy[:, 0], np.log(pop))[0, 1].round(2))
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    for lo, hi, cor, nome in [(0, 5000, AZUL, "até 5 mil habitantes"), (5000, 20000, "#c3c8d0", "5 a 20 mil"),
                              (20000, 1e9, LARANJA, "mais de 20 mil")]:
        m = ((pop > lo) & (pop <= hi)).to_numpy()
        ax.scatter(xy[m, 0], xy[m, 1], s=34, color=cor, label=nome, edgecolors="white", linewidths=0.5, zorder=2 if cor != "#c3c8d0" else 1)
    for n, dx, ha in [("Carmo do Rio Claro", -4, "left"), ("Consolação", 4, "right")]:
        i = list(z.index).index(n)
        ax.annotate(n, xy[i], xytext=(dx, 9), textcoords="offset points", ha=ha, fontsize=10, color=APOIO)
    ax.legend(frameon=False, fontsize=10, loc="lower left")
    ax.set(xticks=[], yticks=[], xlabel="Primeira coluna nova", ylabel="Segunda coluna nova", aspect="equal")
    fig.tight_layout()
    salvar(fig, "duas-dimensoes")


# ---------- 5.4 ----------

def mapa_foco():
    """O mesmo foco, a microrregião de Varginha, por três caminhos."""
    municipios = ler("indicadores_sul_de_minas").set_index("cod_ibge")
    micro, nome = municipios["microrregiao"], municipios["municipio"]
    formas = {}
    escala = np.array([np.cos(np.radians(21.6)), 1])    # um grau de longitude é mais curto do que um de latitude
    for f in json.loads((RAIZ / "dados" / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))["features"]:
        g = f["geometry"]
        partes = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        formas[int(f["properties"]["codarea"])] = [np.array(p[0]) * escala for p in partes]
    meio = {c: (lambda p: (p.min(axis=0) + p.max(axis=0)) / 2)(max(v, key=len)) for c, v in formas.items()}
    foco = np.mean([meio[c] for c in formas if micro[c] == "Varginha"], axis=0)

    def pintar(ax, muda, zorder=1, recorte=None, juntar=False):
        for c, partes in formas.items():
            dentro = micro[c] == "Varginha"
            cor = "#a9c9ef" if dentro else "#e0e4e9"
            m = PolyCollection([muda(p - foco) for p in partes], facecolor=cor, linewidth=0.5, zorder=zorder,
                               edgecolor=cor if juntar and not dentro else "white")
            ax.add_collection(m)
            if recorte is not None:
                m.set_clip_path(recorte)

    def escrever(ax, muda, raio=9):
        for c in formas:
            if nome[c] in ("Varginha", "Três Pontas", "Três Corações", "Boa Esperança", "Campos Gerais", "Guapé"):
                x, y = muda((meio[c] - foco)[None])[0]
                if np.hypot(x, y) < raio:
                    ax.text(x, y, nome[c], ha="center", va="center", fontsize=8.5, zorder=9)

    def peixe(p, alcance=1.5, forca=2.6):
        r = np.clip(np.hypot(p[:, 0], p[:, 1]) / alcance, 1e-9, None)
        return p * np.where(r < 1, (forca + 1) / (forca * r + 1), 1)[:, None]

    fig, (a, b, c) = plt.subplots(1, 3, figsize=(10.4, 4.1))
    pintar(a, lambda p: p, juntar=True)
    ajuste = {"São Lourenço": (0.08, 0.09), "Santa Rita do Sapucaí": (-0.1, -0.02)}
    for m in sorted(set(micro) - {"Varginha"}):
        x, y = np.mean([meio[k] for k in formas if micro[k] == m], axis=0) - foco + ajuste.get(m, (0, 0))
        texto = m.replace("São Sebastião do ", "S. Sebastião\ndo ").replace("Rita do ", "Rita\ndo ").replace("Poços de ", "Poços\nde ")
        a.text(x, y, texto, ha="center", va="center", fontsize=8, color=APOIO)
    pintar(b, lambda p: p)
    lente = Circle((0, 0), 0.95, facecolor="white", zorder=3)
    b.add_patch(lente)
    pintar(b, lambda p: p * 2.1, zorder=4, recorte=lente)
    b.add_patch(Circle((0, 0), 0.95, fill=False, edgecolor=APOIO, linewidth=1.6, zorder=5))
    escrever(b, lambda p: p * 2.1, raio=0.68)
    pintar(c, peixe)
    escrever(c, peixe)
    a.autoscale_view()
    for ax, titulo in zip((a, b, c), ("Omitir", "Sobrepor", "Distorcer")):
        ax.set(xlim=a.get_xlim(), ylim=a.get_ylim(), aspect="equal")
        ax.set_title(titulo)
        limpar(ax)
    fig.tight_layout()
    salvar(fig, "mapa-foco")


def distorcao():
    """As mesmas barras, retas e sob uma lente que aumenta o centro."""
    def lente(x, centro=4.5, raio=4.5, forca=3):
        u = (x - centro) / raio
        return centro + raio * np.sign(u) * (forca + 1) * np.abs(u) / (forca * np.abs(u) + 1)

    fig, eixos = plt.subplots(1, 2, figsize=(9.4, 3.9))
    for ax, f, titulo in [(eixos[0], lambda v: v, "Sem lente"), (eixos[1], lente, "Com a lente no centro")]:
        for v in np.arange(0, 9.1, 0.5):
            t = np.linspace(0, 9, 50)
            ax.plot(f(np.full(50, v)), f(t), color=GRADE, linewidth=0.8, zorder=0)
            ax.plot(f(t), f(np.full(50, v)), color=GRADE, linewidth=0.8, zorder=0)
        for y, cor, x0 in [(7.5, AZUL, 0.5), (4.5, LARANJA, 3), (1.5, VERDE, 5.5)]:
            a, b = f(np.array([x0, x0 + 3.0]))
            c, d = f(np.array([y - 0.4, y + 0.4]))
            ax.add_patch(Rectangle((a, c), b - a, d - c, color=cor, zorder=2))
        ax.set(xlim=(0, 9), ylim=(0, 9), aspect="equal")
        ax.set_title(titulo)
        limpar(ax)
    fig.tight_layout()
    salvar(fig, "distorcao")


gerar([destaque_selecao, juntas_separadas, divisao_pergunta, controle_pista, niveis, duas_dimensoes, mapa_foco, distorcao])
