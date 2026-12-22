"""Gera as figuras próprias sobre foco da atenção, em SVG, só com a biblioteca padrão.

As ideias são do capítulo 4 de C. N. Knaflic, *Storytelling with Data*. Os dados
são os do Sul de Minas, em dados/ (IBGE e Tesouro Nacional/SICONFI).

1. aulas/aula-17/figuras/legenda-ou-rotulo.svg: legenda separada x rótulo na linha.
2. aulas/aula-19/figuras/arco-iris-ou-um-matiz.svg: ideia da Fig. 4.15.
3. aulas/aula-19/figuras/daltonismo-pares-de-cores.svg: verde e vermelho x azul e
   laranja, com simulação de deuteranopia (Machado, Oliveira e Fernandes, 2009).
4. aulas/aula-31/figuras/foco-em-quatro-passos.svg: ideia das Figs. 4.11 a 4.14.
5. aulas/aula-31/figuras/um-grafico-duas-historias.svg: ideia das Figs. 4.7 a 4.9.

Uso: python3 scripts/gerar_figuras_atencao.py
"""
import csv
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTE = 'font-family="Source Sans Pro, Helvetica, Arial, sans-serif"'
TEXTO, APOIO, CINZA, CINZA_CLARO = "#333333", "#666666", "#b5bac1", "#dfe2e6"
AZUL, LARANJA = "#257de0", "#f47230"
ANOS = list(range(2015, 2025))


# ---------- dados ----------

def ler(nome):
    with open(RAIZ / "dados" / nome, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def despesas_por_funcao():
    """Soma por função e ano, em bilhões de reais. Varginha fica fora porque
    declarou valores errados em 2022 e 2023 (ver dados/README.md)."""
    soma = defaultdict(float)
    for linha in ler("despesas_funcao_sul_de_minas_2015_2024.csv"):
        if linha["municipio"] != "Varginha":
            soma[linha["funcao"], int(linha["ano"])] += float(linha["despesa_empenhada_reais"]) / 1e9
    return soma


def cafe_por_ano():
    """{ano: [(toneladas, município, microrregião), ...]}, do maior para o menor."""
    anos = defaultdict(list)
    for linha in ler("cafe_sul_de_minas_2000_2024.csv"):
        if linha["quantidade_t"]:
            anos[int(linha["ano"])].append(
                (float(linha["quantidade_t"]), linha["municipio"], linha["microrregiao"]))
    return {ano: sorted(itens, reverse=True) for ano, itens in anos.items()}


# ---------- desenho ----------

def svg(largura, altura, partes):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" '
            f'width="{largura}" height="{altura}">\n' + "\n".join(partes) + "\n</svg>\n")


def texto(x, y, conteudo, tamanho=15, ancora="start", peso="normal", cor=TEXTO):
    return (f'<text x="{x:.1f}" y="{y:.1f}" {FONTE} font-size="{tamanho}" font-weight="{peso}" '
            f'text-anchor="{ancora}" fill="{cor}">{conteudo}</text>')


