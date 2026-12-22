from pathlib import Path

for dossier in ["models", "reports"]:
    Path(dossier).mkdir(parents=True, exist_ok=True)

import sys
import subprocess
import json
import yaml
import joblib
import inspect
import mlflow
import mlflow.sklearn

with open("params.yaml", encoding="utf-8-sig") as fichier:
    P = yaml.safe_load(fichier)

mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("tp2-pipeline")

with mlflow.start_run(run_name="pipeline"):
    for etape in ["valider", "preparer", "entrainer", "evaluer"]:
        with mlflow.start_run(run_name=etape, nested=True):
            subprocess.run(
                [sys.executable, f"src/{etape}.py"],
                check=True
            )

    with open("reports/metrics.json", encoding="utf-8") as fichier:
        mets = json.load(fichier)

    mlflow.log_params({
        **P["preparation"],
        **P["entrainement"],
        **P["validation"]
    })
    mlflow.log_metrics(mets)
    mlflow.log_artifact("reports/metrics.json")
    mlflow.log_artifact("reports/confusion.png")

    seuil = P["validation"]["seuil_f1"]

    if mets["f1"] >= seuil:
        options = {"registered_model_name": "fraude-tp2"}
        arguments = inspect.signature(mlflow.sklearn.log_model).parameters

        if "name" in arguments:
            options["name"] = "model"
        else:
            options["artifact_path"] = "model"

        if "skops_trusted_types" in arguments:
            options["skops_trusted_types"] = ["sklearn.tree._tree.Tree"]

        mlflow.sklearn.log_model(
            joblib.load("models/model.pkl"),
            **options
        )
        mlflow.set_tag("statut", "accepte")
        print(f"modele accepte : F1 {mets['f1']} >= {seuil}")
    else:
        mlflow.set_tag("statut", "refuse")
        raise SystemExit(
            f"modele refuse : F1 {mets['f1']} < seuil {seuil}"
        )
