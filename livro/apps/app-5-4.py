from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

endereco = "https://raw.githubusercontent.com/pagliares/visualizacao-de-dados/main/dados/"
emprego = pd.read_csv(endereco + "emprego_formal_sul_de_minas_2020_2026.csv")
emprego["data"] = pd.to_datetime(dict(year=emprego["ano"], month=emprego["mes"], day=1))
emprego["regiao"] = "Sul de Minas"

maiores = emprego.groupby("municipio")["estoque"].max().nlargest(10).index

app = Dash()

app.layout = html.Div([
    html.H1("Empregos com carteira no Sul de Minas"),
    dcc.RadioItems(id="nivel", value="regiao", inline=True, options=[
        {"label": "Região", "value": "regiao"},
        {"label": "Microrregiões", "value": "microrregiao"},
        {"label": "Dez maiores municípios", "value": "municipio"},
    ]),
    dcc.Graph(id="linhas"),
])

@app.callback(
    Output("linhas", "figure"),
    Input("nivel", "value"),
)
def desenhar_linhas(nivel):
    dados = emprego
    if nivel == "municipio":
        dados = emprego[emprego["municipio"].isin(maiores)]
    soma = dados.groupby(["data", nivel], as_index=False)["estoque"].sum()
    fig = px.line(soma, x="data", y="estoque", color=nivel, template="plotly_white",
                  labels={"data": "", "estoque": "Empregos", nivel: ""})
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_layout(uirevision="fixo")     # não perder o zoom ao trocar de nível
    return fig

app.run(debug=True)
