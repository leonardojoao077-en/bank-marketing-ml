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
n = int(len(y_train) * 0.2)

for folha in [2, 5, 20]:
    for colunas in ["sqrt", 0.3]:
        floresta = RandomForestClassifier(n_estimators=300, min_samples_leaf=folha, max_features=colunas, random_state=42, n_jobs=-1)
        modelo = make_pipeline(preparar, floresta)
        notas = cross_val_predict(modelo, X_train, y_train, cv=5, method="predict_proba")[:, 1]
        melhores = notas.argsort()[-n:]
        encontrados = y_train.iloc[melhores].sum() / y_train.sum()
        print("folha:", folha, "colunas:", colunas, "encontrados:", round(encontrados, 3))