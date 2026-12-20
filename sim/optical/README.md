# Optical readout simulation (Phase 1.3)

Use **MEEP** (free FDTD) to simulate one readout patch: probe light reflects off the
magnetic layer and the local magnetization / Neel vector rotates the polarization
(Kerr / birefringence). Goal: estimate the optical signal vs patch value and SNR.

- `patch_readout.py` (to write): MEEP sim of a patch cavity + magneto-optic layer.
- Compare two readout flavors from the design doc:
  1. pure AFM Neel-vector optical readout (birefringence / SHG) — weaker signal
  2. thin FM reader patch + Kerr reflection — stronger, recommended for first PoC
