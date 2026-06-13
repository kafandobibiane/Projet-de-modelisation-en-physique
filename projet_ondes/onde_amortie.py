import numpy as np
import matplotlib.pyplot as plt

L = 1.0
Nx = 100
Nt = 500
x = np.linspace(0, L, Nx)
alpha = 0.5
c = 1.0
dx = L / (Nx - 1)
dt = 0.8 * dx / c
r = c * dt / dx

u_prev_nd = np.sin(np.pi * x)
u_curr_nd = u_prev_nd.copy()
u_curr_nd[1:-1] = u_prev_nd[1:-1] + 0.5 * r ** 2 * (u_prev_nd[2:] - 2 * u_prev_nd[1:-1] + u_prev_nd[:-2])

u_prev_d = np.sin(np.pi * x)
u_curr_d = u_prev_d.copy()
u_curr_d[1:-1] = u_prev_d[1:-1] + 0.5 * r ** 2 * (u_prev_d[2:] - 2 * u_prev_d[1:-1] + u_prev_d[:-2])

snapshot_indices = [0, Nt // 4, Nt // 2, 3 * Nt // 4, Nt - 1]
snapshots_nd = []
snapshots_d = []

for n in range(1, Nt):
    u_next_nd = np.zeros_like(u_curr_nd)
    u_next_nd[1:-1] = 2 * u_curr_nd[1:-1] - u_prev_nd[1:-1] + r ** 2 * (u_curr_nd[2:] - 2 * u_curr_nd[1:-1] + u_curr_nd[:-2])
    u_next_nd[0] = 0.0
    u_next_nd[-1] = 0.0

    den = 1.0 + alpha * dt / 2.0
    coeff = 1.0 - alpha * dt / 2.0
    u_next_d = np.zeros_like(u_curr_d)
    u_next_d[1:-1] = (2 * u_curr_d[1:-1] - coeff * u_prev_d[1:-1] + r ** 2 * (u_curr_d[2:] - 2 * u_curr_d[1:-1] + u_curr_d[:-2])) / den
    u_next_d[0] = 0.0
    u_next_d[-1] = 0.0

    if n in snapshot_indices:
        snapshots_nd.append((n, u_next_nd.copy()))
        snapshots_d.append((n, u_next_d.copy()))

    u_prev_nd, u_curr_nd = u_curr_nd, u_next_nd
    u_prev_d, u_curr_d = u_curr_d, u_next_d

plt.figure(figsize=(8, 4))
for (idx1, arr1), (idx2, arr2) in zip(snapshots_nd, snapshots_d):
    plt.plot(x, arr1, color="#1a73e8", alpha=0.6)
    plt.plot(x, arr2, color="#202124", linestyle="--", alpha=0.9)
plt.title("Comparison: non damped (blue) vs damped (black dashed)")
plt.xlabel("x")
plt.ylabel("u(x,t)")
plt.tight_layout()
plt.savefig("onde_amortie.png", dpi=150)
plt.close()
