import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from run import run, fit, rmse, SITES
from model import Tm
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
COL = {'A': '#257de0', 'B': '#f47230', 'C': '#00b894'}
LS = {'A': '-', 'B': '--', 'C': '-.'}
LAB = {'A': 'A: conduction + geothermal', 'B': 'B: + vertical advection + strain/friction heating', 'C': 'C: B + horizontal advection of colder ice'}
INK = '#191919'
INK2 = '#666666'
GRID = '#e6e6e6'
plt.rcParams.update({'font.size': 9, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False})
res = {}
for s in SITES:
    for m in 'ABC':
        res[s, m] = fit(s, m)
fig, axs = plt.subplots(1, 2, figsize=(10, 5.2), gridspec_kw=dict(width_ratios=[1.25, 1]))
for ax, s, title in [(axs[0], 'S3', 'Site 3 (5,206 m a.s.l., H ≈ 240 m)'), (axs[1], 'S2', 'Site 2 (4,980 m a.s.l., H ≈ 120 m)')]:
    H = SITES[s]['H']
    ax.axhspan(0, 10, color='#f3f3f3', lw=0)
    ax.text(0.98, 0.995, 'seasonal layer (excluded from fit)', transform=ax.transAxes, fontsize=7, color=INK2, va='top', ha='right')
    dd = np.linspace(0, H, 200)
    ax.plot(Tm(dd), dd, color=INK2, lw=1, ls=':', label='Pressure-melting point')
    for m in 'ABC':
        Ts, e, d, T, info = res[s, m]
        ax.plot(T, d, color=COL[m], lw=2, ls=LS[m], label=f'{LAB[m]}  (Ts={Ts:.1f} °C, RMSE {e:.2f} °C)')
    o = SITES[s]['obs']
    ax.errorbar(o[:, 1], o[:, 0], xerr=0.05, fmt='o', ms=6, mfc=INK, mec='white', mew=1, ecolor=INK, elinewidth=1, capsize=0, zorder=5, label='Observed (Miles et al. 2018, Fig. 3)')
    ax.set_ylim(H + 20 if s == 'S3' else H, 0)
    ax.set_xlabel('Ice temperature (°C)')
    ax.set_ylabel('Depth below surface (m)')
    ax.set_title(title, loc='left', fontsize=10, color=INK)
    ax.grid(color=GRID, lw=0.6)
axs[0].axhline(254, color=INK2, lw=0.8, ls=(0, (4, 3)))
axs[0].text(-5.7, 250, 'linear fit to data reaches Tm at 254 m', fontsize=7, color=INK2)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower left', bbox_to_anchor=(0.01, -0.13), ncol=2, fontsize=7.5, frameon=False)
axs[1].set_xlim(-2, 0.1)
fig.suptitle('Khumbu Glacier borehole temperatures vs idealised 1D steady-state profiles', x=0.01, ha='left', fontsize=11, color=INK)
fig.tight_layout()
fig.savefig(OUT + 'fig1_observed_vs_models.png', dpi=200, bbox_inches='tight')
TsA = res['S3', 'A'][0]
TsC = res['S3', 'C'][0]
ramp = ['#84b9f3', '#338ced', '#2370cd', '#0f4a96']
sens = [('Ts', 'Surface ice temp. Ts (°C)', [TsC - 1, TsC - 0.5, TsC, TsC + 0.5], 'C'), ('G', 'Geothermal flux G (mW m⁻²)', [20, 30, 60, 100], 'C'), ('ws', 'Emergence velocity w_s (m a⁻¹)', [0, 0.5, 1, 2], 'C'), ('H', 'Ice thickness H (m)', [200, 240, 280, 320], 'C'), ('us', 'Surface speed u_s (m a⁻¹)', [5, 15, 25, 40], 'C')]
fig, axs = plt.subplots(2, 3, figsize=(11, 7.5))
axs = axs.ravel()
rows = []
o = SITES['S3']['obs']
for ax, (p, lab, vals, m) in zip(axs, sens):
    for v, cc in zip(vals, ramp):
        kw = {} if p == 'Ts' else {p: v / 1000.0 if p == 'G' else v}
        Ts = v if p == 'Ts' else TsC
        d, T, info = run('S3', m, Ts, **kw)
        e = rmse('S3', d, T)
        vs = f'{v:.2f}' if p == 'Ts' else f'{v:g}'
        ax.plot(T, d, color=cc, lw=2, label=f'{vs}  (RMSE {e:.2f})')
        rows.append((p, vs, e, info['Tb'], info['bed'], info['cts'], info['melt']))
    ax.errorbar(o[:, 1], o[:, 0], xerr=0.05, fmt='o', ms=5, mfc=INK, mec='white', mew=0.8, ecolor=INK, elinewidth=1, zorder=5)
    dd = np.linspace(0, 320, 100)
    ax.plot(Tm(dd), dd, color=INK2, lw=1, ls=':')
    ax.set_ylim(320, 0)
    ax.set_xlim(-6, 0.2)
    ax.grid(color=GRID, lw=0.6)
    ax.set_title(lab, loc='left', fontsize=9, color=INK)
    ax.legend(fontsize=7, frameon=False, loc='lower left')
    ax.set_xlabel('T (°C)')
    ax.set_ylabel('Depth (m)')
