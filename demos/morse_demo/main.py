# main.py — Morse potential demo
import numpy as np
import matplotlib.pyplot as plt

# Morse potential parameters
D_e = 0.5   # well depth (eV)
a = 1.5     # width parameter
x0 = 1.0    # equilibrium bond distance (Å)
mu = 1.0    # reduced mass (amu, arbitrary)

# Distance grid
x = np.linspace(0.2, 2.0, 400)
V = D_e * (1 - np.exp(-a * (x - x0)))**2

# Find minimum
idx = np.argmin(V)
x_min, V_min = x[idx], V[idx]

# Small-oscillation frequency (approx)
Vpp = 2 * D_e * a**2
omega = np.sqrt(Vpp / mu)
nu = omega / (2 * np.pi)

# Save results folder and plot
import os
os.makedirs('results', exist_ok=True)

plt.figure(figsize=(6,4))
plt.plot(x, V, label='Morse potential')
plt.scatter([x_min], [V_min], color='red')
plt.annotate(f"x0={x_min:.3f} Å\nν={nu:.3f}", xy=(x_min, V_min),
             xytext=(x_min+0.12, V_min+0.05),
             arrowprops=dict(arrowstyle='->'))
plt.xlabel('Bond distance (Å)')
plt.ylabel('Energy (eV)')
plt.title('Morse Potential — Computational Chemistry Demo')
plt.legend()
plt.tight_layout()
plt.savefig('results/morse_plot.png', dpi=200)
print("✅ Saved plot to results/morse_plot.png")
