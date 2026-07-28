# DATA_DESCRIPTION

## Data Sources

This study links two independently collected, publicly available data
sources for 2020, at the level of nine matched U.S. dairy production
regions.

### 1. Regional farm economic data (USDA ARMS)

Economic variables were obtained from the USDA Economic Research Service
(ERS) and National Agricultural Statistics Service (NASS) Agricultural
Resource Management Survey (ARMS), Milk Cost of Production series,
published state-level estimates for 2020 (19 U.S. dairy-producing
states). ARMS is a stratified, multi-frame probability survey; published
state estimates represent weighted survey responses designed to
characterize the population of dairy operations within each state while
preserving respondent confidentiality. These data are publicly available
from USDA ERS.

### 2. Regional environmental data (published life-cycle assessment)

Environmental variables — dry matter intake (DMI), dietary neutral
detergent fiber (NDF) concentration, dietary acid detergent fiber (ADF)
concentration, fat- and protein-corrected milk (FPCM) yield, regional
dairy cow inventory, and cradle-to-farm-gate greenhouse gas emission
intensity — were obtained from a peer-reviewed, regionally resolved life
cycle assessment of U.S. milk production covering 12 U.S. dairy
production regions in 2020 (corrected version). Regional diets in that
study were formulated from ingredient information collected from more
than 2,700 commercial dairy farms, and enteric methane was estimated
using a published intercontinental prediction equation. Full citation
details for this source are provided in the accompanying manuscript's
reference list and are intentionally not duplicated here, since this
package is designed to remain valid independent of where the manuscript
is ultimately published.

This study did **not** independently estimate methane emissions or
greenhouse gas emission intensity. All DMI, NDF, ADF, FPCM, and emission
intensity values used here were extracted directly from the published
regional estimates of source 2 above and linked with independently
derived regional economic indicators from source 1. Using independent
environmental and economic data sources avoids the circularity that
would arise if both were derived from the same underlying dataset.

---

## Files

### `data/raw/state_region_crosswalk.csv`

The assignment of the 19 ARMS-reporting states to the 9 matched U.S.
dairy production regions used throughout this study. This is Table 1 of
the accompanying manuscript in machine-readable form.

| Column | Description |
|---|---|
| `region` | One of the 9 matched U.S. dairy production regions |
| `arms_states_included` | Comma-separated list of ARMS-reporting states assigned to that region |

### `data/processed/merged_regional_panel_N9.csv`

The final analytical dataset: one row per matched region (N = 9),
combining the economic variables (source 1) and environmental variables
(source 2) described above. This is the single input file used by every
script in `code/`.

| Column | Description | Source |
|---|---|---|
| `region` | Region name | — |
| `feed_cost_usd_per_cwt` | Total feed cost, USD per hundredweight (cwt) of milk sold | ARMS |
| `operating_cost_usd_per_cwt` | Total operating cost, USD per cwt | ARMS |
| `gross_value_prod_usd_per_cwt` | Gross value of production, USD per cwt (descriptive; shown in Table 2 only) | ARMS |
| `output_per_cow_usd` | Gross value of production, USD per cow annually (used in the Table 3 "per-cow gross value of production" correlation) | ARMS |
| `herd_size_1000cows` | Regional dairy cow inventory, thousands of head (descriptive; shown in Table 2 only) | Environmental LCA source |
| `arms_milk_cows` | Cow-weighted count of milk cows across the ARMS-reporting states specifically underlying the economic aggregates for that region (used in the Table 3/Table 5 "regional herd scale" correlations) | ARMS |
| `fpcm_kg_per_cow_day` | Fat- and protein-corrected milk yield, kg/cow/day | Environmental LCA source |
| `dmi_kg_per_day` | Dry matter intake, kg/day | Environmental LCA source |
| `ndf_pct_dm` | Dietary neutral detergent fiber concentration, % of dry matter | Environmental LCA source |
| `adf_pct_dm` | Dietary acid detergent fiber concentration, % of dry matter | Environmental LCA source |
| `emission_intensity_kg_co2e_per_kg_fpcm` | Cradle-to-farm-gate greenhouse gas emission intensity, kg CO2e per kg FPCM | Environmental LCA source |

**Hemicellulose** (used in Table 3 and discussed in the manuscript) is
not stored as a raw column; it is computed on the fly in
`03_correlation_analysis.py` as `ndf_pct_dm - adf_pct_dm`, following the
standard detergent-fiber fractionation scheme (Van Soest et al., 1991;
full citation in the manuscript's reference list).

---

## Why Two Herd-Size Variables and Two Production-Value Variables?

This is the single most important thing to understand before reusing
this dataset, and is worth stating plainly: **using the wrong variable
of each pair will not reproduce the manuscript's reported statistics.**

- **`herd_size_1000cows`** is the environmental-LCA source's own regional
  dairy cow population estimate. It is shown descriptively in Table 2
  (e.g., to describe the roughly 20-fold range in regional herd scale)
  but is **not** the variable used in any correlation analysis.
- **`arms_milk_cows`** is the cow-weighted count specifically among the
  ARMS-reporting states used to construct that region's economic
  aggregates. Because it is constructed from the same states and the
  same weighting scheme as the other economic variables, it is the
  variable actually used for the "regional herd scale" correlations
  reported in Table 3 and Table 5.
- **`gross_value_prod_usd_per_cwt`** is a per-hundredweight-of-milk value
  (shown descriptively in Table 2, alongside feed and operating cost,
  which are also expressed per cwt).
- **`output_per_cow_usd`** is a per-cow annual value (a different
  normalization) and is the variable used for the "per-cow gross value
  of production" correlation reported in Table 3.

These two herd-size measures and two value measures are related but
numerically distinct because they come from different underlying
aggregations (a full 12-region environmental inventory vs. a 9-region,
19-state ARMS-derived economic sample). Both are retained, clearly
labeled, so that Table 2 (descriptive regional characteristics) and
Table 3/5 (correlation analyses) can each be reproduced using the
variable that was actually used for each.

---

## Data Access and Terms of Use

- USDA ARMS Milk Cost of Production data are publicly available from
  USDA ERS at no cost and require no special access permissions.
- The environmental LCA source data used here are values extracted from
  a peer-reviewed publication's main text and supplementary information;
  readers wishing to access the full underlying dataset (all 12 regions,
  additional cattle categories, uncertainty bounds, etc.) should consult
  that publication directly, cited in full in the accompanying
  manuscript.
