from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

pasta = ("https://raw.githubusercontent.com/pagliares/"
         "visualizacao-de-dados/main/dados/")
cafe = pd.read_csv(pasta + "cafe_sul_de_minas_2000_2024.csv")
cafe = cafe.dropna(subset=["quantidade_t"])
cafe24 = cafe[cafe["ano"] == 2024]

microrregioes = sorted(cafe24["microrregiao"].unique())
app = Dash()
app.layout = html.Div([
    html.H1("Café no Sul de Minas"),
    dcc.Dropdown(id="micro", options=microrregioes,
                 value="Varginha", clearable=False),
    dcc.Dropdown(id="municipio", clearable=False),
    dcc.Graph(id="linhas"),
])

@app.callback(
    Output("municipio", "options"),
    Output("municipio", "value"),
    Input("micro", "value"),
)
def listar_municipios(micro):
    da_micro = cafe24[cafe24["microrregiao"] == micro]
    nomes = sorted(da_micro["municipio"])
    return nomes, nomes[0]

@app.callback(
    Output("linhas", "figure"),
    Input("municipio", "value"),
)
def desenhar_linhas(nome):
    escolhido = cafe[cafe["municipio"] == nome]
    fig = px.line(
        escolhido, x="ano", y="quantidade_t",
        markers=True, title=nome,
        labels={"ano": "Ano",
                "quantidade_t": "Produção (toneladas)"},
    )
    fig.update_yaxes(rangemode="tozero")
    return fig

app.run(debug=True)
