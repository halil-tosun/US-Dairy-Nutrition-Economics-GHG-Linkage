# CODEBOOK

## Analytical Workflow

This package reproduces every table and figure reported in the
accompanying manuscript from a single, pre-assembled analytical dataset
(`data/processed/merged_regional_panel_N9.csv`). There is no separate
"raw data assembly" script because the underlying economic and
environmental source data are third-party, published resources (see
`DATA_DESCRIPTION.md`); the merged dataset in this repository is itself
the fully citable, analysis-ready artifact.

| Script | Description | Produces |
|---|---|---|
| `_paths.py` | Shared path configuration; not run directly | — |
| `01_data_overview.py` | Loads and cross-checks the crosswalk and analytical panel; confirms N = 9 matched regions | Table 1; dataset overview summary |
| `02_regional_characteristics.py` | Formats the descriptive regional economic and environmental characteristics | Table 2 |
| `03_correlation_analysis.py` | Computes Spearman's rho and nonparametric bootstrap 95% CIs (10,000 resamples; Efron, 1979) between emission intensity and each environmental/economic variable; derives hemicellulose (NDF − ADF; Van Soest et al., 1991) and reports the ADF-substitution robustness check | Table 3 |
| `04_sensitivity_analysis.py` | Recomputes the DMI and NDF correlations after sequentially excluding each region (jackknife principle; Quenouille, 1956; Tukey, 1958) | Table 4 |
| `05_predictor_collinearity.py` | Pairwise Spearman correlations among DMI, dietary NDF concentration, and regional herd scale | Table 5 |
| `06_make_figures.py` | Generates scatter plots (300 DPI) of DMI, NDF, and hemicellulose against emission intensity, with per-region labels and Spearman statistics in the title | Figure 2; Figure 3; Figure 4 |
| `run_all.py` | Runs scripts 01-06 in order | All tables and Figures 2-4 |

## Figure 1 (Regional Map)

Figure 1 — a map of the 19 U.S. states included in the analysis (colored)
against the 31 states not represented in the ARMS Milk Cost of
Production dataset (gray) — was produced using an external, free web
mapping tool (state-selection and coloring interface), not a Python
script, because no computational analysis is involved in its
construction; it is a direct visualization of the crosswalk in Table 1.
The finished figure is provided directly as
`figures/Figure1_region_map.png`. Analysts wishing to regenerate it can
do so with any equivalent U.S. state-choropleth tool, using the state
list in `data/raw/state_region_crosswalk.csv` to determine which of the
19 states to color.

## Statistical Methods Reference

| Method | Used in | Reference |
|---|---|---|
| Spearman's rank correlation | `03`, `04`, `05` | Standard nonparametric method; selected because it does not require linearity/normality assumptions unverifiable at N = 9 |
| Nonparametric percentile bootstrap | `03` | Efron, B. 1979. Bootstrap methods: Another look at the jackknife. Ann. Stat. 7:1–26. |
| Jackknife / leave-one-out | `04` | Quenouille, M. H. 1956. Biometrika 43:353–360; Tukey, J. W. 1958. Ann. Math. Stat. 29:614. |
| Detergent fiber fractionation (hemicellulose = NDF − ADF) | `03` | Van Soest, P. J., J. B. Robertson, and B. A. Lewis. 1991. J. Dairy Sci. 74:3583–3597. |

Full bibliographic details, including DOIs, for all references above and
for the two third-party data sources are provided in the accompanying
manuscript's reference list.

## Determinism

All computations in this package are fully deterministic given a fixed
random seed. The bootstrap resampling in `03_correlation_analysis.py`
uses the legacy numpy global random state (`np.random.seed(SEED)` with
`np.random.choice`, not the newer `np.random.default_rng` Generator
API), with `SEED = 42` (set in `_paths.py`). This specific choice of API
matters: the two approaches produce different random sequences even
with the "same" seed value, and only the legacy approach reproduces the
manuscript's reported bootstrap confidence intervals exactly.

The random seed is also intentionally set at two distinct points in
`03_correlation_analysis.py`: once before the five-variable sequence
(DMI, NDF, regional herd scale, per-cow gross value of production,
total operating cost), whose bootstrap draws are consumed sequentially
from a single stream without resetting between variables, and again
before the hemicellulose bootstrap, which was computed as a separate,
later analysis. Reordering these variables or resetting the seed
between them will still produce statistically valid confidence
intervals, but not the bit-for-bit intervals reported in the
manuscript's Table 3.
