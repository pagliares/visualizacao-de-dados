"""Cores, estilo e leitura de dados usados pelas figuras do livro, capítulos 3 a 6.

As figuras dos capítulos 1 e 2 estão em gerar_figuras_livro.py, que é independente.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
FIGURAS = RAIZ / "livro" / "figuras"
AZUL, LARANJA, VERDE, ROXO, CINZA = "#257de0", "#f47230", "#1f9e77", "#b14fc5", "#b5bac1"
TEXTO, APOIO, GRADE = "#333333", "#5f6670", "#e3e6ea"
PALETA = [AZUL, LARANJA, VERDE, ROXO]

plt.rcParams.update({
    "font.size": 12, "text.color": TEXTO, "axes.edgecolor": CINZA,
    "xtick.color": APOIO, "ytick.color": APOIO, "axes.labelcolor": APOIO,
    "xtick.major.size": 0, "ytick.major.size": 0, "xtick.minor.size": 0, "ytick.minor.size": 0,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 12.5, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.axisbelow": True, "grid.color": GRADE, "svg.hashsalt": "livro",
})


def ler(nome):
    return pd.read_csv(RAIZ / "dados" / f"{nome}.csv")


def numero(valor, casas=0):
    """Número no formato brasileiro: 1.234,5."""
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".").replace("-", "−")


def milhar(eixo, casas=0):
    """Rótulos do eixo (ax.xaxis ou ax.yaxis) no formato brasileiro."""
    eixo.set_major_formatter(lambda v, _: numero(v, casas))


def limpar(*eixos):
    """Tira moldura e marcas, para diagramas."""
    for ax in eixos:
        ax.set(xticks=[], yticks=[])
        for lado in ax.spines.values():
            lado.set_visible(False)


def salvar(fig, nome):
    FIGURAS.mkdir(exist_ok=True)
    destino = FIGURAS / f"{nome}.svg"
    fig.savefig(destino, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(destino.relative_to(RAIZ))


def gerar(figuras):
    """Roda as funções; com nomes na linha de comando, só as escolhidas."""
    import sys
    pedidas = set(sys.argv[1:])
    for f in figuras:
        if not pedidas or f.__name__ in pedidas:
            f()
