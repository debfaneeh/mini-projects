import numpy as np

def z_r(R):
    return R + 0j

def z_c(C,f):
    omega = 2 * np.pi * f
    Z_C = 1 / (1j * omega * C)
    return Z_C

def z_l(L,f):
    omega = 2 * np.pi * f
    Z_L = 1j * omega * L
    return Z_L

if __name__ == "__main__":
    capacitance = 100e-9
    frequency = 1000
    inductance = 10e-3
    resistance = 1000
    z = z_l(inductance, frequency)
    print(f"Z_L = {z:.1f} Ω = {abs(z):.1f} Ω ∠ {np.angle(z, deg=True):.1f}°")
    z = z_c(capacitance, frequency)
    print(f"Z_C = {z:.1f} Ω = {abs(z):.1f} Ω ∠ {np.angle(z, deg=True):.1f}°")
    z = z_r(resistance)
    print(f"Z_R = {z:.1f} Ω = {abs(z):.1f} Ω ∠ {np.angle(z, deg=True):.1f}°")