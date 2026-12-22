import json
import time
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from commun import ROOT, decouper, modele, metriques, tracking, parametres

def main():
    mlflow = tracking('exploration')
    Xtr, Xte, ytr, yte, _ = decouper()
    lignes = []
    for nom in parametres()['algorithmes']:
        with mlflow.start_run(run_name=nom):
            m = modele(nom)
            debut = time.perf_counter()
            m.fit(Xtr, ytr)
            duree = time.perf_counter() - debut
            mets = {**metriques(yte, m.predict(Xte)), 'duree_secondes': duree}
            mlflow.log_params({'algorithme': nom, 'nombre_variables': Xtr.shape[1], **parametres()['algorithmes'][nom]})
            mlflow.log_metrics(mets)
            mlflow.set_tags({'jeu_donnees': 'CNOPS-2014', 'source': 'https://data.gov.ma', 'auteur': 'Douaa Soualhine'})
            lignes.append({'algorithme': nom, **mets, 'run_id': mlflow.active_run().info.run_id})
    df = pd.DataFrame(lignes).sort_values('f1', ascending=False)
    df.to_csv(ROOT / 'reports/comparaison.csv', index=False)
    print(df.to_string(index=False))
    ax = df.set_index('algorithme')[['f1', 'precision', 'rappel']].plot.bar(figsize=(10, 5), ylim=(0, 1))
    ax.axhline(parametres()['validation']['seuil_f1'], color='red', linestyle='--', label='Seuil de validation')
    plt.xticks(rotation=18, ha='right')
    plt.tight_layout()
    plt.savefig(ROOT / 'reports/comparaison.png', dpi=160)
    plt.close()

if __name__ == '__main__':
    main()
