"""Exécuter les démonstrations et conserver les vraies sorties des commandes."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def lancer(nom, arguments, attendu=0):
    env = {**os.environ, 'PYTHONIOENCODING': 'utf-8', 'MLFLOW_TRACKING_URI': 'http://127.0.0.1:5000', 'MLFLOW_DISABLE_AGENT_HINT': '1'}
    commande = [sys.executable, *arguments]
    affichage = 'python ' + ' '.join(arguments)
    print(affichage, flush=True)
    r = subprocess.run(commande, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')
    texte = f'PS projet-medicaments> {affichage}\n{r.stdout}\nCode de sortie : {r.returncode}\n'
    (ROOT / f'reports/{nom}.log').write_text(texte, encoding='utf-8')
    print(r.stdout, flush=True)
    if r.returncode != attendu:
        raise RuntimeError(f'{nom} : code {r.returncode}, attendu {attendu}')

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    etape = sys.argv[1] if len(sys.argv) > 1 else 'tout'
    if etape in ('tout', 'A'):
        lancer('01_exploration', ['src/explorer.py'])
        lancer('02_variables', ['test_preparation.py'])
    if etape in ('tout', 'B'):
        lancer('03_comparaison', ['src/comparer.py'])
    if etape in ('tout', 'C'):
        lancer('04_pipeline_accepte', ['pipeline.py'])
        lancer('05_pipeline_refuse', ['pipeline.py', '--algorithme', 'regression_logistique'], attendu=1)
    if etape in ('tout', 'C', 'MLproject'):
        lancer('06_mlproject', ['-m', 'mlflow', 'run', '.', '--env-manager', 'local', '--experiment-name', 'medicaments-pipeline', '-P', 'algorithme=gradient_boosting'])
    if etape in ('tout', 'D'):
        lancer('07_registre', ['src/registre.py'])
    if etape == 'HTTP':
        lancer('08_http', ['src/test_http.py'])
