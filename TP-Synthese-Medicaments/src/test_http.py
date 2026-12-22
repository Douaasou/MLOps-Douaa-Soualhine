import json
import requests
from commun import ROOT

def main():
    resultat = {}
    for nom in ['valide', 'invalide']:
        corps = json.loads((ROOT / f'reports/requete_{nom}.json').read_text())
        r = requests.post('http://127.0.0.1:8000/invocations', json=corps, timeout=90)
        print(f'Requête {nom} : HTTP {r.status_code}')
        print(r.text)
        resultat[nom] = {'statut': r.status_code, 'reponse': r.json()}
        assert (r.status_code == 200) if nom == 'valide' else (400 <= r.status_code < 500)
    (ROOT / 'reports/http.json').write_text(json.dumps(resultat, indent=2, ensure_ascii=False), encoding='utf-8')

if __name__ == '__main__':
    main()
