import numpy as np
import matplotlib.pyplot as plt

AMPLITUDE = 2 # Amplitude in volts
F0 = 50 # Square-wave frequency in Hz
FS = 10000 # Sampling rate in Hz
T = 1 # Recording time in s

N = FS * T # Number of samples
df = FS/N # Frequency resolution
t = np.arange(0,T,1/FS)
sq_wave = np.where(np.sin(2*np.pi*F0*t) >=0,AMPLITUDE,-AMPLITUDE)
samples_per_period = int(FS/F0)

print(f"Number of samples: {N}")
print(f"Frequency Resolution: {df} Hz")

print("The Harmonic Table")
print("  n   Frequency   Bin   Amplitude")
for n in range(1,10):
    f_n=n * F0 # Harmony frequency
    k = round(f_n/df) # Bin number
    if(n%2==1):
        p_amplitude = 4*AMPLITUDE/(np.pi*n) # Predicted amplitude
    else:
        p_amplitude = 0
    print(f"{n:3d}   {f_n:5d} Hz  {k:5d}   {p_amplitude:.3f} V")


plt.plot(t[:3*samples_per_period] * 1000,sq_wave[:3*samples_per_period],"-")
plt.ylabel("Voltage (V)")
plt.xlabel("Time (ms)")
plt.grid(True)
plt.savefig("square_wave_time.png", dpi=150)
plt.show()

