import json
import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix

COUT_FN = 1000
COUT_FP = 50

test = pd.read_csv("data/prepare/test.csv")
modele = joblib.load("models/model.pkl")
X = test.drop(columns="fraude")
y = test["fraude"]
proba = modele.predict_proba(X)[:, 1]

def calculer(seuil):
    predictions = (proba >= seuil).astype(int)
    tn, fp, fn, tp = confusion_matrix(
        y, predictions, labels=[0, 1]
    ).ravel()

    return {
        "seuil": seuil,
        "cout_mad": int(COUT_FN * fn + COUT_FP * fp),
        "fraudes_manquees": int(fn),
        "fausses_alertes": int(fp)
    }

reference = calculer(0.50)
resultats = [calculer(i / 100) for i in range(5, 96)]
meilleur = min(resultats, key=lambda r: r["cout_mad"])
economie = reference["cout_mad"] - meilleur["cout_mad"]

print("Seuil 0.50 :", reference)
print("Meilleur seuil :", meilleur)
print("Economie :", economie, "MAD")

with open("reports/seuil_cout.json", "w") as fichier:
    json.dump({
        "reference": reference,
        "meilleur": meilleur,
        "economie_mad": economie,
        "resultats": resultats
    }, fichier, indent=2)
