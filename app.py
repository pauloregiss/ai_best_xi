import sys
from pathlib import Path
import io
import contextlib

import pandas as pd
import streamlit as st


# ============================================================
# CAMINHO DO PROJETO
# ============================================================

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))


DATASET = ROOT_DIR / "data" / "players_clean.csv"


# ============================================================
# IMPORTS DO PROJETO
# ============================================================

from src.optimizer import optimize_team
from src.formations import list_formations
from src.strategies import STRATEGIES


# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================

st.set_page_config(
    page_title="AI Best XI",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    /* ======================================================
       FUNDO
       ====================================================== */

    .stApp {
        background-color: #f5f7fa;
    }


    /* ======================================================
       TÍTULO
       ====================================================== */

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 800;
        margin-bottom: 0;
    }

    .subtitle {
        text-align: center;
        color: #6b7280;
        font-size: 17px;
        margin-bottom: 30px;
    }


    /* ======================================================
       CARDS DE MÉTRICAS
       ====================================================== */

    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    .metric-title {
        font-size: 14px;
        color: #6b7280;
        margin-bottom: 5px;
    }

    .metric-value {
        font-size: 26px;
        font-weight: 800;
    }


    /* ======================================================
       CARD DE JOGADOR
       ====================================================== */

    .player-card {
        background: white;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        padding: 16px;
        margin-bottom: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    .player-position {
        font-size: 13px;
        font-weight: 700;
        color: #6b7280;
        text-transform: uppercase;
    }

    .player-name {
        font-size: 19px;
        font-weight: 800;
    }

    .player-rating {
        font-size: 28px;
        font-weight: 900;
    }

    .player-info {
        color: #6b7280;
        font-size: 13px;
    }


    /* ======================================================
       TÍTULOS DE SEÇÃO
       ====================================================== */

    .section-title {
        font-size: 25px;
        font-weight: 800;
        margin-top: 20px;
        margin-bottom: 15px;
    }


    /* ======================================================
       BOTÃO PRINCIPAL
       ====================================================== */

    div.stButton > button {
        font-weight: 700;
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# FUNÇÕES
# ============================================================

@st.cache_data
def load_dataset():
    """
    Carrega o dataset uma única vez e mantém
    os dados em cache.
    """

    if not DATASET.exists():

        raise FileNotFoundError(
            f"Dataset não encontrado:\n{DATASET}"
        )

    return pd.read_csv(
        DATASET,
        low_memory=False
    )


def format_money(value):
    """
    Formata valores monetários de forma compacta.
    """

    if pd.isna(value):
        return "€0"

    value = float(value)

    if value >= 1_000_000_000:

        return (
            f"€{value / 1_000_000_000:.2f}B"
        )

    if value >= 1_000_000:

        return (
            f"€{value / 1_000_000:.1f}M"
        )

    if value >= 1_000:

        return (
            f"€{value / 1_000:.0f}K"
        )

    return f"€{value:.0f}"


def format_money_full(value):
    """
    Formata valores monetários completos.
    """

    if pd.isna(value):
        return "€0"

    return (
        f"€{float(value):,.0f}"
        .replace(",", ".")
    )


def format_decimal(value):
    """
    Formata números decimais usando vírgula.
    """

    return (
        f"{float(value):.2f}"
        .replace(".", ",")
    )


def get_player_name(player):
    """
    Obtém o nome do jogador.
    """

    if "short_name" in player:

        return str(
            player["short_name"]
        )

    if "long_name" in player:

        return str(
            player["long_name"]
        )

    return "Jogador"


# ============================================================
# CARREGAR DATASET
# ============================================================

try:

    df = load_dataset()

except Exception as error:

    st.error(
        "❌ Não foi possível carregar o dataset."
    )

    st.exception(error)

    st.stop()


# ============================================================
# TÍTULO
# ============================================================

st.markdown(
    '<div class="main-title">⚽ AI BEST XI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Football Squad Optimizer'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ Configuração")

    st.caption(
        "Configure os parâmetros da equipe."
    )

    st.divider()


    # ========================================================
    # LIGA
    # ========================================================

    league_options = sorted(
        df["league_name"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    league_options = [
        "Todas"
    ] + league_options


    default_league = "Premier League"


    if default_league in league_options:

        league_index = (
            league_options.index(
                default_league
            )
        )

    else:

        league_index = 0


    selected_league = st.selectbox(

        "🏆 Liga",

        league_options,

        index=league_index

    )


    # ========================================================
    # FORMAÇÃO
    # ========================================================

    formations = list_formations()


    if not formations:

        st.error(
            "Nenhuma formação disponível."
        )

        st.stop()


    default_formation = "4-2-3-1"


    if default_formation in formations:

        formation_index = (
            formations.index(
                default_formation
            )
        )

    else:

        formation_index = 0


    selected_formation = st.selectbox(

        "📐 Formação",

        formations,

        index=formation_index

    )


    # ========================================================
    # ESTRATÉGIA
    # ========================================================

    strategy_keys = list(
        STRATEGIES.keys()
    )

    strategy_labels = [

        STRATEGIES[key]

        for key in strategy_keys

    ]


    default_strategy = "value"


    if default_strategy in STRATEGIES:

        strategy_index = (
            strategy_keys.index(
                default_strategy
            )
        )

    else:

        strategy_index = 0


    selected_strategy = st.selectbox(

        "🧠 Estratégia",

        strategy_keys,

        index=strategy_index,

        format_func=lambda key:
            STRATEGIES[key]

    )


    # ========================================================
    # NACIONALIDADE
    # ========================================================

    nationality_options = sorted(

        df[
            "nationality_name"
        ]

        .dropna()

        .astype(str)

        .unique()

        .tolist()

    )


    nationality_options = [

        "Todas"

    ] + nationality_options


    selected_nationality = st.selectbox(

        "🌎 Nacionalidade",

        nationality_options,

        index=0

    )


    # ========================================================
    # OVERALL
    # ========================================================

    minimum_overall = st.slider(

        "⭐ Overall mínimo",

        min_value=1,

        max_value=99,

        value=75,

        step=1

    )


    # ========================================================
    # ORÇAMENTO
    # ========================================================

    budget = st.number_input(

        "💰 Orçamento (€)",

        min_value=1_000_000,

        max_value=1_000_000_000,

        value=150_000_000,

        step=1_000_000,

        format="%d"

    )


    st.caption(

        "Orçamento: "
        + format_money_full(budget)

    )


    st.divider()


    # ========================================================
    # BOTÃO
    # ========================================================

    generate_team = st.button(

        "⚡ MONTAR BEST XI",

        type="primary",

        use_container_width=True

    )


# ============================================================
# SESSION STATE
# ============================================================

if "result" not in st.session_state:

    st.session_state.result = None


if "config" not in st.session_state:

    st.session_state.config = None


# ============================================================
# EXECUTAR OTIMIZAÇÃO
# ============================================================

if generate_team:

    league = (

        None

        if selected_league == "Todas"

        else selected_league

    )


    nationality = (

        None

        if selected_nationality == "Todas"

        else selected_nationality

    )


    # --------------------------------------------------------
    # EXECUÇÃO
    # --------------------------------------------------------

    output_buffer = io.StringIO()


    with st.spinner(

        "🤖 A IA está montando sua equipe..."

    ):

        try:

            with contextlib.redirect_stdout(
                output_buffer
            ):

                result = optimize_team(

                    budget=budget,

                    league=league,

                    nationality=nationality,

                    minimum_overall=minimum_overall,

                    formation=selected_formation,

                    strategy=selected_strategy,

                )


            st.session_state.result = result


            st.session_state.config = {

                "league":
                    selected_league,

                "formation":
                    selected_formation,

                "strategy":
                    selected_strategy,

                "nationality":
                    selected_nationality,

                "minimum_overall":
                    minimum_overall,

                "budget":
                    budget,

            }


        except Exception as error:

            st.error(
                "❌ Erro durante a otimização."
            )

            st.exception(error)

            st.stop()


# ============================================================
# RESULTADO
# ============================================================

result = st.session_state.result
config = st.session_state.config


if result is None:

    st.info(
        "👈 Configure os parâmetros ao lado "
        "e clique em **MONTAR BEST XI**."
    )


else:

    # ========================================================
    # INFORMAÇÕES DA EXECUÇÃO
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '🏆 BEST XI'
        '</div>',
        unsafe_allow_html=True
    )


    if config:

        col1, col2, col3, col4 = st.columns(4)


        with col1:

            st.metric(
                "Formação",
                config["formation"]
            )


        with col2:

            st.metric(
                "Estratégia",
                STRATEGIES[
                    config["strategy"]
                ]
            )


        with col3:

            st.metric(
                "Liga",
                config["league"]
            )


        with col4:

            st.metric(
                "Overall mínimo",
                config["minimum_overall"]
            )


    st.divider()


    # ========================================================
    # CÁLCULOS
    # ========================================================

    total_value = (
        pd.to_numeric(
            result["value_eur"],
            errors="coerce"
        )
        .fillna(0)
        .sum()
    )


    total_rating = (
        pd.to_numeric(
            result["position_rating"],
            errors="coerce"
        )
        .fillna(0)
        .sum()
    )


    average_rating = (

        total_rating
        / len(result)

        if len(result) > 0

        else 0

    )


    budget_value = config["budget"]


    remaining_budget = (
        budget_value
        - total_value
    )


    # ========================================================
    # MÉTRICAS
    # ========================================================

    metric1, metric2, metric3, metric4 = (
        st.columns(4)
    )


    with metric1:

        st.metric(

            "⭐ Rating médio",

            format_decimal(
                average_rating
            )

        )


    with metric2:

        st.metric(

            "💰 Valor total",

            format_money(
                total_value
            )

        )


    with metric3:

        st.metric(

            "💵 Orçamento restante",

            format_money(
                remaining_budget
            )

        )


    with metric4:

        st.metric(

            "👥 Jogadores",

            len(result)

        )


    st.divider()


    # ========================================================
    # TABELA
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '📋 Escalação'
        '</div>',
        unsafe_allow_html=True
    )


    table_data = []


    for _, player in result.iterrows():

        table_data.append({

            "Posição":
                player.get(
                    "selected_position",
                    ""
                ),

            "Jogador":
                get_player_name(player),

            "Overall":
                int(
                    player.get(
                        "overall",
                        0
                    )
                ),

            "Rating posição":
                format_decimal(
                    player.get(
                        "position_rating",
                        0
                    )
                ),

            "Score":
                format_decimal(
                    player.get(
                        "strategy_score",
                        0
                    )
                ),

            "Valor":
                format_money_full(
                    player.get(
                        "value_eur",
                        0
                    )
                ),

            "Clube":
                str(
                    player.get(
                        "club_name",
                        ""
                    )
                ),

        })


    table_df = pd.DataFrame(
        table_data
    )


    st.dataframe(

        table_df,

        use_container_width=True,

        hide_index=True,

        column_config={

            "Posição":
                st.column_config.TextColumn(
                    width="small"
                ),

            "Jogador":
                st.column_config.TextColumn(
                    width="medium"
                ),

            "Overall":
                st.column_config.NumberColumn(
                    format="%d"
                ),

            "Rating posição":
                st.column_config.TextColumn(
                    width="small"
                ),

            "Score":
                st.column_config.TextColumn(
                    width="small"
                ),

            "Valor":
                st.column_config.TextColumn(
                    width="medium"
                ),

            "Clube":
                st.column_config.TextColumn(
                    width="medium"
                ),

        }

    )


    # ========================================================
    # JOGADORES EM CARDS
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '👥 Jogadores selecionados'
        '</div>',
        unsafe_allow_html=True
    )


    columns = st.columns(3)


    for index, (_, player) in enumerate(
        result.iterrows()
    ):

        column = columns[
            index % 3
        ]


        position = str(
            player.get(
                "selected_position",
                ""
            )
        )


        name = get_player_name(
            player
        )


        rating = player.get(
            "position_rating",
            0
        )


        overall = player.get(
            "overall",
            0
        )


        value = player.get(
            "value_eur",
            0
        )


        club = str(
            player.get(
                "club_name",
                ""
            )
        )


        with column:

            st.markdown(

                f"""
                <div class="player-card">

                    <div class="player-position">
                        {position}
                    </div>

                    <div class="player-name">
                        {name}
                    </div>

                    <div class="player-rating">
                        {float(rating):.0f}
                    </div>

                    <div class="player-info">
                        Overall: {int(overall)}
                    </div>

                    <div class="player-info">
                        Clube: {club}
                    </div>

                    <div class="player-info">
                        Valor: {format_money(value)}
                    </div>

                </div>
                """,

                unsafe_allow_html=True

            )


    # ========================================================
    # RESUMO FINANCEIRO
    # ========================================================

    st.markdown(
        '<div class="section-title">'
        '💰 Resumo financeiro'
        '</div>',
        unsafe_allow_html=True
    )


    finance1, finance2, finance3 = (
        st.columns(3)
    )


    with finance1:

        st.metric(

            "Orçamento",

            format_money_full(
                budget_value
            )

        )


    with finance2:

        st.metric(

            "Valor utilizado",

            format_money_full(
                total_value
            )

        )


    with finance3:

        st.metric(

            "Saldo",

            format_money_full(
                remaining_budget
            )

        )


    # ========================================================
    # CONFIGURAÇÃO UTILIZADA
    # ========================================================

    with st.expander(
        "🔎 Ver configuração utilizada"
    ):

        st.write({

            "Liga":
                config["league"],

            "Formação":
                config["formation"],

            "Estratégia":
                STRATEGIES[
                    config["strategy"]
                ],

            "Nacionalidade":
                config["nationality"],

            "Overall mínimo":
                config["minimum_overall"],

            "Orçamento":
                format_money_full(
                    config["budget"]
                ),

        })