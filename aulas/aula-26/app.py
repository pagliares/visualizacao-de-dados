from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

pasta = ("https://raw.githubusercontent.com/pagliares/"
         "visualizacao-de-dados/main/dados/")
cafe = pd.read_csv(pasta + "cafe_sul_de_minas_2000_2024.csv")
cafe = cafe.dropna(subset=["quantidade_t"])
municipios = sorted(cafe["municipio"].unique())     # lista de nomes, sem repetir

app = Dash()

app.layout = html.Div([
    html.H1("Café no Sul de Minas"),
    dcc.Dropdown(id="municipio", options=municipios, value="Varginha", clearable=False),
    dcc.Graph(id="linhas"),
])

@app.callback(
    Output("linhas", "figure"),        # onde vai o resultado
    Input("municipio", "value"),       # o que dispara a função
)
def desenhar_linhas(nome):
    escolhido = cafe[cafe["municipio"] == nome]
    fig = px.line(
        escolhido, x="ano", y="quantidade_t", markers=True, title=nome,
        labels={"ano": "Ano", "quantidade_t": "Produção (toneladas)"},
    )
    fig.update_yaxes(rangemode="tozero")
    return fig

app.run(debug=True)
