"""Rapproche la LGD Freddie Mac et les défauts du challenge datables à la coupure."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def preparer_lgd(freddie, challenge, sortie, coupure=202603):
    lgd = pd.read_csv(freddie, dtype={"loan_identifier": "string", "zb_code": "string"})
    brut = pd.read_csv(
        challenge, sep=";",
        usecols=["loan_identifier_", "dtt_evenement", "dtt_mois_evenement"],
        dtype={"loan_identifier_": "string"},
    )
    defauts = brut.loc[brut.dtt_evenement.eq(2), ["loan_identifier_", "dtt_mois_evenement"]].rename(
        columns={"loan_identifier_": "loan_identifier", "dtt_mois_evenement": "mois_defaut"}
    )
    cle = ["loan_identifier", "mois_defaut"]
    lgd["mois_defaut"] = pd.to_numeric(lgd.mois_defaut, errors="raise")
    lgd["zb_date"] = pd.to_numeric(lgd.zb_date, errors="raise")
    if lgd[cle].isna().any().any() or defauts[cle].isna().any().any():
        raise ValueError("Un identifiant ou un mois de défaut est manquant.")
    communs = lgd.merge(defauts, on=cle, validate="one_to_one")
    defauts_coupure = communs.loc[communs.mois_defaut.le(coupure)]
    clos = defauts_coupure.loc[
        defauts_coupure.zb_date.between(defauts_coupure.mois_defaut, coupure)
    ]
    observes = clos.loc[clos.issue_connue.eq(1) & clos.issue.isin(
        ["remboursé intégralement", "liquidé, perte connue"]
    )].copy()
    if observes.empty or not (
        np.isfinite(observes.encours_au_defaut) & observes.encours_au_defaut.gt(0)
        & np.isfinite(observes.perte_retenue)
    ).all():
        raise ValueError("Aucun défaut exploitable ou encours/perte invalide.")
    remboursables = observes.issue.eq("remboursé intégralement")
    if not (observes.loc[remboursables, "zb_code"].eq("01").all()
            and observes.loc[remboursables, "perte_retenue"].eq(0).all()
            and np.allclose(
                observes.loc[~remboursables, "perte_retenue"],
                observes.loc[~remboursables, "perte_reelle"],
                rtol=0, atol=.01,
            )):
        raise ValueError("Incohérence entre le code de sortie et les pertes retenues.")
    observes["lgd_pret"] = observes.perte_retenue / observes.encours_au_defaut
    observes["coupure_lgd"] = coupure
    sortie.parent.mkdir(parents=True, exist_ok=True)
    observes.to_csv(sortie, index=False)

    audit = {
        "coupure_yyyymm": coupure,
        "lignes_lgd_brute": len(lgd),
        "defauts_challenge": len(defauts),
        "rapprochements_identifiant_mois": len(communs),
        "defauts_lgd_brute_apres_coupure": int(lgd.mois_defaut.gt(coupure).sum()),
        "rapprochements_avant_coupure": len(defauts_coupure),
        "rapprochements_clotures_apres_coupure": int(defauts_coupure.zb_date.gt(coupure).sum()),
        "retours_a_jour_non_dates_ecartes": int(
            (defauts_coupure.issue.eq("actif et redevenu à jour") & defauts_coupure.zb_date.isna()).sum()
        ),
        "clotures_datees_avant_coupure": len(clos),
        "issues_datees_et_perte_exploitable": len(observes),
        "liquidations_perte_connue": int((~remboursables).sum()),
        "remboursements_integraux": int(remboursables.sum()),
        "limite": (
            "Le rapprochement porte sur les dates d'événement. La première date de publication "
            "des pertes et les éventuelles révisions ne figurent pas dans le CSV reçu."
        ),
    }
    trace = sortie.with_suffix(".audit.json")
    trace.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("freddie", nargs="?", type=Path, default=Path("base_lgd_freddie.csv"))
    parser.add_argument("challenge", nargs="?", type=Path, default=Path("2026_data_drim_game.csv"))
    parser.add_argument("--sortie", type=Path, default=Path("base_lgd_freddie_mars2026.csv"))
    args = parser.parse_args()
    print(json.dumps(preparer_lgd(args.freddie, args.challenge, args.sortie), ensure_ascii=False, indent=2))
