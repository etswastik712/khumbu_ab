import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from run import fit, SITES
from model import Tm
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
INK = '#191919'
INK2 = '#666666'
plt.rcParams.update({'font.size': 11, 'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.spines.top': False, 'axes.spines.right': False})
A = fit('S3', 'A')
B = fit('S3', 'B')
o = SITES['S3']['obs']
H = SITES['S3']['H']
fig, ax = plt.subplots(figsize=(6.4, 6.2))
dd = np.linspace(0, H, 100)
ax.plot(Tm(dd), dd, color=INK2, ls=':', lw=1.2)
ax.text(-0.12, 150, 'melting point', rotation=90, color=INK2, fontsize=9, ha='right', va='center')
ax.plot(A[3], A[2], color='#257de0', lw=3, label=f'Best fit: conduction only (error {A[1]:.2f} °C)')
ax.plot(B[3], B[2], color='#f47230', lw=3, ls='--', label=f'Worst fit: with ice flow + heating (error {B[1]:.2f} °C)')
ax.plot(o[:, 1], o[:, 0], 'o', ms=8, mfc=INK, mec='white', mew=1.2, zorder=5, label='Measured (Miles et al. 2018)')
ax.set_ylim(H + 5, 0)
ax.set_xlim(-6, 0.3)
ax.grid(color='#e6e6e6', lw=0.6)
ax.set_xlabel('Ice temperature (°C)')
ax.set_ylabel('Depth below surface (m)')
ax.set_title('Khumbu Glacier, Site 3: measured vs modelled temperature', loc='left', fontsize=11)
ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), frameon=False, fontsize=9.5)
fig.savefig(OUT + 'fig_simple_best_vs_worst.png', dpi=200, bbox_inches='tight')
