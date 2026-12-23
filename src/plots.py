import matplotlib.pyplot as plt
from split import X_train, y_train

for coluna in ["job", "contact", "poutcome"]:
    taxa = y_train.groupby(X_train[coluna]).mean().sort_values() * 100
    plt.figure(figsize=(8, 5))
    taxa.plot.barh()
    plt.xlabel("Clients who said yes (%)")
    plt.title("Yes rate by " + coluna)
    plt.tight_layout()
    plt.savefig("docs/" + coluna + ".png")
    plt.close()

print("Graficos guardados em docs")