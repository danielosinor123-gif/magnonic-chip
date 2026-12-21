"""
Readout signal-to-noise ratio vs bandwidth for the reflective patch array.

This answers the practical objection raised by an experimentalist (Qian Song,
Dec 2026): a 2% magneto-optical contrast is detectable, but at what speed?

Model: one patch, one photodiode, transimpedance amplifier.

    signal  = R * (dR/R) * P
    shot    = sqrt(2 e I_dc B)          (fundamental)
    thermal = sqrt(4 k T B / R_f)       (TIA feedback resistor)
    RIN     = I_dc * 10^(RIN_dBc/20) * sqrt(B)   (laser, unbalanced)
    SNR     = signal / sqrt(shot^2 + thermal^2 + RIN^2)

The balanced-detection curve assumes RIN is cancelled (two matched detectors).
The unbalanced curve shows what a single-detector setup would give.

Run:  python snr_bandwidth.py   -> prints table, saves snr_vs_bandwidth.png
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---- physical constants ----
h = 6.626e-34
c = 3.0e8
e = 1.602e-19
kB = 1.381e-23

# ---- readout parameters (match sim/optical/patch_readout.py) ----
P = 1e-3                 # probe power, W
wl = 633e-9              # wavelength, m
R = 0.4                  # photodiode responsivity, A/W
contrast = 2.081e-2      # dR/R between m_z=+1 and -1
Rf = 1e4                 # transimpedance feedback, ohm
T = 300.0                # temperature, K
RIN_DBC = -140.0         # laser relative intensity noise, dBc/Hz

I_dc = R * P
signal = R * contrast * P

shot_asd = np.sqrt(2 * e * I_dc)
thermal_asd = np.sqrt(4 * kB * T / Rf)
rin_asd = I_dc * 10 ** (RIN_DBC / 20.0)

asd_bal = np.sqrt(shot_asd**2 + thermal_asd**2)
asd_unbal = np.sqrt(shot_asd**2 + thermal_asd**2 + rin_asd**2)


def snr(B, asd):
    return signal / (asd * np.sqrt(B))


def bandwidth_for(target, asd):
    """Bandwidth at which SNR drops to `target`."""
    return (signal / (asd * target)) ** 2


# ---- table ----
print("=== reflective patch readout: SNR vs bandwidth ===")
print(f"probe {P*1e3:.1f} mW @ {wl*1e9:.0f} nm, responsivity {R} A/W, contrast {contrast*100:.2f}%")
print(f"shot ASD {shot_asd*1e12:.2f} pA/sqrt(Hz), thermal ASD {thermal_asd*1e12:.2f} pA/sqrt(Hz), "
      f"RIN ASD {rin_asd*1e12:.2f} pA/sqrt(Hz)")
print()
print(f"{'bandwidth':>12} | {'SNR (balanced)':>15} | {'SNR (unbalanced)':>17}")
for B in [1e6, 1e9, 1e10, 1e11, 1e12]:
    print(f"{B:12.0e} | {snr(B, asd_bal):15.1f} | {snr(B, asd_unbal):17.1f}")

bw10 = bandwidth_for(10, asd_bal)
bw1 = bandwidth_for(1, asd_bal)
print()
print(f"SNR = 10 ceiling (balanced): {bw10/1e9:.2f} GHz")
print(f"SNR = 1  ceiling (balanced): {bw1/1e9:.1f} GHz")

# ---- what would it take at 1 THz? ----
B_thz = 1e12
need_contrast = 10 * asd_bal * np.sqrt(B_thz) / (R * P)
need_power = P * (10 / snr(B_thz, asd_bal)) ** 2
print()
print("To reach SNR = 10 at 1 THz (balanced detection):")
print(f"  required contrast at 1 mW : {need_contrast*100:.1f}%  (current {contrast*100:.1f}%)")
print(f"  required probe power at {contrast*100:.1f}% : {need_power*1e3:.0f} mW  (current 1 mW)")
print("  or average N shots: SNR improves as sqrt(N)")
print()
print("NOTE: no 1 THz photodiode exists; the THz points are a scaling argument,")
print("      not a hardware claim. Streaming readout is limited to ~GHz rates.")

# ---- figure ----
B = np.logspace(2, 13.2, 600)
fig, ax = plt.subplots(figsize=(8.4, 5.2))
ax.loglog(B, snr(B, asd_bal), color="#1a365d", lw=2.4, label="balanced detection (RIN cancelled)")
ax.loglog(B, snr(B, asd_unbal), color="#c05621", lw=1.6, ls="--", label=f"single detector (RIN {RIN_DBC:.0f} dBc/Hz)")
ax.axhline(10, color="#2f855a", lw=1.2, ls=":")
ax.text(2e2, 11.5, "SNR = 10", color="#2f855a", fontsize=9)

for Bx, lab in [(1e6, "1 MHz"), (1e9, "1 GHz"), (1e12, "1 THz")]:
    ax.axvline(Bx, color="#a0aec0", lw=0.8, ls="--")
    ax.text(Bx * 1.15, 2e4, lab, rotation=90, va="top", fontsize=8, color="#4a5568")

ax.plot([bw10], [10], "o", color="#2f855a", ms=7)
ax.annotate(f"SNR 10 at {bw10/1e9:.1f} GHz",
            xy=(bw10, 10), xytext=(bw10 * 0.02, 2.2),
            fontsize=9, color="#2f855a",
            arrowprops=dict(arrowstyle="->", color="#2f855a", lw=1))

ax.set_xlabel("readout bandwidth (Hz)")
ax.set_ylabel("signal-to-noise ratio")
ax.set_title(f"Optical patch readout: SNR vs bandwidth\n"
             f"{contrast*100:.1f}% contrast, {P*1e3:.0f} mW probe, {wl*1e9:.0f} nm, 300 K")
ax.set_xlim(1e2, 1.6e13)
ax.set_ylim(1e-3, 1e8)
ax.grid(True, which="major", alpha=0.25)
ax.grid(True, which="minor", alpha=0.1)
ax.legend(loc="upper right", fontsize=8.5)
fig.tight_layout()

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "snr_vs_bandwidth.png")
fig.savefig(out, dpi=160)
print("saved", out)
