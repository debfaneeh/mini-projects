import numpy as np
import matplotlib.pyplot as plt

resistance = 10000
capacitance = 0.000047
voltage_source = 5

tau = resistance * capacitance
time = np.linspace(0, 5*tau, 500)
vc = voltage_source*(1-np.exp(-time/tau))
v_tau = voltage_source * (1 - np.exp(-tau/tau))
plt.plot(time,vc,"-")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor Voltage (V)")
plt.title("RC charging curve")
plt.grid(True)
plt.plot(tau,v_tau, "ro")
plt.savefig("rc.png", dpi=150)
plt.show()
print(f"tau = {tau:.3f} s, V(tau) = {v_tau:.3f} V = {v_tau/voltage_source*100:.1f}% of V_s")