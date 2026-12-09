# Sourced parameters for the Khumbu models (replacing guesses)

Still guessed (see code/run.py): Site 3 H=240 m, surface speed 15 m/a, emergence 0.5 m/a, slope 0.05; Site 2 H=120 m, 5 m/a, slope 0.025.

## Checked
| Source | Glacier | Useful? | Notes |
|---|---|---|---|
| Thompson et al. 2016, J. Glaciol. 62(233) 467-485 | Ngozumpa (NOT Khumbu) | No | Ablation-area speeds up to ~36 m/a, <5 m/a 7 km from terminus. Different glacier; do not use for Khumbu. |

| Rowan et al. 2015, EPSL 430, 427-438 (whiterose copy: eprints.whiterose.ac.uk/92946/1/RowanEPSL.pdf) | Khumbu | Yes, regional values | Thickness: model mean 210 m on the debris-covered tongue (168 m whole flowline, max 345 m); Gades et al. 2000 radio-echo: 440 +/- 20 m just below the icefall near Base Camp. No value stated at 5,206 m or 4,980 m (figures only: Fig. 3b long profile). Speeds (feature tracking): mean 25 m/a above the icefall base, mean 9 m/a on the tongue (within uncertainty), max 67 m/a; 7-8 m/a typical error. Active ice ends 5.4 km up-glacier of the terminus. No emergence velocity quoted (formula only, Sec. 3.4). |

## To check next
- Quincey et al. 2009, J. Glaciol. 55, 596-606 (Everest-region velocities incl. Khumbu)
- Gades et al. 2000 (Khumbu GPR thickness)

## Reading against my guesses
- Site 3 H = 240 m: consistent with the 210 m tongue mean and the 440 m near Base Camp (Site 3 is in between). Keep 240 m, test 210 m.
- Site 3 speed 15 m/a: between the tongue mean (9) and the above-icefall mean (25). Keep, test 9-25 m/a.
- Site 2 speed 5 m/a: Site 2 is about 5 km from the terminus, near where active ice ends (5.4 km). Plausible; keep.
- Emergence velocity: no published number found. Still a guess (0.5 m/a); the fit itself says roughly 0.3-0.6 m/a.
- These are regional means from the paper's text, not values at the boreholes. Site-specific numbers would have to be read from its figures.

## Refit over these ranges (2026-12-08)
See refit_sourced_ranges.csv and PROGRESS.md entry 6: B always worst; A and C not separable within sensor error.
