import numpy as np, matplotlib, sys
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"; MO="#7d3c98"
plt.rcParams.update({"font.size":12,"mathtext.fontset":"cm"})
out=sys.argv[1] if len(sys.argv)>1 else '.'

# ---------- misma distancia, distinto angulo ----------
fig,axs=plt.subplots(1,2,figsize=(11,5))
for a,(p,q,c,tit) in zip(axs,[((6,1),(2,4),NA,"Distancia 5, ángulo $\\approx 68^\\circ$"),((6,8),(9,12),VE,"Distancia 5, ángulo $0^\\circ$")]):
    for v,lab in ((p,'$\\mathbf{u}$'),(q,'$\\mathbf{v}$')):
        a.annotate('',xy=v,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color=c,lw=2.5,mutation_scale=18))
        a.text(v[0]+0.25,v[1]+0.25,lab+f"$=({v[0]},{v[1]})$",color=c,fontsize=13)
    a.plot([p[0],q[0]],[p[1],q[1]],ls='--',color=GR,lw=1.5)
    m=((p[0]+q[0])/2,(p[1]+q[1])/2); a.text(m[0]+0.3,m[1]-0.2,'$d=5$',color=GR,fontsize=13)
    a.set_xlim(0,13); a.set_ylim(0,13); a.set_aspect('equal'); a.grid(alpha=.3)
    a.set_xlabel('soluto $A$ (g)'); a.set_ylabel('soluto $B$ (g)'); a.set_title(tit)
fig.tight_layout(); fig.savefig(out+'/misma-distancia.png',dpi=100); plt.close()

# ---------- distancia a un plano ----------
n=np.array([0.,0.,1.]); b1=np.array([1.,0.,0.]); b2=np.array([0.,1.,0.])
u=np.array([1.0,0.6,1.7]); p=np.array([1.0,0.6,0.]); v=np.array([-0.9,1.5,0.])
fig=plt.figure(figsize=(7,6)); ax=fig.add_subplot(111,projection='3d')
s=np.linspace(-2,2,2); S,T=np.meshgrid(s,s); X=S*b1[0]+T*b2[0]; Y=S*b1[1]+T*b2[1]; Z=S*b1[2]+T*b2[2]
ax.plot_surface(X,Y,Z,color=AZ,alpha=0.18,edgecolor=AZ,linewidth=0.3)
def arrow(a,b,c,lw=2.5,ls='-'):
    ax.plot([a[0],b[0]],[a[1],b[1]],[a[2],b[2]],color=c,lw=lw,ls=ls)
O=np.zeros(3)
arrow(O,u,NA); ax.scatter(*u,color=NA,s=30)
arrow(O,p,VE); ax.scatter(*p,color=VE,s=30)
arrow(p,u,RO,lw=2.5)
arrow(v,u,GR,lw=1.5,ls='--'); ax.scatter(*v,color=MO,s=30); arrow(p,v,MO,lw=1.5,ls=':')
ax.text(*(u+[0.1,0.1,0.15]),'$\\mathbf{u}$',color=NA,fontsize=16)
ax.text(*(p+[0.15,-0.1,-0.4]),'$\\mathbf{p}_F(\\mathbf{u})$',color=VE,fontsize=14)
ax.text(*((p+u)/2+[0.15,0.15,0]),'$d(\\mathbf{u},F)$',color=RO,fontsize=14)
ax.text(*(v+[-0.75,0.0,0.12]),'$\\mathbf{v}\\in F$',color=MO,fontsize=14)
ax.text(*(b1*1.6+b2*-1.6),'$F$',color=AZ,fontsize=18)
# angulo recto
r=0.25; e1=(u-p)/np.linalg.norm(u-p); e2=(v-p)/np.linalg.norm(v-p)
q=[p+r*e1,p+r*e1+r*e2,p+r*e2]; ax.plot([x[0] for x in q],[x[1] for x in q],[x[2] for x in q],color='k',lw=1)
ax.view_init(elev=24,azim=-55)
ax.set_xlim(-2,2); ax.set_ylim(-2,2); ax.set_zlim(-0.3,2.2); ax.set_box_aspect((4,4,2.5)); ax.set_axis_off()
fig.tight_layout(); fig.savefig(out+'/distancia-plano.png',dpi=100,bbox_inches='tight'); plt.close()

# ---------- miniatura tema 7 (sin texto) ----------
fig=plt.figure(figsize=(4,3)); ax=fig.add_axes([0,0,1,1])
g=np.linspace(0,1,256)
ax.imshow(np.outer(g[::-1],np.ones(256)),cmap=matplotlib.colors.LinearSegmentedColormap.from_list('c',["#0f3b57","#2f7d5f"]),extent=[-4,4,-3,3],aspect='auto')
ax.plot([-4,4],[-1.2,-1.2],color='white',lw=1.5,alpha=.6)
U=np.array([1.2,1.9]); P=np.array([1.2,-1.2])
ax.annotate('',xy=U,xytext=(-2.2,-1.2),arrowprops=dict(arrowstyle='-|>',color="#ffd27a",lw=3,mutation_scale=20))
ax.annotate('',xy=P,xytext=(-2.2,-1.2),arrowprops=dict(arrowstyle='-|>',color="#7CFC9a",lw=3,mutation_scale=20))
ax.plot([1.2,1.2],[-1.2,1.9],color="#ff7b6b",lw=2.5,ls='--')
ax.plot([0.95,0.95,1.2],[-1.2,-0.95,-0.95],color='white',lw=1.5)
for k in np.linspace(-3.5,3.5,8): ax.plot([k,k+0.9],[2.6,2.6],alpha=0)
ax.set_xlim(-4,4); ax.set_ylim(-3,3); ax.axis('off')
fig.savefig(out+'/tema7.png',dpi=100); plt.close()
