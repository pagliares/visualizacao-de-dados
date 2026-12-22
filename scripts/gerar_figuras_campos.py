"""Gera as figuras próprias da aula 21 (campos espaciais).

As ideias são do cap. 8 (§8.4 a 8.6) de T. Munzner, *Visualization Analysis and
Design*. O relevo e os escoamentos são inventados, calculados por fórmulas: nenhuma
figura do livro foi copiada.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_campos.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, TEXTO = "#257de0", "#f47230", "#333333"
plt.rcParams.update({"font.size": 12, "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "axes.edgecolor": "#999999", "svg.hashsalt": "campos"})


def salvar(fig, nome, **opcoes):
    destino = RAIZ / "aulas/aula-21/figuras" / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None}, **opcoes)
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def titulo(ax, texto):
    ax.set_title(texto, loc="left", fontsize=13, weight="bold")


def relevo(x, y):
    """Altitude inventada (m) numa área de 6 km por 4 km: um morro íngreme e um suave."""
    return (820 + 330 * np.exp(-((x - 1.7) ** 2 + (y - 2.1) ** 2) / 0.5)
            + 212 * np.exp(-((x - 4.2) ** 2 / 1.9 + (y - 1.9) ** 2 / 1.1)))


X, Y = np.meshgrid(np.linspace(0, 6, 241), np.linspace(0, 4, 161))
Z = relevo(X, Y)
NIVEIS = np.arange(850, 1151, 50)


def tres_jeitos():
    fig, eixos = plt.subplots(1, 3, figsize=(13, 3.5), layout="constrained")
    a, b, c = eixos
    a.imshow(Z, extent=(0, 6, 0, 4), origin="lower", cmap="YlOrBr", interpolation="nearest")
    linhas = b.contour(X, Y, Z, NIVEIS, colors=AZUL, linewidths=1.3)
    b.clabel(linhas, NIVEIS[::2], fontsize=9)
    faixas = c.contourf(X, Y, Z, np.arange(800, 1201, 50), cmap="YlOrBr")
    c.contour(X, Y, Z, NIVEIS, colors="white", linewidths=0.8)
    for ax, t in zip(eixos, ("Mapa de calor", "Isolinhas", "Isolinhas com faixas de cor")):
        titulo(ax, t)
        ax.set(aspect="equal", xticks=[], yticks=[])
    fig.colorbar(faixas, ax=eixos, label="Altitude (m)", shrink=0.9)
    salvar(fig, "tres-jeitos")


def perfil():
    corte = 2.0
    fig, (a, b) = plt.subplots(2, 1, figsize=(6.2, 6.6), layout="constrained", sharex=True,
                               height_ratios=[1.7, 1])
    linhas = a.contour(X, Y, Z, NIVEIS, colors=AZUL, linewidths=1.3)
    a.clabel(linhas, NIVEIS[::2], fontsize=9)
    a.plot([0.1, 5.9], [corte, corte], color=LARANJA, lw=2, ls="--")
    for x, letra in ((0.1, "A"), (5.9, "B")):
        a.text(x, corte + 0.12, letra, color="#b84a10", weight="bold", ha="center", fontsize=14)
    a.set(aspect="equal", yticks=[], ylim=(0.2, 3.8))
    titulo(a, "Visto de cima")
    x = np.linspace(0.1, 5.9, 300)
    b.fill_between(x, 800, relevo(x, corte), color="#f9d3bd")
    b.plot(x, relevo(x, corte), color=LARANJA, lw=2)
    b.set(xlabel="Distância (km)", ylabel="Altitude (m)", ylim=(800, 1200))
    b.spines[["top", "right"]].set_visible(False)
    titulo(b, "De lado, no corte de A a B")
    salvar(fig, "perfil")


def pontos_criticos():
    y, x = np.mgrid[-1:1:60j, -1:1:60j]
    tipos = {"Sela": (x, -y), "Fonte": (x, y), "Fonte com giro": (x - 2 * y, y + 2 * x),
             "Sumidouro": (-x, -y), "Sumidouro com giro": (-x - 2 * y, -y + 2 * x)}
    fig, eixos = plt.subplots(1, 5, figsize=(13, 3), layout="constrained")
    for ax, (nome, (u, v)) in zip(eixos, tipos.items()):
        ax.streamplot(x[0], y[:, 0], u, v, color=AZUL, density=0.6, linewidth=1.3, arrowsize=1.3)
        ax.plot(0, 0, "o", color=LARANJA, ms=9, zorder=5)
        ax.set(aspect="equal", xticks=[], yticks=[], xlim=(-1, 1), ylim=(-1, 1))
        titulo(ax, nome)
    salvar(fig, "pontos-criticos")


def escoamento(x, y):
    """Uma sela em (0, 0) e dois sumidouros com giro em (-1, 0) e (1, 0)."""
    return y, x - x ** 3 - 0.35 * y


def textura(n=(300, 420), passos=26):
    """Line Integral Convolution: borra um ruído ao longo do escoamento."""
    ruido = np.random.default_rng(7).random(n)
    yy, xx = np.mgrid[0:n[0], 0:n[1]].astype(float)
    soma = ruido.copy()
    for sentido in (1, -1):
        i, j = yy.copy(), xx.copy()
        for _ in range(passos):
            u, v = escoamento(-2.1 + 4.2 * j / (n[1] - 1), -1.5 + 3 * i / (n[0] - 1))
            modulo = np.hypot(u, v) + 1e-9
            i = np.clip(i + sentido * v / modulo, 0, n[0] - 1)
            j = np.clip(j + sentido * u / modulo, 0, n[1] - 1)
            soma += ruido[i.round().astype(int), j.round().astype(int)]
    return soma


def quatro_familias():
    x, y = np.linspace(-2.1, 2.1, 80), np.linspace(-1.5, 1.5, 60)
    u, v = escoamento(*np.meshgrid(x, y))
    fig, eixos = plt.subplots(2, 2, figsize=(10.4, 7.6), layout="constrained")
    (a, b), (c, d) = eixos
    gx, gy = np.meshgrid(np.linspace(-1.95, 1.95, 15), np.linspace(-1.35, 1.35, 11))
    a.quiver(gx, gy, *escoamento(gx, gy), color=AZUL, width=0.005, scale=42)
    sementes = [(-1.8, 1.2), (-0.6, 1.2), (0.6, -1.2), (1.8, -1.2), (0.2, 0.3), (-0.2, -0.3)]
    b.streamplot(x, y, u, v, start_points=sementes, color=AZUL, linewidth=1.5, density=4,
                 arrowsize=1.4, broken_streamlines=False)
    b.plot(*zip(*sementes), "o", color=TEXTO, ms=5, zorder=5)
    lic = textura()
    c.imshow(lic, extent=(-2.1, 2.1, -1.5, 1.5), origin="lower", cmap="Blues",
             vmin=np.quantile(lic, 0.02), vmax=np.quantile(lic, 0.98))
    d.streamplot(x, y, u, v, color="#cdd3da", linewidth=1, density=0.7, arrowsize=1)
    for px, nome, marca in ((-1, "sumidouro", "o"), (0, "sela", "X"), (1, "sumidouro", "o")):
        d.plot(px, 0, marca, color=LARANJA, ms=13, zorder=5)
        d.annotate(nome, (px, 0), xytext=(0, 12), textcoords="offset points", ha="center",
                   weight="bold", bbox=dict(fc="white", ec="none", pad=1.5, alpha=0.9))
    for ax, t in ((a, "1. Glifos: uma seta por lugar"), (b, "2. Geometria: poucas sementes"),
                  (c, "3. Textura: sementes por toda parte"), (d, "4. Feições: o que foi detectado")):
        ax.set(aspect="equal", xticks=[], yticks=[], xlim=(-2.1, 2.1), ylim=(-1.5, 1.5))
        titulo(ax, t)
    salvar(fig, "quatro-familias")


def elipsoides():
    t, f = np.meshgrid(np.linspace(0, 2 * np.pi, 41), np.linspace(0, np.pi, 21))
    formas = {"Esfera": (0.8, 0.8, 0.8), "Disco": (0.9, 0.9, 0.25), "Charuto": (1, 0.28, 0.28)}
    fig, eixos = plt.subplots(1, 3, figsize=(8.4, 2.9), subplot_kw={"projection": "3d"})
    for ax, (nome, (a, b, c)) in zip(eixos, formas.items()):
        ax.plot_surface(a * np.sin(f) * np.cos(t), b * np.sin(f) * np.sin(t), c * np.cos(f),
                        color="#6fb1f5", rstride=1, cstride=1, linewidth=0, antialiased=False,
                        rasterized=True)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1))
        ax.set_box_aspect((1, 1, 1), zoom=1.4)
        ax.view_init(24, -58)
        ax.axis("off")
        ax.set_title(nome, fontsize=14, weight="bold")
    salvar(fig, "elipsoides", dpi=160)


if __name__ == "__main__":
    tres_jeitos()
    perfil()
    pontos_criticos()
    quatro_familias()
    elipsoides()
