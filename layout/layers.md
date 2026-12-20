# Layer map — magnonic_chip_v2 (units: um)

| Layer | Meaning | Color (SVG) |
|-------|---------|-------------|
| 1 | AFM film (whole chip) | green |
| 2 | waveguides: input, Y-splitter, 2 arms, Y-combiner, readout bus | dark green |
| 3 | phase shifter (upper arm, x=150–200) — tunes interference phase | purple |
| 4 | input RF antenna / feed pad | blue |
| 5 | readout patches P1..P16 (3×3 um, pitch 6.25 um) on readout bus | orange |
| 7 | optical window over readout region (probe light / camera opening) | pale yellow, dashed |
| 6 | text labels (SVG only) | black |

Edit geometry in `make_layout.py`, rerun: `python make_layout.py`
Outputs: `magnonic_chip_v2.svg` (browser), `magnonic_chip_v2.gds` (KLayout), `drc_report.txt`.

## v2 geometry summary
- Chip: 400 × 120 um. Waveguide width 3 um.
- Input antenna (layer 4) → input waveguide → Y-splitter (x≈90–110) → two arms separated 40 um (x=110–260), upper arm has a phase shifter (layer 3, x=150–200) → Y-combiner (x≈260–280) → readout bus (x=280–390).
- 16 readout patches on the bus (x=285–385), pitch 6.25 um ≈ λ_sw/2 from the Phase-1 standing-wave sim.
- Optical window (layer 7) over the patch region for the reflective probe.
