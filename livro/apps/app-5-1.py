from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

endereco = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/dados/"
despesas = pd.read_csv(endereco + "despesas_funcao_sul_de_minas_2015_2024.csv")

gastos = despesas[despesas["ano"] == 2024].copy()
gastos["por_habitante"] = gastos["despesa_empenhada_reais"] / gastos["populacao"]
municipios = sorted(gastos["municipio"].unique())

app = Dash()

app.layout = html.Div([
    html.H1("Para onde vai o dinheiro da prefeitura?"),
    dcc.Dropdown(id="municipio", options=municipios, value="Varginha", clearable=False),
    dcc.Graph(id="barras"),
    html.P("Fonte: Tesouro Nacional, SICONFI, 2024."),
])

@app.callback(
    Output("barras", "figure"),       # o que será trocado
    Input("municipio", "value"),      # o que dispara a troca
)
def desenhar_barras(nome):
    maiores = gastos[gastos["municipio"] == nome].nlargest(8, "por_habitante")
    fig = px.bar(maiores, x="por_habitante", y="funcao", range_x=[0, 4200],
                 template="plotly_white", title=nome,
                 labels={"por_habitante": "Reais por habitante", "funcao": ""})
    fig.update_yaxes(autorange="reversed")     # a maior em cima
    return fig

app.run(debug=True)
