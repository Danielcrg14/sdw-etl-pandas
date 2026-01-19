# Santander Dev Week 2023 — ETL com Python (Pandas)

Projeto de portfólio demonstrando um pipeline **ETL (Extract, Transform, Load)** usando **Python + pandas**.

## Objetivo
Ler um arquivo CSV completo com dados de usuários (**UserID, name, account, card**), gerar uma mensagem curta (até 100 caracteres) sobre investimentos para cada usuário e salvar o resultado localmente.

## Fluxo ETL
- **Extract:** lê `data/SDW2023.csv`
- **Transform:** cria a coluna `message` com uma mensagem personalizada (<= 100 caracteres)
- **Load:** salva em `output/news.csv` e `output/users_with_news.json`

## Como executar
```bash
pip install -r requirements.txt
python src/etl_sdw_pandas.py
