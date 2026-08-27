import pandas as pd


INPUT_FILE = "data/players.csv"
OUTPUT_FILE = "data/players_clean.csv"


def prepare_dataset():

    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print(f"Jogadores carregados: {len(df)}")

    # --------------------------------------------------
    # 1. Manter apenas EA FC 26
    # --------------------------------------------------

    df = df[df["fifa_version"] == 26].copy()

    print(f"Após filtro FC 26: {len(df)}")

    # --------------------------------------------------
    # 2. Remover jogadores sem informações essenciais
    # --------------------------------------------------

    required = [
        "player_id",
        "short_name",
        "player_positions",
        "overall",
        "potential",
        "value_eur",
        "league_name",
        "club_name",
    ]

    df = df.dropna(subset=required)

    # --------------------------------------------------
    # 3. Converter valores numéricos
    # --------------------------------------------------

    numeric_columns = [
        "overall",
        "potential",
        "value_eur",
        "wage_eur",
        "age",
        "pace",
        "shooting",
        "passing",
        "dribbling",
        "defending",
        "physic",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # --------------------------------------------------
    # 4. Remover jogadores sem valor
    # --------------------------------------------------

    df = df[df["value_eur"].notna()]

    # --------------------------------------------------
    # 5. Salvar
    # --------------------------------------------------

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Dataset salvo em: {OUTPUT_FILE}")
    print(f"Jogadores finais: {len(df)}")


if __name__ == "__main__":
    prepare_dataset()