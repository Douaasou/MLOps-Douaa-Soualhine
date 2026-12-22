# TP05 — Comparaison AutoML et low-code

| Approche | F1 classe 1 | Temps humain | Temps machine | Coût logiciel | Explicabilité | Export |
|---|---:|---|---|---|---|---|
| Forêt manuelle (TP03) | 0,8669 | Non chronométré | Non relevé ici | 0 MAD | Paramètres et importances disponibles | MLflow |
| FLAML, budget 60 s | 0,8636 | Non chronométré | 60,1 s | 0 MAD | Historique des essais et configuration retenue | Trace MLflow |
| Orange, Gradient Boosting | 0,8370 | Non chronométré | Non chronométré | 0 MAD | Matrice de confusion et comparaison des apprenants | `.pkcls` récupéré |
| KNIME, meilleur des trois modèles | À relever dans les Scorers | Non chronométré | Non chronométré | 0 MAD | Statistiques par classe et matrice par modèle | `tp5-fraude.knwf` |
| KNIME, composant AutoML | À relever dans la vue AutoML | Non chronométré | Non chronométré | 0 MAD | Classement des candidats et métrique de sélection | Workflow de déploiement à vérifier |

Les runs FLAML conservés donnent 0,8359 à 10 s, 0,8636 à 60 s et 0,8308 à 120 s. Prolonger une recherche ne garantit pas un meilleur F1 sur un test externe. Les protocoles de séparation diffèrent entre outils, ce qui limite l’interprétation des petits écarts.

Orange a évalué les cinq modèles sur les 1 250 lignes de test, après apprentissage sur 3 750 lignes distinctes. Le Gradient Boosting donne un F1 de 0,8370, une précision de 0,8828 et un rappel de 0,7958. Le kNN normalisé affiche un F1 de 0,780.

![Orange Test and Score après amélioration](tp05-orange-apres.png)

Sur le même test séparé, le kNN passe de **0,4914** de F1 sans normalisation à **0,7798** avec normalisation. Sans normalisation, l’exactitude vaut **0,9056** et le rappel de la classe 1 **0,4014**. La liaison de prétraitement a été remise après la mesure.

![Orange Test and Score avant normalisation du kNN](tp05-orange-avant.jpg)

La matrice du Gradient Boosting confirme les 1 250 observations du test. Elle compte 1 093 transactions normales correctement classées, 15 fausses alertes, 29 fraudes manquées et 113 fraudes détectées.

![Workflow Orange avec les sorties distinctes d’apprentissage et de test](tp05-orange-workflow.jpg)

![Matrice de confusion du Gradient Boosting sur le test](tp05-orange-confusion.jpg)


## Questions du compte rendu

1. L’exactitude est dominée par les transactions normales, majoritaires. Le F1 de la classe fraude combine précision et rappel. La normalisation empêche le montant, mesuré sur une échelle plus grande, de dominer la distance du kNN.
2. Une graine fixe aide à reproduire les résultats et à attribuer un écart à un changement de configuration. KNIME propose `Use static random seed`, scikit-learn utilise `random_state` et FLAML permet de fixer `seed` lors de l’apprentissage.
3. Une fraude manquée peut entraîner une perte directe, tandis qu’une fausse alerte coûte du temps et gêne le client. Le coût exact dépend du montant et du processus métier. Abaisser le seuil de décision augmente généralement le rappel, au prix de davantage de fausses alertes.
4. `Number to String` fait reconnaître `fraude` comme cible catégorielle par les classifieurs KNIME. Dans Orange, il faut lui donner le type `categorical` et le rôle `target`. Une cible laissée numérique peut être indisponible pour la classification ou interprétée comme une variable de régression.
5. FLAML explore des configurations dans le budget donné et conserve les essais dans un journal. Le composant KNIME intègre le prétraitement, la comparaison et le choix d’un candidat dans le workflow. Dans les deux cas, l’utilisateur choisit la cible, la métrique et le protocole, puis vérifie les résultats sur un jeu approprié.
6. Je versionnerais les workflows avec leurs paramètres et les références des données. Le modèle binaire peut être suivi par DVC avec un pointeur dans Git. Pour utiliser le résultat en production, Orange nécessite l’intégration du modèle dans un service, et KNIME Analytics Platform nécessite un environnement de déploiement pour exposer le workflow comme service.
7. Le low-code reste utile pour construire et expliquer rapidement un protocole, notamment avec un public métier. Une chaîne codée convient au contrôle fin et à l’intégration automatisée. Le choix dépend aussi de la traçabilité, du déploiement et de la maintenabilité.
