"""
03_correlation_analysis.py
============================
Computes Spearman rank correlations between regional greenhouse gas
emission intensity and each environmental/economic variable reported in
Table 3, together with nonparametric bootstrap 95% confidence intervals
(Efron, 1979).

Reproducing the manuscript's confidence intervals exactly requires
matching not only the random seed but the exact sequence in which the
random draws are consumed (see the note in `bootstrap_ci` below). Do not
reorder the variables list or change the random number generation method
if exact reproduction of the manuscript's reported intervals is
required; doing either will still give a statistically valid bootstrap
CI, but not the bit-for-bit interval reported in the manuscript.

Produces:
  output/Table3_spearman_correlations.csv   (the 6 rows shown in the manuscript's Table 3)
  output/ADF_robustness_check.csv           (the acid detergent fiber substitution check,
                                              reported in the manuscript's text, not as a
                                              Table 3 row)
"""
import numpy as np
import pandas as pd
from scipy import stats
from _paths import MERGED_PANEL_CSV, OUTPUT_DIR, SEED, N_BOOTSTRAP


def bootstrap_ci(x, y, n_boot=N_BOOTSTRAP):
    """Nonparametric percentile bootstrap CI for Spearman's rho (Efron, 1979).

    Uses the legacy numpy global RandomState API (np.random.choice)
    rather than the newer Generator API (np.random.default_rng), because
    this is the method used to compute the bootstrap confidence
    intervals reported in the manuscript. This function does NOT seed
    the random state itself -- see main() for where and how the seed is
    set, which matters for exact reproduction (see module docstring).
    """
    n = len(x)
    x, y = np.asarray(x), np.asarray(y)
    idx_full = np.arange(n)
    boots = []
    for _ in range(n_boot):
        idx = np.random.choice(idx_full, size=n, replace=True)
        xb, yb = x[idx], y[idx]
        if len(set(xb)) > 1 and len(set(yb)) > 1:
            r, _ = stats.spearmanr(xb, yb)
            if not np.isnan(r):
                boots.append(r)
    boots = np.array(boots)
    return np.percentile(boots, 2.5), np.percentile(boots, 97.5)


def main():
    panel = pd.read_csv(MERGED_PANEL_CSV)
    ei = panel["emission_intensity_kg_co2e_per_kg_fpcm"]

    # Hemicellulose is derived here (NDF - ADF; Van Soest et al., 1991)
    panel["hemicellulose_pct_dm"] = panel["ndf_pct_dm"] - panel["adf_pct_dm"]

    # --- Table 3 (6 rows) ---
    # The random seed is set ONCE, immediately before this five-variable
    # sequence (DMI, NDF, herd scale, per-cow value, operating cost), and
    # is intentionally NOT reset between variables: each bootstrap_ci()
    # call consumes the next block of draws from the same random stream.
    # This exact sequence (order and non-reset) is what was used to
    # produce the manuscript's reported confidence intervals.
    variables = [
        ("Dry matter intake (DMI)", "dmi_kg_per_day"),
        ("Dietary NDF concentration", "ndf_pct_dm"),
        ("Regional herd scale", "arms_milk_cows"),
        ("Per-cow gross value of production", "output_per_cow_usd"),
        ("Total operating cost", "operating_cost_usd_per_cwt"),
    ]

    np.random.seed(SEED)
    rows = []
    for label, col in variables:
        rho, p = stats.spearmanr(panel[col], ei)
        ci_lo, ci_hi = bootstrap_ci(panel[col], ei)
        rows.append({
            "environmental_variable": "Emission intensity",
            "economic_production_variable": label,
            "spearman_rho": round(rho, 2),
            "p_value": round(p, 3),
            "bootstrap_95_ci_lower": round(ci_lo, 2),
            "bootstrap_95_ci_upper": round(ci_hi, 2),
        })

    # Hemicellulose is bootstrapped separately, with its own fresh seed
    # reset (it was computed as a follow-up analysis after Table 3's
    # other five rows, at the co-author's suggestion, not as part of the
    # original five-variable sequence above).
    np.random.seed(SEED)
    rho_hemi, p_hemi = stats.spearmanr(panel["hemicellulose_pct_dm"], ei)
    ci_lo, ci_hi = bootstrap_ci(panel["hemicellulose_pct_dm"], ei)
    rows.insert(2, {
        "environmental_variable": "Emission intensity",
        "economic_production_variable": "Dietary hemicellulose concentration (NDF - ADF)",
        "spearman_rho": round(rho_hemi, 2),
        "p_value": round(p_hemi, 3),
        "bootstrap_95_ci_lower": round(ci_lo, 2),
        "bootstrap_95_ci_upper": round(ci_hi, 2),
    })

    table3 = pd.DataFrame(rows)
    table3.to_csv(OUTPUT_DIR / "Table3_spearman_correlations.csv", index=False)
    print("Table 3. Spearman rank correlations with bootstrap 95% CI (N=9)")
    print(table3.to_string(index=False))

    # --- ADF robustness check (reported in the manuscript's text, not a Table 3 row) ---
    rho_adf, p_adf = stats.spearmanr(panel["adf_pct_dm"], ei)
    adf_check = pd.DataFrame([{
        "environmental_variable": "Emission intensity",
        "economic_production_variable": "Dietary ADF concentration (robustness check; substituted for NDF)",
        "spearman_rho": round(rho_adf, 2),
        "p_value": round(p_adf, 3),
    }])
    adf_check.to_csv(OUTPUT_DIR / "ADF_robustness_check.csv", index=False)
    print("\nADF robustness check (reported in manuscript text, Section 3.3)")
    print(adf_check.to_string(index=False))


if __name__ == "__main__":
    main()
