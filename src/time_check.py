from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from split import X_train, y_train

X = X_train.sort_index()
y = y_train.sort_index()

corte = int(len(X) * 0.8)
X_antigos, X_recentes = X.iloc[:corte], X.iloc[corte:]
y_antigos, y_recentes = y.iloc[:corte], y.iloc[corte:]

preparar = ColumnTransformer([
    ("numeros", StandardScaler(), make_column_selector(dtype_include="number")),
    ("texto", OneHotEncoder(handle_unknown="ignore"), make_column_selector(dtype_exclude="number")),
])
modelo = make_pipeline(preparar, RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=42, n_jobs=-1))

modelo.fit(X_antigos, y_antigos)
notas = modelo.predict_proba(X_recentes)[:, 1]

n = int(len(y_recentes) * 0.2)
melhores = notas.argsort()[-n:]
encontrados = y_recentes.iloc[melhores].sum() / y_recentes.sum()

print("Sim nos antigos:", round(y_antigos.mean(), 3))
print("Sim nos recentes:", round(y_recentes.mean(), 3))
print("Encontrados nos recentes:", round(encontrados, 3))