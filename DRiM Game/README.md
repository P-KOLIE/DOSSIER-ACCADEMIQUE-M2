# DRiM Game 2026 · Remboursements anticipés et risque de crédit

Projet réalisé en équipe avec Céline Thiombiano, Ainara Martínez Pérez, Elisée Dagbo et Sarah Biza, dans le cadre du **DRiM Game 2026** (Master 2 ECAP, IAE Nantes),
sur un portefeuille de **812 490 prêts immobiliers américains à taux fixe** (données Freddie Mac).

> **Question.** Comment modéliser le remboursement anticipé des prêts immobiliers à partir des
> conditions de taux et du profil des emprunteurs, et quel est son effet sur les pertes attendues
> (ECL) au sens d'IFRS 9 ?

## Résultats principaux

- **Courbe en S.** Le taux de remboursement anticipé à 12 mois passe d'environ 7 % quand le spread
  (coupon − taux de marché) vaut −1,8 point à environ 17 % vers +1,6 point. Cette relation est
  stable entre 2011-2019 et 2022-2025.
- **Les taux seuls donnent le niveau, le profil de crédit seul ne suffit pas.** Le modèle de taux
  (S3) prédit 8,1 % de remboursements en test pour 7,5 % observés, mais classe faiblement les prêts
  (AUC 0,554). Le modèle de crédit seul (R2) classe bien les prêts quand les taux baissent, mais son
  classement s'inverse après 2022 (AUC de test 0,503).
- **Le modèle composite corrige cette inversion.** En combinant spread, variables de crédit et
  interactions (C3), l'AIC baisse de 9 567 points et l'AUC atteint 0,630 en validation et
  **0,600 en test**, sans aucune date où le classement s'inverse. Les gros prêts réagissent plus au
  spread, les emprunteurs à LTV > 90 % ou à FICO < 680 y réagissent moins.
- **La segmentation n'apporte rien de plus.** Estimer le modèle séparément par classe de FICO ou de
  LTV donne une AUC de validation de 0,617 et 0,619, contre 0,630 pour le modèle unique avec interactions.
- **Effet sur l'ECL.** Sur l'encours de mars 2026, l'ECL à maturité vaut **0,46 % de l'encours**
  avec remboursements anticipés (scénarios de taux pondérés), contre **0,80 %** sans : le
  remboursement anticipé raccourcit la durée de vie attendue (10,9 ans au lieu de 22,1) et réduit
  les pertes projetées. L'ECL à 12 mois vaut 0,05 % de l'encours.

| Modèle | Variables | AUC validation | AUC test |
|---|---|---|---|
| C0 · crédit seul (R2) | Âge, maturité, montant, LTV, FICO, DTI | 0,608 | 0,503 |
| C1 · taux seul (S3) | Spread courant (spline), historique d'incitation | 0,565 | 0,554 |
| C2-S3 | Crédit + bloc de taux | 0,620 | |
| **C3 · composite retenu** | **C2 + interactions spread × montant, LTV > 90 %, FICO < 680** | **0,630** | **0,600** |

## Organisation du projet

| Fichier | Contenu |
|---|---|
| `prep_donnees.ipynb` | Partie 0 · Préparation : nettoyage, taux de marché PMMS, grille de tarification, cohortes |
| `Partie_1.ipynb` | Partie 1 · Portefeuille et remboursements anticipés : profil par vintage, incidence cumulée (Aalen-Johansen), base de modélisation à 12 mois |
| `Partie_2.ipynb` | Partie 2 · Modèle économétrique de taux : courbe de référence, spreads par prêt et par vintage, courbe en S, logits S1 à S5 |
| `Partie_3.ipynb` | Partie 3 · Modèle de risque de crédit : logit, scoring (WOE/IV) et clustering k-means |
| `Partie_4.ipynb` | Partie 4 · Modèle composite, segmentation, probabilité de défaut et simulation de l'ECL IFRS 9 |
| `preparer_lgd_mars2026.py` | Rapproche la LGD Freddie Mac des défauts du challenge à la date de coupure |
| `base_lgd_freddie_mars2026.csv` (+ `.audit.json`) | Base LGD rapprochée et journal des filtres |
| `base_modelisation_12m.zip` | Base de modélisation à 12 mois (prêt × date d'observation) |
| `pmms_monthly.csv` | Taux hypothécaire fixe à 30 ans (Freddie Mac PMMS, série FRED `MORTGAGE30US`), moyenne mensuelle |
| `Resultats_pour_les_diapos/` | Synthèse et sensibilités de l'ECL, graphique de l'ECL du portefeuille |

## Méthode

- **Découpage temporel** : apprentissage 2011-2019, validation 2020-2021 (taux historiquement bas),
  test 2022-2025 (taux élevés). Le modèle est estimé dans un environnement de taux et évalué dans deux autres.
- **Cible** : `ra12` = 1 si le prêt est remboursé par anticipation dans les 12 mois suivant la date
  d'observation ; `def12` pour le défaut.
- **Taux de référence** : PMMS 30 ans de Freddie Mac ; spread courant = coupon − PMMS du mois,
  spread à l'octroi = coupon − PMMS du trimestre d'octroi.
- **Modèles** : logits avec erreurs groupées par prêt, splines cubiques, scoring WOE/IV, k-means
  (4 groupes : investisseurs, refinancements courts, primo-accédants, prêts classiques à 30 ans).
- **ECL** : projection de l'encours de mars 2026 avec probabilité de défaut recalée, LGD calibrée sur
  les clôtures datées Freddie Mac, trois scénarios de taux (baisse, central, hausse) pondérés.

**Limites.** Le niveau exceptionnel des remboursements de 2020-2021 reste sous-estimé ; les impayés
et restructurations ne sont connus qu'à la sortie du prêt et ne peuvent pas être utilisés ; le
niveau d'ECL dépend de l'échantillon retenu pour la LGD.

## Relancer les notebooks

1. Placer `2026_data_drim_game.csv` (données du challenge, non incluses) et `pmms_monthly.csv`
   à côté des notebooks, puis exécuter `prep_donnees.ipynb` et les parties dans l'ordre.
2. Pour la partie 3, décompresser `base_modelisation_12m.zip`. Garder
   `base_lgd_freddie_mars2026.csv` dans le même dossier pour la partie 4.
3. Environnement Python avec NumPy, pandas, SciPy, scikit-learn, statsmodels et Matplotlib
   (vérifié avec Python 3.12, pandas 3.1.1 et statsmodels 0.15.0).

Pour recréer la base LGD à partir des deux fichiers de départ :

```bash
python preparer_lgd_mars2026.py base_lgd_freddie.csv 2026_data_drim_game.csv
```

## Outils

Python (pandas, NumPy, SciPy, statsmodels, scikit-learn, Matplotlib), Jupyter.
