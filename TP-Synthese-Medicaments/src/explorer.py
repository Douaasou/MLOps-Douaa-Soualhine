import hashlib
import platform
import json
import importlib.metadata as metadata
from commun import ROOT, brut, parametres

def main():
    p = parametres()['donnees']
    chemin = ROOT / p['fichier']
    md5 = hashlib.md5(chemin.read_bytes()).hexdigest()
    assert chemin.stat().st_size == p['taille'], 'Taille incorrecte'
    assert md5 == p['md5'], 'MD5 incorrect'
    d = brut()
    resultats = {
        'taille': chemin.stat().st_size, 'md5': md5,
        'systeme': platform.platform(), 'python': platform.python_version(),
        'versions': {n: metadata.version(n) for n in ['mlflow', 'scikit-learn', 'pandas', 'openpyxl']},
        'dimensions': list(d.shape), 'colonnes': d.columns.tolist(),
        'manquants': {c: int(v) for c, v in d.isna().sum().items()},
        'cible': {str(c): int(v) for c,v in d['PRINCEPS_GENERIQUE'].value_counts().items()},
        'remboursement': {str(c): int(v) for c,v in d['TAUX_REMBOURSEMENT'].value_counts().items()},
        'ppv': d['PPV'].describe().to_dict(), 'molecules': int(d['DCI1'].nunique()),
        'dosages_non_numeriques': int(__import__('pandas').to_numeric(d['DOSAGE1'], errors='coerce').isna().sum()),
    }
    assert d.shape == (5917, 12)
    assert resultats['cible'] == {'P': 3031, 'G': 2886}
    (ROOT / 'reports').mkdir(exist_ok=True)
    (ROOT / 'reports/exploration.json').write_text(json.dumps(resultats, indent=2, ensure_ascii=False), encoding='utf-8')
    print('Fichier :', chemin.name)
    for k in ['taille', 'md5', 'systeme', 'python', 'versions', 'dimensions']:
        print(k, ':', resultats[k])
    print('Colonnes :', ', '.join(d.columns[:6]))
    print('          ', ', '.join(d.columns[6:]))
    print('Valeurs manquantes par colonne :')
    print(d.isna().sum().to_string())
    for k in ['cible', 'remboursement', 'molecules', 'dosages_non_numeriques']:
        print(k, ':', resultats[k])
    print('Prix public :', d['PPV'].describe().round(3).to_dict())

if __name__ == '__main__':
    main()
