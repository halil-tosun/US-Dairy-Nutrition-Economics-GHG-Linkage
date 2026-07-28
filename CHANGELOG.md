# CHANGELOG

All notable changes to this reproducibility package will be documented in
this file.

The format is inspired by *Keep a Changelog* and follows semantic
versioning where appropriate.

---

## Version 1.0.0 (Initial Public Release)

### Added
- Complete Python source code for the regional correlation analysis,
  bootstrap confidence intervals, ADF robustness check, hemicellulose
  decomposition, leave-one-out sensitivity analysis, predictor
  collinearity analysis, and Figures 2-4.
- Final merged regional analytical dataset (N = 9 U.S. dairy production
  regions, 2020).
- State-to-region crosswalk used to construct the analytical dataset.
- Figure 1 (regional map of included/excluded U.S. states), produced with
  an external mapping tool and provided as a finished image.
- README.md with repository overview and usage instructions.
- CODEBOOK.md describing the analytical workflow and script-to-output
  correspondence.
- DATA_DESCRIPTION.md documenting data sources, provenance, and
  variable-level definitions, including the two herd-size and two
  production-value variables and why each is used where it is.
- REPRODUCIBILITY_CHECKLIST.md.
- Replication_Guide.md with complete, step-by-step replication
  instructions.
- CITATION.cff and .zenodo.json for software citation and Zenodo
  metadata.
- LICENSE, requirements.txt, environment.yml, .gitignore.

### Reproducibility
- One-command Python workflow via `run_all.py` (6 scripts, well under
  one minute).
- All figures rendered at 300 DPI.
- Every statistic reported in the accompanying manuscript's tables was
  independently regenerated from this package and confirmed to match
  exactly prior to release.
- Repository organized to remain valid regardless of eventual journal,
  manuscript title, or submission outcome.
- Two variable-naming pitfalls (distinct herd-size and production-value
  measures; see `docs/DATA_DESCRIPTION.md`) and a five-cell, 0.01-magnitude
  manual-rounding artifact in the manuscript's Table 4 were identified
  during package preparation through independent code-based verification,
  and corrected prior to release (see `docs/REPRODUCIBILITY_CHECKLIST.md`,
  "Internal Consistency Checks").

### Notes
The Zenodo DOI will be added once assigned upon archival release. The
manuscript's own DOI (once published) will be added to this file and to
the citation metadata files at that time.
