"""
06_make_figures.py
====================
Generates Figure 2 (DMI vs. emission intensity), Figure 3 (NDF vs.
emission intensity), and Figure 4 (hemicellulose vs. emission intensity)
at 300 DPI.

Figure 1 (the regional map of included/excluded states) is not produced
by this script; see docs/CODEBOOK.md and docs/Replication_Guide.md for
how Figure 1 was constructed.

Produces:
  figures/Figure2_DMI_emission_intensity.png
  figures/Figure3_NDF_emission_intensity.png
  figures/Figure4_hemicellulose_emission_intensity.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from _paths import MERGED_PANEL_CSV, FIG_DIR, FIGURE_DPI

plt.rcParams.update({"font.size": 15, "axes.linewidth": 1.3})


def _scatter(panel, x_col, x_label, title, fname, color):
    ei_col = "emission_intensity_kg_co2e_per_kg_fpcm"
    rho, p = stats.spearmanr(panel[x_col], panel[ei_col])

    fig, ax = plt.subplots(figsize=(8, 6.5))
    ax.scatter(panel[x_col], panel[ei_col], s=160, color=color + "80",
               edgecolor=color, linewidth=1.8, zorder=3)
    for _, r in panel.iterrows():
        ax.annotate(r["region"], (r[x_col], r[ei_col]), fontsize=12.5,
                    xytext=(8, 8), textcoords="offset points")
    ax.set_xlabel(x_label, fontsize=15.5)
    ax.set_ylabel("Emission intensity (kg CO$_2$e/kg FPCM)", fontsize=15.5)
    ax.grid(alpha=0.25, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle(f"{title}\nSpearman \u03c1 = {rho:.2f}, P = {p:.3f}",
                 fontsize=14.5, fontweight="bold", y=1.08)
    plt.tight_layout()
    plt.savefig(FIG_DIR / fname, dpi=FIGURE_DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved {fname} (rho={rho:.2f}, P={p:.3f})")


def main():
    panel = pd.read_csv(MERGED_PANEL_CSV)

    # Hemicellulose is derived here exactly as in 03_correlation_analysis.py
    # (NDF - ADF; Van Soest et al., 1991)
    panel["hemicellulose_pct_dm"] = panel["ndf_pct_dm"] - panel["adf_pct_dm"]

    _scatter(panel, "dmi_kg_per_day", "Dry matter intake, DMI (kg/d)",
              "Figure 2. Association between regional dry matter intake and\ngreenhouse gas emission intensity, nine U.S. dairy production regions, 2020",
              "Figure2_DMI_emission_intensity.png", "#c05621")

    _scatter(panel, "ndf_pct_dm", "Dietary neutral detergent fiber, NDF (% DM)",
              "Figure 3. Association between regional dietary neutral detergent fiber\nconcentration and greenhouse gas emission intensity, nine U.S. dairy production regions, 2020",
              "Figure3_NDF_emission_intensity.png", "#2b6cb0")

    _scatter(panel, "hemicellulose_pct_dm", "Dietary hemicellulose concentration, NDF \u2212 ADF (% DM)",
              "Figure 4. Association between regional dietary hemicellulose concentration\nand greenhouse gas emission intensity, nine U.S. dairy production regions, 2020",
              "Figure4_hemicellulose_emission_intensity.png", "#6b46c1")


if __name__ == "__main__":
    main()
