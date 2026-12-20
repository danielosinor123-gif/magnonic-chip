"""
Analytical estimate of the reflective optical readout signal (runs anywhere, numpy only).
Compares the two readout flavors from the design doc:
  A) thin FM reader patch + polar Kerr reflection   (recommended for PoC)
  B) pure AFM Neel-vector optical readout (linear birefringence/SHG)
Gives delta-I/I and photodiode SNR for a 1 mW probe at 633 nm, 1 MHz bandwidth.
"""
import numpy as np

h, c, e = 6.626e-34, 3e8, 1.602e-19
wl = 633e-9
E_ph = h * c / wl

# --- magneto-optic strengths (order-of-magnitude, literature) ---
theta_FM = np.deg2rad(0.5)     # polar Kerr rotation of saturated FM (YIG/CoFe) ~0.1-1 deg
theta_AFM = 1e-4               # AFM Neel-vector birefringence readout ~1e-4..1e-3 rad

# analyzer at 45 deg -> small-angle: dI/I ~ 2*theta
dI_FM = 2 * theta_FM
dI_AFM = 2 * theta_AFM

# --- photodiode link ---
P = 1e-3          # probe power 1 mW
R = 0.4           # responsivity A/W
B = 1e6           # detection bandwidth 1 MHz
I0 = R * P
shot = np.sqrt(2 * e * I0 * B)

sig_FM = R * dI_FM * P
sig_AFM = R * dI_AFM * P
snr_FM = sig_FM / shot
snr_AFM = sig_AFM / shot

print("=== reflective optical readout estimate (1 mW @633nm, 1 MHz BW) ===")
print(f"FM reader patch + Kerr : theta={theta_FM:.2e} rad, dI/I={dI_FM:.2e}, "
      f"signal={sig_FM:.2e} A, SNR~{snr_FM:.0f}")
print(f"pure AFM Neel optical  : theta={theta_AFM:.2e} rad, dI/I={dI_AFM:.2e}, "
      f"signal={sig_AFM:.2e} A, SNR~{snr_AFM:.1f}")
print(f"FM/AFM signal ratio    : {dI_FM/dI_AFM:.0f}x")
print()
print("=> FM reader patch is easily detectable (SNR>>1); pure AFM Neel is marginal")
print("   (needs averaging/lock-in) -> recommend FM reader patch for first PoC,")
print("   keep pure-optical Neel as the v2 target.")
