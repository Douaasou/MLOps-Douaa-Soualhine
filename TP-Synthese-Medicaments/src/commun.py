"""Traitements communs : aucune information de la cible dans les variables."""
from pathlib import Path
import os
import sys
import yaml
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, GradientBoostingClassifier

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = Path(__file__).resolve().parents[1]
COLONNES = ['PPV', 'PH', 'PRIX_BR', 'DOSAGE1', 'TAUX_REMBOURSEMENT',
            'ECART_PRIX', 'RATIO_BR_PPV', 'NB_PRESENTATIONS_DCI']

def parametres():
    with (ROOT / 'params.yaml').open(encoding='utf-8') as f:
        return yaml.safe_load(f)

def brut():
    return pd.read_excel(ROOT / parametres()['donnees']['fichier'])

def construire_variables(df, effectifs=None):
    """8 doubles, 3 construits. effectifs provient uniquement du train.

    Les dosages incompatibles restent NaN ; l'imputation est ajustée au train
    dans le pipeline sklearn. Un groupe inconnu est compté comme 1.
    DOSAGE1 garde son unité native : limite explicitée dans le rapport.
    """
    X = pd.DataFrame(index=df.index)
    for c in ['PPV', 'PH', 'PRIX_BR', 'DOSAGE1']:
        X[c] = pd.to_numeric(df[c].astype(str).str.replace(',', '.', regex=False), errors='coerce')
    X['TAUX_REMBOURSEMENT'] = pd.to_numeric(
        df['TAUX_REMBOURSEMENT'].astype(str).str.replace('%', '', regex=False).str.strip(), errors='coerce') / 100
    X['ECART_PRIX'] = X['PPV'] - X['PH']
    X['RATIO_BR_PPV'] = X['PRIX_BR'].div(X['PPV'].replace(0, np.nan)).fillna(0)
    if effectifs is None:
        effectifs = df.groupby('DCI1').size().to_dict()
    X['NB_PRESENTATIONS_DCI'] = df['DCI1'].map(effectifs).fillna(1)
    y = df['PRINCEPS_GENERIQUE'].map({'G': 1, 'P': 0})
    if y.isna().any():
        raise ValueError('Cible différente de P ou G')
    return X[COLONNES].astype('float64'), y.astype('int64')

def decouper():
    from sklearn.model_selection import train_test_split
    d = brut()
    tr, te = train_test_split(d, **parametres()['preparation'])
    effectifs = tr.groupby('DCI1').size().to_dict()
    Xtr, ytr = construire_variables(tr, effectifs)
    Xte, yte = construire_variables(te, effectifs)
    return Xtr, Xte, ytr, yte, effectifs

def modele(nom, options=None):
    p = parametres()
    kw = dict(p['algorithmes'][nom] if options is None else options)
    seed = p['preparation']['random_state']
    constructeurs = {
        'regression_logistique': lambda: LogisticRegression(random_state=seed, **kw),
        'voisins': lambda: KNeighborsClassifier(**kw),
        'arbre': lambda: DecisionTreeClassifier(random_state=seed, **kw),
        'hist_gradient_boosting': lambda: HistGradientBoostingClassifier(random_state=seed, **kw),
        'gradient_boosting': lambda: GradientBoostingClassifier(random_state=seed, **kw),
    }
    etapes = [SimpleImputer(strategy='median', add_indicator=False)]
    if nom in ('regression_logistique', 'voisins'):
        etapes.append(StandardScaler())
    return make_pipeline(*etapes, constructeurs[nom]())

def tracking(experience):
    import mlflow
    p = parametres()['mlflow']
    mlflow.set_tracking_uri(os.environ.get('MLFLOW_TRACKING_URI', p['tracking_uri']))
    mlflow.set_experiment(p[experience])
    return mlflow

def metriques(y, prediction):
    from sklearn.metrics import f1_score, precision_score, recall_score
    return {'f1': float(f1_score(y, prediction, zero_division=0)),
            'precision': float(precision_score(y, prediction, zero_division=0)),
            'rappel': float(recall_score(y, prediction, zero_division=0))}
