"""Abre um dos apps em Dash do livro, com o código da própria seção.

Os blocos de Python da seção são executados na ordem. No enésimo `app.run()`, o app
fica no ar na porta pedida. Usado por scripts/capturar_apps_livro.js.

Uso: python3 scripts/servir_app_livro.py livro/5-1-manipular-a-visao.qmd [qual=1] [porta=8050]
"""
import re
import sys
from pathlib import Path

import pandas as pd
import plotly.basedatatypes

import gerar_figuras_plotly as base


def main():
    arquivo = sys.argv[1]
    qual = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    porta = int(sys.argv[3]) if len(sys.argv) > 3 else 8050
    pd.read_csv = base.ler_local
    plotly.basedatatypes.BaseFigure.show = lambda self, *a, **k: None
    ambiente = {"__name__": "livro"}
    for bloco in re.findall(r"^```python\n(.*?)^```", Path(arquivo).read_text(encoding="utf-8"), re.S | re.M):
        tem_app = re.search(r"(?m)^app\.run\(.*\)$", bloco)
        exec(compile(re.sub(r"(?m)^app\.run\(.*\)$", "", bloco), arquivo, "exec"), ambiente)
        if tem_app:
            qual -= 1
            if qual == 0:
                ambiente["app"].run(port=porta, debug=False)
                return
    sys.exit("App não encontrado.")


if __name__ == "__main__":
    main()
