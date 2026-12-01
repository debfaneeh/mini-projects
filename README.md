# mini-projects

Small electronics and signal-analysis exercises, each 1–4 hours.
Each folder is self-contained: code, results, and a short README.

## Index

| # | Mini-project | Folder | Result |
|---|---|---|---|
| MP-01 | Ohm's law + voltage-divider calculator | [mp01-ohm-divider](mp01-ohm-divider/) | Solves V, I or R from the other two; divider output; handles blank inputs and division by zero |
| MP-02 | RC charging curve with τ marked | [mp02-rc-charging](mp02-rc-charging/) | τ = 0.470 s; V(τ) = 3.161 V = 63.2 % of V_s |
| MP-03 | RC low-pass: complex impedance + Bode plot | [mp03-rc-bode](mp03-rc-bode/) | f_c = 1591.5 Hz (formula) vs 1601.1 Hz (numerical −3 dB point), error 0.60 % |
| MP-04 | FFT of a square wave: odd harmonics | [mp04-square-fft](mp04-square-fft/) | Odd harmonics 1–9 within 0.4 % of 4A/(πn), even harmonics and DC = 0.000 V after a half-sample time shift |

## Tools

Python 3 · NumPy · matplotlib

## Run any project

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cd mp04-square-fft     # or any other folder
    python square_fft.py
