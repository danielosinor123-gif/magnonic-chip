"""
Optical readout of ONE patch with MEEP (FDTD). Run on Kaggle/Colab (Linux):
    pip install meep      # Linux/mac only (use WSL or Kaggle)
    python patch_readout.py

Model: 2D cell, magnetic layer with gyrotropic (Kerr) permittivity
    eps = eps0*I + i*g*m_z*(off-diagonal xy)
Plane wave reflects off it. Run m_z=+1 and m_z=-1, take difference of
reflectance -> Kerr readout contrast (signal vs patch value).
"""
import numpy as np
import meep as mp

resolution = 40                      # pixels/um
sx, sy = 20.0, 12.0                  # cell size (um)
dpml = 1.0
cell_size = mp.Vector3(sx, sy)

fcen = 1 / 0.633                     # 633 nm probe (um^-1)
frq = fcen
df = 0.1 * fcen

EPS = 12.0                           # dielectric constant of magnetic layer
THICK = 0.5                          # magnetic layer thickness (um)
G = 0.05                             # gyrotropic strength (proportional to m_z)


def reflected_flux(mz):
    off = 1j * G * mz
    mat = mp.Medium(epsilon_diag=mp.Vector3(EPS, EPS, EPS),
                    epsilon_offdiag=mp.Vector3(off, 0, 0))  # eps_xy
    geom = [mp.Block(center=mp.Vector3(0, 0), size=mp.Vector3(sx, THICK, mp.inf),
                     material=mat)]
    src = [mp.Source(mp.GaussianSource(frq, fwidth=df),
                     component=mp.Ex,
                     center=mp.Vector3(0, sy / 2 - dpml - 1))]
    sim = mp.Simulation(cell_size=cell_size, geometry=geom, sources=src,
                        default_material=mp.Medium(epsilon=1.0),
                        resolution=resolution)
    refl = sim.add_flux(frq, df, 1,
                        mp.FluxRegion(center=mp.Vector3(0, sy / 2 - dpml - 0.5),
                                      size=mp.Vector3(sx - 2 * dpml, 0, mp.inf)))
    sim.run(until_after_sources=mp.stop_when_fields_decayed(50, mp.Ex,
                                                            mp.Vector3(0, 0), 1e-6))
    return np.array(mp.get_fluxes(refl))


R_up = reflected_flux(+1)
R_dn = reflected_flux(-1)
R0 = (R_up + R_dn) / 2
contrast = (R_up - R_dn) / R0
print(f"reflectance m_z=+1 : {R_up:.6e}")
print(f"reflectance m_z=-1 : {R_dn:.6e}")
print(f"Kerr readout contrast dR/R = {contrast:.3e}  (per unit m_z flip)")
print("Positive contrast => reflected light encodes the patch magnetic state.")
