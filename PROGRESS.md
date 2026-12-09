# Progress log: Miles et al. (2018) Khumbu thermal profile vs 1D models

Append one entry per step: date, what was done, what changed, result.
Write-up doc: https://claude.ai/artifact/DNciMFvwmiB7kRvxjZbjtu

## 2026-12-08 (entry 1): first full pass
**Done**
- Identified the paper: Miles et al. 2018, Sci. Rep. 8:16825 (uploaded PDF).
- Digitised undisturbed temperatures from Fig. 3 (400 dpi marker centroids; depths from thermistor names). figshare was blocked.
- Built 1D steady-state models (code/model.py): A conduction + geothermal; B + vertical advection + strain/friction heating; C = B + horizontal advection of cold ice. Tm cap at the bed.
- Fitted surface ice temperature Ts to thermistors below 10 m. One-at-a-time sensitivity on Site 3 (Ts, G, w, H, u).
- Made figures, CSVs, a Claude Doc write-up, a final multi-panel figure and a simple best-vs-worst figure.

**Changed / files** (all in notes/miles-thermal/)
- code/: model.py, obs.py, run.py, figs.py, final_fig.py, simple_fig.py
- fig1_observed_vs_models.png, fig2_sensitivity_site3.png, fig_final_site3_model_comparison.png, fig_simple_best_vs_worst.png
- observed_digitised.csv, model_results.csv, sensitivity_site3.csv, README.md

**Parameters (GUESSED, not sourced)**: Site 3 H=240 m (read from Miles Fig. 4), slope 0.05, surface speed 15 m/a, emergence 0.5 m/a, G=60 mW/m2, dT/dx = 0.0065 x slope. Site 2: H=120 m, slope 0.025, speed 5 m/a.

**Result**
- Digitising check: linear fit reaches Tm at 254 m (Site 3; paper 255 m) and 33 m (Site 2; paper 31 m).
- Site 3 RMSE: A 0.05 C (best, Ts -3.8), C 0.08 C, B 0.54 C (worst, needs Ts -5.6).
- Site 2: all models 0.13-0.14 C, indistinguishable; none fits the shallow reversal.
- Sensitivity (Model C worst RMSE): w 1.61, u 1.61, H 1.29, Ts 0.47, G 0.08 (G only changes basal melt).
- Bed at/near Tm in every run; at most a few metres of temperate ice at Site 3.

## Planned (background, light steps, spaced out)
1. ~08:04 UTC: find sourced ice thickness / speed / emergence values -> SOURCED_PARAMS.md
2. +3 h: rerun with sourced values, compare RMSE and best model
3. +6 h: update README and the doc

