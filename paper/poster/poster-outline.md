# Poster outline — "Wave-domain computing with reflective optical readout (AFM magnonic chip)"

36×48 in portrait. Companion: `poster.svg` (open in a browser to preview layout).

## Sections & figure mapping
1. **Title bar** — title, your name, contact, "seeking lab collaboration / competition entry".
2. **Problem** (left top) — magnonic computing loses its energy edge to lossy magnon↔electron transduction at the output. One short paragraph + small diagram of "wave → electrons (lossy)".
3. **Key idea** (left middle) — two-region chip. Figure: `../../block-diagram.svg` (AFM interaction space → reflective patch readout → [v1…vN]).
4. **How it works** (left bottom) — bullets: AFM film, THz spin waves, interferometer + phase shifter = logic; patches reflect probe light, Kerr/birefringence encodes local wave state; camera/photodiodes read all patches at once; no in-chip electron conversion.
5. **Results** (right top) — Figures: `../../sim/spinwave/llg_demo.png` and `../../sim/spinwave/kaggle_out_v2/llg_demo_kaggle.png`. Callouts: patch values `+0.72,+0.09,−0.21,+0.09,+1.00,−0.11,+0.83,−0.47` (Kaggle GPU); Kerr dR/R ≈ 2.1e-2; SNR ≈ 600 (FM reader) vs SNR ≈ 7 (pure AFM Néel) → FM reader for PoC.
6. **Layout** (right middle) — Figure: `../../layout/magnonic_chip_v2.svg`. Callout: 400×120 µm, 16 patches pitch ≈ λ/2, DRC PASS, GDSII in KLayout (`magnonic_chip_v2.gds`).
7. **Why it matters** (right lower) — keeps magnonics' energy advantage; readout is parallel (all patches at once); applications: sensing, one-shot vector/pattern tasks.
8. **Plan / Ask** (bottom) — simulate (done) → YIG Kerr PoC in a lab → transfer to AFM → fabricate; **Ask:** lab time / competition slot / REU.
9. **References** — see `../../refs/literature.md` (AFM magnonics, Néel optical readout, THz excitation, transducer losses).

## Speaker notes (60-second pitch)
"Most wave-based chips still have to convert the wave back into electrons to read it — that conversion eats the energy savings. We keep the wave and read it with light: an AFM film does the computing via interference, and an array of patches reflects a probe beam, each patch giving one number. Our simulation shows the patches reading distinct values, and the optics show a measurable ~2% signal. We have a clean mask layout ready. We're looking for a lab to make the first film."
