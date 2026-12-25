# First experiment — optical readout of a spin-wave interference pattern

**Status:** draft for expert feedback (2026-12-25) · not yet run
**Goal:** tabletop proof of the readout principle — *not* a fabricated chip.

## Why this experiment

Qian Song (UC Berkeley) confirmed our bandwidth analysis: "GHz is around the ceiling.
I would try Lock-in or oscilloscope." So the first measurement should read a **held /
repeated** interference pattern with lock-in or averaging, not stream at THz rates.

| Effective bandwidth | SNR (balanced detection) |
|---|---|
| 1 MHz | 731 |
| 1 GHz | 23.1 |
| 10 GHz | 7.3 |
| 1 THz | 0.7 |

(2.08% Kerr contrast, 1 mW @ 633 nm, 0.4 A/W photodiode; see `sim/RESULTS.md` §1.4.)
With lock-in the effective bandwidth is set by the time constant, so SNR grows as
1/√B_eff until technical noise (drift, laser RIN) takes over.

## Setup

1. **Sample** — ferromagnetic film first: YIG (e.g. 50–100 nm on GGG) or a CoFe/Pt reader
   patch. The AFM film is the later stage; plain Kerr is too weak on an AFM.
2. **Excitation** — two microwave antennas / striplines near the film, driven in
   **antiphase** at f (sub-GHz to a few GHz) to launch counter-propagating spin waves
   → standing interference pattern.
3. **Readout** — 633 nm CW laser, ~1 mW, focused on one patch; polarizer + analyzer
   near 45°; photodiode (0.4 A/W) → transimpedance amplifier.
4. **Detection** — photodiode output to a **lock-in** referenced to a low-frequency
   modulation, or to an **oscilloscope** averaging repeated traces.

## Measurement sequence

1. Find the spin-wave resonance of the waveguide (scan drive frequency, monitor
   reflected RF power / diode response).
2. Park the probe on a patch; lock in (or average on scope).
3. Flip the phase of one antenna by 180° — the interference pattern should shift
   (patches swap high/low).
4. Scan the probe across patches to map the standing-wave profile.

## Expected numbers (thin-film estimate)

- Contrast `dR/R ≈ 2.1%` → signal ≈ **8.3 µA** at 1 mW (against 0.4 A/W).
- Noise: shot 11.3 pA/√Hz, thermal 1.3 pA/√Hz, laser RIN 40 pA/√Hz unbalanced
  (cancelled by balanced detection).
- At 1 MHz detection bandwidth: SNR ≈ **731** (balanced) / 200 (single detector).

## Pass / fail

- **PASS:** lock-in signal at a patch **flips sign** (or follows the predicted
  profile) when the relative antenna phase is reversed, at SNR ≥ 10; pattern moves
  with the probe position.
- **Not spin waves:** signal persists when the drive is detuned far from resonance,
  or when the probe is off the film → thermal / electrical crosstalk.

## Open questions for experts

1. Lock-in: modulate the **spin-wave drive** or the **probe laser**?
2. Best modulation frequency / reference scheme for a first run.
3. Scope averaging vs lock-in for a few-GHz pattern.
4. Closest simple test sample + antenna geometry for a university lab.
