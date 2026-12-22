# TP02 — Mettre en œuvre un pipeline MLOps simple

**Douaa Soualhine — Groupe 4**

## Schéma du pipeline obligatoire

```text
transactions.csv + params.yaml
          ↓
Préparer  →  train.csv et test.csv
          ↓
Entraîner →  model.pkl à partir de train.csv
          ↓
Évaluer   →  metrics.json et confusion.png à partir de test.csv
          ↓
Parent MLflow : paramètres, métriques, artefacts et décision
          ├─ F1 ≥ 0,82 → accepte → enregistrement dans fraude-tp2
          └─ F1 < 0,82 → refuse  → sortie non nulle
```

Chaque étape obligatoire dispose d’un run enfant. Le pipeline actuel conserve également l’étape de contrôle des données issue du défi déjà implémenté.

## Vérification du pipeline

Exécutions réalisées le 19 décembre 2026 dans une copie isolée de MLflow, avec le jeu généré au TP01 (3 750 exemples d’entraînement et 1 250 de test).

| Essai | F1 test | Résultat | Registre `fraude-tp2` |
|---|---:|---|---|
| `mlflow run . --env-manager local --experiment-name tp2-pipeline`, profondeur 12 | 0,8636 | `succeeded`, code 0 | Version 8 créée dans la copie de validation |
| `python pipeline.py`, profondeur 2 | 0,2013 | `FAILED`, tag `statut=refuse`, code 1 | Versions 1 à 8 avant et après le refus |

Le seuil est resté à 0,82 pendant les deux essais. La profondeur a été restaurée à 12 dans la copie après le refus.

![Run accepté historique avec ses trois étapes enfants](tp02-parent-mlflow.jpg)

![Refus reproduit à profondeur 2, avec son F1 et son tag MLflow](tp02-refus-mlflow.jpg)

## Réponses aux six questions

1. **Découpage.** La préparation fige les exemples d’entraînement et de test pour toutes les étapes. Un nouveau découpage pendant l’entraînement pourrait faire apprendre au modèle des exemples ensuite évalués et fausser la comparaison entre essais.
2. **Parent et enfants.** Le parent regroupe la configuration, les résultats et la décision finale. Les enfants permettent d’identifier quelle étape a échoué et de retrouver son état indépendamment des autres.
3. **Seuil F1.** Je partirais d’un modèle de référence et des coûts des fraudes manquées et des fausses alertes. Je fixerais un minimum mesurable avec l’équipe métier sur des données de validation représentatives, puis réserverais le jeu de test pour vérifier la décision finale.
4. **Paramètres non versionnés.** Deux runs peuvent produire des résultats différents et rester difficiles à reproduire. Les paramètres journalisés aident à expliquer l’écart, tandis que le fichier versionné rattache la configuration complète au code et au versionnement des données.
5. **Coût.** Pour une forêt et un gros volume de données déjà préparées, l’entraînement est probablement le plus coûteux, car il construit de nombreux arbres. Il faut mesurer chaque étape, conserver les données préparées et limiter les réentraînements inutiles. Une préparation comportant de lourdes jointures pourrait dominer le coût dans un autre projet.
6. **Stratification.** Les scores `0,8636` et `0,7849` du sujet proviennent de deux découpages. Le contenu des ensembles d’apprentissage et de test change, et le F1 mesure le compromis précision-rappel sur les exemples de test obtenus. Une comparaison sur un même test ou sur plusieurs plis identiques est nécessaire pour conclure sur la qualité relative des modèles.
