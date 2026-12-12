# Carte scolaire et prix immobiliers à Nantes

Projet du cours d'**économie géographique et urbaine appliquée** (Master 2 ECAP,
IAE Nantes, Gabrielle Gambuli), réalisé par **Samuel Le Nenes, Néné Gallé L et Patrice**.

> **Question.** À caractéristiques égales, un logement rattaché à une école
> élémentaire publique dont l'indice de position sociale (IPS) est élevé se
> vend-il plus cher au m² ? Autrement dit, l'école de secteur se
> *capitalise*-t-elle dans le prix des logements ?

## Résultat principal

Entre voisins situés de part et d'autre d'une même frontière de secteur
scolaire, un logement dont l'école de secteur a un IPS plus élevé d'un
écart-type (22,9 points) se vend environ **2,6 % plus cher au m²**
(IC à 95 % : 0,8 % à 4,3 % ; p = 0,006), soit **≈ 5 600 €** pour un
trois-pièces médian à 220 000 €.

Sans contrôle, l'écart est de **12,2 %** : l'essentiel de l'écart de prix entre
secteurs vient donc du quartier (centralité, richesse, quartiers prioritaires),
et une petite partie seulement de l'école. La prime se concentre sur les
logements familiaux (3 pièces et plus : +5,0 % ; maisons : +3,9 %) et a diminué
entre 2021 et 2025. Elle est du même ordre que dans la littérature (1,4 % à 3 %
par écart-type) et se lit comme une association conditionnelle solide, dont
l'interprétation causale reste prudente.

| Modèle | Ce qu'on ajoute | Échantillon | Effet d'un écart-type d'IPS (IC 95 %) |
|---|---|---|---|
| M1 | effet fixe de trimestre seul | ville (20 600) | +12,2 % (8,3 ; 16,2) |
| M2 | caractéristiques du logement | ville | +13,9 % (10,3 ; 17,7) |
| M3 | accès (tram, centre, école privée), QPV | ville | +6,1 % (3,5 ; 8,6) |
| M4 | revenu du voisinage (Filosofi) | ville | +3,8 % (2,0 ; 5,6) |
| M5 | effets fixes d'IRIS | ville | +2,9 % (1,3 ; 4,5) |
| M6 | effets fixes de frontière, sans revenu | bande 200 m (15 150) | +2,6 % (1,0 ; 4,3) |
| **M7 (principal)** | **effets fixes de frontière, tous contrôles** | **bande 200 m** | **+2,6 % (0,8 ; 4,3)** |

## Données

Dix bases publiques, téléchargées entre le 24 septembre et le 11 octobre 2026
(16 fichiers bruts dans [`code/raw_data/`](code/raw_data)) :

| Base | Producteur | Usage |
|---|---|---|
| DVF géolocalisées 2021-2025 | DGFiP, Etalab | prix, surface, pièces, type, position de la vente |
| Périmètres scolaires 2020 et 2026 | Ville de Nantes | école de secteur, frontières, affectation stable |
| Annuaire de l'éducation | Éducation nationale | code UAI, position, public/privé, REP |
| IPS des écoles, rentrées 2016 à 2024 | DEPP | IPS 2020 (variable d'intérêt), IPS 2016 (comparaison) |
| Filosofi, carreaux de 200 m | Insee | niveau de vie, logements sociaux, âge du bâti |
| Contours IRIS | IGN, Insee | effets fixes de quartier (M5) |
| Communes, quartiers de Nantes | Nantes Métropole | fonds de carte, description |
| Réseau Naolib (GTFS) | Semitan | distance au tram/busway et au centre (arrêt Commerce) |
| PLUm, annexes | Nantes Métropole | quartiers prioritaires (QPV) |

**Échantillon.** Ventes de logements anciens dans la commune de Nantes (seule
commune qui publie ses périmètres scolaires). Des 78 933 lignes DVF brutes, on
garde les ventes simples d'un seul logement, au prix au m² entre les centiles 1
et 99, rattachées à une école dotée d'un IPS en 2020 et dont l'affectation est
identique en 2020 et 2026 : **20 601 ventes** pour la ville, dont **15 152** à
moins de 200 m d'une frontière de secteur.

Le détail de chaque source, des liens, des traitements et le dictionnaire des
variables se trouvent dans `origine_donnees_construction_base.docx`.

## Méthode

Modèle de prix hédonique estimé par MCO (`fixest::feols`), avec erreurs
standard groupées par périmètre scolaire :

```
ln(prix/m²)_it = β·IPS_s(i) + L_i'γ + A_i'λ + V_i'θ + μ_f(i) + τ_t + ε_it
```

- `IPS_s(i)` : IPS 2020 de l'école de secteur, centré-réduit (1 unité = 22,9
  points). Il est mesuré sur les CM2 de 2015 à 2019, donc avant la première
  vente, ce qui limite le risque de causalité inverse.
