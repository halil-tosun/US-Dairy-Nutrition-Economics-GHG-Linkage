"""
02_regional_characteristics.py
================================
Formats and reports Table 2: regional economic and environmental
characteristics of the nine matched U.S. dairy production regions.

Note on herd-size variables: this dataset carries two distinct measures
of regional herd scale. `herd_size_1000cows` is Pelton et al.'s (2025a,b)
regional dairy cow inventory estimate, shown descriptively in Table 2.
`arms_milk_cows` is the cow-weighted count from the ARMS-reporting states
specifically underlying the economic aggregates for that region, and is
the variable used for the "regional herd scale" correlations reported in
Tables 3 and 5 (see docs/DATA_DESCRIPTION.md).

Produces:
  output/Table2_regional_characteristics.csv
"""
import pandas as pd
from _paths import MERGED_PANEL_CSV, OUTPUT_DIR


def main():
    panel = pd.read_csv(MERGED_PANEL_CSV)

    table2 = panel[[
        "region", "feed_cost_usd_per_cwt", "operating_cost_usd_per_cwt",
        "gross_value_prod_usd_per_cwt", "herd_size_1000cows",
        "fpcm_kg_per_cow_day", "dmi_kg_per_day", "ndf_pct_dm",
        "emission_intensity_kg_co2e_per_kg_fpcm",
    ]].copy()

    table2.to_csv(OUTPUT_DIR / "Table2_regional_characteristics.csv", index=False)
    print("Table 2. Regional economic and environmental characteristics (N=9)")
    print(table2.to_string(index=False))


if __name__ == "__main__":
    main()
