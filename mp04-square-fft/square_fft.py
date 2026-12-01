import numpy as np
import matplotlib.pyplot as plt

AMPLITUDE = 2 # Amplitude in volts
F0 = 50 # Square-wave frequency in Hz
FS = 10000 # Sampling rate in Hz
T = 1 # Recording time in s

N = FS * T # Number of samples
df = FS/N # Frequency resolution
t = np.arange(1/(2*FS), T, 1/FS)
sq_wave = np.where(np.sin(2*np.pi*F0*t) >=0,AMPLITUDE,-AMPLITUDE)
samples_per_period = int(FS/F0)
X = np.fft.rfft(sq_wave)
f = np.fft.rfftfreq(N, 1/FS)
amp = 2 * np.abs(X) / N
amp[0] = np.abs(X[0]) / N

print(f"Number of samples: {N}")
print(f"Frequency resolution: {df} Hz")
print(f"DC value: {amp[0]:.4f} V")

print("The Harmonic Table")
print("  n   Frequency   Bin   Predicted   Measured   Error")
for n in range(1,10):
    f_n=n * F0 # Harmonic frequency
    k = round(f_n/df) # Bin number
    measured = amp[k]  # Measured amplitude
    if(n%2==1):
        predicted = 4*AMPLITUDE/(np.pi*n) # Predicted amplitude
        error = (measured-predicted)/predicted * 100 # Error percentage
        print(f"{n:3d}   {f_n:5d} Hz  {k:5d}    {predicted:.3f} V     {measured:.3f} V   {error:.3f} %")
    else:
        predicted = 0
        print(f"{n:3d}   {f_n:5d} Hz  {k:5d}    -           {measured:.3f} V   -")

plt.plot(t[:3*samples_per_period] * 1000,sq_wave[:3*samples_per_period],"-")
plt.ylabel("Voltage (V)")
plt.xlabel("Time (ms)")
plt.grid(True)
plt.savefig("square_wave_time.png", dpi=150)
plt.show()
plt.figure()
plt.plot(f,amp,"-")
plt.xlim(0,1000)
plt.ylabel("Amplitude (V)")
plt.xlabel("Frequency (Hz)")
plt.grid(True)
plt.savefig("square_wave_spectrum.png", dpi=150)
plt.show()

print(np.sin(2*np.pi*F0*t[:701:100]))
