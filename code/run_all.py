"""
run_all.py
==========
Runs the full analytical pipeline in order and writes every table
(.csv) reported in the manuscript to ../output/, and Figures 2-3
(.png, 300 DPI) to ../figures/.

Expected runtime: under 30 seconds on a standard laptop. The slowest
step is the bootstrap resampling in 03_correlation_analysis.py
(10,000 resamples x 6 variables).

Run individual numbered scripts directly to regenerate only one
table or figure, e.g.: python 03_correlation_analysis.py
"""
import importlib.util
import os
import time

HERE = os.path.dirname(__file__)


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if hasattr(mod, "main"):
        mod.main()
    return mod


if __name__ == "__main__":
    t0 = time.time()

    print("=== 01: Data overview and Table 1 (state-region crosswalk) ===")
    _load("01_data_overview")

    print("\n=== 02: Table 2 (regional economic and environmental characteristics) ===")
    _load("02_regional_characteristics")

    print("\n=== 03: Table 3 (Spearman correlations, bootstrap 95% CI, hemicellulose) ===")
    _load("03_correlation_analysis")

    print("\n=== 04: Table 4 (leave-one-out sensitivity analysis) ===")
    _load("04_sensitivity_analysis")

    print("\n=== 05: Table 5 (predictor collinearity) ===")
    _load("05_predictor_collinearity")

    print("\n=== 06: Figures 2-4 (300 DPI) ===")
    _load("06_make_figures")

    print(f"\nAll done in {time.time() - t0:.0f} seconds.")
    print("See ../output/ for all tables and ../figures/ for Figures 2-4.")
    print("Figure 1 (regional map) is produced separately -- see docs/CODEBOOK.md.")
