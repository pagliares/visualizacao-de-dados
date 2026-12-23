from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

pasta = ("https://raw.githubusercontent.com/pagliares/"
         "visualizacao-de-dados/main/dados/")
cafe = pd.read_csv(pasta + "cafe_sul_de_minas_2000_2024.csv")
cafe = cafe.dropna(subset=["quantidade_t"])
cafe24 = cafe[cafe["ano"] == 2024]

dispersao = px.scatter(
    cafe24, x="area_colhida_ha", y="rendimento_kg_ha",
    hover_name="municipio", custom_data=["municipio"],
    labels={"area_colhida_ha": "Área colhida (ha)",
            "rendimento_kg_ha": "Rendimento (kg/ha)"},
)
dispersao.update_layout(dragmode="select")

metade = {"width": "50%"}
app = Dash()
app.layout = html.Div([
    html.H1("Café no Sul de Minas"),
    html.Div([
        dcc.Graph(id="dispersao", figure=dispersao,
                  style=metade),
        dcc.Graph(id="linhas", style=metade),
    ], style={"display": "flex"}),
])

@app.callback(
    Output("linhas", "figure"),
    Input("dispersao", "selectedData"),      # quem dispara é o outro gráfico
)
def somar_producao(selecao):
    nomes = list(cafe24["municipio"])        # nada marcado: vale a região toda
    if selecao and selecao["points"]:        # algo marcado: só esses municípios
        nomes = []
        for ponto in selecao["points"]:
            nomes.append(ponto["customdata"][0])
    marcados = cafe[cafe["municipio"].isin(nomes)]
    total = marcados.groupby("ano", as_index=False)["quantidade_t"].sum()
    fig = px.line(total, x="ano", y="quantidade_t", markers=True,
                  title=f"Produção de {len(nomes)} municípios",
                  labels={"ano": "Ano", "quantidade_t": "Produção (toneladas)"})
    fig.update_yaxes(rangemode="tozero")
    return fig

app.run(debug=True)
