# ETL com Python (Pandas) — Portfólio

Projeto demonstrando um pipeline **ETL (Extract, Transform, Load)** usando **Python + pandas**.

## Fluxo ETL
- **Extract:** lê dados de entrada a partir de `data/produtores.csv`
- **Transform:** calcula `prioridade` e gera `mensagem` personalizada por registro
- **Load:** salva os resultados em `output/` (CSV e JSON)

## Estrutura do projeto
- `data/` → entrada
- `src/` → código
- `output/` → saída (gerada ao executar)

## Como executar
```bash
pip install -r requirements.txt
python src/etl_agro_pandas.py
