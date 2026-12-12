# DOSSIER-ACCADEMIQUE-M2

Projets réalisés par **Patrice Kolié** en Master 2 Économétrie et Statistique, parcours
Économétrie Appliquée (ECAP), IAE Nantes.

## En bref

- **3 dossiers**, un par projet, tous réalisés en groupe (co-auteurs indiqués ci-dessous).
- **Trois domaines** : apprentissage statistique, économie géographique et urbaine,
  risque de crédit.
- **Chaque dossier a son propre `README.md`** : question, résultats, données, méthode,
  contenu du dossier et façon de reproduire l'analyse.
- Langages et logiciels : R, Python, QGIS, Quarto.

Ces projets sont aussi présentés, avec leurs graphiques, sur le portfolio :
https://portfolio-patrice-k.onrender.com

## Projets

| Dossier | Projet | Co-auteurs |
|---|---|---|
| [`Remboursements anticipés`](Remboursements%20anticip%C3%A9s) | Remboursements anticipés et risque de crédit sur 812 490 prêts immobiliers américains (Freddie Mac) : courbe en S du remboursement anticipé, modèle de risque de crédit, modèle composite (AUC de test 0,600) et ECL IFRS 9 avec et sans remboursements anticipés | Céline Thiombiano, Ainara Martínez Pérez, Elisée Dagbo, Sarah Biza |
| [`Economie géographique et urbaine`](Economie%20g%C3%A9ographique%20et%20urbaine) | Carte scolaire et prix immobiliers à Nantes : 20 601 ventes DVF reliées aux périmètres scolaires et à l'IPS des écoles, prix hédoniques avec effets fixes de frontière (+2,6 % au m² par écart-type d'IPS) | Samuel Le Nenes, Néné Gallé |
| [`Regression penalisée`](Regression%20penalis%C3%A9e) | Production industrielle du Royaume-Uni : Ridge, Lasso, Elastic Net, Adaptive Lasso et SCAD sur 98 prédicteurs ; l'Adaptive Lasso garde 2 variables et prédit le mieux | Diane Anato |

## Structure type d'un dossier

1. **Rapport final (PDF ou Word)** : le rendu prêt à lire.
2. **Code source** (Quarto `.qmd`, notebooks Jupyter, scripts) : tout le traitement, de
   l'import des données aux tableaux, cartes et graphiques.
3. **Données** : les fichiers utilisés par le code, ou leur source quand ils sont trop lourds.
4. **`README.md`** : la fiche du projet.

## Outils et logiciels

R et Quarto sous RStudio (fixest, sf, glmnet, ncvreg, tidyverse), Python (pandas, NumPy,
SciPy, statsmodels, scikit-learn, Matplotlib, Jupyter), QGIS, PowerPoint.
