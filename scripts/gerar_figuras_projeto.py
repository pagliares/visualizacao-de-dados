"""Gera as figuras próprias das aulas 24 (projeto) e 36 (retrospectiva), em SVG, só com a
biblioteca padrão. Os dados são os do Sul de Minas, em dados/ (IBGE e Tesouro Nacional/SICONFI).

Aula 24
1. esboco-painel.svg: esboço de um painel sobre a área colhida de café, que abre com a mensagem.

Aula 36
2. mapa-do-semestre.svg: as perguntas da disciplina, com os conceitos e as aulas de cada uma.
3. critica-antes.svg e critica-depois.svg: despesa com saúde em 2024, com e sem defeitos.

Uso: python3 scripts/gerar_figuras_projeto.py
"""
import json
from collections import defaultdict

from gerar_figuras_atencao import (
    APOIO, AZUL, CINZA, CINZA_CLARO, LARANJA, RAIZ, TEXTO, ler, retangulo, svg, texto, virgula)
from gerar_figuras_storytelling import circulo, escala, numero, poligonal, reta

ANTES, DEPOIS = (2015, 2016, 2017), (2022, 2023, 2024)
SEM_DADO = "#eceef1"


# ---------- dados ----------

def variacao_da_area():
    """Área colhida de café: {código: (município, variação em ha)} e a série de cada município.

    A variação é a média de 2022 a 2024 menos a de 2015 a 2017. Só entram os municípios
    com valor nos seis anos."""
    series, nomes = defaultdict(dict), {}
    for linha in ler("cafe_sul_de_minas_2000_2024.csv"):
        nomes[linha["cod_ibge"]] = linha["municipio"]
        if linha["area_colhida_ha"]:
            series[linha["cod_ibge"]][int(linha["ano"])] = float(linha["area_colhida_ha"])
    variacao = {
        cod: (nomes[cod], (sum(s[a] for a in DEPOIS) - sum(s[a] for a in ANTES)) / 3)
        for cod, s in series.items() if all(a in s for a in ANTES + DEPOIS)}
    return variacao, {nomes[cod]: s for cod, s in series.items()}


def saude_2024():
    """[(município, milhões de reais, reais por habitante)] dos seis maiores gastos."""
    itens = [(linha["municipio"], float(linha["despesa_empenhada_reais"]), int(linha["populacao"]))
             for linha in ler("despesas_funcao_sul_de_minas_2015_2024.csv")
             if linha["ano"] == "2024" and linha["funcao"] == "Saúde"]
    itens.sort(key=lambda item: -item[1])
    return [(m, v / 1e6, v / p) for m, v, p in itens[:6]]


# ---------- aula 24 ----------

def mapa(variacao, x0, y0, largura, altura):
    with open(RAIZ / "dados" / "malha_sul_de_minas.geojson", encoding="utf-8") as f:
        feicoes = json.load(f)["features"]
    aneis = []
    for feicao in feicoes:
        g = feicao["geometry"]
        poligonos = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        aneis += [(feicao["properties"]["codarea"], p[0]) for p in poligonos]
    xs = [x for _, anel in aneis for x, _ in anel]
    ys = [y for _, anel in aneis for _, y in anel]
    # Perto de 21,5° S, um grau de longitude mede 0,93 de um grau de latitude.
    k = min(largura / ((max(xs) - min(xs)) * 0.93), altura / (max(ys) - min(ys)))
    partes = []
    for cod, anel in aneis:
        delta = variacao.get(str(cod), (None, None))[1]
        cor = SEM_DADO if delta is None else LARANJA if delta < 0 else AZUL
        pontos = " ".join(f"{x0 + (x - min(xs)) * 0.93 * k:.1f},{y0 + (max(ys) - y) * k:.1f}"
                          for x, y in anel)
        partes.append(f'<polygon points="{pontos}" fill="{cor}" stroke="#ffffff" stroke-width="0.7"/>')
    return partes


