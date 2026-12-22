import sys
import pandas as pd

fichier = sys.argv[1] if len(sys.argv) > 1 else "data/transactions.csv"
df = pd.read_csv(fichier)
erreurs = []

attendues = {"montant", "anciennete", "freq_24h", "nuit", "fraude"}
absentes = attendues - set(df.columns)

if absentes:
    erreurs.append("colonnes absentes : " + ", ".join(sorted(absentes)))

manquantes = int(df.isna().sum().sum())
if manquantes:
    erreurs.append(f"valeurs manquantes : {manquantes}")

if "montant" in df:
    nombre = int((df["montant"] <= 0).sum())
    if nombre:
        erreurs.append(f"montants <= 0 : {nombre} lignes")

if "nuit" in df:
    if not df["nuit"].isin([0, 1]).all():
        erreurs.append("nuit doit valoir 0 ou 1")

if "freq_24h" in df:
    if not (df["freq_24h"] >= 1).all():
        erreurs.append("freq_24h doit etre >= 1")

if "fraude" in df:
    if not df["fraude"].isin([0, 1]).all():
        erreurs.append("fraude doit valoir 0 ou 1")
    taux = df["fraude"].mean()
    if not 0.01 <= taux <= 0.50:
        erreurs.append("taux de fraude hors de [1 %, 50 %]")

if erreurs:
    print("VALIDATION ECHOUEE")
    for erreur in erreurs:
        print(" -", erreur)
    sys.exit(1)

print(f"validation OK : {len(df)} lignes, taux de fraude {taux:.1%}")
