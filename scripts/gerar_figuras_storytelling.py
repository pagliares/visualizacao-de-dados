"""Gera as figuras próprias das aulas 31 e 32 (storytelling), em SVG, só com a biblioteca padrão.

As ideias são dos capítulos 2, 3, 5, 8 e 9 de C. N. Knaflic, *Storytelling with Data*, e
de Segel e Heer (2010), "Narrative visualization: telling stories with data".
Os dados são os do Sul de Minas, em dados/ (IBGE e Tesouro Nacional/SICONFI).

Aula 31
1. basta-o-numero.svg: ideia das Figs. 2.2 e 2.3.
2. slopegraph.svg: ideia das Figs. 2.10 e 2.11.
3. dois-eixos.svg: ideia das Figs. 2.26 e 2.27.
4. entulho-antes.svg e entulho-antes-depois.svg: ideia das Figs. 3.17 a 3.24.
5. alinhamento.svg: ideia das Figs. 3.13 e 3.14.
6. palavras-no-grafico.svg: ideia das Figs. 5.8 a 5.10.

Aula 32
7. barras-ou-linhas.svg: ideia das Figs. 5.2 a 5.5.
8. hierarquia-quadrantes.svg: ideia da Fig. 5.6.
9. generos.svg: os sete gêneros de Segel e Heer, em esquemas próprios.
10. tres-estruturas.svg: taça de martíni, slides interativos e detalhamento.
11. caso-sequencia.svg: ideia das Figs. 9.4 a 9.11.
12. caso-espaguete.svg: ideia das Figs. 9.21 a 9.27.
13. oficina-original.svg e oficina-refeito.svg: ideia das Figs. 8.1 a 8.20.

Uso: python3 scripts/gerar_figuras_storytelling.py
"""
from gerar_figuras_atencao import (
    ANOS, APOIO, AZUL, CINZA, CINZA_CLARO, LARANJA, RAIZ, TEXTO,
    cafe_por_ano, despesas_por_funcao, ler, retangulo, svg, texto, virgula)

CINZA_ESCURO = "#7d8590"
VERMELHO = "#d1495b"


# ---------- desenho ----------

def reta(x1, y1, x2, y2, cor, espessura=1, tracejado=""):
    traco = f' stroke-dasharray="{tracejado}"' if tracejado else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{cor}" '
            f'stroke-width="{espessura}"{traco}/>')


def poligonal(pontos, cor, espessura):
    lista = " ".join(f"{x:.1f},{y:.1f}" for x, y in pontos)
    return (f'<polyline points="{lista}" fill="none" stroke="{cor}" stroke-width="{espessura}" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')


def circulo(x, y, r, cor, borda="#ffffff"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{cor}" stroke="{borda}" stroke-width="1.5"/>'


def girado(x, y, conteudo, tamanho, graus, ancora="end", cor=TEXTO):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({graus})">'
            + texto(0, 0, conteudo, tamanho, ancora, cor=cor) + "</g>")


def numero(x, y, n):
    return circulo(x, y, 12, VERMELHO) + texto(x, y + 5, n, 14, "middle", "bold", "#ffffff")


def escala(v, v0, v1, p0, p1):
    return p0 + (p1 - p0) * (v - v0) / (v1 - v0)


# ---------- dados ----------

def saude_e_educacao():
    soma = despesas_por_funcao()
    return [[soma[f, a] for a in ANOS] for f in ("Saúde", "Educação")]


def parcela_por_funcao(ano):
    """Percentual de cada função na despesa total do ano."""
    soma = despesas_por_funcao()
    total = sum(v for (_, a), v in soma.items() if a == ano)
    return {f: 100 * v / total for (f, a), v in soma.items() if a == ano}


# ---------- aula 31 ----------

def basta_o_numero():
    antes, depois = parcela_por_funcao(2015)["Saúde"], parcela_por_funcao(2024)["Saúde"]
    partes = [texto(0, 20, "Gráfico para dois números", 18, peso="bold"),
              texto(0, 44, "Saúde, em % da despesa municipal", 14, cor=APOIO)]
    for v in range(0, 41, 10):
        y = escala(v, 0, 40, 290, 70)
        partes += [reta(34, y, 380, y, CINZA_CLARO), texto(26, y + 5, v, 13, "end", cor=APOIO)]
    for i, (ano, v) in enumerate(((2015, antes), (2024, depois))):
        y = escala(v, 0, 40, 290, 70)
        partes += [retangulo(80 + 160 * i, y, 100, 290 - y, AZUL),
                   texto(130 + 160 * i, 310, ano, 14, "middle", cor=APOIO)]
    x = 500
    partes += [texto(x, 20, "Só o texto", 18, peso="bold"),
               texto(x, 165, f"R$ {depois:.0f}", 92, peso="bold", cor=AZUL),
               texto(x, 205, "de cada R$ 100 gastos pelas prefeituras", 20),
               texto(x, 232, "em 2024 foram para a saúde.", 20),
               texto(x, 266, f"Em 2015, eram R$ {antes:.0f}.", 20, cor=APOIO)]
    return svg(880, 320, partes)


