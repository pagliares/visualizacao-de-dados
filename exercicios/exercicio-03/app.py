# Exercício 3 · App modelo
# Visualização de Dados · Prof. Rodrigo Martins Pagliares · ICSA/UNIFAL-MG
#
# O app já carrega os dados, monta a página e mostra UMA visão.
# Os comentários "PASSO" indicam onde entra cada tarefa do enunciado.
# Para rodar: python app.py. Depois, abra o endereço que aparece no terminal.

from dash import Dash, dcc, html
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------------- dados
# Cada linha é a despesa de um município, em um ano, com uma função (saúde, educação...).

pasta = ("https://raw.githubusercontent.com/pagliares/"
         "visualizacao-de-dados/main/dados/")
despesas = pd.read_csv(pasta + "despesas_funcao_sul_de_minas_2015_2024.csv")

# Dado derivado: em reais por habitante, dá para comparar municípios de tamanhos diferentes.
despesas["reais_por_habitante"] = (despesas["despesa_empenhada_reais"]
                                   / despesas["populacao"])

# A primeira visão usa só uma função e um ano.
educacao = despesas[despesas["funcao"] == "Educação"]
educacao24 = educacao[educacao["ano"] == 2024]

# PASSO 4 (filtro): escreva aqui a função filtrar, como na aula 28.
# As duas visões vão chamar essa mesma função.


# ---------------------------------------------------------------- primeira visão

def desenhar_dispersao(tabela):
    """Um ponto por município: população e gasto com educação por habitante."""
    fig = px.scatter(tabela, x="populacao", y="reais_por_habitante",
                     hover_name="municipio", custom_data=["municipio"],
                     log_x=True,        # poucos municípios grandes: a escala log separa os pequenos
                     title="Educação: gasto por habitante em 2024",
                     labels={"populacao": "População (escala logarítmica)",
                             "reais_por_habitante": "Reais por habitante"})
    fig.update_xaxes(tickvals=[2000, 5000, 10000, 20000, 50000, 100000],
                     ticktext=["2 mil", "5 mil", "10 mil", "20 mil", "50 mil", "100 mil"])
    fig.update_yaxes(rangemode="tozero")
    fig.update_layout(dragmode="select")    # arrastar o mouse marca pontos (PASSO 5)
    return fig


# PASSO 3 (segunda visão): escreva aqui outra função, que devolve um gráfico diferente
# dos mesmos dados. A tabela educacao tem os anos de 2015 a 2024.
# Cuidado: Varginha declarou valores errados em 2022 e 2023, cerca de nove vezes maiores.


# ---------------------------------------------------------------- página

metade = {"width": "50%"}
app = Dash()
app.layout = html.Div([
    html.H1("Despesas dos municípios do Sul de Minas"),

    # PASSO 4 (filtro): ponha aqui o controle (Dropdown, Slider ou Checklist).

    html.Div([
        dcc.Graph(id="dispersao", figure=desenhar_dispersao(educacao24), style=metade),
        # PASSO 3 (segunda visão): ponha aqui o segundo dcc.Graph, com outro id.
    ], style={"display": "flex"}),

    html.P("Fonte: Tesouro Nacional, SICONFI."),
])

# ---------------------------------------------------------------- callbacks
# PASSO 4 (filtro): um callback para cada visão, com o controle como Input.
#     Apague também figure=... da dispersão: quem passa a desenhar é o callback.
# PASSO 5 (brushing e linking): acrescente Input("dispersao", "selectedData")
#     ao callback da segunda visão.
# Lembre de importar Input e Output na primeira linha de import.


app.run(debug=True)
