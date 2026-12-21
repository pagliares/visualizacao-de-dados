"""Gera o mapa mental do capítulo 2 da Munzner (abstração de dados), em SVG.

Resumo visual do capítulo numa tela só, usado no fim dos slides e na página
da aula 03. Partiu de um mapa em inglês enviado pelo professor, traduzido,
com o selo da seção do livro em cada ramo e com a semântica (§2.6) acrescentada.

Uso:   python3 scripts/gerar_mapa_mental_cap2.py
Saída: aulas/aula-03/figuras/mapa-mental-cap2.svg

As larguras dos rótulos são medidas com a fonte Inter (Pillow), para que cada
coluna da árvore comece logo depois do rótulo mais longo da coluna anterior.
Se a fonte não estiver instalada, usa uma estimativa.
"""
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent / "aulas" / "aula-03" / "figuras" / "mapa-mental-cap2.svg"

FONTE = "Inter, 'Source Sans Pro', 'Helvetica Neue', Arial, sans-serif"
TEXTO = "#1f2937"
SELO = "#8a8f98"
FUNDO = "#ffffff"
CENTRO = "#1c0f33"  # mesmo roxo-noite do menu do site

# (rótulo, seção, filhos). A seção vai num selo cinza depois do rótulo.
DIREITA = [
    ("Tipos de dados", "§2.3", "#2563eb", [
        ("Itens", "", []),
        ("Atributos", "", []),
        ("Links", "", []),
        ("Posições", "", []),
        ("Grades", "", []),
    ]),
    ("Tipos de atributo", "§2.5", "#7c3aed", [
        ("Categórico", "§2.5.1", []),
        ("Ordenado", "§2.5.2", [
            ("Ordinal", "", []),
            ("Quantitativo", "", []),
            ("Direção de ordenação", "§2.5.2.1–2", [
                ("Sequencial", "", []),
                ("Divergente", "", []),
                ("Cíclico", "", []),
            ]),
        ]),
        ("Hierárquico", "§2.5.3", []),
    ]),
]

ESQUERDA = [
    ("Tipos de dataset", "§2.4", "#0d9488", [
        ("Tabelas", "§2.4.1", []),
        ("Redes e árvores", "§2.4.2", []),
        ("Campos", "§2.4.3", []),
        ("Geometria", "§2.4.4", []),
        ("Outras coleções", "§2.4.5", [
            ("Agrupamentos", "", []),
            ("Conjuntos", "", []),
            ("Listas", "", []),
        ]),
    ]),
    ("Disponibilidade", "§2.4.6", "#d97706", [
        ("Estática: arquivo", "", []),
        ("Dinâmica: fluxo", "", []),
    ]),
    ("Semântica", "§2.6", "#db2777", [
        ("Chave e valor", "§2.6.1", [
            ("Chave", "", []),
            ("Valor", "", []),
        ]),
        ("Temporal", "§2.6.2", [
            ("Atributo temporal", "", []),
            ("Dados que variam no tempo", "", []),
        ]),
    ]),
]

TAM = {0: 19, 1: 15.5, 2: 14.5, 3: 14}       # tamanho da fonte por nível
PESO = {0: 700, 1: 500, 2: 400, 3: 400}
TRACO = {0: 5, 1: 2.4, 2: 1.6, 3: 1.2}      # espessura da ligação que chega ao nível
TAM_SELO = 12
PASSO = 34          # distância vertical entre folhas
ENTRE_RAMOS = 22    # espaço extra entre ramos principais
FOLGA = 18          # espaço horizontal entre o fim de um rótulo e a coluna seguinte
RX, RY = 112, 50    # elipse central

try:
    from PIL import ImageFont
    _fontes = {}

    def largura(texto, tam, peso):
        arq = "/usr/share/fonts/opentype/inter/Inter-%s.otf" % (
            "Bold" if peso >= 700 else "Medium" if peso >= 500 else "Regular")
        chave = (arq, tam)
        if chave not in _fontes:
            _fontes[chave] = ImageFont.truetype(arq, int(round(tam * 10)))
        return _fontes[chave].getlength(texto) / 10
except Exception:  # sem Pillow ou sem a fonte
    def largura(texto, tam, peso):
        return len(texto) * tam * (0.6 if peso >= 600 else 0.55)


def larg_rotulo(no, nivel):
    rot, sec = no[0], no[1]
    w = largura(rot, TAM[nivel], PESO[nivel])
    if sec:
        w += 6 + largura(sec, TAM_SELO, 400)
    return w


def folhas(no):
    filhos = no[-1]
    return 1 if not filhos else sum(folhas(f) for f in filhos)


def posicionar_y(ramos, y0):
    """Atribui y às folhas em sequência; nós internos ficam na média dos filhos."""
    pos = {}
    y = [y0]

    def visita(no, nivel, caminho):
        filhos = no[-1]
        if not filhos:
            pos[caminho] = y[0]
            y[0] += PASSO
        else:
            ys = [visita(f, nivel + 1, caminho + (i,)) for i, f in enumerate(filhos)]
            pos[caminho] = (ys[0] + ys[-1]) / 2
        return pos[caminho]

    for i, r in enumerate(ramos):
        visita(r, 0, (i,))
        y[0] += ENTRE_RAMOS
    return pos


def larguras_colunas(ramos):
    cols = {}

    def visita(no, nivel):
        cols[nivel] = max(cols.get(nivel, 0), larg_rotulo(no, nivel))
        for f in no[-1]:
            visita(f, nivel + 1)

    for r in ramos:
        visita(r, 0)
    return cols


def altura(ramos):
    return sum(folhas(r) for r in ramos) * PASSO + (len(ramos) - 1) * ENTRE_RAMOS


