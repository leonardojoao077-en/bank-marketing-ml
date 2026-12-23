import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from split import X_train, y_train

preparar = ColumnTransformer([
    ("numeros", StandardScaler(), make_column_selector(dtype_include="number")),
    ("texto", OneHotEncoder(handle_unknown="ignore"), make_column_selector(dtype_exclude="number")),
])
modelo = make_pipeline(preparar, RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=42, n_jobs=-1))
notas = cross_val_predict(modelo, X_train, y_train, cv=5, method="predict_proba")[:, 1]

n = int(len(y_train) * 0.2)
tabela = pd.DataFrame({"sim": y_train, "ligar": 0})
tabela.iloc[notas.argsort()[-n:], 1] = 1
tabela["idade"] = pd.cut(X_train["age"], bins=[0, 30, 60, 100], labels=["ate 30", "31 a 60", "mais de 60"])
tabela["housing"] = X_train["housing"]

for grupo in ["idade", "housing"]:
    interessados = tabela[tabela["sim"] == 1]
    print(interessados.groupby(grupo, observed=True)["ligar"].agg(["mean", "count"]).round(3))
    print(tabela.groupby("idade", observed=True)["ligar"].mean().round(3))