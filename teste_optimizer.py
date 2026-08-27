from src.optimizer import optimize_team


# ============================================================
# CONFIGURAÇÕES
# ============================================================

BUDGET = 150_000_000

LEAGUE = "Premier League"

NATIONALITY = None

MINIMUM_OVERALL = 75

FORMATION = "4-2-3-1"

STRATEGY = "long_term"


# ============================================================
# EXECUTAR
# ============================================================

print("=" * 70)
print("TESTE DO BEST XI")
print("=" * 70)


team = optimize_team(

    budget=BUDGET,

    league=LEAGUE,

    nationality=NATIONALITY,

    minimum_overall=MINIMUM_OVERALL,

    formation=FORMATION,

    strategy=STRATEGY

)


# ============================================================
# RESULTADO
# ============================================================

if team is None:

    print(
        "\nNão foi possível montar o time."
    )

else:

    print("\n")

    print("=" * 70)

    print(
        f"🏆 BEST XI - {FORMATION}"
    )

    print("=" * 70)


    columns = [

        "selected_position",

        "short_name",

        "overall",

        "position_rating",

        "strategy_score",

        "value_eur",

        "club_name",

        "league_name",

    ]


    print(

        team[
            columns
        ].to_string(
            index=False
        )

    )


    # ========================================================
    # ESTATÍSTICAS
    # ========================================================

    total_cost = team[
        "value_eur"
    ].sum()


    total_rating = team[
        "position_rating"
    ].sum()


    average_rating = (

        total_rating / len(team)

    )


    remaining_budget = (

        BUDGET - total_cost

    )


    print(
        "\n" + "=" * 70
    )


    print(
        f"Valor total: "
        f"€{total_cost:,.0f}"
    )


    print(
        f"Rating total: "
        f"{total_rating:.0f}"
    )


    print(
        f"Rating médio: "
        f"{average_rating:.2f}"
    )


    print(
        f"Orçamento restante: "
        f"€{remaining_budget:,.0f}"
    )


    print("=" * 70)