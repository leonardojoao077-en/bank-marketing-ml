import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/bank-full.csv", sep=";")

X = df.drop(columns=["y", "duration", "campaign"])
y = (df["y"] == "yes").astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

print("Treino:", len(X_train), "Teste:", len(X_test))
print("Sim no treino:", y_train.mean(), "Sim no teste:", y_test.mean())

