"""Gera o programa de ensino da disciplina no modelo da UNIFAL-MG (PDF).

Uso:
    python scripts/programa_ensino.py [saida.pdf] [pasta-dos-logos]

O conteúdo segue o site da disciplina (cronograma, unidades, avaliação) e o
DECISOES.md. Os logos (brasão e marca da UNIFAL-MG) não ficam no repositório
público: o script os procura em estudo-professor/logos/ (pasta ignorada pelo
Git), com os nomes brasao.png e unifal.png. Sem os logos, o cabeçalho sai só
com o texto.

Requer: reportlab e a fonte DejaVu Sans.
"""

import sys
from pathlib import Path

from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "programa" / "programa-de-ensino.pdf"
LOGOS = Path(sys.argv[2]) if len(sys.argv) > 2 else RAIZ / "estudo-professor" / "logos"

FONTES = Path("/usr/share/fonts/truetype/dejavu")
pdfmetrics.registerFont(TTFont("DejaVu", str(FONTES / "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DejaVu-Bold", str(FONTES / "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold")

# ---------------------------------------------------------------- conteúdo

CABECALHO = [
    ("Turma: A - ICSA2002 Visualização de Dados (Data Visualization)", None),
    ("Curso: Bacharelado em Ciência de Dados · ICSA · campus Varginha", None),
    ("Carga Horária Total: 60h", "Ano / Semestre: 2027 / Primeiro"),
    ("Distribuição da Carga Horária: Teórica - 60h", None),
    ("Ementa: Definição e importância da Visualização. Abstração dos tipos de dados, "
     "marcas visuais e tarefas. Análise exploratória de dados. Visual encoding e design. "
     "Técnicas de interação. Narrativas (Data Storytelling).", None),
    ("Objetivo Geral: Ao final da disciplina, o discente estará apto a analisar, projetar, "
     "construir e criticar visualizações de dados estáticas e interativas, escolhendo "
     "abstrações, codificações visuais e interações adequadas aos dados, às tarefas e ao "
     "público, e a usá-las tanto na análise exploratória quanto na comunicação de resultados "
     "por meio de narrativas.", None),
    ("Metodologia de Ensino: Aulas teóricas e práticas no laboratório, com exposição dialogada, "
     "crítica de gráficos reais e programação em Python (pandas, seaborn, Plotly e Dash) em "
     "notebooks executados no Google Colab, sem necessidade de instalação. Três exercícios "
     "práticos individuais e um projeto final em grupo usam dados reais e abertos dos municípios "
     "do Sul/Sudoeste de Minas, ligados aos cursos do ICSA. Todo o material (cronograma, slides, "
     "notebooks e enunciados) fica disponível no site da disciplina "
     "(https://pagliares.github.io/visualizacao-de-dados/). Além das aulas, o discente reserva no "
     "mínimo 3h20 semanais de estudo em casa.", None),
    ("Competências: Compreender a visualização como ferramenta de análise e de comunicação de dados; "
     "fundamentar escolhas de projeto visual em princípios de percepção e de abstração de dados e "
     "tarefas; usar a visualização com integridade e responsabilidade, de forma acessível ao público.", None),
    ("Habilidades: Classificar dados e tarefas; escolher marcas, canais, arranjos e cores; conduzir "
     "a análise exploratória de um conjunto de dados real em Python; construir gráficos interativos, "
     "mapas e dashboards com visões coordenadas; criticar gráficos quanto à efetividade e à "
     "integridade; estruturar e apresentar uma narrativa com dados.", None),
    ("Observações: A disciplina é oferecida no 1º período e não supõe experiência prévia com "
     "programação; o mínimo de Python necessário é ensinado nas aulas 7 e 8. A prática usa Python "
     "(pandas, seaborn, Plotly e Dash) em vez da biblioteca D3, tema do livro de Murray, que fica "
     "como leitura opcional e é apresentada em demonstração na unidade 5. Justificativa: D3 exige "
     "JavaScript, HTML, CSS e SVG, o que desviaria o foco de uma turma iniciante; Python é a "
     "linguagem central do curso de Ciência de Dados, e Plotly e Dash cobrem os mesmos conceitos "
     "tratados por Murray (vínculo entre dados e elementos gráficos, escalas, eixos, interação e "
     "transições) com uma curva de aprendizado compatível com o 1º período. O livro de Murray é "
     "mantido na bibliografia básica, conforme a ementa.", None),
    ("Responsável: Rodrigo Martins Pagliares", None),
]

UNIDADES = [
    {
        "titulo": "UNIDADE I",
        "tema": "-ABERTURA: DEFINIÇÃO E IMPORTÂNCIA DA VISUALIZAÇÃO (aulas 1 e 2)",
        "conteudo": [
            "Apresentação do programa, do cronograma e do sistema de avaliação",
            "Configuração do ambiente de trabalho: Google Colab e Jupyter",
            "O que é visualização de dados e por que usá-la: visualização para análise e para comunicação",
            "Exemplos históricos: Snow, Minard e Nightingale",
            "O quarteto de Anscombe e os limites das estatísticas-resumo",
        ],
        "objetivos": [
            "O discente estará apto a definir visualização de dados e explicar sua importância para a análise e para a comunicação",
            "O discente estará apto a reconhecer situações em que a visualização revela padrões que as estatísticas-resumo escondem",
            "O discente estará apto a preparar o ambiente de trabalho (Google Colab ou Jupyter) usado na disciplina",
        ],
    },
    {
        "titulo": "UNIDADE II",
        "tema": "-ABSTRAÇÃO DOS TIPOS DE DADOS, MARCAS VISUAIS E TAREFAS (aulas 3 a 6)",
        "conteudo": [
            "Abstração de dados: tipos de conjunto de dados (tabelas, redes, campos e geometria) e de atributo (categórico, ordenado e quantitativo)",
            "Abstração de tarefas: ações e alvos",
            "Validação: o modelo aninhado em quatro níveis",
            "Marcas e canais: expressividade, efetividade e ranking de canais; os experimentos de Cleveland e McGill",
            "Percepção visual: processamento pré-atentivo, leis da Gestalt, lei de Weber e separabilidade de canais",
        ],
        "objetivos": [
            "O discente estará apto a classificar conjuntos de dados e atributos segundo a abstração de dados",
            "O discente estará apto a descrever tarefas de visualização em termos de ações e alvos",
            "O discente estará apto a escolher canais visuais adequados a cada tipo de atributo, com base nos princípios de expressividade e efetividade",
            "O discente estará apto a aplicar princípios de percepção visual ao projeto de uma visualização",
            "O discente estará apto a usar o modelo aninhado para identificar ameaças à validade de uma visualização",
        ],
    },
    {
        "titulo": "UNIDADE III",
        "tema": "-FERRAMENTAL E ANÁLISE EXPLORATÓRIA DE DADOS (aulas 7 a 14)",
        "conteudo": [
            "Primeiros passos em Python: notebooks, variáveis, tipos e listas",
            "Python: dicionários, funções, decisões, repetição e uso de bibliotecas",
            "A biblioteca pandas: DataFrame, leitura de arquivos CSV, seleção e filtragem",
            "Gráficos com seaborn: mapeamento de colunas para marcas e canais; eixos e sistemas de coordenadas",
            "Análise exploratória de distribuições: estatísticas-resumo, histograma, densidade, boxplot e violino; a abordagem de Tukey",
            "Análise exploratória de relações: dispersão, correlação, matriz de dispersão e séries temporais; o paradoxo de Simpson",
            "Qualidade e transformação dos dados: dados faltantes, outliers, escala logarítmica, agrupamento e agregação; viés de seleção",
            "Gráficos interativos com Plotly Express",
        ],
        "objetivos": [
            "O discente estará apto a escrever programas simples em Python para ler, filtrar e agregar dados com pandas",
            "O discente estará apto a produzir gráficos estáticos com seaborn e interativos com Plotly Express",
            "O discente estará apto a conduzir a análise exploratória de um conjunto de dados real, examinando distribuições, relações, dados faltantes e outliers",
            "O discente estará apto a reconhecer armadilhas comuns da análise exploratória, como o paradoxo de Simpson e o viés de seleção",
        ],
    },
    {
        "titulo": "UNIDADE IV",
        "tema": "-VISUAL ENCODING E DESIGN (aulas 15 a 21 e 25)",
        "conteudo": [
            "Arranjo de dados tabulares: barras, pontos, mapas de calor, barras empilhadas, proporções, coordenadas paralelas e layouts radiais",
            "Regras de design e integridade gráfica: 3D injustificado, olhos acima da memória, fator de mentira, razão dados-tinta, tinta proporcional e eixos truncados; crítica de gráficos reais",
            "Cor: luminância, saturação e matiz; mapas de cor categóricos, sequenciais e divergentes",
            "Cor com propósito: daltonismo, acessibilidade e paletas no Plotly e no seaborn",
            "Dados espaciais: mapas geográficos, mapas coropléticos e projeções",
            "Campos espaciais: campos escalares e vetoriais, isolinhas, mapas de calor, glifos e linhas de fluxo",
            "Redes e árvores: diagramas nó-aresta, matriz de adjacência, treemaps e sunburst",
        ],
        "objetivos": [
            "O discente estará apto a escolher o arranjo visual adequado aos dados e às tarefas",
            "O discente estará apto a criticar gráficos quanto à efetividade e à integridade, e a propor melhorias",
            "O discente estará apto a escolher mapas de cor adequados ao tipo de atributo e acessíveis a pessoas com daltonismo",
            "O discente estará apto a construir um mapa coroplético a partir de uma malha geográfica e de uma tabela de indicadores",
            "O discente estará apto a representar redes e hierarquias com as técnicas adequadas",
        ],
    },
    {
        "titulo": "UNIDADE V",
        "tema": "-TÉCNICAS DE INTERAÇÃO (aulas 26 a 29)",
        "conteudo": [
            "Manipular a visão: mudar, selecionar e navegar; o primeiro aplicativo em Dash (layout, componentes e callbacks)",
            "Múltiplas visões: justaposição, small multiples, brushing e linking; callbacks encadeados no Dash",
            "Redução de dados: filtragem e agregação de itens e atributos; filtros dinâmicos",
            "Foco e contexto: fisheye, distorção e zoom semântico; demonstração da biblioteca D3",
        ],
        "objetivos": [
            "O discente estará apto a escolher técnicas de interação adequadas às tarefas do usuário",
            "O discente estará apto a construir um dashboard em Dash com filtros e visões coordenadas",
            "O discente estará apto a aplicar técnicas de redução de dados e de foco e contexto para lidar com grandes volumes de dados",
        ],
    },
    {
        "titulo": "UNIDADE VI",
        "tema": "-NARRATIVAS (DATA STORYTELLING) E PROJETO FINAL (aulas 30 a 36)",
        "conteudo": [
            "Do gráfico à mensagem: contexto e público, escolha do visual, eliminação de entulho e foco da atenção; títulos e anotações",
            "Estrutura narrativa: o arco narrativo, gêneros de visualização narrativa e estudos de caso",
            "Projeto final em grupo: dashboard com narrativa a partir de dados abertos do Sul/Sudoeste de Minas (proposta, protótipo, oficina e apresentação)",
            "Retrospectiva do semestre",
        ],
        "objetivos": [
            "O discente estará apto a adaptar uma visualização ao contexto e ao público, destacando a mensagem principal",
            "O discente estará apto a estruturar uma narrativa com dados, com título, anotações e ordem de leitura",
            "O discente estará apto a planejar, construir e apresentar, em grupo, um dashboard interativo com narrativa",
        ],
    },
]

BIB_BASICA = [
    "MUNZNER, Tamara. Visualization analysis and design. Boca Raton: CRC Press, 2015. 404 p. (A K Peters Visualization Series). ISBN 978-1466508910.",
    "WARE, Colin. Information visualization: perception for design. 3. ed. San Francisco (CA): Morgan Kaufmann/Elsevier, 2013. 512 p. ISBN 978-0-12-381464-7.",
    "MURRAY, Scott. Interactive data visualization for the web: an introduction to designing with D3. 2. ed. Sebastopol: O'Reilly Media, 2017. 474 p. ISBN 9781491921289.",
]

BIB_COMPLEMENTAR = [
    "CAIRO, Alberto. The functional art: an introduction to information graphics and visualization. Berkeley: New Riders, 2012.",
    "KNAFLIC, Cole Nussbaumer. Storytelling com dados: um guia de visualização de dados para profissionais de negócios. Tradução de Bruno Contro. 1. ed. Rio de Janeiro: Alta Books, 2019. ISBN 978-855080468.",
    "TELEA, Alexandru C. Data visualization: principles and practice. 2. ed. A K Peters, 2015.",
    "DUARTE, Nancy. Data story: explique dados e inspire ações por meio de histórias. Rio de Janeiro: Alta Books, 2021.",
    "STRACHNYI, Kate. A cor dos dados: um guia para o uso de cores em storytelling de dados. 1. ed. São Paulo: Novatec, 2023.",
]

AVALIACAO = [
    ("Prova 1 (Unidades I a IV, aulas 2 a 21)", "26/05/2027", "10.0", "0.30"),
    ("Prova 2 (Unidades IV a VI, aulas 24 a 32)", "02/07/2027", "10.0", "0.30"),
    ("Exercícios práticos individuais (três)", "05/05, 04/06 e 25/06/2027", "10.0", "0.20"),
    ("Projeto final em grupo: dashboard com narrativa", "06/07 e 07/07/2027", "10.0", "0.20"),
    ("Prova Especial", "06/07/2027", "", ""),
]

NOTAS_AVALIACAO = [
    "1) As datas de entrega dos trabalhos e as datas de realização das avaliações e respectivos "
    "conteúdos cobrados poderão ser modificadas em comum acordo com os discentes.",
    "2) O discente que não obtiver nota mínima 6,0 terá direito ao Instrumento de Recuperação de "
    "Aprendizagem, com previsão de ser aplicado em 09/07/2027. A prova abrangerá "
    "todo o conteúdo desenvolvido ao longo do semestre. A nota final corresponderá à maior entre:",
]

APROVACAO = "Aprovado ad referendum do Colegiado do Curso em ____/____/________."

# ----------------------------------------------------------------- estilos

CORPO = ParagraphStyle("corpo", fontName="DejaVu", fontSize=8.6, leading=11.2)
CELULA = ParagraphStyle("celula", parent=CORPO, alignment=TA_JUSTIFY)
ITEM = ParagraphStyle("item", parent=CORPO, spaceAfter=2.5)
TITULO = ParagraphStyle("titulo", parent=CORPO, fontName="DejaVu-Bold", alignment=TA_CENTER,
                        spaceBefore=10, spaceAfter=10)
NOTA = ParagraphStyle("nota", parent=CORPO, alignment=TA_JUSTIFY, spaceAfter=6)
MINI = ParagraphStyle("mini", parent=CORPO, fontSize=5.5, leading=7)

MARGEM_TOPO = 50 * mm


def cabecalho_rodape(c, pagina, total):
    largura, altura = A4
    brasao, unifal = LOGOS / "brasao.png", LOGOS / "unifal.png"
    if brasao.exists():
        c.drawImage(str(brasao), 18 * mm, altura - 41 * mm, 26 * mm, 26 * mm, mask="auto")
    if unifal.exists():
        c.drawImage(str(unifal), largura - 44 * mm, altura - 41 * mm, 26 * mm, 21 * mm, mask="auto")
    meio = largura / 2
    c.setFont("DejaVu-Bold", 7.5)
    c.drawCentredString(meio, altura - 15 * mm, "SERVIÇO PÚBLICO FEDERAL - MINISTÉRIO DA EDUCAÇÃO")
    c.setFont("DejaVu-Bold", 11)
    c.drawCentredString(meio, altura - 20.5 * mm, "UNIVERSIDADE FEDERAL DE ALFENAS")
    c.setFont("DejaVu", 6.5)
    c.drawCentredString(meio, altura - 25 * mm, "Rua Gabriel Monteiro da Silva, 700. Alfenas, MG. CEP 37130-001")
    c.drawCentredString(meio, altura - 28 * mm, "Telefone: (35) 3701-9000")
    c.setFont("DejaVu-Bold", 11)
    c.drawCentredString(meio, altura - 37 * mm, "PROGRAMA DE ENSINO DE DISCIPLINA")
    c.setFont("DejaVu", 6.5)
    c.drawRightString(largura - 20 * mm, 12 * mm, f"Página {pagina} de {total}")


class CanvasNumerado(rl_canvas.Canvas):
    """Canvas que conhece o total de páginas para escrever "Página x de y"."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._paginas = []

    def showPage(self):
        self._paginas.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._paginas)
        for estado in self._paginas:
            self.__dict__.update(estado)
            cabecalho_rodape(self, self._pageNumber, total)
            super().showPage()
        super().save()


# --------------------------------------------------------------- montagem

def tabela_cabecalho(largura):
    linhas, estilos = [], []
    for i, (esq, dir_) in enumerate(CABECALHO):
        if dir_ is None:
            linhas.append([Paragraph(esq, CELULA), ""])
            estilos.append(("SPAN", (0, i), (1, i)))
        else:
            linhas.append([Paragraph(esq, CELULA), Paragraph(dir_, CELULA)])
    t = Table(linhas, colWidths=[largura * 0.55, largura * 0.45])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.6, "black"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        *estilos,
    ]))
    return t


def tabela_avaliacao(largura):
    dados = [["", "Data", "Valor", "Peso"]] + [list(l) for l in AVALIACAO]
    dados = [[Paragraph(c, CORPO) if j == 0 else c for j, c in enumerate(l)] for l in dados]
    t = Table(dados, colWidths=[largura * 0.50, largura * 0.26, largura * 0.12, largura * 0.12])
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.6, "black"),
        ("FONT", (0, 0), (-1, -1), "DejaVu", 8.6),
        ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return t


def montar():
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(SAIDA), pagesize=A4, topMargin=MARGEM_TOPO, bottomMargin=20 * mm,
        leftMargin=20 * mm, rightMargin=20 * mm,
        title="Programa de Ensino · ICSA2002 Visualização de Dados · 2027/01",
        author="Rodrigo Martins Pagliares",
    )
    w = doc.width
    h = [tabela_cabecalho(w), Paragraph("CONTEÚDO PROGRAMÁTICO", TITULO)]

    for u in UNIDADES:
        bloco_unidade = [Paragraph(u["titulo"], TITULO), Paragraph(u["tema"], ITEM)]
        h.append(KeepTogether(bloco_unidade + [Paragraph("-" + x, ITEM) for x in u["conteudo"][:1]]))
        h += [Paragraph("-" + x, ITEM) for x in u["conteudo"][1:]]
        h.append(Spacer(1, 6))
        objetivos = [Paragraph("OBJETIVOS ESPECÍFICOS:", ITEM)]
        objetivos += [Paragraph("-" + x, ITEM) for x in u["objetivos"]]
        h.append(KeepTogether(objetivos[:2]))
        h += objetivos[2:]

    h.append(KeepTogether([Paragraph("BIBLIOGRAFIA BÁSICA", TITULO)]
                          + [Paragraph(x, ITEM) for x in BIB_BASICA]))
    h.append(KeepTogether([Paragraph("BIBLIOGRAFIA COMPLEMENTAR", TITULO)]
                          + [Paragraph(x, ITEM) for x in BIB_COMPLEMENTAR[:1]]))
    h += [Paragraph(x, ITEM) for x in BIB_COMPLEMENTAR[1:]]

    h.append(KeepTogether([
        Paragraph("SISTEMA DE AVALIAÇÃO", TITULO),
        tabela_avaliacao(w),
        Spacer(1, 2),
        Paragraph("(*) Datas de avaliação sujeitas à alteração posterior. Os exercícios são entregues "
                  "nas aulas 17, 25 e 31; o projeto é apresentado nas aulas 34 e 35.", MINI),
        Spacer(1, 8),
    ]))
    h += [Paragraph(x, NOTA) for x in NOTAS_AVALIACAO]
    h += [Paragraph("a) a nota obtida no semestre; ou", CORPO),
          Paragraph("b) a média simples entre a nota do semestre e a nota da recuperação.", CORPO),
          Spacer(1, 14),
          Paragraph(APROVACAO, ParagraphStyle("aprov", parent=CORPO, alignment=TA_CENTER))]

    doc.build(h, canvasmaker=CanvasNumerado)
    print(f"PDF gerado: {SAIDA}")


if __name__ == "__main__":
    montar()
