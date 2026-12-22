import argparse
import json
import subprocess
import sys
import joblib
import pandas as pd
import mlflow.sklearn
from mlflow.models import infer_signature
from src.commun import ROOT, parametres, tracking

def main(nom=None):
    p = parametres()
    nom = nom or p['entrainement']['algorithme']
    mlflow = tracking('pipeline')
    with mlflow.start_run(run_name=f'pipeline-{nom}') as run:
        mlflow.set_tags({'auteur': 'Douaa Soualhine', 'jeu_donnees': 'CNOPS-2014', 'source': 'https://data.gov.ma'})
        for etape in ['preparer', 'entrainer', 'evaluer']:
            with mlflow.start_run(run_name=etape, nested=True):
                commande = [sys.executable, str(ROOT / f'src/{etape}.py')]
                if etape == 'entrainer':
                    commande += ['--algorithme', nom]
                subprocess.run(commande, cwd=ROOT, check=True)
        mets = json.loads((ROOT / 'reports/metrics.json').read_text())
        mlflow.log_params({'algorithme': nom, 'nombre_variables': 8, **p['preparation'],
                           **p['algorithmes'][nom], **p['validation']})
        mlflow.log_metrics(mets)
        for chemin in ['reports/metrics.json', 'reports/confusion.png', 'params.yaml', 'data/prepare/effectifs_dci.json']:
            mlflow.log_artifact(str(ROOT / chemin))
        if mets['f1'] < p['validation']['seuil_f1']:
            mlflow.set_tag('statut', 'refuse')
            print(f"REFUSÉ : F1={mets['f1']:.4f} < {p['validation']['seuil_f1']} ; aucun enregistrement")
            raise SystemExit(1)
        m = joblib.load(ROOT / 'models/model.joblib')
        X = pd.read_csv(ROOT / 'data/prepare/test.csv', float_precision='round_trip').drop(columns='generique').astype('float64').head(3)
        # Types sklearn internes explicitement identifiés et approuvés pour nos modèles locaux.
        approuves = ['numpy.dtype', 'sklearn.ensemble._hist_gradient_boosting.predictor.TreePredictor',
                     'sklearn._loss.loss.HalfBinomialLoss', 'sklearn._loss.link.LogitLink',
                     'sklearn.ensemble._hist_gradient_boosting.binning._BinMapper',
                     'sklearn.tree._tree.Tree', 'sklearn._loss._loss.CyHalfBinomialLoss']
        info = mlflow.sklearn.log_model(m, name='model', input_example=X,
            signature=infer_signature(X, m.predict(X)),
            registered_model_name=p['mlflow']['modele'], skops_trusted_types=approuves)
        mlflow.set_tag('statut', 'accepte')
        resultat = {'run_id': run.info.run_id, 'model_uri': info.model_uri, 'algorithme': nom, **mets}
        (ROOT / 'reports/dernier_pipeline.json').write_text(json.dumps(resultat, indent=2), encoding='utf-8')
        print(f"ACCEPTÉ : F1={mets['f1']:.4f} >= {p['validation']['seuil_f1']} ; {info.model_uri}")

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--algorithme')
    main(a.parse_args().algorithme)
