"""Gera os gráficos interativos dos slides da aula 14 (Plotly Express).

O script lê os blocos ```python de slides.qmd, executa na ordem e salva o objeto
`fig` do bloco que vem antes de cada <iframe src="figuras/px-*.html">. Assim,
código e gráfico nunca divergem. Ao mudar um código, rode o script de novo.

Cada gráfico vira uma página pequena, que usa a cópia do plotly.js guardada em
recursos/plotly/ (versão "basic": barras, dispersão, linhas e pizza). Os slides
funcionam sem internet. O script só acrescenta tamanho de letra e margens.

Uso: pip install -r requirements.txt && python3 scripts/gerar_figuras_plotly.py
"""
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import pandas as pd
import plotly.graph_objects as go

RAIZ = Path(__file__).resolve().parent.parent
AULA = RAIZ / "aulas" / "aula-14"
URL = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/"

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>%(nome)s</title>
<style>html, body, #grafico { margin: 0; width: 100%%; height: 100%%; overflow: hidden; background: #fff; }</style>
<script src="../../../recursos/plotly/plotly-basic.min.js"></script>
</head>
<body>
<div id="grafico"></div>
<script>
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


def ler_local(caminho, *args, **kwargs):
    """Troca a URL do repositório pela cópia local do mesmo arquivo."""
    return ler_csv(str(caminho).replace(URL, f"{RAIZ}/"), *args, **kwargs)


def salvar(nome, fig):
    fig = go.Figure(fig)
    fig.update_layout(autosize=True, font_size=14, hoverlabel_font_size=15,
                      margin=dict(l=10, r=10, t=60 if fig.layout.title.text else 40, b=10))
    destino = AULA / "figuras" / f"{nome}.html"
    destino.parent.mkdir(exist_ok=True)
    json = fig.to_json().replace("</", "<\\/")
    destino.write_text(PAGINA % {"nome": nome, "json": json}, encoding="utf-8")
    print(destino.relative_to(RAIZ))


def main():
    texto = (AULA / "slides.qmd").read_text(encoding="utf-8")
    partes = re.findall(r"```python\n(.*?)```|figuras/(px-[\w-]+)\.html", texto, flags=re.S)
    pd.read_csv = ler_local
    go.Figure.show = lambda self, *args, **kwargs: None      # não abre o navegador
    go.Figure.write_html = lambda self, *args, **kwargs: None    # nem grava o exemplo do slide
    ambiente, salvas = {}, set()
    for codigo, nome in partes:
        if codigo:
            exec(codigo, ambiente)
        elif nome not in salvas:    # um gráfico repetido vale o da primeira vez
            salvar(nome, ambiente["fig"])
            salvas.add(nome)


if __name__ == "__main__":
    main()
