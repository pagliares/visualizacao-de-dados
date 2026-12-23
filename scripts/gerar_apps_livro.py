"""Gera os apps em Dash e as telas do capítulo 5 do livro.

Para cada seção da lista, o script junta os blocos ```{.python filename="app.py"},
grava o app em livro/apps/ e fotografa a página funcionando. Assim, texto,
arquivo e tela nunca divergem. Também tira uma imagem parada das demonstrações
em D3 das aulas, que aparecem no site e não funcionam no PDF.

Uso: pip install -r requirements.txt playwright && playwright install chromium
     python3 scripts/gerar_apps_livro.py [5-1 5-2 ... d3]
Para usar um Chromium já instalado, ponha o caminho dele na variável CHROMIUM.
"""
import os
import re
import sys

from playwright.sync_api import sync_playwright

import gerar_apps_dash as dash_aulas

RAIZ = dash_aulas.RAIZ
LIVRO = RAIZ / "livro"
DADOS = dash_aulas.URL + "dados/"


def esperar_grafico(pagina):
    pagina.wait_for_function("document.querySelector('.js-plotly-plot .cartesianlayer .trace')")
    pagina.wait_for_load_state("networkidle")
    pagina.wait_for_timeout(700)


dash_aulas.esperar_grafico = esperar_grafico


def clicar_extrema(pagina):
    ponto = pagina.evaluate("""() => {
        const g = document.querySelector('#pontos .js-plotly-plot'), t = g._fullData[0], f = g._fullLayout;
        const i = t.hovertext.indexOf('Extrema'), r = g.getBoundingClientRect();
        return [r.x + f.xaxis._offset + f.xaxis.d2p(t.x[i]), r.y + f.yaxis._offset + f.yaxis.d2p(t.y[i])];
    }""")
    pagina.mouse.move(*ponto)
    pagina.wait_for_timeout(300)
    pagina.mouse.click(*ponto)
    pagina.wait_for_function("document.querySelector('#barras .gtitle').textContent === 'Extrema'")
    esperar_grafico(pagina)


def subir_populacao(pagina):
    pagina.get_by_role("slider").first.focus()
    for _ in range(3):
        pagina.keyboard.press("ArrowRight")
    pagina.wait_for_function("document.querySelector('#aviso').textContent.includes('32 de 146')")
    esperar_grafico(pagina)


def escolher_micro(pagina):
    pagina.get_by_text("Microrregiões").click()
    pagina.wait_for_function("document.querySelectorAll('#linhas .legend .traces').length === 10")
    esperar_grafico(pagina)


# seção: (tamanho da página, gestos antes da foto)
APPS = {
    "5-1": ((860, 640), None),
    "5-2": ((1200, 560), clicar_extrema),
    "5-3": ((860, 710), subir_populacao),
    "5-4": ((960, 600), escolher_micro),
}

DEMOS = {
    "d3-ordenar": ("aula-26", 450), "d3-brushing": ("aula-27", 480),
    "d3-lentes": ("aula-29", 470), "d3-zoom": ("aula-29", 470),
}


def montar_codigo(secao):
    texto = next(LIVRO.glob(f"{secao}-*.qmd")).read_text(encoding="utf-8")
    blocos = re.findall(r'```\{\.python filename="app\.py"\}\n(.*?)```', texto, flags=re.S)
    return "\n\n".join(bloco.strip() for bloco in blocos) + "\n"


def main():
    pedidos = sys.argv[1:] or [*APPS, "d3"]
    (LIVRO / "apps").mkdir(exist_ok=True)
    with sync_playwright() as p:
        navegador = p.chromium.launch(executable_path=os.environ.get("CHROMIUM"))
        for secao in (s for s in pedidos if s in APPS):
            tamanho, gestos = APPS[secao]
            codigo = montar_codigo(secao)
            (LIVRO / "apps" / f"app-{secao}.py").write_text(codigo, encoding="utf-8")
            dash_aulas.fotografar(navegador, codigo.replace(DADOS, f"{RAIZ}/dados/"),
                                  LIVRO / "figuras" / f"app-{secao}.png", tamanho, gestos)
            print(f"livro/apps/app-{secao}.py, livro/figuras/app-{secao}.png")
        if "d3" in pedidos:
            for nome, (aula, altura) in DEMOS.items():
                pagina = navegador.new_page(viewport={"width": 860, "height": altura}, device_scale_factor=2)
                pagina.goto((RAIZ / "aulas" / aula / "figuras" / f"{nome}.html").as_uri())
                pagina.wait_for_timeout(1200)
                pagina.screenshot(path=LIVRO / "figuras" / f"{nome}.png")
                pagina.close()
                print(f"livro/figuras/{nome}.png")
        navegador.close()


if __name__ == "__main__":
    main()
