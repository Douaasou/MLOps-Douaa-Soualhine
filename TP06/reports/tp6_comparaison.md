# TP06 – Comparaison des modèles

| Critère | Forêt manuelle | H2O AutoML | FLAML AutoML |
|---|---|---|---|
| F1 test de référence | 0,8669 (registre TP03, v1) | 0,8623 | 0,8359 |
| Modèle retenu | Forêt aléatoire | Stacked Ensemble | LightGBM |
| Latence médiane HTTP | 52,5 ms | 315,9 ms | 29,8 ms |
| Taille locale | 22 210 061 octets pour le paquet v1 | 5 356 717 octets pour le paquet v2 | 46 251 octets pour le paquet v1 |
| Dépendances | Python et scikit-learn | Python, Java et serveur H2O | Python et LightGBM |
| Explicabilité | Importances et méthodes par permutation | Ensemble de modèles et méta-apprenant | Importance des variables et explication du modèle retenu |

Les latences correspondent à 50 requêtes de mesure par modèle. Le détail des contrôles et les réponses figurent dans [compte-rendu.md](compte-rendu.md).
