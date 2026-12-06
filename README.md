# Reproducibility and review-verification repository

**Manuscript:** *Exposure-metric choice and development-stage stratification change ecological conclusions: a prespecified audit of GLOBOCAN 2024 and official data*

**Target journal:** BMC Medical Research Methodology

**Corresponding author:** Ranxi Shu, Shapingba Hospital Affiliated to Chongqing University, Chongqing, China; email: shuranxi@126.com

This repository is the public companion to the submitted manuscript. It is provided so that editors and reviewers can verify every reported number, inspect the analysis code, and reproduce the results from the retained official-source data. All input data come from public official APIs; no individual-level or proprietary data are included.

## Repository layout

| Path | Contents |
|---|---|
| `manuscript/` | Final submitted article (DOCX and PDF), formatted to BMC Research Article style. |
| `supplementary/` | The four "Additional files" cited in the manuscript. |
| `supplementary/Additional_file_1_Supplementary_Material.docx` | Supplementary material, sections S1–S8 (STROBE checklist, prespecified pairings, full stratified results, master verification table, Mann–Whitney comparisons, FDR-family sensitivity, zero-ASIR analysis, stratum-pattern coding). |
| `supplementary/Additional_file_2_Protocol_S7.md` | Timestamped analysis protocol with prespecified versus POST HOC declarations (S7-01 to S7-12f). |
| `supplementary/Additional_file_4_Figure1_source.png` | Source image of Figure 1 (three-panel specification display). |
| `analysis_package/` | Complete, self-contained analysis package: raw official downloads (unchanged), derived CSVs, fetch/analysis scripts, and the R3/R7 reanalysis folders. |
| `analysis_package/README.md` | Overview of the data and scripts. |
| `analysis_package/DATA_SOURCES.md` | Official endpoints, versions, access dates and how each source was used. |
| `analysis_package/REPRODUCE.md` | Step-by-step reproduction commands. |
| `analysis_package/MANIFEST.csv` | Every analysis-package file with category, size and SHA-256 checksum. |
| `analysis_package/R3/` | Review-triggered reanalyses (latitude adjustment, two-part zero model, suppression bootstrap, size-invariant tail rule, TOST, SEV per-IQR/SD) and the Figure 1 build script. |
| `analysis_package/R7/` | Prior-round reviewer recomputation (BY / cluster FDR, zero-rank, stratum patterns). |
| `VERIFICATION.md` | Reviewer-oriented map from each manuscript table/figure to the exact source file and reproduction command. |
| `MANIFEST.csv` | Whole-repository file inventory with SHA-256 checksums. |
| `LICENSE.md` | Code licence and data-provenance statement. |

**Note on Additional file 3:** the manuscript lists the repository package itself as a ZIP (Additional file 3). This directory *is* that package; a ready-to-upload ZIP archive is also provided alongside this repository.

## Quick verification

From the repository root:

```
pip install pandas numpy scipy statsmodels requests Pillow
cd analysis_package
python run_analysis_v3.py
python recompute_verification.py
python audit_M1_within_strata.py
python audit_review5_recompute.py
python R7/review7_recompute.py
python R3/revision3_analysis.py
python R3/build_figure1.py
```

Scripts use paths relative to their own location, so the package runs from any directory. See `VERIFICATION.md` for the number-by-number map and `analysis_package/REPRODUCE.md` for full details.

## Data provenance

Every number in the manuscript and supplementary material was generated programmatically from the CSV files in `analysis_package/`. No table value was typed by hand. Source data remain the property of their respective official providers (IARC/WHO, IHME, UN Comtrade, NASA, World Bank) and are used under their public-access terms.

## Archival / DOI

A permanent archival copy with a DOI will be linked from the manuscript's Data availability statement once deposited. Until then, this repository provides the complete review-verification package.
