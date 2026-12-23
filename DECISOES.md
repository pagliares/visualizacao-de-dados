# Registro de decisões da disciplina

Decisões de planejamento da disciplina Visualização de Dados (2027/01), em ordem cronológica. Cada entrada traz a data, o que foi decidido e o motivo. Para mudar uma decisão, acrescente uma nova entrada que a substitua em vez de apagar a antiga.

Situação: **decidido** (vale para o semestre) ou **em avaliação** (pode mudar).

---

## 2026-12-18 · Carga horária e calendário

**Decidido.** São 30 aulas de 2 h (60 h), duas por semana, ao longo de 15 semanas.

- Aula 1: apresentação do programa.
- Aula 30: retrospectiva do semestre.
- Provas nas aulas 19 e 28.
- As datas reais dependem do calendário acadêmico de 2027/01, incluindo os feriados.

O cronograma aula a aula está em [cronograma.qmd](cronograma.qmd).

## 2026-12-18 · Livro-texto

**Em avaliação.** A princípio, Munzner (*Visualization analysis and design*) é a espinha dorsal teórica.

- Os slides da autora serão usados só para estudo próprio do professor, fora do repositório (pasta `estudo-professor/`, ignorada pelo Git).
- O pedido de permissão para usar os slides em aula será enviado à autora por e-mail só depois que o professor estudar o material e decidir usá-lo.
- Nenhum slide ou conteúdo adaptado de Munzner entra no repositório público. Apenas as figuras do livro são CC-BY-4.0 e podem ser usadas com atribuição.

## 2026-12-18 · Linguagem e ferramentas da prática

**Decidido.** A prática é em Python:

- pandas e seaborn na análise exploratória;
- Plotly nos gráficos interativos;
- Dash nos dashboards (exercício 3 e projeto final).

D3 aparece só como demonstração (aula 25), e o livro de Murray vira leitura opcional. Como Murray está na bibliografia básica da ementa, a troca precisa ser justificada no plano de ensino.

## 2026-12-18 · Material complementar

**Decidido.** Além da ementa, entram como complemento:

- Knaflic (*Storytelling com dados*), na unidade de storytelling;
- Ware (*Information visualization: perception for design*), em percepção e cor;
- Wilke (*Fundamentals of Data Visualization*), gratuito em <https://clauswilke.com/dataviz/>, como referência prática de tipos de gráfico.

## 2026-12-18 · Cursos da Udemy para estudo do professor

**Decidido.** Quatro cursos servem de preparação do professor. Por serem pagos, não aparecem como leitura obrigatória nas páginas dos alunos.

| Sigla | Curso | Uso |
|---|---|---|
| U1 | Data Science in Python: Data Prep & EDA (Maven Analytics) | pandas e EDA (aulas 7 a 11) |
| U2 | Python Dashboards with Plotly & Dash | Plotly e Dash (aulas 12 a 25) |
| U3 | Mastering Data Visualization | percepção, tipos de gráfico, cor, Tufte |
| U4 | Data storytelling baseado em Knaflic | storytelling (aulas 26 a 29) |

No curso de data storytelling, a preferência é pela versão em inglês, porque a versão em português é tradução.

## 2026-12-18 · Repositório e site

**Decidido.** Todo o conteúdo da disciplina (slides, notebooks, enunciados de exercícios e do projeto) fica centralizado neste repositório no GitHub.

- O site é feito em Quarto e publicado pelo GitHub Pages a cada push na `main`.
- Os slides são escritos em Quarto (reveal.js), versionáveis como o resto do material.
- Cada notebook tem um botão "Abrir no Colab", para os alunos rodarem sem instalar nada.

## 2026-12-18 · Terminologia: unidades em vez de blocos

**Decidido.** As partes da disciplina passam a se chamar **unidades** (por exemplo, "a disciplina se divide em seis unidades"), e não mais blocos. A numeração (Unidade 0 a Unidade 5) e os nomes de cada uma continuam os mesmos.

## 2026-12-18 · Numeração das unidades

**Decidido.** As unidades são numeradas de 1 a 6, e não de 0 a 5. Esta entrada substitui a numeração citada na entrada anterior.

| Unidade | Aulas | Tópico da ementa |
|---|:-:|---|
| 1. Abertura | 1–2 | Definição e importância da visualização |
| 2. Abstrações | 3–6 | Abstração de dados, marcas visuais e tarefas |
| 3. Ferramental e EDA | 7–12 | Análise exploratória de dados |
| 4. Encoding e design | 13–18, 21 | Visual encoding e design |
| 5. Interação | 22–25 | Técnicas de interação |
| 6. Storytelling e fechamento | 26–30 | Narrativas (data storytelling) |

## 2026-12-18 · Público-alvo

**Decidido.** A disciplina é para alunos do **primeiro período** do bacharelado em Ciência de Dados. O material não supõe experiência prévia com programação.

- Nenhum material compara Python com outra linguagem (por exemplo, Java).
- A aula 7 apresenta Python do zero: variáveis, tipos, listas, dicionários e funções, antes do pandas.

## 2026-12-18 · Aula de introdução ao Python

**Decidido.** Foi criada a aula 7, "Primeiros passos em Python", antes do pandas. Ela cobre só o mínimo para trabalhar com dados: Colab, variáveis, tipos, listas, dicionários, funções e bibliotecas. A lógica de programação fica com a disciplina de Fundamentos de Programação, que os alunos cursam ao mesmo tempo.

Para abrir espaço, as duas aulas de arranjo de tabelas viraram uma só (aula 14), porque parte do conteúdo delas já aparece em outras aulas (matriz de dispersão em EDA II, small multiples no seaborn e na aula 23). As aulas 8 a 13 andaram uma posição:

| Aula | Antes | Agora |
|:-:|---|---|
| 7 | Python e pandas | Primeiros passos em Python |
| 8 | Gráficos com seaborn | Python e pandas |
| 9 | EDA I: distribuições | Gráficos com seaborn |
| 10 | EDA II: relações | EDA I: distribuições |
| 11 | EDA III: qualidade e transformação | EDA II: relações |
| 12 | Plotly Express | EDA III: qualidade e transformação |
| 13 | Arranjo de tabelas I | Plotly Express |
| 14 | Arranjo de tabelas II | Arranjo de tabelas (I e II fundidas) |

As aulas 1 e 30, as provas (19 e 28) e as aulas de 15 em diante não mudaram. O exercício 1 continua com lançamento na aula 12 e entrega na aula 15. A unidade 3 passa a ir da aula 7 à 13, e a unidade 4, da 14 à 18, mais a 21.

Pendente: perguntar à professora de Fundamentos em que semana o Python começa, para alinhar o ritmo.

## 2026-12-18 · Autoria do material

**Decidido.** O nome do professor, Rodrigo Martins Pagliares, aparece no material da disciplina:

- rodapé de todas as páginas do site e tabela de informações gerais da página inicial;
- slide de título de todas as aulas;
- enunciados dos exercícios e do projeto final;
- primeira célula dos notebooks;
- README e LICENSE do repositório.

## 2026-12-18 · Datas do semestre

**Decidido.** O cronograma foi datado pelo calendário acadêmico 2027 da UNIFAL-MG (Deliberação aprovada em 5/10/2026), campus Varginha.

- Horário: quartas das 21h às 22h40 e sextas das 19h às 20h40, no Laboratório do Bloco B.
- Primeira aula em 3/3 e última em 9/7. O calendário fecha o semestre em 16/7, com notas até 15/7.
- Sem aula em 26/3 (Sexta-feira Santa), 21/4 (Tiradentes) e 28/5 (recesso didático após Corpus Christi). O feriado de São José (19/3) é só de Alfenas, e o de São Benedito (13/5) é só de Poços de Caldas, então não afetam Varginha.
- O calendário prevê, em Varginha, a terça 6/7 como reposição de sexta (e a segunda 5/7 como reposição de quinta).
- Com isso há 18 quartas e 18 sextas, ou 36 encontros, todos usados como aula (ver a entrada seguinte).

Pendente: confirmar com a coordenação se encerrar as aulas em 23/6 atende à carga horária, dado que o semestre de Varginha vai até 10/7.

## 2026-12-18 · Estilo: itens numerados sem marcador

**Decidido.** Em slides, páginas e documentos da disciplina, um item que já traz número próprio (por exemplo, "1.1 O panorama geral" ou "Seção 2.3") não leva marcador de lista. Lista numerada e lista com marcadores não se misturam no mesmo item.

- Para listar itens que já têm número, use linhas simples. No Quarto, use um bloco de linhas: cada linha começa com `| `.
- Se os itens não têm número próprio, escolha só uma forma: lista numerada (`1.`) ou lista com marcadores (`-`).
## 2026-12-18 · 18 semanas e 36 aulas

**Decidido.** Em Varginha o semestre tem 18 semanas letivas, e não 15. Esta entrada substitui a de carga horária (30 aulas em 15 semanas): são **36 aulas de 1h40** (2 horas-aula de 50 min), de 3/3 a 9/7. 36 × 1h40 = 60 h.

As 30 aulas anteriores continuam, na mesma ordem, e entram seis novas (as entradas anteriores citam a numeração antiga, de 30 aulas):

| Aula | Nova aula | Por quê |
|:-:|---|---|
| 8 | Python II: estruturas, funções e bibliotecas | A antiga aula 7 foi dividida em duas: a turma está começando a programar |
| 16 | Arranjo de tabelas II | As duas aulas de arranjo de tabelas, fundidas para caber em 15 semanas, voltam a ser duas |
| 21 | Campos espaciais | Isolinhas e campos vetoriais deixam de ser só uma visão geral dentro da aula de mapas |
| 22 | Revisão para a Prova 1 | Aula de exercícios antes da prova |
| 30 | Oficina do projeto | Acompanhamento dos grupos depois do protótipo |
| 35 | Apresentação dos projetos II | As apresentações passam a ocupar duas aulas |

