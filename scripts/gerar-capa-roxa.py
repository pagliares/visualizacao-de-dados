"""Gera a versão roxa da capa "Constelação", usada no modo escuro do site.

Uso: python scripts/gerar-capa-roxa.py
Lê recursos/capa/capa-a-constelacao.svg (azul, usada no modo claro e nos
slides) e grava recursos/capa/capa-a-constelacao-roxa.svg trocando só os tons
de azul por tons de roxo. Os pontos de destaque (verde-água, coral e amarelo)
continuam iguais.
"""
from pathlib import Path

TROCAS = {
    "#0a1830": "#1c0f33",  # fundo da capa (bordas) e véu da esquerda
    "#16345f": "#3e2266",  # fundo da capa (centro do brilho)
    "#9fc5ff": "#d1b3ff",  # linhas da constelação
    "#cfe3ff": "#ecdfff",  # estrelas claras
    "#8ecae6": "#c3a6f2",  # estrelas médias
}

if __name__ == "__main__":
    pasta = Path(__file__).resolve().parent.parent / "recursos" / "capa"
    svg = (pasta / "capa-a-constelacao.svg").read_text()
    for azul, roxo in TROCAS.items():
        svg = svg.replace(azul, roxo)
    (pasta / "capa-a-constelacao-roxa.svg").write_text(svg)
