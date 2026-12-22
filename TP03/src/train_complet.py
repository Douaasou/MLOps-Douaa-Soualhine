import sys
import json
import subprocess
import hashlib
from pathlib import Path

import pandas as pd
import mlflow
import mlflow.sklearn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    f1_score, precision_score, recall_score,
    roc_auc_score, ConfusionMatrixDisplay
)

n_estimators = int(sys.argv[1])
max_depth = int(sys.argv[2])

Path("reports").mkdir(exist_ok=True)
mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("tp3-registre")

df = pd.read_csv("data/transactions.csv")
X = df.drop(columns="fraude")
y = df["fraude"]
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.25, random_state=42
)

commit = subprocess.check_output(
    ["git", "rev-parse", "HEAD"], text=True
).strip()
empreinte = hashlib.sha256(
    Path("data/transactions.csv").read_bytes()
).hexdigest()

with mlflow.start_run(run_name=f"rf-{n_estimators}-{max_depth}"):
    modele = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    ).fit(Xtr, ytr)

    pred = modele.predict(Xte)
    proba = modele.predict_proba(Xte)[:, 1]

    mlflow.log_params({
        "n_estimators": n_estimators,
        "max_depth": max_depth,
        "random_state": 42,
        "test_size": 0.25
    })
    mlflow.log_metrics({
        "f1": f1_score(yte, pred),
        "precision": precision_score(yte, pred),
        "recall": recall_score(yte, pred),
        "roc_auc": roc_auc_score(yte, proba)
    })
    mlflow.set_tags({
        "auteur": "Douaa Soualhine",
        "commit": commit,
        "jeu_de_donnees": "transactions v1",
        "donnees_sha256": empreinte
    })

    ConfusionMatrixDisplay.from_predictions(yte, pred)
    plt.savefig("reports/confusion.png", dpi=110, bbox_inches="tight")
    plt.close()
    mlflow.log_artifact("reports/confusion.png")

    importances = {
        nom: round(float(valeur), 4)
        for nom, valeur in zip(X.columns, modele.feature_importances_)
    }
    with open("reports/importances.json", "w") as fichier:
        json.dump(importances, fichier, indent=2)
    mlflow.log_artifact("reports/importances.json")

    info = mlflow.sklearn.log_model(
        modele,
        name="model",
        input_example=Xte.head(3),
        skops_trusted_types=["sklearn.tree._tree.Tree"]
    )

    print("F1 =", round(f1_score(yte, pred), 4))
    print("URI du modele :", info.model_uri)
