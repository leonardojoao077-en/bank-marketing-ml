import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from split import X_train, y_train

X_estudo, X_mini, y_estudo, y_mini = train_test_split(
    X_train, y_train, test_size=0.2, stratify=y_train, random_state=42
)

preparar = ColumnTransformer([
    ("numeros", StandardScaler(), make_column_selector(dtype_include="number")),
    ("texto", OneHotEncoder(handle_unknown="ignore"), make_column_selector(dtype_exclude="number")),
])
modelo = make_pipeline(preparar, RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=42, n_jobs=-1))
modelo.fit(X_estudo, y_estudo)

def recall_20(modelo, X, y):
    notas = modelo.predict_proba(X)[:, 1]
    n = int(len(y) * 0.2)
    melhores = notas.argsort()[-n:]
    return y.iloc[melhores].sum() / y.sum()

resultado = permutation_importance(modelo, X_mini, y_mini, scoring=recall_20, n_repeats=5, random_state=42)
importancia = pd.Series(resultado.importances_mean, index=X_mini.columns)
print(importancia.sort_values(ascending=False).round(3))