def slopegraph():
    funcoes = ["Saúde", "Educação", "Administração", "Urbanismo", "Previdência Social"]
    a, b = parcela_por_funcao(2015), parcela_por_funcao(2024)
    # Afasta os rótulos de 2024 que ficariam um sobre o outro.
    ajuste = {"Administração": -8, "Urbanismo": 9}
    xa, xb = 215, 455
    partes = [texto(0, 20, "Urbanismo alcançou a administração", 19, peso="bold"),
              texto(0, 44, "% da despesa municipal", 14, cor=APOIO)]
    for x, ano in ((xa, 2015), (xb, 2024)):
        partes += [reta(x, 62, x, 410, CINZA_CLARO), texto(x, 430, ano, 15, "middle", cor=APOIO)]
    for f in funcoes:
        ya, yb = (escala(v, 0, 35, 410, 62) for v in (a[f], b[f]))
        forte = f == "Urbanismo"
        cor, peso, cor_texto = (AZUL, "bold", TEXTO) if forte else (CINZA, "normal", CINZA_ESCURO)
        partes += [poligonal([(xa, ya), (xb, yb)], cor, 4 if forte else 2.5),
                   circulo(xa, ya, 5, cor), circulo(xb, yb, 5, cor),
                   texto(xa - 14, ya + 5, f"{f}  {a[f]:.0f}", 15, "end", peso, cor_texto),
                   texto(xb + 14, yb + 5 + ajuste.get(f, 0), f"{b[f]:.0f}  {f}", 15, "start", peso, cor_texto)]
    return svg(640, 440, partes)


def dois_eixos():
    toneladas = {a: sum(t for t, _, _ in itens) / 1000 for a, itens in cafe_por_ano().items()}
    reais = dict.fromkeys(ANOS, 0.0)
    for linha in ler("cafe_sul_de_minas_2000_2024.csv"):
        if int(linha["ano"]) in reais and linha["valor_producao_mil_reais"]:
            reais[int(linha["ano"])] += float(linha["valor_producao_mil_reais"]) / 1e6
    marcas = (2015, 2018, 2021, 2024)

    def px(ano, x0):
        return escala(ano, ANOS[0], ANOS[-1], x0 + 14, x0 + 366)

    partes = [texto(0, 20, "Dois eixos: qual linha é de qual?", 18, peso="bold"),
              texto(0, 46, "Mil toneladas", 14, cor=APOIO), texto(450, 46, "R$ bilhões", 14, "end", cor=APOIO)]
    for i in range(5):
        y = 320 - 62 * i
        partes += [reta(40, y, 420, y, CINZA_CLARO), texto(32, y + 5, 250 * i, 13, "end", cor=APOIO),
                   texto(428, y + 5, 4 * i, 13, cor=APOIO)]
    partes += [poligonal([(px(a, 40), escala(toneladas[a], 0, 1000, 320, 72)) for a in ANOS], AZUL, 3.5),
               poligonal([(px(a, 40), escala(reais[a], 0, 16, 320, 72)) for a in ANOS], LARANJA, 3.5)]
    partes += [texto(px(a, 40), 341, a, 13, "middle", cor=APOIO) for a in marcas]
    partes += [retangulo(95, 356, 13, 13, AZUL), texto(114, 368, "Produção", 14),
               retangulo(225, 356, 13, 13, LARANJA), texto(244, 368, "Valor da produção", 14)]

    x0 = 560
    partes.append(texto(x0, 20, "Dois painéis, o mesmo eixo do tempo", 18, peso="bold"))
    for topo, titulo, serie, maximo, cor, casas in (
            (72, "Produção, em mil toneladas", toneladas, 1000, AZUL, 0),
            (220, "Valor da produção, em R$ bilhões", reais, 16, LARANJA, 1)):
        base = topo + 100
        partes += [texto(x0, topo - 12, titulo, 14, cor=APOIO), reta(x0, base, x0 + 380, base, CINZA_CLARO),
                   poligonal([(px(a, x0), escala(serie[a], 0, maximo, base, topo)) for a in ANOS], cor, 3.5)]
        for a in (2015, 2020, 2024):
            x, y = px(a, x0), escala(serie[a], 0, maximo, base, topo)
            partes += [circulo(x, y, 5, cor), texto(x, y - 10, virgula(serie[a], casas), 14, "middle", "bold")]
    partes += [texto(px(a, x0), 341, a, 13, "middle", cor=APOIO) for a in marcas]
    return svg(960, 380, partes)


