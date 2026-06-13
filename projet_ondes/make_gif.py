import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
frames=[]
L=1.0
Nx=100
Nt=200
x=np.linspace(0,L,Nx)
c=1.0
dx=L/(Nx-1)
dt=0.8*dx/c
r=c*dt/dx
u_prev=np.sin(np.pi*x)
u_curr=u_prev.copy()
u_curr[1:-1]=u_prev[1:-1]+0.5*r**2*(u_prev[2:]-2*u_prev[1:-1]+u_prev[:-2])
for n in range(1,Nt):
    u_next=np.zeros_like(u_curr)
    u_next[1:-1]=2*u_curr[1:-1]-u_prev[1:-1]+r**2*(u_curr[2:]-2*u_curr[1:-1]+u_curr[:-2])
    u_next[0]=0.0
    u_next[-1]=0.0
    if n%10==0:
        fig,ax=plt.subplots(figsize=(6,3))
        ax.plot(x,u_next)
        ax.set_ylim(-1.1,1.1)
        ax.set_xlim(0,L)
        fig.canvas.draw()
        import numpy as _np
        buf = fig.canvas.tostring_argb()
        data = _np.frombuffer(buf, dtype='uint8')
        w, h = fig.canvas.get_width_height()
        data = data.reshape((h, w, 4))
        data = data[:, :, 1:4]
        frames.append(Image.fromarray(data))
        plt.close(fig)
    u_prev,u_curr=u_curr,u_next
if frames:
    frames[0].save('onde_c1.gif',save_all=True,append_images=frames[1:],duration=100,loop=0)
