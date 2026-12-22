import argparse
import time
import json
import joblib
import pandas as pd
from commun import ROOT, modele, parametres

def main(nom=None):
    nom = nom or parametres()['entrainement']['algorithme']
    df = pd.read_csv(ROOT / 'data/prepare/train.csv', float_precision='round_trip')
    m = modele(nom)
    debut = time.perf_counter()
    m.fit(df.drop(columns='generique').astype('float64'), df['generique'])
    duree = time.perf_counter() - debut
    (ROOT / 'models').mkdir(exist_ok=True)
    joblib.dump(m, ROOT / 'models/model.joblib')
    (ROOT / 'reports/entrainement.json').write_text(json.dumps({'algorithme': nom, 'duree_secondes': duree}), encoding='utf-8')
    print(f'Entraînement : {nom} ; durée {duree:.3f} s')

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--algorithme')
    main(a.parse_args().algorithme)