Datas principais:

- Prova 1 na aula 23 (26/5), sobre as aulas 2 a 21. Prova 2 na aula 33 (2/7), sobre as aulas 24 a 32.
- Exercício 1: aulas 13 a 17 (16/4 a 5/5). Exercício 2: aulas 20 a 25 (14/5 a 4/6). Exercício 3: aulas 27 a 31 (11/6 a 25/6).
- Projeto: lançamento na aula 24 (2/6), proposta na 26 (9/6), protótipo na 29 (18/6), oficina na 30 (23/6) e apresentações nas aulas 34 e 35 (6/7 e 7/7).
- A aula 34 cai na terça 6/7, reposição de sexta prevista no calendário.

| Unidade | Aulas |
|---|:-:|
| 1. Abertura | 1–2 |
| 2. Abstrações | 3–6 |
| 3. Ferramental e EDA | 7–14 |
| 4. Encoding e design | 15–21, 25 |
| 5. Interação | 26–29 |
| 6. Storytelling e fechamento | 30–36 |

Pendente: confirmar se o Laboratório do Bloco B está livre na terça 6/7 às 19h.

## 2026-12-18 · Estudo em casa: 3h20 por semana

**Decidido.** Para cada semana de aulas (duas aulas de 1h40, ou 3h20 em sala), o estudante reserva no mínimo **3h20 de estudo em casa**: leitura, exercício de programação, escrita ou desenho à mão. São 18 semanas de estudo, ou 60 h em casa, o mesmo tempo das aulas.

1. Nas semanas com trabalho avaliado, as 3h20 vão inteiras para o trabalho.
2. Nas semanas de prova, as 3h20 vão para a revisão.

Como funciona no site:

- A semana de estudo vai de quarta (primeira aula) a terça. As 18 semanas cobrem de 3/3 a 6/7; as aulas 35 e 36 (7/7 e 9/7) encerram o semestre sem estudo novo.
- A página de uma aula de cada semana (em geral, a última; na semana 18, a da Prova 2) traz o "Estudo da semana", com as atividades e o tempo de cada uma. A página `estudo.qmd` explica a regra e resume as 18 semanas.
- Cada exercício tem **uma** semana de trabalho, a semana anterior à entrega, mesmo ficando disponível por mais tempo: exercício 1 na semana 9, exercício 2 na 13 e exercício 3 na 16. O projeto tem três semanas: proposta (14), protótipo (15) e versão final (18). A revisão das provas fica nas semanas 12 e 17.

Escopo revisto para caber em 3h20 por pessoa:

| Trabalho | Antes | Agora |
|---|---|---|
| Exercício 1 | Dataset livre, três perguntas, todos os atributos principais | Um de três datasets indicados pelo professor, com notebook modelo; duas perguntas; distribuição de dois atributos, uma relação, faltantes e outliers de um atributo |
| Exercício 2 | Estado ou município; aluno obtém o indicador e a malha | Só por estado; professor fornece a malha (GeoJSON) e a tabela de indicadores, com o código de junção |
| Exercício 3 | App do zero | App modelo com layout e uma visão; o aluno acrescenta a segunda visão, um filtro e o linking; README de até dez linhas; pode usar os dados do projeto |
| Projeto, protótipo | "Versão funcional com as visões principais" | App Dash com duas visões funcionando, ainda sem coordenação |
| Projeto, total | Sem estimativa | Três semanas de 3h20 por pessoa (30 a 40 h num grupo de três ou quatro) |

Consequências:

- Da semana 12 em diante não há estudo livre: trabalhos e provas ocupam todo o tempo de casa. As aulas 15, 16 e 21 não têm semana de estudo própria e entram na revisão da Prova 1.
- A aula 32 (30/6) cai dois dias antes da Prova 2, depois da semana de revisão.

Pendente: preparar os três datasets e o notebook modelo do exercício 1, a malha e a tabela de indicadores do exercício 2, e o `app.py` modelo do exercício 3. Confirmar o tamanho dos grupos do projeto (a estimativa supõe três ou quatro pessoas).


## 2026-12-18 · Dados reais do Sul de Minas nos trabalhos

**Decidido.** Os exercícios e o projeto usam dados reais, abertos e públicos do Brasil, recortados para os 146 municípios da mesorregião Sul/Sudoeste de Minas (IBGE 3110), onde fica Varginha, e ligados aos cursos do ICSA. Motivo: aproximar os trabalhos da realidade do instituto e da região.

Cursos do ICSA (site do instituto, consultado em 18/12/2026): graduação em BICE, Administração Pública, Ciências Atuariais, Ciências Contábeis, Ciências Econômicas com ênfase em Controladoria e Direito; pós-graduação PPGPS (Gestão Pública e Sociedade), PPGEconomia e PROFIAP.

| Trabalho | Dados | Cursos |
|---|---|---|
| Exercício 1 | O aluno escolhe um de três: despesas por função dos municípios, 2023 (FINBRA/SICONFI); óbitos de residentes, 2020 (SIM/DATASUS); produção de café por município, 2000 a 2024 (IBGE, PAM) | Contábeis e Adm. Pública; Atuariais; Economia e BICE |
| Exercício 2 | Malha dos 146 municípios (API de malhas do IBGE, GeoJSON) e tabela com população e área (Censo 2022), crescimento da população 2010–2022, PIB per capita, valor da produção de café (PAM) e receita corrente per capita (FINBRA) | Todos |
| Exercício 3 | `app.py` modelo com a série das despesas por função, 2015 a 2024 (FINBRA/SICONFI) | Contábeis, Adm. Pública |
| Projeto | Cinco temas: café (PAM e Comex Stat), finanças municipais (FINBRA), mortalidade e envelhecimento (SIM e tábuas do IBGE), segurança pública (SEJUSP-MG), emprego formal (Novo CAGED) | Todos |

Esta entrada substitui, para o exercício 2, o escopo "só por estado" da entrada "Estudo em casa: 3h20 por semana". O esforço do aluno não muda: o professor continua fornecendo a malha, a tabela e o código de junção.

Regras para os arquivos:

1. O professor entrega os dados já filtrados para a região, em CSV pequeno, para que cada trabalho caiba nas 3h20. Os microdados brutos do SIM e do CAGED são grandes demais para os alunos.
2. Antes de entrar no repositório, cada arquivo tem a licença confirmada e registrada em `dados/README.md`, com fonte e data de obtenção.
3. Dados sem licença explícita no portal de origem (é o caso da SEJUSP-MG, que aparece como "Nenhuma licença fornecida") não são copiados para o repositório: o notebook lê direto da URL oficial.

Ajustes feitos ao preparar os arquivos (18/12/2026), registrados em `dados/README.md`:

1. As exportações do Comex Stat saíram do exercício 1 porque o certificado de segurança do site do MDIC estava vencido. Entrou a série do café da Produção Agrícola Municipal (IBGE), também ligada a Economia. O Comex Stat continua no tema 1 do projeto.
2. Os óbitos são de 2020, porque o arquivo de 2023 estava fora do ar no portal do Ministério da Saúde. O arquivo guarda só o mês do óbito, para proteger a identidade das pessoas em municípios pequenos.
3. Varginha declarou ao SICONFI valores errados em 2022 e 2023, cerca de nove vezes maiores que os reais. As despesas ficam como publicadas, porque o erro serve para a aula de outliers. A receita do exercício 2 usa 2024.
4. Nenhum portal federal exibe uma licença específica para esses conjuntos. Eles entram no repositório como dados abertos do Decreto nº 8.777/2016, com citação da fonte.

Pendente: notebook modelo do exercício 1, notebook com o código de junção do exercício 2 e `app.py` modelo do exercício 3. Trocar os óbitos de 2020 pelos de 2023 se o professor preferir, quando o portal voltar.

## 2026-12-19 · Terminologia: sem o termo "bloco"

**Decidido.** O termo "bloco" não é usado no site nem nos materiais para se referir a partes do conteúdo. As partes da disciplina são **unidades** (ver "Terminologia: unidades em vez de blocos"), e o Estudo da semana é citado pelo próprio nome, sem substantivo antes, como em "A página da aula traz, em **Estudo da semana**, o que fazer". Ficam de fora desta regra o nome do prédio (Lab. Bloco B) e o recurso técnico "bloco de linhas" do Quarto, citado só nas instruções do repositório.

## 2026-12-19 · Programa de ensino

**Decidido.** O programa de ensino no modelo da UNIFAL-MG é gerado em PDF por `scripts/programa_ensino.py`, a partir do mesmo conteúdo do site: seis unidades (I a VI), objetivos específicos por unidade, bibliografia da ementa e sistema de avaliação (Prova 1 com peso 0,20, Prova 2 com 0,20, exercícios com 0,25 e projeto com 0,35).

- A troca do Murray (D3) por Python é justificada no campo Observações: turma do 1º período sem experiência em programação, D3 exige JavaScript, HTML, CSS e SVG, e Plotly e Dash cobrem os mesmos conceitos. Murray continua na bibliografia básica, conforme a ementa.
- A página inicial do site tem um link para o PDF, gerado pelo CI a cada publicação, só com o cabeçalho em texto (sem os logos).
- O PDF oficial leva o brasão e a marca da UNIFAL-MG, que não entram no repositório público: o script lê os logos de `estudo-professor/logos/` (ignorada pelo Git) e o PDF gerado fica fora do repositório (`/programa/`).

Datas definidas pelo professor (o calendário de 2027 não traz essas datas):

- Prova Especial na terça 6/7, dia da aula 34.
- Instrumento de Recuperação de Aprendizagem na sexta 9/7, na aula 36, junto com a retrospectiva.

