"""Version de l’étape 4 : conversion numérique sans validation des bornes."""

import os

import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
modele = joblib.load(os.getenv("MODEL_PATH", "api/models/model.pkl"))
CHAMPS = ("montant", "anciennete", "freq_24h", "nuit")


@app.route("/", methods=["GET", "POST"])
def verifier():
    resultat = erreur = None
    if request.method == "POST":
        try:
            donnees = {champ: float(request.form[champ]) for champ in CHAMPS}
        except (KeyError, ValueError):
            erreur = "Tous les champs doivent etre des nombres."
        else:
            proba = float(modele.predict_proba(pd.DataFrame([donnees]))[0, 1])
            resultat = {"fraude": proba > 0.5, "probabilite": round(proba, 4)}
    return render_template("verifier.html", resultat=resultat, erreur=erreur, valeurs=request.form)
