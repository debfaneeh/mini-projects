# MP-03 — RC low-pass: impedance calculator + Bode plot

**Circuit:** R = 1 kΩ, C = 100 nF, output across C.

## Run
    cd mp03-rc-bode
    python rc_bode.py

## Result
- f_c (formula 1/(2πRC)) = [1591.5] Hz
- f_c (numerical, −3 dB) = [1601.1] Hz → error [0.60] %
- Slope above f_c: [-20] dB/decade; phase 0° → [-90]°

![Bode plot](rc_bode.png)
