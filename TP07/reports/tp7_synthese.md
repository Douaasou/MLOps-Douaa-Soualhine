# TP7 - Synthese comparative

| Critere | Prefect | Node-RED | Integration continue (CI) |
|---|---|---|---|
| Declenchement | Manuel, planification ou API | Bouton, minuterie ou evenement | Push, pull request ou lancement manuel |
| Qui peut modifier | Personne maitrisant Python | Personne ayant acces a l'editeur graphique | Personne ayant acces au fichier de configuration du depot |
| En cas d'echec | Etat Failed, journaux et reessais configures | Noeud Catch, alerte et journal selon le flux configure | Job en echec, journaux et notifications configurees |
| Versionnement | Code Python dans Git | Export JSON dans Git | Fichier YAML dans Git |
| Taches adaptees | Traitements Python recurrents et pipelines de donnees | Connexion de services et reactions aux evenements | Tests et validation du code a chaque modification |

Prefect execute et surveille des traitements recurrents ecrits en Python.
Node-RED branche ces traitements sur des evenements sans code.
Une chaine CI valide le code a chaque modification. Les trois sont complementaires.

## Réponses aux questions

1. Prefect orchestre les tâches Python d’un traitement, leurs dépendances et leurs reprises. Node-RED connecte des événements et des services via un flux visuel. La CI vérifie chaque changement du dépôt avec des contrôles reproductibles.
2. Une notification d’échec doit donner le nom et l’identifiant du run, l’heure, la tâche en cause et un lien vers ses journaux. Node-RED peut relayer l’événement à l’équipe ou consigner un incident.
3. Une indisponibilité transitoire peut disparaître au prochain essai du pipeline. Un F1 sous le seuil reste un refus pour les mêmes données et le même modèle. Réessayer la validation masque la cause sans la corriger.
4. Des déclenchements non contrôlés peuvent saturer les ressources, lancer des essais simultanés et encombrer le registre. Il faut restreindre l’accès au déclencheur et enregistrer les lancements. Une limite de concurrence empêche plusieurs entraînements de se superposer.
5. Un `otherwise` peut confondre une réponse anormale, vide ou inattendue avec un résultat normal. Le flux doit tester explicitement les sorties attendues et signaler les cas inconnus ou les erreurs de transport.
6. L’interface facilite la lecture et les changements rapides, mais les modifications locales et les dépendances sont moins visibles. L’export JSON permet la revue et le versionnement. Il faut aussi maîtriser les versions de nœuds, la configuration et les références externes.
7. Une nouvelle version du CSV peut déclencher le workflow. Un changement de l’empreinte du pointeur DVC peut être détecté après un commit, puis validé avant de lancer le réentraînement.

## Validation du 19 décembre 2026

Le run `versatile-phoenix` a terminé avec un F1 de 0,8636 et a exécuté la notification. Le run `dashing-swallow`, à profondeur 2, a été arrêté par la règle de qualité à 0,2013, sous le seuil de 0,82. Son code de sortie vaut 1. Les deux essais ont utilisé un clone isolé et la profondeur 12 a été restaurée après le refus. Le déploiement `hebdomadaire` a été configuré le lundi à 6 h, fuseau Africa/Casablanca, et le worker `pool-tp` a démarré.

![Planification du déploiement Prefect](tp07-prefect-planification.jpg)

![Exécutions Prefect terminée et refusée](tp07-prefect-executions.jpg)

[Trace de validation Prefect](tp07-validation-prefect.txt)

La copie Node-RED a démarré. Le journal de débogage a affiché la transaction suspecte pendant que le service répondait sur 8101. Les trois captures du canevas ont depuis été ajoutées ci-dessous.

Le 20 décembre, le déclencheur manuel Node-RED appelé par son interface HTTP a répondu 200. Prefect a créé le run `mysterious-scallop` (`d1a4adc9-b4ff-4030-82f5-3f82a286e8aa`). Le worker l’a exécuté jusqu’à l’état `Completed`, avec un F1 de 0,8636 et notification. Le service sur 8101 a répondu `{"predictions":[1]}`. Le planificateur périodique a signalé `sqlalchemy.exc.InvalidRequestError` pendant la création des runs planifiés. La configuration du calendrier est enregistrée, mais son exécution automatique reste à vérifier.

![Exécution Prefect déclenchée par Node-RED et terminée par le worker](tp07-prefect-declenchement.jpg)

