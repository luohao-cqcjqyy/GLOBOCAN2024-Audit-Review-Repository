# Reproduction steps

1. Install dependencies:
   `pip install pandas numpy scipy statsmodels requests Pillow`

2. (Optional) Refresh raw official downloads:
   `python fetch_gco_data.py`
   `python fetch_iarc_infection_paf.py`
   `python fetch_who_gho.py`
   `python fetch_asbestos.py`
   `python fetch_nasa_uvi.py`
   `python fetch_uvi_windows.py`
   Skip this step to use the retained raw CSVs.

3. Build the master analysis table:
   `python run_analysis_v3.py`

4. Recompute verification tables:
   `python recompute_verification.py`

5. Run failure-mode audits:
   `python audit_M1_within_strata.py`
   `python audit_review5_recompute.py`
   `python audit_review6_registration_quality.py`
   `python audit_comtrade_zero_sensitivity.py`
   `python analyze_asbestos.py`

6. Reviewer-driven R7 outputs (from the repository root):
   `python R7/review7_recompute.py`

Every output CSV is written next to the script that generates it. Scripts use
`Path(__file__).resolve().parent` or `os.path.dirname(os.path.abspath(__file__))`
to locate their directory, so no path editing is needed.


7. R3 review-triggered reanalyses and Figure 1 (from the repository root):
   `python R3/revision3_analysis.py`
   `python R3/build_figure1.py`

   Every number printed in `R3/revision3_results.txt` is generated from the
   retained official CSVs; the same scripts produced Table 2B, Table 5,
   Table 6 and Figure 1 in the manuscript. The protocol is
   `R3/S7_Protocol_timestamped.md`.
