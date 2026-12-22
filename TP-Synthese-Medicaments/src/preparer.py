import json
from commun import ROOT, decouper

def main():
    Xtr, Xte, ytr, yte, effectifs = decouper()
    dossier = ROOT / 'data/prepare'
    dossier.mkdir(parents=True, exist_ok=True)
    for nom, X, y in [('train', Xtr, ytr), ('test', Xte, yte)]:
        X.assign(generique=y).to_csv(dossier / f'{nom}.csv', index=False)
    (dossier / 'effectifs_dci.json').write_text(json.dumps(effectifs, ensure_ascii=False), encoding='utf-8')
    print(f'Préparation : {len(Xtr)} lignes train / {len(Xte)} lignes test ; {Xtr.shape[1]} variables')

if __name__ == '__main__':
    main()
