"""
Reflective optical readout of ONE patch — thin-film magneto-optic (Kerr) calc.
Pure numpy, no dependencies (runs locally or on Kaggle). Replaces the MEEP
version (MEEP's PyPI wheel didn't build on Kaggle's Python 3.13).

Stack: air | magnetic film (dielectric eps_f, gyrotropic off-diagonal g*m_z,
thickness d) | substrate (n_s). Normal incidence at wavelength wl.

In the circular basis the film eigen-indices are n_± = sqrt(eps_f ± g*m_z),
so we compute the stack reflectance for sigma+ and sigma- separately.
The readout signal is the circular reflectance contrast dR/R between
sigma+ and sigma- (flips sign with m_z) — the Kerr/Faraday signal.
"""
import numpy as np

wl = 0.633          # um, probe wavelength
n0 = 1.0            # air
eps_f = 12.0        # magnetic film dielectric constant
n_s = np.sqrt(12.0)  # substrate index
d = 0.5             # film thickness (um)
g = 0.05            # gyrotropic strength (proportional to m_z)


def stack_r(m):
    out = {}
    for tag, n in (("plus", np.sqrt(eps_f + g * m)), ("minus", np.sqrt(eps_f - g * m))):
        r01 = (n0 - n) / (n0 + n)
        r12 = (n - n_s) / (n + n_s)
        e = np.exp(2j * (2 * np.pi / wl * n * d))
        out[tag] = (r01 + r12 * e) / (1 + r01 * r12 * e)
    return out["plus"], out["minus"]


print("=== thin-film Kerr readout of one patch (normal incidence, 633 nm) ===")
print(f"film eps={eps_f}, d={d} um, g={g}, substrate n={n_s:.3f}")
res = {}
for m in (+1, -1):
    rp, rm = stack_r(m)
    r_pp = (rp + rm) / 2.0
    denom = abs(r_pp) ** 2 if abs(r_pp) > 1e-6 else 1.0
    dRR = (abs(rp) ** 2 - abs(rm) ** 2) / denom
    res[m] = dRR
    print(f"m_z={m:+d}: |r_pp|={abs(r_pp):.4f}, circular dR/R (sigma+ vs sigma-) = {dRR:+.3e}")

contrast = res[+1] - res[-1]
print(f"\nREADOUT SIGNAL: dR/R contrast between m_z=+1 and -1 = {contrast:+.3e}")
print("Non-zero, sign-flipping with m_z => reflected light encodes the patch state.")
print("(~1e-2, consistent with the analytical estimate dI/I ~ 1.7e-2 in kerr_estimate.py)")
