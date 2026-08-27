import math
import pandas as pd


# ============================================================
# ESTRATÉGIAS DISPONÍVEIS
# ============================================================

STRATEGIES = {
    "best_xi": "Melhor XI",
    "value": "Custo-benefício",
    "young": "Jovens talentos",
    "long_term": "Longo prazo",
}


# ============================================================
# CONVERSÃO SEGURA
# ============================================================

def safe_float(value, default=0.0):

    if value is None:
        return default

    try:
        if pd.isna(value):
            return default
    except (TypeError, ValueError):
        pass

    try:

        if isinstance(value, str):

            value = value.strip()

            if not value:
                return default

            value = (
                value
                .replace("€", "")
                .replace("$", "")
                .replace("£", "")
                .replace("%", "")
                .strip()
            )

            if "," in value and "." in value:

                if value.rfind(",") > value.rfind("."):

                    value = value.replace(".", "")
                    value = value.replace(",", ".")

                else:

                    value = value.replace(",", "")

            elif "," in value:

                if value.count(",") > 1:

                    value = value.replace(",", "")

                else:

                    parts = value.split(",")

                    if (
                        len(parts) == 2
                        and len(parts[1]) <= 2
                    ):

                        value = value.replace(",", ".")

                    else:

                        value = value.replace(",", "")

        number = float(value)

        if not math.isfinite(number):
            return default

        return number

    except (TypeError, ValueError):

        return default


# ============================================================
# POSIÇÃO
# ============================================================

def normalize_position(position):

    if position is None:
        return ""

    return str(
        position
    ).strip().lower()


# ============================================================
# RATING DA POSIÇÃO
# ============================================================

def get_position_rating(
    player,
    position
):

    if not position:

        return safe_float(
            player.get(
                "overall",
                0
            )
        )

    position = normalize_position(
        position
    )

    column = (
        f"{position}_numeric"
    )

    if column in player:

        rating = safe_float(
            player.get(column)
        )

        if rating > 0:

            return rating

    return safe_float(
        player.get(
            "overall",
            0
        )
    )


# ============================================================
# DADOS DO JOGADOR
# ============================================================

def get_player_data(
    player,
    position
):

    rating = get_position_rating(
        player,
        position
    )

    overall = safe_float(
        player.get(
            "overall",
            0
        )
    )

    potential = safe_float(
        player.get(
            "potential",
            overall
        ),
        overall
    )

    value = safe_float(
        player.get(
            "value_eur",
            0
        )
    )

    age = safe_float(
        player.get(
            "age",
            0
        )
    )

    if potential < overall:

        potential = overall

    development = max(
        potential - overall,
        0
    )

    return {
        "rating": rating,
        "overall": overall,
        "potential": potential,
        "value": value,
        "age": age,
        "development": development,
    }


# ============================================================
# FATOR DE IDADE
# ============================================================

def calculate_age_factor(age):

    age = safe_float(age)

    if age <= 0:
        return 0.0

    if age <= 18:
        return 10.0

    if age <= 20:
        return 8.0

    if age <= 22:
        return 6.0

    if age <= 24:
        return 4.0

    if age <= 26:
        return 2.0

    if age <= 28:
        return 0.5

    return 0.0


# ============================================================
# SCORE DE CUSTO-BENEFÍCIO
# ============================================================

