# Magnonic Wave-Computing Chip (AFM core) — Concept Design Doc

- **Status:** Concept → feasibility plan
- **Date:** 2026-12-05
- **Domain:** Magnonic (spin-wave) computing, antiferromagnetic (AFM) medium, optical readout
- **Goal:** A chip that computes with THz spin waves and reads the result **optically, without converting the wave to electrons inside the chip.**

---

## 1. The idea in one paragraph

Chips that compute with **spin waves (magnons)** instead of moving electrons lose their energy advantage because the wave must be **transduced to electrons** at the edges — a lossy, power-hungry step. This design avoids that at the output: an **antiferromagnetic (AFM) film** acts as the interaction space where THz spin waves propagate, split and interfere (the interference *is* the logic), and a **reflective optical patch array** reads the local wave state at many points at once. Each patch reflects probe light whose polarization/intensity encodes the wave's local amplitude & phase → a machine-readable vector `[v1, v2, v3, …]`. **No magnon→electron conversion happens inside the chip**; the only boundary is light → detector, off-chip and low-power.

## 2. Why an AFM (not a ferromagnet like YIG)

| Property | Ferromagnet (YIG) | **Antiferromagnet** |
|---|---|---|
| Net magnetization | M ≠ 0 | **M ≈ 0** |
| Stray fields / crosstalk between waveguides | Present | **~none → patches pack densely** |
| Spin-wave frequency | GHz | **THz (much faster processing)** |
| Robustness to external fields | Lower | Higher |
| Easy optical (Kerr) readout | Yes | **Weak** (Kerr scales with M≈0) → see §4 |

So AFM is the better **processing** medium (your point: speed + no crosstalk); we just change *how* we read it.

## 3. Architecture (two regions)

### Region A — AFM interaction space
- Thin AFM film (candidate materials: **NiO**, **FeRh**, **Cr₂O₃** — final choice is an open parameter).
- Patterned into channels / splitters / combiners (e.g., a Mach–Zehnder-like two-arm interferometer). Spin waves interfere → that interference performs the computation. All wave-domain.

### Region B — Reflective optical patch readout (the novel part)
- A row/grid of **patches** over the film where the wave arrives.
- Probe light reflects off each patch; the local AFM order (Néel vector **L**) rotates/changes the reflected polarization (**magneto-optical readout of L**: linear birefringence / dichroism / SHG). Reflected signal → that patch's **value**.
- A camera / photodiode array reads all patches → `[v1, v2, …]`.
- **Practical fallback:** put a thin ferromagnetic "reader" layer on each patch — the AFM wave pumps into the FM, and you read the FM by ordinary Kerr reflection. FM exists only at the readout patches. This keeps the optical, no-conversion output and is the easiest first demo.

## 4. Block diagram

```
   INPUT (one e⁻→magnon point)      AFM INTERACTION SPACE (THz)         OPTICAL PATCH READOUT (no e⁻ conversion)

   ┌──────────┐   ┌───────────────┐   antiferromagnetic film;          ┌──────────────────────┐   probe light ─┐
   │ signal ──┼──▶│ antenna       │   waves split & interfere         │   ┌────┐ ┌────┐     │   │            │   │ reflects │
   └──────────┘   │ launches THz  │──▶ ┌──────┐  ┌─────────┐ ┌───┐   │   │ P1 │ │ P2 │ ... │───┼──▶ patch  ─┼──▶ camera/
                  │ spin waves    │    │ arm1 │─▶│ recombine│▶│out│   │   └────┘ └────┘     │   │            │   │ photodiodes
                  └───────────────┘    └──────┘  └─────────┘ └───┘   │   └──────────────────┘            │ array
                                       (interference = logic)                                        ▼
                                                                                          machine-readable [v1, v2, v3, …]
```

Visual versions: `block-diagram.svg` (open in a browser), `layout/magnonic_chip.svg` + `layout/magnonic_chip.gds` (open the `.gds` in **KLayout**).

## 5. Readout options

| # | Mechanism | e⁻ conversion in chip? | Energy | Difficulty | Verdict |
|---|-----------|---|---|---|---|
| 1 | Write permanent AFM textures from the wave | None | Best | Very hard | Visionary |
| 2 | **Optical readout of Néel vector (birefringence/SHG)** on AFM | None | Good | Moderate-hard (weaker signal) | Target |
| 3 | **Thin FM reader patch + Kerr reflection** | None (optical boundary) | Good | Moderate — easiest demo | **Recommended first PoC** |
| 4 | MTJ / spin-Hall taps | Minimal–yes | OK | Moderate | Fallback |

