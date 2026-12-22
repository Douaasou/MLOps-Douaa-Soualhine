# Compte rendu — TP8 « Appliquer des techniques XAI »

**Douaa Soualhine — Groupe 4**  
**Date : 4 novembre 2026**

## Objectif et protocole

Le TP applique des explications locales et globales au modèle de détection de fraude des TP précédents. Le modèle de référence est une forêt aléatoire de 300 arbres, profondeur maximale 12. Le découpage utilise `test_size=0.25` et `random_state=42`. Le cas étudié est celui de Mme Benali : 1 800 MAD, 30 mois d'ancienneté, quatre transactions sur 24 h et paiement de nuit.

## 1. Importance globale

Le modèle observe P(fraude) = **0,6738** pour le dossier. Les importances observées sont : montant (MDI 0,480 ; permutation 0,591), ancienneté (0,236 ; 0,263), fréquence (0,191 ; 0,265) et nuit (0,093 ; 0,193). Le montant domine ; la permutation révèle que la variable binaire `nuit` affecte davantage le F1 que ne le laisse penser son MDI.

## 2. PDP et ICE

Le PDP du montant varie de 0,004 à 0,447 et celui de l'ancienneté de 0,033 à 0,239. Les ICE montrent l'hétérogénéité individuelle autour de la tendance moyenne.

![PDP et ICE](pdp_ice.png)

## 3. SHAP local

La valeur de base vaut 0,1153. Les contributions sont : nuit +0,2977, montant +0,1666, ancienneté +0,0863 et fréquence +0,0078. Le contrôle d'efficacité est satisfait : 0,1153 + somme des contributions = **0,6738**, exactement la prédiction.

Phrase destinée à la cliente : « Votre paiement a été signalé principalement parce qu'il a été effectué de nuit et que son montant est élevé. »

![Explication SHAP locale](shap_benali.png)

## 4. SHAP global

Les moyennes absolues sont : montant 0,1155, ancienneté 0,0578, nuit 0,0572 et fréquence 0,0555.

![SHAP global](shap_global.png)

![Dépendance du montant](shap_montant.png)

## 5. LIME

Le montant et la nuit sont stables. L'ancienneté change de signe avec 500 voisins et la fréquence avec 2 000. Le détail complet est conservé dans `reports/tp8/lime_stabilite.csv`. Seuls les facteurs robustes aux graines et au voisinage doivent être communiqués.

## 6. Contrefactuels

Le même paiement de jour réduit P de 0,674 à 0,035. Un montant inférieur ou égal à 690 MAD donne P = 0,433. Une ancienneté d'au moins 64 mois donne P = 0,225, mais ce levier n'est ni immédiat ni réellement actionnable.

## 7. Fuite de données

Le modèle avec `statut_enquete` atteint F1 = 0,9323. L'importance 0,754 de cette colonne, connue seulement après la décision, dénonce la fuite. Le modèle et les données ont été enregistrés séparément ; l'artefact normal n'a pas été remplacé.

## 8. Modèles lisibles

La logistique brute atteint 0,7407 ; avec `log(montant)`, elle atteint 0,8593, presque la forêt à 0,8636. L'arbre de profondeur 3 atteint 0,5737 et classe Mme Benali dans la feuille 4 avec P = 0,146 dans les données présentes. Ses trois règles de fraude sont les branches terminales de la moitié `montant > 1 957,4` : de jour avec ancienneté ≤ 69,5 ; de nuit avec ancienneté ≤ 64 ; de nuit avec ancienneté > 64.

## 9. EBM, monotonie et substitut

L'EBM atteint F1 = 0,8538 et P = 0,928 pour Mme Benali. Contributions en log-cote : montant +4,13, ancienneté +1,74, fréquence +0,04, nuit +4,36 et constante −7,71. Le boosting sans contrainte vaut 0,8390, contre 0,8527 avec monotonie. Le substitut de profondeur 3 a 92,1 % d'accord global mais seulement 56,9 % sur les fraudes de la forêt : la classe majoritaire gonfle l'accord global.

![Contrainte de monotonie](monotonie.png)

## 10. Équité

Le groupe A a 1,08 % de fausses alertes, contre 2,13 % pour B ; l'écart est 1,05 point. Les rappels sont proches (84,62 % et 85,51 %). L'ancienneté crée une association indirecte puisque B contient davantage de clients récents.

## 11. Fiche modèle et MLflow

La fiche modèle documente usages, performances, explicabilité, équité, alternatives et limites. L'exécution MLflow `xai-foret-v1` a journalisé les cinq figures, F1 = 0,8636, l'écart de fausses alertes et la fiche.

## 12. Orange

La partie Orange a été réalisée et versionnée dans `workflows/explication-tp8.ows` au commit `cd34b8b`. Pour Mme Benali, Explain Prediction affiche **P = 0,78** et une valeur de base de **0,11**. Les contributions visibles sont : montant **+0,25**, `nuit=1` **+0,16**, `nuit=0` **+0,13** et ancienneté **+0,11**. La contribution de `freq_24h` n'étant pas visible sur la capture, aucune valeur ne lui est attribuée.

![Explain Prediction, classe 1](<../workflows/Capture d'écran 2026-11-04 161325.png>)

![Feature Importance, cinq permutations et AUC](<../workflows/Capture d'écran 2026-11-04 160836.png>)

![Explain Model, classe 1](<../workflows/Capture d'écran 2026-11-04 160655.png>)

![ICE du montant, classe 1, centré avec la moyenne](<../workflows/Capture d'écran 2026-11-04 160752.png>)

Feature Importance est calculé avec l'AUC et cinq permutations. Le classement observé est **montant > nuit > freq_24h > anciennete**. Explain Model utilise la classe cible 1. ICE représente le montant pour la classe cible 1, avec les options **Centered** et **Show mean** cochées.

La différence avec la forêt Python est attendue : Orange entraîne un autre modèle et transforme `nuit` en modalités. Les deux contributions visibles de nuit totalisent +0,29, mais elles restent présentées séparément afin de respecter l'affichage réel.

## 13. H2O

H2O 3.46.0.12 et Java 17 démarrent correctement. AutoML signale réellement `XGBoost is not available; skipping it`. Comme le TP interdit un remplacement silencieux, le script s'arrête explicitement. L'image `h2o_shap.png` n'existe donc pas.

## 14. Prefect

Le modèle normal réussit : montant 0,586 en tête, part 44 %. Le modèle avec fuite échoue comme attendu sur `variables non autorisees : ['statut_enquete']`. Le contrôle est placé après la validation F1 et avant la notification dans `flow_mlops.py`.

## 15. Synthèse et réponses

Le tableau comparatif et les neuf réponses détaillées sont dans [tp8_synthese.md](../Questions-Reponses.pdf). Les résultats montrent qu'une explication doit être rattachée au modèle exact, à la classe, au jeu de fond et à l'échelle utilisés.

## Écarts et preuves manquantes

Les points globaux du PDF sont reproduits, mais les résultats locaux Python diffèrent : P = 0,6738 au lieu de 0,8899 et seuils de montant plus élevés. L'artefact et les données ont été conservés tels quels. Les quatre vues Orange existantes ont été vérifiées et sont jointes à la section 12. La capture du canevas complet est jointe ci-dessous. Le graphique H2O XGBoost reste à produire dans un environnement où cet algorithme est disponible.


![Canevas complet du workflow Orange TP08](tp08-orange-canevas.jpg)
