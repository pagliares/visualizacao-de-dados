from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

endereco = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/dados/"
despesas = pd.read_csv(endereco + "despesas_funcao_sul_de_minas_2015_2024.csv")

gastos = despesas[despesas["ano"] == 2024].copy()
gastos["por_habitante"] = gastos["despesa_empenhada_reais"] / gastos["populacao"]
total = gastos["municipio"].nunique()

limites = [0, 5000, 10000, 20000, 50000, 200000]
textos = ["0", "5 mil", "10 mil", "20 mil", "50 mil", "200 mil"]

app = Dash()

app.layout = html.Div([
    html.H1("Para onde vai o dinheiro da prefeitura?"),
    html.P("População do município:"),
    dcc.RangeSlider(id="faixa", min=0, max=5, step=1, value=[0, 5],
                    marks={i: textos[i] for i in range(6)}),
    html.P(id="aviso"),
    dcc.Graph(id="barras"),
])

@app.callback(
    Output("barras", "figure"),
    Output("aviso", "children"),
    Input("faixa", "value"),
)
def desenhar_barras(faixa):
    menor, maior = limites[faixa[0]], limites[faixa[1]]
    grupo = gastos[(gastos["populacao"] >= menor) & (gastos["populacao"] < maior)]
    aviso = f"Mostrando {grupo['municipio'].nunique()} de {total} municípios."

    medianas = grupo.groupby("funcao", as_index=False)["por_habitante"].median()
    fig = px.bar(medianas.nlargest(8, "por_habitante"), x="por_habitante", y="funcao",
                 range_x=[0, 4200], template="plotly_white",
                 labels={"por_habitante": "Mediana, reais por habitante", "funcao": ""})
    fig.update_yaxes(autorange="reversed")
    return fig, aviso

app.run(debug=True)