def grafico_poluido(x0, numerado):
    """Gráfico com os defeitos comuns de uma ferramenta deixada no padrão."""
    saude, educacao = saude_e_educacao()
    x1, x2, y1, y2 = x0 + 62, x0 + 440, 40, 270

    def ponto(ano, v):
        return escala(ano, ANOS[0], ANOS[-1], x1 + 18, x2 - 18), escala(v, 0, 5, y2, y1)

    partes = [f'<rect x="{x0 + 1}" y="1" width="458" height="378" fill="#ffffff" stroke="#333333" stroke-width="2"/>',
              texto(x0 + 230, 25, "Despesa por função (R$ bilhões)", 16, "middle", "bold")]
    for v in range(6):
        y = escala(v, 0, 5, y2, y1)
        partes += [reta(x1, y, x2, y, "#8a8f98"), texto(x1 - 7, y + 5, f"{v},000", 13, "end")]
    for ano in ANOS:
        x, _ = ponto(ano, 0)
        partes += [reta(x, y1, x, y2, "#8a8f98"), girado(x + 6, y2 + 14, f"31/12/{ano}", 11, -45)]
    for serie, cor in ((saude, "#2a9d8f"), (educacao, "#8e5bb5")):
        pontos = [ponto(a, v) for a, v in zip(ANOS, serie)]
        partes.append(poligonal(pontos, cor, 2.5))
        partes += [f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="10" height="10" fill="{cor}" '
                   f'stroke="#333333"/>' for x, y in pontos]
    partes += [retangulo(x0 + 130, 350, 13, 13, "#2a9d8f"), texto(x0 + 149, 362, "Saúde", 14),
               retangulo(x0 + 240, 350, 13, 13, "#8e5bb5"), texto(x0 + 259, 362, "Educação", 14)]
    if numerado:
        partes += [numero(x0 + 440, 20, 1), numero(x0 + 118, 86, 2), numero(x0 + 282, 128, 3),
                   numero(x0 + 24, 292, 4), numero(x0 + 106, 356, 5), numero(x0 + 350, 356, 6)]
    return partes


def grafico_limpo(x0, y0=0, w=360, h=230, rotulos=(), eixo=True):
    """Saúde e educação sem entulho. Devolve as partes e a função que posiciona pontos."""
    saude, educacao = saude_e_educacao()
    x1, y1 = x0 + 24, y0 + 40

    def ponto(ano, v):
        return escala(ano, ANOS[0], ANOS[-1], x1 + 8, x1 + w - 8), escala(v, 0, 5, y1 + h, y1)

    partes = [reta(x1, y1 + h, x1 + w, y1 + h, CINZA_CLARO)]
    if eixo:
        partes += [texto(x1 - 8, escala(v, 0, 5, y1 + h, y1) + 5, v, 13, "end", cor=CINZA_ESCURO) for v in range(6)]
    partes += [texto(ponto(a, 0)[0], y1 + h + 20, a, 13, "middle", cor=CINZA_ESCURO) for a in ANOS[::3]]
    for nome, serie, cor, cor_texto, esp, dy in (
            ("Educação", educacao, CINZA_ESCURO, "#666c75", 3, 20), ("Saúde", saude, AZUL, "#1b64be", 4.5, -11)):
        partes.append(poligonal([ponto(a, v) for a, v in zip(ANOS, serie)], cor, esp))
        x, y = ponto(ANOS[-1], serie[-1])
        partes.append(texto(x + 14, y + 5, nome, 15, peso="bold", cor=cor_texto))
        for a in rotulos:
            x, y = ponto(a, serie[a - ANOS[0]])
            partes += [circulo(x, y, 5, cor),
                       texto(x, y + dy, virgula(serie[a - ANOS[0]]), 14, "middle", "bold", cor_texto)]
    return partes, ponto


def entulho_antes():
    return svg(462, 382, grafico_poluido(0, False))


def entulho_antes_depois():
    limpo, _ = grafico_limpo(530)
    return svg(1000, 382, grafico_poluido(0, True)
               + [texto(530, 20, "Despesa por função, em R$ bilhões", 16, peso="bold")] + limpo)


def alinhamento():
    regioes = {}
    for t, _, regiao in cafe_por_ano()[2024]:
        regioes[regiao] = regioes.get(regiao, 0) + t / 1000
    cinco = sorted(regioes.items(), key=lambda r: -r[1])[:5]
    total = sum(regioes.values())
    primeiro = f"{100 * cinco[0][1] / total:.0f}%"
    partes = [f'<rect x="{x}" y="1" width="468" height="318" fill="#ffffff" stroke="{CINZA_CLARO}" '
              f'stroke-width="2"/>' for x in (1, 511)]

    # Tudo centralizado, nomes na diagonal, seta inclinada, texto encostado na borda.
    partes += [texto(235, 28, "Varginha é a microrregião que mais produz café", 17, "middle", "bold"),
               texto(150, 52, "Mil toneladas, 2024", 13, "middle", cor=APOIO)]
    for i, (nome, t) in enumerate(cinco):
        h = 150 * t / cinco[0][1]
        partes += [retangulo(28 + 54 * i, 225 - h, 36, h, AZUL if i == 0 else CINZA),
                   girado(52 + 54 * i, 240, nome.replace("São Sebastião do", "S. S. do"), 12, -45)]
    partes += [texto(388, 120 + 20 * i, t, 14, "middle") for i, t in enumerate(
        ["A microrregião de", "Varginha responde por", f"{primeiro} da produção do", "Sul de Minas"])]
    partes += [reta(66, 92, 300, 150, "#333333", 1.5), texto(235, 312, "Fonte: IBGE", 12, "middle", cor=APOIO)]

    # O mesmo conteúdo em três linhas verticais: nomes, barras e texto.
    x = 535
    partes += [texto(x, 38, "Varginha é a microrregião que mais produz café", 17, peso="bold"),
               texto(x, 62, "Mil toneladas, 2024", 13, cor=APOIO)]
    for i, (nome, t) in enumerate(cinco):
        y = 88 + 36 * i
        w = 110 * t / cinco[0][1]
        partes += [texto(x, y + 17, nome.replace("São Sebastião do", "S. S. do"), 13,
                         peso="bold" if i == 0 else "normal"),
                   retangulo(x + 118, y, w, 25, AZUL if i == 0 else CINZA),
                   texto(x + 124 + w, y + 17, f"{t:.0f}", 13, cor=TEXTO if i == 0 else APOIO)]
    partes += [texto(x + 280, 105 + 20 * i, t, 14, peso="bold" if i == 0 else "normal") for i, t in enumerate(
        [f"{primeiro} da produção", "do Sul de Minas", "sai da microrregião", "de Varginha."])]
    partes.append(texto(x, 298, "Fonte: IBGE", 12, cor=APOIO))
    return svg(980, 320, partes)


