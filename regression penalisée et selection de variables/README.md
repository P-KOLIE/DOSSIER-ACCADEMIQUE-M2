# Régression pénalisée : production industrielle du Royaume-Uni

Projet d'**apprentissage statistique** (Master 2 ECAP, IAE Nantes), réalisé par
**Diane Anato et Patrice Kolié**.

> **Question.** Parmi 98 indicateurs macroéconomiques britanniques, lesquels suffisent à
> expliquer l'indice de production industrielle, et quelle méthode de régularisation
> prédit le mieux ?

## Résultats principaux

- **Le modèle le plus parcimonieux est aussi le plus précis.** L'Adaptive Lasso initialisé
  par le Lasso obtient la plus faible erreur de validation croisée (**MSE 0,476**) en ne
  gardant que **2 variables sur 98** : les deux mesures de production des services
  (`IOS` et `IOS_45`).
- **Garder toutes les variables ne paie pas.** Le Ridge, qui conserve les 98 prédicteurs,
  fait moins bien (0,552) que toutes les méthodes qui sélectionnent des variables, sauf SCAD.
- **L'information utile est concentrée.** Les prédicteurs forment de grands blocs très
  corrélés : quelques séries proches de la production industrielle portent l'essentiel du signal.

| Méthode | MSE (CV 10 plis, λ1se) | Variables gardées |
|---|---|---|
| Ridge | 0,552 | 98 |
| Lasso | 0,522 | 6 |
| Elastic Net (α = 0,5) | 0,537 | 10 |
| Elastic Net (α optimisé) | 0,509 | 8 |
| Adaptive Lasso (poids Ridge) | 0,497 | 2 |
| **Adaptive Lasso (poids Lasso)** | **0,476** | **2** |
| SCAD | 0,566 | 1 |

## Données

| Base | Source | Contenu |
|---|---|---|
| `balanced_uk_md.csv` | Goulet Coulombe et al. (2021), base mensuelle équilibrée du Royaume-Uni | 336 mois (1998-2025), cible `IOP_PROD` et 98 prédicteurs : production, emploi, prix, taux, monnaie, commerce |

## Méthode

- **Préparation** : variables centrées-réduites, repérage des valeurs atypiques (notamment
  autour du Covid), analyse des corrélations entre prédicteurs.
- **Modèles** : Ridge, Lasso, Elastic Net (α = 0,5 puis α choisi sur une grille), Adaptive
  Lasso (poids issus du Ridge ou du Lasso) et SCAD, comparés aux moindres carrés ordinaires.
- **Choix de λ** : validation croisée à 10 plis, règle du λ à un écart-type (λ1se), qui
  favorise les modèles plus simples à erreur comparable.

**Limites.** Les prédicteurs sont mesurés le même mois que la cible : il s'agit
d'expliquer, pas de prévoir. La rupture du Covid pèse sur l'estimation.

## Contenu du dossier

| Fichier | Contenu |
|---|---|
| `reg_penalisée_DIANE_PATRICE.pdf` | Rapport final |
| `quarto_DIANE_PATRICE.qmd` | Code Quarto : import, préparation, estimation et comparaison des modèles |
| `balanced_uk_md.csv` | Base de données |

## Reproduire

Ouvrir `quarto_DIANE_PATRICE.qmd` dans RStudio avec `balanced_uk_md.csv` dans le même
dossier, puis le compiler (Render) : le document refait toutes les estimations et le PDF.

## Outils

R (glmnet, ncvreg pour SCAD, tidyverse, ggplot2), Quarto.
