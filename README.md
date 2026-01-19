
````md
# Santander 2025 – Ciência de Dados com Python | Desafio ETL (Pandas)

Este repositório foi criado para o **desafio de portfólio** do curso **Santander 2025 – Ciência de Dados com Python**, com foco em demonstrar claramente o fluxo **ETL (Extração, Transformação e Carregamento)** usando **Python + Pandas**.

## ✅ Abordagem escolhida (Alternativa 2 — CSV completo)
Para cumprir o desafio sem depender de uma API externa, utilizei a **Alternativa 2 (Arquivo CSV completo)**:

- **Entrada (Extract):** `data/SDW2023.csv` com colunas `UserID, name, account, card`
- **Transform:** gera uma mensagem curta (até 100 caracteres) sobre investimentos para cada usuário
- **Saída (Load):** salva os resultados localmente em:
  - `output/news.csv`
  - `output/users_with_news.json`

---

## 🔁 Fluxo ETL (Extract → Transform → Load)

### 1) Extract (Extração)
Leitura do CSV completo `data/SDW2023.csv` e carregamento em um **DataFrame** do Pandas.

### 2) Transform (Transformação)
Criação de uma coluna `message` com uma mensagem personalizada (até 100 caracteres) sobre a importância dos investimentos.

### 3) Load (Carregamento)
Geração dos arquivos finais:
- `output/news.csv` (tabela final com mensagens)
- `output/users_with_news.json` (estrutura similar ao formato do lab, com `news`)

---

## 📁 Estrutura do projeto

```text
sdw-etl-offline/
├─ data/
│  └─ SDW2023.csv
├─ src/
│  └─ etl_sdw_pandas.py
├─ output/                 # gerado ao executar (não versionado)
├─ requirements.txt
├─ README.md
└─ .gitignore
````

> A pasta `output/` é gerada automaticamente ao executar o script e está ignorada no Git (`.gitignore`).

---

## ▶️ Como executar

### 1) (Opcional) Criar e ativar ambiente virtual

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
```

### 2) Instalar dependências

```bash
pip install -r requirements.txt
```

### 3) Executar o ETL

```bash
python src/etl_sdw_pandas.py
```

---

## 📌 Entrada e saídas

### Entrada

Arquivo CSV completo:

* `data/SDW2023.csv`

Exemplo de conteúdo:

```csv
UserID,name,account,card
1,Ana Souza,00001-1,**** **** **** 1111
2,Bruno Almeida,00002-2,**** **** **** 2222
```

### Saídas geradas

* `output/news.csv`
* `output/users_with_news.json`

---

## 🧠 O que este projeto demonstra

* Implementação de um pipeline **ETL** completo em Python
* Leitura e manipulação de dados com **pandas**
* Geração de saída em **CSV** e **JSON**
* Organização de repositório no GitHub para portfólio

````