- `L`, `A`, `V` : caractéristiques du logement, accès et lieu, revenu et parc du voisinage.
- `μ_f(i)` : effet fixe de la frontière la plus proche (166 frontières), à la
  manière de Black (1999) ; `τ_t` : effet fixe de trimestre.

**Robustesse.** Tests d'équilibre aux frontières, indice de Moran (0,171) et
modèle à erreurs spatiales (β = 0,027), M7 refait avec l'IPS 2016 (β = 0,026),
placebo sur les locaux d'activité (non significatif), largeur de bande et autres
mesures de l'IPS. Le résultat tient, sauf dans les bandes très étroites.

**Prolongement non mené.** Une analyse en différences de différences sur le
redécoupage de la carte scolaire, en attente de la publication de l'IPS des
nouvelles écoles.

## Contenu du dossier

| Fichier ou dossier | Contenu |
|---|---|
| `rapport_carte_scolaire.docx` | Dossier rédigé (rapport final) |
| `synthese_projet_carte_scolaire_nantes.docx` | Synthèse complète du projet, notions expliquées pas à pas |
| `origine_donnees_construction_base.docx` | Origine des données, construction de la base, dictionnaire des variables |
| `code/projet_carte_scolaire_nantes.qmd` | Code unique (R, Quarto) : nettoyage, variables spatiales, modèles, tableaux, cartes et graphiques |
| `code/projet_carte_scolaire_nantes.pdf` | Rendu PDF du code avec toutes ses sorties |
| `code/raw_data/` | Les 16 fichiers sources tels que téléchargés |
| `code/outputs/figures/` | Cartes et graphiques en PNG |
| `oral/carte_scolaire_nantes_presentation.pptx` | Diaporama de soutenance |
| `oral/texte_oral_carte_scolaire_14min.docx` | Texte de l'oral |
| `oral/fiche_questions_reponses_oral.docx` | Questions possibles du jury et réponses |

## Reproduire les résultats

1. Installer R et Quarto (une distribution LaTeX est nécessaire pour le rendu PDF).
2. Ouvrir `code/projet_carte_scolaire_nantes.qmd`. Le dossier `raw_data` doit se
   trouver à côté du fichier `.qmd` ; sinon, modifier `dir_raw` dans la partie
   « Paramètres ».
3. Lancer le rendu : `quarto render code/projet_carte_scolaire_nantes.qmd`.
   Le premier chunk installe automatiquement les packages manquants (`sf`,
   `dplyr`, `fixest`, `spdep`, `spatialreg`, `ggplot2`, `kableExtra`, etc.).

Chaque tableau, carte et graphique du rapport est produit par le code sous le même numéro.

## Références principales

Black (1999), *QJE* ; Rosen (1974), *JPE* ; Roback (1982), *JPE* ;
Tiebout (1956), *JPE* ; Fack et Grenet (2010), *Journal of Public Economics* ;
Gibbons, Machin et Silva (2013), *Journal of Urban Economics* ;
Liotta, Viguié et Lepetit (2022), *RSUE*.
