import pandas as pd
import pulp

from src.formations import (
    get_formation,
    list_formations
)

from src.strategies import (
    calculate_relative_strategy_scores,
    STRATEGIES
)

from src.utils import (
    POSITION_COLUMN,
    convert_position_ratings,
    player_can_play_position
)


# ============================================================
# DATASET
# ============================================================

DATASET = "data/players_clean.csv"


# ============================================================
# OTIMIZADOR
# ============================================================

def optimize_team(

    budget,

    league=None,

    nationality=None,

    minimum_overall=0,

    formation="4-3-3",

    strategy="best_xi",

):

    print("=" * 70)

    print("AI BEST XI OPTIMIZER")

    print("=" * 70)

    # ========================================================
    # VALIDAR FORMAÇÃO
    # ========================================================

    try:

        selected_formation = get_formation(
            formation
        )

    except ValueError:

        print(
            f"\nERRO: Formação "
            f"'{formation}' inválida."
        )

        print(
            "\nFormações disponíveis:"
        )

        for item in list_formations():

            print(
                f" - {item}"
            )

        return None

    # ========================================================
    # VALIDAR ESTRATÉGIA
    # ========================================================

    if strategy not in STRATEGIES:

        print(
            f"\nERRO: Estratégia "
            f"'{strategy}' inválida."
        )

        print(
            "\nEstratégias disponíveis:"
        )

        for key, name in STRATEGIES.items():

            print(
                f" - {key}: {name}"
            )

        return None

    print(
        f"\nFormação: {formation}"
    )

    print(
        f"Estratégia: "
        f"{STRATEGIES[strategy]}"
    )

    # ========================================================
    # CARREGAR DATASET
    # ========================================================

    print(
        "\nCarregando dataset..."
    )

    try:

        df = pd.read_csv(
            DATASET,
            low_memory=False
        )

    except FileNotFoundError:

        print(
            f"\nERRO: Dataset não encontrado:"
            f"\n{DATASET}"
        )

        return None

    except Exception as error:

        print(
            f"\nERRO ao carregar dataset:"
            f"\n{error}"
        )

        return None

    print(
        f"Jogadores carregados: "
        f"{len(df)}"
    )

    # ========================================================
    # FILTRO DE LIGA
    # ========================================================

    if league is not None:

        print(
            f"\nLiga selecionada: "
            f"{league}"
        )

        df = df[
            df["league_name"]
            == league
        ].copy()

        print(
            f"Jogadores após filtro de liga: "
            f"{len(df)}"
        )

    else:

        print(
            "\nLiga selecionada: Todas"
        )

    # ========================================================
    # FILTRO DE NACIONALIDADE
    # ========================================================

    if nationality is not None:

        print(
            f"Nacionalidade selecionada: "
            f"{nationality}"
        )

        df = df[
            df["nationality_name"]
            == nationality
        ].copy()

        print(
            f"Jogadores após filtro de nacionalidade: "
            f"{len(df)}"
        )

    else:

        print(
            "Nacionalidade selecionada: Todas"
        )

    # ========================================================
    # OVERALL
    # ========================================================

    df["overall"] = pd.to_numeric(
        df["overall"],
        errors="coerce"
    )

    df = df[
        df["overall"]
        >= minimum_overall
    ].copy()

    print(
        f"Overall mínimo: "
        f"{minimum_overall}"
    )

    print(
        f"Jogadores após filtro de overall: "
        f"{len(df)}"
    )

    # ========================================================
    # VALOR
    # ========================================================

    df["value_eur"] = pd.to_numeric(
        df["value_eur"],
        errors="coerce"
    )

    df = df[
        df["value_eur"].notna()
    ].copy()

    df = df[
        df["value_eur"] > 0
    ].copy()

    print(
        f"Jogadores com valor válido: "
        f"{len(df)}"
    )

    if len(df) < 11:

        print(
            "\nERRO: Jogadores insuficientes."
        )

        return None

    # ========================================================
    # RATINGS
    # ========================================================

    print(
        "\nConvertendo ratings posicionais..."
    )

    df = convert_position_ratings(
        df
    )

    # ========================================================
    # CANDIDATOS
    # ========================================================

    print(
        "\nCANDIDATOS POR POSIÇÃO"
    )

    print(
        "-" * 70
    )

    position_candidates = {}

    for (
        position,
        quantity
    ) in selected_formation.items():

        candidates = df[
            df[
                "player_positions"
            ]
            .astype(str)
            .str.split(", ")
            .apply(
                lambda positions:
                position in positions
            )
        ].copy()

        position_candidates[
            position
        ] = candidates

        print(
            f"{position:<5} → "
            f"{len(candidates):>5} candidatos "
            f"(necessários: {quantity})"
        )

        if len(candidates) < quantity:

            print(
                f"\nERRO: Candidatos "
                f"insuficientes para "
                f"{position}."
            )

            return None

    # ========================================================
    # CALCULAR SCORES
    # ========================================================

    print(
        "\nCalculando scores..."
    )

    for position in selected_formation:

        score_column = (
            f"score_{position}"
        )

        candidates = (
            position_candidates[
                position
            ]
        )

        # ----------------------------------------------------
        # Calcula o score para os candidatos da posição.
        #
        # CUSTO-BENEFÍCIO:
        #
        #   Rating = fator principal
        #   Mercado = pequeno ajuste
        #
        # O ajuste financeiro é limitado a aproximadamente
        # +/- 2 pontos.
        # ----------------------------------------------------

        scores = (
            calculate_relative_strategy_scores(
                candidates,
                position,
                strategy
            )
        )

        # ----------------------------------------------------
        # Inicializa jogadores incompatíveis com zero.
        # ----------------------------------------------------

        df[
            score_column
        ] = 0.0

        # ----------------------------------------------------
        # Aplica scores.
        # ----------------------------------------------------

        for (
            index,
            score
        ) in scores.items():

            df.loc[
                index,
                score_column
            ] = float(score)

    # ========================================================
    # PROBLEMA DE OTIMIZAÇÃO
    # ========================================================

    print(
        "\nCriando problema de otimização..."
    )

    problem = pulp.LpProblem(

        "Best_XI",

        pulp.LpMaximize

    )

    # ========================================================
    # VARIÁVEIS
    # ========================================================

    variables = {}

    for index, player in df.iterrows():

        for position in selected_formation:

            if player_can_play_position(
                player,
                position
            ):

                score = player[
                    f"score_{position}"
                ]

                if score > 0:

                    variables[
                        (
                            index,
                            position
                        )
                    ] = pulp.LpVariable(

                        f"x_{index}_{position}",

                        cat="Binary"

                    )

    print(
        f"Variáveis criadas: "
        f"{len(variables)}"
    )

    # ========================================================
    # FUNÇÃO OBJETIVO
    # ========================================================

    problem += pulp.lpSum(

        df.loc[
            index,
            f"score_{position}"
        ]

        *

        variable

        for (
            index,
            position
        ), variable

        in variables.items()

    )

    # ========================================================
    # QUANTIDADE POR POSIÇÃO
    # ========================================================

    for (
        position,
        quantity
    ) in selected_formation.items():

        problem += pulp.lpSum(

            variable

            for (
                index,
                pos
            ), variable

            in variables.items()

            if pos == position

        ) == quantity

    # ========================================================
    # NÃO REPETIR JOGADOR
    # ========================================================

    for index in df.index:

        player_variables = [

            variable

            for (
                idx,
                position
            ), variable

            in variables.items()

            if idx == index

        ]

        if player_variables:

            problem += (

                pulp.lpSum(
                    player_variables
                )

                <= 1

            )

    # ========================================================
    # ORÇAMENTO
    # ========================================================

    problem += pulp.lpSum(

        df.loc[
            index,
            "value_eur"
        ]

        *

        variable

        for (
            index,
            position
        ), variable

        in variables.items()

    ) <= budget

    # ========================================================
    # RESOLVER
    # ========================================================

    print(
        "\nResolvendo otimização..."
    )

    problem.solve(

        pulp.PULP_CBC_CMD(
            msg=False
        )

    )

    status = pulp.LpStatus[
        problem.status
    ]

    print(
        f"Status: {status}"
    )

    if status != "Optimal":

        print(
            "\nNão foi possível "
            "encontrar solução."
        )

        return None

    # ========================================================
    # RECUPERAR RESULTADO
    # ========================================================

    selected = []

    for (
        index,
        position
    ), variable in variables.items():

        if variable.value() == 1:

            player = df.loc[
                index
            ].copy()

            player[
                "selected_position"
            ] = position

            # ------------------------------------------------
            # Rating da posição
            # ------------------------------------------------

            position_column = (
                POSITION_COLUMN[
                    position
                ]
            )

            player[
                "position_rating"
            ] = player[
                f"{position_column}_numeric"
            ]

            # ------------------------------------------------
            # Score da estratégia
            # ------------------------------------------------

            player[
                "strategy_score"
            ] = player[
                f"score_{position}"
            ]

            selected.append(
                player
            )

    # ========================================================
    # RESULTADO
    # ========================================================

    result = pd.DataFrame(
        selected
    )

    if result.empty:

        print(
            "\nERRO: Nenhum jogador selecionado."
        )

        return None

    # ========================================================
    # ORDENAR POSIÇÕES
    # ========================================================

    position_order = [

        "GK",
        "LB",
        "CB",
        "RB",
        "LM",
        "CDM",
        "CM",
        "CAM",
        "RM",
        "LW",
        "ST",
        "RW",

    ]

    result[
        "position_order"
    ] = result[
        "selected_position"
    ].apply(

        lambda x:
        position_order.index(x)

    )

    result = result.sort_values(
        "position_order"
    )

    result = result.drop(
        columns=[
            "position_order"
        ]
    )

    return result