"""Gera as demonstrações em D3 dos slides das aulas 26, 27 e 29.

Cada modelo em scripts/d3/ recebe os dados já preparados (JSON) e vira uma página
em aulas/aula-NN/figuras/d3-*.html, usada nos slides dentro de um <iframe>. As
páginas usam a cópia do D3 em recursos/d3/ (licença ISC) e funcionam sem internet.
O que é comum às quatro (estilo, teclado, aviso para o PDF) está em base.html.

Uso: python3 scripts/gerar_demos_d3.py  (requer pandas)
"""
import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
MODELOS = Path(__file__).resolve().parent / "d3"
DADOS = RAIZ / "dados"

cafe = pd.read_csv(DADOS / "cafe_sul_de_minas_2000_2024.csv", dtype={"cod_ibge": str})
indicadores = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv", dtype={"cod_ibge": str})
cafe24 = cafe[(cafe["ano"] == 2024) & cafe["quantidade_t"].notna()]


def malha():
    """Malha dos municípios, com três casas decimais (cerca de 100 m)."""
    def reduzir(c):
        return [reduzir(p) for p in c] if isinstance(c[0], list) else [round(v, 3) for v in c]
    original = json.loads((DADOS / "malha_sul_de_minas.geojson").read_text(encoding="utf-8"))
    return {"type": "FeatureCollection", "features": [
        {"type": "Feature", "id": f["properties"]["codarea"], "properties": {},
         "geometry": {"type": f["geometry"]["type"],
                      "coordinates": reduzir(f["geometry"]["coordinates"])}}
        for f in original["features"]]}


def ordenar():
    varginha = cafe24[cafe24["microrregiao"] == "Varginha"]
    return [{"nome": m, "valor": int(q)} for m, q in
            zip(varginha["municipio"], varginha["quantidade_t"])]


def brushing():
    pontos = {c: {"nome": n, "area": int(a), "rend": int(r)} for c, n, a, r in
              zip(cafe24["cod_ibge"], cafe24["municipio"], cafe24["area_colhida_ha"],
                  cafe24["rendimento_kg_ha"])}
    return {"malha": malha(), "pontos": pontos}


def lentes():
    divisas = pd.read_csv(DADOS / "vizinhanca_sul_de_minas.csv", dtype=str)
    return {"malha": malha(),
            "nomes": dict(zip(indicadores["cod_ibge"], indicadores["municipio"])),
            "ligacoes": divisas[["cod_ibge_a", "cod_ibge_b"]].values.tolist()}


def zoom():
    anos = list(range(2000, 2025))
    series = cafe.pivot(index="cod_ibge", columns="ano", values="quantidade_t")[anos]
    municipios = {}
    for cod, nome, micro in zip(indicadores["cod_ibge"], indicadores["municipio"],
                                indicadores["microrregiao"]):
        valores = series.loc[cod].tolist() if cod in series.index else [None] * len(anos)
        municipios[cod] = {"nome": nome, "micro": micro,
                           "serie": [None if pd.isna(v) else int(v) for v in valores]}
    return {"malha": malha(), "municipios": municipios}


base = (MODELOS / "base.html").read_text(encoding="utf-8")
for aula, nome, titulo, dados in [
    (26, "ordenar", "Barras que mudam de ordem", ordenar),
    (27, "brushing", "Mapa e dispersão ligados", brushing),
    (29, "lentes", "Três lentes sobre a rede de divisas", lentes),
    (29, "zoom", "Zoom geométrico e zoom semântico", zoom),
]:
    pagina = base.replace("%TITULO%", titulo)
    pagina = pagina.replace("%CORPO%", (MODELOS / f"{nome}.html").read_text(encoding="utf-8"))
    pagina = pagina.replace("%DADOS%", json.dumps(dados(), ensure_ascii=False, separators=(",", ":")))
    destino = RAIZ / f"aulas/aula-{aula}/figuras/d3-{nome}.html"
    destino.parent.mkdir(exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")
    print(destino.relative_to(RAIZ), f"{destino.stat().st_size / 1024:.0f} KB")
