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

tabela = X_train[["age", "job", "housing", "contact", "month", "poutcome"]].copy()
tabela["nota"] = notas.round(3)

perdidos = tabela[y_train == 1].nsmallest(10, "nota")
falsos = tabela[y_train == 0].nlargest(10, "nota")

print("INTERESSADOS PERDIDOS")
print(perdidos.to_string())
print("FALSOS ALARMES")
print(falsos.to_string())
perdidos.to_csv("docs/errors_missed.csv")
falsos.to_csv("docs/errors_false_alarms.csv")