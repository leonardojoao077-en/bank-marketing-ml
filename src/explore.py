import pandas as pd

df = pd.read_csv("data/bank-full.csv", sep=";")
print(df.shape)
print(df.head())
print(df["y"].value_counts())
print(df["y"].value_counts(normalize=True))
print((df == "unknown").sum())
sem_resultado = df[df["poutcome"] == "unknown"]
print(sem_resultado["pdays"].value_counts().head())
print(df[["age", "balance", "campaign"]].describe())
print(df.groupby("y")["duration"].mean())