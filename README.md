# 1 bilhão de linhas: Python puro x DuckDB

Comparação de três formas de calcular a temperatura mínima, média e máxima por estação em um arquivo muito grande. É a minha solução para o [One Billion Row Challenge](https://github.com/gunnarmorling/1brc).

## Resultado

Teste com **100 milhões de linhas** (CSV de 1,5 GiB), em uma máquina Linux com 2 vCPUs e 7 GB de RAM:

| Abordagem | Tempo | Em relação ao Python puro |
|---|---:|---:|
| Python puro (`csv` + dicionários) | 106,6 s | 1x |
| DuckDB lendo CSV | 7,0 s | cerca de 15x mais rápido |
| DuckDB lendo Parquet | 0,84 s | cerca de 127x mais rápido |

Os tempos do DuckDB são a mediana de 3 execuções; o do Python puro é de uma execução. A conversão para Parquet não entra no tempo, mas é feita uma única vez e reduz o arquivo de 1,5 GiB para 395 MiB.

**O que isso mostra:** o Parquet é colunar, comprimido e já guarda os tipos, então o motor não precisa interpretar texto a cada consulta. É o mesmo motivo para usá-lo nas camadas de um data lake.

## Como executar

Requer Python 3.12.1 e [Poetry](https://python-poetry.org/docs/#installation). Rode os comandos na raiz do projeto.

```bash
git clone https://github.com/SamuelF15/1_bilhao_de_linhas.git
cd 1_bilhao_de_linhas
poetry install --no-root

# Gera os dados. O número é a quantidade de linhas (padrão: 1 milhão)
poetry run python src/creat_csv.py 100_000_000

poetry run python src/python_puro.py
poetry run python src/duck_csv.py

poetry run python src/converter_parquet.py
poetry run python src/duck_parquet.py
```

Com 1 bilhão de linhas, reserve cerca de 15 GB de disco para o CSV e mais 4 GB para o Parquet.

Testes: `poetry run python -m unittest discover tests`

## Estrutura

| Arquivo | Função |
|---|---|
| `src/creat_csv.py` | Gera as medições (adaptado do gerador do desafio original) |
| `src/python_puro.py` | Agregação linha a linha, sem bibliotecas de dados |
| `src/duck_csv.py` | Agregação em SQL direto no CSV |
| `src/converter_parquet.py` | Converte o CSV para Parquet |
| `src/duck_parquet.py` | Agregação em SQL no Parquet |

## Autor

[Samuel Figueiredo](https://github.com/SamuelF15)
