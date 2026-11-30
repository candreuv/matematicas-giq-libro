import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
from matplotlib.colors import LinearSegmentedColormap
W,H=600,420
def bg(ax,c1,c2):
    g=np.linspace(0,1,256); G=(g[None,:]+g[:,None][::-1]*0.6)/1.6
    ax.imshow(G,extent=[0,W,0,H],cmap=LinearSegmentedColormap.from_list('x',[c1,c2]),aspect='auto',zorder=0)
def fig():
    f=plt.figure(figsize=(W/100,H/100),dpi=100); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off'); return f,ax
# Preliminares: espiral áurea (el punto de partida)
f,ax=fig(); bg(ax,'#3a1c71','#1f8a8a')
phi=(1+5**0.5)/2
x,y,s=300-0.5*233,210-0.5*144,0
sizes=[144,89,55,34,21,13,8,5,3,2]
# construir rectángulos áureos: empezamos con cuadrado grande a la izquierda
x0,y0=300-233/2,210-144/2
squares=[]; cx,cy=x0,y0; w,h=233,144
d='L'
for i,sq in enumerate(sizes):
    if d=='L': squares.append((cx,cy,sq,'L')); cx+=sq; w-=sq; d='T'
    elif d=='T': squares.append((cx,cy+h-sq,sq,'T')); h-=sq; d='R'
    elif d=='R': squares.append((cx+w-sq,cy,sq,'R')); w-=sq; d='B'
    else: squares.append((cx,cy,sq,'B')); cy+=sq; h-=sq; d='L'
for (sx,sy,sq,dd) in squares:
    ax.add_patch(Rectangle((sx,sy),sq,sq,fill=False,ec=(1,1,1,0.55),lw=1.6,zorder=2))
    # arco de la espiral en cada cuadrado
    if dd=='L': c=(sx+sq,sy); a=(90,180)
    elif dd=='T': c=(sx+sq,sy); a=(0,90) 
    elif dd=='R': c=(sx,sy+sq); a=(270,360)
    else: c=(sx,sy+sq); a=(180,270)
    ax.add_patch(Arc(c,2*sq,2*sq,theta1=a[0],theta2=a[1],color='#ffd166',lw=3.2,zorder=3))
last=squares[-1]
ax.plot([300-233/2,300+233/2,300+233/2,300-233/2,300-233/2],[210-144/2,210-144/2,210+144/2,210+144/2,210-144/2],color='white',lw=2.4,zorder=4)
f.savefig('preliminares.png',dpi=100); plt.close(f)
# Material complementario sin texto
f,ax=fig(); bg(ax,'#2f6fa3','#5cc56a')
ax.text(250,265,r'$\int$',fontsize=74,color='white',ha='center',va='center')
ax.text(350,265,r'$\Sigma$',fontsize=62,color='white',ha='center',va='center',fontweight='bold')
ax.text(300,150,r'$e^{i\pi}+1=0$',fontsize=40,color='white',ha='center',va='center')
f.savefig('material.png',dpi=100); plt.close(f)
