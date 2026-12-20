"""
Optical readout of ONE patch with MEEP (FDTD). Run on Kaggle/Colab (Linux GPU/CPU):
    pip install meep      # Linux/mac only (use WSL or Kaggle)
    python patch_readout.py

Model: 2D cell, a magnetic layer with a gyrotropic (Kerr) permittivity
    eps = eps0 * I + i*g*m_z * (off-diagonal xy)
A plane wave reflects off it. We run m_z = +1 and m_z = -1 and take the
difference of reflectance -> the Kerr readout contrast (signal vs patch value).

This is the patch-wise reflective readout: probe light in, reflected signal
encodes the local magnetic state. No electrons involved in the chip.
"""
import numpy as np
import meep as mp

resolution = 40                      # pixels/um
sx, sy = 20.0, 12.0                  # cell size (um)
dpml = 1.0
cell = mp.CellSize(sx, sy, pml_layers=[mp.PML(dpml)])

fcen = 1 / 0.633                     # 633 nm probe
frq = fcen
df = 0.1 * fcen

EPS = 12.0                           # dielectric constant of magnetic layer
THICK = 0.5                          # magnetic layer thickness (um)
G = 0.05                             # gyrotropic strength (proportional to m_z)


def reflected_flux(mz):
    off = 1j * G * mz
    mat = mp.Medium(epsilon_diag=mp.Vector3(EPS, EPS, EPS),
                    epsilon_offdiag=mp.Vector3(off, 0, 0))  # eps_xy
    geom = [mp.Block(center=mp.Vector(0, 0), size=mp.Vector(sx, THICK),
                     material=mat)]
    src = [mp.Source(mp.GaussianSource(frq, fwidth=df),
                     component=mp.Ex,
                     center=mp.Vector(0, sy / 2 - dpml - 1))]
    sim = mp.Simulation(cell_size=cell, geometry=geom, sources=src,
                        default_material=mp.Medium(epsilon=1.0),
                        resolution=resolution)
    refl = sim.add_flux(frq, df, 1,
                        mp.FluxRegion(center=mp.Vector(0, sy / 2 - dpml - 0.5),
                                      size=mp.Vector(sx - 2 * dpml, 0)))
    sim.run(until_after_sources=mp.stop_when_fields_decayed(50, mp.Ex,
                                                            mp.Vector(0, 0), 1e-6))
    return np.array(mp.get_fluxes(refl))


R_up = reflected_flux(+1)
R_dn = reflected_flux(-1)
R0 = (R_up + R_dn) / 2
contrast = (R_up - R_dn) / R0
print(f"reflectance m_z=+1 : {R_up:.6e}")
print(f"reflectance m_z=-1 : {R_dn:.6e}")
print(f"Kerr readout contrast dR/R = {contrast:.3e}  (per unit m_z flip)")
print("Positive contrast => reflected light encodes the patch magnetic state.")
