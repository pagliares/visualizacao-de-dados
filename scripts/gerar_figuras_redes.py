"""Gera as figuras próprias da aula 25 (Redes e árvores), em SVG.

As ideias vêm de T. Munzner, *Visualization Analysis and Design* (cap. 9). As
figuras de outros autores que o capítulo reproduz não têm licença aberta: aqui os
exemplos são outros, com a rede de divisas e a hierarquia dos municípios do Sul de
Minas (dados/) ou com redes simuladas, com aviso no slide. Os gráficos interativos
vêm de scripts/gerar_figuras_plotly.py 25.

Uso: pip install -r requirements.txt scipy && python3 scripts/gerar_figuras_redes.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle, Wedge

RAIZ = Path(__file__).resolve().parent.parent
FIGURAS = RAIZ / "aulas" / "aula-25" / "figuras"
AZUL, LARANJA, VERDE, CINZA, APOIO = "#257de0", "#f47230", "#2a9d8f", "#b5bac1", "#666666"
CLARO = "#e3e6ea"

plt.rcParams.update({"svg.hashsalt": "aula-25", "font.size": 12, "axes.titlesize": 14,
                     "axes.titleweight": "bold"})

indicadores = pd.read_csv(RAIZ / "dados" / "indicadores_sul_de_minas.csv")
micro = indicadores.set_index("municipio")["microrregiao"]
divisas = pd.read_csv(RAIZ / "dados" / "vizinhanca_sul_de_minas.csv")
rede = nx.from_pandas_edgelist(divisas, "municipio_a", "municipio_b")


def salvar(fig, nome):
    fig.savefig(FIGURAS / f"{nome}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(f"aulas/aula-25/figuras/{nome}.svg")


def da_microrregiao(nome):
    """A parte da rede de divisas dentro de uma microrregião, em ordem alfabética."""
    nos = sorted(micro[micro == nome].index)
    parte = nx.Graph()
    parte.add_nodes_from(nos)
    parte.add_edges_from(sorted(rede.subgraph(nos).edges))
    return parte


def desenhar(ax, g, pos, cor=AZUL, tamanho=90, aresta=CINZA, largura=1.2):
    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=aresta, width=largura)
    nx.draw_networkx_nodes(g, pos, ax=ax, node_color=cor, node_size=tamanho,
                           edgecolors="white", linewidths=0.8)
    ax.set_axis_off()


def rotular(ax, pos, desvio=0.09, tamanho=11):
    for nome, (x, y) in pos.items():
        ax.text(x, y + desvio, nome, ha="center", fontsize=tamanho,
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.75, pad=0.6))


def quadro(ax, g, ordem, cores=None):
    """Matriz de adjacência, com a diagonal em cinza."""
    n = len(ordem)
    lugar = {no: i for i, no in enumerate(ordem)}
    for i in range(n):
        ax.add_patch(Rectangle((i, i), 1, 1, color=CLARO, linewidth=0))
    for a, b in g.edges:
        cor = (cores or {}).get(frozenset((a, b)), AZUL)
        for x, y in ((lugar[a], lugar[b]), (lugar[b], lugar[a])):
            ax.add_patch(Rectangle((x, y), 1, 1, facecolor=cor, edgecolor="white",
                                   linewidth=0.6 if n < 40 else 0))
    ax.set(xlim=(0, n), ylim=(n, 0), aspect="equal", xticks=[], yticks=[])
    for lado in ax.spines.values():
        lado.set_color(CINZA)


def arvore_dois_layouts():
    """Hierarquia região > microrregião > município, de cima para baixo e radial."""
    grupos = [(m, sorted(micro[micro == m].index)) for m in sorted(micro.unique())]
    total = sum(len(nos) for _, nos in grupos)
    fig, (vertical, radial) = plt.subplots(1, 2, figsize=(13, 5), width_ratios=[1.5, 1])
    folha, posicoes = 0, []
    for nome, nos in grupos:
        xs = [folha + i for i in range(len(nos))]
        folha += len(nos)
        posicoes.append((nome, np.mean(xs), xs))
    raiz = (total - 1) / 2

    def polar(x, r):
        t = np.pi / 2 - 2 * np.pi * x / total
        return r * np.cos(t), r * np.sin(t)

    for nome, meio, xs in posicoes:
        vertical.plot([raiz, meio], [2, 1], color=CINZA, lw=1.2, zorder=1)
        a = polar(meio, 1)
        radial.plot([0, a[0]], [0, a[1]], color=CINZA, lw=1.2, zorder=1)
        for x in xs:
            vertical.plot([meio, x], [1, 0], color=CINZA, lw=0.6, zorder=1)
            b = polar(x, 2)
            radial.plot([a[0], b[0]], [a[1], b[1]], color=CINZA, lw=0.6, zorder=1)
            vertical.scatter(x, 0, s=9, color=AZUL, zorder=2)
            radial.scatter(*b, s=9, color=AZUL, zorder=2)
        vertical.scatter(meio, 1, s=60, color=LARANJA, zorder=2)
        radial.scatter(*a, s=60, color=LARANJA, zorder=2)
    vertical.scatter(raiz, 2, s=110, color="#333", zorder=3)
    radial.scatter(0, 0, s=110, color="#333", zorder=3)
    for y, texto in ((2, "região"), (1, "microrregião"), (0, "município")):
        vertical.text(-4, y, texto, ha="right", va="center", color=APOIO)
    vertical.set_title("De cima para baixo: altura = profundidade")
    radial.set_title("Radial: distância do centro = profundidade")
    radial.set_aspect("equal")
    vertical.set_axis_off()
    radial.set_axis_off()
    salvar(fig, "arvore-dois-layouts")


def caminho():
    """Caminho mais curto de Varginha a Pouso Alegre, com os vizinhos de cada parada."""
    rota = nx.shortest_path(rede, "Varginha", "Pouso Alegre")
    perto = set(rota)
    for no in rota:
        perto |= set(rede[no])
    g = nx.Graph()
    g.add_nodes_from(sorted(perto))
    g.add_edges_from(sorted(rede.subgraph(perto).edges))
    pos = nx.kamada_kawai_layout(g)
    fig, ax = plt.subplots(figsize=(8.6, 6.4))
    desenhar(ax, g, pos, cor=CINZA, tamanho=70, aresta=CLARO, largura=1.4)
    nx.draw_networkx_edges(g, pos, ax=ax, edgelist=list(zip(rota, rota[1:])), edge_color=LARANJA, width=3.5)
    nx.draw_networkx_nodes(g, pos, ax=ax, nodelist=rota, node_color=LARANJA, node_size=170)
    for no in g:
        x, y = pos[no]
        ax.text(x, y + 0.045, no, ha="center", fontsize=12 if no in rota else 8.5,
                fontweight="bold" if no in rota else "normal", color="#222" if no in rota else APOIO)
    salvar(fig, "caminho")


def tres_sorteios():
    """A mesma rede e o mesmo algoritmo de forças, com três posições iniciais."""
    g = da_microrregiao("Alfenas")
    fig, eixos = plt.subplots(1, 3, figsize=(13, 4.3))
    for ax, semente in zip(eixos, (1, 4, 8)):
        pos = nx.spring_layout(g, seed=semente, iterations=200)
        cores = [LARANJA if no == "Alfenas" else AZUL for no in g]
        desenhar(ax, g, pos, cor=cores)
        rotular(ax, {no: pos[no] for no in ("Alfenas", "Fama", "Poço Fundo", "Divisa Nova")}, tamanho=11)
        ax.margins(0.16)
        ax.set_title(f"seed={semente}")
    salvar(fig, "tres-sorteios")


def densidade():
    """Redes simuladas com 60 nós e cada vez mais ligações: desenho e matriz."""
    n, por_no = 60, (1.5, 4, 12)
    fig, eixos = plt.subplots(2, 3, figsize=(12, 7.6))
    for coluna, d in zip(eixos.T, por_no):
        g = nx.random_labeled_tree(n, seed=25)    # começa conexa e ganha ligações
        sorteio = np.random.default_rng(25)
        while g.number_of_edges() < n * d:
            a, b = sorteio.integers(n, size=2)
            if a != b:
                g.add_edge(int(a), int(b))
        desenhar(coluna[0], g, nx.spring_layout(g, seed=25), tamanho=32, aresta="#8d949e", largura=0.7)
        quadro(coluna[1], g, sorted(g))
        rotulo = f"{d:g}".replace(".", ",")
        coluna[0].set_title(f"{int(n * d)} ligações ({rotulo} por nó)")
    salvar(fig, "densidade")


def rede_e_matriz():
    """Divisas da microrregião de Alfenas, em nó-aresta e em matriz."""
    g = da_microrregiao("Alfenas")
    ordem = list(g)
    fig, (a, b) = plt.subplots(1, 2, figsize=(13.5, 5.6), gridspec_kw={"wspace": 0.38})
    pos = nx.kamada_kawai_layout(g)
    desenhar(a, g, pos, tamanho=130)
    rotular(a, pos, 0.075, 11)
    a.margins(0.13)
    quadro(b, g, ordem)
    b.set_xticks(np.arange(len(ordem)) + 0.5, ordem, rotation=55, ha="left", rotation_mode="anchor", fontsize=11)
    b.xaxis.tick_top()
    b.set_yticks(np.arange(len(ordem)) + 0.5, ordem, fontsize=11)
    b.tick_params(length=0)
    salvar(fig, "rede-e-matriz")


def padroes():
    """Três estruturas simuladas, em nó-aresta e em matriz."""
    todos = nx.complete_graph(7)
    dois_lados = nx.complete_bipartite_graph(3, 4)
    quase = nx.complete_graph(7)
    quase.remove_edges_from([(0, 3), (1, 5), (2, 6), (0, 5), (4, 6)])
    casos = [("Clique", todos, nx.circular_layout(todos), VERDE),
             ("Biclique", dois_lados, nx.bipartite_layout(dois_lados, range(3)), LARANJA),
             ("Grupo denso, sem ser clique", quase, nx.circular_layout(quase), AZUL)]
    fig, eixos = plt.subplots(2, 3, figsize=(11, 6.6))
    for coluna, (titulo, g, pos, cor) in zip(eixos.T, casos):
        desenhar(coluna[0], g, pos, cor=cor, tamanho=150)
        coluna[0].set_aspect("equal")
        coluna[0].margins(0.15)
        coluna[0].set_title(titulo)
        quadro(coluna[1], g, list(g), {frozenset(e): cor for e in g.edges})
    salvar(fig, "padroes")


def mesma_arvore():
    """Uma árvore pequena em cinco idiomas. Os números das folhas são inventados."""
    arvore = [("A", [("a1", 4), ("a2", 2)]), ("B", [("b1", 3)]), ("C", [("c1", 1), ("c2", 3), ("c3", 2)])]
    cores = {"A": AZUL, "B": LARANJA, "C": VERDE}
    total = sum(v for _, f in arvore for _, v in f)
    fig, (no, lista, gelo, sol, mapa) = plt.subplots(1, 5, figsize=(16, 3.6))
    borda = dict(edgecolor="white", linewidth=2)

    no.scatter(2.5, 2, s=260, color="#444", zorder=2)
    x = 0
    for grupo, folhas in arvore:
        xs = list(range(x, x + len(folhas)))
        x += len(folhas)
        meio = np.mean(xs)
        no.plot([2.5, meio], [2, 1], color=CINZA, zorder=1)
        no.scatter(meio, 1, s=260, color=cores[grupo], zorder=2)
        no.text(meio, 1, grupo, ha="center", va="center", color="white", fontsize=11)
        for xi, (folha, _) in zip(xs, folhas):
            no.plot([meio, xi], [1, 0], color=CINZA, zorder=1)
            no.scatter(xi, 0, s=260, color=cores[grupo], alpha=1, zorder=2)
            no.text(xi, 0, folha, ha="center", va="center", color="white", fontsize=9)
    no.margins(0.12)
    no.set_title("Nó-aresta")

    y = 0
    lista.text(0, y, "raiz", fontsize=13)
    for grupo, folhas in arvore:
        y -= 1
        lista.text(0.18, y, grupo, color=cores[grupo], fontsize=13, fontweight="bold")
        for folha, _ in folhas:
            y -= 1
            lista.text(0.36, y, folha, color=cores[grupo], fontsize=13)
    lista.set(xlim=(-0.2, 0.9), ylim=(y - 0.5, 1))
    lista.set_title("Lista recuada")

    gelo.add_patch(Rectangle((0, 2), total, 1, facecolor="#444", **borda))
    sol.add_patch(Wedge((0, 0), 1, 0, 360, facecolor="#444", **borda))
    x = 0
    for grupo, folhas in arvore:
        soma = sum(v for _, v in folhas)
        gelo.add_patch(Rectangle((x, 1), soma, 1, facecolor=cores[grupo], **borda))
        gelo.text(x + soma / 2, 1.5, grupo, ha="center", va="center", color="white")
        sol.add_patch(Wedge((0, 0), 2, 90 - 360 * (x + soma) / total, 90 - 360 * x / total,
                            width=1, facecolor=cores[grupo], **borda))
        t = np.radians(90 - 360 * (x + soma / 2) / total)
        sol.text(1.5 * np.cos(t), 1.5 * np.sin(t), grupo, ha="center", va="center", color="white")
        topo = 0
        mapa.add_patch(Rectangle((x, 0), soma, 3, facecolor=cores[grupo], edgecolor="white", linewidth=4))
        for folha, v in folhas:
            gelo.add_patch(Rectangle((x, 0), v, 1, facecolor=cores[grupo], alpha=0.75, **borda))
            gelo.text(x + v / 2, 0.5, folha, ha="center", va="center", color="white", fontsize=9)
            sol.add_patch(Wedge((0, 0), 3, 90 - 360 * (x + v) / total, 90 - 360 * x / total,
                                width=1, facecolor=cores[grupo], alpha=0.75, **borda))
            t = np.radians(90 - 360 * (x + v / 2) / total)
            sol.text(2.5 * np.cos(t), 2.5 * np.sin(t), folha, ha="center", va="center", color="white", fontsize=9)
            altura = 3 * v / soma
            esquerda = x + v - sum(w for _, w in folhas[:[f for f, _ in folhas].index(folha) + 1])
            mapa.add_patch(Rectangle((esquerda, topo), soma, altura, facecolor="none",
                                     edgecolor="white", linewidth=1.5))
            mapa.text(esquerda + soma / 2, topo + altura / 2, folha, ha="center", va="center",
                      color="white", fontsize=11)
            topo += altura
            x += v
    gelo.set(xlim=(0, total), ylim=(-0.05, 3.05))
    gelo.set_title("Icicle")
    sol.set(xlim=(-3.05, 3.05), ylim=(-3.05, 3.05), aspect="equal")
    sol.set_title("Sunburst")
    mapa.set(xlim=(0, total), ylim=(0, 3))
    mapa.set_title("Treemap")
    for ax in (no, lista, gelo, sol, mapa):
        ax.set_axis_off()
    salvar(fig, "mesma-arvore")


def rede_composta():
    """Divisas (conexão) dentro de microrregiões (contenção)."""
    nomes = ["Alfenas", "Varginha", "São Lourenço"]
    centros = {"Alfenas": (-1.45, 0.5), "Varginha": (1.45, 0.7), "São Lourenço": (0.2, -2.15)}
    fig, ax = plt.subplots(figsize=(7.4, 6.6))
    pos = {}
    for nome, cor in zip(nomes, (AZUL, LARANJA, VERDE)):
        g = da_microrregiao(nome)
        cx, cy = centros[nome]
        for no, (x, y) in nx.kamada_kawai_layout(g).items():
            pos[no] = (cx + 0.95 * x, cy + 0.95 * y)
        ax.add_patch(plt.Circle((cx, cy), 1.16, facecolor=cor, alpha=0.13, linewidth=0))
        ax.add_patch(plt.Circle((cx, cy), 1.16, fill=False, edgecolor=cor, linewidth=1.8))
        abaixo = nome == "São Lourenço"    # em cima passam as linhas tracejadas
        ax.text(cx, cy + (-1.42 if abaixo else 1.22), nome, ha="center", color=cor, fontweight="bold", fontsize=14)
    g = rede.subgraph(pos)
    dentro = [e for e in g.edges if micro[e[0]] == micro[e[1]]]
    entre = [e for e in g.edges if micro[e[0]] != micro[e[1]]]
    nx.draw_networkx_edges(g, pos, ax=ax, edgelist=entre, edge_color="#444", width=1.1, style="dashed")
    nx.draw_networkx_edges(g, pos, ax=ax, edgelist=dentro, edge_color="#8d949e", width=1.2)
    nx.draw_networkx_nodes(g, pos, ax=ax, node_size=65, edgecolors="white",
                           node_color=[dict(zip(nomes, (AZUL, LARANJA, VERDE)))[micro[no]] for no in g])
    ax.set_aspect("equal")
    ax.set_axis_off()
    print("divisas entre as três microrregiões:", len(entre))
    salvar(fig, "rede-composta")


if __name__ == "__main__":
    arvore_dois_layouts()
    caminho()
    tres_sorteios()
    densidade()
    rede_e_matriz()
    padroes()
    mesma_arvore()
    rede_composta()
