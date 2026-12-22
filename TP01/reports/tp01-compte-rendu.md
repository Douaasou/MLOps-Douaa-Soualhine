# TP01 — Découvrir la boîte à outils MLOps

**Douaa Soualhine — Groupe 4**

1. **Paramètre et métrique.** Un paramètre décrit la configuration choisie avant l’entraînement. Par exemple, `n_estimators=500` fixe le nombre d’arbres. Une métrique mesure un résultat. Le `f1_test` de ce run vaut environ 0,8669 sur le jeu de test.
2. **Choix entre deux performances proches.** À écart de F1 négligeable pour l’usage, je promeus le modèle qui s’entraîne le plus vite. Il réduit le coût des réentraînements. Dans la série du TP, la forêt à 300 arbres atteint 0,8636 et celle à 500 atteint 0,8669. La meilleure exécution selon le F1, comme demandé à l’étape 5, est `rf-500-16` et correspond à la version 1 de `fraude-tp1`.
3. **Alias de production.** `models:/fraude-tp1@production` permet au service de charger la version désignée par le registre. On peut promouvoir une autre version ou revenir à la précédente en déplaçant l’alias, sans modifier le code du service.
4. **Pointeur DVC.** `data/transactions.csv.dvc` indique le chemin du CSV, son empreinte MD5, l’algorithme utilisé et sa taille en octets. Git suit ce petit pointeur. DVC conserve le contenu, ce qui évite de stocker chaque version volumineuse dans l’historique Git et permet de restaurer la version associée au commit.
5. **Reproductibilité.** Je journaliserais l’empreinte DVC exacte des données d’entraînement et les versions de Python et des dépendances. Ces informations permettent de retrouver les mêmes entrées et le même environnement logiciel.
## Captures MLflow

![Comparaison des cinq runs récents et de la métrique f1_test](tp01-comparaison-mlflow.png)

![Registre MLflow, fraude-tp1 version 1 avec l’alias production](tp01-registre-mlflow.png)