def calculate_value_score(
    rating,
    value,
    market_reference=None
):
    """
    Calcula o score de custo-benefício.

    A qualidade do jogador é o fator principal.

    O preço funciona apenas como um pequeno ajuste,
    limitado para evitar que jogadores baratos dominem
    jogadores significativamente melhores.

    Fórmula conceitual:

        Rating
        +
        Ajuste de mercado

    O ajuste máximo é aproximadamente ±2 pontos.
    """

    rating = safe_float(
        rating
    )

    value = safe_float(
        value
    )

    if rating <= 0:
        return 0.0

    if value <= 0:
        return rating - 1.0

    # --------------------------------------------------------
    # Se não houver referência de mercado,
    # utiliza uma referência aproximada baseada no rating.
    # --------------------------------------------------------

    if market_reference is None:

        expected_value = (
            500_000
            *
            math.exp(
                max(
                    rating - 70,
                    0
                )
                /
                8
            )
        )

    else:

        expected_value = safe_float(
            market_reference,
            0
        )

    if expected_value <= 0:

        return rating

    # --------------------------------------------------------
    # Relação entre preço real e preço esperado.
    #
    # < 1  = jogador barato
    # = 1  = preço normal
    # > 1  = jogador caro
    # --------------------------------------------------------

    price_ratio = (
        value
        /
        expected_value
    )

    # Evita extremos.
    price_ratio = max(
        0.20,
        min(
            price_ratio,
            5.0
        )
    )

    # --------------------------------------------------------
    # Logaritmo suaviza diferenças muito grandes.
    # --------------------------------------------------------

    market_adjustment = (
        -math.log(
            price_ratio
        )
    )

    # --------------------------------------------------------
    # Limite absoluto do benefício.
    # --------------------------------------------------------

    market_adjustment = max(
        -2.0,
        min(
            market_adjustment,
            2.0
        )
    )

    return (
        rating
        +
        market_adjustment
    )


# ============================================================
# SCORE DE ESTRATÉGIA
# ============================================================

def calculate_strategy_score(
    player,
    position,
    strategy,
    market_reference=None
):

    if strategy not in STRATEGIES:

        raise ValueError(
            f"Estratégia desconhecida: "
            f"{strategy}. "
            f"Disponíveis: "
            f"{list(STRATEGIES.keys())}"
        )

    data = get_player_data(
        player,
        position
    )

    rating = data["rating"]
    overall = data["overall"]
    potential = data["potential"]
    value = data["value"]
    age = data["age"]
    development = data["development"]

    # ========================================================
    # MELHOR XI
    # ========================================================

    if strategy == "best_xi":

        return rating

    # ========================================================
    # CUSTO-BENEFÍCIO
    # ========================================================

    if strategy == "value":

        return calculate_value_score(
            rating,
            value,
            market_reference
        )

    # ========================================================
    # JOVENS TALENTOS
    # ========================================================

    if strategy == "young":

        age_factor = calculate_age_factor(
            age
        )

        development_score = min(
            development,
            20.0
        )

        return (

            rating * 0.50

            +

            potential * 0.30

            +

            development_score * 1.20

            +

            age_factor * 0.30

        )

    # ========================================================
    # LONGO PRAZO
    # ========================================================

    if strategy == "long_term":

        age_factor = calculate_age_factor(
            age
        )

        development_score = min(
            development,
            20.0
        )

        return (

            rating * 0.30

            +

            potential * 0.50

            +

            development_score * 1.50

            +

            age_factor * 0.40

        )

    raise ValueError(
        f"Estratégia desconhecida: "
        f"{strategy}"
    )


# ============================================================
# REFERÊNCIA DE MERCADO
# ============================================================

def calculate_market_reference(
    df,
    position
):
    """
    Calcula o valor esperado de mercado para uma posição.

    A referência é baseada na relação entre rating e valor
    dos jogadores disponíveis.

    Retorna um valor esperado para cada jogador.
    """

    if df is None or df.empty:

        return {}

    references = {}

    # --------------------------------------------------------
    # Calculamos uma curva de mercado usando a mediana
    # do valor para cada faixa de rating.
    # --------------------------------------------------------

    data = []

    for index, player in df.iterrows():

        rating = get_position_rating(
            player,
            position
        )

        value = safe_float(
            player.get(
                "value_eur",
                0
            )
        )

        if (
            rating > 0
            and value > 0
        ):

            data.append(
                (
                    index,
                    rating,
                    value
                )
            )

    if not data:

        return {}

    values = pd.DataFrame(
        data,
        columns=[
            "index",
            "rating",
            "value"
        ]
    )

    # --------------------------------------------------------
    # Para cada jogador, procura jogadores de rating próximo.
    # --------------------------------------------------------

    for _, row in values.iterrows():

        index = row["index"]
        rating = row["rating"]

        lower = rating - 2
        upper = rating + 2

        nearby = values[
            (
                values["rating"] >= lower
            )
            &
            (
                values["rating"] <= upper
            )
        ]

        if len(nearby) >= 3:

            reference = nearby[
                "value"
            ].median()

        else:

            reference = values[
                "value"
            ].median()

        references[index] = reference

    return references


