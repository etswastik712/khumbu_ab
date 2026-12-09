import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from run import run, fit, rmse, SITES
from model import Tm
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
COL = {'A': '#257de0', 'B': '#f47230', 'C': '#00b894'}
LS = {'A': '-', 'B': '--', 'C': '-.'}
MK = {'A': 'o', 'B': 's', 'C': '^'}
INK = '#191919'
INK2 = '#666666'
GRID = '#e6e6e6'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False})
NAME = {'A': 'A  Conduction + geothermal (no flow)', 'B': 'B  + vertical advection + strain & friction heating', 'C': 'C  B + horizontal advection of cold up-glacier ice'}
res = {m: fit('S3', m) for m in 'ABC'}
o = SITES['S3']['obs']
ob = o[o[:, 0] > 10]
fig = plt.figure(figsize=(12, 6.6))
gs = fig.add_gridspec(1, 3, width_ratios=[1.35, 0.85, 1.1], wspace=0.32)
ax = fig.add_subplot(gs[0])
H = SITES['S3']['H']
ax.axhspan(0, 10, color='#f3f3f3', lw=0)
ax.text(0.98, 0.995, 'seasonal layer (not fitted)', transform=ax.transAxes, fontsize=7, color=INK2, ha='right', va='top')
dd = np.linspace(0, H, 100)
ax.plot(Tm(dd), dd, color=INK2, lw=1, ls=':')
ax.text(Tm(60) - 0.05, 60, 'melting point', rotation=90, fontsize=7, color=INK2, ha='right', va='center')
for m in 'ABC':
    Ts, e, d, T, i = res[m]
    ax.plot(T, d, color=COL[m], lw=2.4 if m == 'A' else 2, ls=LS[m], label=f'{NAME[m]}\n     RMSE {e:.2f} °C, fitted Ts {Ts:.1f} °C')
ax.errorbar(o[:, 1], o[:, 0], xerr=0.05, fmt='o', ms=6, mfc=INK, mec='white', mew=1, ecolor=INK, elinewidth=1, zorder=5, label='Observed, Site 3 (Miles et al. 2018)')
ax.set_ylim(H + 5, 0)
ax.set_xlim(-6, 0.2)
ax.grid(color=GRID, lw=0.6)
ax.set_xlabel('Ice temperature (°C)')
ax.set_ylabel('Depth below surface (m)')
ax.set_title('a  Observed vs modelled profile (H ≈ 240 m)', loc='left', fontsize=10, color=INK)
ax.legend(loc='upper center', bbox_to_anchor=(0.62, -0.11), fontsize=7.5, frameon=False, ncol=1)
ax = fig.add_subplot(gs[1])
ax.axvspan(-0.05, 0.05, color='#eeeeee', lw=0)
ax.text(0.07, 1, '±0.05 °C\nthermistor\naccuracy', fontsize=7, color=INK2, ha='left', va='top')
ax.axvline(0, color=INK2, lw=0.8)
for m in 'ABC':
    Ts, e, d, T, i = res[m]
    r = np.interp(ob[:, 0], d, T) - ob[:, 1]
    ax.plot(r, ob[:, 0], color=COL[m], ls=LS[m], lw=1.5, marker=MK[m], ms=7, mec='white', mew=1, label=f'{m}  RMSE {e:.2f} °C')
ax.set_ylim(140, 0)
ax.set_xlim(-1.25, 0.9)
ax.grid(color=GRID, lw=0.6)
ax.set_xlabel('Model − observed (°C)')
ax.set_ylabel('Depth (m)')
ax.set_title('b  Misfit at each thermistor', loc='left', fontsize=10, color=INK)
ax.legend(fontsize=7.5, frameon=False, loc='upper left', bbox_to_anchor=(0, 0.955))
import csv
rows = list(csv.DictReader(open(OUT + 'sensitivity_site3.csv')))
lab = {'ws': 'Emergence velocity w\n0 – 2 m/a', 'us': 'Surface speed u\n5 – 40 m/a', 'H': 'Ice thickness H\n200 – 320 m', 'Ts': 'Surface ice temp. Ts\n±0.5 – 1 °C', 'G': 'Geothermal flux G\n20 – 100 mW/m²'}
base = res['C'][1]
order = ['ws', 'us', 'H', 'Ts', 'G']
ax = fig.add_subplot(gs[2])
for k, p in enumerate(order):
    v = [float(r['rmse_C']) for r in rows if r['parameter'] == p]
    ax.barh(k, max(max(v) - base, 0.012), left=base, height=0.55, color='#2370cd')
    ax.text(max(v) + 0.03, k, f'{max(v):.2f}', va='center', fontsize=8, color=INK)
ax.axvline(base, color=INK2, lw=0.8, ls=':')
ax.text(base + 0.02, -0.55, f'baseline fit {base:.2f}', fontsize=7, color=INK2, va='bottom')
ax.set_yticks(range(len(order)))
ax.set_yticklabels([lab[p] for p in order], fontsize=8)
ax.set_xlim(0, 1.9)
ax.set_ylim(len(order) - 0.4, -0.9)
ax.set_xlabel('Worst RMSE over tested range (°C)')
ax.grid(axis='x', color=GRID, lw=0.6)
ax.set_title('c  Sensitivity of Model C (one at a time)', loc='left', fontsize=10, color=INK)
eA, eB, eC = [res[m][1] for m in 'ABC']
fig.suptitle('Khumbu Glacier Site 3: the measured profile is conduction-like. Flow models fit only if cold-ice inflow offsets upward advection and strain heating', x=0.01, ha='left', fontsize=11, color=INK, y=1.0)
fig.text(0.01, -0.2, f"Best fit: A (RMSE {eA:.2f} °C), within thermistor accuracy, with Ts ≈ MAAT and the bed at the melting point (~240 m). C fits almost as well ({eC:.2f} °C), so flow is consistent with the data only when horizontal cold-ice advection is included.\nB fails ({eB:.2f} °C): upward advection and strain heating bend the profile, and it would need Ts = {res['B'][0]:.1f} °C, about 2 °C below MAAT. All models put the bed at Tm, with at most a few metres of temperate ice.\nData digitised from Miles et al. (2018) Fig. 3. H, u, w and slope are estimates. 1D steady state, Ts fitted to thermistors below 10 m.", fontsize=8, color=INK2, va='top')
fig.savefig(OUT + 'fig_final_site3_model_comparison.png', dpi=220, bbox_inches='tight')