Pendente: código do curso, distribuição da carga horária (teórica e prática) conforme o PPC e data de aprovação pelo Colegiado.

## 2026-12-19 · Código da disciplina

**Decidido.** O código da disciplina é **ICSA2002**. Sempre que o material cita o nome da disciplina, o código vem antes do nome: "ICSA2002 Visualização de Dados". Vale para o site (título, descrição e rodapé), os slides, os notebooks, o README e o programa de ensino em PDF. A expressão "visualização de dados" usada como conceito, e não como nome da disciplina, fica sem o código.

## 2026-12-19 · Pesos da avaliação

**Decidido.** Valem os pesos lançados no sistema acadêmico da UNIFAL-MG. Esta entrada substitui os pesos citados em "Programa de ensino".

| Componente | Peso |
|---|:-:|
| Prova 1 | 30% |
| Prova 2 | 30% |
| Exercícios práticos (três) | 20% |
| Projeto final | 20% |

O sistema também registra a turma como "1º Período" e o curso como "Ciência de Dados (58)".

## 2026-12-19 · PDF oficial do programa de ensino

**Decidido.** O site publica o PDF do programa de ensino gerado pelo sistema acadêmico da UNIFAL-MG, com os logos, e não mais o PDF gerado pelo CI. Esta entrada substitui, para o site, a escolha de publicar o PDF sem logos.

- O arquivo fica na raiz do repositório (`programa-de-ensino.pdf`), e a página inicial aponta para ele.
- Quando o sistema gerar uma nova versão, basta trocar o arquivo por PR.
- O script `scripts/programa_ensino.py` continua no repositório para gerar rascunhos.

## 2026-12-19 · Código só em Informações gerais

**Decidido.** No site, o código aparece só na tabela "Informações gerais" da página inicial, na linha "Código e nome da disciplina: ICSA2002 - Visualização de Dados". Título, descrição e rodapé do site, slides e notebooks voltam a citar só o nome, "Visualização de Dados". Esta entrada substitui, para o site, a regra de "Código da disciplina".

O README e o script do programa de ensino também citam só o nome. O código fica no PDF oficial, gerado pelo sistema acadêmico.

## 2026-12-19 · Uma só página para o cronograma

**Decidido.** O site tem uma única página com a lista de aulas, o Cronograma. A página "Aulas" foi removida, porque repetia data, aula e tema do cronograma, e as duas tabelas ficavam fora de sincronia a cada mudança.

- O cronograma ganhou a coluna Unidade, que liga cada aula ao tópico da ementa (antes só na página "Aulas").
- O tema de cada aula continua com link para a página da aula.
- O menu do site não tem mais o item "Aulas".

## 2026-12-19 · Imagem de capa dos slides e do site

**Decidido.** Todos os slides abrem com um slide de capa sobre a imagem "Constelação": pontos em grupos coloridos ligados como rede, sobre fundo azul-noite. A mesma imagem aparece no topo da página inicial do site. Foi escolhida entre três opções (constelação, ondas e mosaico).

- A imagem é própria, gerada por código (`scripts/gerar_capas.py`), e fica em `recursos/capa/capa-a-constelacao.svg`. Não há material de terceiros.
- No slide de capa o texto fica à esquerda, em branco. A foto do professor fica no canto inferior direito (ver "Foto do professor no site e na capa dos slides").
- Cada `slides.qmd` declara a imagem em `title-slide-attributes`, e o estilo da capa fica em `recursos/slides.css`. Uma aula nova deve copiar esse cabeçalho.

## 2026-12-19 · Foto do ICSA na página inicial

**Decidido.** A página inicial mostra o Prédio D do campus Varginha, sede do ICSA, em versão noturna: a foto real, escurecida e com janelas acesas, sob um céu de espirais inspirado na *Noite Estrelada*, de Van Gogh, com os grupos de pontos ligados em rede da capa "Constelação". A imagem fica logo abaixo da mensagem de boas-vindas.

