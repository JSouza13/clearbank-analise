"""Conferência dos indicadores mensais do ClearBank com pandas."""

import pandas as pd


def ler_transacoes_validas(caminho):
    dados = pd.read_csv(caminho, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    for campo in ["id", "cliente_id", "tipo", "data", "valor"]:
        dados[campo] = dados[campo].str.strip()

    datas = pd.to_datetime(dados["data"], format="%Y-%m-%d", errors="coerce")
    dados["valor"] = pd.to_numeric(dados["valor"], errors="coerce")
    validas = (
        dados["id"].str.isdecimal()
        & (dados["cliente_id"] != "")
        & dados["tipo"].isin(["credito", "debito"])
        & (dados["data"] == datas.dt.strftime("%Y-%m-%d"))
        & (dados["valor"] > 0)
        & (dados["valor"] < float("inf"))
    )

    dados = dados[validas].copy()
    dados["id"] = dados["id"].astype(int)
    dados["mes"] = datas[validas].dt.strftime("%Y-%m")
    return dados.drop_duplicates(subset="id", keep="first")


def analisar_com_pandas(caminho="transacoes.csv"):
    dados = ler_transacoes_validas(caminho)
    dados["centavos"] = (dados["valor"] * 100).round().astype(int)
    dados["credito"] = dados["centavos"].where(dados["tipo"] == "credito", 0)
    dados["debito"] = dados["centavos"].where(dados["tipo"] == "debito", 0)

    resumo = dados.groupby("mes").agg(
        quantidade=("id", "count"),
        total_credito=("credito", "sum"),
        total_debito=("debito", "sum"),
        media=("centavos", "mean"),
        maior_valor=("centavos", "max"),
        menor_valor=("centavos", "min"),
    )
    resumo["saldo"] = resumo["total_credito"] - resumo["total_debito"]
    for coluna in ["total_credito", "total_debito", "saldo", "media", "maior_valor", "menor_valor"]:
        resumo[coluna] = resumo[coluna].round() / 100
    return resumo


if __name__ == "__main__":
    print(analisar_com_pandas().to_string())
