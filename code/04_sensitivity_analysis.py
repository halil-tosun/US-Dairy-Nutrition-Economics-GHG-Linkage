"""
04_sensitivity_analysis.py
============================
Leave-one-out (jackknife) sensitivity analysis of the DMI and NDF
associations with greenhouse gas emission intensity, following the
jackknife principle of Quenouille (1956) and Tukey (1958).

Produces:
  output/Table4_leave_one_out.csv
"""
import pandas as pd
from scipy import stats
from _paths import MERGED_PANEL_CSV, OUTPUT_DIR


def main():
    panel = pd.read_csv(MERGED_PANEL_CSV)
    ei_col = "emission_intensity_kg_co2e_per_kg_fpcm"

    rows = []
    rho_dmi, p_dmi = stats.spearmanr(panel["dmi_kg_per_day"], panel[ei_col])
    rho_ndf, p_ndf = stats.spearmanr(panel["ndf_pct_dm"], panel[ei_col])
    rows.append({
        "region_excluded": "None (full sample, N=9)",
        "dmi_rho": round(rho_dmi, 2), "dmi_p": round(p_dmi, 3),
        "ndf_rho": round(rho_ndf, 2), "ndf_p": round(p_ndf, 3),
    })

    for region in panel["region"]:
        subset = panel[panel["region"] != region]
        rho_dmi, p_dmi = stats.spearmanr(subset["dmi_kg_per_day"], subset[ei_col])
        rho_ndf, p_ndf = stats.spearmanr(subset["ndf_pct_dm"], subset[ei_col])
        rows.append({
            "region_excluded": region,
            "dmi_rho": round(rho_dmi, 2), "dmi_p": round(p_dmi, 3),
            "ndf_rho": round(rho_ndf, 2), "ndf_p": round(p_ndf, 3),
        })

    table4 = pd.DataFrame(rows)
    table4.to_csv(OUTPUT_DIR / "Table4_leave_one_out.csv", index=False)
    print("Table 4. Leave-one-out sensitivity analysis (Quenouille, 1956; Tukey, 1958)")
    print(table4.to_string(index=False))


if __name__ == "__main__":
    main()
