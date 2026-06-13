import argparse
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def initial_condition(x, kind="sin"):
    if kind == "sin":
        return np.sin(np.pi * x)
    if kind == "gauss":
        return np.exp(-100 * (x - 0.5) ** 2)
    return np.zeros_like(x)


def simulate(L=1.0, Nx=200, Nt=600, c=1.0, alpha=0.0, damped=False, ic_kind="sin"):
    x = np.linspace(0, L, Nx)
    dx = L / (Nx - 1)
    dt = 0.8 * dx / c
    r = c * dt / dx

    u_prev = initial_condition(x, kind=ic_kind)
    u_curr = u_prev.copy()
    u_curr[1:-1] = u_prev[1:-1] + 0.5 * r ** 2 * (u_prev[2:] - 2 * u_prev[1:-1] + u_prev[:-2])

    snapshots = []
    snapshot_indices = [0, Nt // 8, Nt // 4, Nt // 2, Nt - 1]
    frames = []

    for n in range(1, Nt):
        u_next = np.zeros_like(u_curr)
        if not damped or alpha == 0.0:
            u_next[1:-1] = 2 * u_curr[1:-1] - u_prev[1:-1] + r ** 2 * (
                u_curr[2:] - 2 * u_curr[1:-1] + u_curr[:-2]
            )
        else:
            den = 1.0 + alpha * dt / 2.0
            coeff = 1.0 - alpha * dt / 2.0
            u_next[1:-1] = (
                2 * u_curr[1:-1]
                - coeff * u_prev[1:-1]
                + r ** 2 * (u_curr[2:] - 2 * u_curr[1:-1] + u_curr[:-2])
            ) / den

        u_next[0] = 0.0
        u_next[-1] = 0.0

        if n in snapshot_indices:
            snapshots.append((n, u_next.copy()))
        frames.append(u_next.copy())
        u_prev, u_curr = u_curr, u_next

    return x, dt, snapshots, frames


def plot_snapshots(x, dt, snapshots, title="Corde: snapshots", fname=None):
    plt.figure(figsize=(8, 4))
    for idx, arr in snapshots:
        plt.plot(x, arr, label=f"t={idx*dt:.3f}s")
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("u(x,t)")
    plt.legend()
    plt.tight_layout()
    if fname:
        plt.savefig(fname, dpi=150)
        plt.close()
    else:
        plt.show()


def make_animation(x, frames, dt, fname="onde.gif", step=5, interval=50):
    sample = frames[::step]
    fig, ax = plt.subplots(figsize=(8, 4))
    line, = ax.plot(x, sample[0])
    ax.set_ylim(-1.1, 1.1)
    ax.set_xlim(x[0], x[-1])
    ax.set_xlabel("x")
    ax.set_ylabel("u(x,t)")

    def update(i):
        line.set_ydata(sample[i])
        return line,

    anim = animation.FuncAnimation(fig, update, frames=len(sample), interval=interval, blit=True)
    writer = animation.PillowWriter(fps=1000 // interval)
    anim.save(fname, writer=writer)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description="Simuler la vibration d'une corde (équation d'onde 1D)")
    parser.add_argument("--Nx", type=int, default=200)
    parser.add_argument("--Nt", type=int, default=600)
    parser.add_argument("--c", type=float, default=1.0)
    parser.add_argument("--damped", action="store_true")
    parser.add_argument("--alpha", type=float, default=0.5, help="coeff. amortissement")
    parser.add_argument("--ic", choices=["sin", "gauss"], default="sin")
    parser.add_argument("--no-gif", dest="gif", action="store_false", help="Ne pas sauvegarder le GIF")
    parser.set_defaults(gif=True)
    parser.add_argument("--out-prefix", default="onde")
    args = parser.parse_args()

    x, dt, snapshots, frames = simulate(
        Nx=args.Nx, Nt=args.Nt, c=args.c, alpha=args.alpha, damped=args.damped, ic_kind=args.ic
    )

    plot_snapshots(x, dt, snapshots, title=f"Corde initiale {args.ic}, c={args.c}", fname=f"{args.out_prefix}_snapshots.png")

    if args.gif:
        make_animation(x, frames, dt, fname=f"{args.out_prefix}.gif")


if __name__ == "__main__":
    main()
