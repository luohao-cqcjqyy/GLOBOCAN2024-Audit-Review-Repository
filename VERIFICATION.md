# Verification guide for editors and reviewers

This guide maps each reported result in the manuscript to the file that generates it and the command that reproduces it. All paths are relative to `analysis_package/` unless stated otherwise.

## 1. Headline numbers (Abstract and Results 3.1–3.2)

| Reported value | Source file | How to reproduce |
|---|---|---|
| Mesothelioma–SEV: n=177, ρ=0.620, β=0.1427, q=2.21×10⁻¹⁵ | `analysis_results_v3.csv`, `verification_fdr_independent12.csv` | `python run_analysis_v3.py` then `python recompute_verification.py` |
| Four of 12 pairs pass BH-FDR | `verification_fdr_independent12.csv` | `python recompute_verification.py` |
| Kaposi–HIV: n=142, ρ=0.404, β=0.1828, q=5.04×10⁻⁴ | `analysis_results_v3.csv`, `verification_fdr_independent12.csv` | same as above |
| Comtrade gross imports: n=72, ρ=−0.019 (null); 1995/2010/2022 windows | `comtrade_asbestos_imports.csv`, `asbestos_analysis_results.csv`, `audit_M5_uvi_windows.csv`(UVI) / `analyze_asbestos.py` | `python analyze_asbestos.py` |
| SEV positive in 72-country subset (ρ=0.713); reversal only in very-high-HDI (n=34, ρ=−0.430) | `audit_M1_intersection.csv`, `audit_M1_within_strata.csv` | `python audit_M1_within_strata.py` |
| Zero-ASIR distribution: 45.5% / 51.4% / 19.0% / 6.5% by HDI | `R7/mesothelioma_zero_distribution.csv` | `python R7/review7_recompute.py` |

## 2. Stratified results (Table 3 / Results 3.4)

| Reported value | Source file | How to reproduce |
|---|---|---|
| All four HDI strata for the 4 confirmatory pairs (n, ρ, p) | `analysis_stratified_v3.csv` | `python run_analysis_v3.py` |
| BY and cluster-reduced FDR sensitivity | `R7/fdr12_bh_by_cluster.csv`, `R7/cluster_by_cancer_representative.csv`, `R7/cluster_by_exposure_representative.csv` | `python R7/review7_recompute.py` |
| Stratum-pattern codes (+/0/− per HDI layer) | `R7/stratum_patterns.csv` | same as above |
| Gallbladder–diabetes interaction (F-test p=0.0916; contrast p=0.0222) | `audit_M3_interaction_full_v3.csv` | `python audit_review5_recompute.py` |

## 3. Failure-mode audits (M1–M5)

| Audit | Source file | How to reproduce |
|---|---|---|
| M1 within-strata SEV vs Comtrade; registration quality | `audit_M1_within_strata.csv`, `audit_M1_veryhigh_registration_quality.csv`, `audit_M1_hdi_composition.csv` | `python audit_M1_within_strata.py` |
| M2 jackknife and top-fraction leverage | `audit_M2_jackknife.csv`, `audit_M2_jackknife_pvalues.csv`, `audit_M2_top15.csv` | `python audit_review5_recompute.py` |
| M3 Fisher z and interaction | `audit_M3_fisher_z.csv`, `audit_M3_interaction_full_v3.csv` | `python audit_review5_recompute.py` |
| M4 PAF decomposition (internal consistency) | `audit_M4_paf_decomposition.csv` | `python audit_review5_recompute.py` |
| M5 NASA CERES four-window UVI | `audit_M5_uvi_windows.csv`, `nasa_ceres_uvi_windows.csv` | `python audit_review5_recompute.py` |
| Zero-Kendall tie checks | `audit_M7_zero_kendall.csv` | `python audit_review5_recompute.py` |

## 4. R3 review-triggered reanalyses (final round)

| Reported value | Source file | How to reproduce |
|---|---|---|
| Latitude adjustment: UVI β −1.4264 → −1.302 | `R3/A_melanoma_latitude.csv`, `R3/revision3_results.txt` | `python R3/revision3_analysis.py` |
| Two-part zero model: HDI OR=205.5, SEV OR=1.249 | `R3/B_two_part.csv` | same as above |
| Size-invariant 10% tail rule with joint leverage and TOST | `R3/D_kaposi_size_invariant.csv` | same as above |
| Suppression bootstrap Δβ=+0.0086 (95%CI 0.0006–0.0171) | `R3/revision3_results.txt` | same as above |
| SEV per-IQR β=0.3454, per-SD β=0.5554 | `R3/revision3_results.txt` | same as above |
| Figure 1 specification display | `R3/Figure1_panelA.csv`, `R3/Figure1_panelB.csv`, `R3/Figure1_panelC.csv`, `R3/H_figure1_forest.csv`, `R3/Figure1_specification_curve.png` | `python R3/build_figure1.py` |

All R3 numbers are recomputed from the unchanged official CSVs; no source CSV was modified. The protocol governing these decisions is `supplementary/Additional_file_2_Protocol_S7.md`.

## 5. Integrity checks

- `MANIFEST.csv` (repository root) and `analysis_package/MANIFEST.csv` list every file with its SHA-256 checksum. To verify: `sha256sum -c` (Linux/macOS) or `certutil -hashfile <file> SHA256` (Windows).
- `analysis_package/verification_robustness.md` records the cross-table numeric consistency checks.
- `analysis_package/verification_all_pairs.csv` and `verification_fdr_independent12.csv` contain the full-precision values behind the rounded numbers in the manuscript.

## 6. What is *not* in this repository

Individual-level data, proprietary data, and any value typed by hand. Where a manuscript number is rounded, the full precision is retained in the source CSVs listed above.