def palavras_no_grafico():
    saude, educacao = saude_e_educacao()
    i19, i20 = ANOS.index(2019), ANOS.index(2020)
    diferenca = virgula(saude[-1] - educacao[-1])
    sobe = 100 * (saude[i20] / saude[i19] - 1)
    cai = 100 * (1 - educacao[i20] / educacao[i19])
    fonte = "Valores correntes. Fonte: Tesouro Nacional, SICONFI."
    partes = []

    # 1. Só o desenho; 2. com título, unidade, fonte, conclusão e anotação.
    limpo, _ = grafico_limpo(0, 60, 340, 220, (2019, 2024), eixo=False)
    partes += [texto(0, 20, "Bonito, mas mudo", 15, cor=VERMELHO, peso="bold")] + limpo
    x0 = 510
    limpo, ponto = grafico_limpo(x0, 60, 380, 220, (2019, 2024), eixo=False)
    x, y = ponto(2020, 0)
    partes += limpo
    partes += [texto(x0, 20, f"A saúde já custa R$ {diferenca} bilhão a mais que a educação", 18, peso="bold"),
               texto(x0, 43, "Despesa dos municípios do Sul de Minas, em R$ bilhões", 14, cor=APOIO)]
    _, topo = ponto(2020, 3.75)
    partes += [reta(x, topo + 4, x, y, CINZA, 1.5, "4 4"),
               texto(x0 + 24, topo - 38, "2020, primeiro ano da pandemia:", 14, peso="bold"),
               texto(x0 + 24, topo - 20, f"a saúde sobe {sobe:.0f}%,", 14),
               texto(x0 + 24, topo - 2, f"a educação cai {cai:.0f}%.", 14),
               texto(x0, 368, fonte, 12, cor=APOIO)]
    return svg(1000, 376, partes)


# ---------- aula 32 ----------

def barras_ou_linhas():
    soma = despesas_por_funcao()
    funcoes = ["Saúde", "Educação", "Administração", "Urbanismo"]
    anos = list(range(2020, 2025))
    tons = ["#d5dae0", "#bcc3cb", "#a0a8b2", "#838c98", "#3f4752"]
    partes = [texto(0, 20, "Vinte barras", 18, peso="bold"), texto(0, 43, "R$ bilhões", 14, cor=APOIO)]
    for i, f in enumerate(funcoes):
        for j, a in enumerate(anos):
            v = soma[f, a]
            h = 215 * v / 5
            x = 4 + 116 * i + 20 * j
            partes.append(retangulo(x, 300 - h, 19, h, tons[j]))
            if j in (0, 4):
                partes.append(texto(x + 9.5, 294 - h, virgula(v, 2), 12, "middle"))
        partes.append(texto(54 + 116 * i, 320, f, 14, "middle"))
    for j, a in enumerate(anos):
        partes += [retangulo(60 + 70 * j, 340, 13, 13, tons[j]), texto(78 + 70 * j, 352, a, 13)]

    x0 = 560
    salto = 100 * (soma["Educação", 2022] / soma["Educação", 2021] - 1)
    partes += [texto(x0, 20, f"Em 2022, a despesa com educação saltou {salto:.0f}%", 18, peso="bold"),
               texto(x0, 43, "R$ bilhões", 14, cor=APOIO)]
    ajuste = {"Administração": -9, "Urbanismo": 11}
    for f in funcoes:
        forte = f == "Educação"
        pontos = [(x0 + 40 + 62 * j, 300 - 215 * soma[f, a] / 5) for j, a in enumerate(anos)]
        cor, peso, cor_texto = (AZUL, "bold", "#1b64be") if forte else (CINZA, "normal", "#666c75")
        partes.append(poligonal(pontos, cor, 4.5 if forte else 3))
        partes += [circulo(*p, 5, cor) for p in ([pontos[i] for i in (0, 1, 2, 4)] if forte else (pontos[0], pontos[-1]))]
        partes += [texto(pontos[0][0] - 12, pontos[0][1] + 5 + ajuste.get(f, 0) / 2, virgula(soma[f, 2020]), 14, "end", peso, cor_texto),
                   texto(pontos[-1][0] + 12, pontos[-1][1] + 5 + ajuste.get(f, 0),
                         f"{virgula(soma[f, 2024])}  {f}", 14, "start", peso, cor_texto)]
        if forte:
            partes += [texto(pontos[1][0], pontos[1][1] + 21, virgula(soma[f, 2021]), 14, "middle", peso, cor_texto),
                       texto(pontos[2][0], pontos[2][1] + 21, virgula(soma[f, 2022]), 14, "middle", peso, cor_texto)]
    partes += [texto(x0 + 40 + 62 * j, 320, a, 13, "middle", cor=APOIO) for j, a in enumerate(anos)]
    return svg(1010, 360, partes)


