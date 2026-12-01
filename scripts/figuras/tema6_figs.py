import numpy as np, matplotlib, sys
matplotlib.use('Agg')
import matplotlib.pyplot as plt
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"; RO="#c0392b"
plt.rcParams.update({"font.size":12,"mathtext.fontset":"cm"})
out=sys.argv[1] if len(sys.argv)>1 else '.'

# ---------- estabilidad ----------
M=np.array([[14,2],[12.5,10]]); x=np.array([10.,6.]); xs=[x]
for k in range(10): xs.append(M@xs[-1])
xs=np.array(xs); k=np.arange(11)
P=np.array([[.85,.25],[.15,.75]]); y=np.array([1.,0.]); ys=[y]
for n in range(20): ys.append(P@ys[-1])
ys=np.array(ys); n=np.arange(21)
fig,axs=plt.subplots(1,2,figsize=(12,4.6))
a=axs[0]; a.semilogy(k,xs[:,0],'o-',color=AZ,label='soluto $A$ (g)'); a.semilogy(k,xs[:,1],'s-',color=NA,label='soluto $B$ (g)')
a.set_xlabel('número de veces que se aplica el proceso, $k$'); a.set_ylabel('gramos'); a.set_title('Proceso de mezcla: $\\lambda_1\\approx17.4>1$ (inestable)'); a.grid(alpha=.3,which='both'); a.legend()
a=axs[1]; a.plot(n,ys[:,0],'o-',color=AZ,ms=4,label='conformación $A$'); a.plot(n,ys[:,1],'s-',color=NA,ms=4,label='conformación $B$')
a.axhline(.625,color=AZ,ls='--',lw=1); a.axhline(.375,color=NA,ls='--',lw=1)
a.text(20,.64,'0.625',ha='right',color=AZ); a.text(20,.39,'0.375',ha='right',color=NA)
a.set_xlabel('tiempo, $n$ (s)'); a.set_ylabel('fracción de moléculas'); a.set_ylim(-0.02,1.02)
a.set_title('Cadena de Markov: $\\lambda=1$ y $0.6$ (equilibrio)'); a.grid(alpha=.3); a.legend(loc='upper right'); a.set_xticks(range(0,21,4))
fig.tight_layout(); fig.savefig(out+'/estabilidad.png',dpi=100); plt.close()

# ---------- miniatura tema 6 (sin texto) ----------
fig=plt.figure(figsize=(4,3)); ax=fig.add_axes([0,0,1,1])
g=np.linspace(0,1,256)
ax.imshow(np.outer(g[::-1],np.ones(256)),cmap=matplotlib.colors.LinearSegmentedColormap.from_list('c',["#3b1d5e","#1d6f6a"]),extent=[-4,4,-3,3],aspect='auto')
A=np.array([[2,1],[1,2]])*0.75
for th in np.linspace(0,2*np.pi,36,endpoint=False):
    v=np.array([np.cos(th),np.sin(th)]); w=A@v
    ax.annotate('',xy=w,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color='white',alpha=.35,lw=1,mutation_scale=8))
s=np.linspace(0,2*np.pi,200); E=A@np.vstack([np.cos(s),np.sin(s)]); ax.plot(E[0],E[1],color="#ffd27a",lw=2)
ax.plot([-4,4],[-4,4],color="#7CFC9a",lw=1.2,ls='--',alpha=.8); ax.plot([-4,4],[4,-4],color="#ff7b6b",lw=1.2,ls='--',alpha=.8)
w=A@np.array([1,1])/np.sqrt(2); ax.annotate('',xy=w,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color="#7CFC9a",lw=3,mutation_scale=20))
w=A@np.array([1,-1])/np.sqrt(2); ax.annotate('',xy=w,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',color="#ff7b6b",lw=3,mutation_scale=20))
ax.plot(0,0,'o',color='white',ms=5); ax.set_xlim(-4,4); ax.set_ylim(-3,3); ax.axis('off')
fig.savefig(out+'/tema6.png',dpi=100); plt.close()
