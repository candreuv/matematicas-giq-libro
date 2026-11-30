import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
from matplotlib.colors import LinearSegmentedColormap
W,H=600,420
f=plt.figure(figsize=(W/100,H/100),dpi=100); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
g=np.linspace(0,1,256); G=(g[None,:]+g[:,None][::-1]*0.6)/1.6
ax.imshow(G,extent=[0,W,0,H],cmap=LinearSegmentedColormap.from_list('x',['#3a1c71','#1f8a8a']),aspect='auto',zorder=0)
fib=[1,1,2,3,5,8,13,21,34,55]
sq=[]; minx=miny=0; maxx=maxy=1; sq.append((0,0,1,3))
d=0
for fi in fib[1:]:
    if d==0: x0,y0=maxx,miny
    elif d==1: x0,y0=minx,maxy
    elif d==2: x0,y0=minx-fi,miny
    else: x0,y0=minx,miny-fi
    sq.append((x0,y0,fi,d)); minx=min(minx,x0); miny=min(miny,y0); maxx=max(maxx,x0+fi); maxy=max(maxy,y0+fi); d=(d+1)%4
s=230/ (maxy-miny); ox=W/2-(minx+maxx)/2*s; oy=H/2-(miny+maxy)/2*s
T=lambda x,y:(ox+x*s,oy+y*s)
for (x0,y0,fi,dd) in sq:
    X,Y=T(x0,y0); ax.add_patch(Rectangle((X,Y),fi*s,fi*s,fill=False,ec=(1,1,1,0.5),lw=1.4,zorder=2))
    c={0:(x0,y0+fi),1:(x0,y0),2:(x0+fi,y0),3:(x0+fi,y0+fi)}[dd]; a={0:(270,360),1:(0,90),2:(90,180),3:(180,270)}[dd]
    C=T(*c); ax.add_patch(Arc(C,2*fi*s,2*fi*s,theta1=a[0],theta2=a[1],color='#ffd166',lw=3.4,zorder=3))
# punto de partida
X,Y=T(0.5,0.5); ax.plot(X,Y,'o',color='#ffd166',ms=6,zorder=4)
f.savefig('preliminares.png',dpi=100)
