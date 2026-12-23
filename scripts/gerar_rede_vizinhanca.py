"""Gera dados/vizinhanca_sul_de_minas.csv: que municípios fazem divisa entre si.

Cada linha é uma ligação da rede: dois municípios que compartilham ao menos um
trecho de divisa na malha do IBGE (dados/malha_sul_de_minas.geojson). Encostar
num único ponto não conta. Usado na aula 25.

Uso: python3 scripts/gerar_rede_vizinhanca.py
"""
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

import pandas as pd

DADOS = Path(__file__).resolve().parent.parent / "dados"

malha = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))
nomes = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv").set_index("cod_ibge")["municipio"]

donos = defaultdict(set)    # trecho de divisa -> municípios que o contêm
for feicao in malha["features"]:
    codigo = int(feicao["properties"]["codarea"])
    forma = feicao["geometry"]
    poligonos = forma["coordinates"] if forma["type"] == "MultiPolygon" else [forma["coordinates"]]
    for poligono in poligonos:
        for anel in poligono:
            for a, b in zip(anel, anel[1:]):
                donos[frozenset((tuple(a), tuple(b)))].add(codigo)

pares = sorted({par for grupo in donos.values() for par in combinations(sorted(grupo), 2)})
tabela = pd.DataFrame(pares, columns=["cod_ibge_a", "cod_ibge_b"])
tabela["municipio_a"] = tabela["cod_ibge_a"].map(nomes)
tabela["municipio_b"] = tabela["cod_ibge_b"].map(nomes)
tabela.to_csv(DADOS / "vizinhanca_sul_de_minas.csv", index=False)
print(len(tabela), "divisas")
