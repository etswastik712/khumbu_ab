# Miles et al. (2018) Khumbu thermal profile vs idealised 1D models

Source paper: Miles et al. 2018, Sci. Rep. 8:16825 (uploads/hearth/b2c5ae4e-...).
Write-up (Claude Doc): https://claude.ai/artifact/DNciMFvwmiB7kRvxjZbjtu

## Files
- fig_final_site3_model_comparison.png - ONE summary figure for the PI (code/final_fig.py)
- fig1_observed_vs_models.png - observed Site 3 / Site 2 profiles vs models A, B, C
- fig2_sensitivity_site3.png - Site 3 sensitivity (Ts, G, w, H, u) + RMSE vs emergence velocity
- observed_digitised.csv - OLD digitised values (superseded by raw_data/ and code/obs.py)
- raw_data/ - figshare thermistor records and sensor tables (Miles et al. 2018, doi 10.6084/m9.figshare.7165531.v1)
- model_results.csv - fitted Ts, RMSE, bed state, basal melt, strain/friction heat per site and model
- sensitivity_site3.csv - one-at-a-time sensitivity runs, Model C, Site 3
- code/model.py - 1D steady-state solver (conduction, vertical + horizontal advection, strain + friction heating, Tm cap)
- code/obs.py - digitised observations
- code/run.py - site parameters, model definitions, Ts fitting (prints results)
- code/final_fig.py - makes the summary figure (run after figs.py)
- code/figs.py - makes both figures and the CSVs (writes into this folder)

- SOURCED_PARAMS.md - sourced thickness/speed ranges (Rowan et al. 2015) vs my guesses
- refit_sourced_ranges.csv - Site 3 refit of A/B/C over H = 210-280 m, u = 9-25 m/a
- PROGRESS.md - dated log of what was done, changed and found
- code/extract_undisturbed.py - recomputes undisturbed temperatures from raw_data/

## Re-run
    pip install numpy scipy matplotlib
    cd code && python3 figs.py && python3 final_fig.py && python3 simple_fig.py && python3 explainer_figs.py

Models: A = conduction + geothermal; B = A + vertical advection + strain/friction heating;
C = B + horizontal advection of colder upglacier ice. Guessed parameters (H, u, w, slope, G, dT/dx)
are set in code/run.py SITES.