def esboco_painel():
    variacao, series = variacao_da_area()
    ordem = sorted(variacao.values(), key=lambda item: item[1])
    perderam = sum(d < 0 for _, d in ordem)
    partes = [f'<rect x="1" y="1" width="1098" height="518" rx="10" fill="#ffffff" stroke="{CINZA}" stroke-width="2"/>',
              numero(28, 34, 1),
              texto(50, 42, f"O café cresceu na região, mas encolheu em {perderam} de {len(ordem)} municípios",
                    25, peso="bold"),
              texto(50, 68, "Área colhida: média de 2022 a 2024 comparada com a de 2015 a 2017", 16, cor=APOIO)]

    # 2. Mapa
    partes += [numero(28, 108, 2), texto(48, 114, "Onde?", 18, peso="bold")]
    partes += mapa(variacao, 24, 130, 350, 270)
    for x, cor, rotulo in ((24, LARANJA, "perdeu"), (118, AZUL, "ganhou"), (216, SEM_DADO, "sem café ou sem dado")):
        partes += [retangulo(x, 412, 14, 14, cor, 2), texto(x + 20, 424, rotulo, 14, cor=APOIO)]

    # 3. Barras divergentes
    partes += [numero(414, 108, 3), texto(434, 114, "Quem mais mudou? (mil hectares)", 18, peso="bold")]
    zero, por_mil = 566, 26
    for i, (nome, d) in enumerate(ordem[-4:][::-1] + ordem[:4][::-1]):
        y = 134 + 34 * i + (8 if i > 3 else 0)
        w = abs(d) / 1000 * por_mil
        sinal = "+" if d > 0 else "−"
        if d > 0:
            partes += [retangulo(zero, y, w, 24, AZUL), texto(zero - 8, y + 17, nome, 14, "end"),
                       texto(zero + w + 6, y + 17, sinal + virgula(abs(d) / 1000), 14, cor=APOIO)]
        else:
            partes += [retangulo(zero - w, y, w, 24, LARANJA), texto(zero + 8, y + 17, nome, 14),
                       texto(zero - w - 6, y + 17, sinal + virgula(abs(d) / 1000), 14, "end", cor=APOIO)]
    partes.append(reta(zero, 128, zero, 416, APOIO))

    # 4. Linha do município que mais perdeu
    nome = ordem[0][0]
    serie, x0, x1, y0, y1 = series[nome], 790, 1070, 395, 140
    partes += [numero(764, 108, 4), texto(784, 114, f"E em {nome}? (mil ha)", 18, peso="bold")]
    for v in (0, 5, 10, 15):
        y = escala(v, 0, 18, y0, y1)
        partes += [reta(x0, y, x1, y, CINZA_CLARO), texto(x0 - 8, y + 5, v, 13, "end", cor=APOIO)]

    def px(ano):
        return escala(ano, 2015, 2024, x0 + 10, x1 - 10)

    partes.append(poligonal([(px(a), escala(serie[a] / 1000, 0, 18, y0, y1)) for a in range(2015, 2025)], CINZA, 3))
    for anos in (ANTES, DEPOIS):
        media = sum(serie[a] for a in anos) / 3000
        y = escala(media, 0, 18, y0, y1)
        partes += [reta(px(anos[0]), y, px(anos[-1]), y, LARANJA, 5),
                   texto(px(anos[1]), escala(6.6, 0, 18, y0, y1), f"média {virgula(media)}", 14, "middle", "bold")]
    for a in (2015, 2018, 2021, 2024):
        partes.append(texto(px(a), y0 + 20, a, 13, "middle", cor=APOIO))

    # 5. Filtros, só depois da mensagem
    partes += [retangulo(14, 444, 1072, 62, "#f4f7fb", 8), numero(36, 475, 5),
               texto(58, 481, "Agora explore:", 17, peso="bold")]
    for x, w, rotulo in ((190, 250, "Microrregião: todas ▾"), (460, 230, "Município: todos ▾")):
        partes += [f'<rect x="{x}" y="458" width="{w}" height="34" rx="5" fill="#ffffff" stroke="{CINZA}"/>',
                   texto(x + 12, 480, rotulo, 15, cor=APOIO)]
    partes += [texto(712, 480, "Período:", 15, cor=APOIO), reta(782, 475, 1010, 475, CINZA, 4),
               circulo(800, 475, 8, AZUL), circulo(1000, 475, 8, AZUL),
               texto(800, 498, 2015, 12, "middle", cor=APOIO), texto(1000, 498, 2024, 12, "middle", cor=APOIO)]
    return svg(1100, 520, partes)


# ---------- aula 36 ----------