## 2026-12-08 (entry 2): PI questions (first point, data link, residual pattern, top boundary condition)
**Done**: residual analysis of Site 3 vs the straight-line fit below 10 m; re-read the paper's data statement and surface-temperature wording; retried figshare (still blocked from this environment, both curl and fetch).
**Changed**: no model or parameter changes.
**Result**
- Linear fit below 10 m: slope 0.0136 C/m, intercept -3.67 C. RMS residual 0.016 C (deep points).
- The 4.7 m thermistor sits +0.58 C above the line; every point from 24.6 m down is within +/-0.03 C.
- Interval gradients 0.0117 (34 m) -> 0.0142-0.0156 (70-100 m) -> 0.0128 (117 m): change ~0.003 C/m is smaller than the ~0.004 C/m gradient error from +/-0.05 C sensor accuracy, so no significant curvature. Quadratic term 1e-5 C/m2 (negligible).
- Data link: doi:10.6084/m9.figshare.7165531.v1 (stated in the paper's Data Availability). Not reachable from here; needs manual download to replace the digitised values.
- Top boundary condition in my models: constant Ts, fitted to thermistors below 10 m (Ts = -3.8 C). NOT an AWS 2 m air temperature series. The paper's MAAT comes from a 1994-2013 lapse rate up the Khumbu valley (Fig. 4 caption). Debris layer not modelled.

## 2026-12-08 (entry 3): real thermistor data swapped in
**Done**: john supplied the figshare zip (7165531). Copied the 6 CSVs to raw_data/. Recomputed undisturbed temperatures with the paper's method (min 1 h running mean at night, last 7 days; S3_4.7 / S2_2.6 use the freezing-curve minimum before the seasonal rise). Reran models and regenerated all figures and CSVs. Added code/extract_undisturbed.py.
**Changed**: code/obs.py now holds raw-data values (was digitised). Doc "Data" paragraph updated.
**Result**
- Digitised vs raw: differences <= 0.02 C for every sensor below 10 m (mostly <0.01).
- Site 3 RMSE: A 0.052 (Ts -3.79), C 0.084 (Ts -3.93), B 0.539 (Ts -5.65). Site 2: A 0.136, B 0.129, C 0.134. Conclusions unchanged.
- S3_4.7 raw record: -3.05 C (late June) rising to about -2.33 C by late Oct (+0.7 C seasonal rise); Aug-Sep missing. Its June value is +0.56 C above the linear fit extrapolated from below 10 m; October value would be +1.25 C above it.
- Deep sensors are stable: trends over the last 14 days within +/-0.0006 C/day.

## 2026-12-08 (entry 4): background step 1, sourcing thickness and speed
**Done**: opened one candidate source (Thompson et al. 2016).
**Changed**: created SOURCED_PARAMS.md. No model, figure or parameter changes.
**Result**: that paper is about Ngozumpa, not Khumbu, so no value taken. Parameters are still the guessed ones. Next: check Rowan 2015 / Quincey 2009 / Gades 2000.

## 2026-12-08 (entry 5): background step 1b, Rowan et al. 2015
**Done**: opened one Khumbu source (Rowan et al. 2015 EPSL, whiterose copy).
**Changed**: SOURCED_PARAMS.md filled in. No model/parameter changes yet.
**Result**: sourced thickness 210 m (tongue mean model) to 440 m (near Base Camp, Gades 2000); speeds 9 m/a (tongue) to 25 m/a (above icefall base). My guesses (H 240 m, u 15 m/a at Site 3; 5 m/a at Site 2) sit inside these ranges. No sourced emergence velocity. Next: refit Model A/B/C over H = 210-280 m and u = 9-25 m/a to see whether the best-fit conclusion holds.

## 2026-12-08 (entry 6): background step 2, refit over sourced ranges (Site 3)
**Done**: refit A, B, C (Ts refitted each time) for H = 210, 240, 280 m and u = 9, 15, 25 m/a, w = 0.5 m/a. Table: refit_sourced_ranges.csv.
**Changed**: no model or parameter changes; new CSV only.
**Result**
- B is always worst: RMSE 0.54-0.60 C in all 9 combinations (needs Ts about -5.6 to -5.8 C). Robust.
- A (no flow) RMSE 0.05 (H 240), 0.07 (H 280), 0.19 (H 210). Best in 6 of 9 combinations.
- C (flow + cold inflow) is best in 3 of 9: 0.06 (H 210, u 25, Ts -3.3), 0.05 (H 280, u 9 or 15, Ts -3.5). In those it beats A by only 0.01-0.03 C, which is inside sensor error (0.05 C).
- So "A fits best" holds at the baseline (H 240, u 15) but is not separable from C within the sourced ranges. The firm result is "B fails; conduction-only or flow-with-cold-inflow both fit". Bed at Tm in all runs.
- Caveat: w = 0.5 m/a is still a guess; A vs C also depends on it.

## 2026-12-08 (entry 7): background step 3, README and doc updated
**Done**: README now lists SOURCED_PARAMS.md, PROGRESS.md, refit_sourced_ranges.csv, raw_data/ and the extraction script. Added a "Refit over sourced ranges" paragraph to the Claude Doc after the Site 2 results paragraph.
**Changed**: README.md, the doc. No model changes.
**Result**: scheduled background steps finished. Still open: a sourced emergence velocity, and an AWS-driven top boundary (needs a station record from john).

## 2026-12-09 (entry 8): model-physics explainer doc
**Done**: new Claude Doc "The three 1D thermal models explained: Khumbu Glacier" (https://claude.ai/artifact/1Q13i2f2g8uGLjsFrpqKcT) with 4 figures; figures in model-explainer/, code in code/explainer_figs.py.
**Changed**: corrected the horizontal-cooling magnitude to 59 mW/m2 (integrating the actual velocity profile; earlier I said ~70 using a uniform 15 m/a) in the first doc.
**Result**: heat budget for Model C at Site 3 (mW/m2): geothermal +60, sliding friction +18, deformation heat +26, cold inflow -59. Sliding friction does not change the profile (bed already at melting point; heat only melts ice).

## 2026-12-09 (entry 9): comment-free code copy
**Done**: made code/ with all scripts stripped of comments and docstrings (parsed and reformatted, behaviour unchanged). Originals kept in code/.
**Result**: run.py in code/ reproduces the same fits (Site 3 A 0.052, B 0.539, C 0.084).