def curva(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    return f"M{x1:.1f} {y1:.1f} C{mx:.1f} {y1:.1f} {mx:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"


def desenhar_lado(ramos, lado, cx, cy, topo):
    """lado = +1 (direita) ou -1 (esquerda). Devolve (elementos, x extremo)."""
    pos = posicionar_y(ramos, topo)
    cols = larguras_colunas(ramos)
    # x inicial de cada coluna (borda do rótulo mais próxima do centro)
    x_col = {0: cx + lado * (RX + 50)}
    for n in range(1, max(cols) + 1):
        x_col[n] = x_col[n - 1] + lado * (cols[n - 1] + FOLGA + 14)
    extremo = x_col[max(cols)] + lado * cols[max(cols)]

    linhas, textos = [], []

    def rotulo(no, nivel, x, y, cor):
        rot, sec = no[0], no[1]
        w = larg_rotulo(no, nivel)
        x_ini = x if lado > 0 else x - w
        cor_txt = cor if nivel <= 1 else TEXTO
        if nivel == 0:
            cor_txt = cor
        t = (f'<text x="{x_ini:.1f}" y="{y - 5:.1f}" font-size="{TAM[nivel]}" '
             f'font-weight="{PESO[nivel]}" fill="{cor_txt}">{rot}')
        if sec:
            t += f'<tspan dx="6" font-size="{TAM_SELO}" font-weight="400" fill="{SELO}">{sec}</tspan>'
        t += "</text>"
        textos.append(t)
        # sublinhado que leva a ligação até o fim do rótulo
        x_fim = x + lado * w
        linhas.append(f'<path d="M{x:.1f} {y:.1f} H{x_fim:.1f}" stroke="{cor}" '
                      f'stroke-width="{TRACO[nivel]}"/>')
        return x_fim

    def visita(no, nivel, caminho, x_pai, y_pai, cor):
        y = pos[caminho]
        x = x_col[nivel]
        linhas.append(f'<path d="{curva(x_pai, y_pai, x, y)}" stroke="{cor}" '
                      f'stroke-width="{TRACO[nivel]}"/>')
        x_fim = rotulo(no, nivel, x, y, cor)
        for i, f in enumerate(no[-1]):
            visita(f, nivel + 1, caminho + (i,), x_fim, y, cor)

    for i, r in enumerate(ramos):
        cor = r[2]
        no = (r[0], r[1], r[3])
        y = pos[(i,)]
        # sai da borda da elipse, na altura proporcional
        dy = max(-RY * 0.8, min(RY * 0.8, (y - cy) * 0.35))
        x0 = cx + lado * RX * (1 - (dy / RY) ** 2) ** 0.5
        visita(no, 0, (i,), x0, cy + dy, cor)

    return linhas, textos, extremo


def ramos_normalizados(ramos):
    def norm(no):
        return (no[0], no[1], [norm(f) for f in no[2]])
    return [(r[0], r[1], r[2], [norm(f) for f in r[3]]) for r in ramos]


def main():
    dir_, esq = ramos_normalizados(DIREITA), ramos_normalizados(ESQUERDA)
    margem = 28
    h = max(altura(dir_), altura(esq)) + 2 * margem + 30
    cy = h / 2
    # primeiro desenha com cx = 0 para descobrir a largura de cada lado
    _, _, ext_esq = desenhar_lado(esq, -1, 0, cy, 0)
    _, _, ext_dir = desenhar_lado(dir_, +1, 0, cy, 0)
    cx = -ext_esq + margem
    w = cx + ext_dir + margem

    top_dir = cy - altura(dir_) / 2 + 10
    top_esq = cy - altura(esq) / 2 + 10
    l1, t1, _ = desenhar_lado(esq, -1, cx, cy, top_esq)
    l2, t2, _ = desenhar_lado(dir_, +1, cx, cy, top_dir)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
        f'width="{w:.0f}" height="{h:.0f}" font-family="{FONTE}" role="img" '
        f'aria-labelledby="titulo desc">',
        '<title id="titulo">Mapa mental do capítulo 2 de Munzner: abstração de dados</title>',
        '<desc id="desc">Cinco ramos saem do centro. Tipos de dados (§2.3): itens, atributos, links, '
        'posições e grades. Tipos de atributo (§2.5): categórico; ordenado, que se divide em ordinal '
        'e quantitativo e tem direção de ordenação sequencial, divergente ou cíclica; hierárquico. '
        'Tipos de dataset (§2.4): tabelas, redes e árvores, campos, geometria e outras coleções '
        '(agrupamentos, conjuntos, listas). Disponibilidade (§2.4.6): estática ou dinâmica. '
        'Semântica (§2.6): chave e valor; temporal.</desc>',
        f'<rect width="100%" height="100%" rx="14" fill="{FUNDO}"/>',
        '<g fill="none" stroke-linecap="round" stroke-linejoin="round">',
        *l1, *l2,
        '</g>',
        *t1, *t2,
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{RX}" ry="{RY}" fill="{CENTRO}"/>',
        f'<text x="{cx:.1f}" y="{cy - 4:.1f}" text-anchor="middle" fill="#ffffff" '
        f'font-size="19" font-weight="700">Abstração de dados</text>',
        f'<text x="{cx:.1f}" y="{cy + 18:.1f}" text-anchor="middle" fill="#2ec4b6" '
        f'font-size="12.5" font-weight="600" letter-spacing="0.08em">MUNZNER · CAP. 2</text>',
        '</svg>',
    ]
    SAIDA.write_text("\n".join(svg) + "\n", encoding="utf-8")
    print(f"{SAIDA} ({w:.0f} × {h:.0f})")


if __name__ == "__main__":
    main()
