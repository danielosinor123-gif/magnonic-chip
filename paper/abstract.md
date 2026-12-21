# Wave-Domain Computing with Reflective Optical Readout: an Antiferromagnetic Magnonic Chip

**One-page abstract — for lab outreach / student competitions (2026-12-05; revised 2026-12-21 with readout bandwidth analysis)**
Author: Daniel Osinor Momoh — high-school student researcher · Abuja, FCT, Nigeria · danielosinor123@gmail.com
Seeking: university lab collaboration · REU/SURF · competition entry

---

## Abstract

Magnonic devices compute with **spin waves instead of moving charge**, which in principle avoids Joule heating — but their energy advantage is lost at the edges, where the wave must be **transduced to electrons** (lossy, power-hungry). We propose keeping the computation in the wave domain and reading the result **optically, without converting the wave to electrons**.

The chip has two regions. **(1) An antiferromagnetic (AFM) interaction space:** a thin AFM film in which **THz spin waves** propagate along patterned waveguides and **interfere** (an interferometer with a phase shifter); the interference performs the logic. AFMs have ~zero stray field, so waveguides and logic pack densely. **(2) A reflective patch readout array:** probe light reflects off an array of patches above the waveguide; the local magnetic order (a thin ferromagnetic reader layer read by the **Kerr effect**, or the AFM Néel vector via birefringence) rotates the reflected polarization, so **each patch returns its own value** → a machine-readable vector `[v1 … vN]`. Only the input needs one electrical→spin-wave transducer; the output is distributed, passive, and optical.

**Evidence (simulation + layout).** A 2D LLG micromagnetic solver (the same equation mumax3 integrates; run locally and on Kaggle GPU) shows two antiphase antennas producing a standing spin wave whose patches read **distinct signed values** (Kaggle 192×32 run: `+0.72, +0.09, −0.21, +0.09, +1.00, −0.11, +0.83, −0.47, …`). A thin-film Kerr transfer-matrix calc gives a readout contrast **dR/R ≈ 2.1×10⁻²** that flips sign with magnetization; the optical link budget gives **SNR ≈ 700** (1 mW @ 633 nm, 1 MHz) for an FM reader patch (≈87× stronger than a pure AFM Néel readout, which is the v2 target). A **400×120 µm mask layout** (16 patches, pitch ≈ λ/2, interferometer + phase shifter, optical window) is DRC-clean and ready as GDSII in KLayout.

**Readout bandwidth (honest scope).** A noise analysis (shot + thermal + laser RIN) shows the 2% contrast is bandwidth-limited: SNR falls as 1/√B — **≈ 730 at 1 MHz, ≈ 23 at 1 GHz, ≈ 7 at 10 GHz, < 1 at 1 THz**; SNR = 10 holds up to **≈ 5 GHz** with balanced detection. So the realistic first target is a **GHz optical readout demonstration**; THz-rate readout requires resonant/plasmonic enhancement or long averaging, and is framed as the second-stage goal, not a claim.

This preserves magnonics' energy advantage and makes readout inherently **parallel** (all patches at once) — suited to pattern/vector tasks (sensing, one-shot transforms).

**Keywords:** magnonics · antiferromagnet · THz spin waves · Kerr readout · wave computing · energy-efficient computing

## Attachments with this abstract
Mask-layout image · spin-wave simulation figure

Full design document, GDSII layout, code and simulation results:
https://github.com/danielosinor123-gif/magnonic-chip

## Ask
Lab time (Kerr microscope + film deposition) to first validate the **reflective patch array** on a YIG film, then transfer to an AFM film — or a competition/REU slot to fabricate and measure the first AFM magnonic readout chip.
