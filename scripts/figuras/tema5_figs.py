import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"
plt.rcParams.update({"font.size":12,"mathtext.fontset":"cm"})
import sys
out=sys.argv[1] if len(sys.argv)>1 else '.'

# ---------- tipos de aplicaciones ----------
casos=[("Inyectiva,\nno suprayectiva",3,4,[(0,0),(1,1),(2,3)]),
       ("Suprayectiva,\nno inyectiva",4,3,[(0,0),(1,1),(2,1),(3,2)]),
       ("Biyectiva",3,3,[(0,1),(1,0),(2,2)]),
       ("Ni inyectiva\nni suprayectiva",3,3,[(0,0),(1,0),(2,2)])]
fig,axs=plt.subplots(1,4,figsize=(13,4.2))
for a,(t,nE,nF,fl) in zip(axs,casos):
    a.add_patch(Ellipse((0,0),1.3,3.4,fc="#e8f0fa",ec=AZ,lw=2))
    a.add_patch(Ellipse((2.4,0),1.3,3.4,fc="#fdf0e6",ec=NA,lw=2))
    yE=np.linspace(1.0,-1.0,nE) if nE>1 else [0]; yF=np.linspace(1.0,-1.0,nF)
    for y in yE: a.plot(0,y,'o',color=AZ,ms=9)
    llegan=set(j for _,j in fl)
    for j,y in enumerate(yF): a.plot(2.4,y,'o',color=NA if j in llegan else '#aaaaaa',ms=9)
    for i,j in fl:
        a.add_patch(FancyArrowPatch((0.12,yE[i]),(2.28,yF[j]),arrowstyle='-|>',mutation_scale=14,color=GR,lw=1.4))
    a.text(0,-1.95,"$E$",ha='center',fontsize=15,color=AZ); a.text(2.4,-1.95,"$F$",ha='center',fontsize=15,color=NA)
    a.set_title(t,fontsize=13); a.set_xlim(-0.9,3.3); a.set_ylim(-2.2,1.9); a.set_aspect('equal'); a.axis('off')
fig.tight_layout(); fig.savefig(out+'/tipos-aplicaciones.png',dpi=100); plt.close()

# ---------- lineal vs no lineal ----------
A=np.array([[1.2,0.6],[0.3,1.0]])
fig,axs=plt.subplots(1,2,figsize=(11,5.2))
t=np.linspace(-2,2,200); ks=np.arange(-2,2.01,0.5)
for a,(tit,f) in zip(axs,[("Lineal: $T(x,y)=(1.2x+0.6y,\\ 0.3x+y)$",lambda x,y:(A[0,0]*x+A[0,1]*y,A[1,0]*x+A[1,1]*y)),
                         ("No lineal: $T(x,y)=(x+y,\\ y^2)$",lambda x,y:(x+y,y**2))]):
    for k in ks:
        X,Y=f(t,np.full_like(t,k)); a.plot(X,Y,color=AZ,lw=1.3)
        X,Y=f(np.full_like(t,k),t); a.plot(X,Y,color=NA,lw=1.3)
    a.plot(*f(0,0),'ko',ms=6); a.axhline(0,color=GR,lw=.6); a.axvline(0,color=GR,lw=.6)
    a.set_title(tit,fontsize=12); a.set_aspect('equal'); a.set_xlim(-4,4); a.set_ylim(-3.2,4.4); a.set_xticks([]); a.set_yticks([])
fig.tight_layout(); fig.savefig(out+'/lineal-vs-no-lineal.png',dpi=100); plt.close()

# ---------- red de nodos ----------
P={1:(0,1),2:(3,1),3:(0,0),4:(3,0)}
fig,a=plt.subplots(figsize=(7,3.4))
def flecha(p,q,lab,off):
    a.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=18,color=NA,lw=2.2,shrinkA=9,shrinkB=9))
    m=((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1]); a.text(*m,lab,fontsize=15,ha='center',va='center')
flecha((-1.6,1),P[1],"$C_1$",(0,.2)); flecha(P[1],P[2],"$C_2$",(0,.2)); flecha(P[1],P[3],"$C_3$",(-.3,0))
flecha(P[3],P[4],"$C_4$",(0,.2)); flecha(P[2],P[4],"$C_5$",(.3,0)); flecha(P[4],(4.6,0),"$C_6$",(0,.2))
for k,(x,y) in P.items():
    a.plot(x,y,'o',ms=17,color=AZ,zorder=5); a.text(x,y+(.3 if y==1 else -.32),str(k),fontsize=14,weight='bold',ha='center',va='center')
a.set_xlim(-1.8,4.8); a.set_ylim(-.6,1.5); a.set_aspect('equal'); a.axis('off')
fig.savefig(out+'/red-nodos.png',dpi=100,bbox_inches='tight',pad_inches=0.1); plt.close()

# ---------- miniatura tema 5 (sin texto) ----------
fig=plt.figure(figsize=(4,3)); ax=fig.add_axes([0,0,1,1])
g=np.linspace(0,1,256); ax.imshow(np.outer(np.ones(256),g)*0+np.outer(g[::-1],np.ones(256)),cmap=matplotlib.colors.LinearSegmentedColormap.from_list('c',["#123b6d","#2a7f9e"]),extent=[-4,4,-3,3],aspect='auto')
M=np.array([[1.0,0.55],[0.35,0.9]])
for k in np.arange(-6,6.1,1):
    for d in [(1,0),(0,1)]:
        s=np.linspace(-8,8,50); pts=np.array([k*(1-d[0])+s*d[0], k*(1-d[1])+s*d[1]])
        ax.plot(pts[0],pts[1],color='white',alpha=.13,lw=.8)
        q=M@pts; ax.plot(q[0],q[1],color="#ffd27a",alpha=.55,lw=1.1)
ax.annotate('',xy=M@[1,0]*2,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color="#7CFC9a",lw=3,mutation_scale=22))
ax.annotate('',xy=M@[0,1]*2,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color="#ff7b6b",lw=3,mutation_scale=22))
ax.plot(0,0,'o',color='white',ms=6)
ax.set_xlim(-4,4); ax.set_ylim(-3,3); ax.axis('off')
fig.savefig(out+'/tema5.png',dpi=100); plt.close()
