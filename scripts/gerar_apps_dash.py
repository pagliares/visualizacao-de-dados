"""Gera os apps em Dash das aulas 26, 27 e 28 a partir do código dos slides.

O script lê, em slides.qmd, os blocos marcados com o nome de um arquivo, como
```{.python filename="app.py"}, e junta os de mesmo nome, na ordem. Com isso, ele
grava em aulas/aula-NN/:

1. o arquivo do app (app.py), para rodar no computador;
2. o notebook da aula, com o app completo numa célula, para rodar no Colab;
3. a tela do app funcionando (figuras/app*.png), usada nos slides.

Assim, slides, arquivos, notebook e telas nunca divergem. Ao mudar um código nos
slides, rode o script de novo. Um bloco pode servir a dois apps: "a.py e b.py".

Uso: pip install -r requirements.txt playwright && playwright install chromium
     python3 scripts/gerar_apps_dash.py 26 27 28
Para usar um Chromium já instalado, ponha o caminho dele na variável CHROMIUM.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/"
SITE = "https://pagliares.github.io/visualizacao-de-dados"
COLAB = "https://colab.research.google.com"
PORTA = 8061


# ---------------------------------------------------------------- telas

def esperar_grafico(pagina):
    pagina.wait_for_function("document.querySelector('#linhas .scatterlayer .js-line')")
    pagina.wait_for_load_state("networkidle")
    pagina.wait_for_timeout(700)


def escolher(pagina, peca, *opcoes):
    pagina.click(f"#{peca}")
    for opcao in opcoes:
        pagina.get_by_role("option", name=opcao, exact=True).click()
        pagina.wait_for_timeout(400)
    pagina.keyboard.press("Escape")
    esperar_grafico(pagina)


def tela_encadeado(pagina):
    escolher(pagina, "micro", "Passos")
    escolher(pagina, "municipio", "Ibiraci")


def tela_crossfilter(pagina):
    area = pagina.locator("#dispersao .nsewdrag").first.bounding_box()
    pagina.mouse.move(area["x"] + area["width"] * 0.50, area["y"] + 8)
    pagina.mouse.down()
    pagina.mouse.move(area["x"] + area["width"] * 0.99, area["y"] + area["height"] * 0.8, steps=8)
    pagina.mouse.up()
    esperar_grafico(pagina)


def tela_filtros(pagina):
    escolher(pagina, "micros", "Varginha", "Alfenas")
    # Teclado: cada seta anda um passo (1.000 ha) no controle.
    pagina.get_by_role("slider").first.focus()
    for _ in range(5):
        pagina.keyboard.press("ArrowRight")
    esperar_grafico(pagina)


# ---------------------------------------------------------------- aulas

AULAS = {
    26: {
        "titulo": "Primeiro app em Dash",
        "apps": {"app.py": ("O app da aula", "app", (860, 550), None)},
        "exercicios": [
            "Troque o município na lista e veja o que muda na página e o que fica.",
            "Mude o município que aparece ao abrir.",
            "Troque `quantidade_t` por `area_colhida_ha`, no gráfico e no rótulo (área em hectares).",
            "Acrescente ao layout um `html.P(\"Fonte: IBGE, Produção Agrícola Municipal\")`.",
            "**Desafio:** acrescente um `dcc.Checklist` com a opção \"Mostrar marcadores\" e um segundo `Input`. "
            "Lembre: um argumento na função para cada `Input`, na mesma ordem.",
        ],
    },
    27: {
        "titulo": "Múltiplas visões no Dash",
        "apps": {
            "app_encadeado.py": ("App 1: callbacks encadeados", "app-encadeado", (760, 580), tela_encadeado),
            "app_crossfilter.py": ("App 2: crossfilter", "app-crossfilter", (1200, 510), tela_crossfilter),
        },
        "exercicios": [
            "No app 1, faça a lista de municípios vir do **maior para o menor** produtor de 2024.",
            "No app 2, troque a soma da produção pela soma da **área colhida**.",
            "No app 2, pinte a dispersão por microrregião (`color=`). A seleção continua funcionando?",
            "**Desafio:** no app 2, ponha no segundo gráfico duas linhas: a dos municípios marcados e a do resto da região.",
        ],
    },
    28: {
        "titulo": "Filtros dinâmicos no Dash",
        "apps": {"app.py": ("O app com filtros", "app", (1200, 660), tela_filtros)},
        "exercicios": [
            "Quantos municípios de Passos têm mais de 5 mil hectares de café?",
            "Feche a faixa de área até não sobrar nenhum município. O que a tela mostra? O que deveria mostrar?",
            "Acrescente um filtro de **rendimento** com outro `dcc.RangeSlider`. Que linhas do código mudam?",
            "**Desafio:** ponha acima do controle de área um histograma da área colhida, para ele virar um controle com pista.",
        ],
    },
}


def montar_codigos(aula, pasta):
    """Junta os blocos dos slides: {nome do arquivo: código}."""
    codigos = {nome: [] for nome in AULAS[aula]["apps"]}
    texto = (pasta / "slides.qmd").read_text(encoding="utf-8")
    for nomes, bloco in re.findall(r'```\{\.python filename="([^"]+)"\}\n(.*?)```', texto, flags=re.S):
        for nome in nomes.split(" e "):
            codigos[nome].append(bloco.strip())
    return {nome: "\n\n".join(blocos) + "\n" for nome, blocos in codigos.items()}


def salvar_notebook(aula, pasta, codigos):
    dados = AULAS[aula]
    endereco = f"{COLAB}/github/pagliares/visualizacao-de-dados/blob/main/aulas/aula-{aula}/notebook.ipynb"
    celulas = [
        ("markdown", f"# Aula {aula} · {dados['titulo']}\n\n"
                     f"[![Abrir no Colab]({COLAB}/assets/colab-badge.svg)]({endereco})\n\n"
                     "Visualização de Dados · Prof. Rodrigo Martins Pagliares · ICSA/UNIFAL-MG · 2027/01\n\n"
                     f"[Slides da aula]({SITE}/aulas/aula-{aula}/slides.html)"),
        ("markdown", "O Dash não vem instalado no Colab. Rode esta célula uma vez, no começo:"),
        ("code", "!pip install -q dash"),
    ]
    for nome, (titulo, *_) in dados["apps"].items():
        celulas.append(("markdown", f"## {titulo}\n\nO app fica inteiro **numa célula só**. "
                                    "Ao mudar qualquer linha, rode a célula toda de novo."))
        celulas.append(("code", codigos[nome].rstrip()))
    itens = "\n".join(f"{i}. {texto}" for i, texto in enumerate(dados["exercicios"], 1))
    celulas.append(("markdown", "## Exercícios\n\nAntes de mudar o código, copie a célula do app. "
                                "Assim você sempre tem uma versão que funciona.\n\n" + itens))
    notebook = {
        "cells": [], "nbformat": 4, "nbformat_minor": 5,
        "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                     "language_info": {"name": "python"}},
    }
    for i, (tipo, texto) in enumerate(celulas):
        celula = {"cell_type": tipo, "id": f"c{i:02d}", "metadata": {}, "source": texto.splitlines(keepends=True)}
        if tipo == "code":
            celula.update(execution_count=None, outputs=[])
        notebook["cells"].append(celula)
    (pasta / "notebook.ipynb").write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fotografar(navegador, codigo, destino, tamanho, gestos):
    """Roda o app com os dados locais, repete os gestos e salva a tela."""
    codigo = codigo.replace('("https://raw.githubusercontent.com/pagliares/"\n         "visualizacao-de-dados/main/dados/")',
                            repr(f"{RAIZ}/dados/"))
    if URL[:30] in codigo:
        raise SystemExit("O endereço dos dados mudou nos slides: ajuste fotografar().")
    codigo = codigo.replace("app.run(debug=True)", f"app.run(port={PORTA})")
    # Só na foto: letra sem serifa, como no Colab.
    codigo = codigo.replace("app = Dash()", 'app = Dash()\napp.index_string = app.index_string.replace('
                            '"</head>", "<style>body{font-family:Helvetica,Arial,sans-serif}</style></head>")')
    with tempfile.TemporaryDirectory() as pasta, open(Path(pasta) / "log", "w+") as log:
        arquivo = Path(pasta) / "app_da_foto.py"
        arquivo.write_text(codigo, encoding="utf-8")
        processo = subprocess.Popen([sys.executable, str(arquivo)], stdout=log, stderr=log)
        try:
            for _ in range(60):
                try:
                    urllib.request.urlopen(f"http://127.0.0.1:{PORTA}/", timeout=2)
                    break
                except OSError:
                    time.sleep(0.5)
            pagina = navegador.new_page(viewport={"width": tamanho[0], "height": tamanho[1]},
                                        device_scale_factor=2)
            pagina.set_default_timeout(10000)
            erros = []
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.on("response", lambda r: erros.append(f"{r.status} {r.url}") if r.status >= 500 else None)
            pagina.goto(f"http://127.0.0.1:{PORTA}/")
            esperar_grafico(pagina)
            if gestos:
                gestos(pagina)
            pagina.mouse.move(5, 5)
            pagina.screenshot(path=destino)
            pagina.close()
            if erros:
                log.seek(0)
                raise SystemExit(f"Erros em {destino.name}: {erros}\n{log.read()[-2000:]}")
        finally:
            processo.terminate()
            processo.wait()


def main():
    aulas = [int(a) for a in sys.argv[1:]] or list(AULAS)
    with sync_playwright() as p:
        navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
        for aula in aulas:
            pasta = RAIZ / "aulas" / f"aula-{aula}"
            codigos = montar_codigos(aula, pasta)
            for nome, (_, figura, tamanho, gestos) in AULAS[aula]["apps"].items():
                (pasta / nome).write_text(codigos[nome], encoding="utf-8")
                (pasta / "figuras").mkdir(exist_ok=True)
                fotografar(navegador, codigos[nome], pasta / "figuras" / f"{figura}.png", tamanho, gestos)
                print(f"aulas/aula-{aula}/{nome}, figuras/{figura}.png")
            salvar_notebook(aula, pasta, codigos)
            print(f"aulas/aula-{aula}/notebook.ipynb")
        navegador.close()


if __name__ == "__main__":
    main()