## Contrôle du 21 décembre

Node-RED a consigné à 20:00:47 et 20:00:57 UTC deux alertes réelles lors de l’indisponibilité du service 8101. Le panneau de débogage a également affiché l’alerte. L’invite de notifications et de télémétrie couvre toujours le canevas. Les captures restent en attente d’un choix de l’utilisatrice.

Le contrôle en lecture seule de la base Prefect isolée retrouve trois exécutions, toutes manuelles : deux terminées et une en échec. Aucune ligne avec auto_scheduled actif ne permet de valider le lancement planifié.

Le planificateur Prefect a été exécuté une fois sur une copie de sa base, sans worker. La création des exécutions planifiées échoue dans l’insertion groupée avec Prefect 3.9.0 et SQLAlchemy 2.1.3 : `InvalidRequestError: Can't evaluate bulk DML statement; please supply a bulk_dml decorated function`. Aucune exécution automatique n’est validée. La copie et le test n’ont modifié ni le déploiement existant ni les modèles.

### Essai ciblé du planificateur

Sur une nouvelle copie SQLite, un essai avec insertion Core limitée aux lots de la table flow_run a créé trois exécutions marquées à la fois SCHEDULED et auto_scheduled : 28 décembre 2026, 4 janvier 2027 et 11 janvier 2027 à 06 h. Le dépannage était appliqué uniquement au processus de test. L’installation Prefect et le déploiement d’origine ont été conservés. Aucun worker n’a été démarré pour cet essai, donc la création des exécutions planifiées est démontrée et leur exécution effective reste à vérifier.


## Captures Node-RED et exécution planifiée

![Flux de déclenchement Prefect](tp07-nodered-declencheur.jpg)

Le bouton et l’enchaînement des nœuds sont visibles. La preuve du déclenchement réussi reste celle du run mysterious-scallop déjà contrôlé et de sa capture Prefect ci-dessus. L’onglet vide Flux 1 visible dans l’éditeur est un brouillon non déployé.

![Surveillance avec le modèle FLAML disponible](tp07-nodered-service.jpg)

Le panneau de débogage affiche « Transaction suspecte : 8500 MAD la nuit » après démarrage de l’artefact FLAML existant sur 8101.

![Surveillance en cas d’indisponibilité de FLAML](tp07-nodered-panne.jpg)

Lorsque le service sur 8101 est indisponible, le nœud alerte service affiche le message et l’incident est journalisé.

Le run brown-walrus (01a29a4d-b3b3-7108-881b-9873d54896fe), marqué auto_scheduled, était prévu le 21 décembre à 20 h 32 dans une copie du déploiement. Le worker validation-tp07 l’a soumis à 20 h 32 min 05 s. DVC a confirmé que les trois étapes étaient à jour. Prefect a validé le F1 de 0,8636 et a émis la notification à 20 h 32 min 39 s. Le run a terminé à 20 h 32 min 40 s dans l’état Completed.

La cadence d’une minute et l’ajustement SQLAlchemy n’ont concerné que la copie d’essai. Le déploiement hebdomadaire d’origine utilise toujours le planificateur installé, dont l’insertion groupée échoue sans cet ajustement.

### Planificateur hebdomadaire d’origine

Le [lanceur Prefect du TP07](../src/prefect_scheduler_tp07.py) applique le correctif aux seules insertions groupées dans flow_run. Sur la base d’origine, il a créé trois exécutions SCHEDULED les 28 décembre, 4 janvier et 11 janvier à 6 h, heure Africa/Casablanca. Le calendrier hebdomadaire et le déploiement sont inchangés. Le test précédent a déjà vérifié la prise en charge par le worker jusqu’à Completed.

Pour relancer le TP07, utiliser le même PREFECT_HOME et la même base SQLite dans les deux terminaux. Sur le serveur Prefect habituel, définir PREFECT_SERVER_SERVICES_SCHEDULER_ENABLED=false pour désactiver uniquement le planificateur intégré. Dans le terminal dédié au planificateur corrigé, depuis la racine du projet :

```powershell
$env:PREFECT_HOME = '.prefect-tp07'
$env:PREFECT_API_DATABASE_CONNECTION_URL = 'sqlite+aiosqlite:///' + ($env:PREFECT_HOME.Replace('\','/')) + '/prefect.db'
.\.venv\Scripts\python.exe -B src/prefect_scheduler_tp07.py
```

Le worker existant conserve le pool pool-tp.
