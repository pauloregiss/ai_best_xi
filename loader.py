import pandas as pd


def load_players(path="data/players.csv"):
    df = pd.read_csv(path)

    required_columns = [
        "name",
        "age",
        "nationality",
        "club",
        "league",
        "position",
        "overall",
        "potential",
        "value",
        "pace",
        "shooting",
        "passing",
        "dribbling",
        "defending",
        "physical",
    ]

    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Colunas ausentes no dataset: {missing}"
        )

    return df