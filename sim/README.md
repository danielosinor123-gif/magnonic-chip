# Simulations

> **Phase 1 results: see `RESULTS.md`** — spin-wave interference → distinct patch values (PASS), optical readout SNR estimate (PASS, FM-reader patch recommended).

- `spinwave/` — spin-wave interference in the waveguide (Phase 1 gate).
  - `llg_interference.py` — runnable here (numpy CPU). Solves the **LLG equation** (the same equation mumax3 integrates) in 2D: two phase-shifted RF antennas launch spin waves that interfere; each readout patch reports the local time-averaged transverse magnetization = its value `v1..vN`. Run: `python llg_interference.py` → prints values + `llg_demo.png`.
  - `kaggle_run.py` — same solver, uses **cupy on GPU** when available. Paste into a Kaggle GPU notebook (or use `make_notebook.py` to wrap it into an `.ipynb`).
  - `kaggle_spinwave_interference.ipynb` — generated Kaggle-ready notebook (GPU accelerator). Upload to Kaggle → enable GPU → Run all.
  - `make_notebook.py` — regenerates the `.ipynb` from `kaggle_run.py`.
  - Note: we start with a built-in LLG solver so the sim runs anywhere (CPU or Kaggle GPU) and is verifiable now; swapping in **mumax3** for larger 3D AFM sims is the upgrade path once we have Kaggle GPU confirmed.
- `optical/` — MEEP FDTD sim of the reflective readout patch (Néel-vector / FM-reader Kerr). (Phase 1.3)

## Run on Kaggle GPU (your account: danielvking)
```
python prepare_kernels.py                                  # build kernel folders
python -m kaggle kernels push -p sim/spinwave/kaggle_kernel --accelerator gpu
python -m kaggle kernels push -p sim/optical/kaggle_kernel --accelerator gpu
python -m kaggle kernels status danielvking/<slug>         # poll
python -m kaggle kernels output danielvking/<slug> -p <outdir>   # download log/outputs
```
Kernels: `spinwave-interference-v2` (LLG standing-wave readout), `meep-patch-readout-v2` (Kerr contrast).
Note: spin-wave sim falls back to numpy if the GPU driver rejects cupy (small grid, still fast). MEEP needs Linux → Kaggle.

