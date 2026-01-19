from pathlib import Path
import json
import pandas as pd

INPUT_CSV = Path("data/SDW2023.csv")
OUTPUT_DIR = Path("output")

def main():
    print("INICIANDO ETL SDW (CSV completo)")

    # EXTRACT
    if not INPUT_CSV.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {INPUT_CSV}")

    df = pd.read_csv(INPUT_CSV)
    df.columns = [c.strip().lower() for c in df.columns]
    print("[EXTRACT] OK | linhas:", len(df), "| colunas:", list(df.columns))

    # VALIDATE + CLEAN
    required = {"userid", "name", "account", "card"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Faltando colunas no CSV: {sorted(missing)}")

    df["userid"] = pd.to_numeric(df["userid"], errors="coerce")
    df = df.dropna(subset=["userid"]).copy()
    df["userid"] = df["userid"].astype(int)

    df["name"] = df["name"].astype(str).str.strip()
    df["account"] = df["account"].astype(str).str.strip()
    df["card"] = df["card"].astype(str).str.strip()

    print("[CLEAN] OK | linhas validas:", len(df))

    # TRANSFORM (mensagem <= 100 caracteres)
    def make_msg(name: str) -> str:
        msg = f"{name}, investir hoje fortalece seu futuro financeiro. Comece aos poucos."
        return msg[:100]

    df["message"] = df["name"].apply(make_msg)
    print("[TRANSFORM] OK | exemplo:", df.loc[df.index[0], "message"])

    # LOAD
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    news_csv = OUTPUT_DIR / "news.csv"
    df_out = df[["userid", "name", "account", "card", "message"]].copy()
    df_out.to_csv(news_csv, index=False, encoding="utf-8")

    users = []
    for _, r in df_out.iterrows():
        users.append({
            "id": int(r["userid"]),
            "name": r["name"],
            "account": {"number": r["account"]},
            "card": {"number": r["card"]},
            "news": [{
                "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
                "description": r["message"],
            }]
        })

    users_json = OUTPUT_DIR / "users_with_news.json"
    with users_json.open("w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

    print("[LOAD] OK ->", news_csv, "e", users_json)

if __name__ == "__main__":
    main()
