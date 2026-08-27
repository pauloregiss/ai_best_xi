import pandas as pd


# ============================================================
# COLUNAS DE RATING
# ============================================================

POSITION_COLUMN = {

    "GK": "gk",

    "LB": "lb",

    "CB": "cb",

    "RB": "rb",

    "CM": "cm",

    "CDM": "cdm",

    "CAM": "cam",

    "LM": "lm",

    "RM": "rm",

    "LW": "lw",

    "RW": "rw",

    "ST": "st",
}


# ============================================================
# CONVERTER RATING
# ============================================================

def parse_rating(value):

    if pd.isna(value):
        return 0.0

    if isinstance(value, (int, float)):
        return float(value)

    value = str(value).strip()

    if not value:
        return 0.0

    # Exemplo:
    # 18+3 -> 21

    if "+" in value:

        parts = value.split("+")

        try:

            base = float(parts[0])
            bonus = float(parts[1])

            return base + bonus

        except (ValueError, IndexError):

            return 0.0

    try:

        return float(value)

    except ValueError:

        return 0.0


# ============================================================
# CONVERTER RATINGS DO DATASET
# ============================================================

def convert_position_ratings(df):

    for position, column in POSITION_COLUMN.items():

        if column in df.columns:

            df[
                f"{column}_numeric"
            ] = df[column].apply(
                parse_rating
            )

    return df


# ============================================================
# VERIFICAR POSIÇÃO
# ============================================================

def player_can_play_position(
    player,
    position
):

    positions = str(
        player["player_positions"]
    ).split(", ")

    return position in positions