"""Gera as figuras dos capítulos 1 e 2 do livro, em SVG, na pasta livro/figuras/.

Seção 1.1
1. anscombe.svg: os quatro conjuntos de Anscombe (1973), redesenhados.
2. duas-cidades.svg: café em Areado e em Monsenhor Paulo, com médias e desvios
   quase iguais e histórias diferentes.
3. cafe-analise.svg: um painel por microrregião, gráfico para analisar.
4. cafe-comunicacao.svg: Passos e Poços de Caldas, gráfico para comunicar.
Seção 2.1
5. quatro-tipos.svg: tabela, rede, campo e geometria em volta de Varginha.
6. tres-ordens.svg: atributos sequencial, divergente e cíclico.
Seção 2.2
7. tres-tarefas.svg: a mesma tabela de café para três tarefas.
Seção 2.3
8. cinco-canais.svg: os mesmos cinco valores em cinco canais.
9. microrregioes-cor.svg: matiz e luminância para um atributo categórico.
10. municipios-cafe.svg: quatro atributos em quatro canais.
Seção 2.4
11. destaque.svg: procurar um ponto por cor, por forma e pelas duas.
12. gestalt.svg: a mesma grade de pontos, agrupada de quatro maneiras.
13. weber.svg: dez pontos a mais, em dois fundos.
14. retangulos.svg: largura e altura se fundem em área.

Os dados são dos arquivos da pasta dados/, que descreve as fontes. Os de
Anscombe estão no próprio script. São inventados a altitude do painel "Campo"
da figura 5 e os pontos das figuras 11 a 13.

Uso: python3 scripts/gerar_figuras_livro.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, CINZA = "#257de0", "#f47230", "#b5bac1"
TEXTO, APOIO, GRADE = "#333333", "#5f6670", "#e3e6ea"

plt.rcParams.update({
    "font.size": 12, "text.color": TEXTO, "axes.edgecolor": CINZA,
    "xtick.color": APOIO, "ytick.color": APOIO, "axes.labelcolor": APOIO,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 12.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.axisbelow": True, "svg.hashsalt": "livro-1-1",
})

X123 = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = {
    "I": (X123, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II": (X123, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (X123, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV": ([8] * 7 + [19] + [8] * 3,
           [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}

cafe = pd.read_csv(RAIZ / "dados" / "cafe_sul_de_minas_2000_2024.csv")
cafe["mil_t"] = cafe["quantidade_t"] / 1000


def salvar(fig, nome):
    destino = RAIZ / "livro" / "figuras" / f"{nome}.svg"
    destino.parent.mkdir(exist_ok=True)
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def anscombe():
    fig, eixos = plt.subplots(2, 2, figsize=(8.4, 6.4), sharex=True, sharey=True)
    for ax, (nome, (x, y)) in zip(eixos.flat, ANSCOMBE.items()):
        inclinacao, corte = np.polyfit(x, y, 1)
        reta = np.array([3, 20])
        ax.plot(reta, corte + inclinacao * reta, color=CINZA, linewidth=2)
        ax.plot(x, y, "o", color=AZUL, markersize=8, markeredgecolor="white", markeredgewidth=1)
        ax.set_title(f"Conjunto {nome}")
        ax.grid(color=GRADE, linewidth=1)
        ax.tick_params(length=0)
        ax.set(xlim=(3, 20), ylim=(2, 14), xticks=range(5, 21, 5), yticks=range(4, 14, 4))
    for ax in eixos[1]:
        ax.set_xlabel("x")
    for ax in eixos[:, 0]:
        ax.set_ylabel("y", rotation=0, labelpad=10)
    fig.tight_layout()
    salvar(fig, "anscombe")


def duas_cidades():
    fig, eixos = plt.subplots(1, 2, figsize=(8.4, 3.5), sharey=True)
    for ax, nome in zip(eixos, ["Areado", "Monsenhor Paulo"]):
        dados = cafe[cafe["municipio"] == nome]
        media = dados["mil_t"].mean()
        ax.axhline(media, color=APOIO, linewidth=1.5, dashes=(4, 3))
        ax.text(2024.3, 0.35, f"tracejado: média, {media:.1f}".replace(".", ","),
                color=APOIO, fontsize=10.5, ha="right")
        ax.plot(dados["ano"], dados["mil_t"], color=AZUL, linewidth=2, marker="o",
                markersize=5, markeredgecolor="white", markeredgewidth=0.8)
        ax.set_title(nome)
        ax.set(ylim=(0, 8.5), yticks=range(0, 9, 2), xticks=range(2000, 2025, 6))
        ax.grid(axis="y", color=GRADE, linewidth=1)
        ax.tick_params(length=0)
    eixos[0].set_ylabel("Café, mil toneladas")
    fig.tight_layout()
    salvar(fig, "duas-cidades")


def por_microrregiao():
    return cafe.pivot_table(index="ano", columns="microrregiao", values="mil_t", aggfunc="sum")


def analise():
    tabela = por_microrregiao()
    ordem = tabela.mean().sort_values(ascending=False).index
    fig, eixos = plt.subplots(2, 5, figsize=(9.6, 4.6), sharex=True, sharey=True)
    for ax, nome in zip(eixos.flat, ordem):
        ax.plot(tabela.index, tabela[nome], color=AZUL, linewidth=1.8)
        titulo = {"São Sebastião do Paraíso": "São Sebastião\ndo Paraíso",
                  "Santa Rita do Sapucaí": "Santa Rita\ndo Sapucaí"}.get(nome, nome)
        ax.set_title(titulo, fontsize=10.5)
        ax.set(ylim=(0, 300), yticks=range(0, 301, 100), xticks=[2000, 2012, 2024])
        ax.set_xlim(1999, 2027)
        ax.grid(color=GRADE, linewidth=1)
        ax.tick_params(length=0, labelsize=9.5)
    fig.supylabel("Café, mil toneladas", fontsize=11, color=APOIO)
    fig.tight_layout()
    salvar(fig, "cafe-analise")


def comunicacao():
    tabela = por_microrregiao()
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    for nome, cor in [("Poços de Caldas", CINZA), ("Passos", LARANJA)]:
        serie = tabela[nome]
        ax.plot(serie.index, serie, color=cor, linewidth=2.6)
        ax.plot(2024, serie[2024], "o", color=cor, markersize=8)
        ax.text(2024.6, serie[2024], f"{nome}\n{serie[2024]:.0f} mil t", va="center",
                fontweight="bold" if nome == "Passos" else "normal")
    ax.axvline(2018, color=APOIO, linewidth=1)
    ax.text(2017.7, 122, "Desde 2018, Passos produz\nmais em todos os anos", ha="right", va="top", fontsize=11.5)
    ax.set_title("Passos ultrapassou Poços de Caldas na produção de café",
                 fontsize=14.5, pad=28)
    ax.text(0, 1.04, "Mil toneladas por ano, por microrregião do IBGE", transform=ax.transAxes,
            color=APOIO, fontsize=11)
    ax.spines["left"].set_visible(False)
    ax.set(ylim=(0, 125), xlim=(1999.5, 2024.4), yticks=range(0, 81, 40), xticks=range(2000, 2025, 6))
    ax.grid(axis="y", color=GRADE, linewidth=1)
    ax.tick_params(length=0)
    salvar(fig, "cafe-comunicacao")


# ---------- Seção 2.1 ----------
indicadores = pd.read_csv(RAIZ / "dados" / "indicadores_sul_de_minas.csv")
vizinhanca = pd.read_csv(RAIZ / "dados" / "vizinhanca_sul_de_minas.csv")
cafe_2024 = cafe[(cafe["ano"] == 2024) & cafe["quantidade_t"].notna()]
VIZINHOS = ["Varginha", "Três Pontas", "Carmo da Cachoeira", "Três Corações",
            "Monsenhor Paulo", "Elói Mendes"]
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def poligonos():
    """Contorno externo de cada município da vizinhança."""
    malha = json.loads((RAIZ / "dados" / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))
    nomes = dict(zip(indicadores["cod_ibge"].astype(str), indicadores["municipio"]))
    formas = {}
    for feicao in malha["features"]:
        nome = nomes[str(feicao["properties"]["codarea"])]
        if nome in VIZINHOS:
            partes = feicao["geometry"]["coordinates"]
            if feicao["geometry"]["type"] == "MultiPolygon":
                partes = max(partes, key=lambda p: len(p[0]))
            formas[nome] = np.array(partes[0])
    return formas


def quatro_tipos():
    fig, eixos = plt.subplots(2, 2, figsize=(8.4, 7.4))
    (tabela, rede), (campo, geometria) = eixos
    for ax, titulo in zip(eixos.flat, ["Tabela", "Rede", "Campo", "Geometria"]):
        ax.set_title(titulo, fontsize=13.5, pad=10)
        ax.set_xticks([])
        ax.set_yticks([])
        for lado in ax.spines.values():
            lado.set_visible(False)

    # Tabela: produção de 2024
    linhas = cafe_2024.set_index("municipio").loc[VIZINHOS]
    tabela.set(xlim=(0, 1), ylim=(-0.5, 7))
    for x, texto, ha in [(0, "Município", "left"), (0.75, "Área (ha)", "right"), (1, "Café (t)", "right")]:
        tabela.text(x, 6.35, texto, ha=ha, va="center", color=APOIO, fontsize=10.5)
    for i, (nome, linha) in enumerate(linhas.iterrows()):
        y = 5.35 - i
        tabela.axhline(y + 0.5, color=GRADE, linewidth=1)
        tabela.text(0, y, nome, va="center", fontsize=11)
        for x, valor in [(0.75, linha["area_colhida_ha"]), (1, linha["quantidade_t"])]:
            tabela.text(x, y, f"{valor:,.0f}".replace(",", "."), ha="right", va="center", fontsize=11)

    # Rede: quem faz divisa com quem. Geometria: os mesmos municípios.
    formas = poligonos()
    centro = {n: (p.min(axis=0) + p.max(axis=0)) / 2 for n, p in formas.items()}
    for _, par in vizinhanca.iterrows():
        a, b = par["municipio_a"], par["municipio_b"]
        if a in centro and b in centro:
            rede.plot(*zip(centro[a], centro[b]), color=CINZA, linewidth=2, zorder=1)
    for nome, (x, y) in centro.items():
        cor = LARANJA if nome == "Varginha" else AZUL
        rede.plot(x, y, "o", color=cor, markersize=13, markeredgecolor="white", markeredgewidth=1.5, zorder=2)
        abaixo = nome in ("Monsenhor Paulo", "Três Corações", "Elói Mendes")
        rede.annotate(nome, (x, y), xytext=(0, -12 if abaixo else 11), textcoords="offset points",
                      ha="center", va="top" if abaixo else "bottom", fontsize=10.5, zorder=3,
                      bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5, "alpha": 0.85})
        geometria.add_patch(Polygon(formas[nome], facecolor="#f9c3a5" if nome == "Varginha" else "#cfe2f8",
                                    edgecolor="white", linewidth=1.5))
        rotulo = {"Carmo da Cachoeira": "Carmo da\nCachoeira", "Monsenhor Paulo": "Monsenhor\nPaulo",
                  "Três Corações": "Três\nCorações", "Elói Mendes": "Elói\nMendes"}.get(nome, nome)
        geometria.text(x, y, rotulo, ha="center", va="center", fontsize=9.5)
    todos = np.vstack(list(formas.values()))
    (x0, y0), (x1, y1) = todos.min(axis=0), todos.max(axis=0)
    rede.set(xlim=(x0 - 0.05, x1 + 0.02), ylim=(y0 - 0.02, y1 + 0.02), aspect=1 / np.cos(np.radians(21.5)))
    geometria.set(xlim=(x0, x1), ylim=(y0, y1), aspect=1 / np.cos(np.radians(21.5)))

    # Campo: altitude inventada, medida numa grade
    gx, gy = np.meshgrid(np.arange(7), np.arange(6))
    altitude = 850 + 190 * np.exp(-((gx - 4.4) ** 2 + (gy - 3.4) ** 2) / 5) + 70 * np.exp(-((gx - 0.6) ** 2 + (gy - 1) ** 2) / 3)
    altitude = np.round(altitude, -1)
    campo.imshow(altitude, cmap="Blues", vmin=800, vmax=1150, origin="lower", aspect="auto")
    for x, y, valor in zip(gx.flat, gy.flat, altitude.flat):
        campo.text(x, y, f"{valor:.0f}", ha="center", va="center", fontsize=9.5)
    fig.tight_layout(h_pad=2.5, w_pad=3)
    salvar(fig, "quatro-tipos")


def tres_ordens():
    fig = plt.figure(figsize=(9.6, 3.7))
    seq = fig.add_axes([0.145, 0.05, 0.17, 0.72])
    div = fig.add_axes([0.475, 0.05, 0.21, 0.72])
    cic = fig.add_axes([0.74, 0.06, 0.24, 0.66], projection="polar")
    nomes = ["Varginha", "Três Corações", "Três Pontas", "Elói Mendes", "Monsenhor Paulo"]
    pop = indicadores.set_index("municipio").loc[nomes[::-1], "populacao_2022"] / 1000
    seq.barh(pop.index, pop, color=AZUL, height=0.6)
    for i, v in enumerate(pop):
        seq.text(v + 3, i, f"{v:.0f}", va="center", fontsize=10.5)
    seq.set_xlim(0, 165)

    nomes = ["Extrema", "Pouso Alegre", "Varginha", "Carmo da Cachoeira", "Liberdade", "Cabo Verde"]
    cresc = indicadores.set_index("municipio").loc[nomes[::-1], "cresc_pop_2010_2022_pct_aa"]
    div.barh(cresc.index, cresc, color=[AZUL if v > 0 else LARANJA for v in cresc], height=0.6)
    div.axvline(0, color=APOIO, linewidth=1.2)
    for i, v in enumerate(cresc):
        texto = f"{v + 1e-9:+.1f}".replace(".", ",").replace("-", "−")
        div.text(v + (0.15 if v > 0 else -0.15), i, texto, va="center", ha="left" if v > 0 else "right", fontsize=10.5)
    div.set_xlim(-3.6, 7.2)
    for ax in (seq, div):
        ax.spines[["left", "bottom"]].set_visible(False)
        ax.set_xticks([])
        ax.tick_params(length=0, labelsize=10.5, labelcolor=TEXTO)

    emprego = pd.read_csv(RAIZ / "dados" / "emprego_formal_sul_de_minas_2020_2026.csv")
    carmo = emprego[(emprego["municipio"] == "Carmo da Cachoeira") & emprego["ano"].between(2021, 2025)]
    media = carmo.groupby("mes")["admissoes"].mean()
    angulos = np.arange(12) * 2 * np.pi / 12
    cic.bar(angulos, media, width=0.42, color=[LARANJA if m in (5, 6) else AZUL for m in media.index])
    cic.set_theta_zero_location("N")
    cic.set_theta_direction(-1)
    cic.set_xticks(angulos, MESES, fontsize=10, color=TEXTO)
    cic.set_yticks([])
    cic.set_ylim(0, 290)
    cic.spines["polar"].set_color(GRADE)
    cic.grid(color=GRADE)
    cic.tick_params(pad=1)
    for ax, titulo, apoio in [(seq, "Sequencial", "População em 2022, mil"),
                              (div, "Divergente", "Crescimento por ano, 2010 a 2022, %"),
                              (cic, "Cíclico", "Admissões por mês, C. da Cachoeira")]:
        x = {seq: 0.02, div: 0.36, cic: 0.735}[ax]
        fig.text(x, 0.93, titulo, fontsize=12.5, fontweight="bold")
        fig.text(x, 0.86, apoio, fontsize=10, color=APOIO)
    salvar(fig, "tres-ordens")


# ---------- Seção 2.2 ----------
def tres_tarefas():
    fig = plt.figure(figsize=(8.8, 7))
    partes = fig.add_gridspec(2, 2, height_ratios=[1, 1.25], width_ratios=[1, 1.15])
    a, b, c = fig.add_subplot(partes[0, :]), fig.add_subplot(partes[1, 0]), fig.add_subplot(partes[1, 1])
    total = cafe.groupby("ano")["mil_t"].sum()
    a.plot(total.index, total, color=AZUL, linewidth=2)
    a.set(ylim=(0, 1000), yticks=range(0, 1001, 250), xticks=range(2000, 2025, 4))
    a.set_title("Resumir a tendência\n", fontsize=12)
    a.text(0, 1.03, "Sul de Minas, mil t por ano", transform=a.transAxes, fontsize=10, color=APOIO)
    a.grid(axis="y", color=GRADE)

    valores = cafe_2024.set_index("municipio").loc[VIZINHOS, "mil_t"].sort_values()
    b.barh(valores.index, valores, height=0.62, color=[LARANJA if n == "Varginha" else AZUL for n in valores.index])
    for i, v in enumerate(valores):
        b.text(v + 0.5, i, f"{v:.0f}", va="center", fontsize=10.5)
    b.set_title("Comparar valores\n", fontsize=12)
    b.text(0, 1.03, "Varginha e vizinhos, 2024, mil t", transform=b.transAxes, fontsize=10, color=APOIO)
    b.set(xlim=(0, 29), xticks=[])
    b.spines[["left", "bottom"]].set_visible(False)

    c.plot(cafe_2024["area_colhida_ha"] / 1000, cafe_2024["mil_t"], "o", color=AZUL, alpha=0.45,
           markersize=6, markeredgewidth=0)
    for nome, dx, dy, ha in [("Coqueiral", 8, -4, "left"), ("Ibiraci", -8, 0, "right")]:
        linha = cafe_2024[cafe_2024["municipio"] == nome].iloc[0]
        x, y = linha["area_colhida_ha"] / 1000, linha["mil_t"]
        c.plot(x, y, "o", color=LARANJA, markersize=8, markeredgecolor="white")
        c.annotate(nome, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va="center",
                   fontsize=10.5, fontweight="bold")
    c.set(xlim=(0, 20.5), ylim=(0, 34), xticks=range(0, 21, 5), yticks=range(0, 31, 10))
    c.set_title("Localizar o que foge do padrão\n", fontsize=12)
    c.text(0, 1.03, "Mil t (vertical) por mil ha (horizontal), 2024", transform=c.transAxes, fontsize=10, color=APOIO)
    c.grid(color=GRADE)
    for ax in (a, b, c):
        ax.tick_params(length=0, labelsize=10.5)
    b.tick_params(labelcolor=TEXTO)
    fig.tight_layout(w_pad=2, h_pad=2)
    salvar(fig, "tres-tarefas")


# ---------- Seção 2.3 ----------
def cinco_canais():
    valores = {"A": 50, "B": 68, "C": 92, "D": 125, "E": 80}
    fig, eixos = plt.subplots(5, 1, figsize=(8.4, 7.4), gridspec_kw={"height_ratios": [1.5, 1.5, 1.35, 1.35, 1]})
    nomes = ["Posição na\nmesma escala", "Comprimento\nsem alinhamento", "Ângulo", "Área", "Luminância"]
    for ax, nome in zip(eixos, nomes):
        ax.set(xlim=(-2.0, 4.5), ylim=(0, 1), xticks=[], yticks=[])
        for lado in ax.spines.values():
            lado.set_visible(False)
        ax.text(-1.95, 0.5, nome, va="center", fontsize=12, fontweight="bold")
    maximo = 125
    posicao, comprimento, angulo, area, luz = eixos
    for y in (0.05, 0.5, 0.95):
        posicao.plot([-0.4, 4.4], [y, y], color=GRADE, linewidth=1, zorder=0)
    fig.canvas.draw()
    for i, (letra, v) in enumerate(valores.items()):
        posicao.plot(i, 0.05 + 0.9 * v / maximo, "o", color=AZUL, markersize=11, clip_on=False)
        base = [0.30, 0.02, 0.16, 0.0, 0.33][i]
        comprimento.add_patch(Rectangle((i - 0.09, base), 0.18, 0.88 * v / maximo * 0.98, color=AZUL))
        # Em eixos sem proporção fixa, círculos e ângulos são desenhados em pontos
        t = np.radians(np.linspace(0, 150 * v / maximo, 40))
        raio_x = 0.36
        caixa = angulo.get_window_extent()
        raio_y = raio_x * (caixa.width / 6.5) / caixa.height
        pontos = [(i - 0.05, 0.12)] + [(i - 0.05 + raio_x * np.cos(k), 0.12 + raio_y * np.sin(k)) for k in t]
        angulo.add_patch(Polygon(pontos, facecolor=AZUL))
        area.plot(i, 0.5, "o", color=AZUL, markersize=44 * np.sqrt(v / maximo), markeredgewidth=0)
        claro = np.array([0.93, 0.96, 1.0])
        escuro = np.array([0.03, 0.20, 0.42])
        cor = claro + (escuro - claro) * (v - 35) / (maximo - 35)
        luz.add_patch(Rectangle((i - 0.32, 0.1), 0.64, 0.8, color=cor))
        luz.text(i, -0.28, letra, ha="center", va="center", fontsize=13, fontweight="bold")
    fig.subplots_adjust(hspace=0.35)
    salvar(fig, "cinco-canais")


CORES = {"Varginha": "#257de0", "São Sebastião do Paraíso": "#f47230", "Alfenas": "#1f9e77", "Passos": "#b14fc5"}


def microrregioes_cor():
    ordem = ["Varginha", "São Sebastião do Paraíso", "Alfenas", "Passos"]
    rampa = ["#0b3c74", "#3f7fc4", "#92bbe6", "#d3e4f6"]
    total = cafe_2024.groupby("microrregiao")["mil_t"].sum()
    alfabetica = sorted(ordem)
    fig, eixos = plt.subplots(1, 2, figsize=(9.2, 3.2), sharey=True)
    for ax, titulo, cores in [(eixos[0], "Do claro ao escuro: sugere uma ordem", dict(zip(["Passos", "Varginha", "Alfenas", "São Sebastião do Paraíso"], rampa))),
                              (eixos[1], "Um matiz para cada: só diferencia", CORES)]:
        ax.barh(alfabetica[::-1], [total[n] for n in alfabetica[::-1]], height=0.62,
                color=[cores[n] for n in alfabetica[::-1]])
        ax.set_title(titulo, fontsize=12)
        ax.set(xlim=(0, 200), xticks=[0, 100, 200])
        ax.grid(axis="x", color=GRADE)
        ax.spines["left"].set_visible(False)
        ax.tick_params(length=0, labelsize=10.5)
        ax.tick_params(axis="y", labelcolor=TEXTO)
        ax.set_xlabel("Café em 2024, mil toneladas", fontsize=10.5)
    fig.tight_layout(w_pad=2)
    salvar(fig, "microrregioes-cor")


def municipios_cafe():
    fig, ax = plt.subplots(figsize=(8.4, 5))
    dados = cafe_2024[cafe_2024["microrregiao"].isin(CORES)].sort_values("valor_producao_mil_reais", ascending=False)
    for nome, cor in CORES.items():
        g = dados[dados["microrregiao"] == nome]
        ax.scatter(g["area_colhida_ha"] / 1000, g["rendimento_kg_ha"], s=g["valor_producao_mil_reais"] / 1000 * 0.75,
                   color=cor, alpha=0.7, edgecolor="white", linewidth=0.8, label=nome)
    for nome, dx, dy, ha in [("Ibiraci", 0, 16, "center"), ("Campos Gerais", 0, 16, "center"), ("Três Pontas", 0, -20, "center"),
                             ("Coqueiral", 0, -17, "center"), ("Alpinópolis", 12, 4, "left"), ("Varginha", -11, 0, "right")]:
        linha = dados[dados["municipio"] == nome].iloc[0]
        ax.annotate(nome, (linha["area_colhida_ha"] / 1000, linha["rendimento_kg_ha"]), xytext=(dx, dy),
                    textcoords="offset points", ha=ha, va="center", fontsize=10.5)
    ax.set(xlim=(-0.5, 21), ylim=(750, 2250), xticks=range(0, 21, 5), yticks=range(1000, 2201, 400))
    ax.set_yticklabels([f"{v:,}".replace(",", ".") for v in range(1000, 2201, 400)])
    ax.set_xlabel("Área colhida, mil hectares")
    ax.set_title("Rendimento, em kg por hectare", fontsize=11.5, fontweight="normal", color=APOIO, pad=34)
    ax.grid(color=GRADE)
    ax.tick_params(length=0)
    legenda = ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), ncol=4, frameon=False, fontsize=10.5,
                        handletextpad=0.1, columnspacing=1.2)
    for marca in legenda.legend_handles:
        marca.set_sizes([70])
    salvar(fig, "municipios-cafe")


# ---------- Seção 2.4 ----------
def quadros(n, largura=9.2, altura=3.3):
    fig, eixos = plt.subplots(1, n, figsize=(largura, altura))
    for ax in eixos:
        ax.set(xticks=[], yticks=[], aspect="equal")
        for lado in ax.spines.values():
            lado.set(visible=True, color=GRADE)
    return fig, eixos


def destaque():
    sorteio = np.random.default_rng(4)
    fig, eixos = quadros(3)
    for ax, titulo in zip(eixos, ["Só a cor muda", "Só a forma muda", "Cor e forma misturadas"]):
        ax.set_title(titulo, fontsize=12)
        grade = [(x, y) for x in range(8) for y in range(7)]
        pontos = np.array([grade[i] for i in sorteio.permutation(len(grade))[:46]], dtype=float)
        pontos += sorteio.uniform(-0.24, 0.24, pontos.shape)
        for i, (x, y) in enumerate(pontos):
            if i == 0:
                forma, cor = "o", LARANJA
            elif "Só a cor" in titulo:
                forma, cor = "o", AZUL
            elif "Só a forma" in titulo:
                forma, cor = "s", LARANJA
            else:
                forma, cor = ("s", LARANJA) if i % 2 else ("o", AZUL)
            ax.plot(x, y, forma, color=cor, markersize=8.5, markeredgewidth=0)
        ax.set(xlim=(-0.7, 7.7), ylim=(-0.7, 6.7))
    fig.tight_layout()
    salvar(fig, "destaque")


def gestalt():
    fig, eixos = quadros(4, 9.6, 2.9)
    for ax, titulo in zip(eixos, ["Proximidade", "Semelhança", "Conexão", "Região comum"]):
        ax.set_title(titulo, fontsize=12)
        ax.set(xlim=(-0.8, 5.8), ylim=(-0.8, 5.8))
        for x in range(6):
            for y in range(6):
                px, cor = float(x), AZUL
                if titulo == "Proximidade":
                    px = x + (0.28 if x % 2 == 0 else -0.28)
                elif titulo == "Semelhança" and y % 2:
                    cor = LARANJA
                ax.plot(px, y, "o", color=cor, markersize=8, markeredgewidth=0, zorder=3)
        if titulo == "Conexão":
            for y in range(6):
                for x in (0, 3):
                    ax.plot([x, x + 2], [y, y], color=AZUL, linewidth=2)
        if titulo == "Região comum":
            for x, y, largura, altura in [(-0.4, 2.6, 2.8, 2.8), (2.6, -0.4, 2.8, 2.8)]:
                ax.add_patch(FancyBboxPatch((x, y), largura, altura, boxstyle="round,pad=0,rounding_size=0.4",
                                            facecolor="#e4e8ee", edgecolor=CINZA, linewidth=1.2, zorder=1))
    fig.tight_layout()
    salvar(fig, "gestalt")


def weber():
    sorteio = np.random.default_rng(7)
    fig, eixos = quadros(4, 9.6, 2.9)
    grade = [(x, y) for x in range(13) for y in range(13)]
    for ax, n, nome in zip(eixos, [10, 20, 110, 120], "ABCD"):
        pontos = np.array([grade[i] for i in sorteio.permutation(len(grade))[:n]], dtype=float)
        pontos += sorteio.uniform(-0.2, 0.2, pontos.shape)
        ax.plot(pontos[:, 0], pontos[:, 1], "o", color=AZUL, markersize=4.6, markeredgewidth=0)
        ax.set(xlim=(-0.8, 12.8), ylim=(-0.8, 12.8))
        ax.set_title(nome, fontsize=13)
    fig.tight_layout()
    salvar(fig, "weber")


def retangulos():
    nomes = ["Três Pontas", "Coqueiral", "Alfenas", "Alpinópolis", "Boa Esperança"]
    linhas = cafe_2024.set_index("municipio").loc[nomes]
    fig, ax = plt.subplots(figsize=(8.8, 2.9))
    x = 0
    for nome, l in linhas.iterrows():
        largura, altura = l["area_colhida_ha"] / 1000, l["rendimento_kg_ha"] / 260
        ax.add_patch(Rectangle((x, 0), largura, altura, color=AZUL))
        ax.text(x + largura / 2, -0.5, nome, ha="center", va="top", fontsize=11)
        x += largura + 4
    ax.set(xlim=(-1, x - 3), ylim=(-2, 8.6), aspect="equal")
    ax.axis("off")
    salvar(fig, "retangulos")


# Os scripts dos capítulos seguintes (gerar_figuras_livro_cap3.py em diante)
# importam daqui as cores, os dados e a função salvar().
if __name__ == "__main__":
    for figura in (anscombe, duas_cidades, analise, comunicacao, quatro_tipos, tres_ordens, tres_tarefas,
                   cinco_canais, microrregioes_cor, municipios_cafe, destaque, gestalt, weber, retangulos):
        figura()
