import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib as mpl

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

fig, ax = plt.subplots(figsize=(10, 4))
fig.patch.set_facecolor('white')
line, = ax.plot(x, u[0], color='#2563EB', linewidth=2)
time_text = ax.text(0.02, 0.92, '', transform=ax.transAxes, fontsize=10)

ax.set_xlim(0, L)
ax.set_ylim(-1.2, 1.2)
ax.set_xlabel('Position x (m)', fontsize=11)
ax.set_ylabel('Deplacement u(x,t)', fontsize=11)
ax.set_title('Animation de la propagation de l\'onde (c = 1 m/s)', fontsize=13, fontweight='bold', family='serif')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

def update(frame):
    line.set_ydata(u[frame])
    time_text.set_text(f't = {frame * dt:.3f} s')
    return line, time_text

ani = animation.FuncAnimation(fig, update, frames=range(0, Nt, 2), interval=20, blit=True)
ani.save('animation_onde.gif', writer='pillow', fps=30)
# also save a representative PNG (last frame)
line.set_ydata(u[-1])
time_text.set_text(f't = {(Nt-1)*dt:.3f} s')
fig.savefig('animation_onde_last.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()
