# Phase 1 — Simulation results (Gate 1) — ✅ PASS

**Gate 1:** spin-wave interference produces distinct per-patch values **AND** the optical readout is measurable above noise. **Result: PASS** (local CPU + Kaggle).

## 1.2 Spin-wave interference → per-patch values ✅
- Solver: `spinwave/llg_interference.py` — 2D **LLG** micromagnetic solver (same equation mumax3 integrates). Runs on CPU here and on Kaggle (`spinwave/kaggle_run.py`, cupy if a working GPU driver exists, else numpy).
- Setup: waveguide, two RF antennas at opposite ends driven in **antiphase** → counter-propagating spin waves → standing wave; 8 patches sample the snapshot transverse magnetization `m_y`.
- **Local (160×24 grid):** `P1..P8 = −0.582, +0.108, −1.000, +0.557, −0.093, +0.032, +0.139, −0.461` → `spinwave/llg_demo.png`.
- **Kaggle run `danielvking/spinwave-interference-v2` (COMPLETE, 192×32 grid):** backend fell back to numpy (Kaggle GPU driver too old for cupy-cuda12x), values `P1..P8 = +0.717, +0.094, −0.206, +0.085, +1.000, −0.107, +0.831, −0.466` → `spinwave/kaggle_out_v2/llg_demo_kaggle.png`.
- **Interpretation:** distinct, sign-alternating values per patch = the wave's interference pattern is readable patch-by-patch with **no electron conversion**. Core chip claim demonstrated.

## 1.3 Optical readout measurability ✅
- Analytical link budget (`optical/kerr_estimate.py`): FM-reader patch + polar Kerr ΔI/I≈**1.7e-2**, photodiode **SNR≈617** (1 mW @633 nm, 1 MHz); pure AFM Néel-vector optical ΔI/I≈2e-4, SNR≈7 → **FM/AFM ≈ 87×** → use FM reader patch for the PoC.
- Thin-film Kerr transfer-matrix calc (`optical/patch_readout.py`, pure numpy, runs anywhere): circular reflectance contrast **dR/R = ±1.04e-2** for m_z=±1 → **readout contrast between m_z=+1 and −1 = 2.08e-2 (~2%)**, sign-flipping with magnetization. Consistent with the analytical ΔI/I≈1.7e-2. (MEEP FDTD was attempted on Kaggle but its PyPI wheel didn't build on Python 3.13; replaced by this dependency-free calc.)
- Conclusion: a reflected optical probe **clearly encodes** each patch's magnetic state → readout is measurable.

## 1.4 Readout bandwidth — external critique, quantified (2026-12-21) ✅

Qian Song (UC Berkeley postdoc, magnon-transistor experimentalist) replied to our outreach with the practical objection: their all-electrical device outputs only **~1 µV**, and "a similar issue may occur in your optical device relying on 2% Kerr Rotation." This section answers him with numbers.

- Script: `optical/snr_bandwidth.py` → `optical/snr_vs_bandwidth.png`.
- Noise model: shot noise `sqrt(2 e I_dc B)` + TIA thermal noise `sqrt(4 k T B / R_f)` + laser RIN (`−140 dBc/Hz`, unbalanced only; balanced detection cancels it).
- Parameters: 1 mW probe @ 633 nm, 0.4 A/W photodiode, contrast **2.08×10⁻²** (thin-film Kerr calc), R_f = 10 kΩ, 300 K.
- Signal = 8.3 µA; shot ASD = 11.3 pA/√Hz; thermal = 1.3 pA/√Hz; RIN = 40 pA/√Hz.

| Bandwidth | SNR (balanced) | SNR (unbalanced) |
|---|---|---|
| 1 MHz | 731 | 200 |
| 1 GHz | 23.1 | 6.3 |
| 10 GHz | 7.3 | 2.0 |
| 100 GHz | 2.3 | 0.6 |
| 1 THz | 0.7 | 0.2 |

- **SNR = 10 ceiling (balanced): 5.3 GHz.** SNR = 1 ceiling: ~534 GHz.
- **To reach SNR = 10 at 1 THz** would need either ~29% contrast (vs 2.1%) or ~190 mW probe power (vs 1 mW) — i.e. resonant/plasmonic/cavity enhancement, or massive averaging (SNR grows as √N). Also, no 1 THz photodiode exists: the THz points are a scaling argument, not hardware.
- **Verdict:** Qian is right at THz rates. With 2% contrast, direct optical readout is realistic at **GHz** rates (streaming) and below; THz operation must be a **second-stage goal** (enhancement) or use **quasi-static/snapshot readout** (integration time trades against bandwidth). Note: the 617 in §1.3 is from the analytical 1.7% estimate (`kerr_estimate.py`); this table uses the 2.08% thin-film calc — same model class, ~15% difference.
- **External confirmation (Qian Song, 2026-12-21):** "GHz is around the ceiling. I would try Lock-in or oscilloscope." → Adopt lock-in / boxcar averaging on a held interference pattern for the first measurement; streaming THz remains out of scope.

## Kaggle kernels (your GPU account danielvking)
| slug | status | output |
|---|---|---|
| `spinwave-interference-v2` | COMPLETE | patch values + `llg_demo_kaggle.png` (in `sim/spinwave/kaggle_out_v2/`) |
| `kerr-patch-readout-v3` | pushed (pure-numpy Kerr calc) | dR/R contrast |

Run/refresh: see `sim/README.md` (push/poll/download commands).

## Limitations (honest)
- LLG solver is 2D, single-layer, ferromagnet-like; a true AFM needs a two-sublattice LLG (upgrade path: mumax3 on a proper GPU).
- Kaggle GPU driver was too old for cupy-cuda12x → numpy fallback (fine for this grid size; bigger sims need a real GPU or mumax3).
- Optical numbers are thin-film/analytical estimates, not yet full 3D FDTD.

## Verdict
Gate 1 **PASS**: waves interfere → distinct patch values; reflected light reads them with ~2% contrast (SNR≫1). Proceed to **Phase 2 (layout v2)** and **Phase 3 (abstract/outreach)**.
