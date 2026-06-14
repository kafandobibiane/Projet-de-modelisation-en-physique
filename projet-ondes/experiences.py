import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['figure.facecolor'] = 'white'
mpl.rcParams['axes.facecolor'] = 'white'
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False

L = 1.0
Nx = 200
x = np.linspace(0, L, Nx)
cas = [(1,'#0D1B2A'),(2,'#2563EB'),(5,'#93C5FD')]
fig, axes = plt.subplots(1,3,figsize=(12,3.5))
fig.patch.set_facecolor('white')
for ax,(c,color) in zip(axes,cas):
    u = np.sin(np.pi * x) * np.cos(np.pi * c * 0)
    ax.plot(x,u,color=color)
    ax.set_title(f'c = {c} m/s', fontsize=13, fontweight='bold', family='serif')
    ax.set_ylim(-1.2,1.2)
    ax.set_xlabel('x (m)')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('experiences_comparaison.png',dpi=150,bbox_inches='tight',facecolor='white')
plt.close()
