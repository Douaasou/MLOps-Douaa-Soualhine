import json
import mlflow
import mlflow.pyfunc
import mlflow.sklearn
import joblib
from mlflow import MlflowClient
from commun import ROOT, parametres, tracking, decouper

def main():
    tracking('pipeline')
    nom = parametres()['mlflow']['modele']
    client = MlflowClient()
    versions = client.search_model_versions(f"name='{nom}'")
    if len(versions) < 2:
        raise RuntimeError('Deux versions acceptées sont nécessaires')
    versions = sorted(versions, key=lambda v: client.get_run(v.run_id).data.metrics['f1'], reverse=True)
    meilleur, candidat = versions[:2]
    for v in versions:
        print(f"Version {v.version} : F1={client.get_run(v.run_id).data.metrics['f1']:.4f}")
    client.set_registered_model_alias(nom, 'production', meilleur.version)
    client.set_registered_model_alias(nom, 'staging', candidat.version)
    client.update_model_version(nom, meilleur.version, description='Douaa Soualhine — meilleur F1 test ; CNOPS 2014 ; 8 variables numériques.')
    _, X, _, y, _ = decouper()
    # Choisir deux lignes réelles ; les prédictions peuvent différer des étiquettes.
    exemple = X.loc[[y[y == 1].index[0], y[y == 0].index[0]]]
    uri = f'models:/{nom}@production'
    def predire(etape):
        version = client.get_model_version_by_alias(nom, 'production').version
        predictions = mlflow.pyfunc.load_model(uri).predict(exemple).tolist()
        print(f'{etape} : production -> version {version}, prédictions={predictions}')
        return {'etape': etape, 'version': version, 'predictions': predictions}
    traces = [predire('État initial')]
    try:
        client.set_registered_model_alias(nom, 'production', candidat.version)
        traces.append(predire('Promotion'))
    finally:
        client.set_registered_model_alias(nom, 'production', meilleur.version)
    traces.append(predire('Retour arrière'))
    production = mlflow.sklearn.load_model(uri)
    joblib.dump(production, ROOT / 'models/model.joblib')
    from evaluer import main as evaluer
    evaluer()
    dossier = mlflow.artifacts.download_artifacts(artifact_uri=f'models:/{nom}/{meilleur.version}', dst_path=str(ROOT / 'models/production_mlflow'))
    from pathlib import Path
    signature = Path(dossier) / 'MLmodel'
    (ROOT / 'reports/MLmodel.txt').write_text(signature.read_text(encoding='utf-8'), encoding='utf-8')
    (ROOT / 'reports/versions.json').write_text(json.dumps([
        {'version':v.version, 'f1':client.get_run(v.run_id).data.metrics['f1'], 'run_id':v.run_id, 'alias':'production' if v.version == meilleur.version else 'staging'} for v in versions
    ], indent=2), encoding='utf-8')
    (ROOT / 'reports/registre.json').write_text(json.dumps(traces, indent=2, ensure_ascii=False), encoding='utf-8')
    corps = {'dataframe_split': {'columns': exemple.columns.tolist(), 'data': exemple.values.tolist()}}
    (ROOT / 'reports/requete_valide.json').write_text(json.dumps(corps), encoding='utf-8')
    (ROOT / 'reports/requete_invalide.json').write_text(json.dumps({'dataframe_split': {'columns': ['PPV'], 'data': [['erreur']]}}), encoding='utf-8')

if __name__ == '__main__':
    main()
