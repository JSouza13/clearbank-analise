# ClearBank | Análise financeira com Python

O [notebook executado](desafio-final.ipynb) analisa um extrato fictício de janeiro a abril de 2026. Ele valida os lançamentos, calcula o saldo de cada mês e separa as operações acima de R$ 10.000,00 para revisão.

Das 33 linhas do [extrato](transacoes.csv), 24 entraram nos cálculos. Oito tinham campos inválidos e uma repetia a compra de equipamentos de fevereiro. Para cada ID, o notebook conserva a primeira ocorrência válida.

![Saldo mensal em reais. Janeiro, março e abril tiveram saldo positivo. Fevereiro fechou com saldo negativo de R$ 4.965,60.](grafico.png)

Fevereiro foi o único mês com saldo negativo. Só a compra de equipamentos de R$ 12.450,00 já superou os R$ 9.000,00 em créditos do mês. Essa compra e o crédito de R$ 10.000,01 em março geraram alertas. O resgate de abril ficou exatamente no limite e por isso não entrou na lista.

## Como executar

Use Python 3.10 ou superior. A análise principal usa a biblioteca padrão do Python. As duas últimas etapas usam pandas e Matplotlib.

### Google Colab

1. [Abra o notebook no Colab](https://colab.research.google.com/github/JSouza13/clearbank-analise/blob/main/desafio-final.ipynb).
2. Baixe [transacoes.csv](transacoes.csv) e [analise_pandas.py](analise_pandas.py) pelo botão **Download raw file** do GitHub. No painel **Arquivos** do Colab, envie os dois arquivos para a sessão.
3. Selecione **Ambiente de execução → Executar tudo**. O Colab já inclui as bibliotecas usadas.

### Jupyter local

Baixe o repositório e abra um terminal na pasta do projeto. De preferência, use um ambiente virtual.

```bash
python -m pip install notebook pandas "matplotlib>=3.6"
python -m notebook desafio-final.ipynb
```

Execute todas as células em ordem. Mantenha o CSV e o arquivo Python ao lado do notebook.

## Resultados

- A **célula principal** exibe a contagem de linhas, as datas do período, o intervalo em dias, as métricas mensais e os alertas.
- [relatorio.json](relatorio.json) registra a data de execução, os totais de linhas válidas e inválidas, o resumo mensal e as transações suspeitas.
- [analise_pandas.py](analise_pandas.py) lê o CSV de forma independente. O notebook compara quantidade, créditos, débitos, saldo, média, maior e menor valor de cada mês com o cálculo em Python nativo.
- [grafico.png](grafico.png) mostra o saldo de cada mês. Os arquivos JSON e PNG são gerados na pasta de execução.

Para analisar outro extrato, substitua `transacoes.csv` mantendo o cabeçalho, o separador por vírgula, as datas em `AAAA-MM-DD` e os valores positivos com ponto decimal. Use `credito` ou `debito` na coluna `tipo`. O valor médio considera todas as movimentações válidas, inclusive as sinalizadas para revisão.
