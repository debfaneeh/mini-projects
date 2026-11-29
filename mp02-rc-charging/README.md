# MP-02: RC charging curve

Plots the voltage across a capacitor charging through a resistor and marks the time constant τ.

**Values:** R = 10 kΩ, C = 47 µF, V_s = 5 V → τ = R·C = 0.470 s

**What the plot shows:** V_C(t) = V_s·(1 − e^(−t/τ)) from 0 to 5τ. The red dot at t = τ sits at 3.161 V, which is 63.2% of V_s. By 5τ the capacitor is at 99.3% of V_s.

**Run:** `python rc_charging.py` (needs `numpy` and `matplotlib`). It prints the result and saves `rc.png`.

![RC charging curve](rc.png)
