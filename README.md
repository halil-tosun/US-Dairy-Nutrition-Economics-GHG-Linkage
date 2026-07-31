# Regional Linkage Between U.S. Dairy Nutrition, Farm Economics, and Greenhouse Gas Emission Intensity

## Reproducibility Package

This repository contains the complete reproducibility package accompanying
a manuscript that links regionally resolved, diet-based greenhouse gas
emission metrics with regional U.S. dairy farm economic indicators, in
order to evaluate associations between nutrition-based environmental
performance and farm economic performance across nine major U.S. dairy
production regions.

This package is intentionally organized around the *study* rather than
any single journal submission. If the manuscript title, framing, or
target journal changes during peer review, this repository and its
contents remain valid without modification.

---

## Repository Overview

This repository follows open science and computational reproducibility
principles and includes:

- Complete Python source code (data assembly, correlation analysis,
  sensitivity analysis, figure generation)
- The final merged regional analytical dataset (N = 9 U.S. dairy
  production regions, 2020)
- The state-to-region crosswalk used to construct the analytical dataset
- Comprehensive documentation of data provenance and processing
- Software environment specifications

---

## Repository Structure

```text
US-Dairy-Nutrition-Economics-GHG-Linkage/
├── code/
│   ├── _paths.py                       # shared path configuration
│   ├── 01_data_overview.py             # Table 1; dataset overview
│   ├── 02_regional_characteristics.py  # Table 2
│   ├── 03_correlation_analysis.py      # Table 3 (Spearman + bootstrap CI + hemicellulose)
│   ├── 04_sensitivity_analysis.py      # Table 4 (leave-one-out)
│   ├── 05_predictor_collinearity.py    # Table 5
│   ├── 06_make_figures.py              # Figures 2-4
│   └── run_all.py
├── data/
│   ├── raw/
│   │   └── state_region_crosswalk.csv
│   └── processed/
│       └── merged_regional_panel_N9.csv
├── output/                             # generated tables (.csv)
├── figures/                            # Figure 1 (map) + generated Figures 2-4 (.png, 300 DPI)
├── docs/
│   ├── CODEBOOK.md
│   ├── DATA_DESCRIPTION.md
│   ├── REPRODUCIBILITY_CHECKLIST.md
│   └── Replication_Guide.md
├── README.md
├── CHANGELOG.md
├── CITATION.cff
├── .zenodo.json
├── LICENSE
├── requirements.txt
├── environment.yml
└── .gitignore
```

## Documentation

- **docs/CODEBOOK.md** — analytical workflow and script-by-script description
- **docs/DATA_DESCRIPTION.md** — data sources, provenance, and variable definitions
- **docs/REPRODUCIBILITY_CHECKLIST.md** — reproducibility checklist
- **docs/Replication_Guide.md** — complete, step-by-step replication guide

## Installation

```bash
conda env create -f environment.yml
conda activate dairy-ghg-econ-repro
```

or

```bash
pip install -r requirements.txt
```

## Run

```bash
cd code
python run_all.py
```

This reproduces the complete analytical workflow: the state-region
crosswalk and dataset overview, the regional economic and environmental
characteristics table, the primary Spearman correlation analysis with
bootstrap 95% confidence intervals (including the acid detergent fiber
[ADF] robustness check and the hemicellulose [NDF − ADF] decomposition),
the leave-one-out sensitivity analysis, the predictor-collinearity
analysis, and Figures 2-4 (DMI, NDF, and hemicellulose vs. emission
intensity, respectively).

Expected runtime: well under one minute on a standard laptop. The
slowest step is bootstrap resampling in the correlation analysis
(10,000 resamples per variable).

Figure 1 (the regional map of included/excluded U.S. states) was
constructed using an external mapping tool rather than a Python script;
see `docs/CODEBOOK.md` for details. The finished figure is provided
directly in `figures/Figure1_region_map.png`.

## Script-to-Output Correspondence

| Script | Produces |
|---|---|
| `01_data_overview.py` | Table 1 (state-region crosswalk); dataset overview summary |
| `02_regional_characteristics.py` | Table 2 (regional economic and environmental characteristics) |
| `03_correlation_analysis.py` | Table 3 (Spearman correlations, bootstrap 95% CIs, ADF robustness check, hemicellulose decomposition) |
| `04_sensitivity_analysis.py` | Table 4 (leave-one-out sensitivity analysis) |
| `05_predictor_collinearity.py` | Table 5 (predictor inter-correlations) |
| `06_make_figures.py` | Figure 2 (DMI vs. emission intensity); Figure 3 (NDF vs. emission intensity); Figure 4 (hemicellulose vs. emission intensity) |
| *(external tool; see docs/CODEBOOK.md)* | Figure 1 (regional map) |

## A Note on Two Herd-Size and Two Production-Value Variables

The analytical dataset intentionally carries two distinct measures of
regional herd scale and two distinct measures of production value; using
the wrong one of each pair will not reproduce the reported statistics.
This is documented in full, with the reasoning behind it, in
`docs/DATA_DESCRIPTION.md`:

- `herd_size_1000cows` (descriptive, shown in Table 2) vs. `arms_milk_cows`
  (used in the Table 3/Table 5 "regional herd scale" correlations).
- `gross_value_prod_usd_per_cwt` (descriptive, shown in Table 2) vs.
  `output_per_cow_usd` (used in the Table 3 "per-cow gross value of
  production" correlation).

## Citation

Please cite both the published article (once available) and this
archived repository. Citation metadata are provided in `CITATION.cff`
and `.zenodo.json`.

## License

MIT License (code and derived/processed data in this repository). The
underlying economic and environmental source data originate from
publicly available third-party sources; see `docs/DATA_DESCRIPTION.md`
for provenance, access details, and their own terms of use.

## Contact

**Halil Tosun**

Department of Animal Science, School of Agricultural and Food Sciences,
ADA University, Baku, Azerbaijan

ORCID: https://orcid.org/0000-0001-5117-0390

Email: halilibrahimtosun@gmail.com

**David P. Casper**

Casper's Calf Ranch, LLC, Freeport, IL, USA; 

Department of Animal
Sciences, North Carolina A&T State University, Greensboro, NC, USA

ORCID: https://orcid.org/0000-0002-0666-8808

## DOI

**Zenodo DOI:** https://doi.org/10.5281/zenodo.21634123

The manuscript's own DOI (once published) will be added to this file and to the citation metadata files at that time.

## Version

**Version:** 1.0.0
