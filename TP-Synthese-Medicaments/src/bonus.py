"""Mesurer le gain de la variable de groupe et un test par molécule."""
import json
from sklearn.model_selection import GroupShuffleSplit
from commun import ROOT, brut, decouper, construire_variables, modele, metriques

def main():
    Xtr, Xte, ytr, yte, _ = decouper()
    resultats = {}
    for nom in ['regression_logistique', 'hist_gradient_boosting']:
        resultats[nom] = {}
        for groupe in [True, False]:
            cols = Xtr.columns if groupe else Xtr.columns.drop('NB_PRESENTATIONS_DCI')
            m = modele(nom).fit(Xtr[cols], ytr)
            resultats[nom]['avec_groupe' if groupe else 'sans_groupe'] = metriques(yte, m.predict(Xte[cols]))
    d = brut()
    tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42).split(d, groups=d['DCI1']))
    train, test = d.iloc[tr], d.iloc[te]
    effectifs = train.groupby('DCI1').size().to_dict()
    a,b = construire_variables(train, effectifs)
    c,e = construire_variables(test, effectifs)
    m = modele('hist_gradient_boosting').fit(a,b)
    resultats['test_par_molecule'] = {**metriques(e, m.predict(c)), 'train':len(train), 'test':len(test), 'molecules_communes':len(set(train.DCI1) & set(test.DCI1))}
    # Mesure du recouvrement pour le split principal, sans utiliser les étiquettes.
    from sklearn.model_selection import train_test_split
    train, test = train_test_split(d, test_size=0.25, random_state=42)
    cles = ['NOM', 'DCI1', 'DOSAGE1', 'UNITE_DOSAGE1', 'FORME', 'PRESENTATION']
    def signatures(df):
        return df[cles].fillna('').astype(str).agg('|'.join, axis=1)
    resultats['lignes_test_presentation_connue'] = int(signatures(test).isin(set(signatures(train))).sum())
    (ROOT / 'reports/bonus.json').write_text(json.dumps(resultats, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(resultats, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
