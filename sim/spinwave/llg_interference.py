"""
Minimal 2D LLG (Landau-Lifshitz-Gilbert) micromagnetic solver.
Same equation mumax3 integrates - used here as a verifiable CPU reference.

Scenario: thin magnetic waveguide. Two RF antennas at opposite ends, driven
in ANTIPHASE, launch counter-propagating spin waves -> standing wave along x.
N readout patches along x report the snapshot transverse magnetization m_y
(what an optical probe pulse samples) = signed value v1..vN.

Run:  python llg_interference.py     -> prints patch values, saves llg_demo.png
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

GPU = False
try:
    import cupy as xp
    xp.zeros(1)  # runtime CUDA check
    GPU = True
except Exception:
    xp = np
    GPU = False

# ---- material: YIG-like ferromagnet (AFM analogue) ----
Ms = 1.4e5            # A/m
A = 3.5e-12           # J/m
alpha = 1e-3
gamma = 1.760859644e11  # rad/(s T)
Bex_coeff = 2 * A / Ms  # T m^2

# ---- grid / time ----
NX, NY = 160, 24
dx = 2e-9
dt = 2e-14
steps = 30000
f = 20e9
w = 2 * np.pi * f
B0 = 5e-3
BiasZ = 0.03


def laplacian(a):
    return (xp.roll(a, 1, 0) + xp.roll(a, -1, 0)
            + xp.roll(a, 1, 1) + xp.roll(a, -1, 1) - 4 * a) / dx**2


ymid = NY // 2
ant1 = xp.zeros((NY, NX)); ant1[ymid - 2:ymid + 2, 5:12] = 1.0            # left
ant2 = xp.zeros((NY, NX)); ant2[ymid - 2:ymid + 2, NX - 12:NX - 5] = 1.0   # right
phi = np.pi  # antiphase -> standing wave with node near center

mx = xp.zeros((NY, NX)); my = xp.zeros((NY, NX)); mz = xp.ones((NY, NX))

N = 8
patch_cols = [int(v) for v in np.linspace(4, NX - 5, N)]

for s in range(steps):
    t = s * dt
    Bx = B0 * xp.sin(w * t) * ant1 + B0 * xp.sin(w * t + phi) * ant2
    Hx = Bex_coeff * laplacian(mx) + Bx
    Hy = Bex_coeff * laplacian(my)
    Hz = Bex_coeff * laplacian(mz) - mz + BiasZ

    cx = my * Hz - mz * Hy
    cy = mz * Hx - mx * Hz
    cz = mx * Hy - my * Hx
    dx_ = my * cz - mz * cy
    dy_ = mz * cx - mx * cz
    dz_ = mx * cy - my * cx
    g = gamma / (1 + alpha**2)
    mx = mx + dt * (-g * (cx + alpha * dx_))
    my = my + dt * (-g * (cy + alpha * dy_))
    mz = mz + dt * (-g * (cz + alpha * dz_))
    n = xp.sqrt(mx * mx + my * my + mz * mz)
    mx /= n; my /= n; mz /= n
    if not bool(xp.all(xp.isfinite(mx))):
        print("unstable at step", s, "- reduce dt")
        break

# readout: snapshot m_y averaged over y, sampled at each patch (signed)
my_np = xp.asnumpy(my) if GPU else np.asarray(my)
mz_np = xp.asnumpy(mz) if GPU else np.asarray(mz)
prof = np.mean(my_np, axis=0)
values = np.array([prof[c] for c in patch_cols])
mx_abs = np.max(np.abs(values))
values = values / mx_abs if mx_abs > 0 else values

print("backend:", "cupy GPU" if GPU else "numpy CPU")
print(f"grid {NX}x{NY}, {steps} steps, f={f/1e9:.0f} GHz, antiphase antennas at both ends")
print("readout patch values (signed snapshot m_y, normalized):")
for i, v in enumerate(values, 1):
    bar = "#" * int(round(abs(v) * 30))
    print(f"  P{i}: {v:+.3f}  {bar}{'(-)' if v < 0 else ''}")

fig, axes = plt.subplots(2, 1, figsize=(9, 6))
axes[0].imshow(mz_np, origin="lower", cmap="RdBu_r", vmin=-1, vmax=1,
               extent=[0, NX * dx * 1e9, 0, NY * dx * 1e9])
axes[0].set_title("m_z snapshot (standing spin-wave pattern)")
axes[0].set_xlabel("x (nm)"); axes[0].set_ylabel("y (nm)")
axes[1].bar(range(1, N + 1), values, color="#d69e2e")
axes[1].axhline(0, color="k", lw=0.8)
axes[1].set_xticks(range(1, N + 1)); axes[1].set_ylim(-1.1, 1.1)
axes[1].set_title("readout patch values v1..vN (snapshot m_y per patch)")
axes[1].set_xlabel("patch"); axes[1].set_ylabel("normalized value")
fig.tight_layout()
fig.savefig("llg_demo.png", dpi=140)
print("saved llg_demo.png")
