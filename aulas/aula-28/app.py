from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

pasta = ("https://raw.githubusercontent.com/pagliares/"
         "visualizacao-de-dados/main/dados/")
cafe = pd.read_csv(pasta + "cafe_sul_de_minas_2000_2024.csv")
cafe = cafe.dropna(subset=["quantidade_t"])
cafe24 = cafe[cafe["ano"] == 2024]
microrregioes = sorted(cafe24["microrregiao"].unique())

def filtrar(micros, area):
    """Devolve os municípios de 2024 que passam nos dois filtros."""
    passam = cafe24[cafe24["area_colhida_ha"].between(area[0], area[1])]
    if micros:                                  # lista vazia: não filtra por microrregião
        passam = passam[passam["microrregiao"].isin(micros)]
    return passam

metade = {"width": "50%"}
app = Dash()
app.layout = html.Div([
    html.H1("Café no Sul de Minas"),
    dcc.Dropdown(id="micros", options=microrregioes, value=[], multi=True,
                 placeholder="Todas as microrregiões"),
    html.P("Área colhida em 2024 (hectares):"),
    dcc.RangeSlider(id="area", min=0, max=20000, step=1000, value=[0, 20000],
                    marks={0: "0", 5000: "5 mil", 10000: "10 mil", 15000: "15 mil", 20000: "20 mil"}),
    html.P(id="aviso"),
    html.Div([
        dcc.Graph(id="dispersao", style=metade),
        dcc.Graph(id="linhas", style=metade),
    ], style={"display": "flex"}),
])

@app.callback(
    Output("dispersao", "figure"),
    Output("dispersao", "selectedData"),
    Output("aviso", "children"),
    Input("micros", "value"),
    Input("area", "value"),
)
def desenhar_dispersao(micros, area):
    passam = filtrar(micros, area)
    fig = px.scatter(passam, x="area_colhida_ha", y="rendimento_kg_ha",
                     hover_name="municipio", custom_data=["municipio"],
                     range_x=[-500, 20500], range_y=[800, 2200],
                     labels={"area_colhida_ha": "Área colhida (ha)",
                             "rendimento_kg_ha": "Rendimento (kg/ha)"})
    fig.update_layout(dragmode="select")
    aviso = f"Mostrando {len(passam)} de {len(cafe24)} municípios."
    return fig, None, aviso

@app.callback(
    Output("linhas", "figure"),
    Input("micros", "value"),
    Input("area", "value"),
    Input("dispersao", "selectedData"),
)
def somar_producao(micros, area, selecao):
    nomes = list(filtrar(micros, area)["municipio"])
    if selecao and selecao["points"]:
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
