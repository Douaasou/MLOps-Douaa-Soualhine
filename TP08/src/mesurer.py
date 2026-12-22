import os
import json
import time
import statistics
import joblib
import pandas as pd

modele = joblib.load("models/model.pkl")
X = pd.read_csv("data/prepare/test.csv").drop(columns="fraude")

taille = os.path.getsize("models/model.pkl") / 1e6

modele.predict(X)

temps = []
for _ in range(20):
    debut = time.perf_counter()
    modele.predict(X)
    temps.append((time.perf_counter() - debut) * 1000)

latence = statistics.median(temps)

mesures = {
    "taille_mo": taille,
    "latence_ms": latence
}

with open("reports/mesures.json", "w") as fichier:
    json.dump(mesures, fichier, indent=2)

print(f"Taille : {taille:.2f} Mo")
print(f"Latence : {latence:.2f} ms pour {len(X)} lignes")
print("Mesure terminee")