def hierarquia_quadrantes():
    itens = [(float(l["area_colhida_ha"]) / 1000, float(l["quantidade_t"]) / float(l["area_colhida_ha"]), l["municipio"])
             for l in ler("cafe_sul_de_minas_2000_2024.csv")
             if l["ano"] == "2024" and l["quantidade_t"] and float(l["area_colhida_ha"] or 0) > 0]
    media = sum(a * r for a, r, _ in itens) / sum(a for a, _, _ in itens)
    corte = 10
    x1, x2, y1, y2 = 40, 570, 92, 400
    maximo = max(a for a, _, _ in itens) * 1.05

    def px(a):
        return escala(a, 0, maximo, x1, x2)

    def py(r):
        return escala(r, 0.75, 2.25, y2, y1)

    por_extenso = {8: "Oito"}
    alvo = [(a, r, m) for a, r, m in itens if a >= corte and r < media]
    partes = [texto(0, 20, f"{por_extenso[len(alvo)]} grandes produtores de café rendem menos que a média", 19, peso="bold"),
              texto(0, 44, "Municípios do Sul de Minas em 2024", 14, cor=APOIO),
              texto(0, 70, "Toneladas por hectare", 14, cor=APOIO),
              texto(x2, 442, "Área colhida, em mil hectares", 14, "end", cor=APOIO)]
    partes += [texto(x1 - 10, py(v) + 5, virgula(v), 13, "end", cor=CINZA_ESCURO) for v in (1, 1.5, 2)]
    partes += [texto(px(v), y2 + 20, v, 13, "middle", cor=CINZA_ESCURO) for v in range(0, int(maximo) + 1, 5)]
    partes += [reta(x1, py(media), x2, py(media), CINZA_ESCURO, 1.5),
               reta(px(corte), y1, px(corte), y2, CINZA_ESCURO, 1.5),
               texto(x2 + 8, py(media) + 5, f"média {virgula(media)}", 13, cor="#555b64"),
               texto(x2, y1 + 12, "MUITA ÁREA, RENDIMENTO ALTO", 12, "end", "bold", CINZA_ESCURO),
               texto(x2, y2 - 8, "MUITA ÁREA, RENDIMENTO BAIXO", 12, "end", "bold", VERMELHO)]
    for a, r, m in itens:
        if (a, r, m) not in alvo:
            partes.append(circulo(px(a), py(r), 4.5, CINZA))
    # Todos os oito em vermelho, mas nome só em três: rótulo em tudo viraria entulho.
    nomes = {"Três Pontas": (12, 5, "start"), "Machado": (8, 20, "start"),
             "São Sebastião do Paraíso": (-6, 27, "start")}
    for a, r, m in alvo:
        partes.append(circulo(px(a), py(r), 7, VERMELHO))
        if m in nomes:
            dx, dy, ancora = nomes[m]
            partes.append(texto(px(a) + dx, py(r) + dy, m, 14, ancora, "bold"))
    return svg(640, 450, partes)


def quadro(x, y, w, h, cor=CINZA, fundo="#ffffff", raio=4):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{raio}" '
            f'fill="{fundo}" stroke="{cor}" stroke-width="1.5"/>')


def barrinhas(x, y, w, h, cor=AZUL, alturas=(0.45, 0.7, 0.55, 1)):
    passo = w / len(alturas)
    return [retangulo(x + passo * i + 1, y + h * (1 - a), passo - 3, h * a, cor) for i, a in enumerate(alturas)]


def linhinhas(x, y, w, n, passo=8):
    return [reta(x, y + passo * i, x + w * (0.7 if i == n - 1 else 1), y + passo * i, CINZA, 2.5) for i in range(n)]


def seta(x1, y1, x2, y2, cor=CINZA_ESCURO):
    """Seta horizontal ou vertical, com ponta triangular."""
    if y1 == y2:
        d = 7 if x2 > x1 else -7
        ponta = f"{x2},{y2} {x2 - d},{y2 - 5} {x2 - d},{y2 + 5}"
        fim = (x2 - d, y2)
    else:
        d = 7 if y2 > y1 else -7
        ponta = f"{x2},{y2} {x2 - 5},{y2 - d} {x2 + 5},{y2 - d}"
        fim = (x2, y2 - d)
    return reta(x1, y1, *fim, cor, 2) + f'<polygon points="{ponta}" fill="{cor}"/>'