# ============================================================
# SCORES RELATIVOS
# ============================================================

def calculate_relative_strategy_scores(
    df,
    position,
    strategy
):

    if strategy not in STRATEGIES:

        raise ValueError(
            f"Estratégia desconhecida: "
            f"{strategy}"
        )

    if df is None or df.empty:

        return pd.Series(
            dtype=float
        )

    # ========================================================
    # CUSTO-BENEFÍCIO
    # ========================================================

    if strategy == "value":

        references = (
            calculate_market_reference(
                df,
                position
            )
        )

        scores = {}

        for index, player in df.iterrows():

            rating = get_position_rating(
                player,
                position
            )

            value = safe_float(
                player.get(
                    "value_eur",
                    0
                )
            )

            reference = references.get(
                index
            )

            scores[index] = (
                calculate_value_score(
                    rating,
                    value,
                    reference
                )
            )

        return pd.Series(
            scores,
            dtype=float
        )

    # ========================================================
    # DEMAIS ESTRATÉGIAS
    # ========================================================

    scores = {}

    for index, player in df.iterrows():

        scores[index] = (
            calculate_strategy_score(
                player,
                position,
                strategy
            )
        )

    return pd.Series(
        scores,
        dtype=float
    )


# ============================================================
# NORMALIZAÇÃO GENÉRICA
# ============================================================

def normalize_strategy_scores(
    scores,
    minimum=0.0,
    maximum=100.0
):

    values = pd.to_numeric(
        pd.Series(scores),
        errors="coerce"
    ).fillna(0.0)

    if values.empty:

        return values

    low = values.min()
    high = values.max()

    if high <= low:

        return pd.Series(
            [50.0] * len(values),
            index=values.index
        )

    return minimum + (

        (
            values - low
        )
        /
        (
            high - low
        )
        *
        (
            maximum - minimum
        )

    )


# ============================================================
# TODOS OS SCORES
# ============================================================

def calculate_all_strategy_scores(
    player,
    position
):

    return {

        strategy:
        calculate_strategy_score(
            player,
            position,
            strategy
        )

        for strategy in STRATEGIES

    }


# ============================================================
# APLICAR ESTRATÉGIA
# ============================================================

def apply_strategy(
    df,
    position,
    strategy
):

    if strategy not in STRATEGIES:

        raise ValueError(
            f"Estratégia desconhecida: "
            f"{strategy}"
        )

    if df is None:

        return pd.DataFrame()

    result = df.copy()

    if result.empty:

        result[
            "strategy_score"
        ] = pd.Series(
            dtype=float
        )

        return result

    result[
        "strategy_score"
    ] = calculate_relative_strategy_scores(
        result,
        position,
        strategy
    )

    return result.sort_values(
        by="strategy_score",
        ascending=False
    ).reset_index(
        drop=True
    )


# ============================================================
# RANKING
# ============================================================

def rank_players(
    df,
    position,
    strategy,
    top_n=None
):

    ranked = apply_strategy(
        df,
        position,
        strategy
    )

    if top_n is not None:

        try:

            top_n = int(
                top_n
            )

        except (
            TypeError,
            ValueError
        ):

            top_n = None

        if (
            top_n is not None
            and top_n > 0
        ):

            ranked = ranked.head(
                top_n
            )

    return ranked


# ============================================================
# MELHOR JOGADOR
# ============================================================

def get_best_player(
    df,
    position,
    strategy="best_xi"
):

    ranked = rank_players(
        df,
        position,
        strategy,
        top_n=1
    )

    if ranked.empty:

        return None

    return ranked.iloc[0]


# ============================================================
# DESCRIÇÃO
# ============================================================

def get_strategy_description(
    strategy
):

    if strategy not in STRATEGIES:

        raise ValueError(
            f"Estratégia desconhecida: "
            f"{strategy}"
        )

    return STRATEGIES[
        strategy
    ]


# ============================================================
# ESTRATÉGIAS DISPONÍVEIS
# ============================================================

def get_available_strategies():

    return STRATEGIES.copy()