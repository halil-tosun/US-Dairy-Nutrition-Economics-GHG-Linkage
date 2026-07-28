"""
01_data_overview.py
====================
Loads the state-region crosswalk and the merged regional analytical
panel, verifies internal consistency, and writes Table 1 (crosswalk)
and a dataset overview summary.

Produces:
  output/Table1_state_region_crosswalk.csv
  output/dataset_overview_summary.csv
"""
import pandas as pd
from _paths import CROSSWALK_CSV, MERGED_PANEL_CSV, OUTPUT_DIR


def main():
    crosswalk = pd.read_csv(CROSSWALK_CSV)
    panel = pd.read_csv(MERGED_PANEL_CSV)

    assert set(crosswalk["region"]) == set(panel["region"]), (
        "Crosswalk and analytical panel do not reference the same set of regions"
    )
    assert len(panel) == 9, f"Expected 9 matched regions, found {len(panel)}"

    crosswalk.to_csv(OUTPUT_DIR / "Table1_state_region_crosswalk.csv", index=False)
    print("Table 1. State assignment to dairy production regions")
    print(crosswalk.to_string(index=False))

    summary = pd.DataFrame([{
        "n_regions": len(panel),
        "n_states": sum(len(s.split(",")) for s in crosswalk["arms_states_included"]),
        "feed_cost_min": panel["feed_cost_usd_per_cwt"].min(),
        "feed_cost_max": panel["feed_cost_usd_per_cwt"].max(),
        "emission_intensity_min": panel["emission_intensity_kg_co2e_per_kg_fpcm"].min(),
        "emission_intensity_max": panel["emission_intensity_kg_co2e_per_kg_fpcm"].max(),
        "herd_size_min_1000cows": panel["herd_size_1000cows"].min(),
        "herd_size_max_1000cows": panel["herd_size_1000cows"].max(),
    }])
    summary.to_csv(OUTPUT_DIR / "dataset_overview_summary.csv", index=False)
    print("\nDataset overview summary")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