def generos():
    nomes = [["Estilo", "revista"], ["Gráfico", "anotado"], ["Pôster em", "partes"], ["Fluxograma"],
             ["Quadrinhos"], ["Slides"], ["Vídeo ou", "animação"]]
    partes = []
    for i, nome in enumerate(nomes):
        x, y = 4 + 143 * i, 4
        partes.append(quadro(x, y, 128, 92))
        if i == 0:
            partes += linhinhas(x + 10, y + 14, 48, 9) + barrinhas(x + 68, y + 28, 50, 44)
        elif i == 1:
            partes += [poligonal([(x + 12, y + 74), (x + 42, y + 60), (x + 70, y + 66), (x + 112, y + 26)], AZUL, 3),
                       circulo(x + 112, y + 26, 5, AZUL), reta(x + 78, y + 22, x + 103, y + 25, CINZA_ESCURO)]
            partes += linhinhas(x + 22, y + 18, 50, 2)
        elif i == 2:
            partes += [quadro(x + 8, y + 8, 64, 48), quadro(x + 80, y + 8, 40, 76), quadro(x + 8, y + 64, 64, 20)]
            partes += barrinhas(x + 14, y + 16, 52, 34) + linhinhas(x + 87, y + 20, 26, 7) + linhinhas(x + 14, y + 71, 50, 2)
        elif i == 3:
            partes += [quadro(x + 8, y + 34, 30, 24, AZUL), quadro(x + 58, y + 12, 26, 22, AZUL),
                       quadro(x + 58, y + 58, 26, 22, AZUL), quadro(x + 100, y + 34, 22, 24, AZUL),
                       poligonal([(x + 38, y + 46), (x + 48, y + 46), (x + 48, y + 23), (x + 58, y + 23)], CINZA_ESCURO, 1.5),
                       poligonal([(x + 48, y + 46), (x + 48, y + 69), (x + 58, y + 69)], CINZA_ESCURO, 1.5),
                       poligonal([(x + 84, y + 23), (x + 92, y + 23), (x + 92, y + 46), (x + 100, y + 46)], CINZA_ESCURO, 1.5),
                       poligonal([(x + 84, y + 69), (x + 92, y + 69), (x + 92, y + 46)], CINZA_ESCURO, 1.5)]
        elif i == 4:
            for k in range(4):
                qx, qy = x + 8 + 58 * (k % 2), y + 8 + 40 * (k // 2)
                partes += [quadro(qx, qy, 54, 36)] + barrinhas(qx + 10, qy + 8, 34, 24, alturas=(0.3, 0.45, 0.6, 1)[:k + 1])
        elif i == 5:
            partes += [quadro(x + 26, y + 10, 92, 56), quadro(x + 18, y + 18, 92, 56), quadro(x + 10, y + 26, 92, 56)]
            partes += barrinhas(x + 20, y + 40, 40, 34) + linhinhas(x + 68, y + 44, 26, 4)
        else:
            partes += [f'<polygon points="{x + 50},{y + 24} {x + 50},{y + 60} {x + 82},{y + 42}" fill="{AZUL}"/>',
                       reta(x + 12, y + 80, x + 116, y + 80, CINZA, 4), reta(x + 12, y + 80, x + 52, y + 80, AZUL, 4)]
        partes += [texto(x + 64, y + 114 + 17 * j, l, 15, "middle", "bold") for j, l in enumerate(nome)]
    return svg(996, 142, partes)


def tres_estruturas():
    partes = []
    for i, titulo in enumerate(("Taça de martíni", "Slides interativos", "Detalhamento")):
        partes.append(texto(165 + 335 * i, 20, titulo, 18, "middle", "bold"))
    # Taça deitada: haste (autor conduz), depois a boca (leitor explora).
    partes += [reta(15, 95, 150, 95, AZUL, 6), circulo(40, 95, 9, AZUL), circulo(85, 95, 9, AZUL), circulo(130, 95, 9, AZUL),
               f'<polygon points="150,95 310,38 310,152" fill="#fde3d6" stroke="{LARANJA}" stroke-width="2"/>']
    partes += [circulo(x, y, 6, LARANJA) for x, y in ((215, 95), (250, 78), (250, 112), (288, 62), (288, 95), (288, 128))]
    # Slides: cada quadro tem um trecho do autor e um espaço de interação.
    for k in range(3):
        x = 352 + 105 * k
        partes += [quadro(x, 55, 84, 80, CINZA_ESCURO), retangulo(x + 10, 68, 64, 8, AZUL), retangulo(x + 10, 82, 46, 8, AZUL)]
        partes += [circulo(x + 22 + 20 * j, 114, 7, LARANJA) for j in range(3)]
        if k < 2:
            partes.append(seta(x + 86, 95, x + 104, 95))
    # Detalhamento: um tema e várias histórias à escolha.
    partes += [quadro(785, 40, 100, 30, AZUL, AZUL), texto(835, 60, "tema", 15, "middle", "bold", "#ffffff")]
    for k in range(3):
        x = 700 + 100 * k
        partes += [reta(835, 71, x + 35, 108, CINZA_ESCURO, 1.5), quadro(x, 108, 70, 36, LARANJA, "#fde3d6"),
                   texto(x + 35, 131, f"caso {k + 1}", 14, "middle")]
    partes += [circulo(345, 180, 7, AZUL), texto(358, 185, "o autor conduz", 15),
               circulo(505, 180, 7, LARANJA), texto(518, 185, "o leitor explora", 15)]
    return svg(1000, 194, partes)


def valor_por_tonelada():
    """Valor da produção dividido pela quantidade, em mil reais por tonelada."""
    reais, toneladas = dict.fromkeys(ANOS, 0.0), dict.fromkeys(ANOS, 0.0)
    for l in ler("cafe_sul_de_minas_2000_2024.csv"):
        if int(l["ano"]) in reais and l["valor_producao_mil_reais"] and l["quantidade_t"]:
            reais[int(l["ano"])] += float(l["valor_producao_mil_reais"])
            toneladas[int(l["ano"])] += float(l["quantidade_t"])
    return [reais[a] / toneladas[a] for a in ANOS]


def caso_sequencia():
    serie = valor_por_tonelada()
    minimo, maximo = min(serie[:6]), max(serie[:6])
    # Título, primeiro e último ano em destaque, anos com valor escrito, até que ano desenhar.
    cenas = [(f"1. Até 2020, entre {virgula(minimo)} e {virgula(maximo)}", 2015, 2020, (2015, 2020), 2020),
             ("2. Em dois anos, o valor sobe duas vezes e meia", 2020, 2022, (2020, 2022), 2022),
             ("3. Em 2023, recua ao nível de 2021", 2022, 2023, (2021, 2023), 2023),
             ("4. Versão escrita: o valor subiu e ficou instável", 2015, 2024, (2015, 2020, 2022, 2023, 2024), 2024)]
    partes = []
    for i, (titulo, de, ate, rotulos, fim) in enumerate(cenas):
        x0, y0 = 505 * (i % 2), 215 * (i // 2)
        x1, x2, y1, y2 = x0 + 14, x0 + 440, y0 + 46, y0 + 180

        def ponto(a):
            return escala(a, 2015, 2024, x1, x2), escala(serie[a - 2015], 0, 24, y2, y1)

        partes += [texto(x0, y0 + 18, titulo, 17, peso="bold"), reta(x0, y2, x2 + 12, y2, CINZA_CLARO)]
        partes += [texto(ponto(a)[0], y2 + 18, a, 13, "middle", cor=APOIO) for a in (2015, 2018, 2021, 2024)]
        partes += [poligonal([ponto(a) for a in range(2015, fim + 1)], CINZA, 3),
                   poligonal([ponto(a) for a in range(de, ate + 1)], AZUL, 4.5)]
        for a in rotulos:
            x, y = ponto(a)
            dy = 22 if a == 2023 else -11
            partes += [circulo(x, y, 5, AZUL), texto(x - (12 if a == 2021 else 0), y + dy, virgula(serie[a - 2015]), 14, "middle", "bold")]
        if i == 3:
            partes += [texto(x0 + 40, y0 + 62, "Até 2020, o valor", 13, cor=APOIO), texto(x0 + 40, y0 + 78, "quase não muda.", 13, cor=APOIO),
                       texto(x0 + 200, y0 + 62, "Em dois anos,", 13, cor=APOIO), texto(x0 + 200, y0 + 78, "sobe 2,5 vezes...", 13, cor=APOIO),
                       texto(x0 + 372, y0 + 154, "...mas oscila.", 13, cor=APOIO)]
    return svg(960, 420, partes)


def caso_espaguete():
    cafe = cafe_por_ano()
    nomes = [m for _, m, _ in cafe[2024][:6]]
    series = {m: [next(t for t, n, _ in cafe[a] if n == m) / 1000 for a in ANOS] for m in nomes}
    cores = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#7b52ab"]
    partes = [texto(0, 20, "Espaguete", 18, peso="bold"), texto(0, 43, "Mil toneladas de café", 14, cor=APOIO)]

    def pontos(m, x1, x2, y1, y2):
        return [(escala(a, 2015, 2024, x1, x2), escala(v, 0, 62, y2, y1)) for a, v in zip(ANOS, series[m])]

    for v in (0, 20, 40, 60):
        y = escala(v, 0, 62, 300, 60)
        partes += [reta(26, y, 400, y, CINZA_CLARO), texto(18, y + 5, v, 13, "end", cor=APOIO)]
    partes += [texto(escala(a, 2015, 2024, 34, 392), 320, a, 13, "middle", cor=APOIO) for a in ANOS[::3]]
    for i, m in enumerate(nomes):
        partes += [poligonal(pontos(m, 34, 392, 60, 300), cores[i], 3),
                   retangulo(16 + 135 * (i % 3), 336 + 21 * (i // 3), 12, 12, cores[i]),
                   texto(33 + 135 * (i % 3), 347 + 21 * (i // 3), m, 13)]

    x0 = 470
    partes += [texto(x0, 20, "Um painel por município, os outros em cinza", 18, peso="bold"),
               texto(x0, 43, "Mil toneladas de café, mesma escala em todos", 14, cor=APOIO)]
    for i, m in enumerate(nomes):
        x1, y1 = x0 + 178 * (i % 3), 84 + 160 * (i // 3)
        x2, y2 = x1 + 150, y1 + 100
        partes += [texto(x1, y1 - 8, m, 14, peso="bold"), reta(x1, y2, x2, y2, CINZA_CLARO)]
        partes += [poligonal(pontos(n, x1 + 6, x2 - 6, y1, y2), "#d5dae0", 1.5) for n in nomes if n != m]
        p = pontos(m, x1 + 6, x2 - 6, y1, y2)
        partes += [poligonal(p, AZUL, 3), circulo(*p[-1], 4, AZUL),
                   texto(x2 + 2, p[-1][1] + 5, f"{series[m][-1]:.0f}", 13, peso="bold"),
                   texto(x1 + 6, y2 + 16, 2015, 12, "middle", cor=APOIO), texto(x2 - 6, y2 + 16, 2024, 12, "middle", cor=APOIO)]
    return svg(1010, 376, partes)


def microrregioes():
    """As cinco maiores em 2024: {nome: [mil toneladas em 2019, ..., 2024]}."""
    cafe = cafe_por_ano()
    somas = {}
    for i, a in enumerate(range(2019, 2025)):
        for t, _, r in cafe[a]:
            somas.setdefault(r, [0.0] * 6)[i] += t / 1000
    return dict(sorted(somas.items(), key=lambda r: -r[1][-1])[:5])


def curto(nome):
    return nome.replace("São Sebastião do", "S. S. do")


def oficina_original():
    cores = ["#e53935", "#fdd835", "#2e9e44", "#1e88e5", "#7b1fa2"]
    partes = [f'<rect x="1" y="1" width="658" height="348" fill="#ffffff" stroke="#333333" stroke-width="2"/>',
              texto(330, 27, "Produção de café por microrregião e ano", 18, "middle", "bold")]
    for v in range(0, 301, 50):
        y = escala(v, 0, 300, 270, 45)
        partes += [reta(62, y, 645, y, "#8a8f98"), texto(55, y + 5, f"{v}.000,0" if v else "0,0", 12, "end")]
    for i, (nome, serie) in enumerate(microrregioes().items()):
        x = 72 + 116 * i
        for j, v in enumerate(serie[1:]):
            h = 225 * v / 300
            partes.append(f'<rect x="{x + 20 * j}" y="{270 - h:.1f}" width="20" height="{h:.1f}" fill="{cores[j]}" stroke="#333333"/>')
        partes.append(texto(x + 50, 290, curto(nome), 13, "middle"))
    for j, a in enumerate(range(2020, 2025)):
        partes += [retangulo(150 + 80 * j, 318, 13, 13, cores[j]), texto(168 + 80 * j, 330, a, 14)]
    return svg(660, 350, partes)


def oficina_refeito():
    regioes = microrregioes()
    perda = {m: 100 * (1 - s[-1] / s[1]) for m, s in regioes.items()}
    pior = max(perda, key=perda.get)
    assert all(v > 0 for v in perda.values()) and pior == "Varginha"
    partes = [texto(0, 20, "Nenhuma microrregião voltou à colheita de 2020,", 18, peso="bold"),
              texto(0, 43, f"e {pior} é a mais distante: {perda[pior]:.0f}% abaixo", 18, peso="bold"),
              texto(0, 68, "Cinco maiores do Sul de Minas, mil toneladas de café", 14, cor=APOIO)]
    x = [56, 146, 236, 326, 416]
    ajuste = {"São Sebastião do Paraíso": -4, "Alfenas": 3, "Passos": 2, "Poços de Caldas": 6}
    for m, s in sorted(regioes.items(), key=lambda r: r[0] == pior):
        forte = m == pior
        cor, peso, cor_texto = (AZUL, "bold", "#1b64be") if forte else (CINZA, "normal", "#666c75")
        p = [(a, escala(v, 0, 300, 330, 90)) for a, v in zip(x, s[1:])]
        partes += [poligonal(p, cor, 4.5 if forte else 2.5), circulo(*p[0], 5, cor), circulo(*p[-1], 5, cor),
                   texto(p[0][0] - 12, p[0][1] + 5, f"{s[1]:.0f}", 14, "end", peso, cor_texto),
                   texto(p[-1][0] + 12, p[-1][1] + 5 + ajuste.get(m, 0), f"{s[-1]:.0f}  {curto(m)}", 14, "start", peso, cor_texto)]
    partes += [reta(40, 330, 430, 330, CINZA_CLARO)]
    partes += [texto(a, 349, ano, 13, "middle", cor=APOIO) for a, ano in zip(x, range(2020, 2025))]
    return svg(600, 356, partes)


if __name__ == "__main__":
    for caminho, conteudo in {
        "aula-31/figuras/basta-o-numero.svg": basta_o_numero(),
        "aula-31/figuras/slopegraph.svg": slopegraph(),
        "aula-31/figuras/dois-eixos.svg": dois_eixos(),
        "aula-31/figuras/entulho-antes.svg": entulho_antes(),
        "aula-31/figuras/entulho-antes-depois.svg": entulho_antes_depois(),
        "aula-31/figuras/alinhamento.svg": alinhamento(),
        "aula-31/figuras/palavras-no-grafico.svg": palavras_no_grafico(),
        "aula-32/figuras/barras-ou-linhas.svg": barras_ou_linhas(),
        "aula-32/figuras/hierarquia-quadrantes.svg": hierarquia_quadrantes(),
        "aula-32/figuras/generos.svg": generos(),
        "aula-32/figuras/tres-estruturas.svg": tres_estruturas(),
        "aula-32/figuras/caso-sequencia.svg": caso_sequencia(),
        "aula-32/figuras/caso-espaguete.svg": caso_espaguete(),
        "aula-32/figuras/oficina-original.svg": oficina_original(),
        "aula-32/figuras/oficina-refeito.svg": oficina_refeito(),
    }.items():
        destino = RAIZ / "aulas" / caminho
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(conteudo, encoding="utf-8")
        print(destino.relative_to(RAIZ))
