from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

endereco = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/dados/"
despesas = pd.read_csv(endereco + "despesas_funcao_sul_de_minas_2015_2024.csv")

gastos = despesas[despesas["ano"] == 2024].copy()
gastos["por_habitante"] = gastos["despesa_empenhada_reais"] / gastos["populacao"]
totais = gastos.groupby(["municipio", "populacao"], as_index=False)["por_habitante"].sum()

pontos = px.scatter(totais, x="populacao", y="por_habitante", log_x=True,
                    hover_name="municipio", custom_data=["municipio"],
                    template="plotly_white", title="Clique num município",
                    labels={"populacao": "População", "por_habitante": "Gasto total, R$ por habitante"})
pontos.update_xaxes(tickvals=[2000, 5000, 20000, 50000, 150000])

app = Dash()

app.layout = html.Div([
    html.H1("Para onde vai o dinheiro da prefeitura?"),
    html.Div([
        dcc.Graph(id="pontos", figure=pontos, style={"width": "50%"}),
        dcc.Graph(id="barras", style={"width": "50%"}),
    ], style={"display": "flex"}),          # um ao lado do outro
])

@app.callback(
    Output("barras", "figure"),
    Input("pontos", "clickData"),           # o clique num ponto
)
def desenhar_barras(clique):
    nome = "Varginha"                       # antes do primeiro clique
    if clique:
        nome = clique["points"][0]["customdata"][0]
    maiores = gastos[gastos["municipio"] == nome].nlargest(8, "por_habitante")
    fig = px.bar(maiores, x="por_habitante", y="funcao", range_x=[0, 4200],
                 template="plotly_white", title=nome,
                 labels={"por_habitante": "Reais por habitante", "funcao": ""})
    fig.update_yaxes(autorange="reversed")
    return fig

app.run(debug=True)
