# AFM Magnonic Chip

**Computing with antiferromagnetic spin-wave interference, read out optically.**

A design + simulation study of a magnonic logic chip that avoids the usual
magnon → electron conversion. Spin waves interfere inside a waveguide to
perform logic; a reflective optical patch array reads the result through
magneto-optical (Kerr / birefringence) contrast, so the output leaves the chip
as light.

**Status:** simulation gate passed (Phase 1), mask layout v2 complete
(Phase 2). No fabricated device yet — this is a reproducible design study,
not a claim of a working chip.

![simulation](https://github.com/danielosinor123-gif/magnonic-chip/actions/workflows/sim.yml/badge.svg)

## Result summary

| Check | Result |
|---|---|
| Spin-wave interference → readable patches | 8 patches read **distinct signed values** (Kaggle 192×32 run: `+0.717, +0.094, −0.206, +0.085, +1.000, −0.107, +0.831, −0.466`) |
| Optical readout contrast | `dR/R ≈ 2.1 × 10⁻²` (~2%) between `m_z = +1` and `−1`, thin-film Kerr transfer-matrix calculation |
| Photodiode SNR (FM reader patch) | `≈ 730` at 1 mW, 633 nm, 1 MHz bandwidth (balanced detection, shot-noise limited) |
| Readout bandwidth | `SNR = 10` up to `≈ 5.3 GHz`; `≈ 23` at 1 GHz, `≈ 7` at 10 GHz, `< 1` at 1 THz |
| Pure AFM Néel-vector readout | `SNR ≈ 7` → ~87× weaker; kept as the v2 target |

| Mask layout v2 | Spin-wave simulation |
|---|---|
| ![layout](docs/layout.png) | ![simulation](docs/spinwave.png) |

## Readout bandwidth

A 2% magneto-optical contrast is easy to detect slowly, but readout speed is the
real constraint. The noise model (shot + transimpedance thermal + laser RIN)
gives:

| Bandwidth | SNR (balanced) | SNR (unbalanced) |
|---|---|---|
| 1 MHz | 731 | 200 |
| 1 GHz | 23.1 | 6.3 |
| 10 GHz | 7.3 | 2.0 |
| 100 GHz | 2.3 | 0.6 |
| 1 THz | 0.7 | 0.2 |

![SNR vs bandwidth](docs/snr_vs_bandwidth.png)

So a **GHz-rate optical readout** is the realistic first demonstration;
THz-rate streaming would need ~29% contrast, ~190 mW of probe power, resonant
enhancement, or long averaging. This is documented as a scope limit, not hidden.
Reproduce with `python sim/optical/snr_bandwidth.py`.

## How it works

1. **Interaction region** — an antiferromagnetic waveguide supports THz spin
   waves. Two antennas driven in antiphase launch counter-propagating waves,
   producing a standing interference pattern. A phase shifter sets the logic
   state; the pattern *is* the computation.
2. **Readout** — a row of thin ferromagnetic "reader" patches samples the
   local magnetization. A reflected laser probe picks up the polar Kerr
   rotation at each patch; a photodiode array / camera converts the reflected
   light into a machine-readable vector `[v1 … vN]`.
3. **No magnon → electron conversion inside the chip.** The only
   light → electron step happens in an external detector.

See [`design-doc.md`](design-doc.md) for the full architecture and
[`layout/REPORT.md`](layout/REPORT.md) for the layout/DRC details.

## Repository layout

```
design-doc.md          architecture, material choices, readout options
block-diagram.svg      system block diagram
layout/                GDSII + SVG mask layouts, DRC report, generator script
sim/spinwave/          2D LLG micromagnetic solver + Kaggle GPU kernel
sim/optical/           thin-film Kerr transfer-matrix, link budget, SNR vs bandwidth
sim/RESULTS.md         Phase 1 gate results and honest limitations
experiment/            first tabletop measurement plan (lock-in / scope readout)
paper/abstract.md      one-page abstract with the measured numbers
refs/literature.md     source papers this design builds on
docs/                  figures used in this README
```

## Quick start

```bash
pip install -r requirements.txt

# 1) spin-wave interference -> per-patch values + llg_demo.png
python sim/spinwave/llg_interference.py

# 2) optical link budget (FM reader vs pure AFM readout)
python sim/optical/kerr_estimate.py

# 3) thin-film Kerr contrast between m_z = +1 and -1
python sim/optical/patch_readout.py

# 4) SNR vs readout bandwidth (shot + thermal + RIN noise)
python sim/optical/snr_bandwidth.py

# 5) regenerate the mask layout
python layout/make_layout.py
```

The LLG solver uses CuPy automatically if a working CUDA device is present,
otherwise NumPy. Same push-to-run setup is available as a Kaggle kernel
(`sim/spinwave/kaggle_kernel/`).

## What is proven — and what is not

**Proven (in simulation):**
- Antiphase excitation produces a standing spin-wave pattern with distinct,
  sign-alternating values at the readout patches.
- A thin-film magneto-optical calculation gives ~2% reflectance contrast
  between opposite magnetization states — well above the photodiode noise
  floor at low bandwidth (SNR ≈ 730 at 1 MHz, ≈ 23 at 1 GHz).
- The readout is bandwidth-limited: SNR = 10 only up to ≈ 5 GHz, and < 1 at
  1 THz with bare 2% contrast. THz-rate readout is a research target, not a
  demonstrated result.

**Not proven yet:**
- The LLG solver is 2D, single-layer and ferromagnet-like. A true
  antiferromagnet needs a two-sublattice LLG (upgrade path: mumax3).
- THz-rate optical readout: requires resonant/plasmonic/cavity contrast
  enhancement or averaging; no photodiode operates at 1 THz (the THz rows in
  the bandwidth table are a scaling argument).
- Optical numbers are analytical / thin-film estimates, not full 3D FDTD.
- No device has been fabricated or measured.

These limitations are documented in [`sim/RESULTS.md`](sim/RESULTS.md).

## Roadmap

1. Two-sublattice AFM LLG (mumax3) to validate THz antiferromagnetic modes.
2. 3D FDTD of the patch array (MEEP / commercial solver) for real contrast.
3. Contrast enhancement (resonant/plasmonic/cavity) to push SNR = 10 from
   GHz toward THz rates — or snapshot/lock-in readout with long integration.
4. Fabrication partner for a first waveguide + patch-array test structure.

## References

The design builds on published work in AFM magnonics, magnon transistors, and
optomagnonics — see [`refs/literature.md`](refs/literature.md).

## Contact

Daniel Osinor Momoh — high-school student researcher
Abuja, FCT, Nigeria · danielosinor123@gmail.com

## License

MIT — see [`LICENSE`](LICENSE).
