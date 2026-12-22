import yaml
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

with open("params.yaml", encoding="utf-8-sig") as fichier:
    params = yaml.safe_load(fichier)

p = params["entrainement"]
tr = pd.read_csv("data/prepare/train.csv")

X = tr.drop(columns="fraude")
y = tr["fraude"]

m = RandomForestClassifier(
    n_estimators=p["n_estimators"],
    max_depth=p["max_depth"],
    random_state=params["preparation"]["random_state"]
)

m.fit(X, y)
joblib.dump(m, "models/model.pkl")

print("entrainement : modele ecrit dans models/model.pkl")