ax = axs[5]
ws = np.linspace(0, 2, 11)
for m in 'BC':
    e = [fit('S3', m, ws=w)[1] for w in ws]
    ax.plot(ws, e, color=COL[m], lw=2, ls=LS[m], marker='o', ms=4, label=f'Model {m} (Ts refitted)')
ax.axhline(0.05, color=INK2, lw=0.8, ls=':')
ax.text(1.98, 0.06, 'thermistor accuracy ±0.05 °C', fontsize=7, color=INK2, ha='right')
ax.set_xlabel('Emergence velocity w_s (m a⁻¹)')
ax.set_ylabel('RMSE vs observed (°C)')
ax.grid(color=GRID, lw=0.6)
ax.set_title('How much upward flow does the profile allow?', loc='left', fontsize=9, color=INK)
ax.legend(fontsize=7.5, frameon=False)
fig.suptitle('Site 3 sensitivity, Model C (one parameter varied, others at baseline; Ts not refitted except panel f)', x=0.01, ha='left', fontsize=10, color=INK)
for a, l in zip(axs, 'abcdef'):
    a.text(-0.12, 1.04, l, transform=a.transAxes, fontweight='bold', fontsize=10)
fig.tight_layout()
fig.savefig(OUT + 'fig2_sensitivity_site3.png', dpi=200, bbox_inches='tight')
with open(OUT + 'model_results.csv', 'w') as f:
    f.write('site,model,Ts_fitted_C,rmse_C,bed,cts_depth_m,basal_melt_mm_per_a,strain_heat_mW_m2,friction_heat_mW_m2,u_def_m_per_a,u_b_m_per_a\n')
    for (s, m), (Ts, e, d, T, i) in res.items():
        f.write(f"{s},{m},{Ts:.2f},{e:.3f},{i['bed']},{i['cts']},{i['melt']:.1f},{i['strain_flux']:.1f},{i['fric']:.1f},{i['udef']:.1f},{i['ub']:.1f}\n")
with open(OUT + 'sensitivity_site3.csv', 'w') as f:
    f.write('parameter,value,rmse_C,T_bed_C,bed_state,cts_depth_m,basal_melt_mm_per_a\n')
    for r in rows:
        f.write(f'{r[0]},{r[1]},{r[2]:.3f},{r[3]:.2f},{r[4]},{r[5]},{r[6]:.1f}\n')
with open(OUT + 'observed_digitised.csv', 'w') as f:
    f.write('site,depth_m,T_C\n')
    for s, a in [('S3', SITES['S3']['obs']), ('S2', SITES['S2']['obs'])]:
        for dp, t in a:
            f.write(f'{s},{dp},{t}\n')
    f.write('S1,5.0,-0.469\n')
print(open(OUT + 'model_results.csv').read())
print(open(OUT + 'sensitivity_site3.csv').read())
