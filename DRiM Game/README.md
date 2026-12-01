# DRiM Game 2026 · Parties 3 et 4 corrigées

Les notebooks inclus ont été exécutés sur votre base de modélisation et les sorties de vos parties 1 et 2. Les chiffres et le graphique corrigés sont dans le dossier **Resultats_pour_les_diapos**. Le fichier **Chiffres_pour_les_diapos.md** donne les chiffres à reprendre et les hypothèses à expliquer à l’oral.

## Relancer les notebooks

1. Placer les notebooks corrigés à côté des parties 1 et 2 dans le dossier du projet. Garder le CSV corrigé **base_lgd_freddie_mars2026.csv** dans le même dossier.
2. Pour la partie 3, utiliser **base_modelisation_12m.csv.gz** dans ce dossier ou dans **sorties_partie1**. Pour la partie 4, conserver les données du challenge, le PMMS et les exports des parties 1 et 2.
3. Utiliser un environnement Python comprenant NumPy, pandas, SciPy, scikit-learn, statsmodels, Matplotlib et IPython. La version vérifiée a été exécutée avec Python 3.12, pandas 3.1.1 et statsmodels 0.15.0.

Le CSV LGD livré suffit à relancer la partie 4. Pour le recréer à partir de vos deux fichiers de départ :

```bash
python preparer_lgd_mars2026.py base_lgd_freddie.csv 2026_data_drim_game.csv
```

Le script écrit le CSV rapproché et un audit des filtres. Il rapproche les défauts et applique la date de clôture à la coupure. La disponibilité historique exacte des montants publiés demanderait une archive de performance Freddie Mac datée de la coupure.
