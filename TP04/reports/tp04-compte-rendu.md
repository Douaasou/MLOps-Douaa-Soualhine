# TP04 — Versionner données et expérimentations avec DVC

**Douaa Soualhine — Groupe 4**

## Contrôles des données et du dépôt

- Étape 1. Le CSV de démonstration fait 34 533 241 octets. Le dossier `.git` est passé de 27 254 à 13 943 263 octets après le commit. Après retrait du CSV de l’état courant, `.git` occupe encore 13 943 751 octets. Le test a été réalisé dans un dépôt séparé. [Sortie de la mesure](tp04-mesure-git.txt)
- Étapes 2 à 4. Le stockage `C:\dvcstore` a fourni les deux versions existantes. Les couples Git/DVC ont été testés dans l’ordre v1 → v2 → v1 → v2. Les empreintes de v1 et v2 sont respectivement `CF9F6F86C141E7DF32C61715C493483F` et `21E203794A21E494F757CE4D886C6265`. Le premier montant passe de 493,42 à 641,45, soit une hausse de 30 % après arrondi. [Sortie du retour arrière](tp04-versions-dvc.txt)
- Étape 8. Le clone du tag `v3` ne contenait initialement aucun `transactions.csv`. Après `dvc pull`, son MD5 `21E203794A21E494F757CE4D886C6265` correspond à celui du fichier de travail et au pointeur du clone. [Sortie du clone et du pull](tp04-clone-dvc.txt)

## Reproductibilité du pipeline

- Étape 5. Le DAG relie la source DVC à `preparer`, `entrainer` et `evaluer`. Sur un clone frais du tag `v3`, l’évaluation supposait que `reports/` existait. Après avoir ajouté la création de ce dossier à `src/evaluer.py`, le premier `dvc repro --force` a exécuté les trois étapes et obtenu un F1 de `0,8593`. Le deuxième `dvc repro` a ignoré les trois étapes parce que leurs entrées étaient inchangées. [Sortie des deux reproductions](tp04-repro-dvc.txt)
- Étape 6. À profondeur 6, DVC a ignoré `preparer`, puis a relancé `entrainer` et `evaluer`. Le F1 observé a été `0,8293`. [Sortie du déclenchement ciblé](tp04-declenchement-dvc.txt)
- Étape 7. Les trois expériences sont comparées à la référence de la configuration actuelle, 300 arbres et profondeur 12 (F1 `0,8636`). Les expériences et le commit de référence sont restés dans le clone de validation. [Sorties des expériences et tableau DVC au format CSV](tp04-experiences-dvc.txt)

| Expérience | Arbres | Profondeur | F1 test |
|---|---:|---:|---:|
| `bluer-suds` | 300 | 8 | 0,8594 |
| `dowie-prof` | 300 | 16 | 0,8626 |
| `oaten-ford` | 600 | 20 | 0,8593 |

La profondeur 16 donne le meilleur F1 des trois essais, avec un écart de 0,0010 sous la référence. Doubler le nombre d’arbres et passer à une profondeur de 20 n’améliore pas le F1 sur ce test.

## Réponses aux questions

1. Supprimer le fichier du répertoire de travail crée un nouvel état Git sans ce fichier. Les anciens commits référencent toujours son objet. Il reste donc dans `.git` et se transmet lors d’un clone qui conserve cet historique.
2. Le fichier `.dvc` indique le chemin, la taille et l’empreinte du fichier de données. Les octets se trouvent dans le cache DVC, et dans le stockage distant après `dvc push`. Ici, le stockage configuré est le répertoire local partagé `C:\dvcstore`.
3. `git checkout v1` restaure les scripts et le pointeur suivis par Git. Sans `dvc checkout`, le CSV ignoré par Git peut rester celui d’une autre version. On risque d’entraîner le code v1 sur les données v2 et d’attribuer le résultat à la mauvaise version.
4. `max_depth` est une dépendance de l’étape `entrainer`. Les dépendances déclarées de `preparer` restent identiques. DVC réutilise ses fichiers de sortie, relance l’entraînement et réévalue le modèle produit.
5. DVC suit les versions des données et des sorties, et rejoue les étapes selon leurs dépendances. MLflow journalise les paramètres, métriques et artefacts de chaque essai, puis permet de gérer les versions et alias de modèles. L’empreinte DVC journalisée dans MLflow rattache un résultat au jeu de données précis.
