"""Gera os gráficos interativos em Plotly dos slides de uma aula ou de uma seção do livro.

O script lê os blocos ```python de slides.qmd (ou da seção), executa na ordem e salva o objeto
`fig` do bloco que vem antes de cada <iframe src="figuras/px-*.html">. Assim,
código e gráfico nunca divergem. Ao mudar um código, rode o script de novo.
No livro, o gráfico pode aparecer antes do código. Por isso, quem manda salvar é
um comentário logo depois do bloco: <!-- figura: px-nome -->.

Cada gráfico vira uma página pequena, que usa uma cópia do plotly.js guardada em
recursos/plotly/, a menor que tenha todos os tipos de traço do gráfico (ver
PACOTES). Os slides funcionam sem internet. O script só acrescenta tamanho de
letra e margens.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_plotly.py 14
     python3 scripts/gerar_figuras_plotly.py livro/3-7-graficos-interativos-com-plotly.qmd

No livro, cada gráfico ganha também uma imagem parada (px-*.svg), para o PDF. Ela
é feita com o Playwright do Node, o mesmo de scripts/slides-pdf.js.
"""
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import pandas as pd
import plotly.graph_objects as go

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/"

# Do menor para o maior: cada gráfico usa o primeiro que tem os tipos de que precisa.
# None = todos os tipos.
PACOTES = [
    ("plotly-basic.min.js", {"bar", "pie", "scatter"}),
    ("plotly-cartesian.min.js", {"bar", "box", "contour", "heatmap", "histogram",
                                 "histogram2d", "histogram2dcontour", "image", "pie",
                                 "scatter", "violin"}),
    ("plotly.min.js", None),
]

# Estes tipos escrevem nomes fora da área do gráfico e pedem mais margem.
MARGENS = {
    "parcoords": dict(l=45, r=30, t=70, b=20),
    "parcats": dict(l=60, r=70, t=40, b=20),
    "barpolar": dict(l=40, r=20, t=40, b=40),
    "choropleth": dict(l=0, r=0, t=10, b=10),
}

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>%(nome)s</title>
<style>html, body, #grafico { margin: 0; width: 100%%; height: 100%%; overflow: hidden; background: #fff; }</style>
<script src="%(raiz)srecursos/plotly/%(pacote)s"></script>
</head>
<body>
<div id="grafico"></div>
<script>
// Os mapas usam só a malha que vem na figura. Sem esta base vazia, o plotly.js
// buscaria o mapa-múndi na internet e, sem conexão, não desenharia nada.
window.PlotlyGeoAssets = { topojson: { world_110m: { type: "Topology", objects: {}, arcs: [] } } };
const figura = %(json)s;
const alvo = document.getElementById("grafico");
let desenhado = false;
// O reveal.js esconde os slides distantes, e ali o gráfico teria tamanho zero:
// desenha só quando o slide aparece e ajusta a cada mudança de tamanho.
async function desenhar() {
  if (!alvo.clientWidth || !alvo.clientHeight) return;
  if (desenhado) { Plotly.Plots.resize(alvo); return; }
  desenhado = true;
  await Plotly.newPlot(alvo, figura.data, figura.layout, { displaylogo: false });
  if (figura.frames) await Plotly.addFrames(alvo, figura.frames);
  window.graficoPronto = true;
}
// A chamada direta serve ao PDF: nele o navegador adia o ResizeObserver dos
// gráficos que estão fora da tela.
desenhar();
new ResizeObserver(desenhar).observe(alvo);
// Depois de um clique no gráfico, o teclado ficaria preso nele: devolve as
// teclas aos slides, para as setas e o passador continuarem funcionando.
document.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  parent.postMessage(JSON.stringify({ method: "triggerKey", args: [e.keyCode] }), "*");
  e.preventDefault();
});
</script>
</body>
</html>
"""

ler_csv = pd.read_csv
abrir_url = urllib.request.urlopen


def ler_local(caminho, *args, **kwargs):
    """Troca a URL do repositório pela cópia local do mesmo arquivo."""
    return ler_csv(str(caminho).replace(URL, f"{RAIZ}/"), *args, **kwargs)


def abrir_local(url, *args, **kwargs):
    """O mesmo para arquivos abertos com urlopen, como a malha dos municípios."""
    local = str(url).replace(URL, f"{RAIZ}/")
    return open(local, "rb") if local != str(url) else abrir_url(url, *args, **kwargs)


def escolher_pacote(fig):
    tipos = {traco.type for traco in fig.data}
    for quadro in fig.frames:
        tipos |= {traco.type for traco in quadro.data}
    for pacote, suportados in PACOTES:
        if suportados is None or tipos <= suportados:
            return pacote
    raise SystemExit(f"Nenhum pacote de recursos/plotly/ desenha {sorted(tipos)}")


def salvar(aula, nome, fig):
    fig = go.Figure(fig)
    margem = dict(l=10, r=10, t=60 if fig.layout.title.text else 40, b=10)
    margem.update(MARGENS.get(fig.data[0].type, {}))
    fig.update_layout(autosize=True, font_size=14, hoverlabel_font_size=15, margin=margem)
    destino = aula / "figuras" / f"{nome}.html"
    destino.parent.mkdir(exist_ok=True)
    json = fig.to_json().replace("</", "<\\/")
    destino.write_text(PAGINA % {"nome": nome, "json": json, "pacote": escolher_pacote(fig),
                                 "raiz": "../" * len(destino.parent.relative_to(RAIZ).parts)}, encoding="utf-8")
    print(destino.relative_to(RAIZ))


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 scripts/gerar_figuras_plotly.py NN | livro/secao.qmd")
    if sys.argv[1].isdigit():
        fonte = RAIZ / "aulas" / f"aula-{int(sys.argv[1]):02d}" / "slides.qmd"
    else:
        fonte = RAIZ / sys.argv[1]
    aula = fonte.parent
    texto = fonte.read_text(encoding="utf-8")
    marca = r"<!-- figura: (px-[\w-]+) -->" if aula.name == "livro" else r"figuras/(px-[\w-]+)\.html"
    partes = re.findall(r"```python\n(.*?)```|" + marca, texto, flags=re.S)
    pd.read_csv = ler_local
    urllib.request.urlopen = abrir_local
    go.Figure.show = lambda self, *args, **kwargs: None      # não abre o navegador
    go.Figure.write_html = lambda self, *args, **kwargs: None    # nem grava o exemplo do slide
    ambiente, salvas = {}, set()
    for codigo, nome in partes:
        if codigo:
            exec(codigo, ambiente)
        elif nome not in salvas:    # um gráfico repetido vale o da primeira vez
            salvar(aula, nome, ambiente["fig"])
            salvas.add(nome)
    if aula.name == "livro" and salvas:
        subprocess.run(["node", str(RAIZ / "scripts" / "plotly-svg.js"),
                        *(str(aula / "figuras" / f"{nome}.html") for nome in sorted(salvas))], check=True)


if __name__ == "__main__":
    main()
