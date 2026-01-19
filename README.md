
````md
# Santander 2025 – Ciência de Dados com Python | Desafio ETL (Pandas)

## TL;DR
- **Entrada:** `data/SDW2023.csv` (colunas: `UserID, name, account, card`)
- **Executar:** `python src/etl_sdw_pandas.py`
- **Saídas:** `output/news.csv` e `output/users_with_news.json`

---

## Objetivo
Demonstrar, na prática, o fluxo **ETL (Extração, Transformação e Carregamento)** usando **Python + Pandas**, conforme o desafio de portfólio do curso **Santander 2025 – Ciência de Dados com Python**.

---

## Abordagem escolhida (Alternativa 2 — CSV completo)
Para cumprir o desafio sem depender de uma API externa, este projeto usa um **CSV completo** como fonte de dados.

- **Extract:** lê `data/SDW2023.csv` e carrega os dados em um **DataFrame**
- **Transform:** cria a coluna `message` com uma mensagem sobre investimentos (máx. **100 caracteres**) para cada usuário
- **Load:** salva os resultados localmente em **CSV** e **JSON**

---

## Fluxo ETL

### 1) Extract (Extração)
Leitura do arquivo `data/SDW2023.csv` e carregamento em um DataFrame do Pandas.

### 2) Transform (Transformação)
Geração de uma mensagem curta (até 100 caracteres) sobre a importância dos investimentos para cada usuário.

### 3) Load (Carregamento)
Geração dos arquivos de saída:
- `output/news.csv` (tabela final com as mensagens)
- `output/users_with_news.json` (estrutura similar ao formato do lab original, contendo `news`)

---

## Como executar

### 1) (Opcional) Criar e ativar ambiente virtual
```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
````

### 2) Instalar dependências

```bash
pip install -r requirements.txt
```

### 3) Executar o ETL

```bash
python src/etl_sdw_pandas.py
```

Após executar, verifique os arquivos gerados dentro da pasta `output/`.

---

## Estrutura do projeto

```text
sdw-etl-offline/
├─ data/SDW2023.csv
├─ src/etl_sdw_pandas.py
├─ requirements.txt
├─ README.md
└─ .gitignore
```

---

## Exemplo de entrada (`data/SDW2023.csv`)

```csv
UserID,name,account,card
1,Ana Souza,00001-1,**** **** **** 1111
2,Bruno Almeida,00002-2,**** **** **** 2222
```

---

## O que este projeto demonstra

* Implementação de um pipeline **ETL** completo em Python
* Leitura e manipulação de dados com **pandas**
* Geração de saídas em **CSV** e **JSON**
* Organização de repositório no GitHub para portfólio

````
