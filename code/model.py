import numpy as np
SPY = 365.25 * 86400
rho, g, c, k = (900.0, 9.81, 2009.0, 2.1)
gamma = 9.8e-08
L = 334000.0

def Tm(d):
    return -gamma * rho * g * d

def A_of_T(T, d):
    Th = T - Tm(d) + 273.15
    Qc = np.where(Th < 263.15, 60000.0, 115000.0)
    return 3.5e-25 * np.exp(-Qc / 8.314 * (1 / Th - 1 / 263.15))

def solve(H, Ts, G=0.06, ws=0.0, slope=0.0, us=0.0, dTdx=0.0, n=401, strain=True, horiz=False, vert=True):
    d = np.linspace(0, H, n)
    dz = d[1] - d[0]
    T = Ts + (Tm(H) - Ts) * d / H
    tau = rho * g * slope * d
    for _ in range(30):
        A = A_of_T(np.minimum(T, Tm(d)), d)
        Q = 2 * A * tau ** 4 if strain else 0 * d
        epsdot = 2 * A * tau ** 3
        u_def = np.array([np.trapezoid(epsdot[i:], d[i:]) for i in range(n)])
        ub = max(us / SPY - u_def[0], 0.0)
        u = u_def + ub
        fric = rho * g * slope * H * ub
        w = ws / SPY * (1 - d / H) if vert else 0 * d
        S = rho * c * u * dTdx if horiz else 0 * d
        src = Q - S
        Tn, info = _solve_with_cap(d, dz, Ts, w, src, G + fric)
        if np.max(abs(Tn - T)) < 1e-05:
            T = Tn
            break
        T = Tn
    info.update(fric=fric * 1000.0, ub=ub * SPY, udef=u_def[0] * SPY, strain_flux=np.trapezoid(Q, d) * 1000.0)
    return (d, T, info)

def _fd(d, dz, Ts, w, src, bc, dirichlet_bed=None):
    n = len(d)
    M = np.zeros((n, n))
    b = np.zeros(n)
    M[0, 0] = 1
    b[0] = Ts
    for i in range(1, n - 1):
        a = k / dz ** 2
        adv = rho * c * w[i] / (2 * dz)
        M[i, i - 1] = a - adv
        M[i, i] = -2 * a
        M[i, i + 1] = a + adv
        b[i] = -src[i]
    if dirichlet_bed is None:
        a = k / dz ** 2
        adv = rho * c * w[-1] / (2 * dz)
        M[-1, -2] = 2 * a
        M[-1, -1] = -2 * a
        b[-1] = -src[-1] - (a + adv) * 2 * dz * bc / k
    else:
        M[-1, -1] = 1
        b[-1] = dirichlet_bed
    return np.linalg.solve(M, b)

def _solve_with_cap(d, dz, Ts, w, src, bc):
    H = d[-1]
    tm = Tm(d)
    T = _fd(d, dz, Ts, w, src, bc)
    if T[-1] < tm[-1] - 1e-06 and np.all(T <= tm + 0.0001):
        return (T, dict(bed='cold', cts=None, Tb=T[-1], melt=0.0))

    def cold(dc_idx):
        dd = d[:dc_idx + 1]
        Tc = _fd(dd, dz, Ts, w[:dc_idx + 1], src[:dc_idx + 1], 0, dirichlet_bed=tm[dc_idx])
        return Tc
    lo, hi = (2, len(d) - 1)
    if np.all(cold(hi) <= tm[:hi + 1] + 0.0001):
        best = hi
    else:
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if np.all(cold(mid) <= tm[:mid + 1] + 0.0001):
                lo = mid
            else:
                hi = mid
        best = lo
    Tc = cold(best)
    T = tm.copy()
    T[:best + 1] = Tc
    qout = k * (Tc[-1] - Tc[-2]) / dz
    melt = max(bc - qout, 0) / (rho * L) * SPY * 1000.0
    return (T, dict(bed='temperate', cts=d[best], Tb=tm[-1], melt=melt))
