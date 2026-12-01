import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
AZ="#1f5fa8"; NA="#d35400"; VE="#1e8449"; GR="#555555"
plt.rcParams.update({"font.size":12})
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.3))
c=np.arange(5.);A=np.array([.02,.21,.4,.62,.79])
a.plot(c,A,"o",color="k",zorder=3,label="patrones")
cc=np.linspace(0,4.3);a.plot(cc,.018+.195*cc,color=AZ,lw=2.2,label=r"$\mathcal{A}=0.018+0.195\,c$")
cx=(0.5-.018)/.195;a.plot([0,cx,cx],[.5,.5,0],"--",color=NA);a.plot(cx,.5,"s",color=NA,ms=8,label=r"muestra: $c\approx2.47$")
a.set_xlabel("concentración $c$ (mmol/L)");a.set_ylabel(r"absorbancia $\mathcal{A}$");a.set_title("Recta de calibrado");a.legend(loc="upper left",frameon=False);a.set_ylim(0,.9);a.set_xlim(0,4.3)
T=np.array([300,320,340,360.]);k=np.array([.00042,.00143,.00433,.0119]);x=1000/T;y=np.log(k)
M=np.c_[np.ones(4),x];C,D=np.linalg.solve(M.T@M,M.T@y)
xx=np.linspace(2.7,3.4);b.plot(x,y,"o",color="k",zorder=3,label="datos");b.plot(xx,C+D*xx,color=VE,lw=2.2,label=rf"$\ln k={C:.2f}{D:.3f}\cdot(1000/T)$")
b.set_xlabel(r"$1000/T$ (K$^{-1}$)");b.set_ylabel(r"$\ln k$");b.set_title(r"Representación de Arrhenius: $E_a\approx50$ kJ/mol");b.legend(loc="upper right",frameon=False)
for s in (a,b):
  s.spines[["top","right"]].set_visible(False); s.grid(alpha=.25)
plt.tight_layout();plt.savefig("ajustes.png",dpi=110)
# thumbnail sin texto
fig,ax=plt.subplots(figsize=(4,3));rng=np.random.default_rng(3);t=np.linspace(0.5,9.5,12);yy=1+0.8*t+rng.normal(0,0.9,12)
D,C=np.polyfit(t,yy,1)
for ti,yi in zip(t,yy):
  ax.plot([ti,ti],[yi,C+D*ti],color=NA,lw=2)
ax.plot([0,10],[C,C+10*D],color=AZ,lw=3);ax.plot(t,yy,"o",color="k",ms=6,zorder=3)
ax.set_xlim(0,10);ax.set_ylim(0,10);ax.axis("off");plt.savefig("tema8.png",dpi=100,bbox_inches="tight",pad_inches=0.1)
