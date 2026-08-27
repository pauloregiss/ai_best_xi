import pandas as pd


df = pd.read_csv(
    "data/players.csv",
    low_memory=False
)

df = df[df["fifa_version"] == 26].copy()

print("=" * 60)
print("ANÁLISE DO DATASET")
print("=" * 60)

print(f"\nJogadores: {len(df)}")

print("\nTop 20 ligas:")
print(
    df["league_name"]
    .value_counts()
    .head(20)
)

print("\nTop 20 nacionalidades:")
print(
    df["nationality_name"]
    .value_counts()
    .head(20)
)

print("\nPosições principais:")

positions = (
    df["player_positions"]
    .str.split(", ")
    .explode()
    .value_counts()
)

print(positions)

print("\nOverall:")
print(df["overall"].describe())

print("\nPotential:")
print(df["potential"].describe())

print("\nValor:")
print(df["value_eur"].describe())