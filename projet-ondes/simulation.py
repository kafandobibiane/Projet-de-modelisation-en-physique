import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# Aesthetic settings
mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['figure.facecolor'] = 'white'
mpl.rcParams['axes.facecolor'] = 'white'
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False

L = 1.0
c = 1.0
Nx = 100
Nt = 500
dx = L / (Nx - 1)
dt = 0.8 * dx / c
r = c * dt / dx

x = np.linspace(0, L, Nx)
u = np.zeros((Nt, Nx))
u[0] = np.sin(np.pi * x)
u[1] = u[0]

for n in range(1, Nt - 1):
    for i in range(1, Nx - 1):
        u[n+1, i] = (2 * u[n, i] - u[n-1, i]
                     + r**2 * (u[n, i+1] - 2*u[n, i] + u[n, i-1]))
    u[n+1, 0] = 0
    u[n+1, Nx-1] = 0

instants = [0, 50, 100, 200, 350, 499]
couleurs = ['#0D1B2A', '#1E3A5F', '#2563EB', '#3B82F6', '#93C5FD', '#BFDBFE']

fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor('white')
for idx, n in enumerate(instants):
    t_val = n * dt
    ax.plot(x, u[n], color=couleurs[idx], linewidth=1.5, label=f't = {t_val:.3f} s')

ax.set_xlabel('Position x (m)', fontsize=11)
ax.set_ylabel('Deplacement u(x,t)', fontsize=11)
ax.set_title('Propagation de l\'onde sur une corde vibrante (c = 1 m/s)', fontsize=13, fontweight='bold', family='serif')
ax.legend(fontsize=9, frameon=False)
ax.set_ylim(-1.2, 1.2)
# hide top/right spines explicitly
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('simulation_c1.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