- O professor informou ter autorização para usar no site fotos publicadas no site da UNIFAL-MG. Esta é a exceção registrada à regra de não colocar no repositório público material de terceiros sem licença, e vale só para fotos do site da UNIFAL-MG.
- Foto de origem: Prédio D, da página do ICSA (https://www.unifal-mg.edu.br/icsa/), arquivo `Prédio-D.jpg` (1000 × 599). Os metadados indicam "2016 Beth Ju". Fica em `imagens/icsa-predio-d.jpg`.
- A versão noturna (`imagens/icsa-noite.jpg`, 2000 × 850) é gerada por `scripts/gerar_foto_noturna_icsa.py`, que reaproveita o céu e o traçado das janelas de `scripts/gerar_desenho_icsa.py`. O formato é mais baixo que o da foto original, a pedido do professor.
- Crédito na legenda: "Montagem sobre foto de Beth Ju/UNIFAL-MG (2016), reproduzida com autorização da UNIFAL-MG."
- Foram avaliadas e descartadas a foto original (alta demais) e um desenho vetorial no estilo da capa.

## 2026-12-20 · Caixa d'água de Varginha na página inicial

**Decidido.** A página inicial passa a mostrar a caixa d'água de Varginha, em forma de disco voador, no lugar do Prédio D. A receita é a mesma da imagem anterior: céu de espirais inspirado na *Noite Estrelada*, com os grupos de pontos em rede da capa "Constelação", e a cidade à noite, com janelas e postes acesos.

- O professor informou que a foto de origem é liberada para publicação no repositório público. Fica em `imagens/caixa-dagua-varginha.png` (569 × 378). O nome do autor, para crédito, ainda não foi informado.
- Mudanças sobre a foto: os carros da avenida foram apagados, a pintura e a placa do muro foram cobertas com tinta branca e azul, e o disco ganhou um anel de luzes turquesa.
- Um único eVTOL (carro voador), modelado em 3D com three.js (`scripts/evtol-3d.html`), sobrevoa a avenida em cinza-azulado claro, para não chamar atenção de cara. Foram descartados dois eVTOLs desenhados em traço vetorial, o eVTOL branco (destacado demais) e o azul-noite (escuro demais).
- A imagem (`imagens/caixa-dagua-noite.jpg`, 1707 × 726) é gerada por `scripts/gerar_foto_noturna_caixa_dagua.py`. A imagem do Prédio D e os scripts dela continuam no repositório e podem ser usados em outra disciplina.

## 2026-12-20 · Foto do professor no site e na capa dos slides

**Decidido.** A foto do professor aparece no slide de capa de todas as aulas e no banner do topo da página inicial.

- A foto foi enviada pelo professor. O arquivo `recursos/capa/professor.png` traz só ele, recortado da cabeça ao peito, acima do logotipo da camiseta. A foto original não entra no repositório.
- Tratamento: menos saturação, sombras azuladas e um halo turquesa suave, para combinar com o azul-noite da capa. A base se dissolve no fundo.
- Slide de capa: a foto fica no canto inferior direito, encostada na borda (parte do ombro é cortada), com 29% da largura do slide. Entra como segunda camada do fundo do primeiro slide, por CSS (`recursos/slides.css`), sem mudar os arquivos `.qmd`. A mesma regra vale para o PDF gerado por `scripts/slides-pdf.js`, que também recua o título para não encostar no eixo do fundo.
- Site: a foto fica à esquerda do banner "Constelação" (`recursos/site.css`, ligado só em `index.qmd`). Em telas com menos de 1300 px de largura ela some, para não cobrir o título.
- Capa "Constelação": o lado esquerdo ganhou um plano cartesiano bem suave (eixos com marcações, grade quase invisível e uma dispersão rala de pontos que fica mais densa para a direita). Gerado por `scripts/gerar_capas.py`. No PDF, o fundo fica ancorado à esquerda para o eixo y não ser cortado.
- Melhoria futura: trocar `professor.png` por uma foto de resolução maior, só do professor. Basta substituir o arquivo.

## 2026-12-20 · Ordem do menu do site

**Decidido.** O menu passa a ter esta ordem: Início, Cronograma, Estudo em casa, Exercícios, Avaliação, Projeto final, Referências. À direita continuam Ambiente e o link para o GitHub.

- A mesma ordem vale para o site de Introdução à Ciência de Dados, para que as duas disciplinas tenham a mesma estrutura.


## 2026-12-20 · Texto do site em primeira pessoa

**Decidido.** Nas páginas do site, nos slides e nos notebooks, o professor fala com os alunos na primeira pessoa do singular. Nada de "O professor publica…" ou "O professor fornece…": usar "Publicarei…", "Fornecerei…", "Tire suas dúvidas comigo…".

- Continuam em terceira pessoa só os dados de identificação: o nome no campo `author`, a capa e a linha "Professor" da tabela de informações gerais.
- Citações e resumos de autores (por exemplo, "não há professores de ciência de dados na academia") ficam como estão.
- Vale também para o site da outra disciplina, para que os dois tenham o mesmo estilo.
- README, DECISOES e MAPA_FONTES são documentos de trabalho, fora do site, e podem continuar em terceira pessoa.

## 2026-12-20 · Páginas das aulas sem a seção Leituras

**Decidido.** As páginas das aulas deixam de ter a seção "Leituras". Tudo o que ela indicava (leituras e vídeos) passa para o Estudo da semana, que continua com 3h20 por semana.

- As leituras obrigatórias ficam na tabela de atividades, com tempo estimado. As demais (vídeos de Munzner, capítulos complementares de Ware, Wilke, Knaflic, Cairo e outros, documentação de bibliotecas) ficam numa linha "Para ir além (opcional)" logo abaixo da tabela, fora das 3h20.
- Semana 12: a revisão passa a incluir a leitura de Munzner cap. 7 (aulas 15 e 16, que caíram na semana do exercício 1), com 1h; o ranking de canais passa a 20 min.
- As aulas que não trazem o Estudo da semana ganham um link para a página da aula que o traz.
- A mesma regra vale para o site de Introdução à Ciência de Dados.
- Os slides também deixam de ter o slide "Leituras" (25 decks), como já foi feito em Introdução à Ciência de Dados. O slide de cronograma da aula 1 passa a dizer que as leituras estão no Estudo da semana.

## 2026-12-21 · Página "Professor" no site

**Decidido.** O menu ganha o item "Professor", depois de "Referências", com uma página curta de apresentação: foto, formação, interesses de pesquisa, disciplinas, contato, Currículo Lattes e hobbies.

- Os dados vêm do plano de trabalho trienal do professor (novembro de 2026). Ficam de fora, de propósito, o processo de remoção do ICEx para o ICSA, os motivos pessoais e os cargos de gestão.
- Sem sala nem horário de atendimento por enquanto (ainda não definidos) e sem chamada para iniciação científica (não há vagas).
- Os hobbies incluem o canal do YouTube com covers acústicos e seis livros lidos em 2026, com capa.
- As capas são carregadas do Open Library (covers.openlibrary.org) pelo navegador do aluno e não ficam no repositório, que é público.
- Ajuste (mesmo dia): a foto passa a ter a mesma largura da foto da capa da página inicial (175 px), os livros ficam numa tabela com a capa pequena na primeira coluna e a frase sobre orientações de TCC sai. A página foi replicada no site de Introdução à Ciência de Dados, e as duas devem ser mantidas iguais, exceto pela ordem das disciplinas.

## 2026-12-21 · Imagem de Varginha à noite vai para a página "Professor"

**Decidido.** A imagem da caixa d'água de Varginha à noite, com o carro voador, sai do fim da página inicial e vai para a página "Professor", logo abaixo de uma nova linha de pesquisa: mobilidade urbana e gestão do tráfego aéreo urbano com eVTOLs. No lugar dela, a página inicial passa a mostrar o Prédio D à Van Gogh (`imagens/icsa-noite.jpg`), com a mesma legenda usada no site de Introdução à Ciência de Dados. A página "Professor" dos dois sites recebe a mesma mudança.

## 2026-12-21 · Mais quatro livros na página "Professor"

**Decidido.** A tabela de livros lidos em 2026 passa de seis para dez, com *Viagem ao fim da noite*, *A ilha de coral*, *Eram os deuses astronautas?* e *Devoradores de estrelas*, nos sites das duas disciplinas.

- Os livros foram sorteados da lista de leituras do professor, entre os de 2026 que têm nota e ainda não estavam na página. Os sem nota ficaram fora do sorteio, porque podem ainda não ter sido lidos.
- *Macabéa: Flor de Mulungu* também foi sorteado, mas não tem capa no Open Library. *Devoradores de estrelas*, o seguinte no sorteio, entrou no lugar.
- As capas continuam vindo do Open Library. As de *Viagem ao fim da noite* e *A ilha de coral* são de edições em inglês, porque o Open Library não tem capa das edições em português.

## 2026-12-21 · Faixa do professor nas páginas internas

**Decidido.** A capa completa (foto e dados do curso) fica só na página inicial. Todas as outras páginas do site ganham, logo abaixo do menu, uma faixa compacta de uma linha no mesmo roxo-noite do menu: foto pequena do professor e "Prof. Rodrigo Pagliares · ICSA/UNIFAL-MG · 2027/01". É a mesma faixa do site de Introdução à Ciência de Dados, que lá é azul.

- A foto e o nome levam à página "Professor". No celular, "ICSA/UNIFAL-MG" sai para o semestre não ser cortado.
- Os slides não têm a faixa: a identificação já está na capa de cada deck.
- Arquivos: `recursos/faixa-professor.html` (incluído pelo `_quarto.yml`), com os estilos dentro dele, para não depender de um `site.css` guardado no cache do navegador, e a foto `recursos/capa/professor-mini.jpg`, recortada de `professor.png`.

## 2026-12-21 · Foto do professor no rodapé, no lugar da faixa do topo

**Decidido.** A faixa do professor abaixo do menu sai. A foto em círculo vai para o rodapé de todas as páginas, à esquerda da identificação, que fica em duas linhas: "Visualização de Dados" e "Prof. Rodrigo Martins Pagliares · ICSA/UNIFAL-MG · 2027/01". O nome do professor leva à página "Professor".

- Assim o conteúdo de Cronograma, aulas e Exercícios começa logo abaixo do menu, e a identificação fica onde o aluno espera achar autoria e instituição.
- Tamanho, forma e arranjo do rodapé vão no atributo `style` do próprio `_quarto.yml`, para não depender de um `site.css` antigo no cache do navegador.
- Sai o arquivo `recursos/faixa-professor.html`. A foto `recursos/capa/professor-mini.jpg` continua, agora no rodapé. A mesma mudança foi feita no site de Introdução à Ciência de Dados.

## 2026-12-21 · Capas dos livros na página de referências

**Decidido.** Na página "Referências", cada livro das bibliografias básica e complementar aparece com a miniatura da capa à esquerda e a referência completa à direita, como no site de Introdução à Ciência de Dados.

- As capas são carregadas pelo navegador (Google Livros, O'Reilly e Open Library) e não ficam no repositório, que é público, como na página "Professor".

## 2026-12-22 · Texto justificado nos slides

**Decidido.** O texto dos slides de conteúdo passa a ser justificado, em todas as aulas, na tela e no PDF. A mesma regra vale no site de Introdução à Ciência de Dados.

- Ficam à esquerda: títulos, tabelas (que mantêm o alinhamento definido em cada coluna), código, citações em destaque, slides de frase única, legendas de figura, créditos de capa, indicação da seção do livro, capa e aberturas de seção.
- Um parágrafo ou item volta sozinho para a esquerda quando justificar abriria vãos grandes entre as palavras, o que é comum em colunas estreitas. Se isso acontece com pelo menos metade dos textos de uma coluna, a coluna inteira fica à esquerda.
- Sem hifenização: o Chromium que gera o PDF não separa sílabas em português, e a tela e o PDF ficariam diferentes. Palavras inteiras também são mais fáceis de ler na projeção.
- Para usar outro alinhamento num trecho: `::: {style="text-align: center;"}`.
- Arquivos: `recursos/slides-alinhamento.html` (estilo e script) e `recursos/slides-alinhamento.lua`, ligado em `filters` no `_quarto.yml`. O filtro inclui a regra dentro de cada deck, inclusive nos futuros, sem depender de um `slides.css` antigo no cache do navegador.

## 2026-12-22 · Capítulo 4 da Knaflic nos slides

**Decidido.** O capítulo 4 de *Storytelling with Data* ("Focus your audience's attention") entra em cinco aulas, só onde acrescenta algo ao que a Munzner já cobre.

| Aula | Seção do livro (páginas da edição em inglês) | Slides |
|:-:|---|---|
| 6 | *Preattentive attributes signal where to look* (102–104) | Quantos 7 há aqui?; E agora? |
| 17 | *Short-term memory* (101–102) | Rótulo em vez de legenda |
| 19 | *Color* (118–124) | Cor e daltonismo; Cor com parcimônia; Cor com consistência; Tom e cores da marca |
| 27 | *Size*; *Position on page* (116–117, 124–126) | Tamanho e posição |
| 31 | *Preattentive attributes in graphs*, *in text*; *Where are your eyes drawn?*; *Color* (106–117, 120) | Um destaque por vez (já existia); Comece pelo fundo; Um gráfico, duas histórias; Para onde vai o olho?; Hierarquia visual no texto |

- O livro não numera as seções. O selo do slide traz duas linhas: "Knaflic cap. 4, p. x" e o título da seção em inglês (classe `selo-longo` em `recursos/slides.css`).
- As figuras do livro não têm licença aberta e não entram no repositório. As ideias foram refeitas com dados do Sul de Minas, por `scripts/gerar_figuras_atencao.py`, com a figura de origem citada na legenda.
- Ficam fora: como o olho enxerga, memória icônica e de longo prazo, e a lista de atributos pré-atentivos (Fig. 4.4), que a aula 6 já mostra com as figuras da Munzner.

## 2026-12-22 · Textos e fatiamento na aula 7

**Decidido.** A aula 7 ganha dois slides curtos: "Textos" (juntar, `len` e posição) e "Listas: fatiar e trocar um item". A leitura em casa do Tutorial oficial do Python passa a ser só a seção 3.1 (números, textos e listas), com o mesmo tempo de 1h.

- O fatiamento prepara a seleção de linhas no pandas (`iloc`, aula 9).
- A seção 3.2 do tutorial sai da leitura porque usa `while`, que não é apresentado nas aulas de Python.
- Ficam só para a leitura em casa: divisão inteira e resto (`//` e `%`), repetição de textos e listas dentro de listas.

## 2026-12-22 · Argumentos de funções na aula 8

**Decidido.** A aula 8 ganha o slide "Argumentos com nome e valor padrão", o `elif` em "Decisões e repetição" e a troca e o acréscimo de valores em "Dicionários". A leitura em casa do Tutorial oficial do Python, na semana 5, passa das seções 4 e 5 inteiras para 4.1 a 4.3, 4.8, 4.9.1, 4.9.2 e 5.5, com o mesmo tempo de 1h.

- O slide novo prepara as chamadas do pandas na aula 9, como `read_csv("arquivo.csv", sep=";")` e `sort_values("lifeExp", ascending=False)`.
- O `range` fica só para a leitura em casa. As seções 4.8 e 4.9.1 usam `while`, que não é apresentado nas aulas, e a página da aula 9 explica em uma frase o que ele faz.
- Ficam fora: `break`, `continue`, `match`, `lambda`, tuplas, conjuntos e compreensão de listas. A disciplina quase não os usa, e parte cabe melhor em Fundamentos de Programação.
- Os notebooks das aulas 7 e 8 ganham células curtas e um exercício para praticar os assuntos dos slides novos: textos, fatias e troca de itens (aula 7); alteração de dicionários, argumentos e `elif` (aula 8).

## 2026-12-22 · Wilke nas aulas 10 e 11

**Decidido.** Os slides das aulas 10 e 11 seguem *Fundamentals of Data Visualization*, de Claus Wilke, com selo "Wilke §x.y".

| Aula | Capítulos | O que entra |
|:-:|---|---|
| 10 | 2 e 3 | Canais como argumentos do seaborn (`x`, `y`, `hue`, `size`, `style`, `col`), escalas, coordenadas cartesianas e polares, primeira noção de escala logarítmica |
| 11 | 7 e 9 | Histograma, densidade, boxplot, violino e pontos |

- O cap. 8 (distribuição acumulada e gráficos Q-Q) fica fora dos slides e passa da leitura obrigatória para "Para ir além", por ser avançado para o 1º período. Os 10 min liberados vão para a prática, e a semana 6 continua com 3h20.
- Estatísticas-resumo e a abordagem de Tukey não vêm do Wilke. Foram escritas à parte, na aula 11.
- A licença do livro (CC BY-NC-ND 4.0) não permite adaptar as figuras. Todas são próprias, geradas por `scripts/gerar_figuras_seaborn.py`, com dados do Sul de Minas (café, óbitos e indicadores) ou simulados, com indicação no slide.
- O script executa o código que está em `slides.qmd` e salva o resultado, então a figura é sempre a do código mostrado. Ao mudar um código, rode o script de novo.
- O notebook da aula 10 continua com o gapminder: o aluno aplica os mesmos argumentos a outra tabela.

## 2026-12-22 · Slides das aulas 12 e 13

**Decidido.** As aulas 12 (EDA II) e 13 (EDA III) ganham os slides completos. A leitura em casa do Wilke passa dos capítulos 12, 13, 14 e 18 inteiros só para as seções vistas em aula, com o mesmo tempo de 1h10.

| Assunto | Aula | Fonte |
|---|:-:|---|
| Dispersão, terceiro atributo, matriz de dispersão, correlação e correlograma | 12 | Wilke §12.1 e 12.2 |
| Pontos sobrepostos e histograma 2D | 12 | Wilke §18.1 e 18.2 |
| Tendência e média móvel | 12 | Wilke §14.1 e a reta da §14.2 |
| Séries temporais | 12 | Munzner §2.6.2; Wilke §13.1 e 13.2 |
| Paradoxo de Simpson | 12 | Pinguins de Palmer; Bickel, Hammel e O'Connell (1975) |
| Faltantes, outliers, escala logarítmica, `groupby` e viés de seleção | 13 | Dados do Sul de Minas; documentação do pandas; Wickham (2011); Mangel e Samaniego (1984) |
| Derivar dados | 13 | Munzner §3.4.2.3 (já existia) |

- Ficam como leitura opcional: Wilke §12.3 (redução de dimensão), §12.4, §13.3, §14.3 e §18.3.
- A licença do livro do Wilke (CC BY-NC-ND) não permite adaptar as figuras. Os gráficos são próprios, gerados por `scripts/gerar_figuras_relacoes.py`, com o mesmo selo discreto ("Wilke §x.y").
- O erro de declaração de Varginha no SICONFI é o caso central de outliers da aula 13. Extrema é o exemplo de valor extremo verdadeiro.
- A regra de 1,5 × IIQ fica na aula 11, e a leitura do eixo logarítmico, na aula 10. A aula 13 usa as duas.

## 2026-12-22 · Slides da aula 16 (Arranjo de tabelas II)

**Decidido.** A aula 16 ganha os slides completos e um notebook. O capítulo 7 da Munzner fica dividido: a aula 15 vai da §7.1 à §7.5.2, e a 16, da §7.5.3 à §7.7.

| Assunto | Fonte |
|---|---|
| Pizza, barra em 100%, barras lado a lado, percentual e total | Munzner §7.6.3; Wilke §10.1 a 10.4 e §11.1 |
| Subdivisão recursiva, treemap, layouts densos e que preenchem o espaço | Munzner §7.5.3, §7.5.4 e §7.7; Wilke §11.2 |
| Coordenadas paralelas; conjuntos paralelos | Munzner §7.6.2; Wilke §11.4 |
| Coordenadas polares, barras radiais, rosa dos ventos e radar | Munzner §7.6.3; documentação do Plotly |

- Os dados são do Sul de Minas (café, óbitos, despesas de 2024 e indicadores). A rosa dos ventos usa os dados de exemplo do Plotly, porque a região não tem, no repositório, um atributo cíclico.
- A licença do Wilke (CC BY-NC-ND) não permite adaptar as figuras: os gráficos são próprios, gerados por `scripts/gerar_figuras_proporcoes.py`. Da Munzner entram só as figuras do pacote CC BY 4.0.
- Coordenadas paralelas, treemap e gráficos polares pedem a versão completa do plotly.js (`recursos/plotly/plotly.min.js`, licença MIT, 4,8 MB). Só os gráficos que precisam dela a carregam.
- O notebook usa o gapminder: o aluno aplica as mesmas funções a outra tabela.
- O Estudo da semana 9 não muda: as 3h20 continuam no exercício 1.

## 2026-12-22 · Slides da aula 14 com gráficos interativos

**Decidido.** A aula 14 (Plotly Express) ganha os slides completos, com os gráficos interativos dentro do próprio slide. A leitura da página inicial do Plotly Express continua com 30 min, agora com uma tarefa: escolher na galeria um gráfico que não foi visto em aula e dizer que tipo de atributo ele pede.

- A página é, na maior parte, uma galeria de exemplos. Os slides não a resumem: mostram os mesmos gráficos de café da aula 10 no Plotly e o que a interação acrescenta.
- Fontes: documentação do Plotly (Plotly Express, hover, facetas e animações) e Munzner §6.5 (olhos acima da memória) e §6.7 (visão geral, zoom e filtro, detalhes). A §6.5 volta na aula 17.
- Os gráficos são gerados por `scripts/gerar_figuras_plotly.py`, que executa o código que está em `slides.qmd`. Ao mudar um código, rode o script de novo.
- O plotly.js (versão "basic", licença MIT, 1,2 MB) fica em `recursos/plotly/`, para os slides funcionarem sem internet. Essa versão só tem dispersão, linhas, barras e pizza: outros tipos de gráfico pedem a versão completa.
- No PDF os gráficos aparecem parados. `scripts/slides-pdf.js` espera cada um ser desenhado antes de imprimir.
- O notebook continua com o gapminder e ganha células de `hover_data` e de facetas e dois exercícios.

## 2026-12-22 · Capítulo 6 da Munzner nos slides

**Decidido.** O capítulo 6 (regras práticas) entra em cinco aulas, sem repetição:

| Aula | Seções | Slides |
|:-:|---|---|
| 14 | §6.5, §6.7 | Primeiro o todo, depois o detalhe; Os olhos vencem a memória (já existiam) |
| 17 | §6.1 a §6.3, §6.5, §6.6, §6.10 | Regras práticas; 3D sem justificativa (cinco slides); Olhos acima da memória; Resolução antes de imersão; Função primeiro, forma depois |
| 18 | §6.9 | Preto e branco, junto com os slides de cor |
| 25 | §6.4 | A rede precisa ser desenhada? |
| 26 | §6.8 | Quanto o leitor pode esperar; Ver detalhes: gesto e lugar |

- O texto é um resumo com palavras próprias, conferido com o capítulo.
- Do pacote de figuras com licença aberta, só há uma deste capítulo. O arquivo se chama `fig6.1.pdf`, mas no livro impresso é a **Fig. 6.2**, e assim está citada.
- As outras figuras são de outros autores e não entram no repositório: os slides indicam a página do livro. A comparação entre barras 3D e 2D foi refeita com dados do IBGE, por `scripts/gerar_figuras_regras.py`.
- Ficam fora: o segundo exemplo da §6.3.8 (osciloscópio), os detalhes dos experimentos da §6.3.9 e a pista de visão estéreo da §6.3.5.

## 2026-12-22 · Cor: Munzner cap. 10 e Wilke cap. 4

**Decidido.** Os dois capítulos entram principalmente nas aulas 18 e 19, com selo da seção em cada slide. A §10.4 da Munzner, sobre os outros canais, vai para as aulas em que cada canal é usado.

| Seção | Aula | Slide |
|---|:-:|---|
| Wilke cap. 4 (abertura) | 18 | Para que serve a cor? |
| Wilke §4.1 e 4.2 | 18 | Mapas de cor categóricos; Ordenados: um lado ou dois?; Sequencial; Divergente |
| Wilke §4.3 | 19 | Cor para destacar |
| Munzner §10.2.2 | 18 | Claridade: máquina e olho |
| Munzner §10.2.3 | 18 | Cor são três canais; Luminância; Cor e tamanho da marca |
| Munzner §10.3 a 10.3.3 | 18 | O mapa de cor segue o tipo do dado; Quantas cores cabem?; O problema do arco-íris |
| Munzner §10.2.1 e 10.3.4 | 19 | Além do verde e do vermelho |
| Munzner §10.4 | 6 | Quantos níveis em cada canal? |
| Munzner §10.4.2 | 21 | Inclinação: um canal, três ordens |
| Munzner §10.4.5 | 26 | Movimento: destaque forte, uso raro |
| Munzner §6.9 | 18 | O teste do preto e branco |

- Ficam fora: transparência (§10.2.4; a aula 12 já usa `alpha`), a curva de sensibilidade do olho (Fig. 10.4) e a precisão de comprimento, área e volume (§10.4.1), que a aula 5 já cobre.
- As Figs. 10.3, 10.5, 10.6 e 10.14 vêm do pacote de diagramas da autora (CC BY 4.0). As de outros autores (10.7 a 10.13) não entram no site: as que ajudam a aula são citadas com a página do livro.
- Os textos são resumos próprios. A licença do Wilke (CC BY-NC-ND) não permite adaptar as figuras, então os gráficos foram feitos com dados do Sul de Minas por `scripts/gerar_figuras_cor.py`.
- A leitura do cap. 6 na semana 10 passa a ir até a §6.10, com o mesmo tempo.

## 2026-12-22 · Slides da aula 15 e divisão do capítulo 7

**Decidido.** O capítulo 7 da Munzner fica dividido entre as aulas 15 e 16. A aula 15 ganha os slides completos e um notebook.

| Aula | Seções da Munzner | Wilke |
|:-:|---|---|
| 15 | §7.1 a §7.5.2: chaves e valores, barras, pontos, linhas, barras empilhadas em valores absolutos, heatmap | cap. 6 |
| 16 | §7.5.3 a §7.7: proporções, coordenadas paralelas, layouts radiais, densidade | caps. 10 e 11 |

- Das figuras do livro, entram só a 7.1 e a 7.9, que são CC BY 4.0. As de outros autores (streamgraph e *cluster heatmap*) são citadas com o número e a página.
- Os exemplos usam dados do Sul de Minas (café, óbitos de 2020 e despesas de 2024 por habitante). O notebook usa o gapminder.
- `scripts/gerar_figuras_plotly.py` passa a receber o número da aula e escolhe, para cada gráfico, o menor pacote do plotly.js que o desenha. O pacote "cartesian" (1,5 MB) entra em `recursos/plotly/` por causa do heatmap.

## 2026-12-22 · Aula 22: questões comentadas para a Prova 1

**Decidido.** A Prova 1 será de múltipla escolha, com uma questão discursiva. A revisão segue esse formato: 21 questões de múltipla escolha e 3 discursivas (5, 15 e 21), com resposta comentada, sobre as aulas 2 a 21. São 18 em sala e 6 para casa, para caber nos 100 minutos. Todas foram escritas para esta aula, a partir dos slides publicados.

- As questões ficam num arquivo só, `aulas/aula-22/_questoes.qmd`, que alimenta os slides e a página `questoes.qmd`. O filtro `respostas.lua` põe cada resposta num slide próprio e, na página, num quadro fechado.
- A prova e o gabarito não serão publicados: nada deles entra neste repositório.
- As questões 8, 20 e 21 cobrem as leis da Gestalt (aula 6) e a integridade gráfica (aula 17): lie factor, razão dados-tinta, tinta proporcional, eixos truncados e crítica.
- As figuras são próprias, geradas por `scripts/gerar_figuras_revisao.py`.

## 2026-12-22 · Mapas, campos e armadilhas da cor: Munzner cap. 8 e Wilke caps. 15, 19 e 20

**Decidido.** Os quatro capítulos entram nas aulas 19, 20 e 21, com selo da seção em cada slide. As aulas 20 e 21 ganham os slides completos.

| Seção | Aula | Slides |
|---|:-:|---|
| Wilke §19.1 | 19 | Cores demais |
| Wilke §19.1 (cores saturadas) e §19.2 | 18 | Cor e tamanho da marca; O problema do arco-íris (já existiam; só ganharam o selo) |
| Wilke §19.3 | 19 | Daltonismo e tipo de paleta; Uma paleta pronta: Okabe e Ito |
| Wilke §20.1 e 20.2 | 19 | Repetir o atributo em dois canais (já existia); A legenda na ordem das linhas |
| Munzner §8.1 a 8.3 | 20 | Geometria ou campo?; Por que usar a posição dada?; Um mapa é uma abstração; Coroplético |
| Wilke §15.1 | 20 | A Terra não cabe no papel; Qual projeção usar? |
| Wilke §15.2 | 20 | Mapas são feitos de camadas |
| Wilke §15.3 e 15.4 | 20 | Total ou densidade?; Contínua ou em faixas?; Área grande não é importância |
| Munzner §8.4 | 21 | De onde vêm esses dados; Um campo, três desenhos; Como ler as isolinhas; Do plano ao volume |
| Munzner §8.5 | 21 | Campos vetoriais; Quatro jeitos de ver o fluxo; Glifos: a seta; Linhas de fluxo; Textura e feições |
| Munzner §8.6 | 21 | Uma palavra sobre tensores |

- Ficam fora, por serem avançados para o 1º período: isosuperfícies flexíveis, funções de transferência multidimensionais e linhas de fluxo agrupadas por semelhança.
- Do capítulo 8, só a Fig. 8.1 está no pacote CC BY 4.0. As outras são de outros autores e são citadas com a página. A licença do Wilke (CC BY-NC-ND) não permite adaptar as figuras. Os textos são resumos próprios e os gráficos são nossos: `scripts/gerar_figuras_mapas.py`, `gerar_figuras_campos.py` e `gerar_figuras_legendas.py`.
- Fonte e sumidouro: a p. 189 do livro associa "attracting" a fontes e "repelling" a sumidouros, o contrário do uso corrente. O slide segue o uso corrente, com aviso nas notas.
- A malha dos municípios foi regravada no sentido horário, exigido pelo `px.choropleth`. Sem isso, o mapa do exercício 2 sairia errado.
- Os mapas interativos não dependem de internet. As leituras da semana 11 não mudam.

## 2026-12-22 · Integridade gráfica (aula 17) e leis da Gestalt (aula 6)

**Decidido.** Os slides que estavam em construção nas aulas 6 e 17 ficam completos.

| Assunto | Aula | Fonte |
|---|:-:|---|
| Leis da Gestalt | 6 | Wagemans et al. (2012), revisão gratuita; Munzner §5.5.5 |
| Lie factor e razão dados-tinta | 17 | Tufte (1983), por fontes secundárias; Bateman et al. (2010) |
| Tinta proporcional | 17 | Wilke §17.1 a 17.3 |
| Eixos truncados | 17 | Wilke §17.1; Yang et al. (2021); Correll et al. (2020) |
| Crítica de gráficos reais | 17 | GloboNews (2014), Fox News (2012) e Reuters (2014) |

- O Ware (cap. 6) e o Tufte não estavam disponíveis: os slides não citam página nem seção desses livros. Quando houver acesso, vale conferir e completar os selos.
- Nenhuma imagem de terceiros entra no repositório. Os casos reais são redesenhos próprios, com link para uma página que descreve ou mostra o original.
- A licença do Wilke (CC BY-NC-ND) não permite adaptar as figuras: os gráficos são próprios, gerados por `scripts/gerar_figuras_integridade.py`.

## 2026-12-23 · Redes e árvores: Munzner cap. 9 (aula 25)

**Decidido.** O capítulo 9 entra só na aula 25, que fica completa. O treemap, já visto na aula 16, volta apenas como desenho de árvore.

| Seção | Slides |
|---|---|
| §9.1 | Três formas de dispor uma rede |
| §9.2 | Árvores em nó-aresta; Distância se conta em passos; Layout de forças; Perto quer dizer ligado?; A bola de pelos |
| §9.3 | A rede vira tabela; O que cabe na matriz |
| §9.4 | A bola de pelos (densidade); Padrões para aprender a ver; Nó-aresta ou matriz? |
| §9.5 | Treemap: a árvore por dentro; Uma árvore, cinco desenhos; Rede composta |

- Só a Fig. 9.1 está no pacote CC BY 4.0. As outras são de outros autores e são citadas com a página. Os textos são resumos próprios, e os exemplos, nossos: `scripts/gerar_figuras_redes.py`.
- O exemplo é a rede de divisas dos 146 municípios (`dados/vizinhanca_sul_de_minas.csv`), derivada da malha do IBGE por `scripts/gerar_rede_vizinhanca.py`.
- Na p. 206, o texto do livro inverte a relação entre nós e ligações. Os slides seguem a tabela da mesma página e a §9.4 (até cerca de quatro ligações por nó), com aviso nas notas.
- Ficam fora: redes dinâmicas, mínimos locais e a parada automática do layout de forças (§9.2).
- No estudo da semana 14, "abstração de dados e de tarefas" é a aplicação dos caps. 2 a 4 ao projeto, e não leitura nova.

## 2026-12-23 · Capítulos 1, 2, 3 e 5 da Knaflic (aulas 31 e 32)

**Decidido.** Com o capítulo 4, que já estava nos slides, os cinco primeiros capítulos de *Storytelling with Data* ficam cobertos. A aula 31 fica completa. A aula 32 ganha "Pensar como designer" e o storyboard.

| Capítulo (páginas da edição em inglês) | Aula | Slides |
|---|:-:|---|
| 1 (19–31) | 31 | Apresentar não é descobrir (já existia); Três perguntas antes do gráfico; O mesmo dado, três públicos; Ao vivo ou por escrito?; A grande ideia, em uma frase |
| 1 (31–33) | 32 | Antes da história: storyboard no papel |
| 2 (35–49, 66–69) | 31 | Escolha do visual; Às vezes, basta o número; Slopegraph; Dois eixos verticais: separe |
| 3 (71–73, 81–86, 90–98) | 31 | Eliminação de entulho; Seis cortes; Alinhe e deixe respirar |
| 5 (141–145) | 31 | Títulos: descreva ou conclua?; Palavras no gráfico |
| 5 (127–141, 145–150) | 32 | Pistas de uso; O que mais dá para tirar?; A ordem de leitura; Simples de ler; Estética; E se o público não aceitar? |

- Ficam fora, por já estarem em outras aulas: barras, linhas, dispersão e heatmap (12 e 15), pizza e barras em 100% (16), 3D e eixo truncado (17), leis da Gestalt (6). Também ficam fora o gráfico de cascata e o de quadrados.
- As figuras do livro não têm licença aberta e não entram no repositório. As ideias foram refeitas com dados do Sul de Minas, por `scripts/gerar_figuras_storytelling.py`. Os textos são resumos próprios.
- Atividade em casa da semana 17: em vez de "rever Knaflic caps. 1 a 4", o aluno revê os slides da aula 31 e reescreve o título e as anotações de um gráfico seu, com os mesmos 50 min. Só o capítulo 4 tinha sido leitura obrigatória. Os capítulos 1, 2, 3 e 5 passam a leitura opcional.
- Continuam em construção na aula 32: arco narrativo, gêneros de visualização narrativa, estudos de caso e a oficina de reformulação.

## 2026-12-23 · Aula 32 completa: Knaflic caps. 7 a 9 e Segel e Heer (2010)

**Decidido.** Os quatro tópicos que faltavam na aula 32 ficam prontos. Não há mais slides em construção nas aulas 31 e 32.

| Fonte | Slides |
|---|---|
| Knaflic cap. 7 (167–184) | Arco narrativo; Em que ordem contar?; A história está clara? |
| Segel e Heer §4.3 e 4.4 (1145–1146) | Sete gêneros; Quem conduz: o autor ou o leitor?; Três jeitos de misturar |
| Knaflic cap. 9, casos 2 e 4 (210–218, 227–234) | Caso 1: um gráfico, vários momentos; Caso 2: o espaguete |
| Segel e Heer §3.5 (1143) | Caso 3: o dashboard sem história |
| Knaflic cap. 8 (187–205) | Oficina: refaça o gráfico; Uma reformulação possível |

- Para o projeto final, a aula sugere a estrutura "taça de martíni": o dashboard abre com uma mensagem e só depois oferece os filtros.
- A oficina leva 25 minutos, em trios e no papel, com um gráfico feito para ter defeitos.
- Ficam fora: os casos 1 (fundo escuro), 3 (ordem das categorias, já na aula 15) e 5 (alternativas à pizza, já na aula 16) do capítulo 9, e a tabela completa de táticas do artigo (Fig. 7).
- As figuras do livro e do artigo não entram no repositório. As ideias foram refeitas por `scripts/gerar_figuras_storytelling.py`, com dados do IBGE. O livro da Duarte não foi usado; aparece só como leitura complementar.

## 2026-12-23 · Unidade de interação: Munzner caps. 11, 12 e 14 e a sequência de Dash (aulas 26 a 29)

**Decidido.** Os slides das quatro aulas da unidade 5 ficam completos.

| Seção da Munzner | Aula | Slides |
|---|:-:|---|
| §11.1 a 11.3 | 26 | Manipular a visão; Mudar; Transição animada |
| §11.4 | 26 | Selecionar; Destacar o que foi selecionado |
| §11.5, §11.5.1 e §11.5.3 | 26 | Navegar: a câmera |
| §11.6 | 26 | Fatiar, cortar, projetar |
| §12.1 a 12.3 | 27 | Uma visão só não basta; Justaposição: o que há em comum; Visão geral e detalhe; Small multiples; Brushing e linking |
| §12.4 | 27 | A divisão muda a pergunta; Ordene os quadros pelos dados |
| §12.5 | 27 | Sobrepor ou pôr lado a lado?; Camadas que se distinguem |
| §14.1 a 14.4 | 29 | Foco e contexto; Omitir e sobrepor |
| §14.5 e 14.6 | 29 | Fisheye; Distorção: quatro decisões; O preço da distorção |
| §11.5.2 | 29 | Zoom semântico |

A parte de Dash usa sempre a tabela de café e acrescenta uma ideia por aula:

| Aula | App | Ideia nova |
|:-:|---|---|
| 26 | `app.py` | layout e um callback: uma lista muda um gráfico |
| 27 | `app_encadeado.py`, `app_crossfilter.py` | um controle muda outro; marcar num gráfico muda o outro |
| 28 | `app.py` | dois filtros, aplicados às duas visões por uma função comum |
| 29 | sem app novo | range slider e zoom, em ajustes de uma linha no app da aula 28 |

- O exercício 3 usa as despesas por função, e não o café: a aula mostra a técnica, e o aluno a aplica a outros dados.
- As aulas 26 a 28 ganham notebook para o Colab. Slides, apps, notebooks e telas saem do mesmo código (`scripts/gerar_apps_dash.py`).
- O código evita o que não foi ensinado: compreensão de listas, classes e estilo em CSS além de "lado a lado".
- D3 aparece só como demonstração: quatro páginas interativas próprias (`scripts/gerar_demos_d3.py`) e um trecho de código para ler na aula 29. O D3 (licença ISC) fica em `recursos/d3/`, para os slides funcionarem sem internet.
- Das figuras dos capítulos, só as 11.1, 12.6, 12.8 e 14.1 entram, do pacote CC BY 4.0. As de outros autores são citadas com a página. As demais são próprias (`scripts/gerar_figuras_interacao.py`).
- A §12.4.3 trata os dados de cevada da fazenda Morris como errados. O slide fala em suspeita e cita Wright (2013), que contesta essa conclusão.
- Ficam fora: HyperSlice, partição recursiva (HiVE), feixes de arestas, campos de magnificação e a matemática da geometria hiperbólica.

## 2026-12-23 · Slides das aulas 24 e 36

**Decidido.** As aulas 24 (lançamento do projeto) e 36 (retrospectiva) ficam completas.

- **Aula 24:** segue as regras de `projeto/index.qmd`, sem criar outras. A ordem passa a ser problema, público, dados e abstração, como no modelo aninhado. A abstração retoma as aulas 3 e 4 com um exemplo do café (ficha dos dados, tabela de tarefas e esboço do painel).
- As duas sugestões da aula 32 já aparecem no lançamento: abrir o dashboard com uma mensagem antes dos filtros e começar a apresentação pela conclusão. São sugestões, e não requisitos.
- **Aula 36:** a retrospectiva ocupa 50 dos 100 minutos e deixa o resto para o Instrumento de Recuperação de Aprendizagem, marcado para a mesma aula. A avaliação da disciplina é anônima, em papel, seguida de conversa.
- As figuras são próprias, com dados do IBGE e do Tesouro Nacional, geradas por `scripts/gerar_figuras_projeto.py`.

Pendente, antes de 2/6: tamanho dos grupos (o enunciado calcula o tempo para três ou quatro pessoas, mas não fixa a regra); critérios de avaliação do projeto, ainda "a definir"; duração das apresentações e divisão dos grupos entre as aulas 34 e 35; arquivos filtrados que faltam para os temas 1 (Comex Stat), 3 (tábuas do IBGE) e 5 (Novo CAGED).

## 2026-12-23 · Livro próprio da disciplina

**Decidido.** O site ganha um livro do professor, em português, escrito, publicado e revisado capítulo a capítulo ao longo da disciplina, como no site de [Algoritmos e Estruturas de Dados I](https://pagliares.github.io/algoritmos-e-estrutura-de-dados-1/livro/). O motivo é que parte da bibliografia está em inglês, e não se sabe se os alunos leem bem nesse idioma.

- A bibliografia da ementa não muda. O livro é material de apoio e cita as fontes.
- O texto e os exemplos são originais, e não tradução dos livros da bibliografia. Os termos usados em inglês no mercado aparecem ao lado da tradução.
- Fica na pasta `livro/`, no mesmo projeto Quarto do site: item no menu logo depois de Início, menu lateral com os capítulos, chamada na página inicial e link em cada página de aula com capítulo.
- Cada capítulo tem um selo de situação: em breve, em construção ou publicado. Todos começam em "em breve", só com os temas previstos.
- O Estudo da semana não muda agora. Quando um capítulo for publicado, ele pode entrar no lugar da leitura em inglês, dentro das mesmas 3h20.

## 2026-12-23 · Título e capítulos do livro

**Em avaliação.** O título é *Visualização de Dados com Python*. São 24 capítulos, nas mesmas unidades do cronograma.

- Quase sempre há um capítulo por aula. Juntam duas aulas os capítulos 6 (aulas 7 e 8), 13 (15 e 16) e 15 (18 e 19).
- O capítulo 18, sobre redes e árvores, acompanha a aula 25, mas fica na unidade 4, como no cronograma.
- As aulas de apresentação, revisão, prova, projeto e retrospectiva não têm capítulo.
- Continua valendo a regra da entrada "Livro-texto": nada adaptado de Munzner, a não ser as figuras com licença CC BY 4.0, com atribuição.

## 2026-12-23 · Capítulos, seções e PDF do livro

**Decidido.** No livro, "unidade" passa a se chamar "capítulo". São seis capítulos, um por unidade da disciplina, e os textos de cada aula viram seções numeradas dentro deles (1.1, 1.2...). O livro ganha um PDF para baixar, na página "Sobre o livro".

- Substitui os números de capítulo da entrada "Título e capítulos do livro": os antigos capítulos são agora as seções, na mesma ordem e com os mesmos temas.
- No cronograma, nas páginas das aulas e no programa de ensino, a divisão da disciplina continua a se chamar "unidade".
- O selo de situação (em breve, em construção, publicada) fica em cada seção.
- O PDF é gerado a cada publicação do site por `scripts/livro-pdf.js`, com capa, data da versão, sumário com números de página e links para as páginas das aulas. As seções ainda não escritas aparecem com o selo "Em breve" e os temas previstos.

## 2026-12-23 · Capítulo 1 do livro

**Decidido.** O capítulo 1 está completo na seção 1.1, com o selo "Publicada". O professor aprovou o texto, e o tom vale de modelo para os demais capítulos: primeira pessoa, frases curtas e exemplos da região.

- A seção segue o modelo de `livro/_modelo-secao.qmd`: um problema com dados da região, os conceitos a partir dele, exercícios com respostas, resumo e fontes comentadas.
- Além do quarteto de Anscombe, a seção usa um par real: Areado e Monsenhor Paulo têm a mesma média e o mesmo desvio padrão na produção de café, com histórias diferentes. A definição de visualização é própria.
- O mesmo dado aparece em dois gráficos: dez painéis para analisar e um gráfico com mensagem para comunicar.
- Nenhuma figura vem de Munzner. O quarteto foi redesenhado a partir dos dados do artigo de 1973. As figuras são geradas por `scripts/gerar_figuras_livro.py`.

## 2026-12-23 · Capítulo 2 do livro

**Em avaliação.** Rascunho das seções 2.1 a 2.4, com o selo "Em construção" até a revisão do professor. O tom e o formato são os do capítulo 1.

- O vocabulário e a classificação dos canais são de Munzner, citada no texto. A explicação, os exemplos, os exercícios e todas as figuras são próprios. Nenhuma figura do livro dela foi usada.
- Seção 2.1: a média do código do IBGE e a diferença entre exportar e colher café em Varginha mostram por que a semântica importa.
- Seção 2.2: a mesma tabela de café atende a três pedidos. O modelo aninhado é explicado com um caso inventado, a fila da biblioteca.
- Seção 2.3: um teste com cinco canais abre a seção. As figuras usam a safra de 2024.
- Seção 2.4: as figuras de destaque, Gestalt e lei de Weber usam pontos inventados. Os retângulos mostram que canais integrais podem ajudar, porque área vezes rendimento é a produção.

## 2026-12-23 · App modelo do exercício 3 e dados do projeto

**Decidido.** Ficam prontos o `app.py` modelo do exercício 3 e os arquivos que faltavam para os temas 1, 3 e 5 do projeto.

- **App modelo** (`exercicios/exercicio-03/app.py`): mostra uma dispersão da população pelo gasto com educação por habitante em 2024. A segunda visão, o filtro e a seleção ficam para o aluno, em lugares marcados com o número da tarefa.
- **Café:** exportação por município, ano e país, 2000 a 2025, da API do Comex Stat. O site de arquivos do MDIC continua com o certificado vencido.
- **Mortalidade:** tábuas de Minas Gerais e do Brasil da Revisão 2024 das Projeções da População, em vez das tábuas anuais antigas, que mudam de metodologia no meio da série e só cobrem o país. Entra também a tábua completa do Brasil de 2025.
- **Emprego:** estoque, admissões e desligamentos por município e mês, de janeiro de 2020 a outubro de 2026. As tabelas do Ministério não trazem o setor por município. Por isso, a pergunta sugerida no slide da aula 24 passou de "Que setores mais contratam?" para "Que municípios mais criaram vagas desde 2020?".
- Os arquivos são gerados por `scripts/preparar_dados_projeto.py`. Em 2027, antes de 2/6, vale rodá-lo de novo para incluir os meses e o ano novos.

## 2026-12-23 · Regras do projeto final

**Decidido.** O professor aprovou as regras em 23/12/2026, para uma turma de 20 alunos. Resolve as pendências de grupos, critérios e apresentações da entrada "Slides das aulas 24 e 36".

- **Grupos:** cinco grupos de quatro pessoas. Se o número de alunos mudar, alguns ficam com três. Mantém a estimativa de 30 a 40 horas por grupo.
- **Critérios:** etapas intermediárias, 20%; versão final, 65%; apresentação, 15%, com nota individual. Três níveis por critério (100%, 50% e 0%).
- **Apresentações:** 15 minutos por grupo, os cinco na aula 35 (cerca de 85 minutos, com abertura e fechamento). A ordem sai por sorteio na aula 30. Substitui a divisão em duas aulas da entrada "18 semanas e 36 aulas".
- **Aula 34:** passa a ser a oficina final do projeto, o que também evita o choque das apresentações com a Prova Especial.
- **Entrega** da versão final em 7/7, às 21h, no início das apresentações, para que os grupos aproveitem a oficina da véspera.

Pendente: horário da Prova Especial, marcada para 6/7, o mesmo dia da aula 34. O professor ainda não sabe o horário. O PDF oficial do programa de ensino ainda diz que o projeto é apresentado nas aulas 34 e 35: corrigir no sistema acadêmico e trocar o arquivo.

## 2026-12-23 · Capítulos 3 a 6 do livro

**Em avaliação.** Nesta primeira passagem, o professor faz só revisões por cima, até o livro ficar completo. A releitura com calma, desde o início, vem depois. Por isso, as seções dos capítulos 3 a 6 saem com o selo "Em construção", no tom e no formato do capítulo 1.

- Todo o código das seções foi executado com os arquivos da pasta `dados/`, e os números do texto foram conferidos com o resultado.
- **Capítulo 3:** os exemplos usam café, educação, óbitos e emprego do Sul de Minas. O erro de declaração de Varginha (2022 e 2023) abre a seção 3.6. O paradoxo de Simpson usa os pinguins de Palmer e uma tabela inventada de dois hospitais. A seção 3.7 tem gráficos interativos no site e uma versão parada deles no PDF.
- **Capítulo 4:** os exemplos são do Sul de Minas, menos três: o mapa-múndi das projeções, o cartograma dos estados e os campos da seção 4.5, em que relevo e vento são inventados, com aviso na legenda. A seção 4.2 calcula o fator de mentira com a receita por habitante de Pouso Alegre e de Varginha.
- **Capítulo 5:** as quatro seções constroem apps em Dash com os gastos das prefeituras e o emprego. O código sai do próprio texto e vai para `livro/apps/`, com `scripts/gerar_apps_livro.py`, que também faz as telas. As demonstrações em D3 são as das aulas 26, 27 e 29.
- **Capítulo 6:** a história da seção 6.1 é o café vendido aos Estados Unidos em 2025. A tarifa extra entra como anotação, sem ser tratada como causa. O público, a diretoria de uma cooperativa, é inventado, e o texto avisa.
- As figuras são geradas por `scripts/gerar_figuras_livro_cap3.py` e pelos scripts dos outros capítulos, com o estilo comum de `scripts/livro_comum.py`. As interativas saem de `scripts/gerar_figuras_plotly.py`, que passou a aceitar uma seção do livro.

## 2026-12-23 · Trechos do PR 98 no livro

**Em avaliação.** Os capítulos 3 a 6 foram escritos duas vezes, em conversas separadas. A versão do PR 97 fica como base, e doze seções recebem trechos da versão do PR 98, reescritos com os exemplos do livro.

- **Entraram:** o preço da saca, como exercício (3.1); juntar tabelas com `merge` (3.2); duas turmas com o mesmo boxplot (3.4); o caso de Berkeley (3.5); o formato longo com `melt` (3.6); raio contra área (4.2); o recorte que muda o mapa (4.4); botões sem app (5.1); matriz de dispersão ligada (5.2); privacidade quando sobram poucos casos (5.3); três modos de foco num mapa (5.4); e o gráfico de inclinação (6.1).
- **Ficaram de fora por repetir o que a seção já tem:** o gráfico em quatro passos (3.3), a abertura com o nome dos pontos (3.7), o treemap dos destinos (4.1), as três paletas (4.3), os estados em quadrados (4.4), o caminho até Extrema (4.6) e o preço em três painéis (6.2).
- **Ficou de fora pela licença:** o relevo de um vulcão real (4.5), porque os dados vêm com a licença GPL. O relevo da seção continua inventado, com aviso.
- Os números foram refeitos com os arquivos de `dados/`. Nenhum app do PR 98 foi trazido.

## 2026-12-23 · Notebooks modelo dos exercícios 1 e 2

**Em avaliação.** Os dois notebooks prometidos nos enunciados ficam em `exercicios/exercicio-01/modelo.ipynb` e `exercicios/exercicio-02/modelo.ipynb`, com link para o Colab na página de cada exercício.

- **Exercício 1:** carrega um dos três datasets, à escolha do aluno, e traz uma seção para cada tarefa. Nenhum gráfico vem pronto.
- **Exercício 2:** carrega a tabela e a malha, confere se os 146 municípios foram ligados e desenha um mapa de uma cor só. O indicador, a normalização e o mapa de cor ficam para o aluno.
- Os modelos rodam do início ao fim antes de o aluno preencher qualquer coisa.

## 2026-12-23 · Página "Professor" passa para o site pessoal

**Decidido.** A apresentação do professor fica só no site pessoal, <https://pagliares.github.io/>, em vez de repetida no site de cada disciplina. O item "Professor" do menu e o nome no rodapé levam para lá.

- Sai o arquivo `professor.qmd`. No lugar dele, `professor.html` redireciona o endereço antigo para o site pessoal.
- A foto e os dados do professor continuam na capa, no rodapé e nos slides.

## 2026-12-23 · Nota sobre o uso de IA no livro

**Decidido.** O livro declara o uso de inteligência artificial, com um texto que o professor trouxe de outro livro e pediu para adaptar. A nota fica na página do livro, antes do registro de mudanças, e abre o PDF, logo depois do sumário.

- O texto é escrito uma vez só, em `livro/index.qmd`. O `scripts/livro-pdf.js` o copia para o PDF.
- Mudou em relação ao original: saiu a menção a leis, que este livro não cita, e entraram os códigos. O original apontava para uma seção sobre como declarar o uso de IA, que não existe aqui. A nota aponta para a 3.1, que trata do uso de IA para programar.
