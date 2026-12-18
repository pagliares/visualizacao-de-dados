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

## 2026-12-18 · Vínculo institucional

**Decidido.** O nome do professor vem acompanhado do vínculo com o Instituto de Ciências Sociais Aplicadas (ICSA) da UNIFAL-MG, que oferece o bacharelado em Ciência de Dados. O vínculo aparece no rodapé e na página inicial do site, no slide de título das aulas, nos enunciados, nos notebooks, no README e no modelo de cabeçalho dos slides. A LICENSE continua só com o nome, porque o titular dos direitos é a pessoa.
