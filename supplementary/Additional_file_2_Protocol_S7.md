# Supplementary S7 — Timestamped analysis protocol

**File generated:** 2026-12-06T10:43:24 (system clock, Asia/Shanghai workspace)
**Manuscript:** Exposure-metric choice and development-stage stratification change ecological conclusions: a prespecified audit of GLOBOCAN 2024 and official data
**Corresponding author:** Ranxi Shu, Shapingba Hospital Affiliated to Chongqing University, Chongqing, China; email: shuranxi@126.com

## 0. Status statement (read this first)

This protocol is a formalisation of the analytic decisions that governed the
submitted audit. The underlying pairings, failure-mode definitions and FDR
family were recorded in the analysis scripts dated 2026-12-03 and 2026-12-04
(`run_analysis_v3.py`, `audit_review5_recompute.py`, `review7_recompute.py`) and
in the earlier response-to-reviewers documents, i.e. before the final extracted
datasets were analysed. This file was written on 2026-12-06T10:43:24 to make those decisions
checkable in one timestamped document. It does **not** claim that a registered
external protocol existed before data access. Decisions added after the first
extraction are marked POST HOC below and in Table 6 of the manuscript; they are
reported rather than hidden.

## 1. Prespecified units, outcomes and exposures

- Unit: country (n=186 in the GLOBOCAN 2024 metadata frame).
- Outcome: both-sexes age-standardised incidence rate (ASIR) per 100,000 from
  IARC GCO canapi v3, GLOBOCAN 2024.
- Exposure families (all official): GBD 2023 summary exposure value; IARC
  infection-attributable fractions; WHO GHO (HIV, smoking, obesity, diabetes,
  physical inactivity, HPV vaccination); NASA CERES all-sky surface UVI;
  UN Comtrade HS2524 gross imports (flowCode=M); World Bank country coordinates.
- Eight cancer–exposure groups P1–P8; twelve confirmatory pairs in the BH-FDR
  family; six PAF rows, the Comtrade stress test and two exploratory pairs
  excluded from confirmatory inference.

## 2. Prespecified estimands and decision rules (S7-01 to S7-11)

| ID | Item | Locked decision |
|---|---|---|
| S7-01 | Estimand | Confirmatory = HDI-adjusted beta with HC3 CI; rho descriptive and not used alone for significance. |
| S7-02 | Multiplicity | BH-FDR over the 12 prespecified pairs, q<0.05; BY and cluster-reduced families as sensitivity only. |
| S7-03 | Failure modes | M1 indicator dependence; M2 tail dependence; M3 reporting freedom; M4 endogenous validation; M5 ascertainment alternative. |
| S7-04 | Evidence layers | Two prespecified exposure layers plus one endogenous consistency screen (PAF), excluded from inference. |
| S7-05 | Audit dimensions | Direction agreement across metrics; across-stratum significance stability; convergence of independent and endogenous indicators. |
| S7-06 | Family | Twelve pairs listed in section 2.3 of the manuscript; the earlier 18-pair run (S2) reported as sensitivity, not substituted. |
| S7-07 | Strata | GLOBOCAN four HDI groups; report n, rho and p in every stratum. |
| S7-08 | Perturbation | Leave-one-country-out jackknife; top-five and top-decile removal reported descriptively. |
| S7-09 | Sensitivity | BY correction and cluster-reduced families (one pair per cancer or exposure). |
| S7-10 | Clarification | M3 treated as reporting freedom, not effect modification; no new pair added. |
| S7-11 | Windows | Four Comtrade windows 1995/2000/2010/2022 prespecified; 2000 designated primary for coverage before extraction. |

## 3. POST HOC additions (review-triggered, all from unchanged official CSVs)

| ID | Addition | Reason | Data status |
|---|---|---|---|
| S7-12a | Size-invariant top-10% rule, joint Fisher-z leverage, TOST equivalence | Reviewer C3/R1-4/R3-5: unequal removal fractions made strata incomparable and "robust" unsupported | Recomputed from `analysis_master_v3.csv` |
| S7-12b | Two-part zero-ASIR sensitivity (logistic selection + ASIR=0.01 floor) | R1-5: outcome-dependent selection after excluding 52 zero ASIRs | Recomputed from `analysis_master_v3.csv` |
| S7-12c | Suppression bootstrap for nasopharynx–smoking | R3-7: "suppression" asserted without a test | Recomputed from `analysis_master_v3.csv`, seed 42, B=5000 |
| S7-12d | Latitude-adjusted melanoma–UVI model | R1-10: latitude available but not adjusted | Recomputed from `analysis_master_v3.csv` |
| S7-12e | Figure 1 specification display | C6/R4-1: no visualisation of analysis-choice sensitivity | Recomputed from official CSVs |
| S7-12f | Table 5 guideline mapping, Table 6 crosswalk | C4/R2-6/R3-1: novelty and prespecification not checkable | Editorial, no new numbers |

All POST HOC items use the same unchanged downloaded CSVs; none adds or removes a
country, a pair or an exposure value. Scripts: `revision3/revision3_analysis.py`
and `revision3/build_figure1.py`, archived with the repository package.

## 4. Reproduction

Run `REPRODUCE.md` in `Supplementary_Data_Release`. Every number in S7-12a-e is
reproduced by `revision3/revision3_analysis.py`; Figure 1 by
`revision3/build_figure1.py`. Random seeds: 42 for the original bootstrap, 42
for the new bootstrap reanalyses.

---
Generated automatically at 2026-12-06T10:43:24. This file is part of the submitted package.