def retangulo(x, y, w, h, cor, raio=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{raio}" fill="{cor}"/>'


def virgula(valor, casas=1):
    return f"{valor:.{casas}f}".replace(".", ",")


class Painel:
    """Área de um gráfico de linhas com x = ano e y de 0 a 5 bilhões."""

    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = x, y, w, h

    def px(self, ano):
        return self.x + self.w * (ano - ANOS[0]) / (ANOS[-1] - ANOS[0])

    def py(self, valor):
        return self.y + self.h * (1 - valor / 5)

    def eixos(self, cor_texto):
        partes = []
        for v in range(6):
            partes.append(f'<line x1="{self.x}" x2="{self.x + self.w}" y1="{self.py(v):.1f}" '
                          f'y2="{self.py(v):.1f}" stroke="{CINZA_CLARO}" stroke-width="1"/>')
            partes.append(texto(self.x - 8, self.py(v) + 5, v, 13, "end", cor=cor_texto))
        for ano in (2015, 2018, 2021, 2024):
            partes.append(texto(self.px(ano), self.y + self.h + 19, ano, 13, "middle", cor=cor_texto))
        return partes

    def linha(self, valores, cor, espessura):
        pontos = " ".join(f"{self.px(a):.1f},{self.py(v):.1f}" for a, v in zip(ANOS, valores))
        return (f'<polyline points="{pontos}" fill="none" stroke="{cor}" '
                f'stroke-width="{espessura}" stroke-linejoin="round" stroke-linecap="round"/>')

    def ponto(self, ano, valor, cor):
        return (f'<circle cx="{self.px(ano):.1f}" cy="{self.py(valor):.1f}" r="5" fill="{cor}" '
                f'stroke="#ffffff" stroke-width="1.5"/>')


# ---------- figuras ----------

def legenda_ou_rotulo():
    soma = despesas_por_funcao()
    # Ordem fixa das cores: a do gráfico, de cima para baixo.
    cores = {"Saúde": "#257de0", "Educação": "#f47230", "Administração": "#00b894",
             "Previdência Social": "#f2a600", "Cultura": "#ee7fac"}
    partes = []
    for x0, titulo in ((30, "Legenda separada"), (570, "Rótulo na própria linha")):
        p = Painel(x0, 62, 300, 300)
        partes += [texto(x0 - 18, 20, titulo, 18, peso="bold"),
                   texto(x0 - 18, 42, "Despesa, em R$ bilhões", 14, cor=APOIO)]
        partes += p.eixos(APOIO)
        for funcao, cor in cores.items():
            partes.append(p.linha([soma[funcao, a] for a in ANOS], cor, 3))
        if x0 == 30:
            for i, funcao in enumerate(sorted(cores)):
                y = 130 + 30 * i
                partes += [retangulo(365, y - 11, 14, 14, cores[funcao], 2),
                           texto(387, y + 1, funcao, 15)]
        else:
            for funcao, cor in cores.items():
                y = p.py(soma[funcao, 2024])
                # Rótulo em cor de texto, com um ponto na cor da linha.
                partes += [p.ponto(2024, soma[funcao, 2024], cor),
                           texto(p.x + p.w + 12, y + (1 if funcao == "Previdência Social" else 6),
                                 funcao, 15)]
    return svg(1010, 390, partes)


def arco_iris_ou_um_matiz():
    cafe = cafe_por_ano()
    posicao = {(ano, m): i + 1 for ano in ANOS for i, (_, m, _) in enumerate(cafe[ano])}
    nomes = {m for (_, m) in posicao}
    media = {m: sum(posicao.get((a, m), 999) for a in ANOS) / len(ANOS) for m in nomes}
    escolhidos = sorted(nomes, key=media.get)[:8]
    arco = ["#e53935", "#fb8c00", "#fdd835", "#9ccc65", "#2e9e44", "#26a69a", "#1e88e5",
            "#1a3fa0", "#b39ddb", "#7b1fa2"]
    um_matiz = ["#0f4a96", "#257de0", "#6aabf1", "#b6d5f8", "#f1f3f5"]
    lado_x, lado_y = 34, 34
    partes = []
    for x0, titulo, cores in ((0, "Uma cor para cada posição", arco),
                              (575, "Um matiz: quanto mais escuro, melhor a posição", um_matiz)):
        xg = x0 + 192
        partes.append(texto(x0, 20, titulo, 18, peso="bold"))
        for j, ano in enumerate(ANOS):
            partes.append(texto(xg + lado_x * (j + 0.5), 52, f"{ano % 100}", 13, "middle", cor=APOIO))
        for i, m in enumerate(escolhidos):
            y = 60 + lado_y * i
            partes.append(texto(xg - 10, y + 22, m, 15, "end"))
            for j, ano in enumerate(ANOS):
                pos = posicao[ano, m]
                k = min(pos, len(cores)) - 1
                partes.append(retangulo(xg + lado_x * j + 1, y + 1, lado_x - 2, lado_y - 2, cores[k], 2))
                if cores is arco:
                    claro = k in (0, 4, 5, 6, 7, 9)
                else:
                    claro = k < 2
                partes.append(texto(xg + lado_x * (j + 0.5), y + 22, pos, 14, "middle",
                                    cor="#ffffff" if claro else TEXTO))
    return svg(1112, 340, partes)


def deuteranopia(cor):
    """Simula deuteranopia (Machado, Oliveira e Fernandes, 2009, severidade 1,0)."""
    matriz = ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413),
              (-0.011820, 0.042940, 0.968881))
    rgb = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    novo = [min(1, max(0, sum(a * b for a, b in zip(linha, lin)))) for linha in matriz]
    srgb = [12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in novo]
    return "#" + "".join(f"{round(c * 255):02x}" for c in srgb)


