# Dados

Conjuntos de dados usados nas aulas e nos exercícios. Prefira arquivos pequenos (até alguns MB). Conjuntos maiores devem ser lidos direto da fonte por URL no notebook.

Para cada arquivo, registre aqui a fonte, a licença e a data de obtenção.

## Recorte

Quase todos os arquivos abaixo cobrem os **146 municípios da mesorregião Sul/Sudoeste de Minas** (IBGE, código 3110), onde fica Varginha. A coluna `cod_ibge` (7 dígitos) liga as tabelas entre si e à malha.

## Arquivos

| Arquivo | Conteúdo | Linhas × colunas | Tamanho | Usado em | Fonte | Obtido em |
|---|---|:-:|:-:|---|---|:-:|
| `despesas_funcao_sul_de_minas_2023.csv` | Despesa empenhada por função de governo, um município por linha | 146 × 31 | 36 KB | Exercício 1 | Tesouro Nacional, SICONFI, DCA Anexo I-E ([API](https://apidatalake.tesouro.gov.br/docs/siconfi/)) | 18/12/2026 |
| `obitos_sul_de_minas_2020.csv` | Óbitos de residentes, um óbito por linha | 19.926 × 14 | 2,2 MB | Exercício 1 | Ministério da Saúde, SIM, microdados do OpenDataSUS | 18/12/2026 |
| `cafe_sul_de_minas_2000_2024.csv` | Café em grão: área colhida, quantidade, rendimento e valor da produção, por município e ano | 3.650 × 8 | 212 KB | Exercício 1 | IBGE, Produção Agrícola Municipal, [SIDRA 1613](https://sidra.ibge.gov.br/tabela/1613) | 18/12/2026 |
| `malha_sul_de_minas.geojson` | Polígonos dos 146 municípios (propriedade `codarea` = código IBGE) | 146 feições | 206 KB | Aula 20 e exercício 2 | IBGE, [API de malhas](https://servicodados.ibge.gov.br/api/docs/malhas?versao=3), qualidade intermediária | 18/12/2026 |
| `indicadores_sul_de_minas.csv` | Indicadores por município (lista abaixo) | 146 × 11 | 16 KB | Exercício 2 | IBGE (SIDRA 4709, 4714, 5938, 1613) e Tesouro Nacional (SICONFI, DCA Anexo I-C) | 18/12/2026 |
| `despesas_funcao_sul_de_minas_2015_2024.csv` | Despesa empenhada por município, função e ano, formato longo | 23.357 × 8 | 1,7 MB | Exercício 3 e projeto | Tesouro Nacional, SICONFI, DCA Anexo I-E | 18/12/2026 |
| `indicadores_ufs_2022.csv` | População, área, PIB e PIB por habitante das 27 unidades da federação | 27 × 7 | 2 KB | Aula 20 | IBGE (SIDRA 4709, 4714 e 5938) | 22/12/2026 |
| `malha_ufs_brasil.geojson` | Polígonos das 27 unidades da federação (`codarea` = código IBGE) | 27 feições | 98 KB | Aula 20 | IBGE, API de malhas, qualidade mínima | 22/12/2026 |
| `paises_110m.geojson` | Contornos dos países, escala 1:110 milhões | 177 feições | 171 KB | Aula 20 | [Natural Earth](https://www.naturalearthdata.com/), pelo pacote `world-atlas` 2.0.2 | 22/12/2026 |
| `vizinhanca_sul_de_minas.csv` | Rede de divisas: cada linha é um par de municípios que fazem divisa | 381 × 4 | 16 KB | Aula 25 | Derivado de `malha_sul_de_minas.geojson` (IBGE) por `scripts/gerar_rede_vizinhanca.py` | 23/12/2026 |
| `exportacao_cafe_sul_de_minas_2000_2025.csv` | Exportação de café (posição SH4 0901), por município, ano e país de destino | 10.473 × 7 | 664 KB | Projeto, tema 1 | MDIC, Comex Stat, dados por município ([API](https://api-comexstat.mdic.gov.br/docs)) | 23/12/2026 |
| `tabuas_mortalidade_mg_brasil_2000_2070.csv` | Tábuas de mortalidade de Minas Gerais e do Brasil, por ano, sexo e faixa etária | 8.520 × 10 | 608 KB | Projeto, tema 3 | IBGE, [Projeções da População, Revisão 2024](https://ftp.ibge.gov.br/Projecao_da_Populacao/Projecao_da_Populacao_2024/), tabela 5 | 23/12/2026 |
| `tabua_completa_mortalidade_brasil_2025.csv` | Tábua completa do Brasil em 2025, idade a idade, por sexo | 273 × 6 | 10 KB | Projeto, tema 3 | IBGE, [Tábuas Completas de Mortalidade](https://ftp.ibge.gov.br/Tabuas_Completas_de_Mortalidade/) | 23/12/2026 |
| `emprego_formal_sul_de_minas_2020_2026.csv` | Emprego com carteira, por município e mês, de janeiro de 2020 a outubro de 2026 | 11.972 × 9 | 668 KB | Projeto, tema 5 | Ministério do Trabalho e Emprego, [Novo CAGED](https://www.gov.br/trabalho-e-emprego/pt-br/assuntos/estatisticas-trabalho/novo-caged), tabela 8.1 | 23/12/2026 |
| `relevo_maungawhau.csv` | Altitude, em metros, do vulcão Maungawhau (Auckland), numa grade com pontos a cada 10 m, sem cabeçalho | 87 × 61 | 21 KB | Livro, seção 4.5 | Conjunto `volcano` da linguagem R, pela [cópia do Plotly](https://github.com/plotly/datasets/blob/master/volcano.csv) | 23/12/2026 |

Os quatro arquivos usados no projeto (exportação, tábuas e emprego) são gerados por `scripts/preparar_dados_projeto.py`, que explica no início como atualizá-los.

As tábuas de mortalidade cobrem Minas Gerais e o Brasil, porque o IBGE não as publica por município. Os arquivos das unidades da federação e dos países fogem do recorte regional: servem para as projeções e para o cartograma da aula 20.

## Licença

Todos são dados públicos de órgãos federais, publicados como dados abertos nos termos da Política de Dados Abertos do Poder Executivo federal (Decreto nº 8.777/2016), que permite uso e redistribuição livres com citação da fonte. Nenhum dos portais consultados exibe uma licença específica (como CC BY) nas páginas desses conjuntos. As páginas do MDIC e do Ministério do Trabalho no gov.br trazem no rodapé a licença CC BY-ND 3.0 para o conteúdo do site, sem dizer se ela alcança os dados. Os arquivos daqui são recortes desses dados, com os valores publicados. Cite sempre a fonte: "Fonte: IBGE", "Fonte: Tesouro Nacional, SICONFI", "Fonte: Ministério da Saúde, SIM", "Fonte: MDIC, Comex Stat" ou "Fonte: Ministério do Trabalho e Emprego, Novo CAGED".

Os dados de segurança pública da SEJUSP-MG (tema 4 do projeto) aparecem no portal de Minas Gerais como "Nenhuma licença fornecida". Por isso não são copiados para cá: o notebook do grupo deve ler os arquivos direto de [dados.mg.gov.br](https://dados.mg.gov.br/dataset/crimes-violentos).

Os contornos do Natural Earth estão em domínio público.

O relevo do Maungawhau não é dado público brasileiro: foi digitalizado por Ross Ihaka de um mapa topográfico e é distribuído com o R, sob licença GPL. A documentação do R avisa que os valores não devem ser tomados como exatos.

## Observações por arquivo

### Malhas (GeoJSON)

- O contorno externo de cada polígono segue o **sentido horário**, que é o que o Plotly espera em `px.choropleth`. As malhas do IBGE vêm no sentido contrário e foram invertidas. Sem isso, o Plotly pinta o mundo inteiro, e não o município. Ao baixar outra malha, faça a mesma correção.

### Rede de divisas

- Só entram pares que compartilham um trecho de divisa. São Tomé das Letras e São Bento Abade se tocam num único ponto da malha e ficaram de fora.
- As divisas com municípios de fora da região não aparecem. Por isso, quem está na borda tem menos vizinhos aqui do que na realidade.

### Despesas por função (FINBRA/SICONFI)

- Valores em reais correntes, na coluna "Despesas Empenhadas", como cada prefeitura declarou ao Tesouro.
- A coluna `populacao` é a estimativa que o próprio SICONFI usa em cada ano.
- Célula vazia no arquivo de 2023 indica função sem despesa declarada, ou município sem declaração.
- **Erro real de declaração:** os valores de **Varginha em 2022 e 2023** são idênticos entre si e cerca de nove vezes maiores que os de 2021 e 2024 (total de R$ 8,3 bilhões, contra R$ 589 milhões em 2021 e R$ 923 milhões em 2024). Os dados foram mantidos como publicados, porque servem para discutir outliers e qualidade de dados. Nenhum outro município apresenta salto desse tamanho.

### Óbitos (SIM)

- Óbitos de 2020 de pessoas que **residiam** num dos 146 municípios. O arquivo de 2023 estava fora do ar no portal do Ministério da Saúde em 18/12/2026. 2020 é o primeiro ano da pandemia de COVID-19, que aparece no capítulo "Códigos especiais".
- Para reduzir o risco de identificar pessoas em municípios pequenos, o arquivo guarda só o mês do óbito, sem dia, data de nascimento, ocupação ou estabelecimento.
- Os códigos do Ministério da Saúde foram trocados por rótulos em português. Valores "ignorado" (código 9) e campos não preenchidos ficaram vazios.
- `idade_anos` vale 0 para menores de 1 ano.
- `circunstancia_morte_nao_natural` só é preenchida em mortes por causas externas, por isso fica vazia na maioria das linhas.
- `capitulo_cid10` foi derivado do código `causa_basica_cid10`.

### Café (PAM)

- Área em hectares, quantidade em toneladas, rendimento em kg/ha e valor em mil reais correntes.
- Célula vazia indica município sem produção de café informada naquele ano, ou valor não divulgado pelo IBGE.

### Exportação de café (Comex Stat)

- **O município é o do domicílio fiscal da empresa que exporta**, e não o da lavoura. Em 2024, Varginha exportou 464 mil toneladas e colheu 11 mil. Este arquivo mostra onde estão os exportadores; para saber onde o café é produzido, use o da PAM.
- Peso líquido em quilogramas e valor FOB em dólares correntes (sem o frete e o seguro internacionais). Para preço médio, divida o valor pelo peso; em 8 linhas o peso é zero.
- A posição 0901 inclui café em grão, torrado e descafeinado. O café solúvel fica em outra posição (2101) e não entra.
- Só aparecem os 60 municípios que exportaram em algum ano. Município, ano ou país ausente quer dizer que não houve exportação registrada.
- Os nomes dos países são os do MDIC. Alguns deixaram de existir, como a Iugoslávia.

### Tábuas de mortalidade (IBGE)

- `tipo` separa a **estimativa** (2000 a 2022, com dados observados) da **projeção** (2023 a 2070, um cenário calculado pelo IBGE). Num gráfico, mostre a diferença.
- `taxa_mortalidade_por_mil`: óbitos por mil pessoas-ano na faixa. `prob_morte_por_mil`: probabilidade de morrer antes de chegar à faixa seguinte, por mil. `sobreviventes`: quantos, de 100 mil nascidos, chegam ao início da faixa. `expectativa_de_vida`: anos que restam, em média, a quem chega ao início da faixa.
- As faixas têm tamanhos diferentes (menos de 1 ano, 1 a 4, depois de 5 em 5). Para comparar faixas, use a taxa, e não a probabilidade.
- A expectativa de vida **ao nascer** é a da linha com `idade_inicial` igual a 0.
- A queda de 2020 e 2021 é o efeito da pandemia: em Minas, de 77,2 anos em 2019 para 74,0 em 2021.
- Não junte estes números com as tábuas anuais antigas do IBGE (até 2021), feitas com a metodologia anterior.
- A tábua completa de 2025 traz também `obitos`: mortes entre uma idade e a seguinte, em 100 mil nascidos.

### Emprego formal (Novo CAGED)

- `estoque` é o total de vínculos com carteira no fim do mês; `saldo` é admissões menos desligamentos. É a série **com ajustes**, que inclui as declarações entregues fora do prazo.
- Só entra o emprego **com carteira**. Trabalho informal, por conta própria e servidores estatutários ficam de fora.
- 2026 vai só até outubro: não compare o total desse ano com o dos anos completos.
- Dezembro costuma ter saldo negativo e há safras no meio do ano. Compare um mês com o mesmo mês de outro ano.
- **O arquivo não traz o setor de atividade.** O Ministério só publica as tabelas por setor para o país e os estados; por município, o setor está nos microdados.

### Indicadores do exercício 2

| Coluna | Descrição | Fonte |
|---|---|---|
| `populacao_2022` | População residente, Censo 2022 | SIDRA 4709 |
| `area_km2` | Área territorial em km² | SIDRA 4714 |
| `cresc_pop_2010_2022_pct_aa` | Taxa de crescimento geométrico anual da população, 2010 a 2022, em % (pode ser negativa) | SIDRA 4709 |
| `pib_2022_mil_reais` | PIB a preços correntes, em mil reais | SIDRA 5938 |
| `pib_per_capita_2022_reais` | PIB de 2022 dividido pela população do Censo 2022 | Calculado |
| `valor_producao_cafe_2024_mil_reais` | Valor da produção de café em grão (vazio = sem produção) | SIDRA 1613 |
| `receita_corrente_2024_reais` | Receitas correntes brutas realizadas | SICONFI, DCA Anexo I-C |
| `receita_corrente_per_capita_2024_reais` | Receita corrente dividida pela população do Censo 2022 | Calculado |

A receita usa 2024, e não 2023, por causa do erro de declaração de Varginha em 2023.
