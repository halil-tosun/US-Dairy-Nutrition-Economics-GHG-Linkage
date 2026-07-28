"""
05_predictor_collinearity.py
==============================
Pairwise Spearman correlations among the three primary regional
predictors (DMI, dietary NDF concentration, and regional herd scale),
used to evaluate potential collinearity underlying the associations
reported in Table 3.

Produces:
  output/Table5_predictor_collinearity.csv
"""
import pandas as pd
from scipy import stats
from _paths import MERGED_PANEL_CSV, OUTPUT_DIR


def main():
    panel = pd.read_csv(MERGED_PANEL_CSV)

    pairs = [
        ("DMI vs. dietary NDF concentration", "dmi_kg_per_day", "ndf_pct_dm"),
        ("DMI vs. regional herd scale", "dmi_kg_per_day", "arms_milk_cows"),
        ("Dietary NDF concentration vs. regional herd scale", "ndf_pct_dm", "arms_milk_cows"),
    ]

    rows = []
    for label, col_a, col_b in pairs:
        rho, p = stats.spearmanr(panel[col_a], panel[col_b])
        rows.append({"variable_pair": label, "spearman_rho": round(rho, 2), "p_value": round(p, 3)})

    table5 = pd.DataFrame(rows)
    table5.to_csv(OUTPUT_DIR / "Table5_predictor_collinearity.csv", index=False)
    print("Table 5. Spearman rank correlations among the three primary regional predictors (N=9)")
    print(table5.to_string(index=False))


if __name__ == "__main__":
    main()
