import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle
import model as M
from model import solve, Tm
from run import SITES, fit
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'model-explainer') + '/'
INK = '#191919'
INK2 = '#666666'
GRID = '#e6e6e6'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False})
P = SITES['S3']
H = P['H']
o = P['obs']
slope = P['slope']
us = P['us']
ws = P['ws']
dTdx = P['dTdx']
fig, ax = plt.subplots(figsize=(8, 5))
ax.set_xlim(0, 10.8)
ax.set_ylim(0, 6)
ax.axis('off')
ax.add_patch(Rectangle((2.5, 0.8), 5, 4, fc='#dcebfb', ec=INK2, lw=1.2))
ax.text(5, 5.2, 'surface: fixed temperature Ts (fitted)', ha='center', fontsize=10, color=INK)
ax.text(5, 0.45, 'bed: heat in = G (geothermal) + sliding friction; temperature capped at melting point', ha='center', fontsize=9, color=INK)

def arr(x0, y0, x1, y1, c, lw=2.5):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=16, color=c, lw=lw))
arr(3.2, 1.5, 3.2, 4.4, '#f47230')
ax.text(3.35, 3.0, 'vertical advection\nw ≤ 0.5 m/a (B, C)', fontsize=9, color='#b04a14', va='center')
arr(0.9, 3.6, 2.4, 3.6, '#00b894')
ax.text(0.3, 4.0, 'cold ice flows in\nfrom up-glacier (C)', fontsize=9, color='#007a63')
arr(7.6, 3.6, 9.2, 3.6, INK2, 2)
ax.text(8.4, 3.95, 'ice flows on', fontsize=9, color=INK2, ha='center')
arr(5.2, 0.9, 5.2, 1.9, '#d92b2b', 2.5)
ax.text(5.35, 1.35, 'G (A, B, C)', fontsize=9, color='#a11d1d', va='center')
ax.text(5.55, 3.2, 'deformation\nheating (B, C)', fontsize=9, color='#b04a14', va='center')
ax.annotate('', (9.9, 4.8), (9.9, 0.8), arrowprops=dict(arrowstyle='<->', color=INK2))
ax.text(10.05, 2.8, 'depth d (0 to H = 240 m)', rotation=90, ha='left', va='center', fontsize=9, color=INK2)
ax.set_title('What the 1D column at Site 3 contains', loc='left', fontsize=11, color=INK)
fig.savefig(OUT + 'fig_a_schematic.png', dpi=190, bbox_inches='tight')
plt.close(fig)
Ts = -3.79
steps = [('A  conduction + geothermal', dict(strain=False, vert=False, horiz=False, slope=0, us=0), '#257de0', '-'), ('+ vertical advection (w = 0.5 m/a)', dict(strain=False, vert=True, horiz=False, slope=0, us=0), '#8a63d2', '-'), ('+ deformation heating', dict(strain=True, vert=True, horiz=False, slope=slope, us=0), '#7a2f08', '--'), ('+ sliding friction = model B (identical curve:\n    the bed is already at melting point, so\n    the extra heat only melts ice)', dict(strain=True, vert=True, horiz=False, slope=slope, us=us), '#f47230', '-'), ('+ cold inflow = model C', dict(strain=True, vert=True, horiz=True, slope=slope, us=us), '#00b894', '-.')]
fig, ax = plt.subplots(figsize=(7.2, 6))
ax.axhspan(0, 10, color='#f3f3f3', lw=0)
dd = np.linspace(0, H, 100)
ax.plot(Tm(dd), dd, color=INK2, ls=':', lw=1)
for lab, kw, c, ls in steps:
    d, T, info = solve(H, Ts, G=0.06, ws=ws, dTdx=dTdx, **kw)
    ax.plot(T, d, color=c, ls=ls, lw=3.4 if ls == '-' and 'model B' in lab else 2.2, label=lab, zorder=4 if '--' in ls else 3)
ax.plot(o[:, 1], o[:, 0], 'o', ms=6, mfc=INK, mec='white', mew=1, zorder=5, label='Measured (Miles et al. 2018)')
ax.set_ylim(H + 5, 0)
ax.set_xlim(-6.2, 0.3)
ax.grid(color=GRID, lw=0.6)
ax.set_xlabel('Ice temperature (°C)')
ax.set_ylabel('Depth below surface (m)')
ax.set_title('Adding one process at a time, same surface temperature (Ts = −3.79 °C)', loc='left', fontsize=10.5, color=INK)
ax.legend(loc='lower left', fontsize=8.3, frameon=False)
fig.savefig(OUT + 'fig_b_buildup.png', dpi=190, bbox_inches='tight')
plt.close(fig)
d, T, info = solve(H, -3.93, G=0.06, ws=ws, slope=slope, us=us, dTdx=dTdx, strain=True, horiz=True, vert=True)
n = len(d)
tau = M.rho * M.g * slope * d
A = M.A_of_T(np.minimum(T, Tm(d)), d)
epsdot = 2 * A * tau ** 3
u_def = np.array([np.trapezoid(epsdot[i:], d[i:]) for i in range(n)])
ub = max(us / M.SPY - u_def[0], 0)
u = u_def + ub
horiz = np.trapezoid(M.rho * M.c * u * dTdx, d) * 1000.0
vals = [('Geothermal G', 60.0, '#d92b2b'), ('Sliding friction', info['fric'], '#e8833a'), ('Deformation heat', info['strain_flux'], '#e8833a'), ('Cold inflow (horizontal)', -horiz, '#00b894')]
fig, ax = plt.subplots(figsize=(7, 3.8))
for i, (l, v, c) in enumerate(vals):
    ax.barh(i, v, color=c, height=0.55)
    ax.text(v + (2 if v >= 0 else -2), i, f'{v:+.0f}', va='center', ha='left' if v >= 0 else 'right', fontsize=9, color=INK)
ax.axvline(0, color=INK2, lw=0.8)
ax.set_yticks(range(len(vals)))
ax.set_yticklabels([v[0] for v in vals])
ax.invert_yaxis()
ax.set_xlim(-95, 90)
ax.set_xlabel('Heat per m² of glacier, whole column (mW/m²): warming (+) / cooling (−)')
ax.grid(axis='x', color=GRID, lw=0.6)
ax.set_title('Model C at Site 3: what warms and cools the column', loc='left', fontsize=10.5, color=INK)
fig.savefig(OUT + 'fig_c_budget.png', dpi=190, bbox_inches='tight')
plt.close(fig)
print('budget', [(l, round(v, 1)) for l, v, c in vals], 'ub', ub * M.SPY, 'udef0', u_def[0] * M.SPY)