def mapa_do_semestre():
    colunas = [
        ("Para quem?", "público e problema", ["domínio", "contexto", "entrevista"], "aulas 4, 24, 31"),
        ("O quê?", "dados", ["dataset", "tipo de atributo", "chave e valor", "dado derivado"], "aulas 3, 9 a 13"),
        ("Por quê?", "tarefa", ["ação + alvo", "descobrir", "apresentar"], "aulas 4, 11, 12"),
        ("Como mostrar?", "codificação visual", ["marcas e canais", "arranjo", "cor", "mapa e rede"], "aulas 5, 6, 10, 14 a 21, 25"),
        ("Como explorar?", "interação", ["mudar e selecionar", "ligar visões", "filtrar, agregar", "foco+contexto"], "aulas 26 a 29"),
        ("Como contar?", "narrativa", ["mensagem", "foco da atenção", "arco", "ordem de leitura"], "aulas 31 e 32"),
    ]
    partes, w = [], 176
    for i, (pergunta, tema, conceitos, aulas) in enumerate(colunas):
        x = 4 + i * 184
        ponta = 14
        partes.append(f'<path d="M{x} 4 h{w - ponta} l{ponta} 34 l{-ponta} 34 h{-(w - ponta)} z" fill="#123a63"/>')
        partes += [texto(x + (w - ponta) / 2 + 2, 33, pergunta, 19, "middle", "bold", "#ffffff"),
                   texto(x + (w - ponta) / 2 + 2, 56, tema, 14, "middle", cor="#cfe3fa"),
                   retangulo(x, 82, w - ponta, 158, "#f4f7fb", 6)]
        for j, conceito in enumerate(conceitos):
            partes.append(texto(x + 12, 110 + 28 * j, conceito, 16))
        partes.append(texto(x + 12, 226, aulas, 12, cor=APOIO))
    partes += [retangulo(4, 254, 1096, 44, "#fdeee6", 6),
               texto(552, 282, "Em todas as etapas: o gráfico é honesto? dá para ler sem enxergar todas as cores? "
                     "(aulas 13, 17 e 19)", 17, "middle")]
    return svg(1104, 302, partes)


def critica_antes():
    cores = ["#e6194b", "#3cb44b", "#ffd500", "#4363d8", "#f58231", "#911eb4"]
    # Ordem alfabética, eixo que começa em 200 e legenda longe das barras: defeitos de propósito.
    itens = sorted(saude_2024(), key=lambda item: item[0])
    partes = [retangulo(0, 0, 640, 400, "#e9e9e9"), texto(320, 30, "Despesa com Saúde", 22, "middle", "bold")]
    for v in range(200, 451, 50):
        y = escala(v, 200, 450, 360, 60)
        partes += [reta(60, y, 430, y, "#8a8a8a", 1.2), texto(52, y + 5, v, 14, "end")]
    for i, (nome, milhoes, _) in enumerate(itens):
        y = escala(milhoes, 200, 450, 360, 60)
        partes += [retangulo(72 + 60 * i, y, 48, 360 - y, cores[i]),
                   retangulo(446, 120 + 32 * i, 16, 16, cores[i]), texto(470, 133 + 32 * i, nome, 14)]
    partes.append(reta(60, 360, 430, 360, TEXTO, 1.5))
    return svg(640, 400, partes)


def critica_depois():
    itens = sorted(saude_2024(), key=lambda item: -item[2])
    partes = [texto(0, 24, "Das seis, Alfenas é a que mais gasta por morador", 21, peso="bold"),
              texto(0, 48, "Despesa empenhada em saúde, em reais por habitante, 2024", 15, cor=APOIO)]
    for i, (nome, _, por_hab) in enumerate(itens):
        y, w = 72 + 48 * i, escala(por_hab, 0, 3600, 0, 350)
        forte = i == 0
        valor = f"{por_hab:,.0f}".replace(",", ".")
        partes += [texto(205, y + 22, nome, 16, "end", "bold" if forte else "normal"),
                   retangulo(214, y, w, 32, AZUL if forte else CINZA),
                   texto(214 + w + 8, y + 22, valor, 16, peso="bold" if forte else "normal")]
    partes.append(texto(0, 386, "Os seis municípios com maior despesa total em saúde.", 14, cor=APOIO))
    return svg(640, 400, partes)


if __name__ == "__main__":
    for caminho, figura in {
        "aula-24/figuras/esboco-painel.svg": esboco_painel,
        "aula-36/figuras/mapa-do-semestre.svg": mapa_do_semestre,
        "aula-36/figuras/critica-antes.svg": critica_antes,
        "aula-36/figuras/critica-depois.svg": critica_depois,
    }.items():
        (RAIZ / "aulas" / caminho).write_text(figura(), encoding="utf-8")
        print("gerado:", caminho)
