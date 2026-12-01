# MP-04: FFT of a square wave

Builds a square wave in NumPy, takes its spectrum with an FFT and checks that only the odd harmonics appear, with amplitude 4A/(πn).

**Values:** A = 2 V (±2 V square wave), f₀ = 50 Hz, f_s = 10 kHz, T = 1 s → N = 10,000 samples, Δf = 1 Hz

**What the plots show:** the first 3 periods of the square wave (20 ms each), and its spectrum from 0 to 1 kHz: 10 spikes at 50, 150, … 950 Hz, shrinking as 1/n, with nothing at the even multiples. Peaks are scaled to volts with 2·|X|/N (DC bin: |X[0]|/N, no ×2).

| n | f | Predicted 4A/(πn) | Measured | Error |
|---|--------|---------|---------|----------|
| 1 | 50 Hz  | 2.546 V | 2.546 V | −0.004 % |
| 3 | 150 Hz | 0.849 V | 0.848 V | −0.04 %  |
| 5 | 250 Hz | 0.509 V | 0.509 V | −0.11 %  |
| 7 | 350 Hz | 0.364 V | 0.363 V | −0.21 %  |
| 9 | 450 Hz | 0.283 V | 0.282 V | −0.35 %  |

**Finding:** the even harmonics (≈ 0.002 V) and DC (0.0008 V) are not exactly 0. Every 10 ms a sample lands exactly on a zero crossing, where floating-point rounding gives sin = ±10⁻¹⁶ with random signs, so 5002 samples end up at +2 V and 4998 at −2 V (4 extra × 2 V / 10,000 = 0.0008 V). Shifting the sample times by half a sample (`t + 1/(2·f_s)`) gives 5000/5000, DC = 0.0000 V and even harmonics = 0.000 V.

**Run:** `python square_fft.py` (needs `numpy` and `matplotlib`). It prints the harmonic table and saves `square_wave_time.png` and `square_wave_spectrum.png`.

![Square wave, first 3 periods](square_wave_time.png)

![Spectrum](square_wave_spectrum.png)
