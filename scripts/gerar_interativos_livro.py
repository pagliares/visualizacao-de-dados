"""Gera os gráficos interativos em Plotly das seções do livro.

O script lê os blocos ```python da seção, executa na ordem e salva o objeto
`fig` do bloco que vem antes de cada <iframe src="figuras/int-*.html">. Assim,
código e gráfico nunca divergem. Ao mudar um código, rode o script de novo.
Se o gráfico aparece antes do código, o iframe leva data-codigo="depois", e vale
o `fig` do próximo bloco.

O PDF não aceita gráficos interativos e usa uma imagem de mesmo nome (.png),
feita a partir do HTML por scripts/capturar_interativos_livro.js.

Uso: python3 scripts/gerar_interativos_livro.py livro/3-7-*.qmd
     node scripts/capturar_interativos_livro.js
"""
import re
import sys
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import plotly.basedatatypes
import plotly.graph_objects as go

import gerar_figuras_plotly as base

# A mesma página dos slides, com outro caminho e sem devolver as teclas ao reveal.js.
PAGINA = re.sub(r"// Depois de um clique no gráfico.*?\n\}\);\n", "", base.PAGINA, flags=re.S).replace(
    "../../../recursos", "../../recursos")
PASSO = re.compile(r'^```python\n(?P<codigo>.*?)^```|<iframe src="figuras/(?P<nome>int-[\w-]+)\.html"(?P<depois> data-codigo="depois")?', re.S | re.M)


def salvar(nome, fig):
    fig = go.Figure(fig)
    margem = dict(l=10, r=10, t=60 if fig.layout.title.text else 40, b=10)
    margem.update(base.MARGENS.get(fig.data[0].type, {}))
    fig.update_layout(autosize=True, font_size=13, hoverlabel_font_size=14, margin=margem)
    destino = base.RAIZ / "livro" / "figuras" / f"{nome}.html"
    json = fig.to_json().replace("</", "<\\/")
    destino.write_text(PAGINA % {"nome": nome, "json": json, "pacote": base.escolher_pacote(fig)}, encoding="utf-8")
    print(destino.relative_to(base.RAIZ))


def main():
    pd.read_csv = base.ler_local
    urllib.request.urlopen = base.abrir_local
    plotly.basedatatypes.BaseFigure.show = lambda self, *a, **k: None
    plotly.basedatatypes.BaseFigure.write_html = lambda self, *a, **k: None
    for arquivo in sys.argv[1:]:
        ambiente = {"__name__": "livro"}
        pendente = None
        for passo in PASSO.finditer(Path(arquivo).read_text(encoding="utf-8")):
            if passo["depois"]:
                pendente = passo["nome"]
                ambiente.pop("fig", None)   # vale a próxima figura criada, mesmo alguns blocos adiante
            elif passo["nome"]:
                salvar(passo["nome"], ambiente["fig"])
            else:
                exec(compile(re.sub(r"(?m)^app\.run\(.*\)$", "", passo["codigo"]), arquivo, "exec"), ambiente)
                plt.close("all")   # cada bloco começa com uma figura nova, como no Colab
                if pendente and "fig" in ambiente:
                    salvar(pendente, ambiente["fig"])
                    pendente = None


if __name__ == "__main__":
    main()
