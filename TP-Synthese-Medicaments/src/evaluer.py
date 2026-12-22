import json
import joblib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from commun import ROOT, metriques

def main():
    d = pd.read_csv(ROOT / 'data/prepare/test.csv', float_precision='round_trip')
    m = joblib.load(ROOT / 'models/model.joblib')
    y = d['generique']
    pred = m.predict(d.drop(columns='generique').astype('float64'))
    mets = metriques(y, pred)
    (ROOT / 'reports/metrics.json').write_text(json.dumps(mets, indent=2), encoding='utf-8')
    ConfusionMatrixDisplay.from_predictions(y, pred, display_labels=['Princeps (0)', 'Générique (1)'], cmap='Blues')
    plt.title('Classification des médicaments — jeu de test')
    plt.tight_layout()
    plt.savefig(ROOT / 'reports/confusion.png', dpi=160)
    plt.close()
    print(json.dumps(mets, indent=2))
    print('Matrice de confusion :', confusion_matrix(y, pred).tolist())

if __name__ == '__main__':
    main()
