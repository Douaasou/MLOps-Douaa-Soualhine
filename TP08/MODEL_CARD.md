# Fiche modèle — detection-fraude (forêt du TP3)

## Usage prévu
Signaler une transaction pour vérification humaine. Le client reçoit une raison et un contrefactuel.

## Usages exclus
Blocage définitif sans revue humaine (loi 09-08, art. 11). Octroi de crédit.

## Données
`transactions.csv`, 5 000 lignes, 11,4 % de fraudes, version DVC du TP4.

## Performances (test, 1 250 transactions)
F1 0,8636 — précision 0,8769 — rappel 0,8507.

## Explicabilité
SHAP (TreeExplainer) par décision ; graphiques globaux journalisés dans MLflow. Variables les plus influentes : montant, puis ancienneté, nuit et fréquence sur 24 h.

## Équité (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiée : ancienneté.

## Alternatives interprétables mesurées
Logistique + log(montant) : F1 0,8593. EBM : F1 0,8538.

## Limites connues
Le jeu est synthétique et le groupe sensible est fictif. L'ancienneté agit comme proxy de groupe. Les explications LIME sont instables pour les faibles contributions. PDP/ICE supposent des interventions plausibles et peuvent masquer des interactions. Le modèle doit rester une aide à la revue humaine, être surveillé pour les dérives et être réévalué sur des données réelles représentatives. Les variables disponibles après la décision sont interdites.

## Revue
Auteure : Douaa Soualhine — Groupe 4. Revue prévue dans 6 mois.
