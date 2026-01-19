````md
# Santander 2025 – Ciência de Dados com Python | Desafio ETL (Santander Dev Week 2023)

Este repositório foi desenvolvido para o **desafio de portfólio** do curso **Santander 2025 – Ciência de Dados com Python**, com foco em demonstrar claramente o fluxo **ETL (Extração, Transformação e Carregamento)** usando **Python + Pandas**.

A ferramenta específica (API, arquivo ou IA) é menos importante do que comprovar que você entende **como os dados fluem** por cada etapa do pipeline.

---

## ✅ Abordagem escolhida (API indisponível)

Para não depender da API do projeto original, foi aplicada a:

### **Alternativa 2 — Arquivo CSV Completo**
Em vez de um CSV apenas com IDs, este projeto utiliza um arquivo CSV contendo as colunas necessárias para executar o ETL localmente:

- `UserID`
- `name`
- `account`
- `card`

Assim, a etapa **Extract** lê o CSV, a etapa **Transform** gera mensagens personalizadas e a etapa **Load** salva os resultados em arquivos.

---

## 🔁 Fluxo ETL (Extract → Transform → Load)

### 1) **Extract (Extração)**
Lê os dados do arquivo:

- `data/SDW2023.csv`

E carrega em um **DataFrame** do Pandas.

---

### 2) **Transform (Transformação)**
Para cada usuário, gera uma mensagem curta sobre a **importância dos investimentos**:

- Mensagem com **até 100 caracteres**
- Uma mensagem por usuário
- O resultado é adicionado em uma nova coluna: `message`

---

### 3) **Load (Carregamento)**
Salva o resultado localmente, gerando dois arquivos:

- `output/news.csv` → tabela final com as mensagens geradas
- `output/users_with_news.json` → estrutura similar ao formato do lab original, incluindo `news`

---

## 📁 Estrutura do Projeto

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

> A pasta `output/` é gerada automaticamente e está no `.gitignore`.

---

## ▶️ Como Executar

### 1) (Opcional) Ativar ambiente virtual

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
```

### 2) Instalar dependências

```bash
pip install -r requirements.txt
```

### 3) Rodar o ETL

```bash
python src/etl_sdw_pandas.py
```

---

## 📌 Entradas e Saídas

### Entrada

Arquivo CSV completo:

* `data/SDW2023.csv`

Exemplo de conteúdo:

```csv
UserID,name,account,card
1,Ana Souza,00001-1,**** **** **** 1111
2,Bruno Almeida,00002-2,**** **** **** 2222
```

### Saída

Após executar o script, serão gerados:

* `output/news.csv`
* `output/users_with_news.json`

---

## 🧠 O que este projeto demonstra (competências)

* Leitura e manipulação de dados com **Pandas**
* Implementação de um pipeline ETL completo
* Validação mínima de dados (colunas obrigatórias e IDs válidos)
* Geração de outputs em formatos utilizados no mercado (**CSV e JSON**)
* Organização de repositório para portfólio no GitHub

---

## 📎 Observação

O foco deste desafio é **entender e provar o fluxo ETL**.
A geração de mensagens pode ser feita com regras simples (como neste projeto) ou substituída por IA (OpenAI), sem mudar a estrutura do pipeline.

---

## 👤 Autor

Danielcrg14
Repositório: `sdw-etl-pandas`

```
::contentReference[oaicite:0]{index=0}
```
