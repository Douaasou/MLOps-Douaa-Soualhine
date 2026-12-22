import json
from pathlib import Path

import joblib
import pandas as pd

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.metrics import (
    f1_score,
    precision_score,
    recall_score,
    ConfusionMatrixDisplay,
)

te = pd.read_csv("data/prepare/test.csv")

X = te.drop(columns="fraude")
y = te["fraude"]

m = joblib.load("models/model.pkl")
pred = m.predict(X)

metrics = {
    "f1": round(f1_score(y, pred), 4),
    "precision": round(precision_score(y, pred), 4),
    "recall": round(recall_score(y, pred), 4),
}

Path("reports").mkdir(exist_ok=True)

with open("reports/metrics.json", "w") as fichier:
    json.dump(metrics, fichier, indent=2)

ConfusionMatrixDisplay.from_predictions(y, pred)
plt.savefig("reports/confusion.png", dpi=110, bbox_inches="tight")
plt.close()

print("evaluation :", metrics)