## 6. Energy argument

Prior art pays to convert the **whole** wave into a **strong electron** signal at the output. Here computation stays in the low-loss AFM wave domain (THz, no stray-field loss), and the output boundary is **distributed, passive, optical**. Only the input needs one electrical→spin-wave transducer. Net: far less transduction → efficiency advantage preserved.

## 7. Tools — what can actually display / build / simulate this

- **Layout / mask drawing (what OpenROAD can't do for us):** **KLayout** (free) — the standard viewer/editor for custom analog/photonic GDSII. Open `layout/magnonic_chip.gds` in KLayout to see the AFM film, waveguides, interferometer and patch array as real mask layers. (SiEPIC plugin if you later do silicon-photonics-style readout.) Diagrams: our SVGs, or draw.io / Inkscape.
- **OpenROAD's real role:** later, for the **CMOS control/IO block** around the magnonic core (a hybrid chip: custom magnonic core + standard digital logic). It is *not* for the wave devices.
- **Simulation (real, not toy):**
  - Spin waves in the AFM: **mumax3** (free, GPU) or **OOMMF** (free, CPU); COMSOL/Ansys if licensed. Free GPU compute: **Kaggle notebooks / Google Colab** (you already have Kaggle CLI) — enough to run mumax3.
  - Optical readout (Kerr/birefringence, cavity patches): **MEEP** (free FDTD) or Lumerical (licensed).
- **Fabrication path (no cleanroom needed to start):** simulate → validate the reflective patch readout on a ferromagnetic film (YIG) in a university lab → transfer to AFM → propose to a lab / enter a competition (IEEE, science fairs) for real fabrication.

## 8. Feasibility roadmap (staged, realistic for a student)

1. **Now, no hardware:** this doc + `block-diagram.svg` + `layout/magnonic_chip.gds` (open in KLayout) + a spin-wave interference model.
2. **Simulation:** mumax3/OOMMF on Kaggle/Colab — show two AFM spin waves interfering and producing distinct per-patch intensities; MEEP for the optical readout of one patch.
3. **Lab PoC:** borrow time on a Kerr microscope with a YIG film to prove the *reflective patch array* concept (readout side), then swap in an AFM film.
4. **Proposal:** one-pager + layout + sim results → university lab / competition for fabrication of the AFM core.

## 9. Honest limitations / open questions

- Plain Kerr is weak on a pure AFM (M≈0) → must read the **Néel vector** optically, or use an FM reader patch. This is the main physics nuance.
- **Input** transduction into an AFM is harder (THz / spin-orbit torque) — still one converter, at the input only.
- Néel-vector optical signals are weaker than FM Kerr → SNR is a real design parameter.
- **Readout bandwidth (quantified 2026-12-21):** with dR/R ≈ 2.1% and 1 mW, SNR ≈ 730 at 1 MHz but only ≈ 23 at 1 GHz, ≈ 7 at 10 GHz, and < 1 at 1 THz; SNR = 10 holds to ≈ 5 GHz. A THz-rate *streaming* optical readout therefore needs resonant/plasmonic/cavity enhancement (~29% contrast or ~190 mW at 1 THz) — or snapshot/lock-in averaging with integration time ≫ 1/bandwidth. The realistic first demonstration is **GHz optical readout**; THz readout is the second-stage goal. Script: `sim/optical/snr_bandwidth.py`.
- Material choice (NiO vs FeRh vs Cr₂O₃), patch count/size, and THz excitation scheme are open.
- Camera snapshot = one-shot pattern result; streaming needs per-patch photodiodes.

## 10. Next steps
- [ ] Open `layout/magnonic_chip.gds` in KLayout; tweak geometry in `layout/make_layout.py`.
- [ ] Run a real spin-wave sim (mumax3 on Kaggle GPU) of the interferometer.
- [ ] Run a MEEP sim of one readout patch.
- [ ] Write the one-page abstract.
- [ ] Pick AFM material and patch count.

## 11. Glossary

- **Magnon / spin wave:** collective ripple of magnetization; carries info in amplitude/phase/frequency.
- **AFM:** antiferromagnet — two sublattices cancel, net M≈0, spin waves at THz, no stray field.
- **Néel vector L:** the staggered (sublattice-difference) order parameter of an AFM — what we read optically.
- **YIG:** yttrium iron garnet — low-loss *ferro*magnet, good for validating the readout first.
- **Transduction:** magnon↔electron conversion — the lossy step this design avoids at the output.
- **Kerr effect:** magnetization rotates reflected light's polarization — our readout mechanism.
- **GDSII:** the mask-layout file format viewed in KLayout.
