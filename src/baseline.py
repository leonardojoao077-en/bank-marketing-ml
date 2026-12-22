from sklearn.dummy import DummyClassifier
from sklearn.model_selection import cross_val_score
from split import X_train, y_train

modelo = DummyClassifier(strategy="most_frequent")

acertos = cross_val_score(modelo, X_train, y_train, cv=5, scoring="accuracy")
recall = cross_val_score(modelo, X_train, y_train, cv=5, scoring="recall")

print("Acertos:", acertos.mean())
print("Interessados encontrados:", recall.mean())