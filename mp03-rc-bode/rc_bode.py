import numpy as np
import matplotlib.pyplot as plt
from impedance import z_r, z_c

R = 1e3        # 1 kΩ
C = 100e-9     # 100 nF

f_array = np.logspace(1, 5, 500)
print(len(f_array), f_array[0], f_array[-1])

Z_R = z_r(R)
Z_C_array = z_c(C, f_array)
H_array = Z_C_array / (Z_R + Z_C_array)
print(len(H_array), f"{abs(H_array[0]):.4f}", f"{abs(H_array[-1]):.4f}")

f_test = 1000
Z_C_test = z_c(C, f_test)
H_test = Z_C_test / (Z_R + Z_C_test)

magnitude = abs(H_test)
db = 20 * np.log10(magnitude)
angle = np.angle(H_test, deg=True)

print(f"|H| at 1 kHz   = {magnitude:.4f}")
print(f"|H| in dB      = {db:.2f} dB")
print(f"angle of H     = {angle:.1f}°")

mag_db = 20 * np.log10(abs(H_array))
phase_deg = np.angle(H_array, deg=True)

idx = np.argmin(abs(mag_db + 3))
f_c_measured = f_array[idx]
f_c_formula = 1 / (2 * np.pi * R * C)
error_pct = (f_c_measured - f_c_formula) / f_c_formula * 100

print(f"f_c formula    = {f_c_formula:.1f} Hz")
print(f"f_c from plot  = {f_c_measured:.1f} Hz  (mag = {mag_db[idx]:.2f} dB, phase = {phase_deg[idx]:.1f}°)")
print(f"error          = {error_pct:.2f} %")

fig, (ax_mag, ax_phase) = plt.subplots(2, 1, sharex=True, figsize=(8, 6))

ax_mag.semilogx(f_array, mag_db)
ax_mag.axhline(-3, linestyle="--", color="gray", label="-3 dB")
ax_mag.set_ylabel("Magnitude (dB)")
ax_mag.set_title("RC low-pass, R = 1 kΩ, C = 100 nF")
ax_mag.grid(True, which="both")
ax_mag.legend()

ax_mag.plot(f_c_measured, mag_db[idx], "o", color="red")
ax_mag.axvline(f_c_formula, linestyle=":", color="red", label=f"f_c = {f_c_formula:.0f} Hz")
ax_mag.legend()

ax_phase.semilogx(f_array, phase_deg)
ax_phase.axhline(-45, linestyle="--", color="gray", label="-45°")
ax_phase.set_xlabel("Frequency (Hz)")
ax_phase.set_ylabel("Phase (°)")
ax_phase.grid(True, which="both")
ax_phase.legend()

fig.tight_layout()
fig.savefig("rc_bode.png", dpi=150)
plt.show()