import numpy as np, json
from model import solve, Tm
from obs import S3, S2
from scipy.optimize import minimize_scalar
SITES = {'S3': dict(obs=S3, H=240.0, slope=0.05, us=15.0, ws=0.5, dTdx=0.0065 * 0.05), 'S2': dict(obs=S2, H=120.0, slope=0.025, us=5.0, ws=0.5, dTdx=0.0065 * 0.025)}
MODELS = {'A': dict(strain=False, vert=False, horiz=False), 'B': dict(strain=True, vert=True, horiz=False), 'C': dict(strain=True, vert=True, horiz=True)}

def run(site, model, Ts, **over):
    p = dict(SITES[site])
    p.update(over)
    m = MODELS[model]
    us = p['us'] if m['strain'] else 0.0
    return solve(p['H'], Ts, G=p.get('G', 0.06), ws=p['ws'], slope=p['slope'] if m['strain'] else 0.0, us=us, dTdx=p['dTdx'], **m)

def rmse(site, d, T):
    o = SITES[site]['obs']
    o = o[o[:, 0] > 10]
    return np.sqrt(np.mean((np.interp(o[:, 0], d, T) - o[:, 1]) ** 2))

def fit(site, model, **over):
    f = lambda Ts: rmse(site, *run(site, model, Ts, **over)[:2])
    r = minimize_scalar(f, bounds=(-8, -0.3), method='bounded')
    d, T, info = run(site, model, r.x, **over)
    return (r.x, r.fun, d, T, info)
if __name__ == '__main__':
    for s in SITES:
        for m in MODELS:
            Ts, e, d, T, info = fit(s, m)
            print(s, m, 'Ts=%.2f rmse=%.3f' % (Ts, e), {k: round(v, 2) if isinstance(v, float) else v for k, v in info.items()})
