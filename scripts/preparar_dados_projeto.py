"""Prepara os dados do projeto final a partir dos arquivos oficiais.

Grava em dados/ os arquivos pequenos, já filtrados:

- tabuas_mortalidade_mg_brasil_2000_2070.csv (IBGE, Projeções da População, Revisão 2024);
- tabua_completa_mortalidade_brasil_2025.csv (IBGE, Tábuas Completas de Mortalidade 2025);
- emprego_formal_sul_de_minas_2020_2026.csv (MTE, Novo CAGED, Tabela 8.1 de outubro de 2026);
- exportacao_cafe_sul_de_minas_2000_2025.csv (MDIC, API do Comex Stat, dados por município).

Os arquivos originais somam cerca de 70 MB e ficam numa pasta temporária.

Para atualizar o emprego: abra a página do Novo CAGED, clique em "Tabelas.xlsx",
copie o código do arquivo no Google Drive para CAGED e mude o ano no nome do CSV.
Para atualizar a exportação: mude ULTIMO_ANO_EXPORTACAO, só com anos já encerrados.

Uso: pip install pandas openpyxl
     python3 scripts/preparar_dados_projeto.py tabuas emprego exportacao
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import openpyxl
import pandas as pd

DADOS = Path(__file__).resolve().parent.parent / "dados"
IBGE = "https://ftp.ibge.gov.br/"
CAGED = "https://drive.usercontent.google.com/download?id=1AubJkc62YcPavgUZv1vmrz7u2qe2EQFW&export=download&confirm=t"
COMEX = "https://api-comexstat.mdic.gov.br/cities"
ULTIMO_ANO_EXPORTACAO = 2025
TEMPORARIA = Path(tempfile.gettempdir()) / "dados-projeto"
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def baixar(url, nome=None):
    """Baixa com o curl, que continua do ponto em que a conexão caiu."""
    TEMPORARIA.mkdir(exist_ok=True)
    destino = TEMPORARIA / (nome or url.split("/")[-1])
    pronto = destino.with_name(destino.name + ".ok")
    if not pronto.exists():
        for _ in range(10):
            if subprocess.run(["curl", "-sSfL", "-C", "-", "-o", destino, url]).returncode == 0:
                break
        else:
            raise SystemExit(f"Não consegui baixar {url}")
        pronto.touch()
    return destino


def ler_planilha(arquivo, aba=0):
    livro = openpyxl.load_workbook(arquivo, read_only=True, data_only=True)
    folha = livro.worksheets[aba] if isinstance(aba, int) else livro[aba]
    return list(folha.iter_rows(values_only=True))


def salvar(tabela, nome):
    tabela.to_csv(DADOS / nome, index=False)
    print(f"dados/{nome}: {len(tabela)} × {tabela.shape[1]}, {(DADOS / nome).stat().st_size / 1024:.0f} KB")


def preparar_tabuas():
    # Minas Gerais e Brasil, por grupo de idade, 2000 a 2070.
    linhas = ler_planilha(baixar(IBGE + "Projecao_da_Populacao/Projecao_da_Populacao_2024/"
                                 "projecoes_2024_tab5_tabuas_mortalidade.xlsx"))
    tabua = pd.DataFrame(linhas[6:], columns=linhas[5])
    tabua = tabua[tabua["SIGLA"].isin(["MG", "BR"])]
    inicio = tabua["IDADE"].astype(int)
    grupo = inicio.astype(str) + " a " + (inicio + 4).astype(str)
    grupo = grupo.mask(inicio == 0, "menos de 1").mask(inicio == 1, "1 a 4").mask(inicio == 90, "90 ou mais")
    ano = tabua["ANO"].astype(int)
    salvar(pd.DataFrame({
        "ano": ano,
        "tipo": (ano <= 2022).map({True: "estimativa", False: "projeção"}),
        "local": tabua["LOCAL"],
        "sexo": tabua["SEXO"],
        "idade_inicial": inicio,
        "faixa_etaria": grupo,
        "taxa_mortalidade_por_mil": (tabua["nMx"].astype(float) * 1000).round(4),
        "prob_morte_por_mil": (tabua["nqx"].astype(float) * 1000).round(4),
        "sobreviventes": tabua["lx"].astype(float).round(1),
        "expectativa_de_vida": tabua["ex"].astype(float).round(2),
    }).sort_values(["local", "sexo", "ano", "idade_inicial"]), "tabuas_mortalidade_mg_brasil_2000_2070.csv")

    # Brasil, idade a idade, 2025: a tábua oficial mais recente.
    partes = []
    for sexo, nome in [("Ambos", "ambos_os_sexos"), ("Homens", "homens"), ("Mulheres", "mulheres")]:
        linhas = ler_planilha(baixar(IBGE + "Tabuas_Completas_de_Mortalidade/"
                                     f"Tabuas_Completas_de_Mortalidade_2025/xlsx/{nome}.xlsx",
                                     f"tabua-2025-{nome}.xlsx"))
        for linha in linhas:
            idade = str(linha[0]).strip()
            if idade.isdigit() or idade == "90 ou mais":
                partes.append([sexo, int(idade.split()[0]), *linha[1:4], linha[6]])
    completa = pd.DataFrame(partes, columns=["sexo", "idade", "prob_morte_por_mil", "obitos",
                                             "sobreviventes", "expectativa_de_vida"])
    completa = completa.astype({c: float for c in completa.columns[2:]})
    salvar(completa.round({"prob_morte_por_mil": 4, "obitos": 1, "sobreviventes": 1, "expectativa_de_vida": 2}),
           "tabua_completa_mortalidade_brasil_2025.csv")


def preparar_emprego():
    linhas = ler_planilha(baixar(CAGED, "caged-outubro-2026.xlsx"), "Tabela 8.1")
    # A linha 5 tem o mês na primeira coluna de cada grupo; a 6 diz o que é cada coluna.
    colunas = []
    for i, titulo in enumerate(linhas[4]):
        partes = str(titulo or "").strip().split("/")
        if len(partes) == 2 and partes[0][:3].lower() in MESES and partes[1].isdigit():
            assert [str(c).strip() for c in linhas[5][i:i + 4]] == ["Estoque", "Admissões", "Desligamentos", "Saldos"]
            colunas.append((int(partes[1]), MESES.index(partes[0][:3].lower()) + 1, i))
    municipios = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv")
    nomes = {c // 10: (c, m, r) for c, m, r in municipios[["cod_ibge", "municipio", "microrregiao"]].values}
    registros = []
    for linha in linhas[6:]:
        if linha[2] in nomes:
            for ano, mes, i in colunas:
                registros.append([ano, mes, *nomes[linha[2]], *linha[i:i + 4]])
    emprego = pd.DataFrame(registros, columns=["ano", "mes", "cod_ibge", "municipio", "microrregiao",
                                               "estoque", "admissoes", "desligamentos", "saldo"])
    assert emprego["cod_ibge"].nunique() == len(nomes) and len(emprego) == len(nomes) * len(colunas)
    for coluna in ["estoque", "admissoes", "desligamentos", "saldo"]:
        emprego[coluna] = pd.to_numeric(emprego[coluna]).round().astype(int)
    salvar(emprego.sort_values(["ano", "mes", "cod_ibge"]), "emprego_formal_sul_de_minas_2020_2026.csv")


def consultar_comex(caminho, pedido=None):
    comando = ["curl", "-sSf", COMEX + caminho + "?language=pt"]
    if pedido:
        comando += ["-H", "Content-Type: application/json", "-d", json.dumps(pedido)]
    for espera in [0, 15, 30, 60]:      # a API limita o número de consultas por minuto
        time.sleep(espera)
        saida = subprocess.run(comando, capture_output=True, text=True)
        if saida.returncode == 0:
            return json.loads(saida.stdout)["data"]
    raise SystemExit(f"O Comex Stat não respondeu: {saida.stderr}")


def preparar_exportacao():
    municipios = pd.read_csv(DADOS / "indicadores_sul_de_minas.csv")[["cod_ibge", "municipio", "microrregiao"]]
    codigos = [str(c) for c in municipios["cod_ibge"]]
    # A resposta traz "Varginha - MG", sem o código: esta tabela faz a ligação.
    codigo_do_nome = {c["text"]: int(c["id"]) for c in consultar_comex("/filters/city")[0] if c["id"] in codigos}
    assert len(codigo_do_nome) == len(codigos)
    linhas = []
    for inicio in range(2000, ULTIMO_ANO_EXPORTACAO + 1, 5):
        fim = min(inicio + 4, ULTIMO_ANO_EXPORTACAO)
        pedido = {"flow": "export", "monthDetail": False,
                  "period": {"from": f"{inicio}-01", "to": f"{fim}-12"},
                  "filters": [{"filter": "city", "values": codigos}, {"filter": "heading", "values": ["0901"]}],
                  "details": ["city", "country"], "metrics": ["metricFOB", "metricKG"]}
        parte = consultar_comex("", pedido)["list"]
        # Conferência: a soma por país tem de bater com o total pedido sem país.
        total = consultar_comex("", {**pedido, "details": ["city"]})["list"]
        for medida in pedido["metrics"]:
            assert sum(int(x[medida]) for x in parte) == sum(int(x[medida]) for x in total), (inicio, medida)
        linhas += parte
    tabela = pd.DataFrame(linhas)
    exportacao = pd.DataFrame({
        "ano": tabela["year"].astype(int),
        "cod_ibge": tabela["noMunMinsgUf"].map(codigo_do_nome),
        "pais_destino": tabela["country"],
        "peso_kg": tabela["metricKG"].astype("int64"),
        "valor_fob_dolares": tabela["metricFOB"].astype("int64"),
    }).merge(municipios, on="cod_ibge", validate="many_to_one")
    assert len(exportacao) == len(tabela) and not exportacao.duplicated(["ano", "cod_ibge", "pais_destino"]).any()
    ordem = ["ano", "cod_ibge", "municipio", "microrregiao", "pais_destino", "peso_kg", "valor_fob_dolares"]
    salvar(exportacao[ordem].sort_values(["ano", "cod_ibge", "pais_destino"]),
           f"exportacao_cafe_sul_de_minas_2000_{ULTIMO_ANO_EXPORTACAO}.csv")


if __name__ == "__main__":
    partes = {"tabuas": preparar_tabuas, "emprego": preparar_emprego, "exportacao": preparar_exportacao}
    for nome in sys.argv[1:] or partes:
        partes[nome]()
