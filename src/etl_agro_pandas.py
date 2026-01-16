from __future__ import annotations
from pathlib import Path
import pandas as pd

# =========================
# CONFIGURAÇÕES DO PROJETO
# =========================

INPUT_CSV = Path("data/produtores.csv")
OUTPUT_DIR = Path("output")

# DEBUG = True imprime “provas” do que está acontecendo em cada etapa
DEBUG = True

# Colunas obrigatórias (mundo real: sempre valide)
REQUIRED_COLUMNS = {
    "producer_id",
    "nome",
    "cidade",
    "atividade",
    "hectares",
    "dias_sem_comprar",
    "canal_preferido",
    "whatsapp",
}

# =========================
# EXTRACT (E)
# =========================
def extract(csv_path: Path) -> pd.DataFrame:
    """
    EXTRACT = trazer os dados brutos para dentro do Python.
    Aqui: ler um CSV e devolver um DataFrame (tabela).
    """
    if not csv_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {csv_path}")

    df = pd.read_csv(csv_path)

    # padroniza nomes das colunas: tira espaços e coloca em minúsculo
    df.columns = [c.strip().lower() for c in df.columns]

    if DEBUG:
        print("\n[EXTRACT] Linhas/colunas:", df.shape)
        print("[EXTRACT] Colunas:", list(df.columns))
        print("[EXTRACT] Primeiras 3 linhas:")
        print(df.head(3))

    return df


# =========================
# VALIDATION + CLEAN (parte essencial no mundo real)
# =========================
def validate_and_clean(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validação: garante que o DataFrame tem tudo que precisamos.
    Limpeza: corrige sujeiras comuns (espaços, maiúsculas/minúsculas, tipos).
    """
    # 1) Validar colunas
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV está faltando colunas obrigatórias: {sorted(missing)}")

    # 2) Fazer uma cópia para não alterar o df original “sem querer”
    df = df.copy()

    # 3) Limpar texto (nome/cidade/atividade)
    df["nome"] = df["nome"].astype(str).str.strip()
    df["cidade"] = df["cidade"].astype(str).str.strip()
    df["atividade"] = df["atividade"].astype(str).str.strip().str.lower()

    # 4) Converter números (se vier texto errado, vira NaN ao invés de quebrar)
    df["hectares"] = pd.to_numeric(df["hectares"], errors="coerce")
    df["dias_sem_comprar"] = pd.to_numeric(df["dias_sem_comprar"], errors="coerce")

    # 5) Tratar valores ausentes (NaN)
    df["hectares"] = df["hectares"].fillna(0)
    df["dias_sem_comprar"] = df["dias_sem_comprar"].fillna(999)

    # 6) WhatsApp: manter como texto e remover tudo que não é número
    df["whatsapp"] = df["whatsapp"].astype(str).str.replace(r"\D", "", regex=True)

    if DEBUG:
        print("\n[CLEAN] Tipos das colunas (dtypes):")
        print(df.dtypes)
        print("[CLEAN] Primeiras 3 linhas limpas:")
        print(df.head(3))

    return df


# =========================
# TRANSFORM (T)
# =========================

def classify_priority(row: pd.Series) -> str:
    """
    Recebe UMA LINHA (um produtor).
    Retorna 'alta', 'media' ou 'baixa' baseado em regras de negócio.
    """
    hectares = row["hectares"]
    dias = row["dias_sem_comprar"]

    if dias >= 90 and hectares >= 200:
        return "alta"
    if dias >= 60:
        return "media"
    return "baixa"


def build_message(row: pd.Series) -> str:
    """
    Monta a mensagem personalizada usando dados da linha (produtor).
    """
    nome = row["nome"]
    cidade = row["cidade"]
    atividade = row["atividade"]
    hectares = row["hectares"]
    dias = row["dias_sem_comprar"]

    # Parte 1: abertura (depende de dias sem comprar)
    if dias >= 90:
        abertura = f"{nome}, faz tempo que não falamos — posso te ajudar aí em {cidade}?"
    elif dias >= 60:
        abertura = f"{nome}, tudo certo? Tenho condições boas essa semana pra {cidade}."
    else:
        abertura = f"{nome}, tudo certo por aí em {cidade}? Passando com uma oportunidade rápida."

    # Parte 2: oferta (depende da atividade)
    if atividade == "pecuaria":
        oferta = "Condições em suplemento mineral e planejamento de pastagem."
        extra = "Se me disser categoria e objetivo (cria/recria/engorda), eu te mando 2 opções."
    elif atividade == "agricultura":
        oferta = "Condições em sementes/insumos com recomendação por área."
        extra = "Se me disser cultura e área, eu te passo uma sugestão bem objetiva."
    else:
        oferta = "Condições em insumos e manejo."
        extra = "Me diz teu foco atual que eu direciono."

    # Parte 3: fechamento (depende do tamanho)
    if hectares >= 300:
        fechamento = "Pelo teu porte, dá pra negociar pacote. Quer que eu te ligue 2 min?"
    else:
        fechamento = "Quer que eu te mande as opções por aqui mesmo?"

    msg = f"{abertura}\n{oferta}\n{extra}\n{fechamento}"

    # limite de tamanho (pra não virar textão)
    return msg[:380]


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    TRANSFORM = criar colunas novas e preparar a tabela final.
    """
    df = df.copy()

    # apply(axis=1) = aplica função em cada LINHA
    df["prioridade"] = df.apply(classify_priority, axis=1)
    df["mensagem"] = df.apply(build_message, axis=1)

    # Seleciona só o que interessa pro arquivo final
    df_out = df[
        ["producer_id", "nome", "cidade", "atividade", "hectares",
         "dias_sem_comprar", "prioridade", "whatsapp", "mensagem"]
    ].copy()

    if DEBUG:
        print("\n[TRANSFORM] Primeiras 3 linhas após transform:")
        print(df_out.head(3))

    return df_out


# =========================
# LOAD (L)
# =========================
def load(df_out: pd.DataFrame, output_dir: Path) -> None:
    """
    LOAD = salvar o resultado em algum destino.
    Aqui: CSV (fácil pro time usar) + JSON (bom pra integração/auditoria).
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    csv_path = output_dir / "campanha_whatsapp.csv"
    json_path = output_dir / "campanha_whatsapp.json"

    df_out.to_csv(csv_path, index=False, encoding="utf-8")
    df_out.to_json(json_path, orient="records", force_ascii=False, indent=2)

    print("\n[LOAD] OK! Arquivos gerados:")
    print("-", csv_path)
    print("-", json_path)


# =========================
# MAIN (orquestra tudo)
# =========================
def main():
    df_raw = extract(INPUT_CSV)
    df_clean = validate_and_clean(df_raw)
    df_final = transform(df_clean)
    load(df_final, OUTPUT_DIR)


if __name__ == "__main__":
    main()
