"""
Shared path configuration. Every script imports this so the package runs
identically regardless of the current working directory it is launched from.

Tables are written to ../output/ (as .csv). Figures (.png) are written to
../figures/ at 300 DPI.
"""
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent
ROOT_DIR = CODE_DIR.parent
RAW_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"
OUTPUT_DIR = ROOT_DIR / "output"
FIG_DIR = ROOT_DIR / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

CROSSWALK_CSV = RAW_DIR / "state_region_crosswalk.csv"
MERGED_PANEL_CSV = PROCESSED_DIR / "merged_regional_panel_N9.csv"

FIGURE_DPI = 300
SEED = 42
N_BOOTSTRAP = 10_000
