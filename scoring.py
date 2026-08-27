def calculate_score(player, position):

    if position == "GK":
        return (
            player["overall"] * 0.40
        )

    elif position == "CB":
        return (
            player["defending"] * 0.35 +
            player["physical"] * 0.20 +
            player["pace"] * 0.15 +
            player["passing"] * 0.10 +
            player["overall"] * 0.20
        )

    elif position in ["LB", "RB"]:
        return (
            player["pace"] * 0.20 +
            player["defending"] * 0.25 +
            player["passing"] * 0.15 +
            player["dribbling"] * 0.15 +
            player["physical"] * 0.10 +
            player["overall"] * 0.15
        )

    elif position == "CM":
        return (
            player["passing"] * 0.25 +
            player["dribbling"] * 0.20 +
            player["defending"] * 0.15 +
            player["physical"] * 0.10 +
            player["overall"] * 0.30
        )

    elif position in ["LW", "RW"]:
        return (
            player["pace"] * 0.20 +
            player["shooting"] * 0.20 +
            player["passing"] * 0.10 +
            player["dribbling"] * 0.30 +
            player["overall"] * 0.20
        )

    elif position == "ST":
        return (
            player["shooting"] * 0.35 +
            player["pace"] * 0.20 +
            player["dribbling"] * 0.20 +
            player["physical"] * 0.10 +
            player["overall"] * 0.15
        )

    return player["overall"]