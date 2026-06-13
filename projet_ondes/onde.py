import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

L = 1.0
Nx = 100
Nt = 500
x = np.linspace(0, L, Nx)
cs = [1.0, 2.0, 5.0]

for c in cs:
    dx = L / (Nx - 1)
    dt = 0.8 * dx / c
    r = c * dt / dx
    u_prev = np.sin(np.pi * x)
    u_curr = u_prev.copy()
    u_curr[1:-1] = u_prev[1:-1] + 0.5 * r ** 2 * (u_prev[2:] - 2 * u_prev[1:-1] + u_prev[:-2])
    snapshots = []
    snapshot_indices = [0, Nt // 4, Nt // 2, 3 * Nt // 4, Nt - 1]
    frames = []
    for n in range(1, Nt):
        u_next = np.zeros_like(u_curr)
        u_next[1:-1] = 2 * u_curr[1:-1] - u_prev[1:-1] + r ** 2 * (u_curr[2:] - 2 * u_curr[1:-1] + u_curr[:-2])
        u_next[0] = 0.0
        u_next[-1] = 0.0
        if n in snapshot_indices:
            snapshots.append((n, u_next.copy()))
        if c == 1.0:
            frames.append(u_next.copy())
        u_prev, u_curr = u_curr, u_next

    plt.figure(figsize=(8, 4))
    for idx, arr in snapshots:
        plt.plot(x, arr, label=f"t={idx*dt:.3f}s")
    plt.title(f"Wave propagation c={c}")
    plt.xlabel("x")
    plt.ylabel("u(x,t)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"onde_c{int(c)}.png", dpi=150)
    plt.close()

if len(frames) > 0:
    sample = frames[::5]
    fig, ax = plt.subplots(figsize=(8, 4))
    line, = ax.plot(x, sample[0])
    ax.set_ylim(-1.1, 1.1)
    ax.set_xlim(0, L)
    ax.set_xlabel("x")
    ax.set_ylabel("u(x,t)")
    ax.set_title("Wave animation c=1")

    def update(i):
        line.set_ydata(sample[i])
        return line,

    anim = animation.FuncAnimation(fig, update, frames=len(sample), interval=50, blit=True)
    writer = animation.PillowWriter(fps=20)
    anim.save("onde_c1.gif", writer=writer)
