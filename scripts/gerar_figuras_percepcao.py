"""Gera duas figuras próprias sobre percepção, em SVG, só com a biblioteca padrão.

1. aulas/aula-06/figuras/larguras-de-linha.svg: quatro larguras de linha se
   distinguem; doze, não (ideia da §5.5.2 da Munzner).
2. aulas/aula-18/figuras/contraste-simultaneo.svg: a mesma cor parece diferente
   conforme o fundo (ideia da §5.6).

Uso: python3 scripts/gerar_figuras_percepcao.py
"""
from pathlib import Path

AULAS = Path(__file__).resolve().parent.parent / "aulas"
FONTE = 'font-family="Source Sans Pro, Helvetica, Arial, sans-serif"'
AZUL, TEXTO = "#2a78d6", "#333333"


def svg(largura, altura, partes):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" '
            f'width="{largura}" height="{altura}">\n' + "\n".join(partes) + "\n</svg>\n")


def texto(x, y, conteudo, tamanho=17, ancora="start", peso="normal"):
    return (f'<text x="{x}" y="{y}" {FONTE} font-size="{tamanho}" font-weight="{peso}" '
            f'text-anchor="{ancora}" fill="{TEXTO}">{conteudo}</text>')


def painel_linhas(x0, titulo, larguras):
    """Linhas horizontais, em ordem embaralhada, na mesma faixa vertical."""
    partes = [texto(x0, 24, titulo, peso="bold")]
    passo = 300 / len(larguras)
    for i, w in enumerate(larguras):
        y = 48 + passo * (i + 0.5)
        partes.append(f'<line x1="{x0}" x2="{x0 + 210}" y1="{y:.1f}" y2="{y:.1f}" '
                      f'stroke="{AZUL}" stroke-width="{w}"/>')
    return partes


def larguras_de_linha():
    doze = [7, 3, 11, 5, 1, 9, 12, 4, 8, 2, 10, 6]
    return svg(500, 360, painel_linhas(10, "4 larguras", [6, 1.5, 24, 12])
               + painel_linhas(280, "12 larguras", doze))


def par_de_fundos(y0, fundo_a, fundo_b, cor, rotulo, ligar):
    """Dois quadrados da mesma cor sobre fundos diferentes; `ligar` une os dois."""
    partes = [texto(10, y0 - 10, rotulo, peso="bold"),
              f'<rect x="10" y="{y0}" width="230" height="130" fill="{fundo_a}"/>',
              f'<rect x="240" y="{y0}" width="230" height="130" fill="{fundo_b}"/>']
    for x in (95, 325):
        partes.append(f'<rect x="{x}" y="{y0 + 35}" width="60" height="60" fill="{cor}"/>')
    if ligar:
        partes.append(f'<rect x="125" y="{y0 + 55}" width="230" height="20" fill="{cor}"/>')
    return partes


def contraste_simultaneo():
    return svg(480, 500, par_de_fundos(35, "#262626", "#e6e6e6", "#8c8c8c",
                                       "Os dois quadrados têm o mesmo cinza?", False)
               + par_de_fundos(205, "#262626", "#e6e6e6", "#8c8c8c",
                               "Com uma faixa do mesmo cinza ligando os dois", True)
               + par_de_fundos(365, "#e08a1e", "#3b6fb6", "#9b8f86",
                               "O mesmo acontece com o matiz", False))


for caminho, conteudo in {
    AULAS / "aula-06/figuras/larguras-de-linha.svg": larguras_de_linha(),
    AULAS / "aula-18/figuras/contraste-simultaneo.svg": contraste_simultaneo(),
}.items():
    caminho.write_text(conteudo, encoding="utf-8")
    print(caminho)