def daltonismo():
    escolhidos = ["Extrema", "Machado", "Pouso Alegre", "Caxambu", "Campos Gerais", "Varginha"]
    taxa = {l["municipio"]: float(l["cresc_pop_2010_2022_pct_aa"])
            for l in ler("indicadores_sul_de_minas.csv")}
    partes = [texto(125, 20, "Visão típica", 17, "middle", "bold"),
              texto(385, 20, "Deuteranopia (simulação)", 17, "middle", "bold")]
    # O primeiro par é o verde e o vermelho padrão de várias bibliotecas de gráficos.
    for y0, sobe, desce, com_sinal, rotulo in (
            (62, "#2ca02c", "#d62728", False, "Verde e vermelho, só a cor"),
            (242, AZUL, LARANJA, True, "Azul e laranja, com o sinal escrito")):
        partes.append(texto(0, y0 - 10, rotulo, 15, cor=APOIO))
        for x0, ver in ((0, lambda c: c), (260, deuteranopia)):
            for i, m in enumerate(escolhidos):
                x, y = x0 + 125 * (i % 2), y0 + 44 * (i // 2)
                partes.append(retangulo(x, y, 121, 40, ver(sobe if taxa[m] > 0 else desce), 4))
                sinal = ("+ " if taxa[m] > 0 else "− ") if com_sinal else ""
                partes.append(texto(x + 60.5, y + 25, sinal + m, 14, "middle", "bold", "#ffffff"))
    return svg(510, 385, partes)


def foco_em_quatro_passos():
    soma = despesas_por_funcao()
    saude, educacao = ([soma[f, a] for a in ANOS] for f in ("Saúde", "Educação"))
    passos = [
        ("1. Tudo para o fundo", CINZA, 2, CINZA, 2, []),
        ("2. Os dados vêm para a frente", AZUL, 4.5, "#7d8590", 3, []),
        ("3. Rótulo em tudo: poluído", AZUL, 4.5, "#7d8590", 3, ANOS),
        ("4. Rótulo só onde importa", AZUL, 4.5, "#7d8590", 3, [2019, 2024]),
    ]
    partes = []
    for i, (titulo, cor_s, esp_s, cor_e, esp_e, rotulos) in enumerate(passos):
        x0, y0 = 530 * (i % 2), 262 * (i // 2)
        p = Painel(x0 + 22, y0 + 40, 385, 180)
        partes.append(texto(x0, y0 + 18, titulo, 18, peso="bold"))
        partes += p.eixos("#8a8f98")
        partes += [p.linha(educacao, cor_e, esp_e), p.linha(saude, cor_s, esp_s)]
        for ano in rotulos:
            for valores, cor, dy in ((saude, cor_s, -11), (educacao, cor_e, 21)):
                v = valores[ano - ANOS[0]]
                partes += [p.ponto(ano, v, cor),
                           texto(p.px(ano) + (13 if ano == ANOS[0] else 0), p.py(v) + dy, virgula(v), 14, "middle", "bold")]
        forte = i > 0
        for nome, v in (("Saúde", saude[-1]), ("Educação", educacao[-1])):
            partes.append(texto(p.x + p.w + 14, p.py(v) + 5, nome, 15,
                                peso="bold" if forte and nome == "Saúde" else "normal",
                                cor=TEXTO if forte else "#8a8f98"))
    return svg(1035, 510, partes)


def um_grafico_duas_historias():
    dez = cafe_por_ano()[2024][:10]
    acima = sum(t > 20000 for t, _, _ in dez)
    da_micro = sum(r == "Varginha" for _, _, r in dez)
    por_extenso = {4: "Quatro", 6: "Seis"}
    versoes = [
        (["Os dez maiores produtores", "de café em 2024"], lambda t, r: False),
        ([f"{por_extenso[acima]} municípios passaram", "de 20 mil toneladas"], lambda t, r: t > 20000),
        ([f"{por_extenso[da_micro]} dos dez são da", "microrregião de Varginha"], lambda t, r: r == "Varginha"),
    ]
    partes = []
    for i, (titulo, destaca) in enumerate(versoes):
        x0 = 362 * i
        for j, linha in enumerate(titulo):
            partes.append(texto(x0, 20 + 23 * j, linha, 19, peso="bold"))
        partes.append(texto(x0, 66, "Mil toneladas", 14, cor=APOIO))
        for k, (t, municipio, regiao) in enumerate(dez):
            y = 80 + 28 * k
            forte = destaca(t, regiao)
            w = 150 * t / dez[0][0]
            partes += [
                texto(x0 + 138, y + 16, municipio, 14, "end", "bold" if forte else "normal",
                      TEXTO if forte or i == 0 else "#7d8590"),
                retangulo(x0 + 146, y, w, 22, AZUL if forte else CINZA, 2),
                texto(x0 + 146 + w + 6, y + 16, virgula(t / 1000), 14, "start",
                      "bold" if forte else "normal", TEXTO if forte or i == 0 else "#7d8590")]
    return svg(1070, 365, partes)


if __name__ == "__main__":
    for caminho, conteudo in {
        "aula-17/figuras/legenda-ou-rotulo.svg": legenda_ou_rotulo(),
        "aula-19/figuras/arco-iris-ou-um-matiz.svg": arco_iris_ou_um_matiz(),
        "aula-19/figuras/daltonismo-pares-de-cores.svg": daltonismo(),
        "aula-31/figuras/foco-em-quatro-passos.svg": foco_em_quatro_passos(),
        "aula-31/figuras/um-grafico-duas-historias.svg": um_grafico_duas_historias(),
    }.items():
        destino = RAIZ / "aulas" / caminho
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(conteudo, encoding="utf-8")
        print(destino.relative_to(RAIZ))
