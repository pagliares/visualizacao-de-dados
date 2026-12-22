"""Gera as figuras próprias da aula 16 (Arranjo de tabelas II), em SVG.

As ideias vêm de T. Munzner, *Visualization Analysis and Design* (§7.6), e de
C. O. Wilke, *Fundamentals of Data Visualization* (caps. 10 e 11). A licença do
livro do Wilke (CC BY-NC-ND) não permite adaptar as figuras, então os gráficos são
refeitos com dados do Sul de Minas (dados/) ou com números inventados, com aviso
no slide. Os gráficos interativos da aula vêm de scripts/gerar_figuras_plotly.py.

Uso: python3 scripts/gerar_figuras_proporcoes.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

RAIZ = Path(__file__).resolve().parent.parent
FIGURAS = RAIZ / "aulas" / "aula-16" / "figuras"
AZUL, LARANJA, CINZA, APOIO = "#257de0", "#f47230", "#b5bac1", "#666666"
CORES = [AZUL, LARANJA, "#2a9d8f", "#8e5bb5", "#d4a017", CINZA]

sns.set_theme(style="white", font_scale=1.15)
plt.rcParams.update({"svg.hashsalt": "aula-16", "axes.titlesize": 14,
                     "axes.titleweight": "bold", "axes.titlelocation": "left"})


def virgula(valor, casas=0):
    """Número no formato brasileiro: 1.234,5."""
    return f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def salvar(fig, nome):
    FIGURAS.mkdir(exist_ok=True)
    fig.savefig(FIGURAS / f"{nome}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
    print(f"aulas/aula-16/figuras/{nome}.svg")


def ler(nome):
    return pd.read_csv(RAIZ / "dados" / nome)


cafe = ler("cafe_sul_de_minas_2000_2024.csv")
cafe24 = cafe[cafe["ano"] == 2024].dropna(subset=["quantidade_t"])
obitos = ler("obitos_sul_de_minas_2020.csv")
indicadores = ler("indicadores_sul_de_minas.csv")
despesas = ler("despesas_funcao_sul_de_minas_2015_2024.csv")


def pizza(ax, valores, rotulos, cores, tamanho=12):
    ax.pie(valores, labels=rotulos, colors=cores, startangle=90, counterclock=False,
           wedgeprops={"edgecolor": "white", "linewidth": 1.5}, textprops={"fontsize": tamanho})


def tres_jeitos():
    """A mesma tabela em pizza, em barra de 100% e em barras lado a lado."""
    partes = cafe24.groupby("microrregiao")["quantidade_t"].sum().sort_values(ascending=False)
    pct = partes / partes.sum() * 100
    pct = pd.concat([pct.head(3), pd.Series({"Outras sete": pct.iloc[3:].sum()})])
    nomes = ["Varginha", "S. S. do Paraíso", "Alfenas", "Outras sete"]
    cores = CORES[:3] + [CINZA]
    fig, eixos = plt.subplots(1, 3, figsize=(13, 3.9), width_ratios=[1.15, 0.7, 1.15])
    pizza(eixos[0], pct, nomes, cores)
    eixos[0].set_title("Pizza", loc="center")
    base = 0
    for nome, valor, cor in zip(nomes, pct, cores):
        eixos[1].bar(0, valor, bottom=base, color=cor, width=0.5, edgecolor="white", linewidth=1.5)
        eixos[1].text(0.32, base + valor / 2, nome, va="center", fontsize=12)
        base += valor
    eixos[1].set(xlim=(-0.4, 1.2), xticks=[], yticks=[0, 50, 100], yticklabels=["0%", "50%", "100%"])
    eixos[1].set_title("Barra em 100%", loc="center")
    eixos[2].barh(nomes, pct, color=cores)
    eixos[2].invert_yaxis()
    eixos[2].set(xticks=[0, 10, 20, 30, 40], xticklabels=["0%", "10%", "20%", "30%", "40%"])
    eixos[2].set_title("Barras lado a lado", loc="center")
    for ax in eixos[1:]:
        sns.despine(ax=ax)
    fig.tight_layout(w_pad=2)
    salvar(fig, "tres-jeitos")
    print(pct.round(1).to_dict())


def ordene_as_fatias():
    """Cinco partes parecidas: a pizza (pergunta) e as barras (resposta)."""
    valores = pd.Series({"A": 19, "B": 22, "C": 18, "D": 21, "E": 20})
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    pizza(ax, valores, valores.index, CORES[:5], tamanho=17)
    salvar(fig, "fatias-pizza")
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    ax.bar(valores.index, valores, color=CORES[:5])
    for x, v in enumerate(valores):
        ax.text(x, v + 0.4, f"{v}%", ha="center", fontsize=14)
    ax.set(yticks=[], ylim=(0, 25))
    ax.tick_params(labelsize=16)
    sns.despine(ax=ax, left=True)
    salvar(fig, "fatias-barras")


def percentual_e_total():
    """Mulheres entre os óbitos, por idade: em percentual e como parte do total."""
    dados = obitos.dropna(subset=["sexo"]).query("idade_anos < 100")
    faixa = dados["idade_anos"] // 10 * 10
    tabela = pd.crosstab(faixa, dados["sexo"])
    total = tabela.sum(axis=1)
    pct = tabela["Feminino"] / total * 100
    nomes = [f"{i}–{i + 9}" for i in tabela.index]
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.1))
    a.bar(nomes, 100, color="#e3e6ea", width=0.85)
    a.bar(nomes, pct, color=AZUL, width=0.85)
    a.axhline(50, color="#333333", linestyle="--", linewidth=1.3)
    a.set(yticks=[0, 50, 100], yticklabels=["0%", "50%", "100%"])
    a.set_title("Percentual de mulheres em cada idade")
    b.bar(nomes, total, color="#cfd4da", width=0.85, label="todos os óbitos")
    b.bar(nomes, tabela["Feminino"], color=AZUL, width=0.85, label="mulheres")
    b.set_yticks(range(0, 6000, 1000), [virgula(v) for v in range(0, 6000, 1000)])
    b.legend(frameon=False, loc="upper left")
    b.set_title("Mulheres como parte do total")
    for ax in (a, b):
        ax.set_xlabel("Idade ao morrer (anos)")
        ax.tick_params(axis="x", labelsize=10.5)
        sns.despine(ax=ax)
    fig.tight_layout(w_pad=3)
    salvar(fig, "percentual-e-total")
    print(pd.DataFrame({"total": total, "mulheres": tabela["Feminino"], "pct": pct.round(1)}))


def pizzas_no_tempo():
    """Participação das microrregiões em três anos: pizzas contra linhas."""
    soma = cafe.pivot_table(index="ano", columns="microrregiao", values="quantidade_t", aggfunc="sum")
    pct = soma.div(soma.sum(axis=1), axis=0) * 100
    nomes = ["Varginha", "São Sebastião do Paraíso", "Alfenas", "Passos", "Poços de Caldas"]
    pct = pct[nomes].assign(Outras=100 - pct[nomes].sum(axis=1))
    curtos = ["Varginha", "S. S. Paraíso", "Alfenas", "Passos", "Poços", "Outras"]
    anos = [2000, 2012, 2024]
    fig = plt.figure(figsize=(13, 4.2))
    grade = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, 2.1], wspace=0.05)
    for i, ano in enumerate(anos):
        ax = fig.add_subplot(grade[i])
        pizza(ax, pct.loc[ano], None, CORES)
        ax.set_title(str(ano), loc="center", y=0.93)
        if i == 1:
            ax.legend(curtos, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 0.06),
                      frameon=False, fontsize=11.5)
    ax = fig.add_subplot(grade[3])
    ax.set_position([0.66, 0.12, 0.23, 0.76])
    quadro = pct.loc[anos]
    destaque = {"Passos": CORES[3], "São Sebastião do Paraíso": CORES[1]}    # mesma cor da fatia
    for coluna, curto in zip(quadro.columns, curtos):
        cor = destaque.get(coluna, CINZA)
        ax.plot(range(3), quadro[coluna], marker="o", color=cor, linewidth=3 if coluna in destaque else 1.8)
        y = quadro[coluna].iloc[-1] + {"Outras": -0.9, "Passos": 0.7}.get(coluna, 0)
        ax.text(2.08, y, f"{curto} ({virgula(quadro[coluna].iloc[-1])}%)", va="center",
                fontsize=11.5, color=cor if coluna in destaque else APOIO)
    ax.set_xticks(range(3), anos)
    ax.set(yticks=[0, 10, 20, 30], yticklabels=["0%", "10%", "20%", "30%"], ylim=(0, 33))
    sns.despine(ax=ax)
    salvar(fig, "pizzas-no-tempo")
    print(quadro.round(1))


def padroes_paralelas():
    """O mesmo dado simulado em dispersão e em dois eixos paralelos."""
    x = np.linspace(0.04, 0.96, 14)
    embaralhado = np.random.default_rng(16).permutation(x)
    casos = [("Correlação positiva", x), ("Sem correlação", embaralhado), ("Correlação negativa", 1 - x)]
    fig, eixos = plt.subplots(2, 3, figsize=(12, 5.4), height_ratios=[1, 1])
    for coluna, (titulo, y) in enumerate(casos):
        a, b = eixos[:, coluna]
        a.scatter(x, y, color=AZUL, s=38)
        a.set(xticks=[], yticks=[], xlabel="X", ylabel="Y", xlim=(-0.03, 1.03), ylim=(-0.05, 1.05), box_aspect=0.62)
        a.set_title(titulo, loc="center")
        sns.despine(ax=a)
        for x1, y1 in zip(x, y):
            b.plot([0, 1], [x1, y1], color=AZUL, linewidth=1.6, alpha=0.85)
        b.vlines([0, 1], 0, 1, color="#333333", linewidth=1.6)
        b.set(xticks=[0, 1], yticks=[], xticklabels=["X", "Y"], xlim=(-0.05, 1.05), box_aspect=0.62)
        b.tick_params(length=0)
        sns.despine(ax=b, left=True, bottom=True)
    fig.tight_layout(h_pad=0.8)
    salvar(fig, "paralelas-padroes")


def paralelas(ax, dados, colunas, cor, **estilo):
    """Linhas de um item por linha da tabela, com cada eixo de 0 (mínimo) a 1 (máximo)."""
    escala = (dados - dados.min()) / (dados.max() - dados.min())
    ax.plot(range(len(colunas)), escala[colunas].T.to_numpy(), color=cor, **estilo)
    ax.vlines(range(len(colunas)), 0, 1, color="#333333", linewidth=1.5)
    ax.set_xticks(range(len(colunas)), colunas)
    ax.set_yticks([])
    ax.tick_params(length=0)
    sns.despine(ax=ax, left=True, bottom=True)


def ordem_dos_eixos():
    """Os mesmos 120 municípios com os eixos em duas ordens."""
    dados = cafe24.merge(indicadores[["cod_ibge", "pib_per_capita_2022_reais"]], on="cod_ibge")
    dados = pd.DataFrame({
        "Área\ncolhida": np.log10(dados["area_colhida_ha"]),
        "Quantidade": np.log10(dados["quantidade_t"]),
        "Rendimento": dados["rendimento_kg_ha"],
        "PIB per\ncapita": np.log10(dados["pib_per_capita_2022_reais"]),
    })
    area, quantidade, rendimento, pib = dados.columns
    fig, eixos = plt.subplots(1, 2, figsize=(13, 4.2))
    for ax, ordem, titulo in [
        (eixos[0], [area, rendimento, quantidade, pib], "Área longe da quantidade"),
        (eixos[1], [area, quantidade, rendimento, pib], "Área ao lado da quantidade"),
    ]:
        paralelas(ax, dados, ordem, AZUL, alpha=0.4, linewidth=1.1)
        ax.set_title(titulo, loc="center")
    fig.tight_layout(w_pad=4)
    salvar(fig, "ordem-dos-eixos")
    print(len(dados), dados.corr().round(2))


def radar():
    """O mesmo município em dois radares, só com a ordem dos eixos trocada."""
    ano = despesas.query("ano == 2024 and municipio == 'Pouso Alegre'").set_index("funcao")
    pct = ano["despesa_empenhada_reais"] / ano["despesa_empenhada_reais"].sum() * 100
    curtos = {"Previdência Social": "Previdência", "Assistência Social": "Assistência"}
    ordens = [["Saúde", "Educação", "Urbanismo", "Administração", "Previdência Social", "Assistência Social"],
              ["Saúde", "Assistência Social", "Educação", "Previdência Social", "Urbanismo", "Administração"]]
    fig, eixos = plt.subplots(1, 3, figsize=(13, 4.1), width_ratios=[1, 1, 1.1])
    for i, (ordem, cor) in enumerate(zip(ordens, [AZUL, LARANJA])):
        eixos[i].remove()
        ax = fig.add_subplot(1, 3, i + 1, projection="polar")
        valores = pct[ordem].to_numpy()
        angulos = np.arange(6) * np.pi / 3
        ax.plot(np.append(angulos, angulos[0]), np.append(valores, valores[0]), color=cor, linewidth=2)
        ax.fill(angulos, valores, color=cor, alpha=0.3)
        ax.set_theta_zero_location("N")
        ax.set_theta_direction(-1)
        ax.set_xticks(angulos, [curtos.get(n, n) for n in ordem], fontsize=11.5)
        for rotulo, angulo in zip(ax.get_xticklabels(), angulos):    # não encosta no círculo
            seno = round(np.sin(angulo), 2)
            rotulo.set_ha("left" if seno > 0 else "right" if seno < 0 else "center")
        ax.set_yticks([10, 20, 30], [])
        ax.set_ylim(0, 35)
        area = (valores * np.roll(valores, -1)).sum() * np.sin(np.pi / 3) / 2
        print("área do polígono:", round(area))
    ax = eixos[2]
    ordem = pct[ordens[0]].sort_values()
    ax.barh([curtos.get(n, n) for n in ordem.index], ordem, color="#5b6b7b")
    for y, v in enumerate(ordem):
        ax.text(v + 0.6, y, f"{virgula(v, 1)}%", va="center", fontsize=12)
    ax.set(xticks=[], xlim=(0, 40))
    sns.despine(ax=ax, bottom=True)
    fig.tight_layout(w_pad=3)
    salvar(fig, "radar-ordem")


if __name__ == "__main__":
    tres_jeitos()
    ordene_as_fatias()
    percentual_e_total()
    pizzas_no_tempo()
    padroes_paralelas()
    ordem_dos_eixos()
    radar()
