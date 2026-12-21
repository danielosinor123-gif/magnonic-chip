# Optical readout simulation (Phase 1.3)

- `kerr_estimate.py` — analytical link budget comparing an FM reader patch
  (Kerr rotation) against pure AFM Néel-vector readout: ΔI/I and photodiode SNR
  at 1 mW, 633 nm, 1 MHz. FM reader ≈ 87× stronger → recommended for the PoC.
- `patch_readout.py` — thin-film transfer-matrix calc: circular reflectance
  contrast `dR/R ≈ ±1.04e-2` for `m_z = ±1`, i.e. ~2.08% between states.
- `snr_bandwidth.py` — SNR vs readout bandwidth (shot + thermal + laser RIN).
  Outputs the table in `../../RESULTS.md` §1.4 and `snr_vs_bandwidth.png`.
  With 2.1% contrast and 1 mW: SNR = 10 up to ≈ 5.3 GHz (balanced detection);
  ≈ 23 at 1 GHz, ≈ 7 at 10 GHz, < 1 at 1 THz. The THz points are a scaling
  argument — no 1 THz photodiode exists.

## Planned
- MEEP 3D FDTD of one patch cavity (contrast enhancement, cavity/plasmonic
  resonances) — the route to THz-rate optical readout.
- Pure AFM Néel-vector readout (birefringence / SHG) — v2 target.
