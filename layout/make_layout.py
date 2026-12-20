"""
AFM magnonic chip — mask layout v2 (Phase 2).

Geometry is parameterized (units = micrometers). Patch pitch is tied to the
spin-wave half-wavelength from the Phase-1 sim (standing-wave nodes sampled
every ~patch pitch). Regenerate:  python make_layout.py
Outputs:
  magnonic_chip_v2.svg      browser preview
  magnonic_chip_v2.gds      real mask layout -> open in KLayout
  drc_report.txt            simple DRC-style checks (width/spacing/alignment)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- v2 parameters (um) ----------------
CHIP_W, CHIP_H = 400.0, 120.0
WG_W = 3.0                 # waveguide width
Y0 = CHIP_H / 2.0          # main waveguide centerline (y=60)
IN_X0, SPLIT_X = 28.0, 90.0
ARM_X0, ARM_X1 = 110.0, 260.0
ARM_SEP = 40.0             # arm separation (upper y=80, lower y=40)
PH_X0, PH_X1 = 150.0, 200.0   # phase-shifter segment on upper arm
COMB_X0, OUT_X1 = 260.0, 390.0
N_PATCH = 16
PATCH = 3.0                # patch size (square)
RO_X0, RO_X1 = 285.0, 385.0   # readout bus region hosting patches
OPT_WIN = (280.0, 40.0, 392.0, 80.0)  # optical window over readout (x0,y0,x1,y1)
ANT = (8.0, 52.0, 28.0, 68.0)         # input RF antenna pad

# DRC limits
MIN_FEATURE = 1.0
MIN_SPACING = 1.0

# ---------------- build rectangles ----------------
film = (0.0, 0.0, CHIP_W, CHIP_H)

def wg(x0, x1, yc, w=WG_W):
    return (x0, yc - w / 2, x1, yc + w / 2)

input_wg = wg(IN_X0, SPLIT_X, Y0)
junction_in = (SPLIT_X, Y0 - 5, SPLIT_X + 20, Y0 + 5)          # Y-splitter block
arm_up = wg(ARM_X0, ARM_X1, Y0 + ARM_SEP / 2)
arm_dn = wg(ARM_X0, ARM_X1, Y0 - ARM_SEP / 2)
phase_shifter = (PH_X0, Y0 + ARM_SEP / 2 - WG_W / 2, PH_X1, Y0 + ARM_SEP / 2 + WG_W / 2)
junction_out = (COMB_X0, Y0 - 5, COMB_X0 + 20, Y0 + 5)          # Y-combiner block
readout_wg = wg(COMB_X0 + 20, OUT_X1, Y0)

pitch = (RO_X1 - RO_X0) / N_PATCH
patches = []
for i in range(N_PATCH):
    cx = RO_X0 + (i + 0.5) * pitch
    patches.append((cx - PATCH / 2, Y0 - PATCH / 2, cx + PATCH / 2, Y0 + PATCH / 2))

wgs = [input_wg, junction_in, arm_up, arm_dn, junction_out, readout_wg]

# ---------------- DRC-style checks ----------------
checks = []

def chk(name, value, limit, ok):
    checks.append((name, value, limit, "PASS" if ok else "FAIL"))

chk("min feature: waveguide width", WG_W, MIN_FEATURE, WG_W >= MIN_FEATURE)
chk("min feature: patch size", PATCH, MIN_FEATURE, PATCH >= MIN_FEATURE)
chk("min spacing: patch pitch - patch", pitch - PATCH, MIN_SPACING, pitch - PATCH >= MIN_SPACING)
chk("min spacing: arm separation - width", ARM_SEP - WG_W, MIN_SPACING, ARM_SEP - WG_W >= MIN_SPACING)
chk("patches centered on waveguide", 0.0, 0.0, all(abs((p[1] + p[3]) / 2 - Y0) < 1e-9 for p in patches))
chk("patch count", N_PATCH, 16, N_PATCH == 16)
chk("optical window covers patches", 1, 1,
    OPT_WIN[0] <= patches[0][0] and OPT_WIN[2] >= patches[-1][2]
    and OPT_WIN[1] <= patches[0][1] and OPT_WIN[3] >= patches[-1][3])

with open(os.path.join(HERE, "drc_report.txt"), "w") as f:
    f.write("DRC-style report — magnonic_chip_v2 (units um)\n")
    for name, val, lim, status in checks:
        f.write(f"[{status}] {name}: value={val:.3f}, limit={lim:.3f}\n")
    f.write(f"patch pitch = {pitch:.3f} um (target ~ lambda_sw/2 from Phase-1 sim)\n")
print(open(os.path.join(HERE, "drc_report.txt")).read())

# ---------------- SVG preview ----------------
SC = 3  # px per um
W, H = int(CHIP_W * SC) + 40, int(CHIP_H * SC) + 60

def px(v): return 20 + v * SC

COL = {1: "#f0fbf4", 2: "#2e7d32", 3: "#6b46c1", 4: "#2b6cb0", 5: "#d69e2e", 6: "#1a202c", 7: "#fff3c4"}


def rect(r, layer, op=1.0, dash=""):
    x0, y0, x1, y1 = r
    return (f'<rect x="{px(x0):.1f}" y="{px(y0):.1f}" width="{(x1-x0)*SC:.1f}" height="{(y1-y0)*SC:.1f}" '
            f'fill="{COL[layer]}" fill-opacity="{op}" stroke="{COL[layer]}" stroke-width="1" {"stroke-dasharray=\"6,4\" " if dash else ""}/>')


def text(s, x, y, size=9, fill="#1a202c", anchor="middle", bold=False):
    return (f'<text x="{px(x):.1f}" y="{px(y):.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-family="Arial" {"font-weight=bold" if bold else ""}>{s}</text>')


s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect width="{W}" height="{H}" fill="white"/>',
     text("AFM magnonic chip — mask layout v2 (um)", CHIP_W / 2, -6, 13, bold=True),
     rect(film, 1)]
s.append(rect(OPT_WIN, 7, 0.5, dash=True))
for w in wgs:
    s.append(rect(w, 2, 0.3))
s.append(rect(phase_shifter, 3, 0.5))
s.append(rect(ANT, 4, 0.6))
for p in patches:
    s.append(rect(p, 5, 0.7))
s += [text("input RF antenna", 18, 46, 8, "#2b6cb0"),
      text("AFM film", 60, 14, 9, "#2e7d32"),
      text("waveguide", (IN_X0 + SPLIT_X) / 2, Y0 + 6, 8, "#2e7d32"),
      text("Y-splitter", SPLIT_X + 10, Y0 - 9, 8, "#2e7d32"),
      text("arm 1", (ARM_X0 + ARM_X1) / 2, Y0 + ARM_SEP / 2 + 6, 8, "#2e7d32"),
      text("arm 2", (ARM_X0 + ARM_X1) / 2, Y0 - ARM_SEP / 2 - 4, 8, "#2e7d32"),
      text("phase shifter", (PH_X0 + PH_X1) / 2, Y0 + ARM_SEP / 2 + 12, 8, "#6b46c1"),
      text("Y-combiner", COMB_X0 + 10, Y0 - 9, 8, "#2e7d32"),
      text("readout bus + patches P1..P16", (RO_X0 + RO_X1) / 2, Y0 + 14, 8, "#b7791f"),
      text("optical window (probe light / camera)", (OPT_WIN[0] + OPT_WIN[2]) / 2, OPT_WIN[3] - 4, 8, "#b7791f"),
      text("patch pitch = %.2f um (~lambda_sw/2)" % pitch, (RO_X0 + RO_X1) / 2, Y0 - 12, 8, "#718096"),
      '</svg>']
open(os.path.join(HERE, "magnonic_chip_v2.svg"), "w").write("\n".join(s))
print("wrote magnonic_chip_v2.svg")

# ---------------- GDSII (KLayout) ----------------
try:
    import gdstk
    lib = gdstk.Library("MAGCHIP_V2", unit=1e-6, precision=1e-9)
    cell = lib.new_cell("AFM_MAGNONIC_CHIP_V2")
    cell.add(gdstk.rectangle((film[0], film[1]), (film[2], film[3]), layer=1, datatype=0))
    for w in wgs:
        cell.add(gdstk.rectangle((w[0], w[1]), (w[2], w[3]), layer=2, datatype=0))
    cell.add(gdstk.rectangle((phase_shifter[0], phase_shifter[1]), (phase_shifter[2], phase_shifter[3]), layer=3, datatype=0))
    cell.add(gdstk.rectangle((ANT[0], ANT[1]), (ANT[2], ANT[3]), layer=4, datatype=0))
    for p in patches:
        cell.add(gdstk.rectangle((p[0], p[1]), (p[2], p[3]), layer=5, datatype=0))
    cell.add(gdstk.rectangle((OPT_WIN[0], OPT_WIN[1]), (OPT_WIN[2], OPT_WIN[3]), layer=7, datatype=0))
    lib.write_gds(os.path.join(HERE, "magnonic_chip_v2.gds"))
    print("wrote magnonic_chip_v2.gds (open in KLayout)")
except Exception as e:
    print("GDS skipped:", e)
